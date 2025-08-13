from typing import Annotated
from fastapi import FastAPI, Depends, Query
from sqlmodel import SQLModel, create_engine, Session, select
# from pydantic import BaseSettings
from pydantic_settings import BaseSettings
from starlette.middleware.cors import CORSMiddleware
from cryptography.fernet import Fernet
from jproperties import Properties
import uuid
from datetime import datetime
import uvicorn
import hvac
from models.EncryptedConfigModel import EncryptedConfigModel
from models.DecryptedConfigModel import DecryptedConfigModel
from models.ResponseHeader import ResponseHeader
from models.CreateTodoResponse import CreateTodoResponse
from models.CreateTodoResponseDetails import CreateTodoResponseDetails
from models.Todo import Todo, TodoCreate
from models.ListAllTodosResponse import ListAllTodosResponse
from models.ListAllTodosResponseDetails import ListAllTodosResponseDetails

from utils import decrypt_value, get_vault_secret
from decouple import Config, RepositoryEnv
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  
CONFIG_PATH = os.path.join(BASE_DIR, "config", "config.json")
FERNET_PATH = os.path.join(BASE_DIR, "config", "fernet.key")
with open(FERNET_PATH, "rb") as f:
    ENCRYPTION_KEY = f.read()

with open(FERNET_PATH, "rb") as f:
    FERNET_KEY = f.read().strip()
ENCRYPTOR = Fernet(ENCRYPTION_KEY)

configs = Properties()
    
PROPERTIES_PATH = os.path.join(BASE_DIR, "config", "application.properties")
with open(PROPERTIES_PATH, 'rb') as config_file:
    configs.load(config_file)

def decrypt_config_value(value: str) -> str:
    if value.startswith("ENC(") and value.endswith(")"):
        encrypted_value = value[4:-1]  # remove ENC( and )
        return ENCRYPTOR.decrypt(encrypted_value.encode()).decode()
    return value

vault_token = decrypt_config_value(configs["VAULT_TOKEN"].data)

vault_client = hvac.Client(
    url="https://vault.local:8200",
    token=vault_token,
    verify=os.path.join(BASE_DIR, "config", "cert", "vault.crt")
)

def get_config_value_from_vault(key: str, fallback_key: str) -> str:
    try:
        if vault_client.is_authenticated():
            vault_response = vault_client.secrets.kv.v2.read_secret_version(path='myapp/config')
            return vault_response['data']['data'][key]
        else:
            print("Vault not authenticated. Falling back.")
    except Exception as e:
        print(f"Vault error for {key}: {e}. Using fallback.")

    return decrypt_config_value(configs[fallback_key].data)

username=get_config_value_from_vault("DB_USERNAME", "DB_USERNAME")
password=get_config_value_from_vault("DB_PASSWORD", "DB_PASSWORD")
dbname=get_config_value_from_vault("DB_NAME", "DB_NAME")
host=get_config_value_from_vault("DB_HOST", "DB_HOST")
port=get_config_value_from_vault("DB_PORT", "DB_PORT")


DATABASE_URL = f"postgresql+psycopg://{username}:{password}@{host}:{port}/{dbname}"
engine = create_engine(DATABASE_URL)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


async def get_session():
    with Session(engine) as session:
        yield session


def get_uuid():
    return str(uuid.uuid4())

def get_unique_reference_id():
    date_part = datetime.now().strftime("%y%j")
    uuid_hash_hex = hex(uuid.uuid4().int & (2**32 - 1))[2:].upper()
    return (date_part + uuid_hash_hex).ljust(14, "0")


@app.get("/")
def read_root():
    return {"message": "FastAPI Vault-secured app running with Fernet encryption"}

@app.get('/greeting')
async def root():
    return {'message': 'Hello World'}


@app.get('/encrypt/{text}')
async def encrypt(text: str):
    encrypted = ENCRYPTOR.encrypt(text.encode()).decode()
    return {'message': f'Encrypted: {encrypted}'}


@app.get('/decrypt/{text}')
async def decrypt(text: str):
    decrypted = ENCRYPTOR.decrypt(text.encode()).decode()
    return {'message': f'Decrypted: {decrypted}'}


@app.post("/todos", response_model=CreateTodoResponse)
async def create_todo(
    request_data: TodoCreate,
    session: Annotated[Session, Depends(get_session)],
    request_id: str = Query(..., alias="requestId")
):
    todo = Todo(content=request_data.content,
                creation_timestamp=datetime.strptime(request_data.creation_timestamp, '%Y-%m-%dT%H:%M:%SZ'))
    session.add(todo)
    session.commit()
    session.refresh(todo)

    response_header = ResponseHeader(
        requestReferenceId=request_id,
        responseReferenceId=str(uuid.uuid4()),
        responseDateTime=str(datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')),
        responseCode="0",
        responseMessage="Success"
    )
    response_details = CreateTodoResponseDetails(todo=todo)

    return CreateTodoResponse(responseHeader=response_header, responseDetails=response_details)

# List All TODOs Endpoint
@app.get("/todos", response_model=ListAllTodosResponse)
async def list_all_todos(
    session: Annotated[Session, Depends(get_session)],
    request_id: str = Query(..., alias="requestId")
):
    list_of_todos = session.exec(select(Todo)).all()

    response_header = ResponseHeader(
        requestReferenceId=request_id,
        responseReferenceId=str(uuid.uuid4()),
        responseDateTime=str(datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')),
        responseCode="0",
        responseMessage="Success"
    )

    response_details = ListAllTodosResponseDetails(todosList=list_of_todos)

    return ListAllTodosResponse(responseHeader=response_header, responseDetails=response_details)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8500,
        reload=True,
        ssl_certfile=os.path.join(BASE_DIR, "config", "cert", "vault.crt"),
        ssl_keyfile=os.path.join(BASE_DIR, "config", "cert", "vault.key")
        
    )
