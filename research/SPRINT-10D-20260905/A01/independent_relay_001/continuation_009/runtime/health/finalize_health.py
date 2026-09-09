"""Correct a stdout-only classifier using the existing complete raw doctor run.
No external command, health request, doctor, task or model is started here.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
HERE=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def load(n):return json.loads((HERE/n).read_text(encoding='utf-8-sig'))
def save(n,x):
    p=HERE/n;assert not p.exists()
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
initial=(HERE/'HEALTH.json').read_bytes()
assert sha(initial)=='6ab16e0630615c5ba2129c57f854ad322cfa5a1be3865e42cf932f210bce80d4'
history=HERE/'HEALTH_INITIAL_STDOUT_ONLY_CLASSIFICATION.json';assert not history.exists();history.write_bytes(initial)
h=json.loads(initial);d=load('horizon_doctor.command.json')
out=(HERE/d['stdout_file']).read_bytes();err=(HERE/d['stderr_file']).read_bytes()
assert sha(out)==d['stdout_raw_sha256'] and sha(err)==d['stderr_raw_sha256']
assert d['exit_code']==0
text=out.decode('utf-8-sig')+'\n'+err.decode('utf-8-sig')
for token in ['v0.1.5','Horizon 0.1.5 child codex','codex-cli 0.153.2','Logged in using ChatGPT',
              'HORIZON_CONFIG_FAIL_CLOSED_OK','ALL_HANDOFF_HASHES_OK','Lean (version 4.34.0-rc2','Lake version']:
    assert token in text,token
permissions,_=json.JSONDecoder().raw_decode(out.decode('utf-8-sig')[out.decode('utf-8-sig').index('{'):])
assert permissions['allow_launch_tasks'] is False and permissions['allow_launch_runs'] is False
assert permissions['max_parallel_sessions']==0
assert load('CONFIG_BEFORE.json')==load('CONFIG_AFTER.json')
for row in load('CONFIG_AFTER.json'):
    assert sha(Path(row['path']).read_bytes())==row['sha256']
    fields=row.get('selected_nonsecret_fields')
    if fields:assert fields['model']=='gpt-6-astra' and fields['model_reasoning_effort']=='ultra'
assert h['errors']==[{'component':'horizon_doctor','type':'AssertionError','message':'v0.1.5'}]
doctor={'shell':d['argv'][0],'shell_version':load('powershell7_version.command.json')['decoded_stdout'].strip(),
        'command':d,'exit_code':0,'complete_doctor_observed':True,'native_runs':1,
        'horizon_version':'0.1.5','codex_cli_version':'0.153.2','permissions':permissions,
        'config_check':'HORIZON_CONFIG_FAIL_CLOSED_OK','handoff_check':'ALL_HANDOFF_HASHES_OK',
        'banner_stream':'stderr','version_and_checks_verified_across_both_streams':True,
        'formalization':'NOT_RUN','task_or_run_started':False,
        'note':'Existing doctor checked 8092; the required 8093 was independently checked by GET /health.'}
save('HORIZON_DOCTOR.json',doctor)
repair={'observed_utc':datetime.now(timezone.utc).isoformat(),
        'initial_health_sha256':sha(initial),'initial_health_driver_exit_code':1,
        'actual_doctor_exit_code':0,'doctor_runs':1,'doctor_repeated':False,
        'cause':'The summary checker searched only stdout for v0.1.5; the real version banner and login status were in stderr. All actual doctor commands completed successfully.',
        'repair':'Read both original captured byte streams, verify every full completion marker and fail-closed permissions, then correct only the health classification.',
        'native_math_failure':False,'environment_or_config_change':False,
        'raw_stdout_sha256':sha(out),'raw_stderr_sha256':sha(err)}
save('CLASSIFICATION_REPAIR.json',repair)
h['observed_utc']=repair['observed_utc'];h['health_status']='READY_WITH_PREEXISTING_MODIFICATIONS_PRESERVED'
h['components']['horizon_doctor']=doctor;h['errors']=[];h['classification_repair']='CLASSIFICATION_REPAIR.json'
h['initial_driver_classification_preserved']='HEALTH_INITIAL_STDOUT_ONLY_CLASSIFICATION.json'
h['native_doctor_runs']=1
(HERE/'HEALTH.json').write_text(json.dumps(h,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
summary='''# Continuation 009 runtime health

READY with pre-existing Rethlas modifications preserved. Actual GET
8093/health returned 200, ok, gpt-6-astra/ultra. The native Horizon
launcher completed once under the existing bundled PowerShell 7.6.5,
exit 0, including version, fail-closed permissions, configuration and
handoff checks. The version banner was on stderr; the initial local
stdout-only classification error is preserved and was corrected from
the same full raw streams, without rerunning doctor.

Rethlas Windows is main at 887cc46427636bbdd235160a112f9a30ae81d040.
Horizon Windows and actual WSL are main at
c8885e05f1d0dff40f727ec45d5238b3c80b6336, version 0.1.5.
Each local HEAD equals its read-only official upstream HEAD observation.
Both Horizon checkouts were clean. Rethlas retains nine tracked changes
with identical contents and 22658 untracked paths with identical path
set hash. No cleanup, fetch, pull, reset or repository modification ran.

Actual Lean: 4.34.0-rc2, commit 6a10ac8c22beadecabdbb0919c2b50214762f91d.
Actual mathlib HEAD and declared manifest agree at
85e3a25e006c35636f0e53b0e9296caca2685bc0. Lake is 5.0.0-src+6a10ac8.
The existing generation/verification configs say gpt-6-astra/ultra;
effective backend mapping remains UNVERIFIED. Configuration/launcher/
skill/toolchain/manifest hashes match before and after these checks.

No mathematical model task, native verification request, Lean theorem
build or axiom audit was started. No installation, upgrade, credit
purchase/reset, paid fallback, Git mutation or B action occurred.
Command arrays, exit codes and exact stdout/stderr bytes are retained
beside HEALTH.json. Broad untracked paths were counted and hashed rather
than exporting an unrelated full path inventory; normal status bytes
and all nine tracked change paths were retained.
'''
(HERE/'HEALTH_SUMMARY.md').write_text(summary,encoding='utf-8')
print(json.dumps({'health_status':h['health_status'],'health_sha256':sha((HERE/'HEALTH.json').read_bytes()),
                  'doctor_exit_code':0,'doctor_runs':1,'config_unchanged':True,
                  'untracked_unchanged':h['untracked_path_set_unchanged']}))
