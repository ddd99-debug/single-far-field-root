from pathlib import Path
from urllib.request import urlopen, Request
import subprocess, hashlib, json
base=Path(__file__).resolve().parent
items=[]
for name,url in [('K93.pdf','https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'),('D18.tex','https://dlmf.nist.gov/10.49.E18.tex'),('D17.tex','https://dlmf.nist.gov/10.49.E17.tex')]:
    with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60) as r:
        data=r.read(); status=r.status
    (base/name).write_bytes(data)
    items.append(dict(file=name,url=url,status=status,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
r=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(base/'K93.pdf'),str(base/'K93.txt')],capture_output=True,text=True)
items.append(dict(action='pdftotext',exit_code=r.returncode,stdout=r.stdout,stderr=r.stderr))
(base/'sources.json').write_text(json.dumps(items,indent=2),encoding='utf-8')
print(json.dumps(items,indent=2))
assert r.returncode==0
