#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <ROUND_ID, e.g. R001> <short-slug>" >&2
  exit 2
fi

ROUND_ID="$1"
SLUG="$2"

if ! [[ "$ROUND_ID" =~ ^R[0-9]{3,}$ ]]; then
  echo "ROUND_ID must look like R001." >&2
  exit 2
fi
if ! [[ "$SLUG" =~ ^[a-z0-9][a-z0-9._-]*$ ]]; then
  echo "Slug must use lowercase letters, numbers, dot, underscore, or hyphen." >&2
  exit 2
fi

ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

if [ -n "$(git status --porcelain)" ]; then
  echo "Working tree is not clean. Commit or restore changes first." >&2
  exit 1
fi

if git show-ref --verify --quiet "refs/heads/round/${ROUND_ID}-${SLUG}"; then
  echo "Branch already exists: round/${ROUND_ID}-${SLUG}" >&2
  exit 1
fi

CURRENT="$(git branch --show-current)"
if [ "$CURRENT" != "main" ]; then
  git switch main
fi

git switch -c "round/${ROUND_ID}-${SLUG}"
DIR="rounds/$ROUND_ID"
mkdir -p "$DIR"/{input/allowed,history_aware,blind,rethlas,audit,adjudication}

cp "templates/ROUND_README.md" "$DIR/README.md" 2>/dev/null || true
# Installed projects do not retain templates/, so use embedded fallbacks from prompts and create files below.
cat > "$DIR/README.md" <<EOT
# Round $ROUND_ID

- input/: frozen task packets and allowed sources
- history_aware/: account A Work result
- blind/: isolated account B result
- rethlas/: executable checks and raw logs
- audit/: fresh nonauthor audit
- adjudication/: root-only promotion decision
EOT

for pair in \
  "ROOT_TASK_PACKET.md:TASK_PACKET.md" \
  "BLIND_TASK_PACKET.md:BLIND_PACKET.md" \
  "RETHLAS_TASK_PACKET.md:RETHLAS_TASK.md"; do
  out="${pair%%:*}"
  tmpl="${pair##*:}"
  if [ -f "scripts/_templates/$tmpl" ]; then
    cp "scripts/_templates/$tmpl" "$DIR/input/$out"
  else
    case "$out" in
      ROOT_TASK_PACKET.md) cp prompts/00_HISTORY_ROOT_PROMPT.md "$DIR/input/$out" ;;
      BLIND_TASK_PACKET.md) cp prompts/02_BLIND_DISCOVERY_PROMPT.md "$DIR/input/$out" ;;
      RETHLAS_TASK_PACKET.md) cp prompts/03_RETHLAS_ADAPTER_PROMPT.md "$DIR/input/$out" ;;
    esac
  fi
  sed -i "s/{{ROUND_ID}}/$ROUND_ID/g" "$DIR/input/$out" || true
done

cat > "$DIR/BLIND_MANIFEST.txt" <<EOT
# Only sanitized files listed here enter the blind ZIP.
control/PROJECT_CHARTER.md
$DIR/input/BLIND_TASK_PACKET.md
# Copy any indispensable frozen theorem into $DIR/input/allowed/ and list it below.
EOT

cat > "$DIR/AUDIT_MANIFEST.txt" <<EOT
# The fresh auditor sees candidate arguments and evidence, but no root adjudication or prior audit.
control/PROJECT_CHARTER.md
$DIR/input/ROOT_TASK_PACKET.md
$DIR/history_aware/RESULT.md
$DIR/blind/RESULT.md
$DIR/rethlas/RESULT.md
# Add source code, raw logs, and certificates from $DIR/rethlas/ as they are produced.
EOT

cat > "$DIR/history_aware/RESULT.md" <<EOT
# History-Aware Result

TASK_ID = \`$ROUND_ID\`
FINAL_VERDICT = \`CHECKPOINT\`

Replace this placeholder with the imported result.
EOT
cat > "$DIR/blind/RESULT.md" <<EOT
# Blind Result

TASK_ID = \`$ROUND_ID\`
FINAL_VERDICT = \`CHECKPOINT\`

Replace this placeholder with the imported result.
EOT
cat > "$DIR/rethlas/RESULT.md" <<EOT
# Rethlas Result

TASK_ID = \`$ROUND_ID\`
FINAL_VERDICT = \`CHECKPOINT\`

Replace this placeholder with executable verification output.
EOT
cat > "$DIR/audit/AUDIT_REPORT.md" <<EOT
# Hostile Audit Report

TASK_ID = \`$ROUND_ID\`
AUDIT_VERDICT = \`AUDIT_FAILED\`

Replace this placeholder with a fresh audit.
EOT
cat > "$DIR/adjudication/ROOT_ADJUDICATION.md" <<EOT
# Root Adjudication

TASK_ID = \`$ROUND_ID\`
FINAL_VERDICT = \`CHECKPOINT\`

Complete only after all lanes and evidence checks finish.
EOT

# The installed project keeps templates in scripts/_templates for future rounds.
git add "$DIR"
git commit -m "$ROUND_ID: scaffold round $SLUG" >/dev/null

echo "Created branch: round/${ROUND_ID}-${SLUG}"
echo "Edit the three task packets under $DIR/input/."
