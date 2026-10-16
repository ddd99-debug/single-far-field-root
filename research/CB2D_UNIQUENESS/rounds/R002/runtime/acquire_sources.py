"""Acquire only explicitly requested fixed Git blobs into R002 references."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
REPO = R.parents[4]
BASE = R / 'native/generation/data/cb2d/CB2D-R001-20261016.refs'
spec = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
receipts = []
for row in spec:
    ref, source_path = row['ref'], row['path']
    response = subprocess.run(['git', 'show', ref + ':' + source_path], cwd=REPO, capture_output=True)
    receipt = {**row, 'at_utc': datetime.now(timezone.utc).isoformat(), 'exit_code': response.returncode}
    if response.returncode:
        receipt['stderr'] = response.stderr.decode('utf-8', errors='replace')
        receipt['status'] = 'NOT_ACQUIRED'
    else:
        data = response.stdout
        actual_hash = hashlib.sha256(data).hexdigest()
        if actual_hash != row['expected_sha256']:
            raise RuntimeError('Requested source hash mismatch: ' + source_path)
        target = (BASE / row['local_path']).resolve()
        if not target.is_relative_to(BASE.resolve()):
            raise RuntimeError('Destination outside isolated R002 references')
        if target.exists() and target.read_bytes() != data:
            raise RuntimeError('Existing source differs; no overwrite')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        receipt.update(bytes=len(data), sha256=actual_hash,
            git_blob_sha1=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
            status='ACQUIRED_HASH_VERIFIED_NOT_READ_BY_SUPERVISOR')
    receipts.append(receipt)
with (BASE / 'R002_SOURCE_ADDITIONS.jsonl').open('a', encoding='utf-8') as stream:
    for row in receipts:
        stream.write(json.dumps(row, ensure_ascii=False) + '\n')
out = R / (Path(sys.argv[1]).stem + '_RECEIPTS.json')
out.write_text(json.dumps(receipts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(receipts, ensure_ascii=False, indent=2))
raise SystemExit(0 if all(r['exit_code'] == 0 for r in receipts) else 1)
