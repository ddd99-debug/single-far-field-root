"""Freeze only R004 preparation evidence while native research is not active."""
import hashlib,json,re,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;REPO=R.parents[4]
PREFIX='research/CB2D_UNIQUENESS/rounds/R004/'
TASK='d3c06eb9eb2349042485f9e02015217bec8db181'
BRANCH='root/cb2d-r004-20261016'
def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def write(name,obj):(R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args):return subprocess.check_output(['git',*args],cwd=REPO)
def actual(args):
    p=subprocess.run(args,cwd=REPO,capture_output=True)
    return {'argv':args,'observed_at_utc':now(),'returncode':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')}
assert not (R/'PREFLIGHT_PUBLICATION.json').exists()
assert not (R/'ACTIVATION_BINDING.json').exists() and not (R/'RUN_CLOCK.json').exists()
assert git('branch','--show-current').decode().strip()==BRANCH
assert git('rev-parse','HEAD').decode().strip()==TASK
assert not git('diff','--cached','--name-only').strip()
assert json.loads((R/'INPUT_REMOTE_READBACK.json').read_text(encoding='utf-8'))['all_byte_equal']
old=json.loads((R/'OLD_ROUNDS_IMMUTABILITY_BASELINE.json').read_text(encoding='utf-8'))
assert all((REPO/x['path']).is_file() and sha((REPO/x['path']).read_bytes())==x['sha256'] for x in old['files'])
for name in ['TASK.md','NEW_PROBE.md','MANIFEST.json']:assert (ROUND/name).read_bytes()==git('show',TASK+':'+PREFIX+name)
human=ROUND/'input/HUMAN_REQUEST.md';b=human.read_bytes()
write('HUMAN_REQUEST_BINDING.json',{'saved_at_utc':now(),'source':'Complete visible current user request; UI/envelope metadata excluded.','path':'input/HUMAN_REQUEST.md','serialization':'UTF-8, LF separators, including the saved terminal LF; not asserted to be raw chat transport bytes.','bytes':len(b),'sha256':sha(b),'fixed_task_commit':TASK})
env_raw=(R/'ENVIRONMENT_RECEIPTS.json').read_bytes();env=json.loads(env_raw)
for c in env['components'].values():
    state=c.get('status',{})
    c['status']={'returncode':state.get('returncode'),'dirty':bool(state.get('stdout','').strip()),'entry_count':len(state.get('stdout','').splitlines()),'omission':'Existing installed-workspace filenames retained in local raw receipt only.'}
env['local_original_receipt_sha256']=sha(env_raw);write('ENVIRONMENT_PUBLIC.json',env)
reads=[]
for rel,call in [
 ('delivery/REPORT.md','13d4d7'),('results/NEW_RELATION.md','13d4d7'),
 ('results/DEPENDENCIES.md','1b03a0'),('results/reviews/ROOT_ADJUDICATION.md','1b03a0'),
 ('results/RESUME.md','e33e3b')]:
    path='research/CB2D_UNIQUENESS/rounds/R003/'+rel;b=(REPO/path).read_bytes()
    assert b==git('show','bc186502cd5b1e35e47640b0dc34d61cc6199ba6:'+path)
    reads.append({'path':path,'commit':'bc186502cd5b1e35e47640b0dc34d61cc6199ba6','bytes':len(b),'sha256':sha(b),'read_scope':'Full UTF-8 text returned and read by supervisor; not an independent mathematical review.','actual_exec_chunk_id':call})
write('SUPERVISOR_PREFLIGHT_READING.json',{'recorded_at_utc':now(),'files':reads,'R004_input_full_reads':{'TASK.md':'3cdafe','NEW_PROBE.md':'34faf8','MANIFEST.json':'d0714d'},'targeted_index_chunk_id':'154f99','limitation':'New probe has been read as an unverified proposal. Its mathematical reconstruction and author dispatch are not yet performed while the same Goal is paused.'})
selected=['TASK.md','NEW_PROBE.md','MANIFEST.json','.gitattributes','input/HUMAN_REQUEST.md']
runtime=[
 'PREFLIGHT.md','INITIAL_GOAL_OBSERVATION.json','GOAL_PREFLIGHT_LATEST.json',
 'INITIAL_LOCAL_STATE_RETURN.json','INITIAL_PROCESS_QUERY_RETURN.json','PRELAUNCH_PROCESS_CHECK.json',
 'OLD_ROUNDS_IMMUTABILITY_BASELINE.json','TASK_FETCH_REQUEST.json','TASK_FETCH_ACTUAL_RETURN.json',
 'BRANCH_CREATE_REQUEST.json','BRANCH_CREATE_ACTUAL_RETURN.json','INPUT_VERIFICATION.json',
 'TASK_INPUT_VERIFICATION_ACTUAL_RETURN.json','INPUT_SOURCE_PATHS.txt','INPUT_READBACK_REQUEST.json',
 'INPUT_REMOTE_READBACK.json','INPUT_READBACK_ACTUAL_RETURN.json','REMOTE_R004_REF_OBSERVATION.json',
 'TASK_COMMIT_SCOPE_ACTUAL_RETURN.json','NATIVE_INTERFACE_HELP.json','HUMAN_REQUEST_BINDING.json',
 'ENVIRONMENT_PUBLIC.json','SUPERVISOR_PREFLIGHT_READING.json',
 'verify_and_bind_input.py','collect_environment.py','remote_readback.py','publish_preflight.py']
selected+=['runtime/'+x for x in runtime]
paths=[PREFIX+x for x in selected]
secret=re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|sk-[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|encrypted_content"\s*:\s*"|protected_payload"\s*:\s*"')
files={}
for p in paths:
    b=(REPO/p).read_bytes();assert not secret.search(b),p
    files[p]={'bytes':len(b),'sha256':sha(b)}
write('PREFLIGHT_MANIFEST.json',{'prepared_at_utc':now(),'round':'CB2D-R004','status':'PREPARED_NOT_EXECUTED','fixed_task_commit':TASK,'files':files,'not_claimed':'No new theorem, native activation, T0, Goal restoration, verifier health, or whole-problem verification is claimed.'})
paths.append(PREFIX+'runtime/PREFLIGHT_MANIFEST.json')
(R/'PREFLIGHT_PATHS.txt').write_text('\n'.join(paths)+'\n',encoding='utf-8')
cmd=['git','add','--pathspec-from-file='+str(R/'PREFLIGHT_PATHS.txt')]
commit=['git','-c','user.name=ddd99-debug','-c','user.email=291098338+ddd99-debug@users.noreply.github.com','commit','--quiet','-m','CB2D R004: verify fixed task and preserve same-project preflight']
write('PREFLIGHT_PUBLICATION_REQUEST.json',{'saved_before_mutation_at_utc':now(),'parent':TASK,'branch':BRANCH,'commands':[cmd,commit],'selected_files':len(paths),'scope':'Only explicit R004 preflight additions; original three task files unchanged; no native/Goal activation.'})
stage=actual(cmd);write('PREFLIGHT_STAGE_RETURN.json',stage);assert stage['returncode']==0
changes=git('diff','--cached','--name-status').decode().splitlines()
assert len(changes)==len(paths)-3 and all(x.startswith('A\t'+PREFIX) for x in changes)
for p in paths:assert git('show',':'+p)==(REPO/p).read_bytes(),p
ret=actual(commit);write('PREFLIGHT_COMMIT_RETURN.json',ret);assert ret['returncode']==0
receipt={'committed_at_utc':now(),'preflight_commit':git('rev-parse','HEAD').decode().strip(),'parent':TASK,'branch':BRANCH,'selected_files':len(paths),'new_files':len(changes),'old_files_checked_unchanged':len(old['files']),'native_activation':'NOT_STARTED','T0':'NOT_CREATED','push_readback':'PENDING'}
write('PREFLIGHT_PUBLICATION.json',receipt);print(json.dumps(receipt,ensure_ascii=False))
