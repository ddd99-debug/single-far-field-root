"""Read-only exact binding check for the C092 mathematical packet.
Standard library only. Does not replay verification or solve a scattering problem.
"""
from pathlib import Path
import hashlib, json

A = Path(__file__).resolve().parent
P = A / 'phase086'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda file: json.loads(file.read_bytes())
scope = load(A / 'ROOT_SCOPE_CHECK.json')
request = load(P / 'req1.json')
wrapper = load(P / 'resp1_wrapper.json')
raw_text = (P / 'resp1_text.txt').read_bytes()
text = raw_text.decode('utf8')
response = json.loads(text)
structured = load(P / 'resp1_structured.json')
assert wrapper['isError'] is False
assert wrapper['structuredContent'] == structured == response
assert wrapper['content'][0]['type'] == 'text' and wrapper['content'][0]['text'] == text
for key, name in [('statement', 'SUBMITTED_STATEMENT_REQ1.md'), ('proof', 'SUBMITTED_PROOF_REQ1.md')]:
    raw = (P / name).read_bytes()
    assert sha(raw) == scope['file_request_string_checks'][key]['raw_file_sha256']
    assert raw.decode('utf-8-sig') == request[key]
assert response['statement'] == request['statement']
assert response['verdict'] == 'correct'
assert not response['verification_report']['critical_errors']
assert not response['verification_report']['gaps']
binding = load(P / 'RETURN_BINDING_REQ1.json')
for name, key in [('resp1_wrapper.json', 'wrapper_json_sha256'),
                  
                  ('resp1_structured.json', 'structured_json_sha256')]:
    assert sha((P / name).read_bytes()) == binding[key]
assert sha((P / 'resp1_text.txt').read_bytes()) == binding['exact_text_sha256'][0]
assert sha((P / 'req1.json').read_bytes()) == binding['request_json_sha256']
assert not binding['proof_echo_exposed'] and not binding['raw_HTTP_exposed']
for line in (A / 'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
    digest, name = line.split('  ', 1)
    assert sha((A / name).read_bytes()) == digest, name
print(json.dumps({'published_packet_exact': True,
                  'actual_exposed_text_wrapper_structured_equal': True,
                  'request_files_and_return_statement_exact': True,
                  'fresh_verdict': response['verdict'],
                  'scope': 'Exact positive-forward-overlap large-longitudinal-separation scoped S exclusion only',
                  'original_conjecture': 'UNRESOLVED',
                  'qualitative_P': 'UNPROVED',
                  'formalization': 'NOT_FORMALIZED'}, indent=2))
