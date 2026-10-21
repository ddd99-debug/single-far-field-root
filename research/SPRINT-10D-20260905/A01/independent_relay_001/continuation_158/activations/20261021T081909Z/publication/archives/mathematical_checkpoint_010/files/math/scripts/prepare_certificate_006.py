"""Fix duplicate extended prefix on imported __file__; retain failed005 unchanged."""
from pathlib import Path
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
old=ROOT/'results/c158/certificate_005';new=ROOT/'results/c158/certificate_006';new.mkdir()
change="Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))"
prov=[]
for p in old.iterdir():
    if p.suffix!='.py' and p.name not in ['INPUT.json','SOURCE_PROVENANCE.json']:continue
    raw=p.read_bytes()
    out=raw.decode('utf8').replace(change,'Path(__file__).resolve().parent').encode('utf8') if p.suffix=='.py' else raw
    (new/p.name).write_bytes(out)
    prov.append(dict(name=p.name,old_sha256=hashlib.sha256(raw).hexdigest(),new_sha256=hashlib.sha256(out).hexdigest()))
(new/'PATH_REPAIR_PROVENANCE.json').write_text(json.dumps(prov,indent=2)+'\n')
s=(ROOT/'results/c158/scripts/surface_005.py').read_text().replace('certificate_005','certificate_006')
(ROOT/'results/c158/scripts/surface_006.py').write_text(s)
print('Prepared006; mathematical graph unchanged; failed005 preserved.')
