from pathlib import Path
import json, hashlib, datetime

B=Path(__file__).resolve().parent
s=(B/'S2.md').read_bytes().decode('utf-8').replace('\r\n','\n')
core=(B/'P2_CORE.md').read_bytes().decode('utf-8').replace('\r\n','\n')
prior=(B/'P_CORE.md').read_bytes().decode('utf-8')
local=prior[prior.index('## 1. Actual nontriviality'):prior.index('## 3. Boundedness forces')]
L='''# Appendix L: full local contact argument actually used

The following exact local proof sections were written in the preceding candidate with a bounded O, but none of their steps uses boundedness of O. The local lemma used here is: for any connected component O of the common exterior on which two actual fields are proportional by a nonzero constant, same-normal accessible contact implies coincident walls/sides, and that coincidence propagates to whole boundary components. Its proof below uses connected local epigraphs, only actually accessible strips, finite boundary order on each original exterior and closedness of boundary(O). All are valid for an arbitrary selected component. Boundedness enters only the subsequent section3 of the preceding candidate, which is NOT included or used here. This explicit local scope follows from the supplied argument, not from its pending or later verdict.

'''+local
F=(B/'F.md').read_bytes().decode('utf-8')
p=core+'\n\n'+L+'\n\n'+F+'\n\n# Main scoped theorem statement\n\n'+s
for name,val in [('L.md',L),('P2.md',p),('SUBMITTED_STATEMENT_2.md',s),('SUBMITTED_PROOF_2.md',p)]:
    (B/name).write_bytes(val.encode('utf-8'))
req={'statement':s,'proof':p}
(B/'req2.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf-8'))
def rec(path):
    v=path.read_bytes();return {'path':path.name,'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest(),'CRLF':v.count(b'\r\n')}
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'submitted':[rec(B/'SUBMITTED_STATEMENT_2.md'),rec(B/'SUBMITTED_PROOF_2.md')],'carrying_files':[rec(B/'F.md'),rec(B/'L.md')],'dependency_policy':'complete local contact proof plus finite-order/separation proof; no verdict premise','tool_args_exact':True,'timeout_seconds_existing':3600,'status':'prepared_not_run'}
(B/'INPUT_BINDING_2.json').write_bytes(json.dumps(binding,ensure_ascii=False,indent=2).encode('utf-8'))
print(json.dumps(binding,ensure_ascii=False))
