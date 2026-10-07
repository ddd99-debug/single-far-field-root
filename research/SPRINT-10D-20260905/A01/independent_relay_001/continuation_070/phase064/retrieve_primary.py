from pathlib import Path
import urllib.request,hashlib,json,datetime,subprocess,shutil
P=Path(__file__).resolve().parent;D=P/'primary';D.mkdir(exist_ok=True)
out=[]
for paper in ['1505.02453v1','1307.7930v1']:
    r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':'https://arxiv.org/pdf/'+paper}
    try:
        with urllib.request.urlopen(r['url'],timeout=45) as q:
            b=q.read();r.update(status=q.status,content_type=q.headers.get('Content-Type'))
        (D/(paper+'.pdf')).write_bytes(b)
        r.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        exe=shutil.which('pdftotext')
        if exe and b.startswith(b'%PDF'):
            p=subprocess.run([exe,'-layout',str(D/(paper+'.pdf')),str(D/(paper+'.txt'))],capture_output=True)
            r.update(extraction_exit=p.returncode,stderr=p.stderr.decode('utf8','replace'))
        else:r['extraction']='not run'
    except Exception as e:r['error']=repr(e)
    out.append(r)
(D/'FETCH.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(out))
