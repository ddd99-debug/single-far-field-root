from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
A=Path(__file__).resolve().parents[1]; R=A/'runtime'; G=A/'native/generation'; M=G/'results/c143'
old=R/'native_controller_001.py'; new=R/'native_controller_002.py'
assert not new.exists() and not (R/'controller_recovery_002').exists()
s=old.read_text(encoding='utf8')
s=s.replace("C=R/'runtime/controller';C.mkdir();O=G/'results/c143'", "C=R/'runtime/controller_recovery_002';C.mkdir();O=G/'results/c143'; PUB=O/'ops_recovery_002';PUB.mkdir(exist_ok=True)")
s=s.replace("def save(n,v):(C/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')", """def save(n,v):
 raw=json.dumps(v,ensure_ascii=False,indent=2)+'\\n';(C/n).write_text(raw,encoding='utf8')
 if n not in ('CONTROLLER_ERROR.json',):
  (PUB/(n+'.md')).write_text('# Native recovery record: '+n+'\\n\\n\u0060\u0060\u0060json\\n'+raw+'\u0060\u0060\u0060\\n',encoding='utf8')""")
s=s.replace("with (C/n).open('a',encoding='utf-8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\\n')", """with (C/n).open('a',encoding='utf-8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\\n')
 if n in ('RPC_REQUESTS_SAFE.jsonl','TURN_EVENTS.jsonl','QUOTA_LEDGER.jsonl','START_RETURNS.jsonl','METER_CONFIRMATIONS.jsonl','SERVER_REQUESTS.jsonl'):
  with (PUB/(n+'.md')).open('a',encoding='utf8') as f:f.write('\\n\u0060\u0060\u0060json\\n'+json.dumps(v,ensure_ascii=False)+'\\n\u0060\u0060\u0060\\n')""")
p1=s.index(" out=rpc('thread/start'")
p2=s.index(" seen=set()",p1)
block=""" assert not (R/'publication/FINAL_ARCHIVE_DONE.json').exists()
 assert not (R/'runtime/watchdog/HARD_STOP_RESULT.json').exists()
 regpath=R/'runtime/ROLE_REGISTRY.json'; registry=json.loads(regpath.read_bytes())
 assert registry['activation_id']==K['run_id'] and registry['native_verifications_inflight']==0
 authors=[x for x in registry['roles'] if x['role']=='author']; assert len(authors)==1
 role=authors[0]; tid=role['thread_id'];assert tid=='01a14290-ab93-7aa1-bce9-c3f8bd9f5060' and role['state']=='stopped'
 assert all(process_time(x['pid'])!=x['creation_time_100ns'] for x in role['owned_processes'])
 state=rpc('thread/read',{'threadId':tid,'includeTurns':True})['thread']
 assert state['id']==tid and Path(state['cwd'])==G
 assert state['turns'][-1]['status']=='interrupted' and state['turns'][-1]['id']=='01a14290-ac8a-7680-806f-ba477551d436'
 assert qr['resets_at']==K['week_resets_at']
 save('RECOVERY_BINDING.json',{'at':now(),'activation_id':K['run_id'],'thread_id':tid,'prior_turn_id':state['turns'][-1]['id'],'prior_status':'interrupted','T0_utc':K['T0_utc'],'hard_end_utc':K['hard_end_utc'],'new_activation':False,'goal_resumed':False,'same_week_confirmed':True})
 out=rpc('thread/resume',{'threadId':tid,'model':'gpt-6-astra','serviceTier':'priority','cwd':str(G),'config':{'model_reasoning_effort':'ultra'}})
 t=out['thread'];assert t['id']==tid
 assert out.get('model')=='gpt-6-astra' and out.get('reasoningEffort')=='ultra'
 role['state']='active';role['owned_processes'].append({'pid':p.pid,'creation_time_100ns':process_time(p.pid),'kind':'owned_author_app_server_recovery_002'})
 role['recovery_count']=1
 regpath.write_text(json.dumps(registry,indent=2)+'\\n',encoding='utf8')
 safe={k:out.get(k) for k in ('model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort')};safe['thread']={k:t.get(k) for k in ('id','status','cwd','modelProvider')}
 save('ACTUAL_THREAD_RESUME_PUBLIC.json',safe)
 start('ACTUAL_RECOVERY_PROMPT_002.txt')
 print(json.dumps({'state':'C143_SAME_ACTIVATION_RESUMED','thread_id':tid,'turn_id':turn,'T0_utc':K['T0_utc'],'hard_end_utc':K['hard_end_utc'],'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority'}),flush=True)
"""
s=s[:p1]+block+s[p2:]
s=s.replace(" seen=set()"," seen={f.name for f in (R/'runtime/commands').glob('*.json')}")
oldguard="   if qr['remaining_percent']<=K['quota_stop_remaining_percent'] or qr['ordinary_usage_allowed'] is False or qr['resets_at']!=K['week_resets_at']:stop_owned('RESOURCE_OR_EPOCH_BOUNDARY');break"
newguard="""   if qr['resets_at']!=K['week_resets_at']:
    first=qr; qr=quota()
    log('METER_CONFIRMATIONS.jsonl',{'at':now(),'first':first,'confirmation':qr,'same_original_epoch_on_confirmation':qr['resets_at']==K['week_resets_at'],'policy':'read-only immediate confirmation; no reset, no new period, no threshold change'})
   if qr['remaining_percent']<=K['quota_stop_remaining_percent'] or qr['ordinary_usage_allowed'] is False or qr['resets_at']!=K['week_resets_at']:stop_owned('CONFIRMED_RESOURCE_OR_EPOCH_BOUNDARY');break"""
assert oldguard in s;s=s.replace(oldguard,newguard)
compile(s,str(new),'exec');new.write_text(s,encoding='utf8')
pub=M/'ops_recovery_002';pub.mkdir(exist_ok=True)
shutil.copyfile(new,pub/'native_controller_002.py')
prompt="""Continue the SAME C143 activation and SAME native author thread after an externally interrupted turn. This is NOT a new stage, not a new T0, not a Goal resume. The interruption at 07:37:25 UTC was the nonmodel controller seeing a one-second quota reset-epoch fluctuation. Two independent read-only checks restored the original current-week epoch and confirmed ordinary usage allowed. Original turn status is interrupted, not completed; no verifier is in flight. Preserve all incident/failed tool records. Do not retry permissions or change configuration.

Original T0 2026-10-16T02:24:04.326263Z; hard end 2026-10-16T12:24:04.326263Z; priority freeze10:24, closeout11:54, latest fresh11:19. No extra time. User max3 active model roles including coordinator/author/verifier, max1 verifier in flight, no self-delegation, no C144, no old Goal or Pharos. Existing native tools/permissions and gpt-6-astra/ultra remain unchanged. All work only inside this native workspace. The activation-local watchdog already guards your newly registered app-server.

Resume exactly the mathematical checkpoint before interruption. Your existing journal030 gives the full tangent-flow principal-symbol obstruction; journal029 gives actual pure-plane differential radiation with a nonzero complete-wall defect; journal028 gives an exterior closed-past glancing footprint. Root read all three and independently checked the main formulas. These are AUTHOR_RESEARCH until actually reviewed. Packet005 acceptance remains confined to first source contact, not later branch identification or T_Q1.

First finish the previously requested coherent packet006: complete precise statement, proofs and carrying dependencies for these three specific method countertests; preserve whole-variable symbols, all sources, genuine original p, signed Green pairing, actual scopes, rational bounds, and the distinction between target z=2 versus root's separate eta=2 calculation. Include complete C048_P.md Appendix F when used; do not borrow old verdicts. Do not claim these are physical nonuniqueness counterexamples, actual solution singularities, failure of every continuation map, or T_Q1. Do not include old tangency exclusion as new; retain journal027 contribution correction.

Freeze SUBMITTED_STATEMENT_006.md, SUBMITTED_PROOF_006.md, DEPENDENCIES_006.md and REVIEW_READY_006.json according to the same complete file/bytes/SHA256 convention as005. The coordinator will launch the single native independent review; do not launch it yourself. Then continue meaningful actual quartic research within the original remaining window: either pay later source-cycle/branch identification from the same full physical germ, or derive a different genuine relative-zero-wall constraint on this same quartic field. A local correct is a checkpoint. Do not repeat already excluded full-product extension, universal elliptic pullback, or falsely label lack of proof as impossibility. Preserve current RESULT and RESUME accurate; publish only through coordinator.
"""
(A/'ACTUAL_RECOVERY_PROMPT_002.txt').write_text(prompt,encoding='utf8')
(pub/'ACTUAL_RECOVERY_PROMPT_002.md').write_text(prompt,encoding='utf8')
for p in (R/'controller_recovery_probe').glob('*.json'):
 (pub/(p.name+'.md')).write_text('# Read-only recovery check\\n\\n\u0060\u0060\u0060json\\n'+p.read_text(encoding='utf8')+'\\n\u0060\u0060\u0060\\n',encoding='utf8')
decision={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C143_20261016T022404Z','action':'resume same interrupted author thread within original clock','old_turn_completed':False,'old_goal_resumed':False,'new_activation':False,'cause':'single reset timestamp fluctuation 1792660291->1792660290; original epoch returned on independent read-only checks','remaining_quota_readonly':29,'quota_threshold_changed':False,'hard_end_changed':False,'old_controller_preserved':True,'recovery_code_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'backend_identity':'UNKNOWN; request configuration recorded','archive_policy':'safe metadata mirrored into math/ops_recovery_002; no private transcript'}
(pub/'RECOVERY_DECISION.json').write_text(json.dumps(decision,indent=2)+'\\n',encoding='utf8')
print(json.dumps(decision))

