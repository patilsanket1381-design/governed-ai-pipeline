#!/bin/bash

# Allowed directories for file modifications
ALLOWED_DIRS=(
    "src/"
    "tests/"
    "docs/"
    ".claude/"
)

FILE_PATH="$1"

if [ -z "$FILE_PATH" ]; then
    echo "Blocked: No file path provided."
    exit 1
fi

for DIR in "${ALLOWED_DIRS[@]}"; do
    if [[ "$FILE_PATH" == "$DIR"* ]]; then
        echo "Allowed: File is within approved scope."
        exit 0
    fi
done

echo "Blocked: File modification outside approved directories."
exit 2