from pathlib import Path
import datetime, hashlib, json

R = Path(__file__).resolve().parent
B = R.parent.parent
source = B / 'continuation_016/inputs/ORIGINAL_PROBLEM.md'
target = R / 'ORIGINAL_PROBLEM.md'
H = lambda b: hashlib.sha256(b).hexdigest()
I = lambda b: {'bytes': len(b), 'sha256': H(b)}
J = lambda v: (json.dumps(v, ensure_ascii=False, indent=2) + '\n').encode('utf8')

assert not target.exists()
original = source.read_bytes()
with target.open('xb') as f:
    f.write(original)
assert target.read_bytes() == source.read_bytes() == original
files = []
for p in sorted(R.iterdir()):
    if p.is_file():
        b = p.read_bytes()
        b.decode('utf8')
        assert len(b) < 480000 and b'\0' not in b
        files.append({'path': p.name, **I(b)})
manifest = {
    'format': 'FINITE_SINGLE_CENTER_MULTIPOLE_AUTHOR_CANDIDATE_V1',
    'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'mathematical_status': 'AUTHOR_PROOF_CANDIDATE_NOT_FRESH_VERIFIED',
    'original_goal': 'UNRESOLVED',
    'original_problem_source': str(source),
    'original_problem_exact_binding': I(original),
    'code_experiments': False,
    'native_or_verifier_calls': False,
    'files': files,
}
with (R / 'MANIFEST.json').open('xb') as f:
    f.write(J(manifest))
checkfiles = files + [{'path': 'MANIFEST.json', **I((R / 'MANIFEST.json').read_bytes())}]
checks = ''.join(x['sha256'] + '  ' + x['path'] + '\n' for x in sorted(checkfiles, key=lambda x: x['path'])).encode()
with (R / 'CHECKSUMS.sha256').open('xb') as f:
    f.write(checks)
for x in checkfiles:
    assert I((R / x['path']).read_bytes()) == {k: x[k] for k in ('bytes', 'sha256')}
assert target.read_bytes() == source.read_bytes()
readback = {
    'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'mechanical_status': 'ALL_LISTED_WHOLE_BYTES_READ_BACK',
    'mathematical_verdict': None,
    'checksummed_files': len(checkfiles),
    'files': checkfiles,
    'checksums_sha256': H(checks),
    'original_problem_exact_match': True,
}
with (R / 'READBACK.json').open('xb') as f:
    f.write(J(readback))
print(json.dumps(readback, ensure_ascii=False, indent=2))
