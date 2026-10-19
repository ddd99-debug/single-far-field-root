from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
full=[ROOT/'results/frozen'/stage/name for stage,names in {
 'A_001':['PERSONAL_DERIVATION_001.md','RESULT_001.md','exact_jet_algebra_001.js','EXACT_ALGEBRA_001.log'],
 'B_001':['PERSONAL_DERIVATION_001.md','RESULT_001.md'],
 'C_001':['PERSONAL_DERIVATION_001.md','SOURCE_REQUEST_001.md'],
 'MAIN_001':['PERSONAL_DERIVATION_001.md','SCOPE_ADDENDUM_001.md']}.items() for name in names]
full += [REPO/'research/CB2D_UNIQUENESS/rounds/R001'/name for name in ['results/math/ROOT_FULL_SOURCE_RADIATION_001.md','PLANAR_STARTING_IDENTITIES.md']]
rows=[]
for p in full:
 b=p.read_bytes();rows.append({'path':p.relative_to(REPO).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'scope':'full text personally read by outer coordinator in R010; not independent acceptance'})
p=ROOT/'results/coordinator/READ_LEDGER_002.json'
with p.open('x',encoding='utf-8') as f:
 json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actor':'outer coordinator /root, distinct from original native main','full_reads':rows,'partial_reads':[{'path':'research/CB2D_UNIQUENESS/rounds/R009/results/frozen/B_001/PERSONAL_DERIVATION_001.md','scope':'section 3 first-order full computation through 3.9 and opening of next part; not full manuscript read'}],'truncation_resolution':'First combined frozen A/MAIN display at compaction was unavailable: both full personal manuscripts were reread in bounded calls. MAIN scope addendum was separately reread. No hash-only file counted as full read.'},f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_read_files':len(rows),'path':str(p)}))
