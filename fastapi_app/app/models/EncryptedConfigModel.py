from pydantic import BaseModel

class EncryptedConfigModel(BaseModel):
    data: str
