from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys,os
A=Path(__file__).resolve().parents[1];P=(A/'native/generation/results/c150'/sys.argv[1]).resolve()
assert P.is_relative_to(A)
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
 h,n=line.split('  ',1);b=(P/n).read_bytes();assert sha(b)==h,n;rows.append({'path':n,'sha256':h,'bytes':len(b)})
q=json.loads((P/'REQUEST.json').read_bytes())
assert q['statement']==(P/'STATEMENT.md').read_text(encoding='utf8')
assert q['proof']==(P/'PROOF.md').read_text(encoding='utf8')
assert sha(q['statement'].encode())==q['statement_sha256']
assert sha(q['proof'].encode())==q['proof_sha256']
reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
v={'at':datetime.now(timezone.utc).isoformat(),'status':'PASS','packet':P.name,'checks':rows,'actual_request_same_statement_and_proof':True,'native_verifications_inflight_before':0,'no_mathematical_verdict':True}
p=P/'PRE_SUBMISSION_BYTE_CHECK.json';assert not p.exists();t=p.with_suffix('.tmp');t.write_text(json.dumps(v,indent=2)+'\n');os.replace(t,p)
print(json.dumps(v))
