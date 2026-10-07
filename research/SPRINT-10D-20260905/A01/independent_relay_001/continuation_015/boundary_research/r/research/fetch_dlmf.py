from pathlib import Path
import urllib.request, json, hashlib
root = Path(__file__).resolve().parents[4]
dest = root / 'data/relay001/continuation_015_boundary.refs/fresh_sources'
records = []
for key in ['10.53.E1', '10.49.E1', '10.49.E6', '10.51.E1']:
    url = 'https://dlmf.nist.gov/' + key + '.tex'
    rec = {'source': 'NIST_DLMF', 'formula': key, 'url': url}
    try:
        with urllib.request.urlopen(url,timeout=40) as response:
            data = response.read()
        path = dest / ('dlmf_' + key + '.tex')
        path.write_bytes(data)
        rec.update(path=str(path.relative_to(root)),sha256=hashlib.sha256(data).hexdigest(),text=data.decode())
    except Exception as exc:
        rec['error'] = repr(exc)
    print(json.dumps(rec))
    records.append(rec)
(root / 'logs/relay001/continuation_015_boundary/dlmf_retrieval.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
