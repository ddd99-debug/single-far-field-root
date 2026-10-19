import json, hashlib, difflib
from pathlib import Path
from datetime import datetime, timezone

root = Path.cwd().resolve()
out = root / 'results/R008_R2'
def inside(relative):
    p = (root / relative).resolve()
    p.relative_to(root)
    return p
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def new_json(name, value):
    with (out / name).open('x', encoding='utf-8', newline='\n') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')

packet = inside('input/frozen_MAIN001')
manifest = json.loads((packet / 'FROZEN_MANIFEST.json').read_text(encoding='utf-8-sig'))
checks = []
for item in manifest['files']:
    p = packet / item['path']
    checks.append({'path': p.relative_to(root).as_posix(), 'sha256': sha(p),
                   'expected_sha256': item['sha256'], 'bytes': p.stat().st_size,
                   'expected_bytes': item['bytes'],
                   'match': sha(p) == item['sha256'] and p.stat().st_size == item['bytes']})
target = packet / 'PERSONAL_DERIVATION_001_v2.md'
expected = '65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe'
assert sha(target) == expected
assert all(x['match'] for x in checks)
events = [json.loads(s) for s in (out/'READ_EVENTS_001.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
author_ledger = json.loads((packet/'READ_LEDGER_001.json').read_text(encoding='utf-8-sig'))
expected_by_path = {x['path']:x['sha256'] for x in author_ledger['files']}
source_checks = []
for rel in dict.fromkeys(e['path'] for e in events):
    p = inside(rel)
    actual = sha(p)
    event_hashes = sorted({e['sha256'] for e in events if e['path']==rel})
    exp = expected_by_path.get(rel)
    source_checks.append({'path':rel, 'sha256':actual, 'read_hashes':event_hashes,
                          'stable_since_read':event_hashes == [actual],
                          'author_ledger_expected':exp, 'author_match':None if exp is None else exp==actual})
assert all(x['stable_since_read'] and x['author_match'] is not False for x in source_checks)
new_json('INPUT_INTEGRITY_001.json', {'at_utc':datetime.now(timezone.utc).isoformat(),
    'kind':'byte_integrity_only_not_mathematical_verification', 'packet':checks,
    'read_sources':source_checks, 'all_checked_pass':True})
a=(packet/'PERSONAL_DERIVATION_001.md').read_text(encoding='utf-8-sig').splitlines(True)
b=target.read_text(encoding='utf-8-sig').splitlines(True)
with (out/'AUTHOR_V1_V2_DIFF_001.txt').open('x',encoding='utf-8',newline='\n') as f:
    f.writelines(difflib.unified_diff(a,b,fromfile='frozen v1',tofile='frozen v2'))
print(json.dumps({'packet_files':len(checks),'read_files':len(source_checks),'all_checked_pass':True,
    'diff_lines':len((out/'AUTHOR_V1_V2_DIFF_001.txt').read_text(encoding='utf-8').splitlines())},ensure_ascii=False))
