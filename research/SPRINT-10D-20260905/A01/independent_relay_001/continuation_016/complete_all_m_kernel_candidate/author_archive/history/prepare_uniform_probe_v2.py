from pathlib import Path
import hashlib,ast,difflib,json
r=Path(__file__).resolve().parent
old=(r/'test_uniform_m4.py').read_text(encoding='utf8')
assert hashlib.sha256((r/'test_uniform_m4.py').read_bytes()).hexdigest()=='9045cdcb6ab704ba6b8f78508e2afbab5b5ee40496cc85fdb42dc6d56f30fa4f'
pairs=[('m=4\n','m=int(sys.argv[1])\nassert 4<=m<=127\n'),
 ('range(4,132)','range(m,132)'),('range(6,130)','range(m+2,130)'),
 ('p[n-2-4]','p[n-2-m]'),('t[n-2-4]','t[n-2-m]'),
 ('p[n-4]','p[n-m]'),('t[n-4]','t[n-m]'),("'degrees':[6,129]","'degrees':[m+2,129]"),
 ('Finite m4 full four-term l1 bounds only; monotonic domination of every m>=4','Finite selected-m full four-term l1 bounds only; monotonic domination of every larger m'),
 ("ROOT/'M4_UNIFORM_DIAGNOSTIC.json'","ROOT/f'M{m}_UNIFORM_DIAGNOSTIC_V2.json'")]
new=old
for a,b in pairs:
 assert a in new,a
 new=new.replace(a,b)
ast.parse(new)
for n,t in [('test_uniform_m_v2.py',new),('UNIFORM_PROBE_V2.diff',''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='test_uniform_m4.py',tofile='test_uniform_m_v2.py')))]:
 with (r/n).open('x',encoding='utf8',newline='\n') as f:f.write(t)
print(json.dumps({'new_driver_sha256':hashlib.sha256(new.encode()).hexdigest(),'old_unchanged':(r/'test_uniform_m4.py').read_text(encoding='utf8')==old}))
