from pathlib import Path
import urllib.request, hashlib, json, subprocess
from datetime import datetime, timezone
root=Path(__file__).resolve().parent
dest=root/'primary'
dest.mkdir(exist_ok=True)
records=[]
for name,url in [('Bui_Thanh_Ghattas_2011.pdf','https://www.oden.utexas.edu/media/reports/2011/1120.pdf'),('Bonnet_Guzina_2015.html','https://pmc.ncbi.nlm.nih.gov/articles/PMC4528664/')]:
    rec={'url':url,'file':'primary/'+name,'utc':datetime.now(timezone.utc).isoformat()}
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=60) as response:
            data=response.read()
            rec['http_status']=response.status
        (dest/name).write_bytes(data)
        rec.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),status='downloaded')
        if name.endswith('.pdf'):
            out=subprocess.run(['pdftotext','-layout',str(dest/name),str(dest/name.replace('.pdf','.txt'))],capture_output=True)
            rec['pdftotext']={'exit_code':out.returncode,'stdout':out.stdout.decode('utf-8',errors='replace'),'stderr':out.stderr.decode('utf-8',errors='replace')}
    except Exception as exc:
        rec.update(status='tool_error',error_type=type(exc).__name__,error=str(exc))
    records.append(rec)
(root/'PRIMARY_RETRIEVAL.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(records,ensure_ascii=True))
