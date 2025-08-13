FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    VAULT_ADDR=https://vault:8200

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY ./config/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /app/config/cert

EXPOSE 8500

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port 8500 --ssl-certfile /app/config/cert/vault.crt --ssl-keyfile /app/config/cert/vault.key & python app/auto_unseal.py"]