#!/bin/bash

# Script to setup planning environment and return necessary paths
set -e

JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --json)
            JSON_OUTPUT=true
            shift
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Get current branch name
BRANCH=$(git branch --show-current)

# Extract feature name from branch (format: N-feature-name)
FEATURE_NAME=$(echo "$BRANCH" | sed 's/^[0-9]*-//')

# Define paths
SPECS_DIR="specs/$BRANCH"
FEATURE_SPEC="$SPECS_DIR/spec.md"
IMPL_PLAN="$SPECS_DIR/plan.md"

if [ "$JSON_OUTPUT" = true ]; then
    echo "{\"FEATURE_SPEC\":\"$FEATURE_SPEC\", \"IMPL_PLAN\":\"$IMPL_PLAN\", \"SPECS_DIR\":\"$SPECS_DIR\", \"BRANCH\":\"$BRANCH\"}"
else
    echo "FEATURE_SPEC=$FEATURE_SPEC"
    echo "IMPL_PLAN=$IMPL_PLAN"
    echo "SPECS_DIR=$SPECS_DIR"
    echo "BRANCH=$BRANCH"
fi