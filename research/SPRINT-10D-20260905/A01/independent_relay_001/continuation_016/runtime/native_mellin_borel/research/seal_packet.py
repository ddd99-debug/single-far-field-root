"""Freeze a lane-local checksum manifest; --check is read-only."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

ROOT = Path.cwd().resolve()
PID = 'relay001/continuation_016_mellin_borel'
OUT = ROOT / 'results' / PID
LOG = ROOT / 'logs' / PID
REF = ROOT / 'data' / (PID + '.refs')
MEM = ROOT / 'memory' / PID
MANIFEST = OUT / 'CHECKSUMS.sha256'
LIVE = [LOG / 'native.log', LOG / 'run_status.json', LOG / 'launch.lock']

def local(p):
    p = p.resolve()
    assert p.is_relative_to(ROOT), str(p)
    return p

def digest(p):
    return hashlib.sha256(local(p).read_bytes()).hexdigest()

def once(p, data):
    p = local(p)
    assert p.is_relative_to(OUT) or p.is_relative_to(LOG)
    assert not p.exists(), str(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)

def check():
    count = 0
    for line in MANIFEST.read_text(encoding='utf-8').splitlines():
        expected, relative = line.split('  ', 1)
        p = local(ROOT / relative)
        assert p.is_file(), relative
        assert digest(p) == expected, relative
        count += 1
    print(json.dumps({'check': 'all listed bytes match', 'files_checked': count,
                      'manifest_sha256': digest(MANIFEST),
                      'scope': 'Artifact integrity, not proof verification.'}))

parser = argparse.ArgumentParser()
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--seal', action='store_true')
mode.add_argument('--check', action='store_true')
args = parser.parse_args()
if args.check:
    check()
else:
    assert not MANIFEST.exists()
    captured = []
    for live in LIVE:
        if not live.exists():
            captured.append({'source': live.relative_to(ROOT).as_posix(),
                             'present_at_snapshot': False})
            continue
        raw = local(live).read_bytes()
        destination = LOG / 'runtime_snapshot' / live.name
        once(destination, raw)
        captured.append({'source': live.relative_to(ROOT).as_posix(),
                         'present_at_snapshot': True,
                         'snapshot': destination.relative_to(ROOT).as_posix(),
                         'bytes': len(raw),
                         'sha256': hashlib.sha256(raw).hexdigest()})
    scope = {'snapshot_utc': datetime.now(timezone.utc).isoformat(),
             'problem_id': PID,
             'included': ['matching results except CHECKSUMS.sha256 itself',
                          'matching mathematical logs and staged preparation',
                          'matching native memory at final append',
                          'matching reference files and new primary captures',
                          'exact authoritative task and native AGENTS.md'],
             'excluded_live_originals': [p.relative_to(ROOT).as_posix() for p in LIVE],
             'reason': 'Supervisor-owned files may keep changing after this turn; their byte snapshots below are sealed instead.',
             'runtime_snapshots': captured,
             'status': 'CHECKPOINT; no proof-verification claim'}
    once(OUT / 'CHECKSUM_SCOPE.json', (json.dumps(scope, indent=2) + '\n').encode())
    excluded = {local(MANIFEST), *(local(p) for p in LIVE)}
    paths = [local(ROOT / 'AGENTS.md'), local(ROOT / 'data' / (PID + '.md'))]
    for directory in [OUT, LOG, REF, MEM]:
        paths.extend(local(p) for p in directory.rglob('*') if p.is_file())
    paths = sorted(set(paths) - excluded, key=lambda p: p.relative_to(ROOT).as_posix())
    body = ''.join(digest(p) + '  ' + p.relative_to(ROOT).as_posix() + '\n' for p in paths)
    once(MANIFEST, body.encode('utf-8'))
    check()
