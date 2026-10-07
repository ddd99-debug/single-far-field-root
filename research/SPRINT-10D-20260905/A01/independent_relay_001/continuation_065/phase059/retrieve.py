from pathlib import Path
import urllib.request, json, hashlib, datetime
P=Path(__file__).resolve().parent
rows=[]
for name,url in [('symmetry.pdf','https://arxiv.org/pdf/1310.5178'),('SERVICE_HEALTH_RAW.json','http://127.0.0.1:8092/health')]:
    row={'name':name,'url':url,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:
            data=r.read(); row['status']=r.status; row['content_type']=r.headers.get('Content-Type')
        (P/name).write_bytes(data)
        row.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    except Exception as e: row.update(error_type=type(e).__name__,error=str(e))
    rows.append(row)
(P/'RETRIEVAL.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
print(json.dumps(rows,indent=2))
