def log_usage(data: dict):
    """Log usage data. Extend with file/DB logging as needed."""
    print(f"[Usage] {data}")

import json
from datetime import datetime

LOG_FILE = "usage_logs.json"

def log_usage(data: dict):
    data["timestamp"] = datetime.utcnow().isoformat()

    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append(data)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)
