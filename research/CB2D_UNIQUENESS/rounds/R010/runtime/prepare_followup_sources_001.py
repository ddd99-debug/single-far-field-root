from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];BASE='921098754f8c262631d4b9f9b69273fa2c3ca8cd'
rows=[]
for rel in ['PERSONAL_DERIVATION_001.md','WORKING_CALCULATIONS_001.md']:
 p='research/CB2D_UNIQUENESS/rounds/R009/results/frozen/B_001/'+rel
 b=subprocess.check_output(['git','show',BASE+':'+p],cwd=REPO);assert b==(REPO/p).read_bytes()
 for role in ['generation','A','B','C']:
  dst=ROOT/'native'/role/'input/followup_sources/R009_B001'/rel;dst.parent.mkdir(parents=True,exist_ok=True)
  with dst.open('xb') as f:f.write(b)
 rows.append({'path':p,'ref':BASE,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'role_copies':['generation','A','B','C']})
for name in ['SOURCE_PHASE_DEDUP_001.md','CORNER_PROJECTIVE_JET_DIAGNOSTIC_001.md']:
 b=(ROOT/'results/coordinator'/name).read_bytes()
 for role in ['generation','A','B','C']:
  dst=ROOT/'native'/role/'input/followup_sources'/name
  with dst.open('xb') as f:f.write(b)
 rows.append({'path':'results/coordinator/'+name,'ref':'R010 new coordinator diagnostic, not independent acceptance','bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'role_read_claim':False,'not_new_dispatch':'These exact files are prepared for the next saved prompt; no live instruction injection or author acceptance is claimed.'}
with (R/'FOLLOWUP_SOURCE_BINDING_001.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'sources':len(rows),'roles':4}))
