"""Create once-only first-report binding and packet checksums."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib
import json

root=Path(__file__).resolve().parent
binding=root/'FIRST_REPORT_BINDING.json'
checksums=root/'CHECKSUMS.sha256'
assert not binding.exists() and not checksums.exists(), 'First packet already frozen; do not replace it.'

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

excluded={binding.name,checksums.name,'freeze_first_packet_run_001.log'}
artifacts={path.relative_to(root).as_posix():sha(path)
           for path in sorted(root.rglob('*')) if path.is_file() and path.name not in excluded}
proof_hash=artifacts['input/SUBMITTED_PROOF_REQ1.md']
assert proof_hash=='77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
data={
    'role':'A_MATRIX',
    'freeze_utc':datetime.now(timezone.utc).isoformat(),
    'first_report_sha256':artifacts['FIRST_REPORT.md'],
    'input_proof_sha256':proof_hash,
    'anchor_metadata':'b4967d7ef36138eab49376563c45348ac0b0be41',
    'reviewed_scope_label':'VERIFIED_IN_REVIEW',
    'original_terminal_label':'NOT_REVIEWED',
    'prior_peer_or_external_historical_report_read':False,
    'exposure_limitation':'Author matrix/source snippets and embedded-output snippets exposed; no assembly-first blindness claim. See EXPOSURE_LOG.json.',
    'artifacts':artifacts
}
binding.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
artifacts[binding.name]=sha(binding)
checksums.write_text(''.join(value+'  '+name+'\n' for name,value in sorted(artifacts.items())),encoding='utf-8')
print(json.dumps({'first_report_sha256':data['first_report_sha256'],
                  'binding_sha256':sha(binding),'checksums_sha256':sha(checksums),
                  'bound_artifact_count':len(artifacts),'freeze_utc':data['freeze_utc']},indent=2))
