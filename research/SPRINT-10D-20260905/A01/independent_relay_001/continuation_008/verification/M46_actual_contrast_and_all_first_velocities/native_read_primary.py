from pathlib import Path
import urllib.request, hashlib, json
import pypdfium2 as pdfium

base=Path(__file__).resolve().parent/'primary_sources'
base.mkdir(exist_ok=False)
url='https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url,timeout=30) as response:
    data=response.read()
    status=response.status
(base/'KIR93.pdf').write_bytes(data)
pdf=pdfium.PdfDocument(data)
pages=[]
for p in range(2,9):
    page=pdf[p]
    body=page.get_textpage().get_text_range()
    (base/f'printed_{p+80}.txt').write_text(body,encoding='utf-8')
    pages.append({'pdf_page_index':p,'printed_page':p+80})
for p in [3,6,7]:
    pdf[p].render(scale=1.5).to_pil().save(base/f'printed_{p+80}.png')
record={'url':url,'http_status':status,'sha256':hashlib.sha256(data).hexdigest(),'byte_count':len(data),'pages':pages}
(base/'source_binding.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
