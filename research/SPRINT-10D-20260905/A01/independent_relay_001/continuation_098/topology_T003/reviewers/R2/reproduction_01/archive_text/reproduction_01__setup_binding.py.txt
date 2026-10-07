from pathlib import Path
import hashlib, json, datetime

ROOT = Path(__file__).resolve().parent
PACKET = ROOT.parents[2] / 'submission01_equator'
sha = lambda b: hashlib.sha256(b).hexdigest()
def put(name, data):
    with (ROOT / name).open('xb') as f:
        f.write(data)
def write_json(name, obj):
    put(name, (json.dumps(obj, indent=2) + '\n').encode())

binding = json.loads((PACKET / 'BINDING.json').read_bytes())
checks = []
for entry in binding['files']:
    p = PACKET / entry['path']
    b = p.read_bytes()
    actual = {'path': entry['path'], 'bytes': len(b), 'sha256': sha(b)}
    assert actual == entry, (actual, entry)
    checks.append(actual)
copy_checks = []
for name in ('equator_certificate.cjs', 'check_coverage.cjs'):
    src = (PACKET / 'code' / name).read_bytes()
    dst = (ROOT / 'code' / name).read_bytes()
    assert src == dst
    copy_checks.append({'source': 'code/' + name, 'copy': 'code/' + name,
                        'sha256': sha(src), 'bytes': len(src), 'byte_identical': True})
parts = [(PACKET / 'certificates' / ('equator_certificate_v3.part%03d.txt' % i)).read_bytes()
         for i in (1, 2)]
original = b''.join(parts)
assert len(original) == 1101447
assert sha(original) == 'd505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145'
put('raw/original_reassembled.jsonl', original)
proof = (PACKET / 'PROOF.md').read_bytes()
statement = (PACKET / 'STATEMENT.md').read_bytes()
assert sha(statement) == 'ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d'
assert sha(proof) == 'c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981'
embedded = proof.split(b'### Statement\r\n\r\n', 1)[1].split(b'\r\n### Proof', 1)[0]
assert embedded.rstrip(b'\r\n') == statement.rstrip(b'\r\n')
fences = proof.split(b'```javascript\r\n')[1:]
code_agreement = []
for fence, name in zip(fences, ('equator_certificate.cjs', 'check_coverage.cjs')):
    source = (PACKET / 'code' / name).read_bytes()
    embedded_code = fence.split(b'```', 1)[0]
    norm = lambda b: b.replace(b'\r\n', b'\n').rstrip(b'\n')
    assert norm(embedded_code) == norm(source)
    code_agreement.append(name)
write_json('INPUT_CHECK.json', {
    'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'role': 'R2', 'packet_files_verified': checks, 'code_copies': copy_checks,
    'original_reassembled_sha256': sha(original), 'original_reassembled_bytes': len(original),
    'statement_sha256': sha(statement), 'proof_sha256': sha(proof),
    'embedded_statement_same_bytes_except_trailing_linebreaks': True,
    'embedded_code_same_after_linebreak_normalization': code_agreement,
    'execution_identity': {'requested_model':'gpt-6-astra', 'requested_reasoning':'ultra',
                           'backend':'UNKNOWN', 'fresh_nonauthor_context':True},
    'new_output_path': str(ROOT / 'raw' / 'rerun_certificate.jsonl')})
print(json.dumps({'input_binding':'verified', 'original_bytes':len(original),
                  'original_sha256':sha(original), 'copies':copy_checks}))
