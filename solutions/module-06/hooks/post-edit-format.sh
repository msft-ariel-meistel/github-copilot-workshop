#!/usr/bin/env bash
# Post-edit hook: auto-format Python files with ruff after agent edits.
# This hook is referenced in the workshop Module 5 exercises.

set -e

FILE="$1"

if [[ "$FILE" == *.py ]]; then
    ruff format "$FILE" 2>/dev/null || true
fi
