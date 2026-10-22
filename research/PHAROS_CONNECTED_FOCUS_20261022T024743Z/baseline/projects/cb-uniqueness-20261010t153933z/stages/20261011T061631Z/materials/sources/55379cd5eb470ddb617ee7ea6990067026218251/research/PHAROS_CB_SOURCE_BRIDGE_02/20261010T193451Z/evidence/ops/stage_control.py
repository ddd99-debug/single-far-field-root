"""Project-scoped observation and the operator-authorized finite-stage stops."""
from pathlib import Path
import datetime as dt
import json
import os
import signal
import subprocess
import sys
import time

ROOT=Path('/home/ddd/src/Pharos')
OPS=ROOT/'runtime/ops/20261010T193451Z'
S=json.loads((OPS/'stage.json').read_text())
P=Path(S['project_dir'])
PROJECT=S['project']
SESSION='pharos-v3-'+S['tag']
CLI=str(ROOT/'runtime/venv/bin/pharos')

def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def run(args,timeout=30):
    p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=timeout)
    return {'args':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
def record(kind,data):
    with (OPS/'control-events.jsonl').open('a') as f:
        f.write(json.dumps({'at':now(),'kind':kind,'data':data},ensure_ascii=False)+'\n')

def process(pid):
    d=Path('/proc')/str(pid)
    try:
        stat=d.joinpath('stat').read_text().rsplit(')',1)[1].split()
        if stat[0]=='Z': return None
        args=[x.decode(errors='replace') for x in d.joinpath('cmdline').read_bytes().split(b'\0') if x]
        if not args: return None
        comm=d.joinpath('comm').read_text().strip()
        if comm.startswith('tmux') or pid==os.getpid(): return None
        env={}
        for x in d.joinpath('environ').read_bytes().split(b'\0'):
            if b'=' in x:
                k,v=x.split(b'=',1)
                if k in [b'CODEX_HOME',b'PHAROS_PROJECT_DIR',b'VERIFY_AGENT_HOME']:
                    env[k.decode()]=v.decode(errors='replace')
        cwd=str(d.joinpath('cwd').resolve())
        prefix=str(P)
        belongs=(cwd==prefix or cwd.startswith(prefix+'/') or
                 any(v==prefix or v.startswith(prefix+'/') for v in env.values()) or
                 ('pharos.orchestration.monitor' in args and PROJECT in args))
        if not belongs: return None
        return {'pid':pid,'ppid':int(stat[1]),'pgid':int(stat[2]),'start_ticks':stat[19],
                'cwd':cwd,'args':args,'actor_environment':env}
    except (OSError,ValueError,IndexError): return None

def owned():
    return [p for d in Path('/proc').iterdir() if d.name.isdigit() and (p:=process(int(d.name)))]

def snapshot(label):
    result={'at':now(),'project':PROJECT,'processes':owned(),
            'tmux':run(['tmux','list-panes','-t',SESSION,'-F','#{pane_pid} #{pane_current_path}']),
            'workers':run([CLI,'status',PROJECT,'--json']),
            'main':run([CLI,'main','status',PROJECT]),
            'verify':run([CLI,'verify','status',PROJECT]),
            'index':run([CLI,'index','status',PROJECT]),
            'monitor':run([CLI,'monitor','status',PROJECT])}
    (OPS/(label+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2))
    return result

def notify(message):
    # Enter steers after the next tool call; Tab waits for the whole turn to end.
    # The native CLI footer was observed and confirmed during the first audit.
    pane=run(['tmux','capture-pane','-p','-t',SESSION+':0.0','-S','-25'])
    if 'Dismiss and keep waiting' in pane['stdout'] and ('Retry with a faster model' in pane['stdout'] or 'No action is required. Codex will keep waiting' in pane['stdout']):
        # Do not press Enter while the CLI's model-wait menu has the faster-model
        # option selected. The operator has authorized retaining the model.
        record('notice_deferred_model_wait_menu',{'message':message})
        return False
    a=run(['tmux','send-keys','-t',SESSION+':0.0','-l',message])
    time.sleep(0.8)
    b=run(['tmux','send-keys','-t',SESSION+':0.0','Enter']) if a['returncode']==0 else None
    record('main_instruction',{'message':message,'result':a,'submit':b})
    return a['returncode']==0 and b is not None and b['returncode']==0

def pid_group_safe(pid):
    leader=process(pid)
    if not leader: return False
    group=leader['pgid']
    for d in Path('/proc').iterdir():
        if not d.name.isdigit(): continue
        try:
            st=(d/'stat').read_text().rsplit(')',1)[1].split()
            if st[0]!='Z' and int(st[2])==group and process(int(d.name)) is None:
                return False
        except (OSError,ValueError,IndexError): pass
    return True

def stop_authors():
    snapshot('before-author-stop')
    for w in json.loads((P/'project.json').read_text())['workers']:
        pf=P/'workers'/w/'.pid'
        if pf.exists():
            pid=int(pf.read_text().strip())
            if Path('/proc',str(pid)).exists() and not pid_group_safe(pid):
                record('ambiguous_worker_group',{'worker':w,'pid':pid}); continue
        record('stop_worker',run([CLI,'stop',PROJECT+'/'+w,'--force']))
    snapshot('after-author-stop')

def stop_all(reason):
    snapshot('before-full-stop')
    panes=run(['tmux','list-panes','-t',SESSION,'-F','#{pane_pid} #{pane_current_path}'])
    if panes['returncode']==0:
        rows=[line.split(' ',1) for line in panes['stdout'].splitlines() if line]
        if rows and all(process(int(pid)) for pid,_ in rows):
            record('stop_main',run(['tmux','kill-session','-t','='+SESSION]))
        else: record('ambiguous_main',panes)
    stop_authors()
    for service in ['verify','index','monitor']:
        pf=ROOT/'runtime/run'/f'{service}-{PROJECT}.pid'
        if pf.exists():
            pid=int(pf.read_text().strip())
            if Path('/proc',str(pid)).exists() and not pid_group_safe(pid):
                record('ambiguous_service_group',{'service':service,'pid':pid}); continue
        record('stop_service',run([CLI,service,'down',PROJECT]))
    # Signal only currently proven project-owned processes, checking PID birth time.
    for sig in [signal.SIGTERM,signal.SIGKILL]:
        for old in owned():
            current=process(old['pid'])
            if current and current['start_ticks']==old['start_ticks']:
                try:
                    os.kill(old['pid'],sig)
                    record('residual_signal',{'pid':old['pid'],'signal':int(sig),'identity':current})
                except ProcessLookupError: pass
        time.sleep(3)
    result=snapshot('after-full-stop')
    time.sleep(5)
    second=snapshot('after-full-stop-recheck')
    record('full_stop',{'reason':reason,'remaining':second['processes']})
    (OPS/'STOPPED.json').write_text(json.dumps({'at':now(),'reason':reason,'local_project_processes_remaining':second['processes'],'local_stop_confirmed':not second['processes'],'remote_provider_cancellation':'not independently observable'},indent=2))
    return second

def goal_control(action,label):
    result=run(['python3',str(OPS/'native_goal_control.py'),action,'--receipt',label],timeout=55)
    record('native_goal_'+action,result)
    return result

def finish(reason):
    # This endpoint is authorized independently of readiness, acceptance or PDF.
    (OPS/'STOP_REQUESTED.json').write_text(json.dumps({'at':now(),'reason':reason}))
    try:
        try: goal_control('pause','native-goal-pause')
        except Exception as e: record('native_pause_exception',{'error':repr(e)})
    finally:
        stop_all(reason)
        (OPS/'WATCHDOG_DONE').touch()
    try: goal_control('get','native-goal-post-stop')
    except Exception as e: record('post_stop_goal_exception',{'error':repr(e)})
    return json.loads((OPS/'STOPPED.json').read_text())

def watch():
    (OPS/'watchdog.pid').write_text(str(os.getpid()))
    record('watchdog_start',{'pid':os.getpid(),'schedule':S})
    gate=dt.datetime.fromisoformat(S['gate_deadline_utc']).timestamp()
    author=dt.datetime.fromisoformat(S['author_deadline_utc']).timestamp()
    hard=dt.datetime.fromisoformat(S['hard_deadline_utc']).timestamp()
    warned=False;stopped=False;gate_checked=False
    while not (OPS/'WATCHDOG_DONE').exists():
        t=time.time()
        if (OPS/'CANCEL_STAGE').exists():
            finish('explicit stage cancellation marker');break
        if t>=gate-180 and not warned:
            warned=notify('Source-bridge gate deadline is '+S['gate_deadline_utc']+'. Save both actual gate reports now. No unapproved continuation across the gate; missing/environment-blocked reports must be GATE_INCOMPLETE/BLOCKED, not NO_MATURE_BRIDGE.')
        if t>=gate and not gate_checked:
            gate_checked=True
            if not (OPS/'GATE_PASSED.json').is_file():
                finish('90-minute gate ended without a recorded reviewed GO; preserve actual reports and distinguish no mature bridge from incomplete/blocked.')
                break
            record('gate_passed_checkpoint',json.loads((OPS/'GATE_PASSED.json').read_text()))
        if t>=author and not stopped:
            notify('Original author deadline reached. Save current derivations; no new author research. Complete bounded review/archive/stopping within original hard deadline.')
            stop_authors();stopped=True
        # Start shutdown early enough for bounded native control/service calls.
        # This is within, never an extension of, the original hard deadline.
        if t>=hard-120:
            finish('finite-stage hard-deadline shutdown reserve');break
        future=[x for x in (gate-180,gate,author,hard-120) if x>time.time()]
        time.sleep(min(5,max(0.05,min(future)-time.time())) if future else 0.05)
    record('watchdog_exit',{'pid':os.getpid()})

if __name__=='__main__':
    action=sys.argv[1]
    if action=='watch': watch()
    elif action=='snapshot': print(json.dumps(snapshot(sys.argv[2] if len(sys.argv)>2 else 'snapshot'),ensure_ascii=False))
    elif action=='notify': notify(sys.argv[2])
    elif action=='stop-authors': stop_authors()
    elif action=='finish': print(json.dumps(finish(sys.argv[2] if len(sys.argv)>2 else 'authorized finite-stage endpoint'),ensure_ascii=False))
    elif action=='stop-all': print(json.dumps(stop_all(sys.argv[2] if len(sys.argv)>2 else 'stage completed'),ensure_ascii=False))
