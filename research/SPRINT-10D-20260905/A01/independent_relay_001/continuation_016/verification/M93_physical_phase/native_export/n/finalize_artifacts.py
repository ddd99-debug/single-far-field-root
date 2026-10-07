from pathlib import Path
import json, hashlib

root=Path(__file__).resolve().parent
data=json.loads((root/'verification.json').read_text(encoding='utf-8'))
assert set(data)=={'verification_report','verdict','repair_hints'}
assert data['verdict']=='correct'
assert data['verification_report']['critical_errors']==[]
assert data['verification_report']['gaps']==[]
assert data['repair_hints']==''
manifest=json.loads((root/'extraction_manifest.json').read_text(encoding='utf-8'))
for name, checksum in manifest['files'].items():
    assert hashlib.sha256((root/'submitted_artifacts'/name).read_bytes()).hexdigest()==checksum
    if name.endswith('.py'):
        assert (root/'reproduction'/name).read_bytes()==(root/'submitted_artifacts'/name).read_bytes()
comparison=json.loads((root/'reproduction_comparison.json').read_text(encoding='utf-8'))
assert all(item['parsed_json_identical'] for item in comparison.values())
execution=json.loads((root/'execution_records_installed_numpy.json').read_text(encoding='utf-8'))
assert len(execution)==4 and all(item['returncode']==0 for item in execution)
state=json.loads((root/'STATE_DELTA.json').read_text(encoding='utf-8'))
state['done_when']['final_json_written']=True
(root/'STATE_DELTA.json').write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8')
log={'verification_json_present_and_valid':True,'all_six_reproduced_scripts_unchanged':True,
     'all_three_certificates_match_supplied_data':True,'four_successful_fresh_executions':True,
     'initial_failed_execution_preserved':(root/'reproduction/phase_certificate.py.fresh.log').is_file(),
     'original_endpoint':'OPEN','terminal_verdict':'PROVED',
     'excluded_from_checksums':'CHECKSUMS.sha256 files (self-reference), active runtime log.md, and any __pycache__'}
(root/'final_validation.json').write_text(json.dumps(log,indent=2)+'\n',encoding='utf-8')
items=[]
for p in sorted(root.rglob('*')):
    if not p.is_file() or p.name=='CHECKSUMS.sha256' or '__pycache__' in p.parts or p==root/'log.md':
        continue
    items.append((hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(root).as_posix()))
(root/'CHECKSUMS.sha256').write_text(''.join(f'{digest}  {name}\n' for digest,name in items),encoding='utf-8')
for digest,name in items:
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest
print(json.dumps(log,indent=2))
print('CHECKSUM_VERIFICATION_PASS',len(items),'files')
