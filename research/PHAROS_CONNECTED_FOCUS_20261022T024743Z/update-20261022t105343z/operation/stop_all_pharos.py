"""Stop only the human-paused 2D project after its native drain receipt."""
from pathlib import Path
import datetime, json, os, signal, socket, subprocess, time

ROOT = Path('/home/ddd/src/Pharos')
PROJECT = 'sff2d-connected'
P = ROOT / 'runtime/projects' / PROJECT
CONTROL = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-all-results-20261022t105343z')
SESSION = 'pharos-v3-sff2d'

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def dump(n, value):
    (CONTROL / n).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def cli(*args):
    q = subprocess.run(['bash', '/mnt/g/AI4Math/Pharos-local/control.sh', *args],
                       capture_output=True, text=True, timeout=30)
    return {'args': list(args), 'returncode': q.returncode,
            'stdout': q.stdout if args and args[0] == 'watch' else q.stdout[-4500:], 'stderr': q.stderr[-1500:]}

def process(pid):
    d = Path('/proc') / str(pid)
    try:
        args = (d / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace').strip()
        cwd = str((d / 'cwd').resolve(strict=True))
        fields = (d / 'stat').read_text().rsplit(')', 1)[1].split()
        ownership = {}
        # Inspect only project/home identity variables, never credential values.
        try:
            for item in (d / 'environ').read_bytes().split(b'\0'):
                for key in [b'CODEX_HOME', b'PHAROS_PROJECT', b'PHAROS_PROJECT_DIR', b'PHAROS_PROJECT_ROOT']:
                    if item.startswith(key+b'='):
                        ownership[key.decode()] = item[len(key)+1:].decode(errors='replace')
        except (FileNotFoundError, PermissionError, ProcessLookupError):
            pass
        return {'pid': int(pid), 'ppid': int(fields[1]), 'start_ticks': fields[19],
                'cwd': cwd, 'command': args, 'ownership_env': ownership}
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        return None

def inventory():
    allp = {}
    for d in Path('/proc').iterdir():
        if d.name.isdigit():
            q = process(int(d.name))
            if q:
                allp[q['pid']] = q
    selected = {}
    for pid, q in allp.items():
        cwd_inside = q['cwd'] == str(P) or q['cwd'].startswith(str(P) + '/')
        model_or_wrapper = any(s in q['command'] for s in ['codex', 'pharos', 'mcp', 'uvicorn'])
        explicit_service = PROJECT in q['command'] and str(ROOT) in q['command']
        environment_owned = any(v == PROJECT or v == str(P) or v.startswith(str(P)+'/') for v in q['ownership_env'].values())
        if (cwd_inside and model_or_wrapper) or explicit_service or environment_owned:
            selected[pid] = q
    changed = True
    while changed:
        changed = False
        for pid, q in allp.items():
            if q['ppid'] in selected and pid not in selected:
                selected[pid] = q; changed = True
    return selected

def remaining_owned(pinned):
    result = inventory()
    for pid, old in pinned.items():
        current = process(pid)
        if current and current['start_ticks'] == old['start_ticks']:
            result[pid] = current
    return result


assert (CONTROL/'LIVE_UPLOAD_VERIFIED.json').exists(), 'First verify the result upload.'
pre=cli('watch','--once','--json');assert pre['returncode']==0
j=json.loads(pre['stdout']);projects=['cb-uniqueness-20261010t153933z','sff2d-connected']
assert set(x['name'] for x in j['projects'])==set(projects)
assert all(x['timing']['current_status']=='paused' for x in j['projects']), 'Native Goals must first be human-paused.'
assert not any(x['verifier'].get('busy') for x in j['projects']), 'Let the active native gate drain.'
dump('WATCH_BEFORE_ALL_STOP.json',j)
# Disable the deployment keeper now that every Pharos project is paused.
keeper_session='pharos-keep-mains'
k=subprocess.run(['tmux','list-panes','-t','='+keeper_session,'-F','#{pane_pid}\t#{pane_current_path}'],capture_output=True,text=True)
keeper_processes={}
if k.returncode==0:
 rows=k.stdout.strip().splitlines();assert len(rows)==1
 pid,cwd=rows[0].split('\t');assert Path(cwd).resolve()==ROOT.resolve()
 leader=process(int(pid));assert leader and 'keep-mains.sh' in leader['command']
 keeper_processes[int(pid)]=leader
 allp={int(d.name):process(int(d.name)) for d in Path('/proc').iterdir() if d.name.isdigit()}
 changed=True
 while changed:
  changed=False
  for pid,q in allp.items():
   if q and q['ppid'] in keeper_processes and pid not in keeper_processes:keeper_processes[pid]=q;changed=True
 dump('KEEPER_BEFORE_STOP.json',list(keeper_processes.values()))
 subprocess.run(['tmux','kill-session','-t','='+keeper_session],check=True)
 for pid,prior in keeper_processes.items():
  q=process(pid)
  if q and q['start_ticks']==prior['start_ticks']:
   os.kill(pid,signal.SIGTERM)
receipts=[]
for PROJECT in projects:
 P=ROOT/'runtime/projects'/PROJECT
 cfg=json.loads((P/'project.json').read_text());SESSION='pharos-v3-'+cfg.get('tag',PROJECT)
 before=inventory();dump(PROJECT+'_BEFORE_STOP.json',{'at':now(),'processes':list(before.values())})
 panes=subprocess.run(['tmux','list-panes','-t','='+SESSION,'-F','#{pane_id}\t#{pane_current_path}'],capture_output=True,text=True)
 if panes.returncode==0:
  rows=panes.stdout.strip().splitlines();assert len(rows)==1 and Path(rows[0].split('\t',1)[1]).resolve()==P.resolve()
  subprocess.run(['tmux','kill-session','-t','='+SESSION],check=True)
 commands=[cli('stop',PROJECT,'--force'),cli('verify','down',PROJECT),cli('index','down',PROJECT),cli('monitor','down',PROJECT)]
 dump(PROJECT+'_STOP_COMMANDS.json',{'at':now(),'commands':commands})
 time.sleep(1)
 signals=[]
 for sig,delay in [(signal.SIGTERM,2),(signal.SIGKILL,1)]:
  remaining=remaining_owned(before)
  for pid,prior in remaining.items():
   q=process(pid)
   if q and q['start_ticks']==prior['start_ticks']:
    assert pid in remaining_owned(before)
    os.kill(pid,sig);signals.append({'pid':pid,'signal':sig.name,'start_ticks':q['start_ticks']})
  time.sleep(delay)
 remaining=remaining_owned(before)
 post=cli('watch','--once','--json');assert post['returncode']==0
 snapshot=json.loads(post['stdout']);project=next(x for x in snapshot['projects'] if x['name']==PROJECT)
 ports={project['verifier'].get('port'),cfg.get('verify_port'),cfg.get('index_port')}
 listening=[]
 for port in sorted(x for x in ports if isinstance(x,int)):
  with socket.socket() as probe:
   probe.settimeout(.4)
   if probe.connect_ex(('127.0.0.1',port))==0:listening.append(port)
 receipt={'at_utc':now(),'project':PROJECT,'native_goal_status':project['timing']['current_status'],'main_alive':project['main']['alive'],'active_workers':[x['name'] for x in project['workers'] if x.get('alive')],'active_helpers':[x['name'] for x in project['helpers'] if x.get('alive')],'verifier':project['verifier'],'remaining_project_processes':list(remaining.values()),'signals':signals,'registered_ports_still_listening':listening,'local_research_files_preserved':True,'local_stop_confirmed':not remaining and not listening and not project['main']['alive'],'provider_cancellation':'Local process termination only; no claim of provider-side cancellation.'}
 dump(PROJECT+'_STOPPED.json',receipt);receipts.append(receipt)
 assert receipt['local_stop_confirmed'] and receipt['native_goal_status']=='paused'
post=cli('watch','--once','--json');assert post['returncode']==0
snapshot=json.loads(post['stdout']);dump('WATCH_AFTER_ALL_STOP.json',snapshot)
assert all(x['timing']['current_status']=='paused' and not x['main']['alive'] and not any(w.get('alive') for w in x['workers']+x['helpers']) for x in snapshot['projects'])
keeper_remaining=[]
for pid,prior in keeper_processes.items():
 q=process(pid)
 if q and q['start_ticks']==prior['start_ticks']:keeper_remaining.append(q)
assert not keeper_remaining
result={'at_utc':now(),'all_local_pharos_research_stopped':True,'both_native_goals_paused':True,'shared_keeper_stopped':True,'projects':receipts,'research_files_deleted':False,'credentials_and_private_runtime_preserved':True,'resume_requires_new_explicit_human_instruction':True}
dump('ALL_PHAROS_PAUSED.json',result)
print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
