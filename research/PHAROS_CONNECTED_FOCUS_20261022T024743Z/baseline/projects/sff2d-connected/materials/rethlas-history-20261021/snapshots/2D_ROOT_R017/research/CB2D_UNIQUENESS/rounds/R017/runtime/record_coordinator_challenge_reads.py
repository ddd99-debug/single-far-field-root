"""Bind the coordinator's actual full R003 reads to the completed immutable freeze."""
from pathlib import Path
import datetime, hashlib, json
root = Path(__file__).resolve().parents[1]
expected = {
    'R003/FIRST_REPORT.md': '87b75ea3f726a118157acd791728d01a2b4924088e9dd6af484f37bb66b92b93',
    'R003/CHALLENGE.md': 'ed6b7f9d6ae0e39ed42ef11f236d0391a95a8f2a6465dd27d2fa0be102de9a15',
    'R003/AUTHOR_ADDENDUM.md': '3f599ab06972126dd0a358dcc326b4743c9dcb67e901a9849d3ac447410c769c',
    'R003/RESULT.md': '71040357cc1827d809199ef95527f1f4c0722d8ad3c4f7eb9c04f415e5b71858',
    'R003/REVIEW_MATRIX.md': 'd6a49f772b2c774397110f6b7830f09b1b53c994e603daa3d516647dac60abf5',
}
rows = []
for rel, sha in expected.items():
    p = root / 'results/frozen/R_003' / rel
    b = p.read_bytes()
    assert hashlib.sha256(b).hexdigest() == sha
    rows.append({'path': p.relative_to(root).as_posix(), 'sha256': sha, 'bytes': len(b),
                 'scope': 'FULL live completed-text read, then exact hash equality with immutable completed-stage freeze; no inferred unseen content'})
for rel in ['R003/FAILURE_RECORD.json', 'R003/ADMIN_RAW_OUTPUT.json', 'R003/FIRST_REPORT_FREEZE.json']:
    p = root / 'results/frozen/R_003' / rel
    b = p.read_bytes()
    rows.append({'path': p.relative_to(root).as_posix(), 'sha256': hashlib.sha256(b).hexdigest(),
                 'bytes': len(b), 'scope': 'FULL actual failure/provenance metadata read'})
old = root / 'results/frozen/R_002'
new = root / 'results/frozen/R_003'
manifest = json.loads((old / 'FROZEN_MANIFEST.json').read_text())
bad = [x['path'] for x in manifest['files'] if (old / x['path']).read_bytes() != (new / x['path']).read_bytes()]
assert not bad
payload = {'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'reader': 'coordinator/root', 'readings': rows, 'independent_acceptance': False,
           'personal_checks': ['Weak Green source signs and all contact pairings',
                               'Both physical source changes in fixed-k dilation',
                               'Large-weight versus finite-weight distinction',
                               'Complete outgoing derivative cap and q_s at q=0',
                               'Single-obstacle commutator rederived with the full incident and radiation flux'],
           'review_scope': 'R003 limited PASS does not include its own author addendum, R001 operator models, C raw numerical replay, or any terminal branch.',
           'new_attribution_correction': 'MAIN001 section 1 overdescribes the contents of R001_ERRATA. Frozen text unchanged; original main instructed to adjudicate in a new note.',
           'preserved_prior_R_files': len(manifest['files']), 'all_prior_bytes_equal': True,
           'round_not_closed_by_this_record': True}
with (root / 'results/COORDINATOR_READ_LEDGER_006.json').open('x', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2); f.write('\n')
print(json.dumps({'readings': len(rows), 'prior_R_files_unchanged': len(manifest['files'])}))
