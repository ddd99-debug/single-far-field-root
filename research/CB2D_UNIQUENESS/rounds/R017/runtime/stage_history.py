from pathlib import Path
import json,subprocess,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R016'
BASE='43412bc6f74a28d98507c17b6289978d88bbb53f'
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
def sha(b):return hashlib.sha256(b).hexdigest()
old=json.loads((OLD/'runtime/FIXED_HISTORY_MANIFEST.json').read_text(encoding='utf-8'))['sources']
needed={'CB2D_PROBLEM','R013_MAIN002','R013_REPORT','R013_REVIEW_SCOPE','R001_FULL_SOURCE','R001_ERRATA','R001_GEOMETRY','R001_ACTIVE_CELLS','R001_BOUNDARY_ORDER','R015_MAIN004'}
source=[(e['id'],e['ref'],e['path']) for e in old if e['id'] in needed]
for name in ['REPORT','REVIEW_SCOPE','PROOF_INVENTORY']:
 source.append(('R016_'+name,BASE,'research/CB2D_UNIQUENESS/rounds/R016/'+name+'.md'))
proofs={'C001':('C_001','PERSONAL_CONSTRUCTION_001.md'),'C002':('C_002','PERSONAL_CONSTRUCTION_002.md'),'MAIN002':('MAIN_002','PERSONAL_DERIVATION_002.md'),'MAIN003':('MAIN_003','PERSONAL_DERIVATION_003.md'),'MAIN004':('MAIN_004','PERSONAL_DERIVATION_004.md'),'P001':('P_001','PERSONAL_DERIVATION_001.md'),'P002':('P_002','PERSONAL_DERIVATION_002.md'),'R003':('R_003','R003/TARGETED_REVIEW_003.md'),'R004':('R_004','R004/TARGETED_REVIEW_004.md'),'R005':('R_005','R005/TARGETED_REVIEW_005.md')}
for ident,(folder,name) in proofs.items():source.append(('R016_'+ident,BASE,'research/CB2D_UNIQUENESS/rounds/R016/results/frozen/'+folder+'/'+name))
for ident,name in [('SOURCE_FLOOR','COORDINATOR_SOURCE_FLOOR_012'),('EVENT_LOCK','COORDINATOR_EVENT_LOCK_CONNECTION_007')]:
 source.append(('R016_'+ident,BASE,'research/CB2D_UNIQUENESS/rounds/R016/results/'+name+'.md'))
out=[]
for ident,ref,path in source:
 b=git('show',ref+':'+path);p=ROOT/'input/references'/f'{ident}.md';p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
 out.append({'id':ident,'ref':ref,'path':path,'local':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':sha(b),'blob':git('rev-parse',ref+':'+path).decode().strip(),'current_read_status':'Staged exact bytes; not by itself proof reading'})
with (R/'FIXED_HISTORY_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sources':out},f,ensure_ascii=False,indent=2)
print(json.dumps({'sources':len(out),'bytes':sum(e['bytes'] for e in out)}))
