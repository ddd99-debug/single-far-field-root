"""Read-only primary literature retrieval for the current private audit."""
from pathlib import Path
from urllib.request import urlopen
import hashlib, json

dest = Path(__file__).resolve().parent / 'primary_sources'
dest.mkdir(exist_ok=True)
sources = {
    'KIR93.pdf': 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf',
    'DLMF_10_49.html': 'https://dlmf.nist.gov/10.49',
    'DLMF_10_51.html': 'https://dlmf.nist.gov/10.51',
}
records=[]
for name,url in sources.items():
    path=dest/name
    if path.exists():
        raise FileExistsError(path)
    with urlopen(url, timeout=45) as response:
        data=response.read()
        records.append({'name':name,'requested_url':url,'final_url':response.url,'http_status':response.status,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
    path.write_bytes(data)
(dest/'retrieval.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
print(json.dumps(records,indent=2))
