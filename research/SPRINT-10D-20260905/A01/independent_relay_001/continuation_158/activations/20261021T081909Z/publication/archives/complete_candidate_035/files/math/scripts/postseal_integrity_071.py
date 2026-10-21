"""Read-only check of the completed seal, including final metadata and logs.

Writes only a new post-seal research record; never changes FINAL_PACKET_070.
Run through run_owned_003.py so the command and exit have ownership records.
This checks byte integrity, not mathematical or independent acceptance.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(chr(92)*2 + '?' + chr(92) + str(Path(__file__).resolve().parents[3]))
O = ROOT / 'results/c158'
P = O / 'FINAL_PACKET_070'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(p):
    return json.loads(p.read_text(encoding='utf8'))


def main():
    out = O / 'POSTSEAL_INTEGRITY_071.json'
    assert not out.exists(), 'Append-only output already exists'
    manifest = load(P / 'MANIFEST.json')
    entries = manifest['files']
    names = [r['path'] for r in entries]
    assert len(names) == len(set(names)) == 448
    expected = {}
    for r in entries:
        rel = Path(r['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        p = P / rel
        assert p.stat().st_size == r['bytes'], r['path']
        assert sha(p) == r['sha256'], r['path']
        expected[r['path']] = r['sha256']
    actual = {p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()}
    assert actual == set(names) | {'MANIFEST.json', 'CHECKSUMS.sha256'}
    expected['MANIFEST.json'] = sha(P / 'MANIFEST.json')
    rows = [line.split('  ', 1) for line in (P / 'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines()]
    assert len(rows) == len(expected)
    assert {path: digest for digest, path in rows} == expected
    root_rows = [line.split('  ', 1) for line in (O / 'CHECKSUMS_FINAL_070.sha256').read_text(encoding='utf8').splitlines()]
    assert len(root_rows) == len(expected)
    assert {path: digest for digest, path in root_rows} == {'FINAL_PACKET_070/' + p: d for p, d in expected.items()}
    index = load(O / 'RESULTS_INDEX_FINAL_070.json')
    assert index['packet_manifest_sha256'] == sha(P / 'MANIFEST.json')
    assert index['packet_checksums_sha256'] == sha(P / 'CHECKSUMS.sha256')
    seal = load(P / 'SEAL.json')
    assert seal['independent_acceptance'] is False
    assert seal['active_numerical_workers'] == 0
    ledger = load(P / 'COVERAGE_LEDGER.json')
    assert len(ledger['leaves']) == 1122 and ledger['author_all_leaf_certificates_complete']
    rec = dict(
        verdict='CHECKPOINT',
        at=datetime.now(timezone.utc).isoformat(),
        previous_goal_turn='progress: complete author packet sealed and handed off',
        check='Post-seal integrity of every payload, narrative, metadata and raw log byte',
        packet='results/c158/FINAL_PACKET_070',
        manifest_sha256=sha(P / 'MANIFEST.json'),
        packet_checksum_sha256=sha(P / 'CHECKSUMS.sha256'),
        manifest_entries=len(entries), packet_files=len(actual),
        manifest_bytes=sum(r['bytes'] for r in entries),
        all_manifest_entries_match=True, no_unlisted_packet_files=True,
        packet_and_root_checksum_paths_match=True,
        sealed_packet_modified=False,
        independent_acceptance=False,
        remaining_root_owned_gates=[
            'Independent nonauthor native acceptance of all carrying objects',
            'Two-stage private archive and all-new-path raw-byte readbacks',
            'Author unload/native0 and coordinator actual completion readback',
        ],
        first_open_arrow='Complete frozen author candidate -> root-managed independent native review',
        no_live_job_wait_claimed=True,
        Goal_mutations=0, verifier_calls=0, model_children=0,
        script_sha256=sha(Path(__file__)),
        ownership_log='results/c158/logs/postseal_integrity_071.log',
    )
    out.write_text(json.dumps(rec, indent=2) + '\n', encoding='utf8')
    print(json.dumps(rec), flush=True)


if __name__ == '__main__':
    main()
