"""Project-scoped observation and the operator-authorized finite-stage stops."""
from pathlib import Path
import datetime as dt
import fcntl
import json
import os
import signal
import subprocess
import sys
import time
from time_policy import inspect_policy

ROOT=Path('/home/ddd/src/Pharos')
OPS=Path(__file__).resolve().parent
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
    # Telemetry failure must never prevent project-scoped termination.
    try:
        with (OPS/'control-events.jsonl').open('a') as f:
            f.write(json.dumps({'at':now(),'kind':kind,'data':data},ensure_ascii=False)+'\n')
    except OSError:
        pass

def safe_run(args,timeout=3):
    try:
        return run(args,timeout=timeout)
    except Exception as exc:
        result={'args':args,'returncode':None,'error_type':type(exc).__name__,'error':str(exc)[:400]}
        record('nonfatal_stop_command_error',result)
        return result

def write_json(path,value):
    # Separate PID temp names also permit independent shutdown fallback.
    temp=path.with_name(path.name+'.'+str(os.getpid())+'.tmp')
    temp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
    temp.replace(path)

def ops_process(args,ppid):
    # Exclude only exact prepared OPS scripts and their native Goal API child.
    # Other project actors/services remain in the stop scope.
    scripts={'stage_control.py','stage_control_candidate.py','quota_watch.py',
             'continuous_archive.py','final_archive.py','publish_progress.py',
             'publish_receipt.py','freeze_progress.py','native_goal_control.py'}
    if any(str(OPS/name) in args for name in scripts):
        return True
    if 'app-server' in args and '--stdio' in args:
        try:
            parent=[x.decode(errors='replace') for x in (Path('/proc')/str(ppid)/'cmdline').read_bytes().split(b'\0') if x]
            return str(OPS/'native_goal_control.py') in parent or str(OPS/'quota_watch.py') in parent
        except OSError:
            pass
    # Any helper process spawned by the above native stop/quota app-server
    # inherits the protected API controller ancestry. No model is ever started
    # by these two exact scripts.
    try:
        parent_dir=Path('/proc')/str(ppid)
        parent=[x.decode(errors='replace') for x in (parent_dir/'cmdline').read_bytes().split(b'\0') if x]
        if 'app-server' in parent and '--stdio' in parent:
            gp=int((parent_dir/'stat').read_text().rsplit(')',1)[1].split()[1])
            grandparent=[x.decode(errors='replace') for x in (Path('/proc')/str(gp)/'cmdline').read_bytes().split(b'\0') if x]
            return str(OPS/'native_goal_control.py') in grandparent or str(OPS/'quota_watch.py') in grandparent
    except (OSError,ValueError,IndexError):
        pass
    return False

def process(pid):
    d=Path('/proc')/str(pid)
    try:
        stat=d.joinpath('stat').read_text().rsplit(')',1)[1].split()
        if stat[0]=='Z': return None
        args=[x.decode(errors='replace') for x in d.joinpath('cmdline').read_bytes().split(b'\0') if x]
        if not args: return None
        comm=d.joinpath('comm').read_text().strip()
        if comm.startswith('tmux') or pid==os.getpid() or ops_process(args,int(stat[1])): return None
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
    if not inspect_policy()['admit_model']:
        record('notice_rejected_stopped_or_expired',{'no_message_sent':True})
        return False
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

def signal_verified(old,sig):
    """No process-group kills: revalidate exact project ownership and PID birth."""
    current=process(old['pid'])
    if not current or current['start_ticks']!=old['start_ticks']:
        return False
    try:
        os.kill(old['pid'],sig)
        return True
    except (ProcessLookupError,PermissionError) as exc:
        record('signal_failure',{'pid':old['pid'],'signal':int(sig),'error_type':type(exc).__name__})
        return False

def immediate_quiesce(reason):
    """Local /proc only, no API, tmux/CLI command, status collection or sleep first."""
    before=owned()
    events=[]
    # Freeze launchers/model children before killing, so no grace period admits
    # additional requests. Discover/revalidate again to catch children racing
    # with the initial enumeration. In-flight provider cancellation is UNKNOWN.
    for unused in range(2):
        rows=before if unused==0 else owned()
        for old in rows:
            if signal_verified(old,signal.SIGSTOP):
                events.append({'pid':old['pid'],'start_ticks':old['start_ticks'],'signal':'SIGSTOP'})
    for old in owned():
        if signal_verified(old,signal.SIGKILL):
            events.append({'pid':old['pid'],'start_ticks':old['start_ticks'],'signal':'SIGKILL'})
    record('immediate_project_quiesce',{'reason':reason,'events':events})
    return before

def review_interruption_record(before,reason):
    """Only preservation metadata; never synthesize a verdict or accepted fact."""
    rows=[]
    t0=dt.datetime.fromisoformat(S['t0_utc']).timestamp()
    root=P/'verifier'/'runs'
    if root.is_dir():
        for d in sorted(root.iterdir()):
            try:
                if not d.is_dir() or d.stat().st_mtime<t0: continue
                result=d/'verification.json'
                rows.append({'run_id':d.name,
                    'status':'pending/interrupted' if not result.exists() else 'verification-file-present; native acceptance not inferred',
                    'meaning':'An existing native terminal receipt remains authoritative. Missing output at stop may also reflect an earlier failure.',
                    'verification_file_exists':result.exists(),'no_acceptance_promoted_by_stop':True})
            except OSError as exc:
                rows.append({'run_id':d.name,'status':'UNKNOWN','error_type':type(exc).__name__})
    body={'at':now(),'reason':reason,'native_runs_without_terminal_file':rows,
          'stopped_actor_identities':before,
          'all_inflight_model_reviews':'interrupted at local stop unless a prior complete native terminal receipt proves completion',
          'no_new_verdict_or_fact':True,'provider_cancellation':'UNKNOWN'}
    try:
        dest=Path(S['stage_dir'])/'control'/'STOPPED_PENDING_REVIEWS.json'
        if dest.exists():
            previous=json.loads(dest.read_text())
            identities=previous.get('stopped_actor_identities',[])+before
            by_birth={(r['pid'],r['start_ticks']):r for r in identities}
            body['stopped_actor_identities']=list(by_birth.values())
            body['first_observed_stop_at']=previous.get('first_observed_stop_at',previous.get('at'))
        else: body['first_observed_stop_at']=body['at']
        write_json(dest,body)
    except OSError as exc:
        record('review_interruption_inventory_failed',{'error_type':type(exc).__name__})

def local_snapshot(label):
    result={'at':now(),'project':PROJECT,'processes':owned(),
            'method':'local proc identity only; no potentially blocking CLI/status calls'}
    try: write_json(OPS/(label+'.json'),result)
    except OSError as exc: record('stop_snapshot_write_failed',{'label':label,'error_type':type(exc).__name__})
    return result

def stop_all(reason):
    before=immediate_quiesce(reason)
    # Only now, after no research process can make a new request, write metadata.
    review_interruption_record(before,reason)
    until=time.monotonic()+3
    while time.monotonic()<until:
        left=owned()
        if not left: break
        for old in left: signal_verified(old,signal.SIGKILL)
        time.sleep(0.1)
    result=local_snapshot('after-full-stop')
    time.sleep(0.25)
    second=local_snapshot('after-full-stop-recheck')
    record('full_stop',{'reason':reason,'remaining':second['processes']})
    stop_value={'at':now(),'reason':reason,
        'local_project_processes_remaining':second['processes'],
        'local_stop_confirmed':not second['processes'],
        'remote_provider_cancellation':'UNKNOWN',
        'native_goal_status':'UNKNOWN until real native post-stop readback'}
    if second['processes']:
        write_json(OPS/'STOP_PENDING.json',stop_value)
    else:
        if (OPS/'STOPPED.json').exists():
            previous=json.loads((OPS/'STOPPED.json').read_text())
            # The first actual empty-process stop time stays fixed. Watch
            # quiesce/fallback must not invalidate a fresh native API receipt.
            stop_value['at']=previous['at']
            stop_value['native_goal_status']=previous.get('native_goal_status','UNKNOWN')
            stop_value['last_local_observation_at']=now()
        write_json(OPS/'STOPPED.json',stop_value)
    return second

def goal_control(action,label):
    result=safe_run(['python3',str(OPS/'native_goal_control.py'),action,'--receipt',label],timeout=55)
    record('native_goal_'+action,result)
    return result

def finalize_stop_metadata(reason):
    # Independent fallback may quiesce immediately, but native API / receipt /
    # STOPPED metadata writers must never overlap.
    guard=(OPS/'stop-metadata.lock').open('a')
    try:
        try: fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return {'status':'native_stop_metadata_already_running'}
        if not (OPS/'STOPPED.json').exists():
            return {'status':'local_stop_not_confirmed; native pause still required',
                    'native_pause':goal_control('pause','native-goal-pause')}
        return _finalize_stop_metadata_locked(reason)
    finally:
        guard.close()

def _finalize_stop_metadata_locked(reason):
    """Real Goal API readback is preserved; failure stays UNKNOWN, never simulated."""
    goal_control('pause','native-goal-pause')
    goal_control('get','native-goal-post-stop')
    try:
        final=json.loads((OPS/'STOPPED.json').read_text())
        receipt=json.loads((OPS/'native-goal-post-stop.json').read_text())
        after=receipt.get('after',{}).get('goal',{})
        # Reject stale receipts from before this stop attempt.
        fresh=dt.datetime.fromisoformat(receipt['at'])>=dt.datetime.fromisoformat(final['at'])
        goal_status=after.get('status','UNKNOWN') if fresh and after.get('threadId')==S['native_thread_id'] else 'UNKNOWN'
    except (OSError,ValueError,KeyError,TypeError):
        final=json.loads((OPS/'STOPPED.json').read_text())
        goal_status='UNKNOWN'
    final['native_goal_status']=goal_status
    final['compliant_stop_confirmed']=final.get('local_stop_confirmed') and goal_status=='paused'
    write_json(OPS/'STOPPED.json',final)
    if final.get('local_stop_confirmed'):
        live=json.loads((OPS/'stage.json').read_text())
        live['status']='STOPPED';live['actual_stop_utc']=final['at']
        live['native_goal_stop_status']=goal_status
        write_json(OPS/'stage.json',live)
        pointer=P/'LIVE_STAGE.json'
        if pointer.exists() and json.loads(pointer.read_text()).get('stage_id')==live['stage_id']:
            write_json(pointer,live)
        (OPS/'WATCHDOG_DONE').touch()
        # Archival is allowed even when Goal readback is UNKNOWN, but must
        # preserve that failure and must not claim a fully compliant stop.
        if not (OPS/'final-archive-once.lock').exists():
            archive_log=(OPS/'final-archive.log').open('ab')
            subprocess.Popen([sys.executable,str(OPS/'final_archive.py')],cwd=ROOT,
                stdin=subprocess.DEVNULL,stdout=archive_log,stderr=subprocess.STDOUT,start_new_session=True)
            archive_log.close()
    return final

def finish(reason):
    # Acquire once, but even another active finish never prevents an immediate
    # local freeze/kill when a stop was requested.
    guard=(OPS/'finish.lock').open('w')
    try: fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:
        immediate_quiesce(reason)
        return {'status':'shutdown_already_running; local quiesce repeated'}
    write_json(OPS/'STOP_REQUESTED.json',{'at':now(),'reason':reason,'controller_pid':os.getpid()})
    try:
        goal_control('pause','native-goal-pause-before-stop')
        stop_all(reason)
    except Exception as exc:
        record('stop_all_exception',{'error_type':type(exc).__name__,'error':str(exc)[:400]})
        immediate_quiesce(reason)
        # Retry independent local-only sweep; watch also provides a fallback.
        stop_all(reason)
    return finalize_stop_metadata(reason)

def stop_triggered():
    return (OPS/'STOP_REQUESTED.json').exists() or (OPS/'QUOTA_GUARD_STOP_REQUEST.json').exists()

def emergency_stop(reason):
    # Only invoked after an explicit quota/hard-limit/user stop request.
    # It bypasses finish.lock, has no wall-clock research deadline and cannot
    # start before STOP_REQUESTED. It never restarts any model.
    if not stop_triggered():
        return {'status':'not_triggered'}
    record('triggered_stop_fallback',{'reason':reason})
    # The local kill can always be repeated, but a previously confirmed stop
    # is not rewritten while its native API writer is still active.
    immediate_quiesce(reason)
    if not (OPS/'STOPPED.json').exists():stop_all(reason)
    return finalize_stop_metadata(reason)

def watch():
    policy=inspect_policy()
    if S['status']=='STOPPED' or (OPS/'STOPPED.json').exists() or (OPS/'WATCHDOG_DONE').exists():
        print(json.dumps({'status':'already_stopped_no_watchdog_started','policy':policy}))
        return
    deadline=dt.datetime.fromisoformat(policy['T_stop']).timestamp()
    mono=time.monotonic()+max(0,deadline-time.time())
    (OPS/'watchdog.pid').write_text(str(os.getpid()))
    write_json(OPS/'WATCHDOG_READY.json',{'at':now(),'pid':os.getpid(),'hard_deadline_utc':policy['T_stop'],'monotonic_deadline':mono,'mode':'fixed36000seconds'})
    controller=None
    while not (OPS/'WATCHDOG_DONE').exists():
        # A later update may shorten the deadline, never lengthen this timer.
        live_deadline=dt.datetime.fromisoformat(inspect_policy()['T_stop']).timestamp()
        if live_deadline<deadline:
            mono-=deadline-live_deadline
            deadline=live_deadline
        remaining=min(deadline-time.time(),mono-time.monotonic())
        if remaining<=30 or stop_triggered() or (OPS/'GENERAL_CB_COMPLETE_READY.json').exists() or (Path(S['stage_dir'])/'control/GENERAL_CB_COMPLETE_READY.json').exists():
            if controller is None:
                log=(OPS/'watch-stop.log').open('ab')
                controller=subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'finish','Stage11 deadline reserve or explicit closure'],cwd=ROOT,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
                log.close()
        if remaining<=0:
            immediate_quiesce('Stage11 absolute 10-hour hard stop')
        time.sleep(0.3)
    record('watchdog_exit',{'pid':os.getpid()})

if __name__=='__main__':
    action=sys.argv[1]
    if action=='watch':watch()
    elif action=='deadline-readback':print(json.dumps(inspect_policy()))
    elif action=='snapshot':print(json.dumps(snapshot(sys.argv[2] if len(sys.argv)>2 else 'snapshot')))
    elif action=='notify':notify(sys.argv[2])
    elif action=='finish':print(json.dumps(finish(sys.argv[2])))
    elif action=='emergency':emergency_stop('Authorized same-stage stop fallback')
