import os
import time
import hvac
import json
import logging
from datetime import datetime
from cryptography.fernet import Fernet
import pytz


logging.basicConfig(
    filename='vault_actions.log',
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s'
)

BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  
CONFIG_PATH=os.path.join(BASE_DIR, "config", "config.json")
FERNET_PATH=os.path.join(BASE_DIR, "config", "fernet.key")
with open(FERNET_PATH, "rb") as f:
    fernet = Fernet(f.read())

def decrypt_if_needed(value: str) -> str:
    try:
        if value.startswith("ENC(") and value.endswith(")"):
            enc = value[4:-1].strip()
            return fernet.decrypt(enc.encode()).decode()
        return value
    except Exception as e :
        logging.error(f"Failed to decrypt value: {e}")
        return value


with open(CONFIG_PATH) as f:
    config = json.load(f)

VAULT_ADDR = config["vault_addr"]
UNSEAL_KEYS = [decrypt_if_needed(k) for k in config.get("unseal_keys", [])]
VAULT_TOKEN = decrypt_if_needed(config["vault_token"])



client = hvac.Client(
    url=VAULT_ADDR,
    token=VAULT_TOKEN,
    verify='C:\\Users\\Hp\\Desktop\\hashiAI\\fastapi_app\\config\\cert', 
)

while True:
    try:
        if client.sys.is_sealed():
            logging.info("Vault is sealed. Starting unseal process...")
            for key in UNSEAL_KEYS:
                resp = client.sys.submit_unseal_key(key)
                logging.info("Submitted unseal key.")
                if not resp.get("sealed", True):
                    now = datetime.now(pytz.timezone("Asia/Karachi"))
                    msg = f"\nVault UNSEALED at {now.strftime('%Y-%m-%d %H:%M:%S')} PKT"
                    logging.info(msg)
                    print(msg)

                    # AUTHENTICATE AFTER UNSEAL
                    client.token = VAULT_TOKEN
                    if client.is_authenticated():
                        logging.info("Vault token authentication successful after unseal.")
                    else:
                        logging.error("Vault token authentication failed after unseal.")
                    break
            else:
                logging.error("Vault still sealed — insufficient keys.")
        else:
            if not client.is_authenticated():
                logging.warning("Vault client not authenticated. Retrying...")
                client.token = VAULT_TOKEN
                if client.is_authenticated():
                    logging.info("Vault re-authentication successful.")
                else:
                    logging.error("Vault re-authentication failed.")

            now = datetime.now(pytz.timezone("Asia/Karachi"))
            msg = f"\nVault remains UNSEALED at {now.strftime('%Y-%m-%d %H:%M:%S')} PKT"
            logging.info(msg)
            print(msg)

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print(f"Unexpected error: {e}")

    time.sleep(120)