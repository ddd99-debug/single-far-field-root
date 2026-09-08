from pathlib import Path
import urllib.request, hashlib, json, subprocess, shutil

base=Path(__file__).resolve().parent/'primary_sources'
base.mkdir(exist_ok=False)
url='https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url,timeout=30) as response:
    data=response.read(); status=response.status
pdf=base/'KIR93.pdf'
pdf.write_bytes(data)
commands=[['pdftotext','-f','3','-l','9','-layout','-enc','UTF-8',str(pdf),str(base/'printed_82_88.txt')],
          ['pdftoppm','-f','4','-l','4','-scale-to','1500','-png','-singlefile',str(pdf),str(base/'printed_83')]]
logs=[]
for j,cmd in enumerate(commands):
    cmd[0]=shutil.which(cmd[0])
    p=subprocess.run(cmd,capture_output=True)
    (base/f'command_{j}.stdout.log').write_bytes(p.stdout)
    (base/f'command_{j}.stderr.log').write_bytes(p.stderr)
    logs.append({'command':cmd,'exit_code':p.returncode})
record={'url':url,'http_status':status,'sha256':hashlib.sha256(data).hexdigest(),'byte_count':len(data),'commands':logs}
(base/'source_binding.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
