from pathlib import Path
import json,shutil,hashlib,datetime,sys,os
R=Path(__file__).resolve().parents[1];stage=sys.argv[1]
assert stage.replace('_','').isalnum()
src=R/'results/frozen'/stage;dst=R/'native/generation/input/inbox'/stage
assert src.is_dir() and not dst.exists(),stage
shutil.copytree(src,dst)
entry={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'FROZEN_READY','folder':'input/inbox/'+stage,'manifest_sha256':hashlib.sha256((src/'FROZEN_MANIFEST.json').read_bytes()).hexdigest(),'files':[{'path':p.relative_to(dst).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in dst.rglob('*') if p.is_file()]}
statusfile=R/'native/generation/input/R012_INBOX_STATUS.json'
status=json.loads(statusfile.read_text(encoding='utf-8')) if statusfile.exists() else {'round':'R012','entries':{}}
assert stage not in status['entries'] or status['entries'][stage]['status']=='PENDING'
status['entries'][stage]=entry
tmp=statusfile.with_suffix('.tmp');tmp.write_text(json.dumps(status,indent=2)+'\n',encoding='utf-8');os.replace(tmp,statusfile)
(R/'runtime'/('MAIN_INPUT_DELIVERY_'+stage+'.json')).write_text(json.dumps(entry,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stage':stage,'files':len(entry['files']),'status':'FROZEN_READY'}))
