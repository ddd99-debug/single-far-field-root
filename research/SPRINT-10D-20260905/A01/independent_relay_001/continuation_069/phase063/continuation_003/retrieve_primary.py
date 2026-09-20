from pathlib import Path
import urllib.request,hashlib,json,datetime,subprocess,shutil
P=Path(__file__).resolve().parent;D=P/'primary';D.mkdir(exist_ok=True)
r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':'https://arxiv.org/pdf/1212.1565v1'}
try:
    with urllib.request.urlopen(r['url'],timeout=45) as q:
        b=q.read();r.update(status=q.status,content_type=q.headers.get('Content-Type'))
    (D/'1212.1565v1.pdf').write_bytes(b)
    r.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    exe=shutil.which('pdftotext')
    if exe and b.startswith(b'%PDF'):
        p=subprocess.run([exe,'-layout',str(D/'1212.1565v1.pdf'),str(D/'1212.1565v1.txt')],capture_output=True)
        r.update(extraction_exit=p.returncode,stderr=p.stderr.decode('utf8','replace'))
    else:r['extraction']='not run: installed tool unavailable or not PDF'
except Exception as e:r['error']=repr(e)
(D/'FETCH.json').write_text(json.dumps(r,indent=2),encoding='utf8')
print(json.dumps(r))
