from pathlib import Path
import hashlib,json,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime'
def sha(b):return hashlib.sha256(b).hexdigest()
source='research/CB2D_UNIQUENESS/rounds/R016/results/COORDINATOR_SYMMETRY_SOURCE_RANK_002.md'
ref='43412bc6f74a28d98507c17b6289978d88bbb53f'
b=subprocess.check_output(['git','show',ref+':'+source],cwd=REPO)
p=ROOT/'input/references/R016_SYMMETRY_RANK.md'
with p.open('xb') as f:f.write(b)
names=['CB2D_PROBLEM','R016_REPORT','R016_PROOF_INVENTORY','R016_REVIEW_SCOPE','R016_C001','R016_MAIN003','R015_MAIN004','R016_P002','R001_FULL_SOURCE','R001_ERRATA','R013_MAIN002','R016_SYMMETRY_RANK']
items=[]
for name in names:
 p=ROOT/'input/references'/f'{name}.md';raw=p.read_bytes()
 items.append({'path':p.relative_to(ROOT).as_posix(),'bytes':len(raw),'sha256':sha(raw),'scope':'Complete mathematical body read in this R017 turn; long combined outputs were completed by ranged follow-up reads.','acceptance':'Reading is not independent verification. Historical scopes retained.'})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'root coordinator','task_files':'TASK/MATH_TARGETS/SOURCE_MAP/MANIFEST fully read and bytes checked at fixed task commit','sources':items,'additional_source':{'id':'R016_SYMMETRY_RANK','ref':ref,'path':source,'sha256':sha(b)},'other_staged_sources':'Staging alone is not reading; no full read claimed here for other files.','R016_C003':'Source certificate not reread or rerun; execution gap kept. No new mainline dependency.','external_searches':'Two targeted web searches inspected metadata/snippets only; no external theorem carried and no exhaustiveness claim.','new_derivation':'results/COORDINATOR_ANTIPODAL_SCREEN_001.md; AUTHOR_RESEARCH, cheap screen only'}
p=ROOT/'results/COORDINATOR_READ_LEDGER_001.json'
with p.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'read_bodies':len(items),'added_fixed_source':sha(b)}))
