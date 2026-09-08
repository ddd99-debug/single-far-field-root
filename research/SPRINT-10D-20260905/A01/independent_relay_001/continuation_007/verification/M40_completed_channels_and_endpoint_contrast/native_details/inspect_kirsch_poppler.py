"""Inspect mathematical primary literature using existing Poppler only."""
from pathlib import Path
import urllib.request,hashlib,json,datetime,shutil,subprocess

root=Path(__file__).resolve().parent/'sources'
root.mkdir(exist_ok=True)
url='https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url,timeout=30) as response:
    raw=response.read()
    status=response.status
path=root/'KIR93.pdf'
path.write_bytes(raw)
renderer=shutil.which('pdftoppm')
extractor=shutil.which('pdftotext')
if not renderer or not extractor:raise RuntimeError('Existing Poppler executables unavailable')
image=root/'kirsch_printed_p83.png'
subprocess.run([renderer,'-f','4','-singlefile','-scale-to','1700','-png',str(path),str(image.with_suffix(''))],check=True,capture_output=True)
text_path=root/'kirsch_printed_pp82_88.txt'
subprocess.run([extractor,'-f','3','-l','9','-layout',str(path),str(text_path)],check=True,capture_output=True)
record={'url':url,'http_status':status,'byte_count':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'renderer':renderer,'extractor':extractor,'text_sha256':hashlib.sha256(text_path.read_bytes()).hexdigest(),'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(root/'kirsch_retrieval.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
