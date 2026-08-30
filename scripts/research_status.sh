#!/usr/bin/env bash
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

echo "Repository: $ROOT"
echo "Branch:     $(git branch --show-current)"
echo "HEAD:       $(git rev-parse --short HEAD)"
echo
echo "Working tree:"
if [ -z "$(git status --porcelain)" ]; then
  echo "  clean"
else
  git status --short | sed 's/^/  /'
fi

echo
echo "Recent snapshots:"
git log --oneline --decorate -5 | sed 's/^/  /'

echo
echo "Machine state:"
python3 - <<'PY'
import json
from pathlib import Path
p=Path('control/workflow.json')
try:
    d=json.loads(p.read_text())
except Exception as e:
    print(f"  cannot read workflow.json: {e}")
else:
    for key in ['canonical_round','terminal_status','first_open_arrow','active_route','last_verified_commit']:
        print(f"  {key}: {d.get(key)}")
PY
