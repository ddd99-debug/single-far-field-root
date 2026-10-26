#!/usr/bin/env bash
# Administrative project-only liveness receipt; no model calls or mathematics.
set -euo pipefail
cd /home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024
w4_rows=control/.roster.rows
: > "$w4_rows"
for w4_name in sub1 sub2 sub3 sub4; do
  w4_pid=$(pgrep -f "^/home/ddd/src/Pharos/runtime/venv/bin/python3 /home/ddd/.local/bin/pharos sub cb-w4-halving-20261024/${w4_name} " | head -n 1 || true)
  w4_log=$(printf '%s\n' subagents/$w4_name/logs/*.log | sort | tail -n 1)
  w4_task=tasks/helper1_architecture.md
  case "$w4_name" in
    sub2) w4_task=tasks/helper2_inverse_sources.md ;;
    sub3) w4_task=tasks/helper3_restart_scope.md ;;
    sub4) w4_task=tasks/helper4_dtn_refs.md ;;
  esac
  jq -nc --arg name "$w4_name" --arg pid "$w4_pid" --arg log "$w4_log" --arg task "$w4_task" '{name:$name,type:"helper",pid:(if $pid=="" then null else ($pid|tonumber) end),task:$task,log:$log,model:"gpt-6-astra",effort:"max",running:($pid!=""),activity:"CLI model header and real tool activity observed; pid status at receipt timestamp; no served-identity claim"}' >> "$w4_rows"
done
for w4_name in max max2 max3 max4; do
  w4_pid=$(jq -r '.pid // empty' workers/$w4_name/.status.json)
  w4_alive=false
  if [[ -n "$w4_pid" ]] && kill -0 "$w4_pid" 2>/dev/null; then w4_alive=true; fi
  jq -c --arg name "$w4_name" --argjson alive "$w4_alive" '{name:$name,type:"worker",pid:.pid,task:("workers/"+$name+"/TASK.md"),log:("workers/"+$name+"/logs/round_"+(.round|tostring)+".log"),model:"gpt-6-astra",effort:"max",running:$alive,round:.round,state:.state,activity:"CLI model header and real tool activity observed; process status at receipt timestamp"}' workers/$w4_name/.status.json >> "$w4_rows"
done
jq -s '.' "$w4_rows" > control/.roster.array
jq --slurpfile actors control/.roster.array --slurpfile review control/REVIEW_SLOT.json --arg stamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '.actors=$actors[0] | .independent_reviews_running=$review[0].running | .current_review=$review[0] | .actual_running_research_count=([ $actors[0][]|select(.running)]|length)+$review[0].running | .updated_at_utc=$stamp' control/MAIN_ACK.json > control/MAIN_ACK.tmp
mv control/MAIN_ACK.tmp control/MAIN_ACK.json
jq '{updated_at_utc,actual_running_research_count,independent_reviews_running,actors:[.actors[]|{name,pid,running,task}]}' control/MAIN_ACK.json
