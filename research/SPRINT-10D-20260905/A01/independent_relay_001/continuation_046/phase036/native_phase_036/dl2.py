from pathlib import Path
import urllib.request,json,subprocess,hashlib
p=Path(__file__).resolve().parent;d=p/'downloads';d.mkdir(exist_ok=True)
url='https://arxiv.org/pdf/math-ph/0011034v1'
rec={'url':url,'paper_id':'Ramm2000','arxiv_id':'math-ph/0011034v1','purpose':'Public primary PDF; no credential or account route.'}
try:
 req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/pdf'})
 data=urllib.request.urlopen(req,timeout=60).read();assert data.startswith(b'%PDF')
 (d/'R.pdf').write_bytes(data)
 run=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(d/'R.pdf'),str(d/'R.txt')],capture_output=True,text=True)
 rec.update(pdf_sha256=hashlib.sha256(data).hexdigest(),extract_returncode=run.returncode,stdout=run.stdout,stderr=run.stderr)
except Exception as e:rec['error']=repr(e)
(p/'DL2.json').write_bytes((json.dumps(rec,indent=2)+'\n').encode());print(json.dumps(rec,indent=2))
