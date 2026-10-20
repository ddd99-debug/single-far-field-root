"""Archive actual finished R014 control receipts; never start/resume/stop a model."""
from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
def read(n):return json.loads((R/n).read_text(encoding='utf-8'))
def put(p,o):
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def text(name,s):
 with (ROOT/name).open('x',encoding='utf-8',newline='\n') as f:f.write(s.rstrip()+'\n')
clock=read('RUN_CLOCK.json');gate=read('DEADLINE_GATE_READBACK.json')
stop=read('DEADLINE_OWNED_STOP.json');pause=read('DEADLINE_GOAL_PAUSE_READBACK.json')
finished=read('WATCHDOG_FINISHED.json');outer=read('GOAL_TOOL_FINAL_READBACK.json')
proc=read('FINAL_OWNED_PROCESS_READBACK.json')
assert gate['status']=='CLOSED' and finished['goal_status']=='paused'
goal=pause['readback']['goal']
assert goal['status']=='paused' and goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
assert goal['createdAt']==1792119497 and pause['identity_preserved']
assert proc['remaining_r014_model_or_watchdog_processes']==[]
assert read('production_goal_rpc/STOP.json')['only_owned_stdio_client']
completed=[]
for p in sorted((R/'dispatches').glob('*/COMPLETION.json')):
 j=json.loads(p.read_text());assert j['exit_code']==0 and j['final_exists']
 completed.append({'stage':p.parent.name,**j})
dispatch_count=len(list((R/'dispatches').glob('*/DISPATCH.json')))
assert len(completed)==dispatch_count
latest=max(x['at_utc'] for x in completed)
assert datetime.datetime.fromisoformat(latest)<=datetime.datetime.fromisoformat(clock['hard_end_utc'])
assert datetime.datetime.fromisoformat(pause['at_utc'])<=datetime.datetime.fromisoformat(clock['hard_end_utc'])
elapsed=(datetime.datetime.fromisoformat(pause['at_utc'])-datetime.datetime.fromisoformat(clock['t0_utc'])).total_seconds()
tag='FINAL_MATH_006';pub=json.loads((ROOT/'delivery'/f'{tag}_PUBLICATION.json').read_text())
remote=json.loads((ROOT/'delivery'/f'{tag}_REMOTE_READBACK.json').read_text())
assert remote['all_equal'] and remote['commit']==pub['commit']
actions={}
for item in stop['receipts']:actions[item['action']]=actions.get(item['action'],0)+1
summary={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'activation_id':clock['activation_id'],'t0_utc':clock['t0_utc'],'hard_end_utc':clock['hard_end_utc'],
 'closure_reason':finished['reason'],'gate_closed_at_utc':gate['at_utc'],
 'owned_stop_receipt_at_utc':stop['at_utc'],'owned_stop_actions':actions,
 'last_native_model_completion_utc':latest,'native_stages_all_completed':len(completed),
 'goal_pause_readback_at_utc':pause['at_utc'],'goal_status':'paused','identity_preserved':True,
 'elapsed_to_pause_seconds':elapsed,'remaining_research_time_reused':False,
 'whole_goal_completed':False,'provider_cancellation':stop['provider_cancellation'],
 'other_project_targets':stop['other_project_targets'],'math_commit':pub['commit'],
 'math_remote_files':remote['file_count'],'math_raw_readback_all_equal':True,
 'final_owned_model_processes':proc['remaining_r014_model_or_watchdog_processes']}
put(ROOT/'delivery/CONTROL_CLOSURE_SUMMARY.json',summary)
text('CONTROL_STOP.md',f"""# R014 actual control closure

Status: **CLOSED / same Goal PAUSED**, not Goal complete.
Recorded {summary['recorded_at_utc']}.

- Activation `{clock['activation_id']}`.
- T0 `{clock['t0_utc']}`; original six-hour hard end `{clock['hard_end_utc']}`.
- Final native mathematical completion: `{latest}`; all {len(completed)}
  dispatched stages have actual successful completion receipts.
- Final mathematics commit `{pub['commit']}`; all {remote['file_count']} changed
  files were read back as exact raw bytes at that fixed commit before closure.
- Reason `{finished['reason']}`: original main's mathematical CHECKPOINT after
  distinct actual attacks and nonauthor reconstruction; no new executable
  terminal input, not a quota/elapsed-time target or author-return rule.
- Gate closed and read back `{gate['at_utc']}`.
- Registered-owned stop inventory `{stop['at_utc']}`; actions `{actions}`.
- Same Goal paused and read back `{pause['at_utc']}`, attempt {pause['attempt']}.
  Same thread `01a142a2-c65a-7932-8fcb-cc05c5f7674b`, original objective and
  createdAt 1792119497 preserved. A separate outer get_goal readback is saved.
- Elapsed T0 to real pause: {elapsed:.3f} seconds. No clock reset or make-up time.
- Final process readback finds no R014 native model runner, exec model or
  watchdog still running. The watchdog's own stdio control client also exited.

The watchdog performed the gate, owned-process and Goal operations independently
of the mathematical main's final prose. It inspected registered process identity
and creation time; a reused unrelated PID is not a stopping target. Completed
stages are recorded as completed/absent, not relabelled cancelled.
Provider cancellation remains `{stop['provider_cancellation']}` where no
native cancellation receipt exists. No other project's process or Goal was targeted.

Exact evidence: runtime/DEADLINE_GATE_READBACK.json,
DEADLINE_OWNED_STOP.json, DEADLINE_GOAL_PAUSE_READBACK.json,
WATCHDOG_FINISHED.json, GOAL_TOOL_FINAL_READBACK.json,
FINAL_OWNED_PROCESS_READBACK.json and production_goal_rpc/RPC.jsonl,
PROCESS.json and STOP.json. The early request carries the mathematical reason.

No model research or review follows this closure. Only non-model incremental
archival and raw remote readback follow, at their own real timestamps.
Original problem remains open. No automatic R015, no three-dimensional or
Pharos activation, no old result or shared-service change.
""")
text('FINAL_DELIVERY.md',f"""# R014 fixed delivery

Mathematical outcome: **CHECKPOINT / D**. U/B/N and general N2/X2/X0/M/CB2D
remain open. No exact original-plane counterpair or certified near-root.
See REPORT.md and the original main's frozen MAIN006 disposition.

The strongest completed limited theorem is the nonrange of the complete real
Newton residual at actual unit-plane disks of radii 2/k,6/k. P005/P006 provide
a participating nonauthor full reconstruction and actual byte-identical replay.
The main's nonlinear projection/high-band additions remain author work.

Single decision: freeze/drop that exact Newton launch and unsupported nonlinear
extension; no automatic continuation.

Mathematical fixed commit: `{pub['commit']}` on
`root/cb2d-r014-20261020`; raw fixed-commit readback matched all
{remote['file_count']} committed files. Control was then actually closed:
same Goal paused/read back `{pause['at_utc']}`, no owned model work remains.
CONTROL_STOP.md and delivery/CONTROL_CLOSURE_SUMMARY.json contain exact times.

This control packet is archived in a following fixed commit. Its own
PUBLICATION/REMOTE_READBACK receipt is generated after that commit; the final
receipt remains locally available rather than claiming a self-referential
commit can contain its own future readback. Earlier complete receipts are
included in this archive. Task input MANIFEST is not overwritten.

The first upload of the fixed math commit failed with an actual Git
curl 65 / rewind-rpc-post-data return. The remote branch was then read
at its previous commit. A same-commit non-force retry used a command-only
HTTP post buffer, without changing persistent/shared Git configuration.
Original failure and successful retry receipts are both retained. No
successful publication is backdated to the failed upload.

Only R014 additions are staged. All protected old-round/recovery bytes are
rechecked against actual entry, including pre-existing modifications.
Historical memory/search refusals and missing records are not rewritten.
""")
selected=[ROOT/'CONTROL_STOP.md',ROOT/'FINAL_DELIVERY.md',ROOT/'delivery/CONTROL_CLOSURE_SUMMARY.json']
for name in ['EARLY_CLOSE_REQUEST.json','DEADLINE_GATE_READBACK.json','DEADLINE_OWNED_STOP.json','DEADLINE_GOAL_PAUSE_READBACK.json','WATCHDOG_FINISHED.json','GOAL_TOOL_FINAL_READBACK.json','FINAL_OWNED_PROCESS_READBACK.json','finalize_control_packet.py','DISPATCH_GATE.json','RUN_CLOCK.json','WATCHDOG_ARMED.json']:
 selected.append(R/name)
for pattern in ['PAUSE_PENDING*.json','PAUSE_FAILED_*.json']:
 selected.extend(p for p in R.glob(pattern) if p.is_file())
selected.extend(p for p in (R/'production_goal_rpc').iterdir() if p.is_file())
selected.extend(p for p in R.glob('FINAL_MATH_006_*') if p.is_file())
selected.append(R/'resume_publication_006.py')
for suffix in ['PUBLICATION.json','REMOTE_READBACK.json','REMOTE_READBACK_001.json','CONTENT_MANIFEST.json','ISOLATION.json']:
 selected.append(ROOT/'delivery'/f'{tag}_{suffix}')
for p in (R/'owned').glob('*.json'):selected.append(p)
assert all(p.is_file() for p in selected)
put(R/'CONTROL_CLOSEOUT_007_SELECTION.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(p.relative_to(REPO).as_posix() for p in selected)),'scope':'Actual independent closure and final math fixed-commit raw readback; no new mathematics.'})
print(json.dumps(summary,ensure_ascii=False))
