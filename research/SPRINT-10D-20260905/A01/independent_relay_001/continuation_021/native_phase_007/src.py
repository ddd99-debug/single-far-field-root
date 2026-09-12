from pathlib import Path
import urllib.request,subprocess,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
u='https://www.math.purdue.edu/~stefanop/publications/SCATTERING.pdf'
data=urllib.request.urlopen(u,timeout=60).read()
(p/'SP.pdf').write_bytes(data)
r=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(p/'SP.pdf'),str(p/'SP.txt')],capture_output=True,text=True)
(p/'src.json').write_bytes(json.dumps({'url':u,'bytes':len(data),'extract_exit':r.returncode,'stderr':r.stderr},indent=2).encode())
print(json.dumps({'bytes':len(data),'exit':r.returncode}))
