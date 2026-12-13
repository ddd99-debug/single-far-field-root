"""Verify a frozen CB archive without network access or research runtimes."""
import csv
import hashlib
import json
from pathlib import Path

base = Path(__file__).resolve().parent

def check(ok, where):
    if not ok:
        raise ValueError(str(where))

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads((base / path).read_bytes())

def rows(name):
    with (base / 'index' / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))

def verify():
    listed = set()
    for line in (base / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        path = base / name
        check(path.resolve().is_relative_to(base), name)
        check(name not in listed and digest(path.read_bytes()) == expected, name)
        listed.add(name)
    for row in rows('FILES.csv'):
        raw = (base / row['path']).read_bytes()
        check(digest(raw) == row['sha256'] and len(raw) == int(row['bytes']), row['path'])
    counts = {}
    reviews = rows('REVIEWS.csv')
    by_id = {a['attempt']: a for a in reviews}
    for a in reviews:
        folder = Path(a['evidence'])
        q = load(folder / 'request.json')
        dispatch = load(folder / 'dispatch.json')
        for part in ('proof','statement'):
            k = part + '_sha256'
            check(digest(q[part].encode()) == a[k] == dispatch[k], folder)
        check(digest((base / a['source']).read_bytes()) == a['proof_sha256'], folder)
        v = a['verdict']
        counts[v] = counts.get(v, 0) + 1
        if v == 'NO_FINAL_RECEIPT':
            continue
        bound = load(folder / (a['receipt'] + '.json'))
        check(bound['verdict'] == v, folder)
        for key in ('statement_sha256','proof_sha256'):
            if key in bound:
                check(bound[key] == a[key], folder)
        if a['receipt'] == 'native-file-receipt':
            for f in ('request.json','native-verification.json'):
                check(digest((base / folder / f).read_bytes()) == bound['sha256'][f], folder)
        verdicts = [load(folder / f) for f in ('verification.json','native-verification.json','native-artifacts/verification.json','response-body.json') if (base / folder / f).exists()]
        check(verdicts and all(x['verdict'] == v for x in verdicts), folder)
        if (base / folder / 'response-body.json').exists():
            check(digest((base / folder / 'response-body.json').read_bytes()) == bound['body_sha256'], folder)
    retries = rows('RETRIES.csv')
    check({t['no_final_receipt'] for t in retries} == {r['attempt'] for r in reviews if r['verdict']=='NO_FINAL_RECEIPT'}, 'retries')
    for row in retries:
        a, b = by_id[row['no_final_receipt']], by_id[row['separate_review']]
        check(b['verdict'] == row['separate_verdict'] != 'NO_FINAL_RECEIPT', b['attempt'])
        for key in ('statement_sha256','proof_sha256'):
            check(a[key] == b[key] == row[key], b['attempt'])
    check(counts == {'correct':634, 'wrong':108, 'NO_FINAL_RECEIPT':20}, counts)
    check(len({r['proof_sha256'] for r in reviews}) == 742, 'proof count')
    check(set(range(1,514)) == {int(q['number']) for q in rows('PROPOSITIONS.csv') if q['number'].isdigit()}, 'numbered sections')
    check({int(q['number']) for q in rows('REFERENCES.csv')} == set(range(2335))-{12,22}, 'reference set')
    recovered = load('native/recovery/71-REB2.json')
    for name, position in [('events',2103), ('proof_steps',2268)]:
        orig = (base / ('native/memory/'+name+'.jsonl')).read_bytes().splitlines(keepends=True)
        fixed = (base / ('native/recovery/'+name+'.jsonl')).read_bytes().splitlines(keepends=True)
        if name == 'proof_steps':
            tail = orig[position-1].rstrip(b'\r\n')
            check(len(tail) == 1743 and digest(tail) == recovered['recovery']['fragment_sha256'], name)
            check((json.dumps(recovered['record'],ensure_ascii=False).encode()+b'}').endswith(tail), name)
            check(json.loads(fixed[position-1]) == recovered, name)
            orig[position-1] = fixed[position-1]
        else:
            check(orig.pop(position-1).strip() == b'"}', name)
        check(orig == fixed, name)
        for line in fixed:
            json.loads(line)
    print(f'OK: {len(listed)} file hashes, {len(reviews)} review attempts, {len(retries)} exact retries, memory recovery checked')
    print('OPEN / NOT_LEAN_FORMALIZED / PAUSED')

if __name__ == '__main__':
    verify()
