"""Read-only stopped-project audit; never resume a Goal or start a model."""
from pathlib import Path
import datetime as dt,hashlib,importlib.util,json,sqlite3,subprocess,sys
OPS=Path('/home/ddd/src/Pharos/runtime/ops/20261010T193451Z')
spec=importlib.util.spec_from_file_location('stage_control',OPS/'stage_control.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
label=sys.argv[1] if len(sys.argv)>1 else 'final-physical-audit'
goal=m.goal_control('get',label+'-native-goal')
snap=m.snapshot(label+'-runtime')
dbs=[]
for p in sorted(m.P.rglob('goals_1.sqlite')):
    conn=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True);conn.row_factory=sqlite3.Row
    rows=[dict(x) for x in conn.execute('SELECT thread_id,goal_id,status,objective,updated_at_ms FROM thread_goals')]
    conn.close()
    dbs.append({'actor_database':str(p.relative_to(m.P)),'goals':rows})
watchpid=int((OPS/'watchdog.pid').read_text().strip())
watch={'recorded_pid':watchpid,'process_present':False,'this_stage_watchdog_active':False}
try:
    d=Path('/proc')/str(watchpid); st=(d/'stat').read_text().rsplit(')',1)[1].split()
    args=[x.decode(errors='replace') for x in (d/'cmdline').read_bytes().split(b'\0') if x]
    watch.update(process_present=True,state=st[0],args=args,this_stage_watchdog_active=st[0]!='Z' and str(OPS/'stage_control.py') in args and 'watch' in args)
except (OSError,ValueError,IndexError):pass
port=m.run(['ss','-H','-ltnp','sport','=',':'+str(m.S['verify_port'])])
base=json.loads((OPS/'baseline-facts.json').read_text())
facts={p.stem:hashlib.sha256(p.read_bytes()).hexdigest() for p in (m.P/'fact_graph/facts').glob('*.md')}
goals=[g for d in dbs for g in d['goals']]
r={'at':m.now(),'project':m.PROJECT,'stage':m.S['stage_id'],'native_goal_receipt':label+'-native-goal.json','native_goal_command_returncode':goal['returncode'],'runtime_receipt':label+'-runtime.json','read_only_goal_databases':dbs,'goal_exact_identity_paused':len(goals)==1 and goals[0]['thread_id']==m.S['native_thread_id'] and goals[0]['goal_id']==m.S['native_goal_id'] and goals[0]['status']=='paused','all_project_active_goals':[] if not goals else [g for g in goals if g['status']=='active'],'project_owned_processes':snap['processes'],'watchdog':watch,'port_readback':port,'tmux_readback':snap['tmux'],'local_process_port_tmux_watchdog_stop_confirmed':not snap['processes'] and port['returncode']==0 and not port['stdout'].strip() and snap['tmux']['returncode']!=0 and not watch['this_stage_watchdog_active'],'facts_same_set_and_bytes':facts==base,'new_fact_ids':sorted(set(facts)-set(base)),'provider_side_cancellation':'Not independently observable; local evidence only.','no_research_resumed':True}
(OPS/(label+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:r[k] for k in ['at','goal_exact_identity_paused','local_process_port_tmux_watchdog_stop_confirmed','facts_same_set_and_bytes','new_fact_ids']},ensure_ascii=False))
if not r['goal_exact_identity_paused'] or not r['local_process_port_tmux_watchdog_stop_confirmed'] or not r['facts_same_set_and_bytes']:sys.exit(2)
