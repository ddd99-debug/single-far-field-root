from pathlib import Path
import urllib.request,json,hashlib,datetime,concurrent.futures
here=Path(__file__).resolve().parent/'primary'
here.mkdir(exist_ok=True)
urls=[('Le_Louer_publications.html','https://www.utc.fr/~flelouer/recherche.html'),('UPM_92642.html','https://oa.upm.es/92642/')]
def fetch(item):
 name,url=item
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=30) as response:
   b=response.read(); status=response.status; final=response.url
  p=here/name; assert not p.exists(); p.write_bytes(b)
  return {'url':url,'final_url':final,'status':status,'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'scope':'primary contextual page only; no complete paper theorem imported'}
 except Exception as e: return {'url':url,'error':repr(e),'classification':'retrieval_failure_not_mathematical_falsity'}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool: out=list(pool.map(fetch,urls))
record={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'records':out,'note':'This is a later direct retrieval for archival; not claimed byte-identical to web tool parsed output.'}
p=here/'FETCH.json'; assert not p.exists(); p.write_bytes((json.dumps(record,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
print(json.dumps(record,ensure_ascii=False))
