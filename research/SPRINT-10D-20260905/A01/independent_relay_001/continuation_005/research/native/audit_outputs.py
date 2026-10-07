from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

root = Path.cwd().resolve()
lane = root / 'results/relay001/main/continuation_005'
stage = sys.argv[1] if len(sys.argv)>1 else 'pre'
if stage not in ('pre', 'final'):
    raise SystemExit('stage must be pre or final')
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
baseline = json.loads((lane/'FROZEN_BASELINE.json').read_text(encoding='utf-8'))
changed = []
missing = []
for row in baseline['files']:
    p = root/row['path']
    if not p.exists():
        missing.append(row['path'])
    elif sha(p)!=row['sha256']:
        changed.append(row['path'])
checks = []
for name in ('finite_envelopes_v1', 'global_structure_v2'):
    folder = lane/name
    req = json.loads((folder/'verification_request.json').read_text(encoding='utf-8'))
    entry = {'candidate':name, 'proof_sha256':sha(folder/'blueprint.md'),
             'request_statement_exact':req['statement']==(folder/'statement.md').read_bytes().decode('utf-8'),
             'request_proof_exact':req['proof']==(folder/'blueprint.md').read_bytes().decode('utf-8')}
    if (folder/'verification.json').exists():
        report = json.loads((folder/'verification.json').read_text(encoding='utf-8'))
        raw = json.loads((folder/'verification_raw.json').read_text(encoding='utf-8'))
        entry.update({'report_equals_raw_structured_content':report==raw.get('structuredContent',raw),
                      'verdict':report.get('verdict'),
                      'critical_errors':len(report.get('verification_report',{}).get('critical_errors',[])),
                      'gaps':len(report.get('verification_report',{}).get('gaps',[]))})
    else:
        entry['verdict']='PENDING'
    copy = folder/'blueprint_verified.md'
    entry['verified_copy_exact'] = copy.exists() and copy.read_bytes()==(folder/'blueprint.md').read_bytes()
    checks.append(entry)
embedded = []
combined = (lane/'global_structure_v2/blueprint.md').read_bytes()
for row in json.loads((lane/'global_structure_v2/DEPENDENCY_INPUTS.json').read_text(encoding='utf-8')):
    p = root/row['path']
    embedded.append({'path':row['path'], 'hash_matches':sha(p)==row['sha256'], 'exact_bytes_embedded':p.read_bytes() in combined})
audit = {'stage':stage,'timestamp_utc':datetime.now(timezone.utc).isoformat(),
         'prior_files_checked':len(baseline['files']),'changed_prior_files':changed,'missing_prior_files':missing,
         'verification_checks':checks,'embedded_dependency_checks':embedded,
         'original_goal':'UNRESOLVED','global_blueprint_verified_created':False}
out = lane/('AUDIT_PRE_VERIFICATION.json' if stage=='pre' else 'FROZEN_CHECK.json')
out.write_bytes((json.dumps(audit,indent=2)+'\n').encode('utf-8'))
if changed or missing or not all(x['request_statement_exact'] and x['request_proof_exact'] for x in checks) or not all(x['hash_matches'] and x['exact_bytes_embedded'] for x in embedded):
    print(json.dumps(audit,indent=2))
    raise SystemExit('Integrity check failed')
if stage=='final':
    if not all(x['verdict']=='correct' and x['critical_errors']==0 and x['gaps']==0 and x['verified_copy_exact'] and x['report_equals_raw_structured_content'] for x in checks):
        raise SystemExit('Final scoped verification checks not complete')
    manifest = lane/'CHECKSUMS.sha256'
    rows = [sha(p)+'  '+p.relative_to(lane).as_posix() for p in sorted(lane.rglob('*')) if p.is_file() and p!=manifest]
    manifest.write_bytes(('\n'.join(rows)+'\n').encode('utf-8'))
    audit['manifest_entries']=len(rows)
    audit['manifest_sha256']=sha(manifest)
print(json.dumps(audit,indent=2))
