import sys, json, hashlib, datetime
from pathlib import Path
root=Path(__file__).resolve().parents[1]
ledger=root/'results/READ_LEDGER.json'
items=json.loads(ledger.read_text(encoding='utf-8')) if ledger.exists() else []
p=(root/sys.argv[1]).resolve()
p.relative_to(root)
b=p.read_bytes(); lines=b.decode('utf-8-sig').splitlines()
start=int(sys.argv[2]) if len(sys.argv)>2 else 1
end=int(sys.argv[3]) if len(sys.argv)>3 else len(lines)
items.append(dict(path=p.relative_to(root).as_posix(),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),total_lines=len(lines),read_scope='full' if start==1 and end>=len(lines) else 'partial',start_line=start,end_line=min(end,len(lines)),read_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),reader='independent recovery checker',method='local text read; not inherited from author ledger'))
ledger.write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(str(p.relative_to(root)))
for i in range(start-1,min(end,len(lines))): print(f'{i+1}: {lines[i]}')
