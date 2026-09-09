"""Bounded read-only RH health refresh; writes only beside this script."""
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,json,hashlib,time,urllib.request,tomllib,os,re

HERE=Path(__file__).resolve().parent
RELAY=HERE.parents[2]
PS7=Path('C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe')
SKILL=Path('C:/Users/dell/.codex/skills/rh-workflow/SKILL.md')
LAUNCHER=Path('C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1')
LAB=Path('G:/AI4Math/horizon-conjecture-lab')
R=Path('C:/Users/dell/src/Rethlas')
H=Path('C:/Users/dell/src/Archon-Horizon')
WSL=['wsl.exe','-d','Ubuntu-24.04','--exec']
def utc():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def save(name,x):
    p=HERE/name
    assert not p.exists(),f'Preserve existing health record: {p}'
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def decode(b):
    try:return b.decode('utf-8-sig')
    except UnicodeDecodeError:return b.decode('utf-8',errors='replace')
def run(label,argv,timeout=45,keep=True):
    start=utc();t=time.monotonic()
    env=dict(os.environ);env['GIT_OPTIONAL_LOCKS']='0';env['PYTHONDONTWRITEBYTECODE']='1'
    p=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout,env=env)
    rec={'started_utc':start,'elapsed_seconds':round(time.monotonic()-t,3),
         'argv':[str(x) for x in argv],'exit_code':p.returncode,
         'stdout_raw_sha256':sha(p.stdout),'stderr_raw_sha256':sha(p.stderr),
         'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr)}
    for channel,b in [('stdout',p.stdout),('stderr',p.stderr)]:
        if keep:
            name=label+'.'+channel+'.txt';(HERE/name).write_bytes(b);rec[channel+'_file']=name
        else: rec[channel+'_raw_retained']=False
    if keep:rec['decoded_stdout']=decode(p.stdout);rec['decoded_stderr']=decode(p.stderr)
    save(label+'.command.json',rec)
    return rec,p.stdout,p.stderr

configs=[SKILL,LAUNCHER,LAB/'config.yaml',LAB/'lake-manifest.json',LAB/'lean-toolchain',
         R/'agents/generation/.codex/config.toml',R/'agents/verification/.codex/config.toml',
         RELAY/'.runtime/generation/.codex/config.toml',RELAY/'.runtime/verification/.codex/config.toml']
def conf_snapshot():
    rows=[]
    for p in configs:
        b=p.read_bytes();d={'path':str(p),'bytes':len(b),'sha256':sha(b)}
        if p.suffix=='.toml':
            obj=tomllib.loads(b.decode('utf-8-sig'))
            d['selected_nonsecret_fields']={k:obj[k] for k in ['model','model_reasoning_effort','model_provider'] if k in obj}
        if p.name=='config.yaml':
            lines=b.decode('utf-8-sig').splitlines()
            keys=('harness:','model:','effort:','allow_launch_tasks:','allow_launch_runs:','max_parallel_sessions:','bypass_sandbox:')
            d['selected_nonsecret_lines']=[s.strip() for s in lines if s.strip().startswith(keys)]
        rows.append(d)
    return rows
before=conf_snapshot();save('CONFIG_BEFORE.json',before)

def repo_check(label,path,url,wsl=False):
    prefix=(WSL if wsl else [])+['git','-c','core.fsmonitor=false','-C',str(path)]
    cmds={}
    for name,args in [('remote',['remote','-v']),('branch',['symbolic-ref','--quiet','--short','HEAD']),
                      ('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','--untracked-files=normal'])]:
        rec,out,_=run(label+'_'+name,prefix+args);cmds[name]=rec
        if name!='branch':assert rec['exit_code']==0
    rec,out,_=run(label+'_upstream',(WSL if wsl else [])+['git','ls-remote','--symref',url,'HEAD'])
    assert rec['exit_code']==0;cmds['upstream']=rec
    upstream=next(s.split()[0] for s in decode(out).splitlines() if not s.startswith('ref:') and s.endswith('HEAD'))
    status=cmds['status']['decoded_stdout'].splitlines()
    result={'path':str(path),'official_upstream':url,'commands':cmds,
            'head':cmds['head']['decoded_stdout'].strip(),'upstream_head':upstream,
            'branch':cmds['branch']['decoded_stdout'].strip(),'tracked_dirty_entries':[s for s in status if not s.startswith('??')],
            'untracked_directory_or_file_entries':[s for s in status if s.startswith('??')],
            'clean':not status}
    result['head_matches_upstream']=result['head']==upstream
    if not wsl and Path(path)==R:
        rec,out,_=run(label+'_untracked_paths',prefix+['ls-files','--others','--exclude-standard','-z'],keep=False)
        assert rec['exit_code']==0
        result['untracked_full_path_count']=len([p for p in out.split(b'\0') if p])
        result['untracked_full_path_raw_sha256']=sha(out)
        result['untracked_raw_listing_note']='Fresh full path listing counted and hashed, not exported; normal-status raw bytes retained separately.'
        result['tracked_modified_file_hashes']={s[3:]:sha((R/s[3:]).read_bytes()) for s in result['tracked_dirty_entries'] if (R/s[3:]).is_file()}
    save(label+'.json',result);print('[completed] '+label,flush=True)
    return result

def verifier():
    url='http://127.0.0.1:8093/health';start=utc()
    with urllib.request.urlopen(url,timeout=10) as p:code=p.status;b=p.read()
    (HERE/'verifier_8093.health.raw.json').write_bytes(b)
    d=json.loads(b);result={'observed_utc':start,'url':url,'method':'GET','http_status':code,'health':d,
                         'raw_sha256':sha(b),'verification_request_sent':False}
    assert code==200 and d=={'status':'ok','model':'gpt-6-astra','reasoning_effort':'ultra'}
    save('VERIFIER_8093.json',result);print('[completed] verifier_8093',flush=True);return result

def doctor():
    assert PS7.is_file()
    psver,_,_=run('powershell7_version',[str(PS7),'-NoProfile','-NonInteractive','-Command','$PSVersionTable.PSVersion.ToString()'])
    assert psver['exit_code']==0 and psver['decoded_stdout'].strip().startswith('7.')
    rec,out,err=run('horizon_doctor',[str(PS7),'-NoProfile','-NonInteractive','-File',str(LAUNCHER),'-Action','doctor'],timeout=120)
    assert rec['exit_code']==0
    text=decode(out)
    for token in ['v0.1.5','allow_launch_tasks','allow_launch_runs','HORIZON_CONFIG_FAIL_CLOSED_OK','ALL_HANDOFF_HASHES_OK','Lean (version']:
        assert token in text,token
    result={'shell':str(PS7),'shell_version':psver['decoded_stdout'].strip(),'command':rec,
            'complete_doctor_observed':True,'formalization':'NOT_RUN','task_or_run_started':False,
            'note':'Existing launcher checks 8092; required 8093 checked separately by GET /health.'}
    save('HORIZON_DOCTOR.json',result);print('[completed] horizon_doctor_full',flush=True);return result

def versions():
    cmds={}
    specs={'lean':[ '/home/ddd/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lean','--version'],
           'lake':[ '/home/ddd/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lake','--version'],
           'horizon_link':['readlink','-f','/home/ddd/.local/bin/horizon'],
           'mathlib_head':['git','-c','core.fsmonitor=false','-C','/mnt/g/AI4Math/horizon-conjecture-lab/.lake/packages/mathlib','rev-parse','HEAD'],
           'mathlib_status':['git','-c','core.fsmonitor=false','-C','/mnt/g/AI4Math/horizon-conjecture-lab/.lake/packages/mathlib','status','--porcelain=v1','--untracked-files=normal']}
    for name,args in specs.items():
        rec,_,_=run('version_'+name,WSL+args);assert rec['exit_code']==0;cmds[name]=rec
    man=json.loads((LAB/'lake-manifest.json').read_text(encoding='utf-8-sig'))
    mathlib=next(p for p in man['packages'] if p['name']=='mathlib')
    assert cmds['mathlib_head']['decoded_stdout'].strip()==mathlib['rev']
    result={'commands':cmds,'mathlib_manifest':mathlib,'lean_toolchain_declared':(LAB/'lean-toolchain').read_text().strip(),
            'mathlib_actual_matches_manifest':True,'theorem_build':'NOT_RUN','axiom_audit':'NOT_RUN'}
    save('LEAN_MATHLIB.json',result);print('[completed] actual_lean_mathlib',flush=True);return result

tasks={'rethlas_windows':lambda:repo_check('RETHLAS_WINDOWS',R,'https://github.com/frenzymath/Rethlas.git'),
       'horizon_windows':lambda:repo_check('HORIZON_WINDOWS',H,'https://github.com/frenzymath/Archon-Horizon.git'),
       'horizon_actual_wsl':lambda:repo_check('HORIZON_WSL','/home/ddd/src/Archon-Horizon','https://github.com/frenzymath/Archon-Horizon.git',True),
       'verifier':verifier,'horizon_doctor':doctor,'lean_mathlib':versions}
results={};errors=[]
with ThreadPoolExecutor(max_workers=6) as pool:
    futures={pool.submit(fn):name for name,fn in tasks.items()}
    for f in as_completed(futures):
        name=futures[f]
        try:results[name]=f.result()
        except Exception as e:errors.append({'component':name,'type':type(e).__name__,'message':str(e)})
after=conf_snapshot();save('CONFIG_AFTER.json',after)
assert before==after,'Read-only configuration changed during checks'
pre=results.get('rethlas_windows')
if pre:
    rec,out,_=run('RETHLAS_TRACKED_AFTER',['git','-c','core.fsmonitor=false','-C',str(R),'status','--porcelain=v1','--untracked-files=no'])
    assert rec['exit_code']==0 and decode(out).splitlines()==pre['tracked_dirty_entries']
    assert {p:sha((R/p).read_bytes()) for p in pre['tracked_modified_file_hashes']}==pre['tracked_modified_file_hashes']
    rec,out,_=run('RETHLAS_UNTRACKED_AFTER',['git','-c','core.fsmonitor=false','-C',str(R),'ls-files','--others','--exclude-standard','-z'],keep=False)
    assert rec['exit_code']==0
    untracked_unchanged=sha(out)==pre['untracked_full_path_raw_sha256']
else:untracked_unchanged=None
health={'observed_utc':utc(),'continuation':'009','contract':'A_INDEPENDENT_RELAY_V1_20260908','device':'A',
        'health_status':'READY_WITH_PREEXISTING_MODIFICATIONS_PRESERVED' if not errors else 'INCOMPLETE_COMPONENT_CHECK',
        'components':results,'errors':errors,'model_banner_configuration':'gpt-6-astra','reasoning_effort_banner_configuration':'ultra',
        'effective_backend':'UNVERIFIED','config_before_after_equal':True,'untracked_path_set_unchanged':untracked_unchanged,
        'config_before':'CONFIG_BEFORE.json','config_after':'CONFIG_AFTER.json','no_models_started':True,
        'no_verification_requests_sent':True,'formalization':'NOT_RUN','theorem_build':'NOT_RUN','axiom_audit':'NOT_RUN',
        'Git_mutations':False,'installation_or_upgrade':False,'reset_purchase_or_paid_fallback':False,'B_actions':False,
        'discovery_note':'An initial read of horizon.toml found no such file; the actual launcher identifies config.yaml, which was checked unchanged.'}
save('HEALTH.json',health)
print(json.dumps({'health_status':health['health_status'],'errors':errors,
                  'verifier_8093':results.get('verifier',{}).get('http_status'),
                  'doctor_complete':results.get('horizon_doctor',{}).get('complete_doctor_observed'),
                  'upstream_matches':{k:results[k]['head_matches_upstream'] for k in ['rethlas_windows','horizon_windows','horizon_actual_wsl'] if k in results},
                  'tracked_modifications':len(pre['tracked_dirty_entries']) if pre else None,
                  'untracked_path_set_unchanged':untracked_unchanged,
                  'health_sha256':sha((HERE/'HEALTH.json').read_bytes())}),flush=True)
if errors:raise SystemExit(1)
