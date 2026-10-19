from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, os
A=Path(__file__).resolve().parents[1];P=A/'native/generation/results/c150/review_004'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
request=json.loads((P/'REQUEST.json').read_bytes());response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
    h,n=line.split('  ',1);assert sha((P/n).read_bytes())==h,(n,'frozen byte mismatch')
assert request['statement'].encode('utf8')==(P/'STATEMENT.md').read_bytes()
assert request['proof'].encode('utf8')==(P/'PROOF.md').read_bytes()
binding=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes())
assert binding['request_sha256']==sha((P/'REQUEST.json').read_bytes())
assert binding['native_verification_sha256']==sha((P/'NATIVE_VERIFICATION.json').read_bytes())
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert response['verdict']=='correct'
accepted=dict(at=datetime.now(timezone.utc).isoformat(),activation_id='C150_20261019T102211Z',native_run_id=binding['native_run_id'],evidence_level='RETHLAS_VERIFIED',native_return='correct',frozen_statement_sha256=request['statement_sha256'],frozen_proof_sha256=request['proof_sha256'],request_sha256=binding['request_sha256'],actual_response_sha256=sha((P/'ACTUAL_RESPONSE.json').read_bytes()),native_verification_sha256=binding['native_verification_sha256'],accepted_scope=request['claimed_scope'],excluded_scope=request['excluded_scope'],no_lean_claim=True,canonical_changed=False,terminal_problem_status='UNRESOLVED',round_status='ACTIVE',post_freeze_author_files_inherit_verdict=False)
save(P/'ACCEPTANCE.json',accepted)
save(A/'runtime/commands/021_review004_actual_correct.json',{'action':'steer','text':'Actual native review004 returned correct at 12:02:23.722504Z, run 20261019T115705Z_1180cb2a6454; empty gaps/errors. The exact ACCEPTANCE.json is now bound. Please read full response. Accepted S/M/D: universal physical Schur strictness, whole-M/K_M full source closure, whole hard graph and full soft-to-hard source interpolation. No Xi/root-cover connection/longer interval/new middle/T_QN/CB is accepted; no C0=0 target-transport extension. Your later boundary atlas, index and common q-flow remain AUTHOR_RESEARCH. This is a substantial source-stage checkpoint, not round termination. Continue actual same-object finite carrying mechanism while useful concrete inputs remain; do not promote the unproved full source-membership inclusion. At the upcoming two-hour confluence record exact domains, first unpaid arrow, and an evidence-based choice of next attack under the same clock.'})
print(json.dumps(accepted,ensure_ascii=False))
