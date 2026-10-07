"""Bounded source reads and actual byte bindings for the independent R3 review.

Run only from generation. Writes are confined to this script's directory.
"""
from pathlib import Path
import datetime, hashlib, json, sys

ROOT = Path.cwd().resolve()
OUT = Path(__file__).resolve().parent
PREFIX = ROOT / 'results/c018_topology/T027/frozen_user_stop001'
AUTH = ROOT / 'data/c018_topology/T027/refs/resume_bridge001'

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def record(path, ranges, mode='SEMANTIC_CHUNK_DISPLAY'):
    p = (ROOT / path).resolve()
    if not (p.is_relative_to(PREFIX) or p.is_relative_to(AUTH)):
        raise ValueError('Read outside approved frozen/auth sources')
    b = p.read_bytes()
    lines = b.decode('utf-8-sig').splitlines()
    rec = dict(utc=stamp(), path=p.relative_to(ROOT).as_posix(),
               bytes=len(b), sha256=hashlib.sha256(b).hexdigest(),
               line_count=len(lines), semantic_ranges=ranges, action=mode)
    with (OUT / 'READ_EVENTS.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    return rec, lines

if __name__ == '__main__':
    if sys.argv[1] == '--backfill':
        # These files/ranges were actually displayed in the preceding tool calls.
        specs = {
          'STATEMENT.md': [[1,52]], 'DEPENDENCIES.md': [[1,24]],
          'FROZEN_BINDING.json': [[1,120]], 'SOURCE_BINDING.json': [[1,174]],
          'FORWARD_SETUP.md': [[1,20]], 'PRIOR_SCOPE.md': [[1,32]],
          'PROOF.md': [[1,60],[61,92]],
          'C033_COMPLETE.md': [[1,78],[79,116],[117,150]],
          'GEOMETRY.md': [[1,50],[51,86]],
        }
        for name, ranges in specs.items():
            rec,_=record((PREFIX/name).relative_to(ROOT), ranges,
                         'BACKFILLED_ACTUAL_PRECEDING_FULL_CHUNK_READ')
            print(json.dumps(rec))
        for name in ['USER_AUTHORIZATION.md', 'C122_BRIDGE_RESUME_AND_REVIEW_TASK.md', 'BOUNDARY.json']:
            p=AUTH/name
            count=len(p.read_text(encoding='utf-8-sig').splitlines())
            rec,_=record(p.relative_to(ROOT), [[1,count]],
                         'BACKFILLED_ACTUAL_PRECEDING_FULL_CHUNK_READ')
            print(json.dumps(rec))
    else:
        path, start, end=sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
        rec,lines=record(path, [[start,end]])
        if not (1 <= start <= end <= len(lines)):
            raise ValueError('Invalid line range')
        print(json.dumps(rec))
        for i in range(start-1,end):
            print(f'{i+1}:{lines[i]}')
