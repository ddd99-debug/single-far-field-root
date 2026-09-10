"""Freeze a private payload only. Never stage, launch, call a model, or use network."""
from pathlib import Path
import hashlib,json,datetime,ast
R=Path(__file__).resolve().parent;B=R.parent.parent;W=B/'.runtime/generation';PID='relay001/continuation_016_mellin_borel'
H=lambda b:hashlib.sha256(b).hexdigest();J=lambda x:(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode('utf8')
F=R/'payload';assert not F.exists() and not (R/'FROZEN_PLAN.json').exists()
confirmation=json.loads((R/'SOURCE_FINALIZATION_EVIDENCE.json').read_bytes())
assert confirmation['all_selected_sources_final_confirmed'] is True
selection=json.loads((R/'DRAFT_SOURCE_SELECTION.json').read_bytes())
source_map={x['destination_ref']:x for x in selection['selected']};assert len(source_map)==len(selection['selected'])
for ref,expected in confirmation['final_source_sha256'].items():assert source_map[ref]['sha256']==expected
original=B/'continuation_016/inputs/ORIGINAL_PROBLEM.md';orig=original.read_bytes();assert H(orig)=='a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3'
inputb=(R/'input.draft.md').read_bytes();assert inputb.startswith(orig)
syntax=json.loads((R/'POWERSHELL_SYNTAX_RECEIPT.json').read_bytes());launch=(R/'launch.template.ps1').read_bytes()
assert syntax['parse_errors']==0 and syntax['launcher_executed'] is False and syntax['launcher_sha256']==H(launch)
for p in [W/'data'/f'{PID}.md',W/'data'/f'{PID}.refs',W/'logs'/PID,W/'results'/PID,W/'memory'/PID]:assert not p.exists(),p
files={};refs='data/'+PID+'.refs/';prep='logs/'+PID+'/preparation/'
def add(n,b):
 assert n not in files and not Path(n).is_absolute() and '..' not in Path(n).parts;b.decode('utf8');files[n]=b
rows=[]
for x in selection['selected']:
 p=Path(x['source_path']);b=p.read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'];n=refs+x['destination_ref'];add(n,b)
 if p.suffix=='.py':ast.parse(b.decode('utf8'),filename=str(p))
 if p.suffix=='.json':json.loads(b)
 rows.append({'source_path':str(p),'staged_relative_path':x['destination_ref'],'staged_workspace_path':n,'bytes':len(b),'sha256':H(b),'complete_original_byte_copy':True,'role':x['role'],'source_origin_paths_provenance_only':True})
add('data/'+PID+'.md',inputb);new=[]
for local,n in [('LANE_OBJECTIVE.draft.md','LANE_OBJECTIVE.md'),('REFERENCE_SCOPE.draft.md','REFERENCE_SCOPE.md')]:
 b=(R/local).read_bytes();add(refs+n,b);new.append({'path':n,'bytes':len(b),'sha256':H(b)})
agents=(W/'AGENTS.md').read_bytes()
binding={'problem_id':PID,'state':'PREPARED_NOT_LAUNCHED','input_path':'data/'+PID+'.md','input_bytes':len(inputb),'input_sha256':H(inputb),'reference_dir':refs.rstrip('/'),'original_problem':{'source_path':str(original),'bytes':len(orig),'sha256':H(orig),'exact_input_prefix_preserved':True},'actual_generation_contract':{'source_path':str(W/'AGENTS.md'),'bytes':len(agents),'sha256':H(agents)},'selected_complete_original_references':rows,'new_task_files':new,'proof_duplicate_mapping':selection['proof_duplicate_mapping'],'omitted_optional_screening':selection['omitted_optional_screening'],'source_finalization_evidence':confirmation,'source_status':'All supplied mathematical claims require independent audit; no status/verdict premise. A reference aggregate may exceed 1 MB because this is native file reading, not a verifier HTTP proof string.','native_memory_created':False,'native_initial_assessment_created':False,'native_model_started':False,'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
add(refs+'REFS_BINDINGS.json',J(binding));refchecks=''.join(H(b)+'  '+n[len(refs):]+'\n' for n,b in sorted(files.items()) if n.startswith(refs)).encode();add(refs+'CHECKSUMS.sha256',refchecks)
add(prep+'launch.ps1',launch)
config={'problem_id':PID,'state':'PREPARED_NOT_LAUNCHED','input_path':'data/'+PID+'.md','reference_dir':refs.rstrip('/'),'input_sha256':H(inputb),'refs_bindings_sha256':H(files[refs+'REFS_BINDINGS.json']),'refs_checksums_sha256':H(refchecks),'generation_AGENTS_sha256':H(agents),'launcher_path':str(W/prep/'launch.ps1'),'launcher_sha256':H(launch),'configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','effective_backend_identity':'UNVERIFIED','single_fresh_lead':True,'helpers_authorized':False,'internal_verifier_authorized':False,'launch_owner':'root after full input review; preparer is not authorized to start','launch_command':"& '"+str(W/prep/'launch.ps1')+"' -Start",'native_process_started':False,'original_assessment_gate':'Complete original task then save substantive native memory+file assessment before ANY matching reference; objective/scope follow that gate.','prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
add(prep+'LAUNCH_CONFIG.json',J(config))
for local in ['POWERSHELL_SYNTAX_RECEIPT.json','SOURCE_FINALIZATION_EVIDENCE.json','freeze_prepare.py','stage_once.py','launch_vs_mixed_lower_v2.diff','TEMPLATE_BINDINGS.json']:
 add(prep+local,(R/local).read_bytes())
add(prep+'launch.original_mixed_lower_v2.ps1',(B/'.runtime/c016_mixed_lower_prepare_v2/launch.template.ps1').read_bytes())
r=lambda n:files[refs+n];checks=[]
def source_check(report,source,key='source_sha256'):
 o=json.loads(r(report));assert o[key]==H(r(source)),(report,source,key)
 checks.append({'report':report,'source':source,'key':key,'actual_sha256':o[key],'exact_source_hash_match':True})
for report,src in [('original_evidence/block_02_certificate.json','original_code/certify_blocks.py'),('original_evidence/radial_head_check.json','original_code/radial_head_check.py'),('complex_evidence/block_02_certificate.json','complex_code/certify_blocks.py'),('complex_evidence/radial_interval_tests.json','complex_code/radial_interval_tests.py'),('complex_evidence/radial_diagnostics.json','complex_code/radial_diagnostics.py'),('mixed_evidence/block_02_certificate.json','mixed_code/certify_blocks.py'),('mixed_evidence/transform_checks.json','mixed_code/transform_checks.py'),('mixed_evidence/reduction_checks.json','mixed_code/reduction_checks.py'),('mixed_evidence/new_exact_tests.json','mixed_code/new_exact_tests_v2.py'),('local_mellin/exact_output.json','local_mellin/exact_attacks.py')]:source_check(report,src)
source_check('original_evidence/radial_head_check.json','original_code/certify_blocks.py','certificate_module_sha256')
source_check('complex_evidence/radial_interval_tests.json','complex_code/certify_blocks.py','arithmetic_dependency_sha256')
source_check('complex_evidence/radial_interval_tests.json','complex_evidence/block_02_certificate.json','root_certificate_sha256')
source_check('mixed_evidence/new_exact_tests.json','mixed_code/certify_blocks.py','arithmetic_sha256')
assert json.loads(r('complex_evidence/radial_diagnostics.json'))['tests']==[]
assert b'TypeError' in r('mixed_evidence/new_exact_tests.stderr.txt')
assert json.loads(r('mixed_evidence/primary_retrieval.json'))['failure']
check={'status':'PRIVATE_PREPARED_NOT_STAGED_NOT_LAUNCHED','selected_originals':len(rows),'selected_original_bytes':sum(x['bytes'] for x in rows),'complete_math_duplicates_represented_in_full_blueprint':selection['proof_duplicate_mapping'],'source_hash_checks':checks,'original_problem_exact_prefix':True,'source_confirmation':confirmation,'powershell_parse_errors':0,'native_memory_or_assessment_created':False,'native_model_started':False,'source_files_changed':False,'scope':'Byte/structure/source binding only; no theorem, interval algorithm or native health check is executed.'}
add(prep+'INPUT_CHECKS.json',J(check))
manifest={'format':'mellin-borel-preparation-whole-files-v1','files':[{'path':n[len(prep):],'bytes':len(b),'sha256':H(b)} for n,b in sorted(files.items()) if n.startswith(prep)],'scope':'Exact private preparation with real source bindings; no native execution or future verdict.'}
add(prep+'PREPARATION_MANIFEST.json',J(manifest));add(prep+'CHECKSUMS.sha256',''.join(H(b)+'  '+n[len(prep):]+'\n' for n,b in sorted(files.items()) if n.startswith(prep)).encode())
for n,b in files.items():
 q=F/n;assert q.resolve().is_relative_to(F.resolve());q.parent.mkdir(parents=True,exist_ok=True)
 with q.open('xb') as f:f.write(b)
 assert q.read_bytes()==b
plan={'format':'mellin-borel-private-payload-v1','problem_id':PID,'workspace':str(W),'files':[{'path':n,'bytes':len(b),'sha256':H(b)} for n,b in sorted(files.items())],'source_checks':rows,'original_problem_sha256':H(orig),'input_sha256':H(inputb),'input_bytes':len(inputb),'objective_sha256':H(files[refs+'LANE_OBJECTIVE.md']),'objective_bytes':len(files[refs+'LANE_OBJECTIVE.md']),'refs_bindings_sha256':H(files[refs+'REFS_BINDINGS.json']),'refs_checksums_sha256':H(refchecks),'launcher_sha256':H(launch),'config_sha256':H(files[prep+'LAUNCH_CONFIG.json']),'native_started':False,'generation_tree_changed':False}
with (R/'FROZEN_PLAN.json').open('xb') as f:f.write(J(plan))
print(json.dumps({k:v for k,v in plan.items() if k not in ('files','source_checks')},indent=2))
