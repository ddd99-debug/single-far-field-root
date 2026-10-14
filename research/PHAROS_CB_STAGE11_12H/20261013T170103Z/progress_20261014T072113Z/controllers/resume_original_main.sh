#!/usr/bin/env bash
set -e
python3 /home/ddd/src/Pharos/runtime/ops/20261013T170103Z/time_policy.py check-model
cd /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z
export CODEX_HOME=/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/.codex-home
export PHAROS_PROJECT_DIR=/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z
source /home/ddd/src/Pharos/scripts/env.sh
unset OPENAI_API_KEY CODEX_API_BASE_URL
exec /home/ddd/src/Pharos/runtime/codex-npm/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex resume --enable remote_compaction_v2 --dangerously-bypass-approvals-and-sandbox -c 'model_reasoning_effort="ultra"' --model gpt-6-astra 01a1267c-131b-7d33-9e53-147512812cca 'Same Stage11 only. Read LIVE_STAGE.json and stages/20261013T170103Z/control/TIME_LIMIT_10H_RUNTIME_POLICY.json before any action. Fixed original T0=2026-10-13T17:01:03.796838Z; effective hard stop=2026-10-14T03:01:03.796838Z. No new stage, Goal, budget, queue or assignment. A STOPPED, paused or expired activation cannot resume. Current stage is STOPPED. All mathematical targets, six-actor cap, one-submission cap, factual results and protected scopes remain unchanged.'
