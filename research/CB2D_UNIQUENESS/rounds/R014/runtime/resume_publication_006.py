"""Retry the same fixed commit after a recorded Git HTTP upload failure."""
from publication import *
TAG='FINAL_MATH_006';REF='145d97576dbc5b9e1818a5c9064ff46a0acf7b87'
assert git('rev-parse','HEAD').decode().strip()==REF
assert not git('diff','--cached','--name-only').strip()
assert not (D/f'{TAG}_PUBLICATION.json').exists()
old=json.loads((R/f'{TAG}_PUSH_RETURN.json').read_text())
assert old['code']!=0 and 'curl 65' in old['stderr']
request=json.loads((R/f'{TAG}_REQUEST.json').read_text())
args=['wsl','-e','gh','api','repos/ddd99-debug/single-far-field-root/git/ref/heads/'+BRANCH,'--jq','.object.sha']
x=subprocess.run(args,capture_output=True,timeout=55)
put(R/f'{TAG}_REMOTE_REF_BEFORE_RETRY.json',{'at_utc':now(),'argv':args,'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')})
x.check_returncode();remote=x.stdout.decode().strip()
assert remote in {request['parent'],REF},'Unexpected remote movement; no force push'
if remote!=REF:
 args=['wsl','-e','git','-C','/mnt/g/CB2D-R001-20261016','-c','credential.helper=','-c','credential.helper=!gh auth git-credential','-c','http.postBuffer=16777216','push','origin',BRANCH]
 put(R/f'{TAG}_PUSH_RETRY_001_REQUEST.json',{'at_utc':now(),'argv':args,'commit':REF,'same_commit':True,'force':False,'configuration_change':'Command-scoped HTTP post buffer only; no persistent/shared config mutation','first_failure_preserved':True})
 x=subprocess.run(args,capture_output=True,timeout=55)
 put(R/f'{TAG}_PUSH_RETRY_001_RETURN.json',{'at_utc':now(),'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')})
 x.check_returncode()
paths=git('diff-tree','--no-commit-id','--name-only','-r',REF).decode().splitlines()
assert paths and all(p.startswith(PREFIX) for p in paths)
put(D/f'{TAG}_PUBLICATION.json',{'at_utc':now(),'commit':REF,'branch':BRANCH,'files':paths,'initial_push_failed':True,'recovery':'Same commit, command-scoped HTTP buffer retry, no force/config/clock change'})
report=readback(TAG,REF,paths)
print(json.dumps({'commit':REF,'files':len(paths),'all_equal':report['all_equal'],'initial_failure_preserved':True}))
