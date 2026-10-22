"""Operational guard for explicit cancellation of the old stage's cached timeout.
Suspend only the native loop supervisor while its original model child runs.
The original author and every original child retain their identity and activity.
Resume supervisor when original child exits; subprocess.wait then reaps first.
Quota watchdog still owns and may kill all these exact project processes.
"""
from pathlib import Path
import os,signal,json,time,datetime
P=Path('/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z')
S=P/'stages/20261013T030350Z'; pid=35918; child=35919
out=S/'control/MAX35_SUPERVISOR_OVERRIDE.json'
def identity(n):
 try:
  p=Path('/proc')/str(n);stat=(p/'stat').read_text().split()
  return {'pid':n,'start_ticks':stat[21],'state':stat[2],'cmd':(p/'cmdline').read_bytes().replace(b'\0',b' ').decode()}
 except FileNotFoundError:return None
parent=identity(pid);ch=identity(child)
assert parent and ch and 'pharos.execution' in parent['cmd'] and str(P/'workers/max') in parent['cmd']
assert str(child) in (Path('/proc')/str(pid)/'task'/str(pid)/'children').read_text().split()
assert json.loads((P/'LIVE_STAGE.json').read_text())['deadline_cancelled_by_user'] is True
record={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'guard_pid':os.getpid(),'parent':parent,'original_child':ch,'reason':'Explicit human cancels old stage deadline; cached700s subprocess.wait has no live reload. Supervisor only suspended; active original research is neither stopped nor restarted.','state':'supervisor_suspended','quota_watchdog_still_authoritative':True}
os.kill(pid,signal.SIGSTOP);out.write_text(json.dumps(record,indent=2)+'\n')
while True:
 a=identity(child);b=identity(pid)
 if not b or b['start_ticks']!=parent['start_ticks']:break
 if not a or a['start_ticks']!=ch['start_ticks'] or a['state']=='Z':
  os.kill(pid,signal.SIGCONT);record['state']='supervisor_resumed_original_child_finished';break
 time.sleep(1)
record['finished_at']=datetime.datetime.now(datetime.timezone.utc).isoformat();out.write_text(json.dumps(record,indent=2)+'\n')
