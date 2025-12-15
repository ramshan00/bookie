#!/bin/bash

# Script to create a new feature branch and spec file
set -e

NUMBER=""
SHORT_NAME=""
FEATURE_DESCRIPTION=""
JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --number)
            NUMBER="$2"
            shift 2
            ;;
        --short-name)
            SHORT_NAME="$2"
            shift 2
            ;;
        --json)
            JSON_OUTPUT=true
            shift
            ;;
        *)
            FEATURE_DESCRIPTION="$1"
            shift
            ;;
    esac
done

if [[ -z "$NUMBER" || -z "$SHORT_NAME" || -z "$FEATURE_DESCRIPTION" ]]; then
    echo "Usage: $0 --number N --short-name NAME --json \"Feature Description\"" >&2
    exit 1
fi

BRANCH_NAME="${NUMBER}-${SHORT_NAME}"
SPEC_DIR="specs/${BRANCH_NAME}"
SPEC_FILE="${SPEC_DIR}/spec.md"

# Create the spec directory
mkdir -p "$SPEC_DIR"

# Create the branch
git checkout -b "$BRANCH_NAME" || (git checkout master && git checkout -b "$BRANCH_NAME")

if [ "$JSON_OUTPUT" = true ]; then
    echo "{\"BRANCH_NAME\":\"$BRANCH_NAME\", \"SPEC_FILE\":\"$SPEC_FILE\", \"SPEC_DIR\":\"$SPEC_DIR\"}"
else
    echo "Branch created: $BRANCH_NAME"
    echo "Spec file: $SPEC_FILE"
fi