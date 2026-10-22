from pathlib import Path
import json,subprocess,datetime,re
P=Path.cwd();S=P/'stages/20261013T030350Z';C=S/'control';now=datetime.datetime.now(datetime.timezone.utc)
rows=[]
for line in subprocess.check_output(['ps','-eo','pid=,args='],text=True).splitlines():
 a=line.strip().split(None,1)
 if len(a)==2 and a[1].startswith('/') and '/vendor/' in a[1] and '/bin/codex ' in a[1] and str(P) in a[1]:
  m=re.search('/subagents/(sub[0-9]+)',a[1]);role=m.group(1) if m else ('max2' if '/workers/max2 ' in a[1] else 'max' if '/workers/max ' in a[1] else 'verifier' if '/verifier ' in a[1] else 'main');rows.append({'pid':int(a[0]),'role':role,'cmd':a[1]})
if not any(x['pid']==1484 for x in rows) and Path('/proc/1484').exists():rows.append({'pid':1484,'role':'main','cmd':'known original process alive'})
helpers=[];ended=[]
for role in ['A1','A2','B1','B2','C1','C2','D1','D2','E1','F1','F2','G1','G2','H1','H2','R1','R2']:
 fs=sorted(C.glob(f'NATIVE_{role}_CONTINUATION*.json'))
 if fs:
  d=json.loads(fs[-1].read_text());d['actual_model_pids']=[x['pid'] for x in rows if x['role']==Path(d['sub_home']).name];helpers.append(d)
  if not d['actual_model_pids']:ended.append({'role':role,'output':d['output'],'has_frontier':(Path(d['output'])/'FRONTIER.md').exists()})
helpers.append({'role':'E2','sub_home':str(P/'subagents/sub28'),'actual_model_pids':[x['pid'] for x in rows if x['role']=='sub28'],'output':str(S/'results/E2'),'same_original_continuous_actor':True})
slot=json.loads((C/'SOLE_REVIEW_SLOT.json').read_text());data={'at':now.isoformat(),'helpers':helpers,'actual_native_models':rows,'project_models_count':len(rows),'external_ops_reserved':0,'hard_cap':24,'sole_fact_submit_owner':slot.get('owner'),'counting':'native binaries only; excludes node wrappers','stop_condition':'subscription exhaustion/nativehardlimit/userstop','goal_identity_exception':'REBALANCE_GOAL_INCIDENT.md','ended_helpers':ended}
(C/'ACTORS_CURRENT.json').write_text(json.dumps(data,indent=2)+'\n');(C/f'ACTORS_{now:%Y%m%dT%H%M%SZ}.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'at':data['at'],'count':len(rows),'actors':[(x['role'],x['pid']) for x in rows],'ended':ended,'slot':slot.get('owner')},indent=2))
