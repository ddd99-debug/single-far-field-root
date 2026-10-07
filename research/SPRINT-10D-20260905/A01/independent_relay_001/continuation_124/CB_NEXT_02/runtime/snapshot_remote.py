"""CB-NEXT-02 authenticated GET-only snapshot through the existing publisher.

Original-author head is independent from the fixed mathematical archive parent.
No checkout, reset, merge, push, PR mutation, or comment write occurs here.
Private API documents remain local-only.
"""
from pathlib import Path
import importlib.util, json, hashlib

A = Path(__file__).resolve().parents[1]
R = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
H = A / 'runtime/publication'
H.mkdir(exist_ok=True)
source = R / '.runtime/c064_publication_001/publish_c064.py'
spec = importlib.util.spec_from_file_location('prior', source)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
MATH_BASE = '5efdebc2ad91c9ddda75912f0191c081dcde437f'
AUTHOR_EXPECTED = '609bc2a1521f1570cff4396a03b8b1db42061381'
ARCHIVE_REF = 'archive/a01-cb-next-02-20261007'
p.OP = H / 'snapshot_get_only'
p.OP.mkdir()

pr, _ = p.api('pulls/91')
issue, _ = p.api('issues/89')
comments = p.comments()
head = p.git('ls-remote', 'origin', 'refs/heads/' + p.BRANCH).decode().split()[0]
p.need(head == AUTHOR_EXPECTED, 'Author increment exists: inspect before any publication')
p.check_pr(pr, AUTHOR_EXPECTED)
p.need(pr['head']['repo']['private'] is True, 'Repository privacy changed')
mathref = p.git('ls-remote', 'origin', 'refs/heads/archive/a01-cb-next-01-20261007').decode().split()
p.need(mathref and mathref[0] == MATH_BASE, 'Fixed mathematical archive ref changed: inspect increment')
p.need(not p.git('ls-remote', 'origin', 'refs/heads/' + ARCHIVE_REF).strip(), 'New archive ref already exists: inspect it')
snapshot = {
    'pr': pr, 'issue': issue, 'comments': comments,
    'local_head': p.git('rev-parse', 'HEAD').decode().strip(),
    'index_path': str(p.REPO / '.git/index'),
    'local_index_sha256': p.sha((p.REPO / '.git/index').read_bytes()),
    'original_author_head': head,
    'mathematical_baseline': MATH_BASE,
    'archive_ref': ARCHIVE_REF,
    'classification': 'LOCAL_ONLY: full private API documents/status, never curated'
}
p.save(H / 'SNAPSHOT.json', snapshot)
(H / 'LOCAL_STATUS.z').write_bytes(p.git('status', '--porcelain=v1', '-z'))
receipt = {
    'stage': 'CB-NEXT-02', 'observed_utc': p.now(),
    'actual_original_author_head': head, 'mathematical_baseline': MATH_BASE,
    'new_archive_ref': ARCHIVE_REF, 'new_archive_ref_absent': True,
    'author_increment': False, 'fixed_math_ref_matches': True,
    'private': True, 'PR91_draft_open_unmerged': True,
    'PR91_head_title_body_untouched': True, 'Issue89_state': issue['state'],
    'latest_comment_id': comments[-1]['id'] if comments else None,
    'remote_writes': 0,
    'local_head': snapshot['local_head'],
    'original_index_sha256': snapshot['local_index_sha256'],
    'snapshot_sha256': p.sha((H / 'SNAPSHOT.json').read_bytes()),
    'source_helper_sha256': p.sha(source.read_bytes()),
    'credentials_or_full_API_documents_exported': False
}
p.save(H / 'SNAPSHOT_RECEIPT.json', receipt)
print(json.dumps(receipt, ensure_ascii=False))
