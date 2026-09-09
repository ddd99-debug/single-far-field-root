"""Audit the current lane packet and checksum its immutable snapshot."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
root = Path(__file__).resolve().parents[4]
out = root/'results/relay001/continuation_015_boundary'
logs = root/'logs/relay001/continuation_015_boundary'
mem = root/'memory/relay001/continuation_015_boundary'
fresh = root/'data/relay001/continuation_015_boundary.refs/fresh_sources'
sha = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks = {}
for manifest in [out/'helper_stress/CHECKSUMS.sha256',
                 out/'helper_stress/ADDENDUM_TRACTION_RECOVERY.sha256',
                 out/'freeze/author_checkpoint_v1/CHECKSUMS.sha256']:
    count = 0
    for line in manifest.read_text(encoding='utf-8-sig').splitlines():
        if not line.strip(): continue
        digest, rel = line.split('  ',1)
        path = (root/rel).resolve()
        assert path.is_relative_to(root), f'Path escapes workspace: {rel}'
        assert sha(path)==digest, f'Checksum mismatch: {rel}'
        count += 1
    checks[manifest.relative_to(root).as_posix()] = count
source = (root/'data/relay001/continuation_015_boundary.md').read_text(encoding='utf-8-sig')
original = source.split('## Independent research protocol',1)[0].strip()
proof = (out/'PROOF.md').read_text(encoding='utf-8')
assert proof.split('## statement\n\n')[-1].split('\n\n## proof')[0] == original
assert (out/'blueprint.md').read_bytes()==(out/'PROOF.md').read_bytes()
assert not (out/'blueprint_verified.md').exists()
for name in ['STATEMENT.md','PROOF.md','RESULT.md','RESUME.md','STATE_DELTA.json',
             'DEPENDENCY_GRAPH.mmd','PROVENANCE.json','VERIFICATION_STATUS.json']:
    assert (out/name).is_file()
delta=json.loads((out/'STATE_DELTA.json').read_text(encoding='utf-8'))
assert delta['terminal_verdict']=='CHECKPOINT' and not delta['done_when_met']
audit={'timestamp_utc':datetime.now(timezone.utc).isoformat(),
       'original_final_statement_matches_input':True,'blueprint_matches_PROOF':True,
       'verified_blueprint_absent':True,'frozen_manifests_checked':checks,
       'required_artifacts_present':True,'original_target_resolved':False,
       'mathematical_verifier_called':False,
       'scope':'Artifact/provenance check only; not a mathematical proof verifier.'}
(logs/'final_artifact_audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
manifest=out/'CHECKSUMS.sha256'
paths=sorted({p for folder in [out,logs,mem,fresh] for p in folder.rglob('*')
              if p.is_file() and p!=manifest},key=lambda p:p.relative_to(root).as_posix())
manifest.write_text(''.join(f'{sha(p)}  {p.relative_to(root).as_posix()}\n' for p in paths),encoding='utf-8')
for line in manifest.read_text(encoding='utf-8').splitlines():
    digest, rel=line.split('  ',1)
    assert sha(root/rel)==digest
print(json.dumps({'checksummed_files':len(paths),'manifest':str(manifest.relative_to(root)),
                  'artifact_audit':audit},indent=2))
