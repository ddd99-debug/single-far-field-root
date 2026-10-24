from pathlib import Path
import sys,json,hashlib,datetime
sys.stdout.reconfigure(encoding='utf-8')
W=Path(__file__).resolve().parent
Q=json.loads((W/'input/QUEUE.json').read_text(encoding='utf8'))
key=sys.argv[1]
if key=='index':
 for x in Q:
  p=x.get('path',x.get('representative',''))
  if any(t in p for t in sys.argv[2:]):
   files=list((W/'input/public_corpus').glob(x['sha256']+'.*'))
   print(x['sha256'], len(files[0].read_text(encoding='utf8').splitlines()) if files else 'MISSING',p)
 sys.exit()
if key.startswith('input/') or key.startswith('.agents/'):
 p=(W/key).resolve();p.relative_to(W); logical=key;expected=None
else:
 x=next(x for x in Q if x['sha256'].startswith(key))
 p=next((W/'input/public_corpus').glob(x['sha256']+'.*'));logical=x.get('path',x.get('representative'));expected=x['sha256']
b=p.read_bytes();sha=hashlib.sha256(b).hexdigest()
if expected:assert sha==expected and len(b)==x['bytes']
lines=b.decode('utf8').splitlines(keepends=True)
start=int(sys.argv[2]) if len(sys.argv)>2 else 1
end=min(len(lines),int(sys.argv[3]) if len(sys.argv)>3 else start+149)
part=''.join(f'{i}: {lines[i-1]}' for i in range(start,end+1))
if len(part.encode('utf8'))>27000:raise SystemExit('range too large; shrink')
meta=dict(path=str(p.relative_to(W)),logical=logical,sha256=sha,bytes=len(b),start=start,end=end,total_lines=len(lines),eof=end==len(lines),byte_start=sum(len(z.encode('utf8')) for z in lines[:start-1]),byte_end=sum(len(z.encode('utf8')) for z in lines[:end]),delivery_not_reading=True,at=datetime.datetime.now(datetime.timezone.utc).isoformat())
d=W/'results/staged_002';d.mkdir(parents=True,exist_ok=True)
with (d/'AUTHOR_DELIVERED.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(meta,ensure_ascii=False)+'\n')
print(json.dumps(meta,ensure_ascii=False));print(part);print('END',end,'OF',len(lines))
