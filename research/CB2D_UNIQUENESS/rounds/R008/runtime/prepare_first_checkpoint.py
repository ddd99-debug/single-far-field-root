from publication import *
import re
stages=['MAIN_001','A_001','B_001','C_001'];files=[]
for stage in stages:
 files += [p for p in (ROOT/'results/frozen'/stage).rglob('*') if p.is_file()]
 out=R/'dispatches'/stage
 assert (out/'COMPLETION.json').is_file()
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json']:
  p=out/name;assert p.is_file(),p;files.append(p)
for stage in ['MAIN_002','A_002','R1_MU_REVIEW_001','R2_MU_REVIEW_001']:
 out=R/'dispatches'/stage
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json']:
  p=out/name
  if p.is_file():files.append(p)
files += list((ROOT/'input/prompts').glob('*.md'))+list(R.glob('*.py'))+list((R/'sessions').glob('*.json'))
files += [R/name for name in ['CONFLUENCE_AND_REVIEW_PREPARATION_001.json','A_SECOND_PREPARATION.json','QUOTA_OBSERVATION_002.json','MAIN_INPUT_DELIVERY_A_001.json','MAIN_INPUT_DELIVERY_B_001.json','MAIN_INPUT_DELIVERY_C_001.json']]
files += [p for p in D.glob('INITIAL_INPUT*') if p.is_file()]
status={'at_utc':now(),'status':'ACTIVE_RESEARCH_AND_TWO_FRESH_BRANCH_AUDITS','activation':json.loads((R/'RUN_CLOCK.json').read_text()),'same_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','research_stages':['MAIN_002','A_002'],'fresh_independent_audits':['R1_MU_REVIEW_001','R2_MU_REVIEW_001'],'audit_object':'Frozen MAIN001 v2, complete conditional original-mu collar minorant and full-source sampling scope; no new audit returned yet','AUTHOR_RESEARCH':['MAIN001 v2','A001 original disk comparison and two-wall source test','A002 corrected finite-base support','B001 actual scalar feedback and limited local countertests','C001 direct comparison-domain/stress derivation'],'AUDIT_FINDING_ONLY':'C001 FIRST_REPORT_001: targeted exact R007 MAIN005 source-jet identities and cross-paper connection; not author C direct derivation','withdrawn_unproved':'A001_GLOBAL_DEFECT_AND_SOURCE_INFINITY equations (1.2),(1.3),(6.1),(6.3),(7.1)-(7.3) and associated RESULT001 height conclusions are superseded by A002_GLOBAL_DEFECT_CORRECTION; mixed-to-corner loss was missing','validity_pending':'New author conclusions are not independently accepted by publication','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','whole_problem_verifier':'NOT_SUBMITTED; no complete original blueprint','raw_private_rollouts':'not exported; public dispatch context, exact user prompts, frozen mathematical results and actual returned review scope are retained','old_R005_C':'unchanged same source/S/original mu and original scoped audit','automatic_next_round':False}
put(D/'FIRST_CHECKPOINT_SCOPE.json',status);files.append(D/'FIRST_CHECKPOINT_SCOPE.json')
index=['# R008 first mathematical checkpoint','', 'Research remains active. All new author proofs below remain AUTHOR_RESEARCH unless a separate exact scope says otherwise. This archive is not mathematical acceptance.','', 'A001 global infinity-only support and its height conclusions were withdrawn by the author; read A002 correction first. Old bytes are retained.','']
for stage in stages:
 index += ['## '+stage,'']
 for p in sorted((ROOT/'results/frozen'/stage).glob('*.md')):
  index.append('- ['+p.name+'](../'+p.relative_to(ROOT).as_posix()+') — SHA256 `'+hashlib.sha256(p.read_bytes()).hexdigest()+'`')
 index.append('')
ip=D/'FIRST_CHECKPOINT_INDEX.md';ip.write_text('\n'.join(index)+'\n',encoding='utf-8');files.append(ip)
files=sorted(set(p for p in files if p.is_file()));assert all(p.is_relative_to(ROOT) for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
flagged=[str(p.relative_to(ROOT)) for p in files if secret.search(p.read_bytes())];assert not flagged,flagged
put(R/'FIRST_CHECKPOINT_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files':len(files),'bytes':sum(p.stat().st_size for p in files),'scope':'only R008; old protected files excluded'}))
