from pathlib import Path
import urllib.request, json, datetime, hashlib, subprocess
base=Path(__file__).resolve().parent
out=base/'primary'; out.mkdir(exist_ok=True)
sources={
 'joshi_lionheart_9911212':'https://arxiv.org/pdf/math/9911212',
 'lakshtanov_0810_3268':'https://arxiv.org/pdf/0810.3268',
 'costabel_le_louer_shape':'https://costabel.perso.math.cnrs.fr/publis/CoFLL_shape_derivatives_20100206.pdf'
}
log=[]
for name,url in sources.items():
 row={'name':name,'url':url,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 mathematical research'})
  with urllib.request.urlopen(req,timeout=45) as response: data=response.read(); row['status']=response.status
  (out/(name+'.pdf')).write_bytes(data)
  row.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
  r=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(out/(name+'.pdf')),str(out/(name+'.txt'))],capture_output=True,text=True,encoding='utf-8',errors='replace')
  row.update(extract_exit=r.returncode,stdout=r.stdout,stderr=r.stderr)
 except Exception as exc: row['error']=repr(exc)
 log.append(row)
(base/'PRIMARY_RETRIEVAL.json').write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(log,ensure_ascii=False,indent=2))
