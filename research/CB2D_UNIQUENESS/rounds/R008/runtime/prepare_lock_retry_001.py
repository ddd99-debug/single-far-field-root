from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';C=R/'resumption_001'
rows=[]
for stage in ['R1_MU_REVIEW_RESUME_003','R2_AUDIT_CLOSE_002']:
    out=R/'dispatches'/stage
    assert (out/'PROMPT_MANIFEST.json').exists()
    assert not any((out/n).exists() for n in ['DISPATCH.json','PROCESS.json','events.jsonl'])
    err=(R/f'launcher_{stage}.err.log').read_text(encoding='utf-8')
    assert 'Resource deadlock avoided' in err
    rows.append({'stage':stage,'classification':'LOCAL_LOCK_TIMEOUT_BEFORE_MODEL_DISPATCH','stderr':err,'dispatch_file_present':False,'native_process_record_present':False,'provider_request_observed':False})
(C/'LAUNCH_LOCK_FAILURES_001.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'failures':rows,'old_manifests_preserved':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
src=(R/'run_native_resumed_002.py').read_text(encoding='utf-8')
old="lock=(C/'DISPATCH.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_LOCK,1)"
assert src.count(old)==1
new="""lock=(C/'DISPATCH.lock').open('a+b')
lock_deadline=min(time.time()+60,clock['hard_end_epoch']-1800)
while True:
 lock.seek(0)
 try:
  msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1);break
 except OSError:
  if time.time()>=lock_deadline:raise
  time.sleep(.1)
"""
dst=R/'run_native_resumed_003.py';assert not dst.exists();dst.write_text(src.replace(old,new),encoding='utf-8');compile(dst.read_text(encoding='utf-8'),str(dst),'exec')
prompts=[]
for old_stage,new_stage in [('R1_MU_REVIEW_RESUME_003','R1_MU_REVIEW_RESUME_004'),('R2_AUDIT_CLOSE_002','R2_AUDIT_CLOSE_003')]:
    p=ROOT/'input/prompts'/f'{new_stage}.md';assert not p.exists()
    p.write_bytes((ROOT/'input/prompts'/f'{old_stage}.md').read_bytes())
    prompts.append({'stage':new_stage,'same_visible_prompt_as':old_stage,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
(C/'LOCK_RETRY_PREPARATION_001.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'runner':str(dst),'runner_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'bounded_lock_wait_seconds':60,'prompts':prompts,'model_configuration_unchanged':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'runner':dst.name,'prompts':prompts}))
