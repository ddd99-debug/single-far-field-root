from pathlib import Path
import json,hashlib,datetime
r=Path(__file__).resolve().parents[1];dst=r/'native/generation/input/inbox/COORDINATOR_005';assert not dst.exists();dst.mkdir(parents=True)
src=r/'results/COORDINATOR_KERNEL_JUMP_005.md';b=src.read_bytes();(dst/src.name).write_bytes(b)
data={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':src.relative_to(r).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'independence':'Coordinator derived this before reading frozen MAIN003. It has not been sent to main or R previously and is author-only; independent coincident derivation is not independent terminal acceptance.'}
(dst/'INPUT_MANIFEST.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
(r/'runtime/MAIN_004_INPUT_DELIVERY.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data))
