from pathlib import Path
import urllib.request, subprocess, json, hashlib
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
(p/'sources').mkdir(exist_ok=True)
records=[]
for name,url in [('CaoDiaoLiuZou2019','https://arxiv.org/pdf/1909.10174'),('Kirsch1993','https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf')]:
 rec={'name':name,'url':url,'utc':datetime.now(timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  data=urllib.request.urlopen(req,timeout=45).read()
  assert data.startswith(b'%PDF'),data[:80]
  f=p/'sources'/(name+'.pdf');f.write_bytes(data)
  result=subprocess.run(['pdftotext','-layout',str(f),str(f.with_suffix('.txt'))],capture_output=True,text=True,encoding='utf-8',errors='replace')
  rec.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),extract_exit=result.returncode,extract_stdout=result.stdout,extract_stderr=result.stderr)
 except Exception as e:rec.update(error=repr(e))
 records.append(rec)
(p/'SOURCE_FETCH.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(records,indent=2))
