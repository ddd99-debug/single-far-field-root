#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <ROUND_ID>" >&2
  exit 2
fi
ROUND_ID="$1"
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
BRANCH="$(git branch --show-current)"

if [[ "$BRANCH" != round/${ROUND_ID}-* ]]; then
  echo "Current branch '$BRANCH' is not a branch for $ROUND_ID." >&2
  exit 1
fi
if [ -n "$(git status --porcelain)" ]; then
  echo "Working tree is not clean. Commit the adjudication first." >&2
  exit 1
fi

ADJ="rounds/$ROUND_ID/adjudication/ROOT_ADJUDICATION.md"
if [ ! -f "$ADJ" ]; then
  echo "Missing adjudication: $ADJ" >&2
  exit 1
fi
if grep -q "Complete only after" "$ADJ"; then
  echo "Adjudication is still the placeholder." >&2
  exit 1
fi

ROUND_BRANCH="$BRANCH"
git switch main
git merge --no-ff "$ROUND_BRANCH" -m "$ROUND_ID: merge adjudicated research round"
echo "Merged $ROUND_BRANCH into main at $(git rev-parse --short HEAD)."
echo "The branch is retained for audit history."
