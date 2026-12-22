#!/bin/bash

# Audit logging hook

AUDIT_DIR=".claude/audit"
AUDIT_FILE="$AUDIT_DIR/audit.jsonl"

mkdir -p "$AUDIT_DIR"

INPUT=$(cat)

TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

TOOL_NAME=$(echo "$INPUT" | python -c "import sys,json; print(json.load(sys.stdin).get('tool_name','unknown'))")

TOOL_INPUT=$(echo "$INPUT" | python -c "import sys,json; print(json.dumps(json.load(sys.stdin).get('tool_input',{})))")

python -c "
import json
import sys

entry = {
    'timestamp': '$TIMESTAMP',
    'tool_name': '$TOOL_NAME',
    'tool_input': json.loads(sys.argv[1])
}

with open('$AUDIT_FILE', 'a', encoding='utf-8') as f:
    f.write(json.dumps(entry) + '\n')
" "$TOOL_INPUT"

exit 0