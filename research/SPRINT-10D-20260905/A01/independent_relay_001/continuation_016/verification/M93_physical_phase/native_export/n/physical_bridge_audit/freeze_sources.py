from pathlib import Path
from urllib.request import urlopen, Request
import json, hashlib, datetime
root=Path(__file__).parent
sources={
 'dufva_sarvas_sten_2008.pdf':'https://www.jpier.org/ac_api/download.php?id=07121203',
 'dlmf_34_3.html':'https://dlmf.nist.gov/34.3',
 'dlmf_10_49.html':'https://dlmf.nist.gov/10.49',
 'dlmf_10_50.html':'https://dlmf.nist.gov/10.50',
 'dlmf_10_51.html':'https://dlmf.nist.gov/10.51',
 'dlmf_10_53.html':'https://dlmf.nist.gov/10.53',
 'dlmf_10_60.html':'https://dlmf.nist.gov/10.60',
 'chandler_wilde_et_al_2012.pdf':'https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf',
}
results=[]
for name,url in sources.items():
 rec={'filename':name,'url':url,'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30) as response:
   data=response.read()
  (root/name).write_bytes(data)
  rec.update(status='saved',bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
 except Exception as exc:
  rec.update(status='retrieval_failure',error=repr(exc))
 results.append(rec)
 print(json.dumps(rec),flush=True)
(root/'source_provenance.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
