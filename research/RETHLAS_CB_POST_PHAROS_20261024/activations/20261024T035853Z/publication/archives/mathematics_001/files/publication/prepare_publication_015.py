from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,collections,re
A=Path(__file__).resolve().parents[1];P=A/'publication';R=A/'reading';P.mkdir(exist_ok=True)
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
old=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_158/activations/20261021T081909Z/publication/archive_c158_001.py')
s=old.read_text(encoding='utf8')
s=s.replace('C158 single-writer','POST_PHAROS single-writer').replace("A=lp(Path(__file__).resolve().parents[1]);RELAY=A.parents[2];REPO=RELAY.parents[3]","A=lp(Path(__file__).resolve().parents[1]);REPO=lp(Path('G:/RH_A01_20260908_001/publication'));RELAY=REPO/'research/SPRINT-10D-20260905/A01/independent_relay_001'")
s=s.replace('# C158 immutable object index','# Post-Pharos immutable object index').replace('research: C158 private immutable ','research: Rethlas post-Pharos reading checkpoint ')
s=s.replace("assert result['local_before']==result['local_after'],'Local checkout changed externally; investigate without reset'","assert result['local_before']==result['local_after'],'Local checkout changed externally; investigate without reset'\n  assert result['main_before']==result['main_after'] and result['pr91_before']==result['pr91_after'],'Protected remote refs changed; no reset'\n  assert result['local_after']==load(A/'runtime/START_GUARD.json')['local'],'Local original branch/index differs from start'\n  result['source_corpus_commit']=K['source_commit']")
# Explicit resume-safe publication journal. Mutation outcomes are saved before ref update.
s=s.replace("commit=ch.api('git/commits/'+parent);entries=[]","commit=ch.api('git/commits/'+parent);entries=[]\n  save(dest/'WRITE_INTENT.json',{'at':now(),'parent':parent,'branch':BRANCH,'owned_ref_before':own['object']['sha'] if own else None,'status':'BLOBS_THEN_SINGLE_OWN_REF'})")
s=s.replace("current=remote_ref(BRANCH);assert", "save(dest/'CREATED_COMMIT.json',{'commit':made['sha'],'tree':tree['sha'],'parent':parent,'at':now()})\n  current=remote_ref(BRANCH);assert")
(P/'archive_post_pharos_001.py').write_text(s,encoding='utf8')
save(P/'ADAPTER_PROVENANCE.json',{'existing_adapter_path':str(old),'source_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'new_path':'publication/archive_post_pharos_001.py','new_sha256':hashlib.sha256((P/'archive_post_pharos_001.py').read_bytes()).hexdigest(),'uses_existing_private_git_data_channel':True,'new_permissions_or_credentials':False,'checkout_mutations':False})
idx=json.loads((R/'NATIVE_RETURN_STATUS_INDEX.json').read_text(encoding='utf8'));wrong=[v for v in idx['entries']if v['verdict']=='wrong']
lines=['# Rejected and unfinished source map — partial semantic coverage','','This is not an exhaustive semantic review. All twelve distinct historical wrong returns are indexed below; only the marked return has actually been read. Their rejected proofs and all repair chains remain separately tracked in READ_MANIFEST. A later correct does not erase an earlier wrong.','','| Dimension | Native run | Original return path | Source SHA-256 | Current reading |','|---|---|---|---|---|']
for v in wrong:lines.append('| '+str(v['dimension'])+' | `'+v['run_id']+'` | `'+v['path']+'` | `'+v['sha256']+'` | '+('FULL_RETURN_READ; proof/repair chain incomplete'if v['return_full_read']else'INDEX_ONLY, UNREAD')+' |')
lines+=['','## Actually understood rejection','','20261023T151813Z_bfaee639994b: uniform C1 transport was not proved after the required arclength reparametrization. A longitudinal O(1) mismatch cut off across width O(h) creates O(1/h) derivative cost. Fixed-positive-h realizability is not a uniform estimate. Proposed repair is advice only. See the coordinator summary for the exact distinction.','','## Unfinished frontier','','The fully read final CONTROL record identifies later R39, R7, deep R9/R10/N64 author candidates. This activation has NOT fully read those proofs or their complete repair chains. Their state remains AUTHOR/UNREVIEWED or UNKNOWN as appropriate to the unread actual return; no final negative conclusion is inferred. The exact full remainder contains every byte-distinct version and alias.','','## Mechanism classification remains incomplete','','Eleven wrong-return bodies and most rejected/repair manuscripts have not been read, so their error mechanisms are NOT filled from filenames or guesses. Likewise, file names containing accepted do not by themselves bind a verdict. Current maps preserve raw paths/hashes and unknown scope.','','Initial current-reader workspace denials are execution failures, not any of the twelve historical mathematical wrongs. The current native proof verifier was never invoked.']
(R/'REJECTED_AND_UNFINISHED_MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
save(A/'STATE_DELTA.json',{'activation_id':'RETHLAS_CB_POST_PHAROS_20261024_20261024T035853Z','mathematical_status':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE','new_proved_claims':[],'new_physical_states':[],'new_review_verdicts':[],'old_evidence_modified':False,'general_CB':'UNRESOLVED','read_gate':False,'W1_W2_W3':'NOT_STARTED','old_goals_modified':False,'Pharos_started':False,'next_batch_started':False})
save(A/'TASK_RESULT_MAP.json',{'task_commit':'1e4e3959d4527488662066720307f1cd3958b321','items':[{'task':'Verify fixed inputs and public restored corpus','status':'DONE_BYTE_IDENTITY_ONLY','evidence':['input/INPUT_VERIFICATION.json','reading/RESTORE_VERIFICATION_001.json']},{'task':'Full semantic reading','status':'INCOMPLETE','evidence':['reading/FULL_READ_COMPLETION.md','reading/READ_MANIFEST.jsonl','reading/READ_RECEIPTS.jsonl']},{'task':'W1 actual threshold','status':'NOT_STARTED_GATE_UNMET','evidence':['math/ACTUAL_STATE.json']},{'task':'W2 physical phase realization','status':'NOT_STARTED_GATE_UNMET'},{'task':'W3 joint window','status':'NOT_STARTED_GATE_UNMET'},{'task':'New independent native review','status':'NOT_DISPATCHED_NO_NEW_PROOF'},{'task':'Private mathematical archive and separate receipt','status':'PENDING_PUBLICATION_AT_FREEZE','evidence':['publication/archives/ mathematical commit then independent terminal receipt']}]})
# Copy original dispatch texts into a compact authoritative lineage directory.
L=A/'lineage';L.mkdir(exist_ok=True);lineage=[]
for role in ['reader_A','reader_B']:
 for n in ['ACTUAL_DISPATCH.md','ACTUAL_DISPATCH_STAGED_002.md']:
  p=A/'native'/role/'input'/n
  if p.exists():
   target=L/(role+'_'+n);target.write_bytes(p.read_bytes());lineage.append({'role':role,'original_path':p.relative_to(A).as_posix(),'saved_path':target.relative_to(A).as_posix(),'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'kind':'ACTUAL_AUTHOR_VISIBLE_DISPATCH'})
save(L/'PROMPT_RESULT_MAP.json',{'at':now(),'entries':lineage,'results':'Each actual dispatch is bound by runtime/<role>[/staged_002]/ACTUAL_DISPATCH.json, THREAD_START, TURN_START, RETURN and CLOSE','hidden_system_or_private_reasoning_exported':False})
files=[]
def add(p,logical=None):
 if p.is_file():files.append({'source':p.relative_to(A).as_posix(),'logical':logical or p.relative_to(A).as_posix()})
for p in A.glob('*'):
 if p.is_file():add(p)
for folder in ['input','reading','runtime','math','lineage']:
 for p in(A/folder).rglob('*'):
  if not p.is_file()or'__pycache__'in p.parts:continue
  if folder=='reading'and p.name in ['READ_MANIFEST_INITIAL.jsonl','QUEUE_coordinator.json','QUEUE_reader_A.json','QUEUE_reader_B.json','UNIQUE_CONTENT_INITIAL.json']:continue
  add(p)
for role in ['reader_A','reader_B']:
 w=A/'native'/role
 for name in ['STAGED_INPUT_BINDING.json','QUEUE.json']:
  add(w/'input'/name)
 for p in(w/'results').rglob('*'):
  if not p.is_file()or'__pycache__'in p.parts:continue
  # Per-reader repeated complete manifest/backlog is superseded for delivery by
  # the single aggregate exact ledger, while original local bytes remain intact.
  if p.name in ['READ_MANIFEST.jsonl','REMAINING_QUEUE.json','CLASSIFICATION_PARTIAL_LEDGER.jsonl']:continue
  add(p)
 for name in ['read_staged.py']:
  add(w/name)
for p in [P/'prepare_publication_015.py',P/'archive_post_pharos_001.py',P/'ADAPTER_PROVENANCE.json',P/'PREFLIGHT_ROUTING_ERROR.json',P/'PRIVATE_PREFLIGHT.json']:add(p)
assert len({x['logical']for x in files})==len(files)
save(P/'PUBLISH_SELECTION.json',{'mathematical_status':'CHECKPOINT / READ_INCOMPLETE','verdict':'CHECKPOINT','files':files,'unchanged_large_public_corpus_not_recopied':True,'source_commit':'4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f'})
print(json.dumps({'selected_paths':len(files),'total_bytes':sum((A/x['source']).stat().st_size for x in files),'largest':sorted([{'path':x['logical'],'bytes':(A/x['source']).stat().st_size}for x in files],key=lambda x:-x['bytes'])[:8],'wrong_returns_indexed':len(wrong),'dispatch_originals':len(lineage)}))
