"""Record root's completed mathematical reads and exact packet composition.

This bookkeeping performs no model, Goal, Git or remote action. A hash or an
assembly check is not a mathematical reading; the read declarations below
refer to the root's actual complete tool reads in this ongoing conversation.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T011'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def row(name):
    raw = (P / name).read_bytes()
    return {'path': name, 'bytes': len(raw), 'sha256': sha(raw)}

packet = P / 'packet02'
binding = json.loads((packet / 'BINDING.json').read_bytes())
for entry in binding['files']:
    raw = (packet / entry['path']).read_bytes()
    assert len(raw) == entry['bytes'] and sha(raw) == entry['sha256']

parts = ('PROOF_A.md', 'PROOF_B.md', 'dependencies/torus_operator.tex')
for name in parts:
    assert (packet / name).read_bytes() == (P / 'packet01' / name).read_bytes()
# Keep the byte-decoded assembly identical to the native freeze script.
read = lambda name: (packet / name).read_bytes().decode('utf-8')
assembled = ('# Complete proof and carrying source corpus\n\n'
    + read('DEPENDENCY_SCOPE.md')
    + '\n\n# Frozen internal torus source\n\nOnly the four specified blocks are used; remaining source text is contextual.\n\n```tex\n'
    + read('dependencies/torus_operator.tex') + '\n```\n\n'
    + read('PROOF_A.md') + '\n\n' + read('PROOF_B.md') + '\n\n'
    + read('PROOF_C.md') + '\n\n# Joint conclusion\n\n' + read('STATEMENT.md')
    + '\n\n## Proof of the joint statement\n\nPart A Lemmas1--6 and its scaling prove assertion A. Part B Sections1--6 prove assertion B. Part C explicitly checks the Part A energy framework on its changed finite geometry and proves the full cap-spectrum mismatch and finite-width gap, establishing assertion C. All stated topology and physical source obligations are proved in those parts. The three limited exclusions imply no claim about unrestricted CB/SC uniqueness or existence and no protected extension of C105.\n')
assert assembled.encode('utf-8') == (packet / 'FULL_PROOF.md').read_bytes()

names = ['packet02/STATEMENT.md', 'packet02/PROOF_A.md', 'packet02/PROOF_B.md',
    'packet02/PROOF_C.md', 'packet02/dependencies/torus_operator.tex',
    'packet02/DEPENDENCY_SCOPE.md', 'packet02/DIFF_AND_SCOPE.json',
    'packet02/BINDING.json', 'packet02/FULL_PROOF.md',
    'reviews/R1/REVISED_PACKET02_REPORT.md', 'reviews/R2/REVISED_PACKET02_REPORT.md',
    'verification01/ACTUAL_RETURN.json', 'CONTRIBUTION_CORRECTION004.md']
receipt = {'schema': 'c106-root-complete-packet02-read-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'classification': 'ROOT_AUTHOR_AND_ADJUDICATOR; NOT AN INDEPENDENT REVIEWER',
    'read_sources': [row(name) for name in names],
    'actual_read_scope': 'Complete A/B/source reads and original report reads were saved previously; complete expanded statement, new C proof, dependency/diff metadata and both revised reports were read in this same conversation. The actual fresh return was read completely after its real completion. This receipt does not infer a read from a hash.',
    'earlier_complete_read_receipts': ['ROOT_CARRYING_SOURCE_READ_RECEIPT002.json', 'ROOT_PACKET_BOUNDARY_READ.json'],
    'byte_unchanged_from_packet01': list(parts),
    'complete_proof_assembly_exact': True,
    'new_C_does_not_inherit_packet01_acceptance': True,
    'actual_service_receipt': 'ACTUAL_C106_REQ1_BINDING.json',
    'actual_service_verdict': 'correct',
    'mathematical_acceptance_scope': 'Precisely packet02 A/B/C; no general CB/SC result and no P1/P2/H1.',
    'contribution_correction': 'B unequal-data conclusion is already thin-shell excluded for R>=4; complete response estimate remains calibration. Root correction is noncarrying author analysis, not new fresh acceptance.',
    'proof_provenance_C': 'Root-authored proposal delivered to native lead; not a mathematical claim supplied by the human user.',
    'formalization': 'NOT_FORMALIZED', 'new_model_or_verifier_calls': 0}
dest = A / 'runtime/ROOT_REVIEWED_PACKET02_READ.json'
assert not dest.exists()
dest.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'complete_assembly_exact': True, 'receipt': str(dest),
    'statement_sha256': sha((packet/'STATEMENT.md').read_bytes()),
    'proof_sha256': sha((packet/'FULL_PROOF.md').read_bytes())}))
