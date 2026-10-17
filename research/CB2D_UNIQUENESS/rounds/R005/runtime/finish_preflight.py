"""Finish the interrupted preflight without repeating branch creation or the clock."""
import hashlib,json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent; ROUND=R.parent; REPO=R.parents[4]
TASK='3211eaaa6a287d20c820cb15e80181d4aa9da02c'; BASE='c66cf34a1c866971627fbbf57b34439e2fb70628'
BRANCH='root/cb2d-r005-20261017'; PREFIX='research/CB2D_UNIQUENESS/rounds/R005/'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
def write(n,o):(R/n).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not (R/'INPUT_BINDING.json').exists()
assert git('rev-parse','HEAD').decode().strip()==TASK
assert git('branch','--show-current').decode().strip()==BRANCH
assert json.loads((R/'BRANCH_CREATE_RETURN.json').read_text(encoding='utf-8'))['returncode']==0
rows=[]
(R/'input_checkout_observed').mkdir(exist_ok=True)
for name in ['TASK.md','MATHEMATICAL_TARGETS.md','MANIFEST.json']:
    expected=git('show',TASK+':'+PREFIX+name); actual=(ROUND/name).read_bytes()
    assert actual.replace(b'\r\n',b'\n')==expected, 'Unexpected non-line-ending checkout difference.'
    (R/'input_checkout_observed'/name).write_bytes(actual)
    rows.append({'file':name,'checkout_bytes':len(actual),'checkout_sha256':sha(actual),'fixed_bytes':len(expected),'fixed_sha256':sha(expected),'CRLF_only_difference':actual!=expected})
    (ROUND/name).write_bytes(expected)
(ROUND/'.gitattributes').write_bytes(b'* -text\n')
manifest=json.loads((ROUND/'MANIFEST.json').read_bytes()); checks=[]
for entry in manifest['files']:
    data=(ROUND/entry['path']).read_bytes()
    assert len(data)==entry['bytes'] and sha(data)==entry['sha256']
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==entry['git_blob_sha1']
    checks.append(dict(entry,verified=True))
write('CHECKOUT_BYTE_RESOLUTION.json',{'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'files':rows,'action':'Only newly checked-out R005 task files restored to exact fixed Git bytes. Original checkout representations retained. No old-round file or clock touched.'})
old=json.loads((R/'OLD_ROUNDS_IMMUTABILITY_BASELINE.json').read_text(encoding='utf-8'))
write('INPUT_BINDING.json',{'round':'CB2D-R005','verified_at_utc':datetime.now(timezone.utc).isoformat(),'fixed_task_commit':TASK,'mathematical_baseline':BASE,'branch':BRANCH,'manifest_sha256':sha((ROUND/'MANIFEST.json').read_bytes()),'files':checks,'exact_manifest_bytes':(ROUND/'MANIFEST.json').stat().st_size,'old_files_baseline_count':len(old['files']),'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':'cb2d/CB2D-R001-20261016','goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','ACTIVATION_ID':'Pending actual native turn; no new identity created.','prior_goals_or_services_restored':False})
print(json.dumps({'fixed_inputs_verified':2,'manifest_sha256':sha((ROUND/'MANIFEST.json').read_bytes()),'old_files_hashed':len(old['files']),'branch':BRANCH}))
