"""Check local targets in the six R017 delivery documents, without modifying proofs."""
from pathlib import Path
import datetime, hashlib, json, re
root = Path(__file__).resolve().parents[1]
rows = []; missing = []
for name in ['REPORT.md', 'PROOF_INVENTORY.md', 'REVIEW_SCOPE.md', 'DEPENDENCIES.md', 'RESUME.md', 'CONTROL_AND_DELIVERY.md']:
    p = root / name; data = p.read_bytes()
    links = []
    for link in re.findall(r'\]\(([^)]+)\)', data.decode('utf-8')):
        if link.startswith(('https:', 'http:', '#')): continue
        target = (p.parent / link.split('#')[0]).resolve()
        ok = target.is_relative_to(root) and target.exists()
        links.append({'target': link, 'exists_in_R017': ok})
        if not ok: missing.append({'document': name, 'target': link})
    rows.append({'document': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'links': links})
out = {'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'documents': rows,
       'all_link_targets_exist': not missing, 'missing': missing, 'mathematical_acceptance': False,
       'control_document_note': 'This pre-pause document hash identifies the mathematics-publication version; final control receipts are appended after real pause.'}
with (root / 'delivery/FINAL_MATH_006_LINK_AUDIT.json').open('x', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2); f.write('\n')
print(json.dumps({'documents': len(rows), 'all_link_targets_exist': not missing, 'missing': missing}))
assert not missing
