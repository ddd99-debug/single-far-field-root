"""Native, project-pinned Codex Goal get/pause; no direct database mutation."""
from pathlib import Path
import argparse,datetime,json,os,select,subprocess,time
OPS=Path(__file__).resolve().parent
P=Path('/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z')
BINARY='/home/ddd/src/Pharos/runtime/codex-npm/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex'
THREAD='01a1267c-131b-7d33-9e53-147512812cca'
parser=argparse.ArgumentParser()
parser.add_argument('action',choices=['get','pause','resume'])
parser.add_argument('--authorized-stage-resume',action='store_true')
parser.add_argument('--receipt',default='native-goal-final-readback')
args=parser.parse_args()
if args.action=='resume' and (not args.authorized_stage_resume or (OPS/'STOPPED.json').exists()):
    raise SystemExit('Resume requires this explicitly authorized stage and cannot follow its stop.')
if args.action=='resume':
    from time_policy import require_model_admission
    require_model_admission()  # Before any native app-server or potential request.
if not args.receipt.replace('-','').replace('_','').isalnum():
    raise SystemExit('Receipt must be a plain filename stem.')
env=os.environ.copy()
# The existing, real project actor home, not an invented temporary account/home.
env['CODEX_HOME']=str(P/'.codex-home')
stderr=(OPS/(args.receipt+'.stderr')).open('wb')
proc=subprocess.Popen([BINARY,'app-server','--stdio'],cwd=P,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=stderr)
buffer=b''
def send(value):
    proc.stdin.write((json.dumps(value)+'\n').encode());proc.stdin.flush()
def response(request_id):
    global buffer
    deadline=time.monotonic()+12
    while time.monotonic()<deadline:
        while b'\n' in buffer:
            line,buffer=buffer.split(b'\n',1)
            try:message=json.loads(line)
            except json.JSONDecodeError:continue
            if message.get('id')==request_id:
                if 'error' in message:raise RuntimeError(json.dumps(message['error']))
                return message['result']
        if proc.poll() is not None:raise RuntimeError('Native app-server exited before response')
        if select.select([proc.stdout],[],[],max(0,deadline-time.monotonic()))[0]:
            chunk=os.read(proc.stdout.fileno(),65536)
            if not chunk:raise RuntimeError('Native app-server stdout closed')
            buffer+=chunk
    raise TimeoutError('Native API response timeout')
def get(request_id):
    send({'id':request_id,'method':'thread/goal/get','params':{'threadId':THREAD}})
    value=response(request_id)
    if not value.get('goal') or value['goal'].get('threadId')!=THREAD:
        raise RuntimeError('Expected exact existing project Goal was not returned')
    return value
try:
    send({'id':1,'method':'initialize','params':{'clientInfo':{'name':'pharos_finite_stage_ops','title':'Finite-stage goal control','version':'1.0'},'capabilities':{'experimentalApi':True,'requestAttestation':False}}})
    init=response(1)
    if Path(init['codexHome']).resolve()!=(P/'.codex-home').resolve():
        raise RuntimeError('Native server loaded a different Codex home')
    send({'method':'initialized'})
    before=get(2);mutation=None
    if args.action in ['resume','pause']:
        state=json.loads((OPS/'stage.json').read_text())
        if args.action=='resume' and datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime.fromisoformat(state['hard_deadline_utc']):
            raise RuntimeError('Stage already at absolute cutoff')
        import sqlite3
        db=sqlite3.connect('file:'+str(P/'.codex-home/goals_1.sqlite')+'?mode=ro',uri=True)
        identities=[]
        for name, in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"):
            cols=[r[1] for r in db.execute('PRAGMA table_info('+name+')')]
            if 'goal_id' in cols and 'thread_id' in cols:
                identities.extend(r[0] for r in db.execute('SELECT goal_id FROM '+name+' WHERE thread_id=?',(THREAD,)))
        db.close()
        if identities != [state['native_goal_id']]:
            raise RuntimeError('Real Goal identity changed; refuse resume')

    if args.action in ['pause','resume']:
        send({'id':3,'method':'thread/goal/set','params':{'threadId':THREAD,'status':('paused' if args.action=='pause' else 'active')}})
        mutation=response(3)
        if mutation['goal']['threadId']!=THREAD or mutation['goal']['status']!=('paused' if args.action=='pause' else 'active'):
            raise RuntimeError('Native pause did not confirm requested state')
    after=get(4)
    if args.action in ['pause','resume'] and after['goal']['status']!=('paused' if args.action=='pause' else 'active'):
        raise RuntimeError('Readback does not confirm pause')
    for key in ['objective','tokenBudget','createdAt','threadId']:
        if before['goal'][key]!=after['goal'][key]:
            raise RuntimeError('Unexpected change to Goal identity/objective/budget')
    receipt={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'operation':args.action,'native_binary':BINARY,'initialize':init,'before':before,'set_response':mutation,'after':after,'no_direct_database_mutation':True,'no_thread_start_or_model_request':True}
    (OPS/(args.receipt+'.json')).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'operation':args.action,'thread_id':THREAD,'status':after['goal']['status'],'receipt':str(OPS/(args.receipt+'.json'))}))
finally:
    proc.terminate()
    try:proc.wait(timeout=3)
    except subprocess.TimeoutExpired:proc.kill();proc.wait()
    stderr.close()
