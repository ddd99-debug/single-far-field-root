from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
tag='MATH_ACTUAL_RHS_004';assert not (R/(tag+'_SELECTION.json')).exists()
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO).decode().strip()
selected=[];dedup=[]
for stage in ['MAIN_003','P_003','C_003','R_004']:
 src=R/'dispatches'/stage;dst=ROOT/'evidence/fourth_math'/stage
 assert json.loads((src/'COMPLETION.json').read_text())['exit_code']==0
 assert json.loads((src/'VISIBLE_DISPATCH_AUDIT.json').read_text())['exact_bytes_equal']
 dst.mkdir(parents=True)
 for name in ['ACTUAL_VISIBLE_PROMPT.md','COMPLETION.json','DISPATCH.json','FINAL.md','PROCESS.json','PROMPT_MANIFEST.json','PUBLIC_OBSERVATION.json','VISIBLE_DISPATCH_AUDIT.json','stderr.log']:
  (dst/name).write_bytes((src/name).read_bytes())
 events=[];removed=[]
 for line in (src/'PUBLIC_EVENTS.jsonl').read_text(encoding='utf-8').splitlines():
  e=json.loads(line);it=e.get('item',{});cmd=it.get('command','')
  external=it.get('type')=='web_search' or (it.get('type')=='command_execution' and any(s in cmd.lower() for s in ['input/external','input\\external','dlmf.nist.gov','invoke-webrequest','curl ']))
  if external:
   for key in ['aggregated_output','stdout','stderr','output','results']:
    if key in it:
     b=json.dumps(it[key],ensure_ascii=False).encode()
     removed.append({'item_id':it.get('id'),'field':key,'bytes':len(b),'sha256':sha(b),'reason':'Full third-party return retained locally; publication keeps request and hash.'})
     it[key]='[Third-party return retained locally and hashed; omitted from this publication.]'
  events.append(e)
 b=('\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in events)+'\n').encode()
 (dst/'PUBLIC_EVENTS.jsonl').write_bytes(b)
 put(dst/'EXPORT_SCOPE.json',{'at_utc':now(),'local_original_sha256':sha((src/'PUBLIC_EVENTS.jsonl').read_bytes()),'published_sha256':sha(b),'source_returns_omitted':removed,'private_reasoning_exported':False})
 selected.extend(p for p in dst.iterdir() if p.is_file())
 role=stage.split('_')[0]
 for p in (ROOT/'results/frozen'/stage).rglob('*'):
  if not p.is_file():continue
  rel=p.relative_to(ROOT/'results/frozen'/stage);found=None
  for oldstage in sorted((ROOT/'results/frozen').glob(role+'_00*')):
   if oldstage.name>=stage:continue
   old=oldstage/rel
   if not old.is_file() or old.read_bytes()!=p.read_bytes():continue
   oldpath=old.relative_to(REPO).as_posix()
   x=subprocess.run(['git','show',head+':'+oldpath],cwd=REPO,capture_output=True)
   if x.returncode==0 and x.stdout==p.read_bytes():found=oldpath;break
  if found:dedup.append({'omitted_duplicate':p.relative_to(REPO).as_posix(),'canonical_unchanged_path':found,'sha256':sha(p.read_bytes()),'fixed_commit':head})
  else:selected.append(p)
put(ROOT/'delivery'/f'{tag}_DEDUPLICATED_FREEZE_FILES.json',{'at_utc':now(),'local_frozen_packages_complete':True,'canonical_git_bytes_checked':True,'files':dedup})
selected.append(ROOT/'delivery'/f'{tag}_DEDUPLICATED_FREEZE_FILES.json')
for name in ['CONFLUENCE_004.md','COORDINATOR_SYMBOL_SCOPE_ERRATUM_014.md']:
 selected.append(ROOT/'results'/name)
for p in (ROOT/'results/coordinator_c003_replay_013').iterdir():
 if p.name not in {'interval_certificate_003.cjs','dual_exact_003.json','interval_certificate_003.json'}:selected.append(p)
put(ROOT/'delivery'/f'{tag}_REPLAY_DEDUPLICATION.json',{'at_utc':now(),'files':[{'local_replay_path':'results/coordinator_c003_replay_013/'+n,'canonical_path':'results/frozen/C_003/'+n,'sha256':sha((ROOT/'results/frozen/C_003'/n).read_bytes()),'local_bytes_equal':(ROOT/'results/coordinator_c003_replay_013'/n).read_bytes()==(ROOT/'results/frozen/C_003'/n).read_bytes()} for n in ['interval_certificate_003.cjs','dual_exact_003.json','interval_certificate_003.json']]})
selected.append(ROOT/'delivery'/f'{tag}_REPLAY_DEDUPLICATION.json')
for name in ['replay_c003_certificate_013.py','launch_fourth_attack.py','launch_p004.py','launch_r005.py','prepare_fourth_math_publication.py','COORDINATOR_MAIN003_P003_READ_RECEIPT.json','COORDINATOR_C003_READ_RECEIPT.json','COORDINATOR_R004_READ_RECEIPT.json','FOURTH_ATTACK_INPUT_DELIVERY.json','FOURTH_ATTACK_VISIBLE_PROMPTS.json','FOURTH_ATTACK_LAUNCH.json','P004_VISIBLE_PROMPT_AND_DELIVERY.json','P004_LAUNCH.json','R005_VISIBLE_PROMPT_AND_DELIVERY.json','R005_LAUNCH.json']:
 selected.append(R/name)
for stage in ['MAIN_004','C_004','P_004','R_005']:
 selected.append(ROOT/'input/prompts'/f'{stage}.md')
 src=R/'dispatches'/stage;dst=ROOT/'evidence/fourth_dispatch'/stage
 assert json.loads((src/'VISIBLE_DISPATCH_AUDIT.json').read_text())['exact_bytes_equal']
 dst.mkdir(parents=True)
 for name in ['ACTUAL_VISIBLE_PROMPT.md','DISPATCH.json','PROCESS.json','PROMPT_MANIFEST.json','VISIBLE_DISPATCH_AUDIT.json']:
  (dst/name).write_bytes((src/name).read_bytes())
 selected.extend(p for p in dst.iterdir() if p.is_file())
selected.append(ROOT/'input/prompts/MAIN_004_PRE_DISPATCH_DRAFT_001.md')
for name in ['MATH_SOURCE_SYMBOL_003_PUBLICATION.json','MATH_SOURCE_SYMBOL_003_REMOTE_READBACK.json','MATH_SOURCE_SYMBOL_003_CONTENT_MANIFEST.json','MATH_SOURCE_SYMBOL_003_ISOLATION.json']:
 selected.append(ROOT/'delivery'/name)
assert all(p.is_file() for p in selected)
put(R/(tag+'_SELECTION.json'),{'at_utc':now(),'paths':sorted(set(p.relative_to(REPO).as_posix() for p in selected)),'scope':'Completed MAIN003/P003/C003/R004 and coordinator arithmetic replay. MAIN004/C004/P004/R005 remain in flight.'})
print(json.dumps({'tag':tag,'selected':len(set(selected)),'deduplicated':len(dedup)}))
