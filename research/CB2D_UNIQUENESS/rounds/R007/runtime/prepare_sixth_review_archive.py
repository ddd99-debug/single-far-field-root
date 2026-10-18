from publication import *
import re
stage='C_SOURCE_CLASS_005';base=ROOT/'results/frozen'/stage
assert (R/'dispatches'/stage/'COMPLETION.json').is_file()
assert (base/'FROZEN_MANIFEST.json').is_file()
known={};files=[];index=[]
for name in git('ls-files','--',PREFIX+'results/frozen',PREFIX+'reviews').decode().splitlines():
 p=REPO/name
 if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),name)
for p in sorted(base.rglob('*')):
 if not p.is_file():continue
 sha=hashlib.sha256(p.read_bytes()).hexdigest();key=(p.name,sha);own=p.relative_to(REPO).as_posix();canonical=known.get(key,own)
 index.append({'snapshot_path':own,'archive_path':canonical,'sha256':sha,'bytes':p.stat().st_size,'same_bytes_reused':own!=canonical})
 if own==canonical:files.append(p);known[key]=own
for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','stderr.log']:
 p=R/'dispatches'/stage/name;assert p.is_file();files.append(p)
for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json']:
 p=R/'dispatches/MAIN_005'/name;assert p.is_file();files.append(p)
put(D/'SIXTH_REVIEW_OBJECT_INDEX.json',{'at_utc':now(),'objects':index,'note':'Exact unchanged objects reused; original frozen manifest retained.'})
put(D/'SIXTH_REVIEW_SCOPE.json',{'at_utc':now(),'status':'C005_FROZEN_ORIGINAL_MAIN005_ACTIVE',
 'first_report_sha256':'08a156fb299064096347f1d460adeb5d9668d4f2d19d9b79990753bc83051ade',
 'scope':'Independent reconstruction of exact MAIN004/B003 local source statements; actual-trace factorization supported, analytic source-state evaluation and global original-mu exclusion remain unpaid.',
 'route_challenge_sha256':'0ad4abe903fd236cb6172201598433efe2522f6a578894f1faa4606271582345',
 'original_main_final_synthesis_pending':True,'no_terminal_decision_anticipated':True,
 'whole_M_N2_reviews':0,'whole_target_verifier_submissions':0,'deadline_unchanged':'2026-10-18T21:21:40.818543Z'})
files += list(D.glob('FIFTH_MATH_*'))
files += [D/'SIXTH_REVIEW_OBJECT_INDEX.json',D/'SIXTH_REVIEW_SCOPE.json',D/'COORDINATOR_READ_LEDGER_007.json',
 ROOT/'DEPENDENCIES.md',ROOT/'REVIEW_SCOPE.md',ROOT/'input/prompts/MAIN_005.md',R/'MAIN_005_INPUT_BINDING.json',
 R/'MAIN_INPUT_DELIVERY_C_SOURCE_CLASS_005.json',R/'prepare_main_005.py',R/'record_read_007.py',R/'prepare_sixth_review_archive.py']
files=sorted(set(files));assert all(p.is_file() for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/'SIXTH_REVIEW_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'selected':len(files),'unchanged_math_objects_reused':sum(x['same_bytes_reused'] for x in index)}))
