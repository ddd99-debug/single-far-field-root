from pathlib import Path
import hashlib, importlib.util, json, urllib.request

base = Path(__file__).resolve().parent / 'primary_sources'
base.mkdir(exist_ok=True)
url = 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url, timeout=30) as response:
    pdf = response.read()
    info = {'requested_url':url, 'final_url':response.url, 'http_status':response.status}
path = base / 'KIR93.pdf'
path.write_bytes(pdf)
info.update({'bytes':len(pdf), 'sha256':hashlib.sha256(pdf).hexdigest()})
info['available_readers'] = {name:importlib.util.find_spec(name) is not None for name in ['pypdf','pdfplumber','pypdfium2']}
if info['available_readers']['pypdfium2']:
    import pypdfium2 as pdfium
    document = pdfium.PdfDocument(str(path))
    info['page_count'] = len(document)
    for index in range(2,9):
        page = document[index]
        (base / f'kirsch_page_{index+80}.txt').write_text(page.get_textpage().get_text_range(), encoding='utf-8')
        if index in [3,6,7]:
            page.render(scale=1.5).to_pil().save(base / f'kirsch_page_{index+80}.png')
else:
    raise RuntimeError('Existing PDF renderer unavailable; no installation attempted')
(base / 'access_log.json').write_text(json.dumps(info,indent=2)+'\n', encoding='utf-8')
print(json.dumps(info,indent=2))
