from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util,urllib.parse
A=Path('\\\\?\\'+str(Path(__file__).resolve().parents[1]));G=A/'native/generation';D=G/'data/c158.refs/dependencies/C157'
M=json.loads((D/'manifest.json').read_bytes());rows={r['logical_path']:r for r in M['files']}
names=['certify_surface_002.py','audit_ieee_002.py','explore_mfs.py','frequency_polynomial_diagnostic_001.py','frequency_chebyshev_diagnostic_002.py','frequency_augmented_diagnostic_003.py','frequency_augmented_diagnostic_004.py','frequency_augmented_diagnostic_005.py','check_lebesgue24_001.py','check_lebesgue_elementary_003.py']
records=[]
for name in names:
 r=rows['math/'+name];p=Path(r['source']);assert 'continuation_157' in str(p)and p.suffix=='.py'
 b=p.read_bytes();assert len(b)==r['bytes']and hashlib.sha256(b).hexdigest()==r['sha256']
 dst=D/'fetched/math'/name
 if dst.exists():assert dst.read_bytes()==b
 else:dst.write_bytes(b)
 records.append({k:r[k]for k in ['logical_path','bytes','sha256','remote_commit','remote_path']})
rec={'at':datetime.now(timezone.utc).isoformat(),'manifest_commit':'a07565aa4cdc7130d47ec2d2d79c72af19b9705b','restoration':'Existing immutable local source bytes matched independently restored final GitHub manifest; no old source edited','files':records}
(A/'coordinator/ADDITIONAL_DEPENDENCIES_003.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
(G/'data/c158.refs/ADDITIONAL_DEPENDENCIES_003.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
print(json.dumps({'restored':len(records),'all_sha256_match':True}))
