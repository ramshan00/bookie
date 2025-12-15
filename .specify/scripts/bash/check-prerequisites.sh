#!/bin/bash

# Script to check prerequisites for implementation
set -e

JSON_OUTPUT=false
REQUIRE_TASKS=false
INCLUDE_TASKS=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --json)
            JSON_OUTPUT=true
            shift
            ;;
        --require-tasks)
            REQUIRE_TASKS=true
            shift
            ;;
        --include-tasks)
            INCLUDE_TASKS=true
            shift
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Get current branch and feature directory
BRANCH=$(git branch --show-current)
FEATURE_DIR="specs/$BRANCH"

# Check if tasks.md exists
TASKS_FILE="$FEATURE_DIR/tasks.md"
if [ "$REQUIRE_TASKS" = true ] && [ ! -f "$TASKS_FILE" ]; then
    echo "Error: tasks.md not found at $TASKS_FILE" >&2
    exit 1
fi

# Find all available docs in the feature directory
AVAILABLE_DOCS=()
if [ -d "$FEATURE_DIR" ]; then
    while IFS= read -r -d '' file; do
        AVAILABLE_DOCS+=("$(basename "$file")")
    done < <(find "$FEATURE_DIR" -maxdepth 1 -name "*.md" -print0)
fi

if [ "$JSON_OUTPUT" = true ]; then
    # Output JSON format
    json_output="{\"FEATURE_DIR\":\"$FEATURE_DIR\", \"AVAILABLE_DOCS\":["
    for i in "${!AVAILABLE_DOCS[@]}"; do
        if [ $i -eq 0 ]; then
            json_output="$json_output\"${AVAILABLE_DOCS[i]}\""
        else
            json_output="$json_output, \"${AVAILABLE_DOCS[i]}\""
        fi
    done
    json_output="$json_output]}"
    echo "$json_output"
else
    echo "FEATURE_DIR=$FEATURE_DIR"
    echo "AVAILABLE_DOCS=${AVAILABLE_DOCS[*]}"
fi