"""Publish completed final R014 mathematics only after original-main adjudication."""
from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
TAG='FINAL_MATH_006'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/(TAG+'_SELECTION.json')).exists()
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO).decode().strip()
selected=[];dedup=[];public_audits=[]
for stage in ['MAIN_005','P_005','P_006','MAIN_006']:
 src=R/'dispatches'/stage;dst=ROOT/'evidence/final_math'/stage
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
     removed.append({'item_id':it.get('id'),'field':key,'bytes':len(b),'sha256':sha(b),'reason':'Full third-party return retained locally; published request and exact hash.'})
     it[key]='[Third-party return retained locally and hashed; omitted from this publication.]'
  events.append(e)
 b=('\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in events)+'\n').encode()
 (dst/'PUBLIC_EVENTS.jsonl').write_bytes(b)
 put(dst/'EXPORT_SCOPE.json',{'at_utc':now(),'local_original_sha256':sha((src/'PUBLIC_EVENTS.jsonl').read_bytes()),'published_sha256':sha(b),'source_returns_omitted':removed,'private_reasoning_exported':False})
 selected.extend(p for p in dst.iterdir() if p.is_file())
 selected.append(ROOT/'input/prompts'/f'{stage}.md')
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
   if x.returncode==0 and x.stdout==p.read_bytes():
    found={'path':oldpath,'fixed_commit':head};break
   if old in selected:
    found={'path':oldpath,'fixed_commit':'THIS_PUBLICATION_EXACT_SELECTED_BYTES'};break
  if found:dedup.append({'omitted_duplicate':p.relative_to(REPO).as_posix(),'canonical_unchanged_path':found['path'],'sha256':sha(p.read_bytes()),'fixed_commit':found['fixed_commit']})
  else:selected.append(p)
for p in sorted((R/'dispatches').glob('*/PUBLIC_TOOL_CALLS_AUDIT.json')):
 j=json.loads(p.read_text(encoding='utf-8'))
 public_audits.append({'stage':p.parent.name,'local_path':str(p),'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size,'calls':len(j['calls']),'outputs':len(j['outputs']),'scope':j['scope'],'private_reasoning_exported':False,'full_return_archive_local':True})
put(ROOT/'delivery'/f'{TAG}_DEDUPLICATED_FREEZE_FILES.json',{'at_utc':now(),'local_frozen_packages_complete':True,'canonical_bytes_checked':True,'files':dedup})
put(ROOT/'delivery'/f'{TAG}_PUBLIC_CALL_ARCHIVE_INDEX.json',{'at_utc':now(),'records':public_audits,'note':'Full public request/output envelopes remain local. Public stage events, prompts, completed proofs and exact receipts are published. No hidden reasoning is read or exported.'})
selected.extend([ROOT/'delivery'/f'{TAG}_DEDUPLICATED_FREEZE_FILES.json',ROOT/'delivery'/f'{TAG}_PUBLIC_CALL_ARCHIVE_INDEX.json'])
for name in ['REPORT.md','RESULT.md','STATUS_TABLE.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md','MAIN_SYNTHESIS.md','NONLEAD_CHALLENGE.md']:
 selected.append(ROOT/name)
for name in ['record_final_reads.py','COORDINATOR_FINAL_READ_RECEIPT.json','prepare_final_math_publication.py','write_final_math_packet.py','launch_main006.py','MAIN006_VISIBLE_PROMPT_AND_DELIVERY.json','MAIN006_LAUNCH.json','P005_EXECUTION_FAILURE_OBSERVATION.json']:
 selected.append(R/name)
for pattern in ['launch_p006.py','P006_*.json']:
 selected.extend(p for p in R.glob(pattern) if p.is_file())
for p in (ROOT/'delivery').glob('*FROZEN_AND_PROMPT_AUDIT.json'):
 selected.append(p)
for name in ['MATH_FULL_RANGE_005_PUBLICATION.json','MATH_FULL_RANGE_005_REMOTE_READBACK.json','MATH_FULL_RANGE_005_CONTENT_MANIFEST.json','MATH_FULL_RANGE_005_ISOLATION.json']:
 selected.append(ROOT/'delivery'/name)
assert all(p.is_file() for p in selected),[str(p) for p in selected if not p.is_file()]
put(R/(TAG+'_SELECTION.json'),{'at_utc':now(),'paths':sorted(set(p.relative_to(REPO).as_posix() for p in selected)),'scope':'Completed MAIN005/P005/P006/MAIN006 and final mathematical disposition. Goal control closure is separate and not claimed by this mathematics commit.'})
print(json.dumps({'tag':TAG,'selected':len(set(selected)),'deduplicated':len(dedup)}))
