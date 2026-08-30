#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "Usage: $0 <commit-message>" >&2
  exit 2
fi

MESSAGE="$*"
git rev-parse --show-toplevel >/dev/null

git add -A
if git diff --cached --quiet; then
  echo "No changes to commit."
  exit 0
fi

git diff --cached --check
git commit -m "$MESSAGE"
echo "Saved snapshot: $(git rev-parse --short HEAD)"
