from publication import *
import re
files=[];known={};index=[]
for name in git('ls-files','--',PREFIX+'results/frozen',PREFIX+'reviews').decode().splitlines():
 p=REPO/name
 if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),name)
for stage in ['MAIN_004','C_SINGULAR_004','B_SOURCE_CLASS_003']:
 base=ROOT/'results/frozen'/stage
 assert (base/'FROZEN_MANIFEST.json').is_file(),stage
 for p in sorted(base.rglob('*')):
  if not p.is_file():continue
  sha=hashlib.sha256(p.read_bytes()).hexdigest();key=(p.name,sha);own=p.relative_to(REPO).as_posix();canonical=known.get(key,own)
  index.append({'snapshot_path':own,'archive_path':canonical,'sha256':sha,'bytes':p.stat().st_size,'same_bytes_reused':canonical!=own})
  if canonical==own:files.append(p);known[key]=own
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','stderr.log']:
  p=R/'dispatches'/stage/name;assert p.is_file(),p;files.append(p)
for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json']:
 p=R/'dispatches/C_SOURCE_CLASS_005'/name;assert p.is_file(),p;files.append(p)
for stage in ['MAIN_004','C_SINGULAR_004','B_SOURCE_CLASS_003','C_SOURCE_CLASS_005']:
 audit=json.loads((R/'dispatches'/stage/'VISIBLE_DISPATCH_AUDIT.json').read_text(encoding='utf-8'));assert audit['exact_bytes_equal'] is True
put(D/'FIFTH_MATH_OBJECT_INDEX.json',{'at_utc':now(),'objects':index,'note':'Exact snapshot manifests retained; unchanged entries resolve to canonical byte-identical archive paths.'})
put(D/'FIFTH_MATH_SCOPE.json',{'at_utc':now(),'status':'RESEARCH_ACTIVE_NOT_TERMINAL','A004_scoped_review':'C004 first 7a1ad3b659e18a5fcf26481ea98dfa1429b46e81746a851d2c0e02396c1125fa independently reconstructs 1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633 within all explicit local qualifications, no original-mu mass exclusion.','MAIN004':'Source-specific fold/cubic discriminant tangency and actual local cap mass diagnostic; third confluence; author work not inherited from C A004 audit.','B003':'Actual full-source horizontal trace, exact reflected overlap, and N=delta L1/K1 on the genuine one-sided source trace. Domain/evolution of K1 is not paid as a nearby analytic state functional. AUTHOR_RESEARCH.','C005':'Fresh scoped reconstruction/challenge of mature MAIN004 and B003 is active, no verdict anticipated.','original_main_next':'Synthesize the actual final source-class test and its real independent challenge before the round decision.','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','R005_C':'unchanged old same-source/S/original-mu conditional positive mixed witness; not corner nullity','whole_verifier':'NOT_SUBMITTED','deadline_unchanged':'2026-10-18T21:21:40.818543Z'})
files+=list((ROOT/'input/prompts').glob('*.md'))+list(R.glob('*.py'))+list(R.glob('MAIN_INPUT_DELIVERY_*.json'))
files+=list((ROOT/'input/working_snapshots/MAIN004_FOR_B003').glob('*'))+list((D/'native_main_handoff_004').glob('*'))
files+=list(D.glob('FOURTH_MATH_*'))+list(D.glob('COORDINATOR_READ_LEDGER_*.json'))
files += [D/'FIFTH_MATH_OBJECT_INDEX.json',D/'FIFTH_MATH_SCOPE.json']
files += [R/n for n in ['B_SOURCE_CLASS_003_INPUT_BINDING.json','C_SOURCE_CLASS_005_INPUT_BINDING.json']]
files=sorted(set(p for p in files if p.is_file()))
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/'FIFTH_MATH_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files_selected':len(files),'bytes':sum(p.stat().st_size for p in files),'unchanged_math_objects_reused':sum(x['same_bytes_reused'] for x in index)}))
