from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime'
REC=REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01';G=ROOT/'native/generation';C=ROOT/'native/R1';F=ROOT/'reviews/contact/frozen_v1'
assert not C.exists() and not F.exists()
def ext(p):return Path('\\\\?\\'+str(p.resolve()))
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
F.mkdir(parents=True);rows=[]
for name in ['A001_FULL_SOURCES_AND_CONTINUATION.md','READ_LEDGER.json']:
 src=ROOT/'native/A/results/R007_A'/name;b=src.read_bytes();(F/name).write_bytes(b);rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
put(F/'FROZEN_MANIFEST.json',{'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'author_stage':'A_001','stage_may_still_be_finishing_packaging':True,'review_object':'complete conditional contact theorem §§4–6, full source comparison and scope; no M claim','files':rows})
C.mkdir(parents=True)
(C/'AGENTS.md').write_bytes((G/'AGENTS.md').read_bytes())
for name in ['.agents','mcp','data']:shutil.copytree(ext(G/name),ext(C/name),ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
shutil.copytree(ext(REC/'native/generation/memory'),ext(C/'memory'))
(C/'input').mkdir();(C/'runtime').mkdir()
for name in ['TASK.md','MATH_START.md','SOURCES.json','MANIFEST.json','USER_REQUEST.md','RUN_CLOCK.json','PROJECT_BINDING.json','REFERENCE_CATALOG.json']:(C/'input'/name).write_bytes((G/'input'/name).read_bytes())
shutil.copytree(F,C/'input/frozen_contact')
put(R/'CONTACT_REVIEW_PREPARATION.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fresh_nonauthor_role':'R1','historical_memory_source':str(REC/'native/generation/memory'),'new_A_or_main_memory_imported':False,'capacity':'replaces completed B_001; at most original main plus three concurrent roles','original_goal_or_main_replaced':False,'frozen_files':rows})
print(json.dumps(rows))
