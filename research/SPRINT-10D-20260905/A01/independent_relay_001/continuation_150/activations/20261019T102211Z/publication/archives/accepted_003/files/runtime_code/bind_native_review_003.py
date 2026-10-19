from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, os
A=Path(__file__).resolve().parents[1];P=A/'native/generation/results/c150/review_003'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
request=json.loads((P/'REQUEST.json').read_bytes());response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
    h,n=line.split('  ',1);assert sha((P/n).read_bytes())==h,(n,'frozen byte mismatch')
assert request['statement']==(P/'STATEMENT.md').read_text(encoding='utf8')
assert request['proof']==(P/'PROOF.md').read_text(encoding='utf8')
binding=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes())
assert binding['request_sha256']==sha((P/'REQUEST.json').read_bytes())
assert binding['native_verification_sha256']==sha((P/'NATIVE_VERIFICATION.json').read_bytes())
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert response['verdict']=='correct'
accepted=dict(at=datetime.now(timezone.utc).isoformat(),activation_id='C150_20261019T102211Z',native_run_id=binding['native_run_id'],evidence_level='RETHLAS_VERIFIED',native_return='correct',frozen_statement_sha256=request['statement_sha256'],frozen_proof_sha256=request['proof_sha256'],request_sha256=binding['request_sha256'],actual_response_sha256=sha((P/'ACTUAL_RESPONSE.json').read_bytes()),native_verification_sha256=binding['native_verification_sha256'],accepted_scope=request['claimed_scope'],excluded_scope=request['excluded_scope'],no_lean_claim=True,canonical_changed=False,terminal_problem_status='UNRESOLVED',round_status='ACTIVE',post_freeze_author_files_inherit_verdict=False)
save(P/'ACCEPTANCE.json',accepted)
save(A/'runtime/commands/016_review003_actual_correct.json',{'action':'steer','text':'Actual native review_003 run 20261019T112647Z_afb9d4913972 returned correct at 11:33:33Z, empty gaps/errors. Exact binding is now ACCEPTANCE.json; please read full ACTUAL_RESPONSE.json and update live scope/state. Accepted F/X/E only, including finite compact E cover. Non-strict folds, whole M/K_M, Xi/transport/middle remain excluded. Axis elimination and later drafts do not inherit verdict. Continue the exact residual physical/zero-Q problem; no new verifier is in flight. The countertest010 has no Q-zero and is not a physical counterexample. Same original clock/end.'})
print(json.dumps(accepted,ensure_ascii=False))
