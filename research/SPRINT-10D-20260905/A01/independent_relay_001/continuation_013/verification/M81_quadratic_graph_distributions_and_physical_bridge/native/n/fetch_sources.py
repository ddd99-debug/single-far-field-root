from pathlib import Path
import hashlib,json,urllib.request,subprocess
root=Path(__file__).resolve().parent/'sources'
root.mkdir(exist_ok=True)
records=[]
for key in ['2304.02318v1','1507.02624','1608.06738v1']:
    url='https://arxiv.org/pdf/'+key
    raw=urllib.request.urlopen(url,timeout=40).read()
    assert raw.startswith(b'%PDF')
    pdf=root/(key+'.pdf')
    with pdf.open('xb') as f:f.write(raw)
    proc=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(pdf),str(pdf.with_suffix('.txt'))],capture_output=True)
    assert proc.returncode==0,proc.stderr
    records.append({'url':url,'pdf':pdf.name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'extraction_exit_code':proc.returncode})
with (root/'MANIFEST.json').open('x',encoding='utf-8') as f:json.dump(records,f,indent=2)
print(json.dumps(records,indent=2))
