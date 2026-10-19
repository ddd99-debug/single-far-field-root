"""Continue the first preparation after checkout-only CRLF normalization was detected.
Preserve original failed script and checkout bytes. No old project writes or clock reset.
"""
from pathlib import Path
import subprocess,json,hashlib,datetime,uuid
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R011'
BASE='936a76dabc63b4c4e1a66aed47b15b711a17011d';TASK='78ddd8bcad0c70746ac9fc31b3eea945fd646f8f'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'RUN_CLOCK.json').exists()
assert git('branch','--show-current').decode().strip()=='root/cb2d-r012-20261019'
assert git('rev-parse','HEAD').decode().strip()==TASK
assert json.loads((R/'FIXED_TASK_VERIFICATION.json').read_text(encoding='utf-8'))['all_equal']
assert (R/'PROTECTED_ENTRY_BASELINE.json').is_file()
prefix=ROOT.relative_to(REPO).as_posix()+'/'
blobs={n:git('show',TASK+':'+prefix+n) for n in ['TASK.md','MATH_AND_SOURCES.md','MANIFEST.json']};rows=[]
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
for n,b in blobs.items():
 actual=(ROOT/n).read_bytes();backup=R/'INITIAL_CHECKOUT_TASK_BYTES'/n;backup.parent.mkdir(exist_ok=True)
 with backup.open('xb') as f:f.write(actual)
 rows.append({'file':n,'checkout_bytes':len(actual),'checkout_sha256':sha(actual),'expected_bytes':len(b),'expected_sha256':sha(b),'only_lf_to_crlf':actual.replace(b'\r\n',b'\n')==b,'correction':'Restore exact fixed Git blob in R012 only after preserving checkout bytes'})
 assert actual.replace(b'\r\n',b'\n')==b,'Do not overwrite an unexpected task modification'
 (ROOT/n).write_bytes(b)
put(R/'PREPARATION_CHECKOUT_CORRECTION.json',{'recorded_at_utc':now(),'first_attempt':'prepare_r012.py','actual_observed_exit_code':1,'actual_failure':'AssertionError at line 41 comparing checked-out task bytes with fixed Git blobs','cause_evidence':rows,'original_script_preserved':True,'first_clock_still_20261019T132542Z':True,'Goal_activation_not_yet_performed':True})
helpers=['control_rpc.py','production_watchdog.py','activate_existing_goal.py','check_environment_readonly.py','observe_native.py','progress.py','freeze_stage.py','deliver_stage_to_main.py','publication.py','run_native.py','audit_frozen_deliverables.py','audit_public_calls.py','record_health_completion_001.py','entry_checks.py']
for name in helpers:
 s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('R011','R012').replace('r011','r012')
 if name=='publication.py':s=s.replace('range(1,11)','range(1,12)')
 if name=='entry_checks.py':s=s.replace('e09834271dda414b5171718e181b43a9f15e1150',BASE).replace("shutil.copyfile(ROOT.parent/'R010/runtime/record_health_completion_001.py',R/'record_health_completion_001.py')",'')
 if name=='record_health_completion_001.py':s=s.replace('read-only native health/version completion; empty prior HORIZON_DOCTOR.txt retained','R012 read-only native health/version check; no inherited health result')
 (R/name).write_text(s,encoding='utf-8')
for n in ['owned','sessions','dispatches']:(R/n).mkdir()
for n in ['delivery','results','input/prompts']:(ROOT/n).mkdir(parents=True,exist_ok=True)
t0=datetime.datetime.fromisoformat('2026-10-19T13:25:42+00:00');end=t0+datetime.timedelta(hours=6);act='CB2D-R012-'+t0.strftime('%Y%m%dT%H%M%SZ')+'-'+str(uuid.uuid4())[:8]
put(R/'RUN_CLOCK.json',{'activation_id':act,'activation_id_basis':'new R012 activation only, not new native identity','round':'CB2D-R012','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'t0_basis':'Actual first R012 clock read and preparatory work, included in cap','hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':now(),'activation_id':act})
b=(ROOT/'input/USER_REQUEST.md').read_bytes();v=json.loads((R/'FIXED_TASK_VERIFICATION.json').read_text(encoding='utf-8'))
put(ROOT/'input/INPUT_BINDING.json',{'at_utc':now(),'task_commit':TASK,'baseline':BASE,'user_text':{'path':'input/USER_REQUEST.md','bytes':len(b),'sha256':sha(b),'encoding':'Visible user body saved UTF-8 LF with final newline, not a claim about transport bytes'},'frozen_task_files':v['manifest_checks'],'manifest':{'path':'MANIFEST.json','bytes':len(blobs['MANIFEST.json']),'sha256':sha(blobs['MANIFEST.json'])},'probe_status':'UNREVIEWED_STANDARD_REFORMULATION_NOT_NEW_EXCLUSION','prior_attachment_E_TASK_adopted':False})
print(json.dumps({'PASS':True,'activation':act,'T0':t0.isoformat(),'hard_end':end.isoformat(),'fixed_task_bytes_restored':True,'old_files_changed':False}))
