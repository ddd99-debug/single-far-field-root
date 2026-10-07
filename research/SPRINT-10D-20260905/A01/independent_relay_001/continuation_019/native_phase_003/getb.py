from pathlib import Path
from urllib.request import Request,urlopen
import hashlib,json,subprocess
p=Path(__file__).resolve().parent
url='https://arxiv.org/pdf/0906.0219'
with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60) as r:
    data=r.read();status=r.status
(p/'B09.pdf').write_bytes(data)
s=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(p/'B09.pdf'),str(p/'B09.txt')],capture_output=True,text=True)
log=dict(url=url,status=status,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),extract_exit=s.returncode,stdout=s.stdout,stderr=s.stderr)
(p/'bsource.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
print(json.dumps(log));assert s.returncode==0
