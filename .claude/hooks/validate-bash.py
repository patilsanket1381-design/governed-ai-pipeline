import json
import re
import sys

def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        print("Invalid JSON input.", file=sys.stderr)
        sys.exit(1)

    tool_input = data.get("tool_input", {})
    command = tool_input.get("command", "")

    blocked_patterns = [
        r"rm\s+-rf",
        r"DROP\s+TABLE",
        r"git\s+push\s+.*--force",
        r"git\s+reset\s+--hard",
        r"mkfs(?:\.\w+)?"
    ]

    for pattern in blocked_patterns:
        if re.search(pattern, command, re.IGNORECASE):
            print("Blocked: Dangerous command detected.", file=sys.stderr)
            sys.exit(2)

    print("Allowed: Command passed validation.")
    sys.exit(0)

if __name__ == "__main__":
    main()