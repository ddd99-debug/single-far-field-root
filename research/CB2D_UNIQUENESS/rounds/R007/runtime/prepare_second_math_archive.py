from publication import *
import re
files=[];known={};index=[]
for name in git('ls-files','--',PREFIX+'results/frozen',PREFIX+'reviews').decode().splitlines():
    p=REPO/name
    if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),name)
stages=['A_002','C_002','MAIN_002','R1_REFERENCE_002']
for stage in stages:
    base=ROOT/'results/frozen'/stage
    for p in sorted(base.rglob('*')):
        if not p.is_file():continue
        key=(p.name,hashlib.sha256(p.read_bytes()).hexdigest());own=p.relative_to(REPO).as_posix();canonical=known.get(key,own)
        index.append({'snapshot_path':own,'archive_path':canonical,'sha256':key[1],'bytes':p.stat().st_size,'same_bytes_reused':canonical!=own})
        if canonical==own:files.append(p);known[key]=own
for base in [ROOT/'reviews/reference/frozen_v1',ROOT/'reviews/reference/R1_first',ROOT/'reviews/reference/author_final_delta',ROOT/'reviews/challenge/C_first_002']:
    for p in sorted(base.rglob('*')):
        if p.is_file():files.append(p)
for stage in stages:
    out=R/'dispatches'/stage
    files += [out/name for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','stderr.log'] if (out/name).is_file()]
for stage in ['B_002','C_REFERENCE_003','A_RESPONSE_003','MAIN_003']:
    out=R/'dispatches'/stage
    files += [out/name for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json'] if (out/name).is_file()]
files += list((ROOT/'input/prompts').glob('*.md'))+list(R.glob('*.py'))
files += list((R/'sessions').glob('*.json'))+list(R.glob('MAIN_INPUT_DELIVERY_*.json'))
files += [R/n for n in ['REFERENCE_REVIEW_PREPARATION.json','B_SECOND_INPUT_BINDING.json','C_REFERENCE_FINAL_REVIEW_BINDING.json','MID_GOAL_TOOL_RETURN.json','PROJECT_LEAN_VERSION_TOOL_RETURN.json'] if (R/n).is_file()]
files += list(D.glob('FIRST_MATH_*'))
for name,source in [('REFERENCE_CATALOG_210.json',ROOT/'native/generation/input/REFERENCE_CATALOG.json'),('NATIVE_AGENTS.md',ROOT/'native/generation/AGENTS.md'),('ORIGINAL_PROJECT_BINDING.json',ROOT/'native/generation/input/PROJECT_BINDING.json')]:
    dest=D/name
    if not dest.exists():dest.write_bytes(source.read_bytes())
    else:assert dest.read_bytes()==source.read_bytes()
    files.append(dest)
put(D/'SECOND_MATH_OBJECT_INDEX.json',{'at_utc':now(),'note':'Unchanged local packet copies resolve to an existing archived byte-identical object; no old source is rewritten','objects':index})
put(D/'SECOND_MATH_SCOPE.json',{'at_utc':now(),'status':'RESEARCH_ACTIVE_NOT_TERMINAL','R005_C':'unchanged scoped positive mixed mass for same actual source/S/original mu, not zero corner mass','source_core_review':'R1 d24c88748fe0754c781dcdc5558c07fa376d9334927cc062fa0848619b02c1da accepted frozen A002 d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc within scope; quotient requires nonzero denominator, determinant implications q!=0','later_A002_final':'113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21; C independent check underway, no inherited acceptance of additions','nonleading_challenge':'C first challenge 722e3e8252e6ad553004127e1a1addd11fcb67a48450f7421e58c152975f85cb frozen before any R1 verdict or author response','main_actual_work':'first formula confluence plus completed off-shell and full-E outgoing-annihilator/cross-term attacks; a new global source attack MAIN_003 is running','B_actual_work':'B_002 actively tests actual full endpoint regularity using paid reference structure','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','source_excluded_classes':'none yet','whole_verifier':'NOT_SUBMITTED; no full blueprint','Lean':'NOT_COVERED','deadline_utc':'2026-10-18T21:21:40.818543Z'})
files += [D/'SECOND_MATH_OBJECT_INDEX.json',D/'SECOND_MATH_SCOPE.json']
files=sorted(set(p for p in files if p.is_file()))
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())],'Credential-like literal requires local review before publication'
put(R/'SECOND_MATH_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files_selected':len(files),'bytes':sum(p.stat().st_size for p in files),'unchanged_math_objects_reused':sum(x['same_bytes_reused'] for x in index)}))
