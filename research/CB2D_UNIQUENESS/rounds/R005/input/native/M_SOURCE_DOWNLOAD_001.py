import json, pathlib, urllib.request, hashlib
out=pathlib.Path('input/sources/Huang_Complex_Variables_II.pdf')
record={'url':'https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf','destination':str(out),'tls':'default verified context; no override'}
try:
    with urllib.request.urlopen(record['url'],timeout=30) as response:
        body=response.read()
    out.write_bytes(body)
    record.update(status='DOWNLOADED',bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
    import fitz
    doc=fitz.open(out)
    text='\n'.join(page.get_text() for page in doc)
    out.with_suffix('.txt').write_text(text,encoding='utf-8')
    record.update(extraction='PyMuPDF',pages=len(doc))
except Exception as exc:
    record.update(error=type(exc).__name__+': '+str(exc))
pathlib.Path('runtime/M_SOURCE_DOWNLOAD_001_RETURN.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
