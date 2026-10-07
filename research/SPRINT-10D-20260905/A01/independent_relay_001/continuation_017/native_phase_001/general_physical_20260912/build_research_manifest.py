"""Validate and hash only current-run outputs and explicitly allowed inputs."""
from pathlib import Path
import hashlib
import json

workspace=Path.cwd().resolve()
run=Path(__file__).resolve().parent
base=run.parent
assert workspace in run.parents
problem=workspace/'data/c017_original/C017_NATIVE_LEAD_001.md'
reference=workspace/'data/c017_original/C017_NATIVE_LEAD_001.refs/ORIGINAL_STATEMENT.md'
assert problem.read_bytes()==reference.read_bytes()
blueprint=(base/'blueprint.md').read_text(encoding='utf-8')
assert problem.read_text(encoding='utf-8') in blueprint
assert '# theorem original_fixed_incidence_target' in blueprint
assert not (base/'blueprint_verified.md').exists()
delta=json.loads((base/'STATE_DELTA.json').read_text(encoding='utf-8'))
assert delta['terminal_verdict']=='CHECKPOINT'
assert delta['original_status']=='UNRESOLVED'
assert not delta['verification']['original_submitted']
assert not delta['verification']['scoped_submitted']
assert delta['support_agents_used']==2
assert (base/'support_radiation_20260912/RESULT_rejected_sign_v1.md').is_file()
exact=json.loads((run/'exact_surface_energy_output.json').read_text(encoding='utf-8'))
assert [x['energy_over_pi_k'] for x in exact['cases']]==['-8','8']
validation={
 'input_reference_bytes_identical':True,
 'input_sha256':hashlib.sha256(problem.read_bytes()).hexdigest(),
 'original_statement_preserved_in_incomplete_blueprint':True,
 'verified_blueprint_absent':True,
 'original_status':'UNRESOLVED',
 'terminal_verdict':'CHECKPOINT',
 'native_verifier_submissions':0,
 'rejected_support_version_preserved':True,
 'exact_surface_energy_coefficients':['-8','8'],
 'scope':'artifact consistency and exact arithmetic only; not proof verification'
}
(run/'artifact_validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
manifest=base/'CHECKSUMS.sha256'
paths=set(p for p in base.rglob('*') if p.is_file() and p!=manifest)
paths.add(problem)
paths.update(p for p in reference.parent.rglob('*') if p.is_file())
for dirname in ['downloads/general_physical_20260912','downloads/support_radiation_20260912']:
    root=workspace/dirname
    if root.is_dir():
        paths.update(p for p in root.rglob('*') if p.is_file())
for p in paths:
    assert workspace==p.resolve() or workspace in p.resolve().parents
lines=[]
for p in sorted(paths,key=lambda p:p.relative_to(workspace).as_posix()):
    digest=hashlib.sha256(p.read_bytes()).hexdigest()
    lines.append(digest+'  '+p.relative_to(workspace).as_posix())
with manifest.open('x',encoding='utf-8',newline='\n') as f:
    f.write('\n'.join(lines)+'\n')
for line in manifest.read_text(encoding='utf-8').splitlines():
    expected,relative=line.split('  ',1)
    assert hashlib.sha256((workspace/relative).read_bytes()).hexdigest()==expected,relative
print(json.dumps({'artifact_validation':'passed','checksum_entries_verified':len(lines),
                  'original_status':'UNRESOLVED','verifier_submissions':0}))

