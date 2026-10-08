"""Final evidence-only seal. No mathematics, model request, Goal or Git action."""
from pathlib import Path
import hashlib,json,shutil
from datetime import datetime,timezone
W=Path.cwd().resolve();R=W/'results/c018_topology/T035'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def put(name,obj):
 p=R/name;assert not p.exists(),str(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not (R/'FINAL_READY.json').exists()
assert not (R/'CHECKSUMS.json').exists()
roles=read(R/'ROLE_REGISTRY.json');assert len(roles['roles'])==5
for v in roles['roles']:
 c=read(R/v['close_return']);assert isinstance(c['previous_status'],dict) and 'completed' in c['previous_status']
 assert sha(R/v['close_return'])==v['close_return_sha256']
checks=[]
for name in ['review_packet001','review_packet002']:
 p=R/name;b=read(p/'FROZEN_BINDING.json')
 for f in b['files']:
  q=p/f['path'];assert q.stat().st_size==f['bytes'] and sha(q)==f['sha256'],str(q)
 checks.append({'packet':name,'binding_sha256':sha(p/'FROZEN_BINDING.json'),'bound_files':len(b['files']),'unchanged':True})
for role in ['R1','R2']:
 p=R/'reviews'/role;b=read(p/'INITIAL_REPORT_BINDING.json');assert sha(p/'INITIAL_REPORT.md')==b['sha256']
 checks.append({'review':role,'initial_report_sha256':b['sha256'],'unchanged':True})
assert sha(R/'PROOF.md')==sha(R/'review_packet002/PROOF.md')
assert sha(R/'STATEMENT.md')==sha(R/'review_packet002/STATEMENT.md')
# Exact current inputs and ordinary local memory records are privately archivable.
copies=[]
refs=W/'data/c018_topology/T035.refs'
sourcefiles=[W/'data/c018_topology/T035.md']+[p for p in sorted(refs.rglob('*')) if p.is_file()]
for src in sourcefiles:
 rel=src.relative_to(W/'data/c018_topology')
 dest=R/'input_refs'/rel;assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
 copies.append({'source':src.relative_to(W).as_posix(),'copy':dest.relative_to(R).as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest),'read_scope':'See READ_SCOPE_AND_SOURCE_BINDINGS; copying is not semantic review'})
for src in sorted((W/'memory/c018_topology/T035').glob('*')):
 if src.is_file():
  dest=R/'local_memory_snapshot'/src.name;assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
  copies.append({'source':src.relative_to(W).as_posix(),'copy':dest.relative_to(R).as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest),'kind':'ordinary_append_only_local_record_not_MCP'})
put('FINAL_SOURCE_COPY_BINDINGS.json',copies)
lineage=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted((R/'prompt_lineage').iterdir()) if p.is_file()]
put('REQUEST_FINAL_INVENTORY.json',{'timestamp_utc':datetime.now(timezone.utc).isoformat(),'all_visible_lineage_files':lineage,'native_children_issued_completed_closed':[5,5,5],'owned_verifier_issued_returned_pending':[0,0,0],'owned_pending_roles':[],'global_or_legacy':'UNKNOWN_UNTOUCHED','seal_command_receipt':'SEAL_RETURN.json and actual tool return; no files written after FINAL_READY'})
put('SAFE_PROCESS_RECORD.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),'all_owned_roles_completed_then_normally_closed':True,'close_receipts_verified':5,'pending_owned_proof_or_computation':[],'owned_verifier_requests':[],'global_legacy_queue':'UNKNOWN','unknown_handle_actions':0,'Goal_Git_config_service_account_actions':0,'original_goal_reference':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','goal_control_state':'ROOT-supplied paused;no mathematical-lead activation/resume/pause call','safe_for_main_normal_return':True})
local=read(R/'LOCAL_ONLY_INVENTORY_001.json'); excluded={v['path'] for v in local['items']}
for v in local['items']:assert sha(R/v['path'])==v['sha256']
put('SEAL_RETURN.json',{'checked_utc':datetime.now(timezone.utc).isoformat(),'validation_checks':checks,'all_checks_passed':True,'normal_closed_owned_roles':5,'independent_initial_reports':2,'scope':'CERTIFIED_NUMERIC fixed calibration only;CB_SC_UNRESOLVED','tool_exit_status':'observed separately in actual exec return;this file is written before normal script exit','no_new_math_or_model_request':True})
excluded_manifest={'CHECKSUMS.json','CHECKSUMS.sha256','FINAL_READY.json'}
entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file():
  rel=p.relative_to(R).as_posix()
  if rel not in excluded and rel not in excluded_manifest:entries.append({'path':rel,'bytes':p.stat().st_size,'sha256':sha(p)})
put('CHECKSUMS.json',{'logical_stage':'CB-PHASE-CERT-01','problem_id':'c018_topology/T035','files':entries,'LOCAL_ONLY_excluded_paths':sorted(excluded),'self_and_final_marker_excluded':sorted(excluded_manifest),'scope':'all archivable current T035 outputs;localonly inventory retains excluded hashes'})
(R/'CHECKSUMS.sha256').write_text(''.join(f[ 'sha256']+'  '+f['path']+'\n' for f in entries),encoding='utf-8')
for f in entries:
 p=R/f['path'];assert p.stat().st_size==f['bytes'] and sha(p)==f['sha256']
ready={'logical_stage':'CB-PHASE-CERT-01','problem_id':'c018_topology/T035','same_native_goal_reference':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','created_utc':datetime.now(timezone.utc).isoformat(),'safe_to_pause':True,'main_can_return_normally':True,'goal_resume_or_pause_performed_by_lead':False,'Goal_and_private_archive_owner':'ROOT','terminal_verdict':'CERTIFIED_NUMERIC','scope':'fixed actual positive transverse phase and finite growth calibration only','CB':'UNRESOLVED','SC':'UNRESOLVED','Theta':'352<Theta<353','K4':'K4<4940','finite_growth':'>=88tau²/k² on0<tau²<=2/5','new_matched_state_or_range':'NONE','all_owned_roles_completed_and_normally_closed':True,'normal_closed_roles':5,'owned_pending':0,'owned_verifier_calls':0,'service':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','global_legacy_queue':'UNKNOWN_UNTOUCHED','automatic_next_stage':False,'frozen_packet002_binding_sha256':sha(R/'review_packet002/FROZEN_BINDING.json'),'R1_initial_sha256':sha(R/'reviews/R1/INITIAL_REPORT.md'),'R2_initial_sha256':sha(R/'reviews/R2/INITIAL_REPORT.md'),'RESULT_sha256':sha(R/'RESULT.md'),'CHECKSUMS_json_sha256':sha(R/'CHECKSUMS.json'),'CHECKSUMS_sha256_file_sha256':sha(R/'CHECKSUMS.sha256'),'archivable_files_bound':len(entries),'LOCAL_ONLY_files':len(excluded),'hard_end_unchanged':'2026-10-08T07:35:53Z'}
put('FINAL_READY.json',ready)
print(json.dumps({'status':'SEALED_READY','FINAL_READY_sha256':sha(R/'FINAL_READY.json'),'created_utc':ready['created_utc'],'archivable_files':len(entries),'LOCAL_ONLY_files':len(excluded),'all5roles_normally_closed':True},ensure_ascii=False))
