from pathlib import Path
from urllib.request import Request, urlopen
import hashlib, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

BASE=Path(__file__).resolve().parent/'sources'
BASE.mkdir(parents=True, exist_ok=True)
SOURCES=[('TSG230529','https://michaellevitin.net/Book/TSG230529.pdf'),
         ('colton','https://library2.msri.org/books/Book47/files/colton.pdf')]

def fetch(source):
    name,url=source
    req=Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/pdf'})
    data=urlopen(req,timeout=45).read()
    dest=BASE/(name+'.pdf')
    dest.write_bytes(data)
    proc=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(dest),str(BASE/(name+'.txt'))],capture_output=True,text=True)
    record={'name':name,'url':url,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'pdftotext_exit':proc.returncode,'stderr':proc.stderr,'python':sys.version}
    (BASE/(name+'.receipt.json')).write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(record),flush=True)
    if proc.returncode: raise RuntimeError(proc.stderr)

if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(fetch,SOURCES))
