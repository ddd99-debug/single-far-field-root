"""Read-only Stage11 visibility snapshot. No model call, dispatch or mutation of research."""
from pathlib import Path
import os,json,time,datetime,sqlite3
O=Path('/home/ddd/src/Pharos/runtime/ops/20261014T075449Z')
P=Path('/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z')
S=P/'stages/20261014T075449Z'
def read(p,default=None):
 try:return json.loads(p.read_text())
 except (OSError,ValueError):return default
def ts(p):
 try:return p.stat().st_mtime
 except OSError:return None
def newest(paths):
 ps=[p for p in paths if p.is_file() and 'C064' not in str(p)]
 if not ps:return None
 p=max(ps,key=lambda p:p.stat().st_mtime)
 return {'path':str(p.relative_to(S)) if p.is_relative_to(S) else p.name,'at':ts(p)}
cfg=read(O/'stage.json',{})
processes=[]
for p in Path('/proc').iterdir():
 if not p.name.isdigit():continue
 try:
  args=[x.decode(errors='replace') for x in (p/'cmdline').read_bytes().split(b'\0') if x]
  if not args:continue
  cwd=os.readlink(p/'cwd');stat=(p/'stat').read_text().rsplit(')',1)[1].split()
  if stat[0]=='Z':continue
  if cwd==str(P) or cwd.startswith(str(P)+'/') or any(str(O) in x for x in args):
   processes.append({'pid':int(p.name),'exe':args[0],'args':args,'cwd':cwd,'birth':stat[19]})
 except (OSError,ValueError,IndexError):pass
models=[x for x in processes if x['exe'].endswith('/bin/codex') and 'app-server' not in x['args']]
goal={'status':'UNKNOWN','source':'native storage read-only'}
try:
 db=sqlite3.connect('file:'+str(P/'.codex-home/goals_1.sqlite')+'?mode=ro',uri=True,timeout=1)
 row=db.execute('SELECT goal_id,status,updated_at_ms FROM thread_goals WHERE thread_id=?',(cfg['logical_main_id'],)).fetchone();db.close()
 if row:goal.update({'id':row[0],'status':row[1],'updatedAt':row[2]/1000,'expectedIdentity':row[0]==cfg['native_goal_id']})
except Exception as e:goal['error']=type(e).__name__
roles=[]
for key,name,cwd,md in [('main','main · 全局综合',P,S/'math-main'),('A','A · 正交跨阶兼容',P/'workers/stage11r2a',S/'authors/A'),('B','B · 剩余相交几何',P/'workers/stage11r2b',S/'authors/B'),('N','N · 完整实际源',P/'workers/stage11r2n',S/'authors/N'),('verifier','原生 verifier',P/'verifier',S/'control')]:
 ps=[p for p in models if p['cwd']==str(cwd)]
 status=read(cwd/'.status.json',{}) if key not in ['main','verifier'] else {}
 if key=='main':
  logs=list((P/'.codex-home/sessions').rglob('*'+cfg['logical_main_id']+'*.jsonl'))
 elif key=='verifier':
  logs=list((P/'verifier/runs').glob('*/log.md'))
 else:logs=[cwd/'logs'/('round_'+str(status.get('round',0))+'.log')]
 lm=newest(md.rglob('*.md')) if key!='verifier' else None
 lastlog=max([ts(p) or 0 for p in logs],default=0) or None
 roles.append({'key':key,'name':name,'pids':[p['pid'] for p in ps],'running':bool(ps),'workerState':status.get('state'),'round':status.get('round'),'lastLogAt':lastlog,'lastMath':lm,'lastExitCode':status.get('last_rc')})
known={pid for r in roles for pid in r['pids']}
for cwd in sorted({p['cwd'] for p in models if p['pid'] not in known}):
 ps=[p for p in models if p['cwd']==cwd and p['pid'] not in known]
 d=Path(cwd)
 logs=list(d.glob('*.log'))+list(d.glob('logs/*.log'))+list(d.glob('*.jsonl'))
 logs+=list((d/'.codex-home/sessions').rglob('*.jsonl'))
 lm=newest(d.glob('*.md'))
 roles.append({'key':d.name,'name':'独立核查 / helper · '+d.name,'pids':[p['pid'] for p in ps],'running':True,'workerState':None,'round':None,'lastLogAt':max([ts(p) or 0 for p in logs],default=0) or None,'lastMath':lm,'lastExitCode':None})
services={}
for label,script in [('hardStop','stage_control.py'),('quota','quota_watch.py'),('publisher','continuous_archive.py')]:
 services[label]=[p['pid'] for p in processes if str(O/script) in p['args']]
quota=read(O/'QUOTA_LATEST.json',{})
delivery=read(O/'LATEST_DELIVERY.json',{})
facts=sorted(p.stem for p in (P/'fact_graph/facts').glob('*.md'))
terminal=read(O/'STOPPED.json')
snapshot={'collectedAt':time.time(),'stageId':cfg.get('stage_id'),'stageState':cfg.get('status'),'t0':cfg.get('t0_utc'),'deadline':cfg.get('hard_deadline_utc'),'goal':goal,'roles':roles,'modelCountNative':len(models),'modelCapIncludingOps':6,'services':services,'quota':{'at':quota.get('at'),'windows':quota.get('windows',[])},'reviewSlot':read(S/'control/SOLE_REVIEW_SLOT.json',{}),'factCount':len(facts),'factIds':facts,'delivery':delivery,'terminal':terminal,'bootId':Path('/proc/sys/kernel/random/boot_id').read_text().strip(),'noModelCalls':True,'noResearchMutation':True}
print(json.dumps(snapshot,ensure_ascii=False))

