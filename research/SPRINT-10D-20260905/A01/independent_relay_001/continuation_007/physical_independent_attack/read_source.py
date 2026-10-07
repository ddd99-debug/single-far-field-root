"""Read only the needed primary-source sections; do not publish the PDF."""
import hashlib
import io
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from pypdf import PdfReader

url = 'https://www.maths.tcd.ie/EMIS/journals/EJDE/Monographs/01/chpt3.pdf'
with urllib.request.urlopen(url, timeout=60) as response:
    data = response.read()
    final_url = response.url
reader = PdfReader(io.BytesIO(data))
found = []
for i, page in enumerate(reader.pages):
    s = page.extract_text()
    if any(t in s for t in ['Theorem 6.4', 'Theorem 6.5', 'Theorem 6.6', 'k-regular']):
        found.append(i)
        print('PDF index', i)
        print(s)
meta = {'utc': datetime.now(timezone.utc).isoformat(), 'requested_url': url,
        'final_url': final_url, 'bytes': len(data),
        'sha256': hashlib.sha256(data).hexdigest(), 'pages': len(reader.pages),
        'printed_pdf_page_indices': found, 'pdf_persisted': False,
        'scope': 'Existing pypdf; direct public primary-source access, no installation.'}
(Path(__file__).parent / 'SOURCE_ACCESS.json').write_text(json.dumps(meta, indent=2), encoding='utf-8')
print(json.dumps(meta, indent=2))
