from pathlib import Path
import json,hashlib,datetime,sys,shutil
ROOT=Path(__file__).resolve().parents[1];role,stage=sys.argv[1:3]
assert role in {'P','C','R','main','R1','R2'}
native='generation' if role=='main' else role
source=ROOT/'native'/native/'results'/'cb2d'/'CB2D-R001-20261016'
dest=ROOT/'results/frozen'/stage
assert (ROOT/'runtime/dispatches'/stage/'COMPLETION.json').exists(),'Freeze only completed role stages'
completion=json.loads((ROOT/'runtime/dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
assert completion['exit_code']==0 and completion['final_exists'],'Do not silently freeze failed or interrupted draft as completed'
assert source.is_dir(),'Missing expected own role results directory'
assert not dest.exists(),'Preserve previous freeze'
dest.mkdir(parents=True);rows=[]
for p in sorted(source.rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts:
  b=p.read_bytes();rel=p.relative_to(source);q=dest/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);rows.append({'path':rel.as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
manifest={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'native_role':role,'native_stage':stage,'source':str(source),'files':rows,'author_proof_not_automatically_accepted':True}
(dest/'FROZEN_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stage':stage,'files':len(rows),'proofs':[x for x in rows if x['path'].endswith('.md')]}))
