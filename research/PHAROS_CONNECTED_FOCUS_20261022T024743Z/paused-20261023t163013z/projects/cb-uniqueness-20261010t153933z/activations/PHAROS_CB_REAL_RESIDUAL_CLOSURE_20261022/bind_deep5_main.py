"""Administrative comparison of a fresh native payload to the single submitted whole."""
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
from pharos.execution.scaffold import atomic_write
r=Path(__file__).resolve().parents[2]
a=r/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022'
w=r/'workers/closuregate/round1'
f=json.loads((a/'factDEEP5.native.json').read_text())
assert f['fact_id']=='60541c9bdc0832e4'
checks={}
for field,name in [('statement','S.md'),('proof','P.md')]:
 native=f[field]; submitted=(w/name).read_text()
 assert native==submitted or submitted==native+'\n'
 checks[field]={'native_chars':len(native),'submitted_chars':len(submitted),'exact':native==submitted,'equal_after_one_terminal_LF':submitted==native+'\n','native_sha256':hashlib.sha256(native.encode()).hexdigest(),'submitted_sha256':hashlib.sha256(submitted.encode()).hexdigest()}
expected=['ac6edaca56e3ddfa','9c6765dbbdd8695f','b0d83d237e1e7fff']
assert f['predecessors']==expected
terminal=json.loads((w/'SUBMISSION_STATE.json').read_text())
verdict=json.loads((w/'VERIFICATION.json').read_text())
assert terminal['state']=='CONSUMED_TERMINAL_ACCEPTED' and terminal['submission_count']==1
assert verdict['verdict']=='correct' and not verdict['verification_report']['critical_errors'] and not verdict['verification_report']['gaps']
out=dict(timestamp_utc=datetime.now(timezone.utc).isoformat(),fact_id=f['fact_id'],run_id=terminal['run_id'],verdict='correct',critical_errors=0,gaps=0,predecessors_exact=True,predecessors=expected,binding=checks,main_read_scope='Entire fresh native statement, complete final natural134916 and complete VERIFICATION.json read. Full native proof retrieved and payload-bound, NOT claimed reread by main; whole consumer/verifier reading stays attributed.',scope='Fixed ac6 Fourier profile; one actual local common deep W_a family on all G_C237/50, unconditional normalized Eulerian geometric growth, one parameter disk/common housing neighborhood before all mixed orders. No frozenaH occupancy, cavity/allGD, sourceprice or renewal.',original_source='3738dbe30ce8d9a4 remains AUTHOR unchanged',goal='01a164e4-53c6-7d53-bb49-b5b5923e9447',no_goal_mutation=True)
atomic_write(a/'DEEP5_MAIN_NATIVE_BINDING.json',json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
