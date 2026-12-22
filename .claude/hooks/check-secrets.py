import json
import re
import sys

SECRET_PATTERNS = [
    r"AKIA[0-9A-Z]{16}",
    r"(?i)api[_-]?key\s*[:=]\s*['\"][^'\"]+['\"]",
    r"(?i)password\s*[:=]\s*['\"][^'\"]+['\"]",
    r"(?i)secret\s*[:=]\s*['\"][^'\"]+['\"]",
    r"(?i)token\s*[:=]\s*['\"][^'\"]+['\"]"
]

def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        print("Invalid JSON input.", file=sys.stderr)
        sys.exit(1)

    tool_input = data.get("tool_input", {})

    content = str(tool_input.get("content", ""))
    content += str(tool_input.get("new_string", ""))

    for pattern in SECRET_PATTERNS:
        if re.search(pattern, content):
            print("Blocked: Possible secret detected in file content.", file=sys.stderr)
            sys.exit(2)

    print("Allowed: No known secret pattern detected.")
    sys.exit(0)

if __name__ == "__main__":
    main()