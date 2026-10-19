"""Local byte binding and read-scope inventory; no network and no services."""
from pathlib import Path
import hashlib,json

root=Path.cwd().resolve()
out=root/'results/c150'
refs=root/'data/c150.refs'
sha=lambda raw:hashlib.sha256(raw).hexdigest()
sources=json.loads((refs/'FIXED_SOURCE_MAP.json').read_bytes())
checks=[]
for s in sources:
    path=(root/s['local']).resolve()
    assert path.is_relative_to(root)
    raw=path.read_bytes()
    assert len(raw)==s['bytes'] and sha(raw)==s['sha256'],s['id']
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==s['git_blob_sha1']
    checks.append({'id':s['id'],'local':s['local'],'bytes':len(raw),'sha256':sha(raw),'exact':True})
fixed=[]
for p in sorted((refs/'fixed_input').iterdir()):
    if p.is_file():
        raw=p.read_bytes()
        fixed.append({'path':p.relative_to(root).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
for line in (refs/'fixed_input/CHECKSUMS.sha256').read_text().splitlines():
    digest,name=line.split(None,1)
    assert sha((refs/'fixed_input'/name).read_bytes())==digest

proof=(refs/'proof2').read_bytes()
request=json.loads((refs/'math_review_002_REQUEST.json').read_bytes())
assert request['proof'].encode()==proof
assert request['statement'].encode()==(refs/'review_002_STATEMENT').read_bytes()
inline=[]
for d in request['dependencies']:
    raw=d['proof_inline'].encode()
    assert len(raw)==d['bytes'] and sha(raw)==d['sha256']
    assert raw in proof,d['path']
    inline.append({'path':d['path'],'sha256':sha(raw),'bytes':len(raw),'bound_in_proof2':True,'historical_scope':d.get('consumed')})
report={'round':'c150','mode':'offline binding only; NOT re-verification of C149','sources':checks,'fixed_input':fixed,'inline_dependencies':inline,'new_mathematical_acceptance':False,'backend_attestation':'UNKNOWN'}
(out/'INPUT_BYTE_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'restored_sources_checked':len(checks),'fixed_files_checked':len(fixed),'inline_dependencies_bound':len(inline),'new_verification':False}))
