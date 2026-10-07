from pathlib import Path
from urllib.request import Request, urlopen
import json, datetime, subprocess

root=Path(__file__).resolve().parent
dest=root/'sources'
dest.mkdir(exist_ok=True)
items=[('Nirenberg1959','https://www.numdam.org/item/ASNSP_1959_3_13_2_115_0.pdf'),('DuyckaertsGrigisMartinez2015','https://arxiv.org/pdf/1504.05425')]
out=[]
for name,url in items:
    row={'name':name,'url':url,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        payload=urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45).read()
        (dest/(name+'.pdf')).write_bytes(payload)
        p=subprocess.run(['pdftotext','-layout',str(dest/(name+'.pdf')),str(dest/(name+'.txt'))],capture_output=True,text=True)
        row.update(bytes=len(payload),extract_exit=p.returncode,extract_stderr=p.stderr)
    except Exception as e: row['error']=repr(e)
    out.append(row)
(root/'SOURCE_FETCH.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
