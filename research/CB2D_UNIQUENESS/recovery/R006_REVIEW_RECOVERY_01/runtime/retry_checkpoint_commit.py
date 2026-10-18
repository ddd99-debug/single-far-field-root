from publication_support import *
tag='CHECKPOINT_01'
assert git('rev-parse','HEAD').decode().strip()=='f2dca3b52dd6849c7c80390443edceaec896e717'
paths=git('diff','--cached','--name-only').decode().splitlines()
assert len(paths)==167 and all(p.startswith(PREFIX) for p in paths)
# Preserve the preparation-time manifest; the sealed manifest binds exact index bytes.
mp=D/f'{tag}_CONTENT_MANIFEST.json'
(D/f'{tag}_PRESTAGE_CONTENT_MANIFEST.json').write_bytes(mp.read_bytes())
manifest=json.loads(mp.read_text(encoding='utf-8'))
manifest['at_utc']=now();manifest['byte_scope']='Exact staged Git index bytes at retry, excluding this self-referential manifest.'
manifest['files']=[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for p in paths if p!=mp.relative_to(REPO).as_posix() for b in [git('show',':'+p)]]
put(mp,manifest)
subprocess.run(['git','add','-f','--',mp.relative_to(REPO).as_posix()],cwd=REPO,check=True)
args=['git','-c','user.name=ddd99-debug','-c','user.email=291098338+ddd99-debug@users.noreply.github.com','commit','-m','CB2D R006 recovery: CHECKPOINT_01 (finite postmortem only)']
put(R/'CHECKPOINT_01_RETRY_REQUEST.json',{'at_utc':now(),'argv':args,'reason':'Windows and WSL Git lack configured author identity. Reuse exact per-command identity documented in fixed R006 publication flow. No shared config changes.','previous_failed_return':'CHECKPOINT_01_COMMIT_RETURN.json'})
r=subprocess.run(args,cwd=REPO,capture_output=True);put(R/'CHECKPOINT_01_RETRY_COMMIT_RETURN.json',{'at_utc':now(),'code':r.returncode,'stdout':r.stdout.decode(errors='replace'),'stderr':r.stderr.decode(errors='replace')});r.check_returncode()
ref=git('rev-parse','HEAD').decode().strip()
args=['wsl','-e','git','-C','/mnt/g/CB2D-R001-20261016','-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin',BRANCH]
put(R/f'{tag}_PUSH_REQUEST.json',{'at_utc':now(),'argv':args,'commit':ref})
r=subprocess.run(args,capture_output=True,timeout=55);put(R/f'{tag}_PUSH_RETURN.json',{'at_utc':now(),'code':r.returncode,'stdout':r.stdout.decode(errors='replace'),'stderr':r.stderr.decode(errors='replace')});r.check_returncode()
put(D/f'{tag}_PUBLICATION.json',{'at_utc':now(),'commit':ref,'branch':BRANCH,'files':paths})
print(json.dumps({'commit':ref,'files':len(paths)}),flush=True)
report=readback(tag,ref,paths)
print(json.dumps({'remote_all_equal':report['all_equal'],'files':len(report['files'])}),flush=True)
