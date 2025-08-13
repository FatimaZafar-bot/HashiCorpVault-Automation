🔐 HashiCorp Vault Automation with FastAPI & Secure DevOps
A fully automated Vault management system designed for enterprise-grade security and operational efficiency.
This project integrates HashiCorp Vault, FastAPI, and Docker to enable:

🚀 Auto-Unseal & Authentication – Seamlessly unseals Vault and authenticates via API using secure, encrypted tokens.

🛡 End-to-End Encryption – Sensitive values (Vault tokens, DB credentials) are encrypted at rest and decrypted only at runtime.

🌐 HTTPS with SSL Certificates – Enforces secure communication using self-signed or CA-issued certificates.

📊 Observability – Tracks token usage and Vault instructions for audit-ready logging.

🛠 Config-Driven Deployment – All secrets and configs stored securely in application.properties and loaded dynamically.

Tech Stack:
Python · FastAPI · HashiCorp Vault · Docker · Poetry · SSL/TLS · pytz · psycopg2
