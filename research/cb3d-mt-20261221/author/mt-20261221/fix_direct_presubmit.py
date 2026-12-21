from serve_review import O,digest,memory_append
from pathlib import Path
import json,datetime
def sub(s):
 for n in range(27,31):s=s.replace(r'\tag{P'+str(n)+'}',r'\tag{D'+str(n-7)+'}')
 return s
q=O/'review-direct'
assert not (q/'started.json').exists()
prev=O/'direct-before-tag-fix'
prev.mkdir()
a=json.loads((q/'scope.json').read_bytes())
r=json.loads((q/'request.json').read_bytes())
rid=a['problem_id']
f=O/'direct-face.md'
(prev/'direct-face.md').write_bytes(f.read_bytes())
f.write_bytes(sub(f.read_text('utf8')).encode())
for n in ['scope.json','manuscript.md','request.json']:(prev/n).write_bytes((q/n).read_bytes())
i=r['proof'].index('# A uniform bound for every finite combination')
r['proof']=r['proof'][:i]+sub(r['proof'][i:])
r['proof']=r['proof'].replace('and $e_m=(a_m,a_m,\\gamma_m)$ in the orthonormal frame','and $e_m=(a_m,a_m,\\gamma_m)$, $a_m=\\cos\\lambda_m/\\sqrt2$, $\\gamma_m=\\sin\\lambda_m$ in the orthonormal frame')
a['proof_sha256']=digest(r['proof'].encode())
a['prepared_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert not (q/'started.json').exists()
for p in [q/'manuscript.md',Path('results')/rid/'blueprint.md']:p.write_bytes(r['proof'].encode())
for n,d in [('scope',a),('request',r)]:(q/(n+'.json')).write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode())
memory_append(rid,'proof_steps',dict(id='preflight',title='Four display identifiers and ray abbreviations before first submission. Previous preparation retained.',proof_sha256=a['proof_sha256']))
print(a['proof_sha256'])
