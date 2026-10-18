from pathlib import Path
import shutil,json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
G=ROOT/'native/generation';C=ROOT/'native/checker';OLD=REPO/'research/CB2D_UNIQUENESS/rounds/R006/runtime/native/generation'
assert not C.exists(),'Do not recreate checker context'
C.mkdir(parents=True)
def ext(p):return Path('\\\\?\\'+str(p.resolve()))
for name in ['AGENTS.md']:(C/name).write_bytes((G/name).read_bytes())
for name in ['.agents','mcp','data']:shutil.copytree(ext(G/name),ext(C/name),ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
# Historical same-problem memory only; do not preseed the checker with new author conclusions.
shutil.copytree(ext(OLD/'memory'),ext(C/'memory'))
(C/'input').mkdir();(C/'runtime').mkdir();(C/'frozen').mkdir()
for name in ['USER_REQUEST.md','RUN_CLOCK.json']:(C/'input'/name).write_bytes((G/'input'/name).read_bytes())
receipt={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_inputs':'same byte-verified R006 baseline and historical R005 dependencies','fresh_model_context':'NOT_LAUNCHED','new_author_memory_imported':False,'independent_checker_count_authorized':1,'same_problem_id':'cb2d/CB2D-R001-20261016'}
(ROOT/'runtime/CHECKER_WORKSPACE_PREPARATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
