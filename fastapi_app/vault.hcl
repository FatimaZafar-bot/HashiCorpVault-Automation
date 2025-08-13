storage "file" {
  path = "/vault/file"
}

listener "tcp" {
  address     = "0.0.0.0:8200"
  tls_cert_file = "/vault.pem"
  tls_key_file = "/vault.pem"
}

api_addr = "https://vault:8200"
cluster_addr = "https://vault:8201"
ui = true