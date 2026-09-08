from pathlib import Path
import hashlib
import json
import urllib.request
import pypdfium2 as pdfium

out = Path(__file__).resolve().parent
url = 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url, timeout=45) as response:
    data = response.read()
    metadata = {'url': url, 'final_url': response.url, 'http_status': response.status,
                'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
(out / 'KIR93.pdf').write_bytes(data)
pdf = pdfium.PdfDocument(data)
metadata['pages'] = len(pdf)
texts = []
for index in range(2, 9):
    page = pdf[index]
    textpage = page.get_textpage()
    texts.append(f'=== PRINTED PAGE {80+index}; PDF INDEX {index} ===\n' + textpage.get_text_range())
    if index in (3, 4, 6, 7):
        page.render(scale=1.6).to_pil().save(out / f'kirsch_page_{80+index}.png')
(out / 'KIR93_relevant_pages.txt').write_text('\n\n'.join(texts), encoding='utf-8')
(out / 'primary_access.json').write_text(json.dumps(metadata, indent=2)+'\n', encoding='utf-8')
print(json.dumps(metadata, indent=2))
