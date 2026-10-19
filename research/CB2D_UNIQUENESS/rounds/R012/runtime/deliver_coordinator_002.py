from pathlib import Path
import sys,json,hashlib,datetime,shutil,os
R=Path(__file__).resolve().parents[1];role=sys.argv[1]
assert role in {'C','main'}
native='generation' if role=='main' else role
src=R/'results/COORDINATOR_JOINT_CONTROL_IDENTITY_002.md'
dst=R/'native'/native/'input/inbox/COORDINATOR_002'
assert not dst.exists();dst.mkdir(parents=True)
shutil.copyfile(src,dst/src.name)
b=src.read_bytes();entry={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'FROZEN_READY','folder':'input/inbox/COORDINATOR_002','scope':'author-level coordinator mathematical input, not independently accepted','notation':'Omega and Sigma are the finite R001 filled envelope and its entire boundary; indexed cells C and buried walls retain their R001 meanings.','files':[{'path':src.name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}]}
(dst/'FROZEN_MANIFEST.json').write_text(json.dumps(entry,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
entry['manifest_sha256']=hashlib.sha256((dst/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()
sf=R/'native'/native/'input/R012_INBOX_STATUS.json';status=json.loads(sf.read_text(encoding='utf-8'))
assert 'COORDINATOR_002' not in status['entries'];status['entries']['COORDINATOR_002']=entry
tmp=sf.with_suffix('.tmp');tmp.write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');os.replace(tmp,sf)
with (R/'runtime'/f'{role.upper()}_INPUT_DELIVERY_COORDINATOR_002.json').open('x',encoding='utf-8') as f:json.dump(entry,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'role':role,'files':1,'status':'FROZEN_READY'}))
