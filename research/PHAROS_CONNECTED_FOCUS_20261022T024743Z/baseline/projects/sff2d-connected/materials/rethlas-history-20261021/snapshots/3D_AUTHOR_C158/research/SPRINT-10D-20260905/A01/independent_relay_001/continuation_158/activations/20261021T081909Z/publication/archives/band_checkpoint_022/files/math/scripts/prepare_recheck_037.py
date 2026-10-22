"""Create a read-only exact recheck from the frozen successful assembly graph."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().with_name('assemble_018.py')
q=p.with_name('recheck_band_037.py');assert not q.exists()
s=p.read_text(encoding='utf8')
a="out=O/f'PHYSICAL_CERTIFICATE_018_{key}.json';assert not out.exists()"
b="out=O/f'PHYSICAL_CERTIFICATE_018_{key}.json';assert out.exists();saved_certificate=json.loads(out.read_text(encoding='utf8'))"
assert s.count(a)==1;s=s.replace(a,b)
a="out.write_text(json.dumps(rec,indent=2)+'\\n')"
assert s.count(a)==1;s=s.replace(a,"assert rec==saved_certificate, 'stored physical certificate differs from exact reconstruction'")
s=s.replace('Exact assembly for one complete C158 six-band certificate; no sampling claims.','Read-only exact reconstruction of one completed C158 physical certificate.')
q.write_text(s,encoding='utf8')
r=q.with_name('RECHECK_SOURCE_BINDING_037.json');assert not r.exists()
r.write_text(json.dumps(dict(source='assemble_018.py',source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
    recheck=q.name,recheck_sha256=hashlib.sha256(q.read_bytes()).hexdigest(),
    changes=['Require existing certificate instead of absent output','Compare the entire reconstructed object instead of writing it','Docstring only'],
    classification='author-side read-only reproducibility checker, not independent native review'),indent=2)+'\n',encoding='utf8')
print(q.name)
