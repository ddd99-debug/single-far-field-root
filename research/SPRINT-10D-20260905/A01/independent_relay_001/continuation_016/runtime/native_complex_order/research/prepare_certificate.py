from pathlib import Path
import hashlib, json, difflib
base=Path.cwd()
lane='relay001/continuation_016_complex_order'
src=base/'data'/f'{lane}.refs/original_code/certify_blocks.py'
dest=base/'results'/lane
archive=dest/'archive';archive.mkdir(exist_ok=True)
raw=src.read_bytes()
old=b'continuation_016_signed_transform'
new=b'continuation_016_complex_order'
assert raw.count(old)==1
changed=raw.replace(old,new)
(archive/'certify_blocks.original.py').write_bytes(raw)
(dest/'certify_blocks.py').write_bytes(changed)
diff=''.join(difflib.unified_diff(raw.decode().splitlines(True),changed.decode().splitlines(True),fromfile='staged original',tofile='matching lane execution source'))
(archive/'certify_blocks.diff').write_text(diff,encoding='utf-8')
record={'original_path':str(src.relative_to(base)),'original_sha256':hashlib.sha256(raw).hexdigest(),'executed_path':str((dest/'certify_blocks.py').relative_to(base)),'executed_sha256':hashlib.sha256(changed).hexdigest(),'replacement_count':1,'change':'output lane only; mathematical and numerical logic unchanged'}
(archive/'certificate_adaptation.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))
