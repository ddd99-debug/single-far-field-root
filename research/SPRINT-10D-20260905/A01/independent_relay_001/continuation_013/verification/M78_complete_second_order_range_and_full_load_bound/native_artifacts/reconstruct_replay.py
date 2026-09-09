"""Extract only executable blocks and certificate inputs from this run's supplied packet.

This extraction is for replay after reading the mathematical proof, not proof-item
segmentation. No author workspace or earlier run is read.
"""
from pathlib import Path
import re, json, hashlib

run = Path(__file__).resolve().parent
packet = (run / 'prompt.md').read_text(encoding='utf-8')
replay = run / 'replay'
replay.mkdir(exist_ok=True)
data = replay / 'data/relay001/continuation_013_second_order.refs/c006'
data.mkdir(parents=True, exist_ok=True)

def extract(heading):
    pos = packet.index(heading)
    match = re.search(r'```(?:python|json|text)\r?\n([\s\S]*?)\r?\n```', packet[pos:])
    if not match:
        raise RuntimeError(heading)
    return match.group(1).replace('\r\n', '\n') + '\n'

entries = [
    ('# Support D1: exact retained finite-certificate source', replay / 'certify_complex_dipole.py'),
    ('# Support D2: actual new complete first-order replay output', replay / 'supplied_first_order.json'),
    ('# Support E1: new side-operator finite certificate source', replay / 'certify_side_operator.py'),
    ('# Support E2: complete new side inverse row enclosures', replay / 'supplied_side.json'),
    ('# Support F1: finite full-polynomial load source', replay / 'probe_second_order.py'),
    ('# Support F2: final entire-load certificate source', replay / 'certify_second_order_load.py'),
    ('# Support F3: entire-load coefficient and tail certificate data', replay / 'supplied_full_load.json'),
    ('# Complete accompanying file: exact_algebra_checks.py', replay / 'exact_algebra_checks.py'),
    ('# Complete accompanying file: exact_side_algebra.py', replay / 'exact_side_algebra.py'),
    ('# Complete accompanying file: certify_second_order_load_v1.py', replay / 'certify_second_order_load_v1.py'),
]
manifest = []
for heading, target in entries:
    text = extract(heading)
    if target.exists():
        raise FileExistsError(target)
    target.write_text(text, encoding='utf-8', newline='\n')
    manifest.append({'heading': heading, 'path': str(target.relative_to(run)),
                     'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
(replay / 'extraction.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
print(json.dumps(manifest, indent=2))
