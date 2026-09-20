from pathlib import Path
import urllib.request,json,hashlib,subprocess
from datetime import datetime,timezone
p=Path(__file__).resolve().parent/'primary';p.mkdir(exist_ok=True)
url='https://www.math.cmu.edu/~rcristof/pdf/WGSpring17/Daners%20-%20Dirichlet%20problems%20on%20varying%20domains.pdf'
rec={'utc':datetime.now(timezone.utc).isoformat(),'url':url,'purpose':'Read original published primary paper; context for domain convergence, not a black-box outgoing scattering theorem'}
try:
    with urllib.request.urlopen(url,timeout=30) as r: data=r.read();rec['http_status']=r.status
    f=p/'Daners_2003.pdf';f.write_bytes(data)
    rec.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    if not data.startswith(b'%PDF'):raise RuntimeError('Response not PDF; preserve bytes')
    q=subprocess.run(['pdftotext','-layout',str(f),str(p/'Daners_2003.txt')],capture_output=True,text=True)
    rec.update(extraction_exit=q.returncode,stderr=q.stderr,stdout=q.stdout)
except Exception as e:rec.update(error_type=type(e).__name__,error=str(e))
(p.parent/'PRIMARY_RETRIEVAL.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8')
print(json.dumps(rec,ensure_ascii=True))
