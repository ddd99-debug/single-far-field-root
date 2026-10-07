"""Retrieve only mathematical primary sources with the existing standard library."""
from pathlib import Path
import hashlib
import json
import urllib.request

out = Path(__file__).resolve().parent / 'primary_sources'
out.mkdir(exist_ok=True)
urls = {
    'KIR93.pdf': 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf',
    '10.53.E1.tex': 'https://dlmf.nist.gov/10.53.E1.tex',
    '10.53.E2.tex': 'https://dlmf.nist.gov/10.53.E2.tex',
    '10.49.E17.tex': 'https://dlmf.nist.gov/10.49.E17.tex',
    '10.49.E18.tex': 'https://dlmf.nist.gov/10.49.E18.tex',
}
records = []
for name, url in urls.items():
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read()
        record = {'name': name, 'url': url, 'final_url': response.url,
                  'status': response.status, 'bytes': len(data),
                  'sha256': hashlib.sha256(data).hexdigest()}
    (out / name).write_bytes(data)
    records.append(record)
(out / 'retrieval.json').write_text(json.dumps(records, indent=2) + '\n', encoding='utf-8')
print(json.dumps(records, indent=2))
