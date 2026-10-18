from publication import *
import re

files=[];known={};index=[]
for name in git('ls-files','--',PREFIX+'results/frozen',PREFIX+'reviews').decode().splitlines():
 p=REPO/name
 if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),name)
stages=['B_002','C_REFERENCE_003','A_RESPONSE_003']
for stage in stages:
 base=ROOT/'results/frozen'/stage
 assert (base/'FROZEN_MANIFEST.json').is_file()
 for p in sorted(base.rglob('*')):
  if not p.is_file():continue
  key=(p.name,hashlib.sha256(p.read_bytes()).hexdigest());own=p.relative_to(REPO).as_posix();canonical=known.get(key,own)
  index.append({'snapshot_path':own,'archive_path':canonical,'sha256':key[1],'bytes':p.stat().st_size,'same_bytes_reused':canonical!=own})
  if canonical==own:files.append(p);known[key]=own
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','stderr.log']:
  p=R/'dispatches'/stage/name
  if p.is_file():files.append(p)
for stage in ['R1_B_CONTINUATION_003','A_DEGENERATE_004']:
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json']:
  p=R/'dispatches'/stage/name
  assert p.is_file(),p
  files.append(p)
 audit=json.loads((R/'dispatches'/stage/'VISIBLE_DISPATCH_AUDIT.json').read_text(encoding='utf-8'))
 assert audit.get('exact_bytes_equal') is True,audit
files+=list((ROOT/'input/prompts').glob('*.md'))+list(R.glob('*.py'))
files+=list((ROOT/'math').glob('*.md'))+list(R.glob('MAIN_INPUT_DELIVERY_*.json'))
files+=list(D.glob('SECOND_MATH_*'))+list(D.glob('COORDINATOR_READ_LEDGER_*.json'))
files+=[R/n for n in ['B_REVIEW_003_INPUT_BINDING.json','A_DEGENERATE_004_INPUT_BINDING.json']]
put(D/'COORDINATOR_READ_LEDGER_004.json',{'at_utc':now(),'reader':'outer coordinator, distinct from original mathematical main','scope':'full exact final B002 read in contiguous ranges, not an independent acceptance verdict','files':[{'path':'results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md','bytes':35092,'sha256':'8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb'}]})
put(D/'THIRD_MATH_OBJECT_INDEX.json',{'at_utc':now(),'note':'Full local packet manifests retained; unchanged snapshot entries resolve to existing byte-identical canonical archive objects. No old-round rewrite.','objects':index})
put(D/'THIRD_MATH_SCOPE.json',{'at_utc':now(),'status':'RESEARCH_ACTIVE_NOT_TERMINAL','B002_author_candidate':'8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb: complete-history holomorphic evolution proves conditional local continuation at Delta!=0; independent R1 rebuild active','A002_final_scoped_review':'C 5925d338eba523ad6cf97834d11bb4e2275df3ffc461ee57edc66bcf4792e63a reviewed final 113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21; source-domain conclusions AUDIT_FINDING_ONLY with quotient and one-sided trace wording qualifications','C_anchor_derivation':'b4aa6d330fc6724f2675b85273ff0b9c431e59a3b4495ce7c735bcce187c57a5 is separate author work, not independently accepted by its own report','A_response':'new bounded A003 correction preserves all zero/rank cases; old source versions immutable','new_substantive_attack':'A_DEGENERATE_004 checks a new unreviewed coordinator second/cubic jet probe and actual singular history continuation; no claim from finite multiplicity alone','main':'MAIN_003 personally derives actual connector/period/spectral formulas; all three originally pending frozen packets delivered for second confluence','R005_C':'unchanged original scoped same-source/S/mu positive mixed mass, not zero corner mass','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','whole_verifier':'NOT_SUBMITTED','deadline_utc':'2026-10-18T21:21:40.818543Z'})
put(R/'PROGRESS_OUTPUT_ENCODING_FIX.json',{'at_utc':now(),'observation':'Coordinator progress display raised UnicodeEncodeError under gbk when printing the completed B002 public message containing U+21D2. Native source event files and model completion were retained.','fix':'Current R007 progress.py now serializes non-ASCII characters with ensure_ascii=True. Previously committed script bytes are preserved in Git.','raw_historical_trace_reconstructed':False,'native_model_failure':False})
files += [D/'COORDINATOR_READ_LEDGER_004.json',D/'THIRD_MATH_OBJECT_INDEX.json',D/'THIRD_MATH_SCOPE.json',R/'PROGRESS_OUTPUT_ENCODING_FIX.json']
files=sorted(set(p for p in files if p.is_file()))
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/'THIRD_MATH_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files_selected':len(files),'bytes':sum(p.stat().st_size for p in files),'unchanged_math_objects_reused':sum(x['same_bytes_reused'] for x in index)}))
