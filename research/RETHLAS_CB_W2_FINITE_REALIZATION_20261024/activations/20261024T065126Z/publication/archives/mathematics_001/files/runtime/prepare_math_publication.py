from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1]
def get(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert get(A/'review/PUBLIC_RESPONSE_PARSED.json')['verdict']=='correct'
files={}
def add(p):
 assert p.is_file(),p
 s=p.relative_to(A).as_posix();files[s]={'source':s,'logical':s}
for d in ['input','reading']:
 for p in(A/d).rglob('*'):
  if p.is_file():add(p)
for p in(A/'native/author_001/results/W2').rglob('*'):
 if p.is_file():add(p)
for n in ['finalize_author.ps1','read_author.py','read_author.ps1','check_author_package.ps1','results/staged_002/READING_CURSOR.json','results/staged_002/PERSONAL_READ_RECEIPTS.jsonl','results/staged_002/AUTHOR_DELIVERED.jsonl']:
 add(A/'native/author_001'/n)
for role in ['history_001','history_002']:
 for p in(A/'native'/role/'results/staged_002').rglob('*'):
  if p.is_file() and p.suffix.lower()in['.md','.json','.jsonl','.sha256','.py','.ps1']:add(p)
for n in ['BOUND_SOURCE_INDEX.json','ADDITIONAL_CORE_INDEX.json']:
 add(A/'sources'/n)
for p in(A/'coordinator').iterdir():
 if p.is_file()and p.suffix in['.json','.md']:add(p)
add(A/'coordinator/review_packet_001/FROZEN_OBJECT.json')
for p in(A/'review').iterdir():
 if p.is_file():add(p)
for role in ['author_001','history_001','history_002','review_001']:
 for n in ['ACTUAL_DISPATCH.json','CAPABILITY_GATE.json','THREAD_START.json','TURN_START.json','RETURN.json','CLOSE.json','TOKEN_USAGE.json','PUBLIC_MESSAGES.jsonl','PROCESS_START.json']:
  p=A/'runtime'/role/n
  if p.is_file():add(p)
for n in ['START_GUARD.json','VERSION_BINDING.json','PROTECTED_GOALS_READONLY.json','QUOTA_START_OBSERVATION.json','QUOTA_END_OBSERVATION.json','OWN_PROCESS_OBSERVATION.json','PUBLIC_REVIEW_CAPABILITY.json','REVIEW_CAPABILITY_PLAN.json','PREMODEL_SETUP_CORRECTIONS.md','ROLE_REGISTRY.json','native_role_001.py','native_public_review.py','freeze_and_prepare_review_001.py','reconcile_w2_history.py','finalize_w2_math.py','finalize_w2_observations.py','prepare_math_publication.py']:
 add(A/'runtime'/n)
add(A/'publication/archive_w2_001.py');add(A/'RUN_CONTRACT.json')
roles=[];sums={'inputTokens':0,'cachedInputTokens':0,'cacheWriteInputTokens':0,'outputTokens':0,'reasoningOutputTokens':0,'totalTokens':0,'uncachedInputTokens':0}
for role in ['author_001','history_001','history_002','review_001']:
 u=get(A/'runtime'/role/'TOKEN_USAGE.json')['params']['tokenUsage']['total'];u['uncachedInputTokens']=u['inputTokens']-u['cachedInputTokens']
 for k in sums:sums[k]+=u.get(k,0)
 roles.append({'role':role,'visible_usage':u,'return':get(A/'runtime'/role/'RETURN.json')['turn']['status']})
save(A/'runtime/USAGE_LEDGER.json',{'at':datetime.now(timezone.utc).isoformat(),'roles':roles,'visible_native_total':sums,'outer_root_usage':'UNKNOWN_NOT_INCLUDED','account_weekly_delta_is_shared_not_task_attribution':True,'cached_input_is_not_zero_cost':True,'charge_or_currency':'UNKNOWN','reset_purchase_extra_api':False})
add(A/'runtime/USAGE_LEDGER.json')
save(A/'publication/PUBLISH_SELECTION.json',{'mathematical_status':'W2_FINITE_STEP_COMPLETE_RELATIVE_TO_EXPLICIT_INPUTS; INDEPENDENT_NATIVE_PUBLIC_CORRECT; NATIVE_REGISTRATION_BLOCKED; W3_OPEN; CB_UNRESOLVED','verdict':'W2_FINITE_STEP_PROVED_WITH_EXPLICIT_DEPENDENCY_SCOPE','files':list(files.values()),'excluded':'old immutable source long proofs; private transcripts, native memory, hidden instructions, credentials; other projects; unchanged checkout'})
print(json.dumps({'selected_paths':len(files),'selected_bytes':sum((A/f['source']).stat().st_size for f in files.values()),'native_visible_tokens':sums,'no_private_transcript_selected':True}))
