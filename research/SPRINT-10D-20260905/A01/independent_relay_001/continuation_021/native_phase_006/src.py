from pathlib import Path
import urllib.request,hashlib,json,subprocess
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
url='https://www.math.uni-bremen.de/zetem/cms/media.php/276/insideOutsideObstacle-v5.pdf'
data=urllib.request.urlopen(url,timeout=60).read()
(p/'LP.pdf').write_bytes(data)
r=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(p/'LP.pdf'),str(p/'LP.txt')],capture_output=True,text=True)
(p/'src.json').write_bytes(json.dumps({'url':url,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'extract_exit':r.returncode,'stderr':r.stderr},indent=2).encode())
print('primary PDF downloaded, extraction exit',r.returncode)
