
import json
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4


def log_run(status, model="not_started", parameters=None,
            latency_seconds=0, cost_usd=0):

    project_folder = Path(__file__).resolve().parent.parent
    log_file = project_folder / "runs.jsonl"

    run_record = {
        "run_id": str(uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "model": model,
        "parameters": parameters or {},
        "latency_seconds": latency_seconds,
        "cost_usd": cost_usd
    }

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(json.dumps(run_record) + "\n")

    print("Run recorded successfully.")
