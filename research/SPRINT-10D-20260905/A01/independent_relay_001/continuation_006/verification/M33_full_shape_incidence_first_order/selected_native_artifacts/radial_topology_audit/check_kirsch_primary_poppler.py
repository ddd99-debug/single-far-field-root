from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import urllib.request

out = Path(__file__).resolve().parent
url = 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url, timeout=45) as response:
    data = response.read()
    metadata = {'url': url, 'final_url': response.url, 'http_status': response.status,
                'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
pdf = out / 'KIR93.pdf'
pdf.write_bytes(data)
pdftotext = shutil.which('pdftotext')
pdftoppm = shutil.which('pdftoppm')
metadata['pdftotext'] = pdftotext
metadata['pdftoppm'] = pdftoppm
subprocess.run([pdftotext, '-f', '3', '-l', '9', '-layout', '-enc', 'UTF-8', str(pdf), str(out / 'KIR93_relevant_pages.txt')], check=True)
for index in (3, 4, 6, 7):
    subprocess.run([pdftoppm, '-f', str(index+1), '-l', str(index+1), '-scale-to', '1700', '-singlefile', '-png', str(pdf), str(out / f'kirsch_page_{80+index}')], check=True)
(out / 'primary_access.json').write_text(json.dumps(metadata, indent=2)+'\n', encoding='utf-8')
print(json.dumps(metadata, indent=2))
