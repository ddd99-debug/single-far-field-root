from pathlib import Path
import urllib.request, subprocess, json, hashlib, datetime
base=Path(__file__).resolve().parent
dest=base/'sources'; dest.mkdir(exist_ok=True)
url='https://arxiv.org/pdf/1709.00894'
record={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':url}
try:
    with urllib.request.urlopen(url,timeout=60) as r:
        data=r.read(); record.update(status=r.status,content_type=r.headers.get('Content-Type'))
    pdf=dest/'1709.00894.pdf'; pdf.write_bytes(data)
    record.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    run=subprocess.run(['pdftotext','-layout',str(pdf),str(dest/'1709.00894.txt')],capture_output=True,text=True,encoding='utf-8',errors='replace')
    record.update(extract_returncode=run.returncode,stdout=run.stdout,stderr=run.stderr)
except Exception as e:
    record.update(error=repr(e))
(dest/'FETCH.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
