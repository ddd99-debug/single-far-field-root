from pathlib import Path
import sys, json, hashlib, datetime

ROOT = Path.cwd().resolve()
LANE = ROOT / 'results/cb2d/CB2D-R001-20261016/lanes/R004_A_SOURCE_CONSTANT'

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def inside(path):
    p = (ROOT / path).resolve()
    p.relative_to(ROOT)
    return p

mode = sys.argv[1]
if mode == 'read':
    target = LANE / 'runtime/READING_LEDGER.jsonl'
    target.parent.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[2:]:
        p = inside(name)
        b = p.read_bytes()
        row = {'utc_recorded': stamp(), 'path': p.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(b).hexdigest(), 'bytes': len(b), 'read_range': 'FULL', 'reader': '/root/r004_a', 'qualification': 'Full body read in preceding native tool return; no historical review status imported.'}
        with target.open('a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
        print(json.dumps(row, ensure_ascii=False))
elif mode == 'dispatch':
    p = inside(sys.argv[2])
    p.relative_to(LANE / 'input')
    b = p.read_bytes()
    row = {'utc': stamp(), 'path': p.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(b).hexdigest(), 'utf8_bytes': len(b), 'target': sys.argv[3], 'parent': '/root', 'sender': '/root/r004_a', 'mechanism': sys.argv[4], 'message_text': b.decode('utf-8')}
    with (LANE / 'runtime/DISPATCH_LEDGER.jsonl').open('a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
    print(json.dumps(row, ensure_ascii=False))
else:
    raise ValueError(mode)
