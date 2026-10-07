"""Freeze only a private candidate payload after explicit root source confirmation."""
from pathlib import Path
import hashlib,json,datetime,ast
R=Path(__file__).resolve().parent;B=R.parent.parent;W=B/'.runtime/generation';PID='relay001/continuation_016_mixed_lower'
H=lambda b:hashlib.sha256(b).hexdigest();J=lambda x:(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
F=R/'payload';assert not F.exists() and not (R/'FROZEN_PLAN.json').exists()
confirmation=json.loads((R/'ROOT_SOURCE_CONFIRMATION.json').read_bytes());assert confirmation['actual_root_confirmation_received'] is True
mixed=B/confirmation['source_path'];mb=mixed.read_bytes();assert len(mb)==confirmation['bytes'] and H(mb)==confirmation['sha256']
selection=json.loads((R/'DRAFT_SOURCE_SELECTION.json').read_bytes());assert len(selection['selected'])==32
original=B/'continuation_016/inputs/ORIGINAL_PROBLEM.md';orig=original.read_bytes();assert H(orig)=='a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3'
inputb=(R/'input.draft.md').read_bytes();assert inputb.startswith(orig)
syntax=json.loads((R/'POWERSHELL_SYNTAX_RECEIPT.json').read_bytes());launch=(R/'launch.template.ps1').read_bytes();assert syntax['parse_errors']==0 and syntax['launcher_executed'] is False and syntax['launcher_sha256']==H(launch)
for p in [W/'data'/f'{PID}.md',W/'data'/f'{PID}.refs',W/'logs'/PID,W/'results'/PID,W/'memory'/PID]:assert not p.exists(),p
files={};refs='data/'+PID+'.refs/';prep='logs/'+PID+'/preparation/'
def add(n,b):
 assert n not in files and not Path(n).is_absolute() and '..' not in Path(n).parts;b.decode('utf8');files[n]=b
rows=[]
for x in selection['selected']:
 p=Path(x['source_path']);b=p.read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'];n=refs+x['destination_ref'];add(n,b)
 rows.append({'source_path':str(p),'staged_relative_path':x['destination_ref'],'staged_workspace_path':n,'bytes':len(b),'sha256':H(b),'complete_original_byte_copy':True,'role':x['role'],'source_origin_paths_provenance_only':True})
add('data/'+PID+'.md',inputb)
new=[]
for local,n in [('LANE_OBJECTIVE.draft.md','LANE_OBJECTIVE.md'),('REFERENCE_SCOPE.draft.md','REFERENCE_SCOPE.md')]:
 b=(R/local).read_bytes();add(refs+n,b);new.append({'path':n,'bytes':len(b),'sha256':H(b)})
agents=(W/'AGENTS.md').read_bytes()
binding={'problem_id':PID,'state':'PREPARED_NOT_LAUNCHED','input_path':'data/'+PID+'.md','input_bytes':len(inputb),'input_sha256':H(inputb),'reference_dir':refs.rstrip('/'),'original_problem':{'source_path':str(original),'bytes':len(orig),'sha256':H(orig),'exact_input_prefix_preserved':True},'actual_generation_contract':{'source_path':str(W/'AGENTS.md'),'bytes':len(agents),'sha256':H(agents),'actual_read_tools':['b8a9fe','9ff0e4']},'selected_complete_original_references':rows,'new_task_files':new,'root_source_confirmation':confirmation,'source_status':'All supplied author proofs independently audit-required; no author/root/fresh-verdict premise.','native_memory_created':False,'native_initial_assessment_created':False,'native_model_started':False,'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
add(refs+'REFS_BINDINGS.json',J(binding));refchecks=''.join(H(b)+'  '+n[len(refs):]+'\n' for n,b in sorted(files.items()) if n.startswith(refs)).encode();add(refs+'CHECKSUMS.sha256',refchecks)
add(prep+'launch.ps1',launch)
config={'problem_id':PID,'state':'PREPARED_NOT_LAUNCHED','input_path':'data/'+PID+'.md','reference_dir':refs.rstrip('/'),'input_sha256':H(inputb),'refs_bindings_sha256':H(files[refs+'REFS_BINDINGS.json']),'refs_checksums_sha256':H(refchecks),'generation_AGENTS_sha256':H(agents),'launcher_path':str(W/prep/'launch.ps1'),'launcher_sha256':H(launch),'configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','effective_backend_identity':'UNVERIFIED','single_fresh_lead':True,'helpers_authorized':False,'internal_verifier_authorized':False,'launch_owner':'root; preparer is not authorized to start','launch_command':"& '"+str(W/prep/'launch.ps1')+"' -Start",'native_process_started':False,'original_assessment_gate':'Complete original task then save substantive native memory+file assessment before ANY matching reference; objective/scope precede selected proofs.','prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
add(prep+'LAUNCH_CONFIG.json',J(config))
for local,n in [('POWERSHELL_SYNTAX_RECEIPT.json','POWERSHELL_SYNTAX_RECEIPT.json'),('ROOT_SOURCE_CONFIRMATION.json','ROOT_SOURCE_CONFIRMATION.json'),('freeze_prepare.py','freeze_prepare.py'),('stage_once.py','stage_once.py'),('launch_vs_complex.diff','launch_vs_complex.diff')]:add(prep+n,(R/local).read_bytes())
add(prep+'launch.original_complex.ps1',(R/'template_sources/launch.ps1').read_bytes())
# Mechanical binding of all supplied code-bound reports. No import/execution.
r=lambda n:files[refs+n]
cert=json.loads(r('original_evidence/block_02_certificate.json'));head=json.loads(r('original_evidence/radial_head_check.json'));assert cert['source_sha256']==H(r('original_code/certify_blocks.py')) and head['source_sha256']==H(r('original_code/radial_head_check.py')) and head['certificate_module_sha256']==cert['source_sha256']
cc=json.loads(r('complex_evidence/block_02_certificate.json'));rad=json.loads(r('complex_evidence/radial_interval_tests.json'));assert cc['source_sha256']==H(r('complex_code/certify_blocks.py'));assert rad['source_sha256']==H(r('complex_code/radial_interval_tests.py')) and rad['arithmetic_dependency_sha256']==cc['source_sha256'] and rad['root_certificate_sha256']==H(r('complex_evidence/block_02_certificate.json'))
failed=json.loads(r('complex_evidence/radial_diagnostics.json'));assert failed['source_sha256']==H(r('complex_code/radial_diagnostics.py')) and failed['tests']==[]
check={'status':'PRIVATE_PREPARED_NOT_STAGED_NOT_LAUNCHED','selected_originals':32,'main_complete_proofs_and_originals':21,'optional_screening':1,'other_complete_companions':10,'code_certificate_hashes_match':True,'original_problem_exact_prefix':True,'root_mixed_proof_confirmed':confirmation,'powershell_parse_errors':0,'native_memory_or_assessment_created':False,'native_model_started':False,'source_files_changed':False,'no_live_service_claim':True}
add(prep+'INPUT_CHECKS.json',J(check))
prepmanifest={'format':'mixed-lower-preparation-whole-files-v1','files':[{'path':n[len(prep):],'bytes':len(b),'sha256':H(b)} for n,b in sorted(files.items()) if n.startswith(prep)],'scope':'Archive of exact private preparation, no native execution or future verdict.'};add(prep+'PREPARATION_MANIFEST.json',J(prepmanifest))
add(prep+'CHECKSUMS.sha256',''.join(H(b)+'  '+n[len(prep):]+'\n' for n,b in sorted(files.items()) if n.startswith(prep)).encode())
for n,b in files.items():
 q=F/n;assert q.resolve().is_relative_to(F.resolve());q.parent.mkdir(parents=True,exist_ok=True)
 with q.open('xb') as f:f.write(b)
 assert q.read_bytes()==b
plan={'format':'mixed-lower-private-payload-v1','problem_id':PID,'workspace':str(W),'files':[{'path':n,'bytes':len(b),'sha256':H(b)} for n,b in sorted(files.items())],'source_checks':rows,'root_mixed_proof_sha256':confirmation['sha256'],'original_problem_sha256':H(orig),'input_sha256':H(inputb),'input_bytes':len(inputb),'objective_sha256':H(files[refs+'LANE_OBJECTIVE.md']),'objective_bytes':len(files[refs+'LANE_OBJECTIVE.md']),'refs_bindings_sha256':H(files[refs+'REFS_BINDINGS.json']),'refs_checksums_sha256':H(refchecks),'launcher_sha256':H(launch),'config_sha256':H(files[prep+'LAUNCH_CONFIG.json']),'native_started':False,'generation_tree_changed':False}
with (R/'FROZEN_PLAN.json').open('xb') as f:f.write(J(plan))
print(json.dumps({k:v for k,v in plan.items() if k not in ('files','source_checks')},indent=2))