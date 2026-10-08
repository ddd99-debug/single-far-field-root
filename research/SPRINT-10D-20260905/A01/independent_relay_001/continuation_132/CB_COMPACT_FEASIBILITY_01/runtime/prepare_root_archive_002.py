"""Prepare exact ROOT records only after actual native completion and supported pause.
No network, model, Git, configuration or Goal mutation. No inherited semantic verdict.
ROOT_FINAL_DECISION.json must be written by ROOT after complete actual cold-report reading.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T037'
H=B/'runtime/publication'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
BASE='4c91b836ce3a5308da2066da9ff28c4045c95fd3'
STAGE='continuation_132/CB_COMPACT_FEASIBILITY_01'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda f:json.loads(f.read_bytes())
now=lambda:datetime.now(timezone.utc).isoformat()
def save(f,obj):
 assert not f.exists(),str(f)
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def text(f,s):
 assert not f.exists(),str(f)
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text(s.rstrip()+'\n',encoding='utf-8',newline='\n')
def row(f,name):
 raw=f.read_bytes()
 return {'path':name,'bytes':len(raw),'sha256':sha(raw)}
sys.path.insert(0,str(H))
from cb_compact_feasibility_01_contract import privacy_guard
class Guard:
 @staticmethod
 def need(ok,msg):
  if not ok:raise AssertionError(msg)
def safe(f,raw):
 raw.decode('utf-8');assert b'\0' not in raw and len(raw)<=1000000,str(f)
 privacy_guard(Guard,f,raw)

actual=load(B/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json')
assert actual['thread']['id']==N
assert actual['latestTurn']['id']=='01a11bc0-0df8-7743-8bbd-7644648ac953'
assert actual['latestTurn']['status']=='completed' and actual['latestTurn'].get('error') is None
close=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
assert close['same_goal_native']==N and close['Goal_status']=='paused'
assert close['old_Goal_unchanged_paused'] and close['objective_and_createdAt_preserved']
ready=load(P/'FINAL_READY.json')
assert ready['problem_id']=='c018_topology/T037' and ready['same_native_goal']==N and ready['safe_to_pause'] and ready['all_owned_roles_completed_normally_closed'] and ready['owned_pending_requests']==0
assert datetime.now(timezone.utc)<datetime(2026,10,8,16,27,3,tzinfo=timezone.utc)
assert len((B/'input/TASK.md').read_bytes())==11808
assert sha((B/'input/TASK.md').read_bytes())=='683ecf136846acb862c0332fd5d271cffc6b7a2b8e709e57537086622edde04a'
assert sha((B/'input/MANIFEST.json').read_bytes())=='bc94e0f0a64102e64ac63a8e78cd30f52d7180a6c7e816c289700eaeba362034'
decision=load(B/'ROOT_FINAL_DECISION.json')
assert decision['reviewed_by']=='root_adjudicator' and decision['CB']=='UNRESOLVED' and decision['SC']=='UNRESOLVED'
assert decision['source_privacy_reviewed'] and decision['all_current_stage_owned_roles_closed']
assert decision['cold_reports_actually_read'] and decision['no_service_or_formal_verdict_invented']
for bind in decision['exact_adopted_bindings']:
 f=P/bind['path'];raw=f.read_bytes()
 assert len(raw)==bind['bytes'] and sha(raw)==bind['sha256'],bind['path']
for receipt in decision['actual_close_receipts']:
 f=P/receipt['path'];raw=f.read_bytes()
 assert len(raw)==receipt['bytes'] and sha(raw)==receipt['sha256'],receipt['path']

protected=load(B/'runtime/PROTECTED_NATIVE_T036_001.json')
prior=Path(protected['native_original_root'])
assert {f.relative_to(prior).as_posix() for f in prior.rglob('*') if f.is_file()}=={r['path'] for r in protected['all_files_byte_bindings']}
for r in protected['all_files_byte_bindings']:
 raw=(prior/r['path']).read_bytes();assert len(raw)==r['bytes'] and sha(raw)==r['sha256'],r['path']
save(B/'runtime/ROOT_PROTECTED_RECHECK_001.json',{'at':now(),'protected_native':'T036','files_checked':len(protected['all_files_byte_bindings']),'all_original_files_unchanged':True,'old_mathematics_rerun':False})

docs=decision['root_documents']
for name,body in docs.items():
 f=B/name;assert f.resolve().is_relative_to(B.resolve());text(f,body)
save(B/'SESSION_BINDING.json',{'stage':'CB-COMPACT-FEASIBILITY-01','same_topology_goal':N,'same_native_main':N,'actual_turn':actual['latestTurn'],'native_final_ready':row(P/'FINAL_READY.json','topology_T037/FINAL_READY.json'),'actual_supported_pause':close,'Goal_resume_performed':False,'new_Goals':0,'new_top_level_contexts':0,'global_requests':'UNKNOWN_UNTOUCHED','automatic_next_batch':False})
save(B/'ROOT_ADJUDICATION.json',{k:v for k,v in decision.items() if k not in {'root_documents','issue_comment_template'}})

allowed={'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
selected=[];local=[];projections=[]
for f in sorted(P.rglob('*')):
 if not f.is_file():continue
 rel=f.relative_to(P).as_posix();rr=row(f,rel)
 if any(s.lower() in {'logs','sources','downloads','local_only','public_local_only','__pycache__'} for s in f.relative_to(P).parts):
  rr['reason']='Raw retrieval/source/runtime directory retained locally and bound; complete carrying math and source provenance remain in frozen packet and separate scope records.';local.append(rr)
 elif f.suffix.lower() not in allowed:
  rr['reason']='Raw JSONL/runtime extension excluded by unchanged privacy guard; retained locally and hash-bound.';local.append(rr)
  if rel in decision.get('pure_metadata_jsonl_projections',[]):
   raw=f.read_bytes();entries=[json.loads(s) for s in raw.decode('utf-8').splitlines() if s.strip()]
   dest=B/'math_execution_projections'/(rel.replace('/','__')+'.json')
   save(dest,{'source_native_path':rel,'source_bytes':len(raw),'source_sha256':sha(raw),'projection':'PARSED_ARRAY_OF_ACTUAL_MATHEMATICAL_EVENT_METADATA','raw_original_local_only':True,'entries':entries})
   safe(dest,dest.read_bytes());projections.append(dest.relative_to(B).as_posix())
 else:safe(f,f.read_bytes());selected.append(rr)
save(B/'runtime/ROOT_NATIVE_SOURCE_AUDIT_001.json',{'at':now(),'native_selected':len(selected),'local_only':local,'all_selected_checked_by_unchanged_privacy_guard':True,'hashes_not_semantic_proof':True})

text(H/'ISSUE_COMMENT_TEMPLATE.md',decision['issue_comment_template'])
roots=list(docs)+['SESSION_BINDING.json','ROOT_ADJUDICATION.json','ROOT_FINAL_DECISION.json','CURRENT_GOAL_OBJECTIVE.md']
extra=[]
publication_allowed={'cb_compact_feasibility_01_contract.py','curate_private_stage_001.py','curate_private_stage_002.py','publish_private_ref.py','review_exact_whitespace.py','read_snapshot.py','SNAPSHOT_RECEIPT.json','post_archive_goal_readback_001.py'}
for directory in ('input','prompt_lineage','math','runtime'):
 for f in sorted((B/directory).rglob('*')):
  if not f.is_file():continue
  rel=f.relative_to(B).as_posix()
  if any(p.startswith('operation_') for p in f.relative_to(B).parts):continue
  if f.name in {'SNAPSHOT.json','LOCAL_STATUS.z'} or 'PRIVATE' in f.name:continue
  if rel.startswith('runtime/publication/') and f.name not in publication_allowed:continue
  if f.suffix.lower() not in allowed:continue
  safe(f,f.read_bytes());extra.append(rel)
extra+=projections
extra+=['ROOT_READING_SCOPE_001.md','ROOT_INTERIM_SCOPE_TEST_002.md','ROOT_INTERIM_SCOPE_TEST_003.md']
copies=[]
for name,archive in [('T037.md','input_binding/NATIVE_PROBLEM.md'),('T037.refs','input_binding/NATIVE_REFERENCES.txt')]:
 f=R/'continuation_097/native/generation/data/c018_topology'/name
 rr=row(f,archive);copies.append({'source':str(f),'archive':archive,'bytes':rr['bytes'],'sha256':rr['sha256']})
save(H/'ROOT_FINAL_MANIFEST.json',{'baseline':BASE,'stage':STAGE,'native_results':str(P),'native_id':N,'native_final_stage':'CB-COMPACT-FEASIBILITY-01','final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'selected_native_files':selected,'local_only_native_files':local,'extra_exact_copies':copies,'root_documents':roots,'extra_stage_files':sorted(set(extra))})
print(json.dumps({'status':'ROOT_FINAL_RECORDS_READY','native_selected':len(selected),'native_local_only':len(local),'extra_stage_files':len(set(extra)),'actual_goal_paused_at':close['at'],'CB':'UNRESOLVED','SC':'UNRESOLVED'}))
