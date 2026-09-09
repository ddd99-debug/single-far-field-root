"""Download primary mathematical references inside this lane; no installations."""
from pathlib import Path
import hashlib, json, subprocess, urllib.request

root = Path(__file__).resolve().parents[4]
dest = root / 'data/relay001/continuation_015_boundary.refs/fresh_sources'
logdir = root / 'logs/relay001/continuation_015_boundary'
dest.mkdir(parents=True, exist_ok=True)
logdir.mkdir(parents=True, exist_ok=True)
sources = {
    'ikehata_2001_06947': 'https://arxiv.org/pdf/2001.06947',
    'lin_hu_ellipse_continuation': 'https://my.nankai.edu.cn/_upload/article/files/b7/86/e529188948769fd00179fc2a96be/5662b29d-9cee-4215-8db2-9460a16dcb16.pdf',
    'ramm_697': 'https://www.math.ksu.edu/~ramm/papers/697.pdf',
    'liu_1610_03237': 'https://arxiv.org/pdf/1610.03237',
}
records = []
for name, url in sources.items():
    rec = {'id': name, 'url': url}
    try:
        pdf = dest / (name + '.pdf')
        if not pdf.exists():
            request = urllib.request.Request(url, headers={'User-Agent': 'Mathematical research source retrieval'})
            with urllib.request.urlopen(request, timeout=45) as response:
                data = response.read()
            if not data.startswith(b'%PDF'):
                raise ValueError('Response was not a PDF')
            pdf.write_bytes(data)
        txt = dest / (name + '.txt')
        proc = subprocess.run(['pdftotext', '-layout', str(pdf), str(txt)], capture_output=True, text=True)
        rec.update(sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(), extract_returncode=proc.returncode,
                   extract_stdout=proc.stdout, extract_stderr=proc.stderr,
                   pdf=str(pdf.relative_to(root)), text=str(txt.relative_to(root)))
    except Exception as exc:
        rec['error'] = repr(exc)
    records.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
logpath = logdir / 'source_retrieval.json'
if logpath.exists():
    records = json.loads(logpath.read_text(encoding='utf-8')) + records
logpath.write_text(json.dumps(records, indent=2), encoding='utf-8')
