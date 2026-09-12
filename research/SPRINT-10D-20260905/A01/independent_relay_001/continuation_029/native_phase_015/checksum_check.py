from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
rows=(p/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines()
seen=[]
for row in rows:
 h,n=row.split('  ',1);assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
 seen.append(n)
actual=sorted(x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256')
assert sorted(seen)==actual
for n in ['RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','RESUME.md','NET.md','ACCEPT.md','BIND.json','AUDIT.json','S5.md','P5.md','req5.json','resp5.json']:assert n in seen
print(json.dumps({'manifest_valid':True,'files_checked':len(rows),'original_goal':'UNRESOLVED','terminal_verdict':'CHECKPOINT'}))
