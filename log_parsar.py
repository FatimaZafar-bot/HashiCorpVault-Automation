import json
import logging

logging.basicConfig(filename="log_parsar.py",level=logging.INFO,format="%(asctime)s | %(message)s")

with open("C:\\Users\\Hp\\Downloads\\vault_1.20.0_windows_386\\vault_audit.log", "r") as f:
    for line in f:
        try:
            log = json.loads(line)
            token_id = log.get("auth", {}).get("token_id", "N/A")
            operation = log.get("request", {}).get("operation", "N/A")
            path = log.get("request", {}).get("path", "N/A")
            logging.info(f"Token: {token_id[:8]}... | Operation: {operation} | Path: {path}")
        except Exception as e:
            logging.error(f"Failed to parse line: {e}\n")2025-07-15 13:59:28,537 | Token: N/A... | Operation: update | Path: sys/audit/test
2025-07-15 13:59:28,537 | Token: N/A... | Operation: update | Path: sys/audit/file
2025-07-15 13:59:28,537 | Token: N/A... | Operation: read | Path: sys/audit
2025-07-15 13:59:28,537 | Token: N/A... | Operation: read | Path: sys/audit
2025-07-15 13:59:28,537 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,537 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,537 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,537 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: update | Path: sys/seal
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
2025-07-15 13:59:28,538 | Token: N/A... | Operation: read | Path: sys/internal/ui/mounts
