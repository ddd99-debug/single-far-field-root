from pathlib import Path
import hashlib, json, datetime

P=Path(__file__).resolve().parent
W=P.parents[3]
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
c=json.loads((P/'LAUNCH_CONFIG.json').read_bytes())
assert c['problem_id']=='relay001/continuation_016_complex_order'
assert c['state']=='PREPARED_NOT_LAUNCHED'
r=W/c['reference_dir']; d=W/c['input_path']
b=json.loads((r/'REFS_BINDINGS.json').read_bytes())
assert H(d)==c['input_sha256']==b['input_sha256']
assert H(r/'REFS_BINDINGS.json')==c['refs_bindings_sha256']
assert H(r/'CHECKSUMS.sha256')==c['refs_checksums_sha256']
assert H(W/'AGENTS.md')==c['generation_AGENTS_sha256']
assert H(P/'launch.ps1')==c['launcher_sha256']
assert d.read_bytes().startswith(Path(b['original_problem']['source_path']).read_bytes())
assert b'Root-assigned scope for this native subtask' in d.read_bytes()
assert b'explicit user exceptions' not in d.read_bytes()
rows=[]
for x in b['selected_complete_original_references']:
    src=Path(x['source_path']); dst=W/x['staged_workspace_path']
    assert dst.resolve().is_relative_to(r.resolve())
    assert dst.read_bytes()==src.read_bytes()
    assert H(dst)==x['sha256'] and dst.stat().st_size==x['bytes']
    rows.append({'path':str(dst),'bytes':x['bytes'],'sha256':H(dst),'source_byte_equal':True})
assert len(rows)==17
for x in b['new_task_files']:
    assert H(r/x['path'])==x['sha256'] and (r/x['path']).stat().st_size==x['bytes']
assert (r/'LANE_OBJECTIVE.md').read_bytes()==(P/'LANE_OBJECTIVE.template.md').read_bytes()
assert (r/'REFERENCE_SCOPE.md').read_bytes()==(P/'REFERENCE_SCOPE.template.md').read_bytes()
listed=set()
for line in (r/'CHECKSUMS.sha256').read_text().splitlines():
    h,name=line.split('  ',1)
    assert H(r/name)==h
    listed.add(name)
assert listed=={x.relative_to(r).as_posix() for x in r.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256'}
cert=json.loads((r/'original_evidence/block_02_certificate.json').read_bytes())
head=json.loads((r/'original_evidence/radial_head_check.json').read_bytes())
assert cert['source_sha256']==H(r/'original_code/certify_blocks.py')
assert head['source_sha256']==H(r/'original_code/radial_head_check.py')
assert head['certificate_module_sha256']==cert['source_sha256']
ast=json.loads((P/'POWERSHELL_SYNTAX_RECEIPT.json').read_bytes())
assert ast['parse_errors']==0 and ast['launcher_executed'] is False
assert ast['launcher_sha256']==H(P/'launch.ps1')
log=W/'logs'/c['problem_id']
assert set(x.name for x in log.iterdir())=={'preparation'}
assert not (W/'results'/c['problem_id']).exists()
assert not (W/'memory'/c['problem_id']).exists()
assert Path('C:/Users/dell/AppData/Roaming/npm/codex.cmd').is_file()
assert Path('C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe').is_file()
receipt={
 'status':'PREPARED_NOT_LAUNCHED_READBACK_COMPLETE',
 'readback_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'input_path':str(d),'input_sha256':H(d),
 'bindings_path':str(r/'REFS_BINDINGS.json'),'bindings_sha256':H(r/'REFS_BINDINGS.json'),
 'refs_checksums_sha256':H(r/'CHECKSUMS.sha256'),
 'launcher_path':str(P/'launch.ps1'),'launcher_sha256':H(P/'launch.ps1'),
 'config_path':str(P/'LAUNCH_CONFIG.json'),'config_sha256':H(P/'LAUNCH_CONFIG.json'),
 'selected_reference_source_byte_checks':rows,
 'original_problem_exact_prefix':True,'all_reference_checksums_complete':True,
 'saved_original_code_certificate_bindings_match':True,
 'powershell_ast_parse_errors':0,'launcher_executed':False,
 'native_model_process_started':False,'native_memory_created':False,
 'results_root_absent':True,'memory_root_absent':True,
 'live_review_read':False,'verifier_called':False,'source_files_changed':False,
 'initial_preparation_revision_preserved':True,
 'root_requested_wording_correction_applied':True,
 'no_live_service_health_claim':True}
with (P/'READBACK_RECEIPT.json').open('xb') as f:f.write((json.dumps(receipt,indent=2)+'\n').encode())
manifest={str(x.relative_to(P).as_posix()):{'bytes':x.stat().st_size,'sha256':H(x)} for x in sorted(P.rglob('*')) if x.is_file() and x.name not in {'PREPARATION_MANIFEST.json','CHECKSUMS.sha256'}}
with (P/'PREPARATION_MANIFEST.json').open('xb') as f:f.write((json.dumps(manifest,indent=2)+'\n').encode())
with (P/'CHECKSUMS.sha256').open('xb') as f:
    f.write(''.join(H(x)+'  '+x.relative_to(P).as_posix()+'\n' for x in sorted(P.rglob('*')) if x.is_file() and x.name!='CHECKSUMS.sha256').encode())
for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
    h,name=line.split('  ',1);assert H(P/name)==h
print(json.dumps({k:v for k,v in receipt.items() if k!='selected_reference_source_byte_checks'},indent=2))
print('PREPARATION_CHECKSUMS_SHA256='+H(P/'CHECKSUMS.sha256'))
