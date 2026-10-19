from pathlib import Path
import json,shutil,hashlib,datetime,sys,os
R=Path(__file__).resolve().parents[1];role,stage=sys.argv[1:3]
assert role in {'A','B','C','main','R1','R2'} and stage.replace('_','').isalnum()
native='generation' if role=='main' else role
src=R/'results/frozen'/stage;dst=R/'native'/native/'input/inbox'/stage
assert src.is_dir() and (src/'FROZEN_MANIFEST.json').is_file() and not dst.exists()
shutil.copytree(src,dst)
entry={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'FROZEN_READY','folder':'input/inbox/'+stage,'manifest_sha256':hashlib.sha256((src/'FROZEN_MANIFEST.json').read_bytes()).hexdigest(),'files':[{'path':p.relative_to(dst).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in dst.rglob('*') if p.is_file()]}
statusfile=R/'native'/native/'input/R012_INBOX_STATUS.json'
status=json.loads(statusfile.read_text(encoding='utf-8')) if statusfile.exists() else {'round':'R012','entries':{}}
assert stage not in status['entries'] or status['entries'][stage]['status']=='PENDING'
status['entries'][stage]=entry
tmp=statusfile.with_suffix('.tmp');tmp.write_text(json.dumps(status,indent=2)+'\n',encoding='utf-8');os.replace(tmp,statusfile)
receipt=R/'runtime'/f'{role.upper()}_INPUT_DELIVERY_{stage}.json'
with receipt.open('x',encoding='utf-8') as f:json.dump(entry,f,indent=2);f.write('\n')
print(json.dumps({'role':role,'stage':stage,'files':len(entry['files']),'status':'FROZEN_READY'}))
