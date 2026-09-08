"""Read-only primary-literature retrieval and one-page formula inspection."""
from pathlib import Path
import urllib.request,hashlib,json,datetime,shutil,subprocess
import pypdfium2

root=Path(__file__).resolve().parent/'sources'
root.mkdir(exist_ok=True)
url='https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url,timeout=30) as response:
    raw=response.read()
    status=response.status
path=root/'KIR93.pdf'
path.write_bytes(raw)
doc=pypdfium2.PdfDocument(raw)
renderer=shutil.which('pdftoppm')
image=root/'kirsch_printed_p83.png'
if renderer:
    subprocess.run([renderer,'-f','4','-singlefile','-scale-to','1700','-png',str(path),str(image.with_suffix(''))],check=True)
else:
    doc[3].render(scale=1.7).to_pil().save(image)
pages=[]
for i in range(2,9):
    text=doc[i].get_textpage().get_text_range()
    (root/f'kirsch_pdf_index_{i}.txt').write_text(text,encoding='utf-8')
    pages.append({'pdf_index':i,'printed_page':i+80,'text_sha256':hashlib.sha256(text.encode()).hexdigest()})
record={'url':url,'http_status':status,'byte_count':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'pages':len(doc),'renderer':renderer or 'existing pypdfium2','inspection_pages':pages,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(root/'kirsch_retrieval.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
