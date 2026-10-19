from pathlib import Path
import json,hashlib,shutil,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1]; RT=ROOT/'runtime'; REPO=ROOT.parents[3]
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def copy(src,dst):
 assert not dst.exists(),str(dst)
 dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (RT/'SECOND_STAGE_PREPARATION_002.json').exists()
for stage in ['A_001','B_001','C_001']:
 complete=json.loads((RT/'dispatches'/stage/'COMPLETION.json').read_text())
 assert complete['exit_code']==0 and complete['final_exists']
 subprocess.run([str(Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')),'-X','utf8',str(RT/'deliver_stage_to_main.py'),stage],check=True)
G=ROOT/'native/R1'; assert not G.exists(); G.mkdir()
for name in ['AGENTS.md']:copy(ROOT/'native/A'/name,G/name)
for name in ['.agents','mcp','data']:
 shutil.copytree(ROOT/'native/A'/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for name in ['USER_INSTRUCTION.md','TASK.md','REVIEW_AND_SOURCES.md','PROJECT_BINDING.json','RUN_CLOCK.json','FAILURE_AND_PERSISTENCE_LIMITS.md','EXACT_INPUTS.json']:
 copy(ROOT/'native/A/input'/name,G/'input'/name)
shutil.copytree(ROOT/'results/frozen/A_001',G/'input/frozen/A_001')
copy(ROOT/'results/coordinator/SOURCE_PHASE_DEDUP_001.md',G/'input/SOURCE_PHASE_DEDUP_001.md')
(G/'runtime').mkdir()
base='921098754f8c262631d4b9f9b69273fa2c3ca8cd'
path='research/CB2D_UNIQUENESS/rounds/R009/PROOF_INVENTORY.md'
b=subprocess.check_output(['git','show',base+':'+path],cwd=REPO)
p=ROOT/'native/C/input/followup_sources/R009_PROOF_INVENTORY.md';p.write_bytes(b)
put(ROOT/'native/C/input/followup_sources/R009_PROOF_INVENTORY_BINDING.json',{'ref':base,'path':path,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'scope':'requested inventory only; missing historical proof requests not fabricated'})
put(RT/'SECOND_STAGE_PREPARATION_002.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'same_original_main':True,'fresh_reviewer':'R1','old_memory_copied_to_reviewer':False,'delivered_to_main':['A_001','B_001','C_001'],'review_object_sha256':h(G/'input/frozen/A_001/PERSONAL_DERIVATION_001.md'),'C_inventory_supplied':True,'clock_reset':False})
print('R1 fresh scoped packet and original-main A/B/C frozen deliveries prepared.')
