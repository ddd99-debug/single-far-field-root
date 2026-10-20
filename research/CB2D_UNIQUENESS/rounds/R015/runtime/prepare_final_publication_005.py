from pathlib import Path
import json,hashlib,datetime
root=Path(__file__).resolve().parents[1];repo=root.parents[3];tag='FINAL_MATH_005'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
selected=[];local=[]
for stage in ['MAIN_004','R_005']:
 folder=root/'results/frozen'/stage;assert (folder/'FROZEN_MANIFEST.json').is_file()
 for p in folder.rglob('*'):
  if not p.is_file():continue
  if 'sources' in p.relative_to(folder).parts or p.suffix.lower()=='.pdf':
   local.append({'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'reason':'Third-party material locally retained; not republished.'})
  else:selected.append(p)
names=['REPORT.md','PROOF_INVENTORY.md','PROOF_INVENTORY.json','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md','INPUT_BINDING.json','results/MATHEMATICAL_DISPOSITION_005.json','runtime/COORDINATOR_READ_ADDENDUM_008.json','runtime/NATIVE_SESSION_READBACK_004.json','runtime/FINAL_NATIVE_OBSERVATIONS_005.json','runtime/ENVIRONMENT_READONLY.json','runtime/HEALTH_COMPLETION_001.json','runtime/ACTIVATION_BINDING.json','runtime/ENTRY_BINDING_CHECK.json','runtime/ORIGINAL_PROJECT_BINDING_READ.json','runtime/RUN_CLOCK.json','runtime/GOAL_ACTIVATION_READBACK.json','runtime/GOAL_TOOL_ACTIVE_READBACK.json','runtime/GOAL_TOOL_CONTINUATION_READBACK_003.json','runtime/NATIVE_CONTEXT_MANIFEST.json','runtime/FIXED_TASK_VERIFICATION.json','runtime/FIXED_HISTORY_MANIFEST.json','runtime/COORDINATOR_NONFATAL_EVENTS_001.json','runtime/finalize_mathematics_005.py','runtime/record_final_reads_008.py','runtime/final_native_evidence_005.py','runtime/prepare_final_publication_005.py','runtime/request_early_close_006.py','runtime/production_watchdog.py','runtime/control_rpc.py','runtime/publication.py','runtime/run_native.py','delivery/FINAL_MATH_005_FROZEN_AND_PROMPT_AUDIT.json','delivery/THIRD_MATH_004_PUBLICATION.json','delivery/THIRD_MATH_004_REMOTE_READBACK.json','delivery/THIRD_MATH_004_ISOLATION.json','delivery/THIRD_MATH_004_FROZEN_AND_PROMPT_AUDIT.json']
for name in names:
 p=root/name;assert p.is_file(),name;selected.append(p)
selected.extend((root/'input/prompts').glob('*.md'))
selected.extend((root/'runtime').glob('COORDINATOR_READ_ADDENDUM_*.json'))
for folder in sorted((root/'runtime/dispatches').iterdir()):
 if not (folder/'DISPATCH.json').is_file():continue
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PROCESS.json','COMPLETION.json','FINAL.md','INTERRUPTION_REQUEST.json','INTERRUPTION.json']:
  p=folder/name
  if p.is_file():selected.append(p)
 for name in ['events.jsonl','PUBLIC_TOOL_CALLS_AUDIT.json','PUBLIC_EVENTS.jsonl','stderr.log']:
  p=folder/name
  if p.is_file():local.append({'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'reason':'Complete local execution evidence retained; no private reasoning or bulk third-party tool text republished.'})
boundary=root/'delivery'/f'{tag}_EVIDENCE_BOUNDARY.json';assert not boundary.exists()
boundary.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'Mathematics frozen; actual subsequent Goal pause requires separate control evidence','scope':'Exact final author and targeted participating review records; no complete U/B/general branch or certified near-root','local_retention':local,'public_paths':[p.relative_to(root).as_posix() for p in selected],'artifact_count_is_not_proof_progress':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');selected.append(boundary)
target=root/'runtime'/f'{tag}_SELECTION.json';assert not target.exists()
target.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted({p.relative_to(repo).as_posix() for p in selected})},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'tag':tag,'selected':len(set(selected)),'local_retention_entries':len(local)}))
