from pathlib import Path
import urllib.request, hashlib, json, datetime, subprocess, shutil
P=Path(__file__).resolve().parent
D=P/'primary'; D.mkdir(exist_ok=True)
records=[]
for name,url in [('2206.15006v3.pdf','https://arxiv.org/pdf/2206.15006')]:
    r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':url}
    try:
        with urllib.request.urlopen(url,timeout=45) as q:
            b=q.read(); r.update(status=q.status,content_type=q.headers.get('Content-Type'))
        (D/name).write_bytes(b); r.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        exe=shutil.which('pdftotext')
        if exe and b.startswith(b'%PDF'):
            p=subprocess.run([exe,'-layout',str(D/name),str(D/(name+'.txt'))],capture_output=True)
            r.update(extraction_exit=p.returncode,stderr=p.stderr.decode('utf8','replace'))
        else:r['extraction']='not run: installed pdftotext unavailable or not PDF'
    except Exception as e:r['error']=repr(e)
    records.append(r)
(D/'FETCH.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf8')
print(json.dumps(records,ensure_ascii=False))
