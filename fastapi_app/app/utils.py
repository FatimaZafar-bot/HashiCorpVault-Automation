# fastapi_app/utils.py
import base64
import json
import requests
from cryptography.fernet import Fernet
from decouple import config as env_config
import os

# Updated paths - only change made to this file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FERNET_PATH = os.path.join(BASE_DIR, "config", "fernet.key")
VAULT_CERT_PATH = os.path.join(BASE_DIR, "config", "cert", "vault.crt")

# Original logic below (unchanged)
with open(FERNET_PATH, "rb") as f:
    FERNET_KEY = f.read().strip()
fernet = Fernet(FERNET_KEY)

def decrypt_value(encrypted_value: str) -> str:
    return fernet.decrypt(encrypted_value.encode()).decode()

def encrypt_value(raw_value: str) -> str:
    return fernet.encrypt(raw_value.encode()).decode()

def get_vault_secret(secret_path: str, token: str, vault_url: str = "https://127.0.0.1:8200") -> dict:
    url = f"{vault_url}/v1/{secret_path}"
    headers = {"X-Vault-Token": token}
    response = requests.get(url, headers=headers, verify=VAULT_CERT_PATH)
    if response.status_code == 200:
        return response.json()["data"]["data"]
    else:
        raise Exception(f"Vault error: {response.status_code} - {response.text}")