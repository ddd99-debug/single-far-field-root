"""Verify curated bytes and actual exposed fresh bindings, not proof validity."""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
lines=(root/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines()
expected={}
for line in lines:
    digest,name=line.split('  ',1)
    assert name not in expected
    p=(root/name).resolve()
    assert p.is_relative_to(root.resolve()) and p.is_file(),name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,name
    expected[name]=digest
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.relative_to(root).as_posix()!='CHECKSUMS.sha256' and '__pycache__' not in p.parts}
assert actual==set(expected),(actual-set(expected),set(expected)-actual)
q=root/'root_checks/request_snapshots/req1'
request=json.loads((q/'request.json').read_bytes())
statement=(q/'SUBMITTED_STATEMENT.md').read_bytes()
proof=(q/'SUBMITTED_PROOF.md').read_bytes()
ret=json.loads((q/'ACTUAL_RETURN.json').read_bytes())
assert request['statement'].encode()==statement and request['proof'].encode()==proof
assert ret['statement'].encode()==statement and ret['verdict']=='correct'
assert (root/'phase083/SUBMITTED_STATEMENT_REQ1.md').read_bytes()==statement
assert (root/'phase083/SUBMITTED_PROOF_REQ1.md').read_bytes()==proof
print(json.dumps({'all_curated_bytes_verified':len(expected),'actual_return_verdict':ret['verdict'],'exact_statement_binding':True,'proof_echo_claimed':False,'original':'UNRESOLVED'}))
