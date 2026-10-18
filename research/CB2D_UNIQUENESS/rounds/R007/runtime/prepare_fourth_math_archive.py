from publication import *
import re
files=[];known={};index=[]
for name in git('ls-files','--',PREFIX+'results/frozen',PREFIX+'reviews').decode().splitlines():
 p=REPO/name
 if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),name)
for stage in ['MAIN_003','R1_B_CONTINUATION_003','A_DEGENERATE_004']:
 base=ROOT/'results/frozen'/stage
 assert (base/'FROZEN_MANIFEST.json').is_file()
 for p in sorted(base.rglob('*')):
  if not p.is_file():continue
  key=(p.name,hashlib.sha256(p.read_bytes()).hexdigest());own=p.relative_to(REPO).as_posix();canonical=known.get(key,own)
  index.append({'snapshot_path':own,'archive_path':canonical,'sha256':key[1],'bytes':p.stat().st_size,'same_bytes_reused':canonical!=own})
  if canonical==own:files.append(p);known[key]=own
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','stderr.log']:
  p=R/'dispatches'/stage/name
  assert p.is_file(),p
  files.append(p)
for stage in ['C_SINGULAR_004','MAIN_004']:
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json']:
  p=R/'dispatches'/stage/name
  assert p.is_file(),p
  files.append(p)
 audit=json.loads((R/'dispatches'/stage/'VISIBLE_DISPATCH_AUDIT.json').read_text(encoding='utf-8'))
 assert audit.get('exact_bytes_equal') is True,audit
reads=[]
for stage,name in [('A_DEGENERATE_004','A004_SINGULAR_HISTORY_ATTACK.md'),('R1_B_CONTINUATION_003','FIRST_REPORT_003.md'),('MAIN_003','PERSONAL_DERIVATION_003.md'),('MAIN_003','CONFLUENCE_002.md')]:
 p=ROOT/'results/frozen'/stage/name
 reads.append({'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'scope':'full exact final body read, not independent acceptance'})
put(D/'COORDINATOR_READ_LEDGER_005.json',{'recorded_at_utc':now(),'reader':'outer coordinator, distinct from original mathematical main','files':reads,'note':'R1B/confluence full reads occurred before context continuation; A004 and final MAIN003 full bodies read after freeze. No unperformed historical read is claimed.'})
put(D/'FOURTH_MATH_OBJECT_INDEX.json',{'at_utc':now(),'note':'Full snapshot manifests preserved; identical old entries resolve to canonical archive bytes.','objects':index})
put(D/'FOURTH_MATH_SCOPE.json',{'at_utc':now(),'status':'RESEARCH_ACTIVE_NOT_TERMINAL','B002':'R1 5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b independently reconstructs exact 8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb. AUDIT_FINDING_ONLY within conditional local continuation, not M/N2.','A004':'1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633: complete new quadratic/cubic frozen-root and original-mu good-sector argument, full-history restricted open-arc continuation, exact failed hierarchy and moving-source tests. AUTHOR_RESEARCH; C independent reconstruction active.','MAIN003':'Two-wall connector/angular transition with full fixed-plane endpoint, scattered remainder and actual periods; second mathematical confluence. AUTHOR_RESEARCH; no exclusion.','MAIN004':'Same original main continues source-specific singular-state calculation and prospective synthesis, with actual earlier A002 and its final delta now supplied. Earlier source-read gap remains in immutable MAIN003.','nonleading_challenge':'C separate route challenge pending after its first report freeze','R005_C':'unchanged same-source/S/original-mu positive mixed witness at inherited scoped audit only','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','deadline_utc':'2026-10-18T21:21:40.818543Z','whole_verifier':'NOT_SUBMITTED'})
files+=list((ROOT/'input/prompts').glob('*.md'))+list(R.glob('*.py'))
files+=list(R.glob('MAIN_INPUT_DELIVERY_*.json'))
files+=list((D/'native_main_handoff_003').rglob('*'))
files+=list(D.glob('THIRD_MATH_*'))
files += [D/'COORDINATOR_READ_LEDGER_005.json',D/'FOURTH_MATH_OBJECT_INDEX.json',D/'FOURTH_MATH_SCOPE.json']
files += [R/n for n in ['MAIN_VERSION_GAP_DELIVERY.json','C_SINGULAR_004_INPUT_BINDING.json','MAIN_004_INPUT_BINDING.json','MID_GOAL_TOOL_RETURN_002.json']]
files=sorted(set(p for p in files if p.is_file()))
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/'FOURTH_MATH_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files_selected':len(files),'bytes':sum(p.stat().st_size for p in files),'unchanged_math_objects_reused':sum(x['same_bytes_reused'] for x in index)}))
