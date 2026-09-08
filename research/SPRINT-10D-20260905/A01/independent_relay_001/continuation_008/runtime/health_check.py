"""Bounded RH read-only health check. All authored records stay beside this file."""
from __future__ import annotations
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.request

OUT=Path(__file__).resolve().parent
RELAY=OUT.parents[1]
SKILL=Path('C:/Users/dell/.codex/skills/rh-workflow/SKILL.md')
LAUNCHER=Path('C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1')
WORKSPACE=Path('G:/AI4Math/horizon-conjecture-lab')
GIT_ENV=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_TERMINAL_PROMPT='0',GIT_NO_LAZY_FETCH='1',GIT_NO_REPLACE_OBJECTS='1',PYTHONDONTWRITEBYTECODE='1')
for key in ('GIT_DIR','GIT_WORK_TREE','GIT_COMMON_DIR','GIT_INDEX_FILE','GIT_OBJECT_DIRECTORY','GIT_ALTERNATE_OBJECT_DIRECTORIES','GIT_NAMESPACE'):
    GIT_ENV.pop(key,None)

def now():return datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,obj):
    (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def decode(raw):
    for encoding in ('utf-8-sig','cp936'):
        try:return raw.decode(encoding),encoding
        except UnicodeDecodeError:pass
    return raw.decode('utf-8',errors='replace'),'utf-8-with-replacement'
def safe(s):return re.sub(r'(https?://)[^/\s@]+@',r'\1[REDACTED_USERINFO]@',s)
def command(args,cwd=None,timeout=45,input=None):
    start=now();t=time.monotonic()
    try:
        p=subprocess.run(args,cwd=cwd,env=GIT_ENV,input=input,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout)
        so,oe=decode(p.stdout);se,ee=decode(p.stderr)
        return {'started_utc':start,'elapsed_seconds':round(time.monotonic()-t,3),'argv':args,'cwd':str(cwd) if cwd else None,'exit_code':p.returncode,'stdout':safe(so),'stderr':safe(se),'stdout_encoding':oe,'stderr_encoding':ee,'stdout_raw_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_raw_sha256':hashlib.sha256(p.stderr).hexdigest()}
    except subprocess.TimeoutExpired as e:
        return {'started_utc':start,'argv':args,'cwd':str(cwd) if cwd else None,'timeout_seconds':timeout,'exit_code':None,'stdout':safe(decode(e.stdout or b'')[0]),'stderr':safe(decode(e.stderr or b'')[0]),'error':'Diagnostic subprocess timeout; child stopped by subprocess.run, not a research task.'}

def repo_check(label,path,upstream):
    records={}
    for key,args in [('remotes',['remote','-v']),('branch',['symbolic-ref','--quiet','--short','HEAD']),('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','--untracked-files=all'])]:
        records[key]=command(['git','-c','core.fsmonitor=false','-C',str(path),*args])
    records['upstream']=command(['git','ls-remote','--symref',upstream,'HEAD'],timeout=60)
    head=records['head']['stdout'].strip();up=next((line.split()[0] for line in records['upstream']['stdout'].splitlines() if re.fullmatch(r'[0-9a-f]{40,64}\s+HEAD',line)),None)
    result={'label':label,'path':str(path),'official_upstream':upstream,'head':head,'upstream_head':up,'head_matches_upstream':bool(up and head==up),'branch':records['branch']['stdout'].strip() or 'DETACHED_OR_UNAVAILABLE','dirty_status':records['status']['stdout'],'clean':records['status']['exit_code']==0 and not records['status']['stdout'].strip(),'commands':records,'changes_made':False}
    save(label+'_REPOSITORY.json',result);return result

def endpoint():
    start=now()
    try:
        with urllib.request.urlopen('http://127.0.0.1:8093/health',timeout=10) as resp:data=resp.read();status=resp.status
        return {'observed_utc':start,'method':'GET','url':'http://127.0.0.1:8093/health','verification_endpoint':'http://127.0.0.1:8093/verify','http_status':status,'health':json.loads(data),'raw_sha256':hashlib.sha256(data).hexdigest(),'verification_request_sent':False}
    except Exception as e:return {'observed_utc':start,'url':'http://127.0.0.1:8093/health','error':str(e),'verification_request_sent':False}

def wsl_components():
    code=r'''
import os,subprocess,json,hashlib
from pathlib import Path
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_TERMINAL_PROMPT='0',GIT_NO_LAZY_FETCH='1',GIT_NO_REPLACE_OBJECTS='1',PYTHONDONTWRITEBYTECODE='1')
def run(a,cwd=None):
 p=subprocess.run(a,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=50)
 return {'argv':a,'cwd':cwd,'exit_code':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')}
r={}
for label,path in [('horizon_actual','/home/ddd/src/Archon-Horizon'),('mathlib_actual','/mnt/g/AI4Math/horizon-conjecture-lab/.lake/packages/mathlib')]:
 d={}
 for key,args in [('remotes',['remote','-v']),('branch',['symbolic-ref','--quiet','--short','HEAD']),('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','--untracked-files=all'])]:d[key]=run(['git','-c','core.fsmonitor=false','-C',path]+args)
 r[label]={'path':path,'commands':d}
r['horizon_actual']['upstream']=run(['git','ls-remote','--symref','https://github.com/frenzymath/Archon-Horizon.git','HEAD'])
tc=Path('/home/ddd/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin')
r['installed_lean_binary_present']=(tc/'lean').is_file()
r['lean_version']=run([str(tc/'lean'),'--version']) if (tc/'lean').is_file() else {'error':'Installed pinned Lean binary absent; no elan download attempted'}
r['lake_version']=run([str(tc/'lake'),'--version']) if (tc/'lake').is_file() else {'error':'Installed pinned Lake binary absent'}
r['horizon_binary_link']=run(['readlink','-f','/home/ddd/.local/bin/horizon'])
print(json.dumps(r))
'''
    return command(['wsl.exe','-d','Ubuntu-24.04','--','python3','-'],input=code.encode('utf-8'),timeout=90)

if (OUT/'HEALTH.json').exists():raise SystemExit('HEALTH.json already exists; preserve the existing record.')
initial={'skill_sha256':sha(SKILL),'launcher_sha256':sha(LAUNCHER),'config_sha256':sha(WORKSPACE/'config.yaml'),'lake_manifest_sha256':sha(WORKSPACE/'lake-manifest.json'),'lean_toolchain_sha256':sha(WORKSPACE/'lean-toolchain')}
tokens=['continuation_007','continuation007','c007','01a080e6-c84c-7ea0-83d0-6ad034d1a93b']
status_path=RELAY/'.runtime/generation/logs/relay001/main/continuation_007_status.json'
old_status=json.loads(status_path.read_text(encoding='utf-8-sig'))
if old_status.get('session_id'):tokens.append(old_status['session_id'])
for binding in (RELAY/'continuation_007/verification').glob('*/NATIVE_RUN_BINDING.json'):
    data=json.loads(binding.read_text(encoding='utf-8'))
    tokens.extend(data[k] for k in ['run_id','native_session_id'] if data.get(k))
tokens=sorted(set(tokens));save('OLD_PROCESS_TOKENS.json',{'tokens':tokens,'status_file_is_used_only_to_obtain_identifiers':True,'termination_is_not_inferred_from_status_file':True})
print('Health checks started; querying official repositories, existing service, and installed WSL tools.',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    futures={'rethlas_windows':pool.submit(repo_check,'RETHLAS_WINDOWS',Path('C:/Users/dell/src/Rethlas'),'https://github.com/frenzymath/Rethlas.git'),'horizon_windows':pool.submit(repo_check,'HORIZON_WINDOWS',Path('C:/Users/dell/src/Archon-Horizon'),'https://github.com/frenzymath/Archon-Horizon.git'),'verifier_8093':pool.submit(endpoint),'wsl_components':pool.submit(wsl_components)}
    collected={}
    for key,future in futures.items():
        try:collected[key]=future.result()
        except Exception as e:collected[key]={'error':repr(e)}
        print(key+' checked.',flush=True)
save('HEALTH_COMPONENT_RECORDS.json',collected)
wsl_data={}
if collected.get('wsl_components',{}).get('exit_code')==0:
    wsl_data=json.loads(collected['wsl_components']['stdout']);save('WSL_COMPONENTS.json',wsl_data)
print('Checking actual live old-session processes.',flush=True)
windows_process=command(['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',str(OUT/'scan_old_processes.ps1'),'-TokensFile',str(OUT/'OLD_PROCESS_TOKENS.json')],timeout=30)
save('WINDOWS_PROCESS_QUERY.json',windows_process)
if windows_process.get('exit_code')==0:save('WINDOWS_PROCESS_SNAPSHOT.json',json.loads(windows_process['stdout']))
wsl_process_code='import os,json,hashlib\nTOKENS='+repr(tokens)+r'''
matches=[];observed=0;unreadable=0
for entry in os.listdir('/proc'):
 if not entry.isdigit() or int(entry) in [os.getpid(),os.getppid()]:continue
 try:
  data=open('/proc/'+entry+'/cmdline','rb').read(); observed+=1
  found=[x for x in TOKENS if x.lower().encode() in data.lower()]
  if found:matches.append({'pid':int(entry),'executable':os.readlink('/proc/'+entry+'/exe'),'matched_tokens':found,'command_line_sha256':hashlib.sha256(data).hexdigest()})
 except (PermissionError,FileNotFoundError,ProcessLookupError):unreadable+=1
print(json.dumps({'method':'Live /proc cmdline enumeration; not state files','processes_observed':observed,'unreadable_or_raced_entries':unreadable,'matches':matches}))
'''
wsl_process=command(['wsl.exe','-d','Ubuntu-24.04','--','python3','-'],input=wsl_process_code.encode(),timeout=30);save('WSL_PROCESS_QUERY.json',wsl_process)
if wsl_process.get('exit_code')==0:save('WSL_PROCESS_SNAPSHOT.json',json.loads(wsl_process['stdout']))
print('Running only the existing Horizon launcher doctor action.',flush=True)
if wsl_data.get('installed_lean_binary_present'):
    doctor=command(['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',str(LAUNCHER),'-Action','doctor'],timeout=180)
else:doctor={'exit_code':None,'error':'Doctor not launched because existing pinned Lean binary was not confirmed; prevents accidental toolchain download.'}
save('HORIZON_DOCTOR_INVOCATION.json',doctor)
for key in ['stdout','stderr']:(OUT/('horizon_doctor.'+key+'.txt')).write_text(doctor.get(key,''),encoding='utf-8')
final={'skill_sha256':sha(SKILL),'launcher_sha256':sha(LAUNCHER),'config_sha256':sha(WORKSPACE/'config.yaml'),'lake_manifest_sha256':sha(WORKSPACE/'lake-manifest.json'),'lean_toolchain_sha256':sha(WORKSPACE/'lean-toolchain')}
manifest=json.loads((WORKSPACE/'lake-manifest.json').read_text(encoding='utf-8'))
mathlib=next(x for x in manifest['packages'] if x['name']=='mathlib')
wp=json.loads(windows_process['stdout']) if windows_process.get('exit_code')==0 else {'query_error':True}
lp=json.loads(wsl_process['stdout']) if wsl_process.get('exit_code')==0 else {'query_error':True}
result={'observed_utc':now(),'continuation':'008','contract':'A_INDEPENDENT_RELAY_V1_20260908','device':'A','model_banner_configuration':'gpt-6-astra','reasoning_effort_banner_configuration':'ultra','effective_backend':'UNVERIFIED','no_models_started':True,'rethlas_windows':collected['rethlas_windows'],'horizon_windows':collected['horizon_windows'],'actual_wsl_components':wsl_data,'verifier':collected['verifier_8093'],'horizon_doctor':{'exit_code':doctor.get('exit_code'),'invocation_record':'HORIZON_DOCTOR_INVOCATION.json','stdout':'horizon_doctor.stdout.txt','stderr':'horizon_doctor.stderr.txt','note':'Existing launcher doctor also checks its configured legacy 8092 health; requested 8093 was checked separately. No Horizon task/check/build action invoked.'},'lean_toolchain_declared':(WORKSPACE/'lean-toolchain').read_text().strip(),'mathlib_manifest':mathlib,'old_process_live_observation':{'windows':wp,'wsl':lp,'status_file_used_as_termination_evidence':False,'no_matching_live_process_observed':not wp.get('query_error') and not lp.get('query_error') and not wp.get('matches') and not lp.get('matches')},'read_only_config_hashes_before':initial,'read_only_config_hashes_after':final,'config_and_launch_files_unchanged':initial==final,'formalization':'NOT_RUN','theorem_build':'NOT_RUN','axiom_audit':'NOT_RUN','installation_upgrade_purchase_reset_or_paid_fallback':False,'Git_modifications':False,'B_actions':False,'records_directory':str(OUT)}
save('HEALTH.json',result)
print(json.dumps({'health_sha256':sha(OUT/'HEALTH.json'),'doctor_exit_code':doctor.get('exit_code'),'rethlas_head_matches_upstream':collected['rethlas_windows'].get('head_matches_upstream'),'horizon_windows_head_matches_upstream':collected['horizon_windows'].get('head_matches_upstream'),'old_processes_absent':result['old_process_live_observation']['no_matching_live_process_observed'],'configuration_unchanged':initial==final}),flush=True)
