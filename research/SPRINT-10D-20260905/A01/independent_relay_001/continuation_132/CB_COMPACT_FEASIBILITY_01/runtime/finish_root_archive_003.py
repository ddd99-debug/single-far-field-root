"""Finish partial ROOT metadata after the .refs directory/file schema error.
No retry of denied permissions: read only known regular files with existing
byte bindings, preserving original scripts and every already-created record.
No network, Git, model, policy/config or Goal mutation.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys
B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T037'
H=B/'runtime/publication'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def save(p,o):
 assert not p.exists(),str(p)
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def row(p,name):
 assert p.is_file(),str(p)
 b=p.read_bytes();return {'path':name,'bytes':len(b),'sha256':sha(b)}
sys.path.insert(0,str(H))
from cb_compact_feasibility_01_contract import privacy_guard
class Guard:
 @staticmethod
 def need(ok,msg):
  if not ok:raise AssertionError(msg)
def safe(p,b):
 b.decode('utf-8');assert b'\0' not in b and len(b)<=1000000
 privacy_guard(Guard,p,b)

assert not (H/'ROOT_FINAL_MANIFEST.json').exists()
assert not (H/'ALLOWLIST.json').exists()
assert datetime.now(timezone.utc)<datetime(2026,10,8,16,27,3,tzinfo=timezone.utc)
actual=load(B/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json')
assert actual['thread']['id']==N and actual['latestTurn']['status']=='completed' and actual['latestTurn']['error'] is None
close=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
assert close['same_goal_native']==N and close['Goal_status']=='paused' and close['old_Goal_unchanged_paused'] and close['objective_and_createdAt_preserved']
ready=load(P/'FINAL_READY.json')
assert ready['problem_id']=='c018_topology/T037' and ready['same_native_goal']==N and ready['safe_to_pause'] and ready['all_owned_roles_completed_normally_closed'] and ready['owned_pending_requests']==0
decision=load(B/'ROOT_FINAL_DECISION.json')
assert decision['reviewed_by']=='root_adjudicator' and decision['CB']=='UNRESOLVED' and decision['SC']=='UNRESOLVED' and decision['canonical_write'] is False
for key in ('source_privacy_reviewed','complete_evidence_and_failure_history_reviewed','minimal_historical_dependencies_reviewed','scope_and_prior_contribution_corrections_read','all_current_stage_owned_roles_closed','cold_reports_actually_read','no_service_or_formal_verdict_invented'):
 assert decision[key] is True,key
for r in decision['exact_adopted_bindings']+decision['actual_close_receipts']:
 assert row(P/r['path'],r['path'])==r
assert sha((B/'input/TASK.md').read_bytes())=='683ecf136846acb862c0332fd5d271cffc6b7a2b8e709e57537086622edde04a'
assert sha((B/'input/MANIFEST.json').read_bytes())=='bc94e0f0a64102e64ac63a8e78cd30f52d7180a6c7e816c289700eaeba362034'
protected=load(B/'runtime/PROTECTED_NATIVE_T036_001.json');prior=Path(protected['native_original_root'])
assert {f.relative_to(prior).as_posix() for f in prior.rglob('*') if f.is_file()}=={r['path'] for r in protected['all_files_byte_bindings']}
for r in protected['all_files_byte_bindings']:assert row(prior/r['path'],r['path'])==r
assert load(B/'runtime/ROOT_PROTECTED_RECHECK_001.json')['all_original_files_unchanged']
for name,body in decision['root_documents'].items():
 f=B/name;assert f.read_text(encoding='utf-8')==body.rstrip()+'\n';safe(f,f.read_bytes())
assert load(B/'ROOT_ADJUDICATION.json')=={k:v for k,v in decision.items() if k not in {'root_documents','issue_comment_template'}}
assert load(B/'SESSION_BINDING.json')['actual_supported_pause']==close
assert (H/'ISSUE_COMMENT_TEMPLATE.md').read_text(encoding='utf-8')==decision['issue_comment_template'].rstrip()+'\n'
failure={'at':datetime.now(timezone.utc).isoformat(),'operation':'prepare_root_archive_002.py','exit_code':1,'exception':'PermissionError [Errno 13] opening T037.refs as regular file','actual_object':'EXISTING_NATIVE_REFERENCE_DIRECTORY','diagnosis':'Preexisting adapter assumed a single .refs file; metadata and exact initial reference manifest show it is a directory. No approval or OS permission changed and the directory was not opened again as a file.','partial_records_preserved':True,'recovery':'New finish003 verifies already created records exactly, then inventories only existing regular reference files against NATIVE_INPUT_BINDING.','not_a_mathematical_rejection':True,'not_an_approval_bypass':True,'config_or_permission_changes':False,'native_frozen_writes':False}
save(B/'runtime/ROOT_FINAL_PREPARATION_ERROR_002.json',failure)
allowed={'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
selected=[];local=[]
for f in sorted(P.rglob('*')):
 if not f.is_file():continue
 rel=f.relative_to(P).as_posix();rr=row(f,rel)
 if any(s.lower() in {'logs','sources','downloads','local_only','public_local_only','__pycache__'} for s in f.relative_to(P).parts):
  rr['reason']='Raw retrieval/source/runtime directory retained locally and bound; complete carrying math and source provenance remain in frozen packet and separate scope records.';local.append(rr)
 elif f.suffix.lower() not in allowed:
  rr['reason']='Raw JSONL/runtime extension excluded by unchanged privacy guard; retained locally and hash-bound.';local.append(rr)
 else:safe(f,f.read_bytes());selected.append(rr)
old_audit=load(B/'runtime/ROOT_NATIVE_SOURCE_AUDIT_001.json')
assert old_audit['native_selected']==len(selected) and len(old_audit['local_only'])==len(local)
copies=[]
problem=R/'continuation_097/native/generation/data/c018_topology/T037.md'
rr=row(problem,'input_binding/NATIVE_PROBLEM.md');copies.append({'source':str(problem),'archive':rr['path'],'bytes':rr['bytes'],'sha256':rr['sha256']})
nativebind=load(B/'runtime/NATIVE_INPUT_BINDING.json')
assert len(problem.read_bytes())==nativebind['problem_bytes'] and sha(problem.read_bytes())==nativebind['problem_sha256']
refs=problem.with_suffix('.refs');assert refs.is_dir()
expected={r['reference_path']:r for r in nativebind['refs']}
files={f.relative_to(refs).as_posix():f for f in refs.rglob('*') if f.is_file()}
assert set(files)==set(expected)|{'INPUT_BINDING.json'}
for name,f in sorted(files.items()):
 raw=f.read_bytes();safe(f,raw)
 if name=='INPUT_BINDING.json':assert load(f)==nativebind
 else:
  r=expected[name];assert len(raw)==r['bytes'] and sha(raw)==r['sha256'] and Path(r['source']).read_bytes()==raw
 archive='input_binding/NATIVE_REFERENCES/'+name
 copies.append({'source':str(f),'archive':archive,'bytes':len(raw),'sha256':sha(raw)})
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
for f in sorted((B/'math_execution_projections').rglob('*.json')):safe(f,f.read_bytes());extra.append(f.relative_to(B).as_posix())
extra+=['ROOT_READING_SCOPE_001.md','ROOT_INTERIM_SCOPE_TEST_002.md','ROOT_INTERIM_SCOPE_TEST_003.md']
roots=list(decision['root_documents'])+['SESSION_BINDING.json','ROOT_ADJUDICATION.json','ROOT_FINAL_DECISION.json','CURRENT_GOAL_OBJECTIVE.md']
save(H/'ROOT_FINAL_MANIFEST.json',{'baseline':'4c91b836ce3a5308da2066da9ff28c4045c95fd3','stage':'continuation_132/CB_COMPACT_FEASIBILITY_01','native_results':str(P),'native_id':N,'native_final_stage':'CB-COMPACT-FEASIBILITY-01','final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'selected_native_files':selected,'local_only_native_files':local,'extra_exact_copies':copies,'root_documents':roots,'extra_stage_files':sorted(set(extra)),'refs_directory_schema_fix_record':'runtime/ROOT_FINAL_PREPARATION_ERROR_002.json'})
print(json.dumps({'status':'ROOT_FINAL_RECORDS_READY','native_selected':len(selected),'native_local_only':len(local),'exact_reference_copies':len(copies),'extra_stage_files':len(set(extra)),'CB':'UNRESOLVED','SC':'UNRESOLVED','new_network_model_Git_requests':0}))
