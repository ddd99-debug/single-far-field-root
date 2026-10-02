import sys,json,hashlib,pathlib,datetime
ROOT=pathlib.Path(__file__).resolve().parents[5]
OUT=pathlib.Path(__file__).resolve().parent
PACKET=ROOT/'results/c018_topology/T004/review_packet01'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def record(rel,extent):
 p=(PACKET/rel).resolve()
 if not p.is_relative_to(PACKET.resolve()): raise ValueError('outside packet')
 rec={'path':rel,'sha256':sha(p),'bytes':p.stat().st_size,'extent':extent,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 with (OUT/'read_events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(rec)+'\n')
 return p
if sys.argv[1]=='verify':
 m=PACKET/'MANIFEST.json'; obj=json.loads(m.read_text(encoding='utf-8-sig')); checks=[]
 for e in obj['entries']:
  p=(PACKET/e['path']).resolve()
  if not p.is_relative_to(PACKET.resolve()):raise ValueError('outside packet')
  h=sha(p);checks.append(dict(path=e['path'],expected_sha256=e['sha256'],actual_sha256=h,expected_bytes=e['bytes'],actual_bytes=p.stat().st_size,match=h==e['sha256'] and p.stat().st_size==e['bytes']))
 result={'manifest_sha256':sha(m),'expected_manifest_sha256':'168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f','checks':checks}
 (OUT/'PACKET_INTEGRITY.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'manifest':sha(m),'count':len(checks),'mismatches':[x for x in checks if not x['match']]}))
elif sys.argv[1]=='read':
 for spec in sys.argv[2:]:
  rel,*rng=spec.split('::'); p=PACKET/rel; lines=p.read_text(encoding='utf-8-sig').splitlines()
  lo,hi=(map(int,rng[0].split('-')) if rng else (1,len(lines)))
  record(rel,{'lines_start':lo,'lines_end':min(hi,len(lines)),'total_lines':len(lines)})
  print('\nFILE '+rel+' SHA256 '+sha(p))
  for n in range(lo-1,min(hi,len(lines))):print(f'{n+1}: {lines[n]}')
elif sys.argv[1]=='record':
 for rel in sys.argv[2:]:record(rel,'full text read before read logger initialization')
