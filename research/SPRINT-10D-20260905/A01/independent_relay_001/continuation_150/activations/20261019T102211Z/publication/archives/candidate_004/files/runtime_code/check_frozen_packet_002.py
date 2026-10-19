from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys, os

A = Path(__file__).resolve().parents[1]
P = (A / 'native/generation/results/c150' / sys.argv[1]).resolve()
assert P.is_relative_to(A)
sha = lambda b: hashlib.sha256(b).hexdigest()
q = json.loads((P / 'REQUEST.json').read_bytes())
pb = (P / 'PROOF.md').read_bytes()
sb = (P / 'STATEMENT.md').read_bytes()
now = datetime.now(timezone.utc).isoformat()
if P.name == 'review_004':
    failure = {
        'recorded_at': now,
        'event': 'Previous check_frozen_packet_001.py aborted before native dispatch',
        'failed_assertion': "q['proof']==(P/'PROOF.md').read_text(encoding='utf8')",
        'cause': 'read_text universal-newline translation changed 92 preserved CRLF pairs to LF; actual request proof and frozen file bytes are identical',
        'frozen_proof_crlf_count': pb.count(b'\r\n'),
        'actual_request_bytes_equal': q['proof'].encode('utf8') == pb,
        'frozen_proof_sha256': sha(pb),
        'request_proof_sha256': sha(q['proof'].encode('utf8')),
        'mathematical_files_changed': False,
        'native_model_request_started_by_failed_check': False,
        'mathematical_verdict': None,
        'repair': 'Use original bytes for identity; wrapper already parses request from bytes and needs no modification'
    }
    f = P / 'PRE_SUBMISSION_BYTE_CHECK_FAILURE_001.json'
    assert not f.exists()
    f.write_text(json.dumps(failure, indent=2) + '\n', encoding='utf8')
rows = []
for line in (P / 'CHECKSUMS.sha256').read_text().splitlines():
    h, n = line.split('  ', 1)
    b = (P / n).read_bytes()
    assert sha(b) == h, n
    rows.append({'path': n, 'sha256': h, 'bytes': len(b)})
assert q['statement'].encode('utf8') == sb
assert q['proof'].encode('utf8') == pb
assert sha(sb) == q['statement_sha256']
assert sha(pb) == q['proof_sha256']
reg = json.loads((A / 'runtime/ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight'] == 0
v = {'at': now, 'status': 'PASS', 'packet': P.name, 'checks': rows,
     'actual_request_same_statement_and_proof_bytes': True,
     'comparison': 'raw UTF-8 bytes; no newline normalization',
     'native_verifications_inflight_before': 0, 'no_mathematical_verdict': True}
p = P / 'PRE_SUBMISSION_BYTE_CHECK.json'
assert not p.exists()
t = p.with_suffix('.tmp')
t.write_text(json.dumps(v, indent=2) + '\n', encoding='utf8')
os.replace(t, p)
print(json.dumps(v))
