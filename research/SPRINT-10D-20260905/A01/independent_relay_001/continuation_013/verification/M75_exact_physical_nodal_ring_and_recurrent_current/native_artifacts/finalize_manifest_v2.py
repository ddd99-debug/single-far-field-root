"""Freeze current-run memory and make a noncyclic finalized-artifact manifest.
Live native prompt/log files and mutable native memory are never inputs.
"""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parent
workspace=ROOT.parent.parent
run=ROOT.name
snap=ROOT/'audit_memory_final';snap.mkdir()
for source in sorted((workspace/'memory'/run).glob('*')):
    if source.is_file():shutil.copyfile(source,snap/source.name)
payload=json.loads((ROOT/'verification.json').read_text(encoding="utf-8"))
assert set(payload)=={'verification_report','verdict','repair_hints'}
assert payload['verdict']=='correct' and payload['repair_hints']==''
assert payload['verification_report']['critical_errors']==[] and payload['verification_report']['gaps']==[]
for channel in ['statement_checks','reference_checks']:
    for line in (snap/(channel+'.jsonl')).read_text(encoding="utf-8").splitlines():
        if not line.strip():continue
        rec=json.loads(line)['record']
        assert not rec.get('critical_errors') and not rec.get('gaps') and not rec.get('critical_error'),rec
for name in ['sphere_extension_bounds.py','certify_vortex_v1.py','complete_certificate_v2.py','independent_arithmetic','check_runtime_enclosures']:
    assert (ROOT/(name+'.stderr.log')).read_text(encoding="utf-8")==''
assert (ROOT/'INPUT_PROMPT.md').read_bytes()==(ROOT/'prompt.md').read_bytes()
for replay in ['replay','instrumented_replay']:
    base=ROOT/replay/'results'/'relay001'/'continuation_013'
    for name in ['interval_core_v1.py','certify_vortex_v1.py','multipoles_v1.json']:
        assert (base/name).read_bytes()==(ROOT/'supplied'/name).read_bytes()
policy={'scope':'Finalized artifacts inside this run only; no canonical/project-state edits.',
        'excluded_live_runtime_files':['prompt.md','log.md'],
        'excluded_mutable_state':'Native workspace memory is outside this manifest; audit_memory_final is a frozen copy.',
        'other_exclusions':['all CHECKSUMS*.sha256 files, including this manifest','__pycache__ directories','*.pyc'],
        'noncyclic':True,
        'raw_log_scope':'Own completed computation stdout/stderr and completed retrieval records are static evidence and are included.',
        'input_sha256':hashlib.sha256((ROOT/'INPUT_PROMPT.md').read_bytes()).hexdigest()}
with (ROOT/'MANIFEST_POLICY.json').open('x') as f:json.dump(policy,f,indent=2)
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file():continue
    rel=p.relative_to(ROOT)
    if str(rel).replace('\\','/') in ('prompt.md','log.md'):continue
    if '__pycache__' in rel.parts or p.suffix=='.pyc':continue
    if p.name.startswith('CHECKSUMS') and p.suffix=='.sha256':continue
    files.append(p)
lines=[hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(ROOT).as_posix() for p in files]
with (ROOT/'CHECKSUMS.sha256').open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(lines)+'\n')
for line in (ROOT/'CHECKSUMS.sha256').read_text(encoding="utf-8").splitlines():
    digest,rel=line.split('  ',1)
    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest,rel
assert not any(line.endswith('  log.md') or line.endswith('  prompt.md') for line in lines)
print(json.dumps({'verification_json_schema_and_empty_findings_verified':True,'source_bindings_verified':True,'manifest_entries':len(lines),'all_hashes_verified':True,'live_runtime_files_excluded':True,'manifest':'CHECKSUMS.sha256'},indent=2))
