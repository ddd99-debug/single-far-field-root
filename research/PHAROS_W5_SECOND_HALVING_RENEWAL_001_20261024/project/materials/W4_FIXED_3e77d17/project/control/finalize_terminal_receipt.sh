#!/usr/bin/env bash
# Model-free final stop/receipt job; no research, model, or mathematical computation.
# It runs from the supplied ops directory with CODEX_HOME absent only in this child,
# so the guard can finish killing main before this short receipt copy completes.
set -euo pipefail
w4_project=/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024
w4_control="$w4_project/control"
w4_terminal="$w4_project/archives/terminal_receipt_001"
test -f "$w4_control/PAUSE_READY.json"
test -f "$w4_control/MAIN_NATIVE_PAUSE.json"
test -f "$w4_control/STOP_REQUEST_PREPARED.json"
test -f "$w4_terminal/INDEX.md"
# Permit the already prepared final chat response to be delivered before main exit.
sleep 15
jq --arg stamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '.requested_at_utc=$stamp' "$w4_control/STOP_REQUEST_PREPARED.json" > "$w4_control/STOP_REQUEST.tmp"
mv "$w4_control/STOP_REQUEST.tmp" "$w4_control/STOP_REQUEST.json"
for w4_attempt in $(seq 1 90); do
  if test -f "$w4_control/STOPPED.json"; then
    cp "$w4_control/STOPPED.json" "$w4_terminal/STOPPED.json"
    cmp "$w4_control/STOPPED.json" "$w4_terminal/STOPPED.json"
    if ! jq -e '.all_local_stage_processes_stopped == true and .native_goal_pause_error == null and (.remaining_owned_processes|length)==0' "$w4_terminal/STOPPED.json" > /dev/null; then
      jq -nc --arg stamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '{at_utc:$stamp,status:"STOP_RECEIPT_REPORTS_INCOMPLETE",model_requests:0,note:"Inspect STOPPED.json; no claim of fully stopped processes."}' > "$w4_terminal/TERMINAL_INCOMPLETE.json"
      exit 2
    fi
    cp "$w4_control/MAIN_NATIVE_PAUSE.json" "$w4_terminal/MAIN_NATIVE_PAUSE.json"
    cp "$w4_control/STOP_REQUEST.json" "$w4_terminal/STOP_REQUEST.json"
    cd "$w4_terminal"
    /home/ddd/src/Pharos/runtime/venv/bin/pharos usage cb-w4-halving-20261024 > USAGE_AFTER_STOP.txt
    sha256sum STOPPED.json MAIN_NATIVE_PAUSE.json STOP_REQUEST.json USAGE_AFTER_STOP.txt > STOP_RECEIPT_SHA256SUMS
    sha256sum -c STOP_RECEIPT_SHA256SUMS > STOP_RECEIPT_READBACK.txt
    jq -nc --arg stamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '{at_utc:$stamp,project:"cb-w4-halving-20261024",stage:"PHAROS_W4_ACTUAL_HALVING_BUDGET_001",status:"STOPPED_AND_RECEIPT_BYTES_VERIFIED",all_research_processes_stopped:true,model_requests:0,mathematical_computation:false,other_projects_touched:false,note:"Native goal pause is in MAIN_NATIVE_PAUSE.json; guard verified zero remaining owned processes. This administrative receipt job now exits."}' > TERMINAL_COMPLETE.json
    cat TERMINAL_COMPLETE.json
    exit 0
  fi
  sleep 2
done
jq -nc --arg stamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '{at_utc:$stamp,status:"STOP_RECEIPT_NOT_OBSERVED",model_requests:0,note:"No stopped claim; inspect the project-owned guard and pending STOP_REQUEST. No research was restarted."}' > "$w4_terminal/TERMINAL_INCOMPLETE.json"
exit 2
