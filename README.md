🔐 HashiCorp Vault Automation with FastAPI & Secure DevOps

A fully automated HashiCorp Vault unseal system, fused with a FastAPI-powered secure gateway. This project doesn’t just run — it wakes up every 2 minutes to ensure Vault is alive, unsealed, and guarded. All tokens and credentials are encrypted at rest, unlocked only at runtime. SSL/TLS ensures fortress-grade communication, while observability logs every secret touch, making it transparent yet untouchable.

This project integrates HashiCorp Vault, FastAPI, and Docker to enable:

🚀 Auto-Unseal & Authentication – Seamlessly unseals Vault and authenticates via API using secure, encrypted tokens.

🛡 End-to-End Encryption – Sensitive values (Vault tokens, DB credentials) are encrypted at rest and decrypted only at runtime.

🌐 HTTPS with SSL Certificates – Enforces secure communication using self-signed or CA-issued certificates.

📊 Observability – Tracks token usage and Vault instructions for audit-ready logging.

🛠 Config-Driven Deployment – All secrets and configs stored securely in application.properties and loaded dynamically.

Tech Stack:
Python · FastAPI · HashiCorp Vault · Docker · Poetry · SSL/TLS · pytz · psycopg2
