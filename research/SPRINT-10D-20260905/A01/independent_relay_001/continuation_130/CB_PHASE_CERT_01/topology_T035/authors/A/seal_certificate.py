"""Integrity and role-local manifest only; no new mathematical calculation."""
from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[4]
fixed={
 'ANGULAR_CERTIFICATE.json':'56dc59eb2614f50afefe077ba34b08f4874923e293a977ace2f2bea61026f23c',
 'ANGULAR_EXTENSION_12_17.json':'d36091396ff04d748c536cb417700ffad890913b5af0ebff6e9be8a310c10e5e'
}
for name,expected in fixed.items():
    assert hashlib.sha256((OUT/name).read_bytes()).hexdigest()==expected
index=[]
for n in range(18):
    p=OUT/('MODE_'+str(n).zfill(2)+'.json')
    b=p.read_bytes()
    record=json.loads(b)
    assert record['n']==n
    index.append({'n':n,'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(OUT/'SELECTED_HEAD_INDEX.json').write_text(json.dumps({'modes':index,'fixed_even_degree':32,'fixed_odd_degree':33,'original_packets_unchanged':True,'utc':datetime.now(timezone.utc).isoformat()},indent=2)+'\n',encoding='utf-8')
extra='results/c018_topology/T035/authors/B/002_SAFE_HEAD_CUTOFF.md'
b=(ROOT/extra).read_bytes()
(OUT/'READ_SUPPLEMENT_002.json').write_text(json.dumps({'path':extra,'read_range':'FULL','bytes':len(b),'lines':len(b.decode('utf-8-sig').splitlines()),'sha256':hashlib.sha256(b).hexdigest(),'use':'coordination only; not a premise of the independently derived angular certificate'},indent=2)+'\n',encoding='utf-8')
outcome={'operation':'role-local byte sealing; original packet unchanged checks passed','exit_code':0,'owned_pending_requests':[],'owned_active_processes':[]}
(OUT/'SEAL_RETURN.json').write_text(json.dumps(outcome,indent=2)+'\n',encoding='utf-8')
lines=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name!='CHECKSUMS.sha256':
        lines.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(OUT).as_posix())
(OUT/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'sealed_files':len(lines),'mode_count':len(index),'original_packets_unchanged':True,'owned_pending_requests':[]}))
