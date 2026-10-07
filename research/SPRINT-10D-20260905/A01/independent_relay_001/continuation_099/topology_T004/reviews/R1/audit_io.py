import sys, json, hashlib, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent
WORK = ROOT.parents[4]
PACKET = WORK / 'results/c018_topology/T004/review_packet01'
EXPECTED = '168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f'
def digest(b): return hashlib.sha256(b).hexdigest()
def record(entry):
    with (ROOT/'read_events.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), **entry))+'\n')
def target(p):
    q=(PACKET/p).resolve()
    if not q.is_relative_to(PACKET): raise ValueError('outside packet')
    return q
if sys.argv[1]=='verify':
    b=(PACKET/'MANIFEST.json').read_bytes()
    m=json.loads(b)
    assert digest(b)==EXPECTED
    entries=[]
    for e in m['entries']:
        b=target(e['path']).read_bytes()
        entries.append(dict(path=e['path'],bytes=len(b),sha256=digest(b),match=(len(b)==e['bytes'] and digest(b)==e['sha256'])))
    result=dict(manifest_sha256=EXPECTED,entry_count=len(entries),all_match=all(e['match'] for e in entries),entries=entries)
    (ROOT/'PACKET_INTEGRITY.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    record(dict(path='MANIFEST.json',sha256=EXPECTED,mode='full structured manifest/hash audit'))
    print(json.dumps({k:v for k,v in result.items() if k!='entries'}))
    for e in entries:
        print(e['path'], e['bytes'], 'OK' if e['match'] else 'MISMATCH')
elif sys.argv[1]=='read':
    for name in sys.argv[2:]:
        bits=name.split('::')
        p=bits[0]; b=target(p).read_bytes(); lines=b.decode('utf-8-sig').splitlines()
        lo,hi=(map(int,bits[1].split('-')) if len(bits)>1 else (1,len(lines)))
        record(dict(path=p,sha256=digest(b),bytes=len(b),mode='text read',lines=[lo,min(hi,len(lines))],total_lines=len(lines)))
        print('\nFILE',p,'SHA256',digest(b),'LINES',lo,min(hi,len(lines)),'OF',len(lines))
        for n in range(lo,min(hi,len(lines))+1): print(f'{n}: {lines[n-1]}')
