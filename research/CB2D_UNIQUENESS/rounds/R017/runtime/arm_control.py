from control_rpc import *
import hashlib,os
R=ROOT/'runtime'
assert not (R/'WATCHDOG_ARMED.json').exists()
args=[str(EXE),'app-server','generate-json-schema','--experimental','--out',str(R/'protocol')]
x=subprocess.run(args,capture_output=True,timeout=30)
schema=R/'protocol/v2/ThreadGoalSetParams.json'
record={'at_utc':now(),'argv':args,'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace'),'models_launched':False,'database_access':False}
x.check_returncode()
b=schema.read_bytes();v=json.loads(b)
assert 'active' in b.decode() and 'status' in v['properties'] and 'threadId' in v['properties']
record.update(goal_set_schema_sha256=hashlib.sha256(b).hexdigest(),status_only_supported=True,only_same_goal_status_mutation_authorized=True)
put(R/'PROTOCOL_GENERATION.json',record)
py=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
args=[py,'-X','utf8',str(R/'production_watchdog.py')]
with (R/'watchdog.stdout.log').open('xb') as out,(R/'watchdog.stderr.log').open('xb') as err:
 p=subprocess.Popen(args,cwd=R,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
put(R/'WATCHDOG_LAUNCH.json',{'at_utc':now(),'pid':p.pid,'argv':args,'hidden':True,'owned_only':True})
for _ in range(100):
 if (R/'WATCHDOG_ARMED.json').exists():break
 if p.poll() is not None:raise RuntimeError('Watchdog exited before arming')
 time.sleep(.1)
assert (R/'WATCHDOG_ARMED.json').exists()
print(json.dumps({'armed':True,'pid':p.pid,'clock':json.loads((R/'RUN_CLOCK.json').read_text())}))
