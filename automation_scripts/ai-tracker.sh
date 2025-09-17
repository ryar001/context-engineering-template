#!/bin/bash

# A script to track changes, update UPDATES.md, and commit.

set -e

# Project root (where .git lives)
PROJECT_ROOT=$(git rev-parse --show-toplevel)
UPDATES_FILE="$PROJECT_ROOT/UPDATES.md"

# Arguments
REF=${2:-HEAD}

# Stage all changes
git add -u

# Determine diff command based on arguments
if [ "$1" == "update" ]; then
    DIFF_COMMAND="git diff --staged"
    if [ "$REF" != "HEAD" ]; then
        DIFF_COMMAND="git diff $REF..HEAD"
    fi
else
    echo "Usage: ai-tracker update [--ref <commit-hash> | <branch-name>]"
    exit 1
fi

# Get the diff output, filtering for non-code changes
DIFF=$(eval "$DIFF_COMMAND" | grep -E '^(\+\+\+|---|\+|-|@@)' | grep -v '^[+ ]*$' | grep -v '^-*$')

if [ -z "$DIFF" ]; then
    echo "No relevant changes found. Exiting."
    exit 0
fi

# Use a temporary file to store Gemini's output
TEMP_MD=$(mktemp)

# Call Gemini to summarize the changes
gemini --prompt=" ... same prompt as before ..." > "$TEMP_MD"

# Prepend the new content to UPDATES.md in project root
if [ -f "$UPDATES_FILE" ]; then
    CURRENT_CONTENT=$(cat "$UPDATES_FILE")
    echo -e "$(cat "$TEMP_MD")\n\n${CURRENT_CONTENT}" > "$UPDATES_FILE"
else
    cat "$TEMP_MD" > "$UPDATES_FILE"
fi

# Clean up temp file
rm "$TEMP_MD"

# Add the updated UPDATES.md to staged files
git add "$UPDATES_FILE"

# Generate commit message and commit
COMMIT_MSG=$(gemini --prompt=" ... same commit message prompt ..." )

git commit -m "$COMMIT_MSG"

echo "Changes summarized, UPDATES.md updated in project root, and committed."