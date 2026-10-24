from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1];P=A/'coordinator/review_packet_001';R=A/'runtime'
now=lambda:datetime.now(timezone.utc).isoformat();sha=lambda b:hashlib.sha256(b).hexdigest()
def sv(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
req=json.loads((P/'SUBMISSION_BINDING.json').read_bytes());public=json.loads((P/'PUBLIC_FINAL_MESSAGE.md').read_text(encoding='utf8'));evidence=json.loads((P/'PUBLIC_RESPONSE_EVIDENCE.json').read_bytes())
assert public['verdict']=='correct' and evidence['turn']['status']=='completed'
for x in json.loads((P/'FILE_MANIFEST.json').read_bytes())['files']:
 b=Path(x['frozen_path']).read_bytes();assert len(b)==x['bytes'] and sha(b)==x['sha256']
actual=json.loads((R/'native_review001_launch002/ACTUAL_REQUEST.json').read_bytes());rid=actual['run_id'];np=A/'native/verification/results'/rid
assert not (np/'verification.json').exists()
sv(P/'PUBLIC_RESPONSE_BINDING.json',{'at':now(),'run_id':rid,'request_sha256':req['request_sha256'],'statement_sha256':req['statement_utf8_sha256'],'submitted_proof_sha256':req['proof_utf8_sha256'],'submitted_stdin_sha256':actual['stdin_utf8_sha256'],'saved_native_prompt_sha256':sha((np/'prompt.md').read_bytes()),'saved_prompt_raw_equals_stdin':(np/'prompt.md').read_bytes()==(P/'ACTUAL_SUBMITTED_NATIVE_PROMPT.md').read_bytes(),'saved_prompt_note':'Upstream Windows text writing may translate LF to CRLF; exact stdin is separately frozen.','public_final_sha256':sha((P/'PUBLIC_FINAL_MESSAGE.md').read_bytes()),'public_response_evidence_sha256':sha((P/'PUBLIC_RESPONSE_EVIDENCE.json').read_bytes()),'local_cli_log_sha256':sha((np/'log.md').read_bytes()),'local_cli_log_exported':False,'final_model_turn_status':'completed','mathematical_public_verdict':'correct','native_output_written':False,'native_registration':'BLOCKED_BY_APPROVAL_POLICY','manual_write_into_native_output_path':False,'private_transcript_exported':False})
sv(A/'math/ACCEPTANCE.json',{'at':now(),'overall':'CHECKPOINT','local_claims':['A actual new-joint optical occupancy','B same-state Y+ optical correction and normalized target','C same-state priced effective linear profiles'],'mathematical_review':'INDEPENDENT_NATIVE_PUBLIC_CORRECT','new_registered_native_acceptance':'NONE_REGISTRATION_BLOCKED','independent_native_run_id':rid,'critical_errors':public['verification_report']['critical_errors'],'gaps':public['verification_report']['gaps'],'complete_native_workflow':False,'raw_public_response':'coordinator/review_packet_001/PUBLIC_FINAL_MESSAGE.md','binding':'coordinator/review_packet_001/PUBLIC_RESPONSE_BINDING.json','native_error':'runtime/native_review001_launch002/TOOL_FAILURE.json','frozen_old_P':'UNPROVED_NOT_REFUTED','general_CB':'UNRESOLVED','T_QN':'UNRESOLVED','exact_counterexample':'NOT_PRODUCED','new_useful_physical_update':'NOT_PROVED','Horizon_Lean':'NOT_RUN','second_review_dispatched':False,'acceptance_not_created_by_archive':True})
sv(A/'lineage/TASK_RESULT_MAP.json',{'task_commit':'844cf22cb339ee5695d5f37b89a066a682870d58','items':[{'requirement':'Replace global reading gate while preserving 23 old receipts','result':'reading/INHERITED_LEDGER.json; reading/READING_STATUS.json','status':'DONE_WITH_HISTORY_IN_PROGRESS'},{'requirement':'Personally read ac6/a29 and exact carrying interfaces','result':'native/author_001/results/staged_002/READ_RECEIPTS.jsonl; coordinator/IMMUTABLE_DEPENDENCY_INDEX.json','status':'DONE_WITH_EXACT_SCOPES'},{'requirement':'Actual finite new joint state A/B/C','result':'native/author_001/results/W1/PROOF.md; PARAMETER_WINDOW.md; STATE_ID_MAP.md','status':'AUTHOR_PROOF_WITH_INDEPENDENT_PUBLIC_CORRECT'},{'requirement':'Independent native review of entire consumer','result':'coordinator/review_packet_001/PUBLIC_RESPONSE_BINDING.json','status':'MATHEMATICAL_REVIEW_DONE_NATIVE_PERSISTENCE_BLOCKED'},{'requirement':'Historical finite reading increments and cursor','result':'reading/NEW_UNIQUE_FULL_READ_RECEIPTS.jsonl; reading/REMAINING_CURSOR_DELTA.json','status':'DONE_IN_PROGRESS_HISTORY'},{'requirement':'Real usage and owned closure','result':'runtime/USAGE_REPORT.json; runtime/OWNED_CLOSEOUT_OBSERVATION.json','status':'DONE_NO_LIVE_NATIVE_ROLES'},{'requirement':'Protected old Goals','result':'runtime/PROTECTED_GOALS_READONLY.json','status':'READ_ONLY_PAUSED_UNCHANGED'},{'requirement':'Two-stage private publication/raw readback','result':'publication/snapshots','status':'PENDING_ACTUAL_PUBLICATION'}],'no_next_stage':True})
files=[]
def add(p,logical=None):
 assert p.is_file();rel=p.relative_to(A).as_posix();files.append({'source':rel,'logical':logical or rel})
def tree(rel,exclude=()):
 for p in sorted((A/rel).rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts and p.name not in exclude:add(p)
tree('input');tree('math');tree('lineage');tree('reading')
for n in ['RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','RUN_CONTRACT.json']:add(A/n)
for n in ['PERSONAL_DERIVATION.md','IMMUTABLE_DEPENDENCY_INDEX.json']:add(A/'coordinator'/n)
tree('coordinator/review_packet_001')
tree('native/author_001/results/W1',exclude=('blueprint.md',))
tree('native/author_001/results/staged_002')
for role in ['history_001','history_002']:
 tree('native/'+role+'/results/staged_002')
 add(A/'native'/role/'input/QUEUE.json')
for role in ['author_001','history_001','history_002']:
 for n in ['ACTUAL_DISPATCH.json','CAPABILITY_GATE.json','CLOSE.json','PROCESS_START.json','PUBLIC_MESSAGES.jsonl','THREAD_START.json','TURN_START.json','RETURN.json','TOKEN_USAGE.json','TOOL_COMPLETION_META.jsonl','TOOL_CONSENT.jsonl','TURN_EVENTS.jsonl']:
  p=R/role/n
  if p.exists():add(p)
for sub in ['native_review001','native_review001_launch002','verifier_gate']:
 tree('runtime/'+sub)
for p in sorted(R.glob('*')):
 if p.is_file() and p.suffix.lower() in ['.py','.json','.md','.txt','.stdout','.stderr']:add(p)
add(A/'publication/archive_w1_001.py')
# Exact old source bytes remain at immutable URLs. No private native transcript,
# hidden instructions, global config, unchanged 80 MB ledger or unrelated files.
by={x['logical']:x for x in files};assert len(by)==len(files)
sv(A/'publication/PUBLISH_SELECTION.json',{'mathematical_status':'CHECKPOINT; W1 A/B/C independent public correct; native registration blocked; history IN_PROGRESS','files':files,'no_private_cli_logs':True,'immutable_dependencies_referenced_not_reuploaded':True})
print(json.dumps({'selected_new_logical_objects':len(files),'bytes':sum((A/x['source']).stat().st_size for x in files),'mathematical_status':'CHECKPOINT_REGISTRATION_BLOCKED'}))
