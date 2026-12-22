import json
import os
import sys
from datetime import datetime, timezone

AUDIT_FILE = ".claude/audit/audit.jsonl"
REPORT_FILE = ".claude/audit/session-summary.md"

def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        data = {}

    entries = []

    if os.path.exists(AUDIT_FILE):
        with open(AUDIT_FILE, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    entries.append(json.loads(line))
                except json.JSONDecodeError:
                    continue

    tool_counts = {}
    for entry in entries:
        name = entry.get("tool_name", "unknown")
        tool_counts[name] = tool_counts.get(name, 0) + 1

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("# Session Summary\n\n")
        file.write(f"Generated: {datetime.now(timezone.utc).isoformat()}\n\n")
        file.write(f"Session ID: {data.get('session_id', 'unknown')}\n\n")
        file.write(f"Total logged actions: {len(entries)}\n\n")
        file.write("## Tool Usage\n\n")

        for name, count in tool_counts.items():
            file.write(f"- {name}: {count}\n")

    print(f"Session summary generated: {REPORT_FILE}")

if __name__ == "__main__":
    main()