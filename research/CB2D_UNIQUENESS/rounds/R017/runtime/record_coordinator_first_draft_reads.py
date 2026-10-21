from pathlib import Path
import hashlib,json,datetime
r=Path(__file__).resolve().parents[1]
files=[
 ('results/frozen/P_001/P001/PERSONAL_DERIVATION.md','FULL: finite translated Green pair, exact contact-source measure, off-characteristic negative part, full radial diagnostic and forced reflection; all read, no independent acceptance'),
 ('results/frozen/P_001/P001/RESULT.md','FULL status and unpaid arrows'),
 ('results/frozen/P_001/P001/raw/ERROR_LOG.md','FULL actual read/download/scalar execution failures; do not infer EPERM'),
 ('results/frozen/C_001/C001/PERSONAL_DERIVATION.md','FULL: conformal/common-amplitude proof, oblique reflection screen, cubic symmetry moments, actual forward formula, nonconformal forcing and finite geometry'),
 ('results/frozen/C_001/C001/NUMERICAL_EVIDENCE.md','FULL: fixed-endpoint rows, source and physical residual distinction, underresolved derivative, approximate angular tail and unpaid continuum error'),
 ('results/frozen/C_001/C001/FAILURES_AND_LIMITS.md','FULL failure and scope record; no evaluator replay'),
 ('results/frozen/C_001/C001/RESULT.md','FULL result and no-large-certification recommendation'),
 ('results/frozen/R_002/R002/TARGETED_REVIEW.md','FULL one nonauthor scope: antipodal real rank four only; no carrying repair, R001 own work remains author-only'),
]
o={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'coordinator/root','mathematical_acceptance':'Reading and personal checks are not a fresh independent terminal review.','files':[]}
for rel,scope in files:
 b=(r/rel).read_bytes();o['files'].append({'path':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'scope':scope})
with (r/'results/COORDINATOR_READ_LEDGER_003.json').open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_read_files':len(files)}))
