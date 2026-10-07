from pathlib import Path
import requests, subprocess, json, hashlib
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
url='https://arxiv.org/pdf/1902.05798'
r=requests.get(url,timeout=90); r.raise_for_status()
(p/'N19.pdf').write_bytes(r.content)
c=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(p/'N19.pdf'),str(p/'N19.txt')],capture_output=True,text=True)
(p/'src.json').write_text(json.dumps({'url':url,'status':r.status_code,'sha256':hashlib.sha256(r.content).hexdigest(),'extract_exit':c.returncode,'stdout':c.stdout,'stderr':c.stderr},indent=2),encoding='utf-8')
print('download',r.status_code,len(r.content),'extract',c.returncode)
