"""Bind and check this lane's files. This is not mathematical verification."""
from pathlib import Path
import hashlib,json,datetime,sys,difflib

ROOT=Path.cwd().resolve();ID='relay001/continuation_016_complex_order'
OUT=ROOT/'results'/ID;LOG=ROOT/'logs'/ID;REF=ROOT/'data'/f'{ID}.refs'
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def record(path):return {'path':path.relative_to(ROOT).as_posix(),'bytes':path.stat().st_size,'sha256':digest(path)}
def inside(path):
    resolved=path.resolve()
    assert resolved.is_relative_to(ROOT)
    return resolved

manifest=json.loads((REF/'REFS_BINDINGS.json').read_text(encoding='utf-8'))
staged=[]
for item in manifest['selected_complete_original_references']:
    path=inside(ROOT/item['staged_workspace_path'])
    got=record(path)
    assert got['sha256']==item['sha256'] and got['bytes']==item['bytes']
    got['expected_sha256_matches']=True
    got['source_origin_paths_followed']=False
    staged.append(got)
for item in manifest['new_task_files']:
    path=inside(REF/item['path']);got=record(path)
    assert got['sha256']==item['sha256'] and got['bytes']==item['bytes']
    got['expected_sha256_matches']=True;staged.append(got)
task=ROOT/'data'/f'{ID}.md'
assert digest(task)==manifest['input_sha256']
assert digest(ROOT/'AGENTS.md')==manifest['actual_generation_contract']['sha256']

source=OUT/'certify_blocks.py';cert=LOG/'block_02_certificate.json'
c=json.loads(cert.read_text(encoding='utf-8'))
assert c['source_sha256']==digest(source)
original=REF/'original_code/certify_blocks.py'
assert source.read_bytes()==original.read_bytes().replace(b'continuation_016_signed_transform',b'continuation_016_complex_order')
assert original.read_bytes().count(b'continuation_016_signed_transform')==1
assert (OUT/'archive/certify_blocks.original.py').read_bytes()==original.read_bytes()
old_cert=json.loads((REF/'original_evidence/block_02_certificate.json').read_text(encoding='utf-8'))
for key in ('root_intervals','root_endpoint_function_intervals','computed_inverse_bound_numerator','tail_exact_rational','blocks'):
    assert c[key]==old_cert[key]
rad=LOG/'radial_interval_tests.json';ri=json.loads(rad.read_text(encoding='utf-8'))
assert ri['source_sha256']==digest(OUT/'radial_interval_tests.py')
assert ri['arithmetic_dependency_sha256']==digest(source)
assert ri['root_certificate_sha256']==digest(cert)
failed=json.loads((LOG/'radial_diagnostics.json').read_text(encoding='utf-8'))
assert failed['source_sha256']==digest(OUT/'radial_diagnostics.py')
assert failed['tests']==[] and 'ModuleNotFoundError' in failed['failure']

proof=OUT/'blueprint.md';text=proof.read_text(encoding='utf-8')
prefix=task.read_text(encoding='utf-8').split('\n## New matching native task:')[0].strip()
target=text.split('# final target: original fixed-incidence obstacle alternatives\n\n## statement\n\n',1)[1].split('\n\n## proof status and scope limitations',1)[0].strip()
assert target==prefix
assert not (OUT/'blueprint_verified.md').exists()
prior=OUT/'archive/blueprint_before_self_review.md'
diff=''.join(difflib.unified_diff(prior.read_text(encoding='utf-8').splitlines(True),text.splitlines(True),fromfile='blueprint_before_self_review.md',tofile='blueprint.md'))
(OUT/'archive/blueprint_self_review.diff').write_text(diff,encoding='utf-8')

proof_sources=['SIGNED_TRANSFORM_PROOF.md','SIGNED_TRANSFORM_METHOD.md','ACTUAL_SOURCE_PROOF.md','TAIL_PROOF.md','M02_COMPLETE_PROOF.md','NEW_AUTHOR_BRIDGE_REPAIR.md','NEW_AUTHOR_CLARIFICATIONS.md']
bindings={'problem_id':ID,'task':record(task),'native_agents':record(ROOT/'AGENTS.md'),'initial_assessment':record(OUT/'INITIAL_ASSESSMENT.md'),'matching_staged_files':staged,'full_author_documents_read':proof_sources,'public_retrieval_manifest':record(REF/'retrieval/retrieval_manifest.json'),'native_search_raw':record(LOG/'search_arxiv_01.json'),'final_blueprint':record(proof),'execution_bindings':{'adaptation':record(OUT/'archive/certificate_adaptation.json'),'fresh_M02_source':record(source),'fresh_M02_report':record(cert),'fresh_radial_interval_source':record(OUT/'radial_interval_tests.py'),'fresh_radial_interval_report':record(rad),'failed_mpmath_source':record(OUT/'radial_diagnostics.py'),'failed_mpmath_report':record(LOG/'radial_diagnostics.json')},'scope':'Hashes establish byte and execution identity, not mathematical acceptance.'}
(OUT/'SOURCE_BINDINGS.json').write_text(json.dumps(bindings,indent=2)+'\n',encoding='utf-8')
provenance={'problem_id':ID,'RH_MODE':'RETHLAS_ONLY','device':'A','configured_role_requirement':{'model':'gpt-6-astra','reasoning_effort':'ultra'},'effective_backend_identity':'UNVERIFIED','native_memory_initialized_before_reasoning':True,'original_first_gate':{'assessment_memory_timestamp_utc':'2026-09-10T15:24:27.377770+00:00','assessment_file_created_utc':'2026-09-10T15:24:27.388763Z','gate_event_timestamp_utc':'2026-09-10T15:24:43.551360+00:00','matching_reference_reads_started_after_event':True},'history_visibility':'Original task, matching references after gate, public primary literature, fresh lane only. No live review or other problem history.','helper_calls':0,'other_model_calls':0,'verifier_calls':0,'installations':0,'git_goal_control_or_publication_mutations':False,'python_runtime_reported':sys.version,'executions':[{'script':'prepare_certificate.py','exit_code':0},{'script':'certify_blocks.py 02','exit_code':0},{'script':'retrieve_primary.py','exit_code':0},{'script':'radial_diagnostics.py','exit_code':1,'failure':'mpmath unavailable; no tests ran'},{'script':'radial_interval_tests.py','exit_code':0}],'package_time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(OUT/'RUN_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n',encoding='utf-8')
checks={'kind':'FILE_AND_EXECUTION_BINDING_CHECKS_NOT_PROOF_VERIFICATION','staged_expected_hashes_match':True,'native_AGENTS_expected_hash_matches':True,'authoritative_task_expected_hash_matches':True,'one_destination_only_certificate_adaptation':True,'fresh_certificate_embedded_source_hash_matches':True,'fresh_certificate_arithmetic_fields_reproduce_staged_exact_certificate':True,'fresh_radial_test_all_embedded_hashes_match':True,'failed_mpmath_source_and_empty_tests_preserved':True,'original_complete_prefix_exactly_preserved_in_final_statement':True,'no_verified_blueprint':True,'proof_bytes':proof.stat().st_size,'staged_binding_count':len(staged)}
(LOG/'PACKAGE_CHECKS.json').write_text(json.dumps(checks,indent=2)+'\n',encoding='utf-8')
print(json.dumps(checks,indent=2))
