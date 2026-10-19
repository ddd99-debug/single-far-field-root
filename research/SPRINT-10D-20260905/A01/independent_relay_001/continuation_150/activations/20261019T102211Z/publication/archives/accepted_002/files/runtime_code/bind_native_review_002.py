from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, os

A = Path(__file__).resolve().parents[1]
P = A / 'native/generation/results/c150/review_002'
sha = lambda b: hashlib.sha256(b).hexdigest()
def save(p, v):
    assert not p.exists(), str(p)
    t = p.with_suffix(p.suffix + '.tmp')
    t.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    os.replace(t, p)

request = json.loads((P / 'REQUEST.json').read_bytes())
response = json.loads((P / 'ACTUAL_RESPONSE.json').read_bytes())
for line in (P / 'CHECKSUMS.sha256').read_text().splitlines():
    h, n = line.split('  ', 1)
    assert sha((P / n).read_bytes()) == h, (n, 'frozen byte mismatch')
assert request['statement'] == (P / 'STATEMENT.md').read_text(encoding='utf8')
assert request['proof'] == (P / 'PROOF.md').read_text(encoding='utf8')
binding = json.loads((P / 'NATIVE_RETURN_BINDING.json').read_bytes())
assert binding['request_sha256'] == sha((P / 'REQUEST.json').read_bytes())
assert binding['native_verification_sha256'] == sha((P / 'NATIVE_VERIFICATION.json').read_bytes())
assert json.loads((P / 'NATIVE_VERIFICATION.json').read_bytes()) == response
assert response['verdict'] == 'correct'
accepted = dict(
    at=datetime.now(timezone.utc).isoformat(), activation_id='C150_20261019T102211Z',
    native_run_id=binding['native_run_id'], evidence_level='RETHLAS_VERIFIED',
    native_return='correct', frozen_statement_sha256=request['statement_sha256'],
    frozen_proof_sha256=request['proof_sha256'], request_sha256=binding['request_sha256'],
    actual_response_sha256=sha((P / 'ACTUAL_RESPONSE.json').read_bytes()),
    native_verification_sha256=binding['native_verification_sha256'],
    accepted_scope=request['claimed_scope'], excluded_scope=request['excluded_scope'],
    no_lean_claim=True, canonical_changed=False, terminal_problem_status='UNRESOLVED',
    round_status='ACTIVE', post_freeze_author_files_inherit_verdict=False)
save(P / 'ACCEPTANCE.json', accepted)
save(A / 'runtime/commands/012_review002_actual_correct.json', {
    'action': 'steer',
    'text': 'Actual native run 20261019T111023Z_0ccfe89dc1ac returned correct at 11:16:45Z for frozen review_002 H and L_H only. Complete response and exact ACCEPTANCE.json binding are now in review_002. No critical errors or gaps; excludes Pa=chi=0, whole M, full K_M, Xi, carrying, middle and terminal assertions. Please update the live accepted scope and state delta without altering frozen bytes, then continue the aligned full-field problem. The general fold Schur correction P_ss-P_as^2/P_aa is acknowledged; coordinator curvature certificate is symmetric only with P_as=0. No third review has been launched. Same T0/hard end remains.'
})
print(json.dumps(accepted, ensure_ascii=False))
