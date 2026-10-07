from pathlib import Path
import urllib.request, hashlib, json, datetime, subprocess, shutil
P=Path(__file__).resolve().parent
D=P/'primary'; D.mkdir(exist_ok=True)
url='https://arxiv.org/pdf/2309.00273v1'
r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':url}
try:
    with urllib.request.urlopen(url,timeout=45) as q:
        b=q.read();r.update(status=q.status,content_type=q.headers.get('Content-Type'))
    f=D/'2309.00273v1.pdf';f.write_bytes(b)
    r.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    exe=shutil.which('pdftotext')
    if exe and b.startswith(b'%PDF'):
        p=subprocess.run([exe,'-layout',str(f),str(D/'2309.00273v1.txt')],capture_output=True)
        r.update(extraction_exit=p.returncode,stderr=p.stderr.decode('utf8','replace'))
    else:r['extraction']='not run; unavailable installed tool or not PDF'
except Exception as e:r['error']=repr(e)
(D/'FETCH.json').write_text(json.dumps(r,indent=2),encoding='utf8')
print(json.dumps(r))
