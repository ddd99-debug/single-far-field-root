#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <destination-directory> <project-name>" >&2
  exit 2
fi

DEST="$(realpath -m "$1")"
PROJECT_NAME="$2"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TEMPLATES="$ROOT/templates"
PROMPTS="$ROOT/prompts"

if [ -e "$DEST" ] && [ -n "$(find "$DEST" -mindepth 1 -maxdepth 1 2>/dev/null | head -n 1)" ]; then
  echo "Refusing to initialize a non-empty directory: $DEST" >&2
  exit 1
fi

mkdir -p "$DEST"/{control,tasks/open,tasks/closed,rounds,exports,inbox,references,tools,prompts,logs}
cp "$TEMPLATES/AGENTS.md" "$DEST/AGENTS.md"
cp "$TEMPLATES/PROJECT_CHARTER.md" "$DEST/control/PROJECT_CHARTER.md"
cp "$TEMPLATES/CANONICAL_STATE.md" "$DEST/control/CANONICAL_STATE.md"
cp "$TEMPLATES/HUMAN_CONTROL_PANEL.md" "$DEST/control/HUMAN_CONTROL_PANEL.md"
cp "$TEMPLATES/CLAIM_LEDGER.csv" "$DEST/control/CLAIM_LEDGER.csv"
cp "$TEMPLATES/workflow.json" "$DEST/control/workflow.json"
cp "$TEMPLATES/DEPENDENCY_GRAPH.mmd" "$DEST/control/DEPENDENCY_GRAPH.mmd"
cp "$TEMPLATES/gitignore" "$DEST/.gitignore"
cp "$PROMPTS"/*.md "$DEST/prompts/"
cp -r "$ROOT/scripts" "$DEST/"

PROJECT_NAME="$PROJECT_NAME" DEST="$DEST" python3 - <<'PY'
from pathlib import Path
import os
root = Path(os.environ["DEST"])
name = os.environ["PROJECT_NAME"]
for path in [root / "control" / "PROJECT_CHARTER.md", root / "control" / "workflow.json"]:
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("{{PROJECT_NAME}}", name), encoding="utf-8")
PY

cd "$DEST"
git init -b main >/dev/null

if ! git config user.name >/dev/null; then
  git config user.name "Math Researcher"
fi
if ! git config user.email >/dev/null; then
  git config user.email "math-research@local.invalid"
fi

git add -A
git commit -m "R000: initialize math research workspace" >/dev/null

printf '\nInitialized project at: %s\n' "$DEST"
printf 'Current branch: main\n'
printf 'Next: edit control/PROJECT_CHARTER.md and control/CANONICAL_STATE.md\n'
printf 'Then run: bash scripts/snapshot.sh "R000: freeze initial conjecture state"\n'
