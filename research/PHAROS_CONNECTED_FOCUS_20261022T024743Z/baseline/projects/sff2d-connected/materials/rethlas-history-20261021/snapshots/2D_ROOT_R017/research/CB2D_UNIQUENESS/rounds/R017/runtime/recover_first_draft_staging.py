from pathlib import Path
import subprocess,json,hashlib,datetime
r=Path(__file__).resolve().parents[1];repo=r.parents[3]
prefix=r.relative_to(repo).as_posix()+'/'
g=lambda *a:subprocess.check_output(['git',*a],cwd=repo)
req=json.loads((r/'runtime/FIRST_DRAFTS_002_REQUEST.json').read_text())
assert g('rev-parse','HEAD').decode().strip()==req['parent']
paths=g('diff','--cached','--name-only').decode().splitlines()
assert paths and all(p.startswith(prefix) and p in req['files'] for p in paths)
rel=prefix+'runtime/production_goal_rpc/RPC.jsonl';p=repo/rel
a=p.read_bytes();b=g('show',':'+rel)
event={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'failed_tag':'FIRST_DRAFTS_002','commit_not_created':True,'head':req['parent'],'log_path':rel,'live_stat_size':p.stat().st_size,'live_read_size':len(a),'index_size':len(b),'local_sha256':hashlib.sha256(a).hexdigest(),'index_sha256':hashlib.sha256(b).hexdigest(),'newline_normalization_explains_difference':a.replace(b'\r\n',b'\n')==b,'cause':'Observed open-file metadata/index mismatch; no mathematical or approval failure. Exact OS cause not established.','recovery':'Unstage only this failed attempt owned R017 paths; keep working bytes and original failure receipts; skip live log until writer STOP receipt.','paths':paths}
snapshot=r/'runtime/FIRST_DRAFTS_002_LIVE_RPC_SNAPSHOT.jsonl'
with snapshot.open('xb') as f:f.write(a)
pathfile=r/'runtime/FIRST_DRAFTS_002_UNSTAGE_PATHS.txt'
with pathfile.open('x',encoding='utf-8') as f:f.write('\n'.join(paths)+'\n')
x=subprocess.run(['git','restore','--staged','--pathspec-from-file='+str(pathfile)],cwd=repo,capture_output=True)
event['unstage_return']={'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')}
with (r/'delivery/FIRST_DRAFTS_002_FAILURE_AND_RECOVERY.json').open('x',encoding='utf-8') as f:json.dump(event,f,ensure_ascii=False,indent=2);f.write('\n')
x.check_returncode();assert not g('diff','--cached','--name-only').strip()
print(json.dumps({k:v for k,v in event.items() if k!='paths'}))
