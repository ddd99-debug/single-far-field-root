from pathlib import Path
import json,datetime,subprocess,hashlib
root=Path(__file__).resolve().parents[1];runtime=root/'runtime';repo=root.parents[3];tag='CONTROL_SEAL_006'
def read(name):return json.loads((runtime/name).read_text(encoding='utf-8'))
def put(p,obj):
 assert not p.exists(),str(p);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
clock=read('RUN_CLOCK.json');gate=read('DEADLINE_GATE_READBACK.json');pause=read('DEADLINE_GOAL_PAUSE_READBACK.json');finish=read('WATCHDOG_FINISHED.json');stop=read('DEADLINE_OWNED_STOP.json')
assert gate['status']=='CLOSED' and finish['goal_status']=='paused' and pause['identity_preserved']
assert pause['readback']['goal']['status']=='paused' and pause['readback']['goal']['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
tool=read('GOAL_TOOL_FINAL_PAUSED_READBACK.json');assert tool['raw_tool_return']['goal']['status']=='paused'
assert tool['raw_tool_return']['goal']['createdAt']==pause['readback']['goal']['createdAt']==1792119497
assert tool['raw_tool_return']['goal']['objective']==pause['readback']['goal']['objective']
query=read('PRE_CLOSE_MODEL_ABSENCE_006.json')['query']
p=subprocess.run(['powershell','-NoProfile','-Command',query],capture_output=True,check=True,timeout=15)
models=json.loads(p.stdout.decode('utf-8-sig')) if p.stdout.strip() else []
if isinstance(models,dict):models=[models]
assert not models,'Actual R015 model process remains'
control_pids=[read('WATCHDOG_LAUNCH.json')['pid'],read('WATCHDOG_ARMED.json')['pid']]
rpc_process=read('production_goal_rpc/PROCESS.json');rpc_stop=read('production_goal_rpc/STOP.json')
assert rpc_stop['pid']==rpc_process['pid'] and rpc_stop['only_owned_stdio_client'];control_pids.append(rpc_process['pid'])
control_query='Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -in @('+','.join(map(str,control_pids))+') } | Select-Object ProcessId,CreationDate,Name,CommandLine | ConvertTo-Json -Depth 4'
p2=subprocess.run(['powershell','-NoProfile','-Command',control_query],capture_output=True,check=True,timeout=15)
controls=json.loads(p2.stdout.decode('utf-8-sig')) if p2.stdout.strip() else []
if isinstance(controls,dict):controls=[controls]
assert not controls,'Do not claim controller exit from its own intention alone; inspect actual remaining identity'
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
post={'at_utc':stamp,'models_absent':True,'model_query':query,'matching_models':models,'controller_pids_checked':control_pids,'controller_query':control_query,'matching_controllers':controls,'all_bound_control_processes_absent':True,'other_project_processes_changed':False}
put(runtime/'POST_CLOSE_PROCESS_READBACK_006.json',post)
pub=json.loads((root/'delivery/FINAL_MATH_005_PUBLICATION.json').read_text(encoding='utf-8'));back=json.loads((root/'delivery/FINAL_MATH_005_REMOTE_READBACK.json').read_text(encoding='utf-8'));assert back['all_equal'] and back['commit']==pub['commit']
actions={}
for row in stop['receipts']:actions[row['action']]=actions.get(row['action'],0)+1
math=read('../results/MATHEMATICAL_DISPOSITION_005.json')
text=f'''# CB2D-R015 — actual control closure

The SAME original Goal is **paused**, with a successful supported-interface pause return, immediate readback, and a separate current-chat get_goal readback. It is not marked complete: the original mathematical target remains unresolved.

| Event | Actual UTC time / result |
|---|---|
| Original R015 T0 | {clock['t0_utc']} |
| Unchanged six-hour hard end | {clock['hard_end_utc']} |
| Mathematical freeze | {math['at_utc']} |
| Dispatch gate closed and read back | {gate['at_utc']} — CLOSED |
| Registered owned-process sweep | {stop['at_utc']} — {json.dumps(actions)} |
| Goal pause plus immediate readback | {pause['at_utc']} — paused, same identity |
| Independent controller final receipt | {finish['at_utc']} |
| Actual model/controller absence check | {stamp} — all bound processes absent |

Reason: `{finish['reason']}`. TASK §7 permits bounded early mathematical freezing after actual different attacks, personal main synthesis and a nonleading allocation challenge. Those prerequisites are documented in REPORT and the mathematical disposition. This was not a six-hour timeout, quota target, provider limit, or assumption that a role's final reply stopped the Goal. The original clock was never reset.

The independent deadline controller, armed at the start of this activation, closed dispatch and read it back, inspected each registered task identity, and paused the original Goal through the supported status-only `thread/goal/set` interface followed by `thread/goal/get`. Same thread, creation identity and unchanged objective were checked. A separate tools.get_goal return also confirms paused. No database, shared permission or other-project service was changed.

All research/review stages had already completed, except C002's earlier explicitly interrupted stage. A pre-close current process check found no R015 native model wrapper or MCP server still running; the post-close check independently found none. The controller's own two Python processes and its isolated stdio app-server client were then confirmed absent. The stop receipt preserves every registered PID observation and any safe identity refusal, rather than treating a reused PID as our task.

Local stopping is evidenced. Provider-side cancellation of the earlier interrupted C002 remains UNKNOWN because no native provider cancellation receipt exists. No further research, review, R016, memory/search retry, whole-problem verifier, or Lean job was launched after this mathematical freeze.

Mathematical fixed publication: `{pub['commit']}` on `root/cb2d-r015-20261021`, {back['file_count']} files read back with exact original bytes. This control seal is a separate incremental archive. Its own final commit and remote readback are in `delivery/CONTROL_SEAL_006_PUBLICATION.json` and `delivery/CONTROL_SEAL_006_REMOTE_READBACK.json`; a receipt necessarily produced after the commit is retained locally, not claimed to be contained in that same commit.

Evidence: runtime/EARLY_CLOSE_REQUEST.json; runtime/DEADLINE_GATE_READBACK.json; runtime/DEADLINE_OWNED_STOP.json; runtime/DEADLINE_GOAL_PAUSE_READBACK.json; runtime/GOAL_TOOL_FINAL_PAUSED_READBACK.json; runtime/WATCHDOG_FINISHED.json; runtime/PRE_CLOSE_MODEL_ABSENCE_006.json; runtime/POST_CLOSE_PROCESS_READBACK_006.json; runtime/production_goal_rpc/STOP.json. Complete local interface logs are preserved. Old rounds and all protection items remain subject to the unchanged-entry-byte checks in each publication isolation receipt.
'''
target=root/'CONTROL_STOP.md';assert not target.exists();target.write_text(text,encoding='utf-8')
names=['CONTROL_STOP.md','runtime/EARLY_CLOSE_REQUEST.json','runtime/DEADLINE_GATE_READBACK.json','runtime/DEADLINE_OWNED_STOP.json','runtime/DEADLINE_GOAL_PAUSE_READBACK.json','runtime/GOAL_TOOL_FINAL_PAUSED_READBACK.json','runtime/WATCHDOG_FINISHED.json','runtime/WATCHDOG_LAUNCH.json','runtime/WATCHDOG_ARMED.json','runtime/DISPATCH_GATE.json','runtime/PRE_CLOSE_MODEL_ABSENCE_006.json','runtime/POST_CLOSE_PROCESS_READBACK_006.json','runtime/production_goal_rpc/PROCESS.json','runtime/production_goal_rpc/STOP.json','runtime/finalize_control_006.py','delivery/FINAL_MATH_005_PUBLICATION.json','delivery/FINAL_MATH_005_REMOTE_READBACK.json','delivery/FINAL_MATH_005_ISOLATION.json','runtime/FINAL_MATH_005_COMMIT_RETURN.json','runtime/FINAL_MATH_005_PUSH_RETURN.json','runtime/FINAL_MATH_005_INDEX_BYTE_AUDIT.json']
selected=[]
for name in names:
 q=root/name;assert q.is_file(),name;selected.append(q)
for q in runtime.glob('PAUSE_*'):
 if q.is_file():selected.append(q)
log=runtime/'production_goal_rpc/RPC.jsonl';assert log.is_file()
put(root/'delivery'/f'{tag}_EVIDENCE_BOUNDARY.json',{'at_utc':stamp,'control_log_retained_locally':{'path':log.relative_to(root).as_posix(),'bytes':log.stat().st_size,'sha256':hashlib.sha256(log.read_bytes()).hexdigest()},'raw_pause_and_readback_returns_public':'runtime/DEADLINE_GOAL_PAUSE_READBACK.json','new_mathematics_or_model_jobs':False,'same_goal_paused':True,'other_projects_untouched':True})
selected.append(root/'delivery'/f'{tag}_EVIDENCE_BOUNDARY.json')
put(runtime/f'{tag}_SELECTION.json',{'at_utc':stamp,'paths':sorted({q.relative_to(repo).as_posix() for q in selected})})
print(json.dumps({'at_utc':stamp,'same_goal_paused':True,'models_and_controllers_absent':True,'selected_control_files':len(selected),'math_commit':pub['commit']}))
