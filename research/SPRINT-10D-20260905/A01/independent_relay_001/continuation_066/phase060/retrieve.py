from pathlib import Path
import urllib.request, json, datetime, subprocess, hashlib

OUT = Path(__file__).resolve().parent
records = []
for url, name in [
    ('http://127.0.0.1:8092/health', 'service_health_before.json'),
    ('https://arxiv.org/pdf/2005.01541v1', 'Borges_Lai_2005.01541v1.pdf'),
]:
    rec = {'url': url, 'destination': name, 'utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(url, timeout=45) as response:
            data = response.read()
            rec.update(status=response.status, headers=dict(response.headers), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        (OUT / name).write_bytes(data)
        rec['success'] = True
    except Exception as exc:
        rec.update(success=False, error=repr(exc))
    records.append(rec)
    (OUT / 'retrieval_log.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(rec, ensure_ascii=True))
pdf = OUT / 'Borges_Lai_2005.01541v1.pdf'
if pdf.exists():
    cmd = ['D:/texlive/2023/bin/windows/pdftotext.exe', '-layout', str(pdf), str(OUT / 'Borges_Lai_2005.01541v1.txt')]
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    record = {'command': cmd, 'returncode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr}
    (OUT / 'extraction_log.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(record, ensure_ascii=True))
