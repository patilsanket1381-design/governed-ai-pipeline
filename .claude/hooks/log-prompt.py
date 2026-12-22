import json
import sys
from datetime import datetime, timezone

LOG_FILE = ".claude/audit/prompts.jsonl"

def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        sys.exit(1)

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "session_id": data.get("session_id", "unknown"),
        "prompt": data.get("prompt", "")
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(entry) + "\n")

if __name__ == "__main__":
    main()