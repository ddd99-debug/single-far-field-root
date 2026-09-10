"""Read selected pages of the author-hosted primary book in memory only.
No third-party PDF or full text is written to the publication tree.
"""
import hashlib, io, json, sys, urllib.request
from pathlib import Path
from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')
URL = 'https://www.michaellevitin.net/Book/TSG230529.pdf'
HERE = Path(__file__).resolve().parent
request = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/pdf'})
with urllib.request.urlopen(request, timeout=120) as response:
    raw = response.read()
    final_url = response.url
reader = PdfReader(io.BytesIO(raw))
print(json.dumps({'url': final_url, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'pdf_pages': len(reader.pages)}))
pages = [int(x) for x in sys.argv[1:]]
records = []
for index in pages:
    text = reader.pages[index].extract_text()
    records.append({'pdf_page_zero_based': index, 'extracted_utf8_bytes': len(text.encode()), 'extracted_utf8_sha256': hashlib.sha256(text.encode()).hexdigest()})
    print('\nPDF PAGE ZERO BASED ' + str(index) + '\n' + text)
if pages:
    out = HERE / ('PRIMARY_READ_' + '-'.join(map(str, pages)) + '.json')
    with out.open('xb') as f:
        f.write((json.dumps({'url': URL, 'resolved_url': final_url, 'pdf_bytes': len(raw), 'pdf_sha256': hashlib.sha256(raw).hexdigest(), 'full_pdf_read_claimed': False, 'pages_actually_extracted': records, 'full_third_party_pdf_or_text_saved': False}, indent=2) + '\n').encode())
