"""Freeze authentic current/historical prompt files and bind actual payload text.
Never reconstruct an absent prompt from a result; never read private transcripts.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]; L=A/'prompt_lineage'
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T019'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
 assert not p.exists(),str(p)
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
actual=[]
received={1:'001_received_steering.txt',2:'011_received_root_steering002.txt',3:'014_received_root_steering003.txt',4:'018_received_root_steering004.txt'}
for i,n in received.items():
 f=L/'steering'/('root_%03d.md'%i); q=P/'prompt_lineage'/n
 b=f.read_bytes(); t=q.read_bytes(); assert b==t
 actual.append({'kind':'actual_received_root_steering','ordinal':i,'prebound_source':f.relative_to(A).as_posix(),'actual_received_native_source':q.relative_to(P).as_posix(),'sha256':sha(b),'bytes':len(b),'byte_equal':True})
for i in (5,6,7):
 f=L/'steering'/('root_%03d.md'%i); r=L/'steering'/('root_%03d_ACTUAL_RETURN.json'%i)
 data=json.loads(r.read_bytes()); arg=data['arguments']; b=arg['prompt'].encode('utf-8')
 exact=L/'steering'/('root_%03d_ACTUAL_PROMPT.txt'%i)
 if exact.exists():assert exact.read_bytes()==b
 else:exact.write_bytes(b)
 pre=f.read_bytes()
 assert pre==b or pre==b+bytes([10])
 actual.append({'kind':'actual_preserved_tool_argument','ordinal':i,'actual_prompt_source':exact.relative_to(A).as_posix(),'actual_receipt':r.relative_to(A).as_posix(),'receipt_sha256':sha(r.read_bytes()),'argument_sha256':sha(b),'argument_bytes':len(b),'prebound_file_sha256':sha(pre),'prebound_has_one_extra_terminal_LF':pre==b+bytes([10]),'actual_model_requested':arg['model'],'actual_effort_requested':arg['thinking'],'backend_identity':'UNKNOWN'})
# These files are actual dispatcher payloads, not full conversations.
for f in sorted((P/'prompt_lineage').glob('*payload.json')):
 d=json.loads(f.read_bytes()); msg=d.get('message')
 if not isinstance(msg,str):continue
 b=msg.encode('utf-8'); dest=L/'native_actual_payload_text'/(f.stem+'.exact_message.txt')
 assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
 actual.append({'kind':'preserved_native_payload_message','payload_native_source':f.relative_to(P).as_posix(),'payload_sha256':sha(f.read_bytes()),'message_archive':dest.relative_to(A).as_posix(),'message_sha256':sha(b),'message_bytes':len(b),'requested_model':d.get('model','INHERITED_PER_ROLE_BINDING'),'requested_effort':d.get('reasoning_effort','INHERITED_PER_ROLE_BINDING'),'backend_identity':'UNKNOWN','execution_status':'Draft 002/003/004 author payloads are NOT actual dispatch; use 006_actual payloads and actual dispatch receipts. Other requests require their individual actual-return bindings, no execution inferred from filename.'})
files=[]
for f in sorted(L.rglob('*')):
 if f.is_file():
  b=f.read_bytes();files.append({'path':f.relative_to(A).as_posix(),'bytes':len(b),'sha256':sha(b)})
note={'schema':'c114-authentic-prompt-lineage-final-v1','frozen_utc':datetime.now(timezone.utc).isoformat(),
 'baseline':'530ad1819a9bc56dcca462e87eecbfc4a9a47748','actual_original_goal_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',
 'current_source_files':files,'actual_text_bindings':actual,'historical_reconstruction':False,
 'historical_scope':'Actual readable C113 originals and selected recorded tool arguments/returns only; missing earlier prompts were not fabricated.',
 'external_protocol':'MISSING; explicit archiving provisions in USER_TASK implemented without fabricating the absent protocol.',
 'original_prompts_package':'MISSING; actual local/remote-matching C113 input preserved from real sources.',
 'root005_missing_scope_correction':'Earlier native LOCAL MISSING after compaction is preserved. Outer root actually retained the exact tool argument at dispatch; ROOT_SUPPLIED_005_ACTUAL_ORIGINAL.txt and its receipt supply the original, not a reconstructed prompt.',
 'hidden_system_developer_reasoning_live_memory_private_full_transcript_exported':False,
 'semantic_reads_not_implied_by_file_hashes':True,'request_model_identity_not_backend_execution_proof':True,
 'actual_execution_and_task_results':'Native TASK_TO_RESULT/role and actual return records plus ROOT_TASK_TO_RESULT.md; execution is never inferred solely from a prompt file.',
 'private_archive_does_not_promote_mathematics':True}
save(L/'LINEAGE_MANIFEST_FINAL.json',note)
print(json.dumps({'prompt_source_files':len(files),'actual_text_bindings':len(actual),'historical_fabrication':False,'root005_authentic_source_retained':True}))
