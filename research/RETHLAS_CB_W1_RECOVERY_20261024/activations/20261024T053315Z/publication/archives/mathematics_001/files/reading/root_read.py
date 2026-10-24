from pathlib import Path
from datetime import datetime,timezone
import sys,json,hashlib
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parents[1];W=A/'native/author_001'
Q={x['sha256']:x for x in json.loads((W/'input/QUEUE.json').read_text(encoding='utf8'))}
if len(sys.argv)<2:raise SystemExit('usage: read_document.py SHA256 [start_line=1] [count=180;max=400]')
x=Q[sys.argv[1]];start=int(sys.argv[2]) if len(sys.argv)>2 else 1;count=int(sys.argv[3])if len(sys.argv)>3 else 180
assert start>=1 and 1<=count<=400
p=W/'input/public_corpus'/(x['sha256']+x['ext']);b=p.read_bytes()
assert len(b)==x['bytes']and hashlib.sha256(b).hexdigest()==x['sha256']
try:s=b.decode('utf8')
except UnicodeDecodeError:
 print(json.dumps({'sha256':x['sha256'],'bytes':len(b),'classification':'NEEDS_CLASSIFICATION','text_read':False,'reason':'not_utf8; use appropriate existing PDF/image/binary inspection before classification'}));raise SystemExit(0)
lines=s.splitlines(keepends=True);end=min(len(lines),start+count-1)
sel=lines[start-1:end];n=sum(len(t.encode('utf8'))for t in sel)
if n>28000:
 while n>28000 and len(sel)>1:n-=len(sel.pop().encode('utf8'));end-=1
 if n>28000:raise SystemExit('single line exceeds safe output: use explicit bounded character slicing and retain exact coverage, do not mark line fully read')
meta={'at':datetime.now(timezone.utc).isoformat(),'logical_path':x['representative'],'sha256':x['sha256'],'bytes':len(b),'unit':'lines','start':start,'end':end,'total_lines':len(lines),'eof':end==len(lines),'delivery_not_reading':True}
with(A/'reading/ROOT_DELIVERED_INTERVALS.jsonl').open('a',encoding='utf8')as f:f.write(json.dumps(meta,ensure_ascii=False)+'\n')
print(json.dumps(meta,ensure_ascii=False))
for i,t in enumerate(sel,start):print(f'{i}: '+t,end=''if t.endswith('\n')else'\n')
print('\nEND_OF_DELIVERY '+json.dumps({'eof':end==len(lines),'next':end+1}))


