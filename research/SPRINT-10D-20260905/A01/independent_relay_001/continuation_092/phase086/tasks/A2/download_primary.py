from pathlib import Path
import json, traceback, urllib.request

base = Path(__file__).resolve().parent
out = base / 'primary'
out.mkdir(exist_ok=True)
record = {'url': 'https://arxiv.org/pdf/0810.3268', 'purpose': 'Read exact outgoing DtN radiation identity and normal convention; no inverse theorem imported.'}
try:
    raw = urllib.request.urlopen(record['url'], timeout=60).read()
    (out/'0810.3268.pdf').write_bytes(raw)
    from pypdf import PdfReader
    reader = PdfReader(out/'0810.3268.pdf')
    (out/'0810.3268.txt').write_text('\n\n'.join(p.extract_text() or '' for p in reader.pages), encoding='utf-8')
    record.update(status='downloaded_and_extracted', pages=len(reader.pages), bytes=len(raw))
except Exception:
    record.update(status='failed', error=traceback.format_exc())
(out/'RETRIEVAL.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
print(json.dumps(record))
