from pathlib import Path
import urllib.request
import subprocess
import json
from datetime import datetime, timezone

root = Path(__file__).resolve().parent
dst = root / 'sources'
dst.mkdir(exist_ok=True)
url = 'https://arxiv.org/pdf/2311.09844v2'
pdf = dst / '2311.09844v2.pdf'
txt = dst / '2311.09844v2.txt'
record = {'utc': datetime.now(timezone.utc).isoformat(), 'url': url}
try:
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read()
    if not data.startswith(b'%PDF'):
        raise ValueError('Response is not a PDF')
    pdf.write_bytes(data)
    result = subprocess.run([r'D:\texlive\2023\bin\windows\pdftotext.exe', '-layout', str(pdf), str(txt)], capture_output=True, text=True)
    record.update(bytes=len(data), extraction_exit=result.returncode, stdout=result.stdout, stderr=result.stderr)
    result.check_returncode()
except Exception as exc:
    record.update(error_type=type(exc).__name__, error=str(exc))
(dst / 'FETCH_RECORD.json').write_text(json.dumps(record, indent=2)+'\n', encoding='utf-8')
print(json.dumps(record, ensure_ascii=True))
