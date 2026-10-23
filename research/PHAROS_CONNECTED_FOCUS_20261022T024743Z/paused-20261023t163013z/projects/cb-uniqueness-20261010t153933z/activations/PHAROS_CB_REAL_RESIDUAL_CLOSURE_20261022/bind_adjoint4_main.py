"""Administrative fresh-native/documentary comparison, not mathematical computation."""
import json,hashlib
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
r=Path(__file__).resolve().parents[2];a=Path(__file__).resolve().parent;w=r/'workers/closuregate/round2'
f=json.loads((a/'factADJOINT4.native.json').read_text());assert f['fact_id']=='a29d2dae13ff679c'
binding={}
for field,name in [('statement','S.md'),('proof','P.md')]:
 s=(w/name).read_text();n=f[field];assert n==s or s==n+'\n'
 binding[field]=dict(native_chars=len(n),submitted_chars=len(s),exact=n==s,equal_after_one_terminal_LF=s==n+'\n',native_sha256=hashlib.sha256(n.encode()).hexdigest(),submitted_sha256=hashlib.sha256(s.encode()).hexdigest())
pred=['ac6edaca56e3ddfa','3079f11ab880c409','91c17995419db195','9c6765dbbdd8695f','edce6d1507222d53'];assert f['predecessors']==pred
t=json.loads((w/'SUBMISSION_STATE.json').read_text());v=json.loads((w/'VERIFICATION.json').read_text())
assert t['state']=='consumed_terminal_accepted' and t['submissions_invoked']==1
assert v['verdict']=='correct' and not v['verification_report']['gaps'] and not v['verification_report']['critical_errors']
out=dict(timestamp_utc=datetime.now(timezone.utc).isoformat(),fact_id=f['fact_id'],run_id='20261023T141403Z_61eec56d2899',verdict='correct',critical_errors=0,gaps=0,predecessors_exact=True,predecessors=pred,binding=binding,main_read_scope='Entire fresh native statement, complete natural143023, complete VERIFICATION and SUBMISSION_STATE read. Full native proof freshly retrieved and exact bound, NOT claimed whole reread by main. Independent whole/consumer/verifier readings stay attributed.',scope='Frozen ac6 full strong-X range iff actual b nonzero, exact distance if zero, ALL-dual H4 price with beta from actual finite fluid chains, same smooth profiles allorders, real outerpayer conditional B2>0 or fully charged analytic projection conditional debit<epsilon; exact fullsource and executedpath. Actual useful optical test and finite physical cost intersection remain unproved.',source_author='0f7a52b8f864b0b5 remains AUTHOR unchanged',consumer='6a51abe8b06fc4c9',terminal_receipt='c145b027d1c6914f',owned_goal='01a164e4-53c6-7d53-bb49-b5b5923e9447',no_goal_mutation=True)
atomic_write(a/'ADJOINT4_MAIN_NATIVE_BINDING.json',json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,indent=2))
