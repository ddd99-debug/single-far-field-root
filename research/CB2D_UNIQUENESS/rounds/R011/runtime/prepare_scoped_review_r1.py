from pathlib import Path
import shutil,json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';G=ROOT/'native/R1';OG=ROOT/'native/A'
assert (ROOT/'results/frozen/A_001/FROZEN_MANIFEST.json').is_file(),'Wait for mature frozen author object'
assert not G.exists(),'Never overwrite/reuse a new review identity'
G.mkdir(parents=True)
for name in ['.agents','mcp']:
 shutil.copytree(OG/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
(G/'AGENTS.md').write_bytes((OG/'AGENTS.md').read_bytes())
(G/'input').mkdir();(G/'runtime').mkdir();(G/'data/cb2d/CB2D-R001-20261016.refs').mkdir(parents=True)
(G/'data/cb2d/CB2D-R001-20261016.md').write_bytes((OG/'data/cb2d/CB2D-R001-20261016.md').read_bytes())
for p in (OG/'input').iterdir():
 if p.is_file() and p.name!='EXACT_INPUTS.json':shutil.copyfile(p,G/'input'/p.name)
src=OG/'data/cb2d/CB2D-R001-20261016.refs/R001';dst=G/'data/cb2d/CB2D-R001-20261016.refs/R001';shutil.copytree(src,dst)
shutil.copytree(ROOT/'results/frozen/A_001',G/'input/frozen/A_001')
original=json.loads((OG/'input/EXACT_INPUTS.json').read_text(encoding='utf-8'))
ledger={'files':[e for e in original['files'] if e['reference_path'].startswith('R001/')],'fresh_nonauthor_context':True,'current_other_author_reports_supplied':False,'old_round_memory_copied':False,'review_scope':'A001 sections 5-7 exact count and strict spectral/area consequence; not full X0 or other current calculations'}
(G/'input/EXACT_INPUTS.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'R1','new_nonauthor':True,'old_main_unchanged':True,'author_frozen_manifest_sha256':hashlib.sha256((ROOT/'results/frozen/A_001/FROZEN_MANIFEST.json').read_bytes()).hexdigest(),'whole_branch_candidate':False,'complete_X0_two_review_gate_not_satisfied_by_this_scoped_review':True}
with (R/'R1_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps(out))
