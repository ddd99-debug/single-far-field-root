"""Attach project-scoped operational evidence after the native delivery has frozen."""
from pathlib import Path
import datetime as dt, hashlib, json, shutil
OPS=Path('/home/ddd/src/Pharos/runtime/ops/20261010T153933Z')
S=json.loads((OPS/'stage.json').read_text())
P=Path(S['project_dir']); D=Path(S['worktree'])/S['archive_relative_path']
def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert (P/'FINAL_READY.json').exists() and (OPS/'STOPPED.json').exists()
assert json.loads((OPS/'native-goal-post-stop.json').read_text())['after']['goal']['status']=='paused'
assert json.loads((OPS/'runtime-final-readback.json').read_text())['local_shutdown_confirmed']
old_capacity=json.loads((OPS/'observed-model-capacity.json').read_text())
intervals=old_capacity['builtin_intervals']
timeline=[]
for f in sorted(OPS.glob('*.json')):
 try: obj=json.loads(f.read_text())
 except (ValueError,UnicodeError): continue
 if not isinstance(obj,dict) or obj.get('project')!=S['project'] or not isinstance(obj.get('processes'),list) or not obj.get('at'):continue
 at=dt.datetime.fromisoformat(obj['at'])
 models=[]
 for proc in obj['processes']:
  args=proc.get('args',[])
  if args and Path(args[0]).name=='codex' and 'app-server' not in args:
   cwd=Path(proc['cwd']); actor=str(cwd.relative_to(P)) if cwd.is_relative_to(P) else str(cwd)
   models.append({'pid':proc['pid'],'actor':actor})
 active=[x['actor'] for x in intervals if dt.datetime.fromisoformat(x['start'])<=at<dt.datetime.fromisoformat(x['end'])]
 timeline.append({'at':obj['at'],'source':f.name,'native_model_processes':models,'active_builtin_exceptions':active,'total_observed_and_interval_adjusted':len(models)+len(active)})
timeline.sort(key=lambda x:x['at'])
capacity={k:v for k,v in old_capacity.items() if k not in ['at','samples','peak_sampled_count','over_limit_samples','timeline']}
capacity.update(at=now(),samples=len(timeline),peak_sampled_count=max(x['total_observed_and_interval_adjusted'] for x in timeline),over_limit_samples=[x for x in timeline if x['total_observed_and_interval_adjusted']>4],timeline=timeline)
write(OPS/'observed-model-capacity-final.json',capacity)
assert not capacity['over_limit_samples']
names=[
 'stage.json','doctor-before-launch.json','actual-actor-runtime-settings.json',
 'runtime-cli-observation.json','builtin-agent-control-audit.json',
 'watchdog-boundary-adjustment.json','observed-model-capacity-final.json',
 'control-events.jsonl','final-review-session-provenance-initial.json',
 'first-independent-review-readback.json','fact-mechanical-audit.json',
 'staged-input-readback.json','final-math-freeze-audit.json',
 'standard-source-freeze-audit.json','delivery-final-audit.json',
 'human-report-pdf-qa.json','native-goal-api-preflight.json',
 'native-goal-script-readback.json','native-goal-pause.json','native-goal-post-stop.json',
 'goal-sqlite-paused-readback.json','runtime-final-readback.json','STOPPED.json',
 'WATCHDOG_DONE','ownership-pre-final-stop.json','before-full-stop.json',
 'after-full-stop.json','after-full-stop-recheck.json','stopped-recheck-before-archive.json',
 'git-publish-preflight.json','protected-refs-before.txt',
 'stage_control.py','archive_stage.py','audit_facts.py','native_goal_control.py','finalize_archive.py'
]
copied=[]
for name in names:
 src=OPS/name;dst=D/'ops'/name
 assert src.is_file()
 dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())
 copied.append({'source':'ops/'+name,'archive':str(dst.relative_to(D)),'sha256':sha(dst)})
for src in sorted((OPS/'fact-readbacks').glob('*.json')):
 dst=D/'ops/fact-readbacks'/src.name;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())
 copied.append({'source':str(src.relative_to(OPS)),'archive':str(dst.relative_to(D)),'sha256':sha(dst)})
protocol_names=['ThreadGoal.ts','ThreadGoalGetParams.ts','ThreadGoalGetResponse.ts','ThreadGoalSetParams.ts','ThreadGoalSetResponse.ts','ThreadGoalStatus.ts']
for name in protocol_names:
 src=OPS/'protocol-01534/v2'/name;dst=D/'ops/native-api-protocol/v2'/name
 dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())
 copied.append({'source':str(src.relative_to(OPS)),'archive':str(dst.relative_to(D)),'sha256':sha(dst)})
actor_logs=[
 ('sub8','subagents/sub8/logs/20261011T020233.log','01a126fb-20fe-7530-9a40-751d21e8aa77',1),
 ('sub9','subagents/sub9/logs/20261011T020239.log','01a126fb-3886-72a2-83da-16ae5eba3941',1),
 ('sub10','subagents/sub10/logs/20261011T021705.log','01a12708-6f78-7ab2-9310-33cf71fc9a99',0),
 ('sub11','subagents/sub11/logs/20261011T023610.log','01a12719-e6ff-7862-a77c-f843381f9b9b',0),
 ('reporter','reporter/logs/20261011T022328.log','01a1270e-460a-7310-bdff-65469b8d6d08',0),
]
log_records=[]
for actor,rel,sid,credit in actor_logs:
 src=P/rel; dst=D/'evidence/actor_stdout'/actor/src.name
 data=src.read_bytes()
 assert sid.encode() in data
 dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data)
 log_records.append({'actor':actor,'session_id':sid,'source':rel,'archive':str(dst.relative_to(D)),'bytes':len(data),'sha256':sha(dst),'complete_stdout_bytes':True,'final_review_credit':credit})
write(D/'ops/ACTOR_STDOUT_PROVENANCE.json',{'at':now(),'logs':log_records,'exclusions':'No auth/config/session homes or private local_memory copied.'})
write(D/'ops/OPS_EVIDENCE_COPY_MANIFEST.json',{'at':now(),'files':copied})
state=json.loads((D/'STATE_DELTA.json').read_text())
state['runtime'].update(main='STOPPED',goal='PAUSED_BY_ACTUAL_NATIVE_API_AND_READ_BACK',full_project_pause_and_shutdown='CONFIRMED_LOCALLY',non_model_services='Project verifier/monitor stopped; index unconfigured; no owned residual process or port8191 listener',goal_readback='ops/native-goal-post-stop.json',process_readback='ops/runtime-final-readback.json',ops_watchdog='EXITED; WATCHDOG_DONE marker present',auto_resume_prevention='Native project tmux session removed; installed keep-mains only sends resume to an existing stalled pane and does not recreate missing sessions',new_epoch_started=False)
state['native_helper_exceptions']['sanitized_original_start_control_events']='ops/builtin-agent-control-audit.json'
state['archive'].update(commit=None,push='PENDING_FIRST_PUSH',remote_per_file_readback='PENDING_FRESH_REMOTE_FETCH',canonical_promotion='NOT_PERFORMED',native_delivery_originals='evidence/project/delivery/')
state['ops_completed_at_utc']=now()
write(D/'STATE_DELTA.json',state)
result=(D/'RESULT.md').read_text()
old='交付准备好后由 ops 执行独立分支归档、推送、远端逐文件回读、真实 Goal 暂停及项目范围停止。主会话没有执行这些外部动作，也没有把仍未解决的数学 Goal 标为 complete。实际归档及运行终态以 ops 的记录为准。'
new='原始主会话交付快照保存在 evidence/project/delivery/。ops 已通过实际 native Goal 接口暂停本轮 Goal，并回读确认；本项目 main、authors、helpers、reporter、verifier/monitor 与阶段监督进程已退出，8191 无监听，未开启下一阶段。完整停止证据见 ops/runtime-final-readback.json。Git 归档及远端回读状态单独登记于 STATE_DELTA.json 和 OPS_COMPLETION.md；一般数学 Goal 未被标为 complete。'
assert old in result
(D/'RESULT.md').write_text(result.replace(old,new))
with (D/'ENVIRONMENT.md').open('a') as f:
 f.write('\n## Ops endpoint readback\n\nAt 2026-10-10T18:45:50Z the installed bundled Codex0.153.4 app-server accepted thread/goal/set with status paused for the exact existing project thread. Native get and separate read-only SQLite both confirmed paused. This control API is distinct from the main model tool schema; the earlier model-tool limitation is preserved in its original snapshot. No direct database update, model change or account change occurred. All project-local actors/services were stopped and repeatedly absent; own watchdog exited. See ops/native-goal-pause.json, ops/native-goal-post-stop.json and ops/runtime-final-readback.json. Provider-side cancellation is not independently observable.\n')
(D/'OPS_COMPLETION.md').write_text('''# Finite-stage operational completion

The mathematical terminal verdict is CHECKPOINT. Six scoped results received actual Pharos text acceptance and two fresh independent full reconstructions with the limitations in reviews/RESOLUTION.md. General N/X/CB/SC remain unresolved. No formalization, expert final review or worldwide novelty assessment was performed.

The exact native delivery and all frozen mathematical/source bytes are preserved. Original pre-ops RESULT/STATE_DELTA/ENVIRONMENT/checksum files are in evidence/project/delivery/. Root RESULT and STATE_DELTA receive only operational status changes; the native report remains a historical snapshot.

Real Goal pause used the installed, project-pinned native app-server interface after FINAL_READY. Actual responses, separate read-only database results and repeated physical process/service checks are under ops/. No new epoch was started. Local actor absence is verified; provider-side cancellation is not independently observable.

The complete actual sub8/sub9 stdout logs and report/session bindings are in evidence/actor_stdout/ and ops/ACTOR_STDOUT_PROVENANCE.json. Neither source helpers, built-in exceptions, comparison nor report-fidelity actors count as a final reviewer. The administrative acceptance-state exposure and detector reading note remain explicit.

Two built-in helper exceptions, original interruption/status evidence and the sampled capacity audit are preserved. The samples show no count above4; this is not continuous provider telemetry. Raw runtime counters are explained by reviews/RUNTIME_METRIC_READING_NOTE.md.

Only the authorized new stage tree is being archived on author/pharos-cb-uniqueness-20261010T153933Z. Push and a fresh remote per-file readback are pending at this initial payload snapshot. A later metadata commit will include the actual payload readback receipt. The final metadata commit's own readback receipt must remain external to avoid a self-referential commit hash.
''')
print(json.dumps({'capacity_samples':capacity['samples'],'peak_sampled_count':capacity['peak_sampled_count'],'over_limit_samples':len(capacity['over_limit_samples']),'ops_files':len(copied),'actual_actor_stdout_logs':len(log_records),'archive':str(D)}))
