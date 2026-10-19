from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, os
A=Path(__file__).resolve().parents[1];P=A/'native/generation/results/c150/review_007'
sha=lambda b:hashlib.sha256(b).hexdigest()
q=json.loads((P/'REQUEST.json').read_bytes());response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
    h,n=line.split('  ',1);assert sha((P/n).read_bytes())==h
assert q['statement'].encode('utf8')==(P/'STATEMENT.md').read_bytes()
assert q['proof'].encode('utf8')==(P/'PROOF.md').read_bytes()
b=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes())
assert b['request_sha256']==sha((P/'REQUEST.json').read_bytes())
assert b['native_verification_sha256']==sha((P/'NATIVE_VERIFICATION.json').read_bytes())
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert response['verdict']=='correct'
assert not response['verification_report']['gaps'] and not response['verification_report']['critical_errors']
accepted=dict(at=datetime.now(timezone.utc).isoformat(),activation_id='C150_20261019T102211Z',native_run_id=b['native_run_id'],evidence_level='RETHLAS_VERIFIED',native_return='correct',frozen_statement_sha256=q['statement_sha256'],frozen_proof_sha256=q['proof_sha256'],request_sha256=b['request_sha256'],actual_response_sha256=sha((P/'ACTUAL_RESPONSE.json').read_bytes()),native_verification_sha256=b['native_verification_sha256'],accepted_scope=q['claimed_scope'],excluded_scope=q['excluded_scope'],actual_report_read_by='coordinator; complete actual return read before binding',no_lean_claim=True,canonical_changed=False,terminal_problem_status='UNRESOLVED',round_status='AUTHOR_CHECKPOINT_COORDINATOR_CLOSEOUT_PENDING',post_freeze_author_files_inherit_verdict=False)
p=P/'ACCEPTANCE.json';assert not p.exists()
t=p.with_suffix('.json.tmp');t.write_text(json.dumps(accepted,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
print(json.dumps(accepted,ensure_ascii=False))
