from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1]
W1=A.parents[2]/'RETHLAS_CB_W1_RECOVERY_20261024/activations/20261024T053315Z'
OLD=A.parents[2]/'RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def get(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(n,v):(A/'reading'/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
prior=get(W1/'reading/READING_STATUS.json')
initial=get(OLD/'reading/UNIQUE_CONTENT_INITIAL.json'); index={x['sha256']:x for x in initial}
base_delta=get(W1/'reading/REMAINING_CURSOR_DELTA.json')
new=[]
for role in ['history_001','history_002']:
 assert get(A/'runtime'/role/'RETURN.json')['turn']['status']=='completed'
 p=A/'native'/role/'results/staged_002/READ_RECEIPTS.jsonl'
 rs=[json.loads(l)for l in p.read_text(encoding='utf-8-sig').splitlines()if l.strip()]
 full=[r for r in rs if r.get('receipt_type')=='PERSONAL_FULL_SOURCE_READ' or r.get('record_type')=='personal_full_source']
 assert len(full)==1 and full[0]['eof'] is True
 r=full[0];h=r['sha256'];assert h in index and h not in base_delta['remove_fully_read_unique_ids']
 source=A/'native'/role/r.get('staged_path',r.get('source_local_workspace_relative','input/public_corpus/'+h+'.md'))
 if not source.exists():source=A/'native'/role/'input/public_corpus'/str(h+'.md')
 assert sha(source.read_bytes())==h
 new.append({'role':role,'thread_id':get(A/'runtime'/role/'THREAD_START.json')['thread_id'],'sha256':h,'bytes':len(source.read_bytes()),'logical_alias_count':len(index[h]['logical_paths']),'receipt_path':str(p.relative_to(A)).replace('\\','/'),'receipt_file_sha256':sha(p.read_bytes()),'actual_full_read_receipt':r,'evidence_level':'READING_AND_SCOPE_CLASSIFICATION_ONLY_NOT_NEW_ACCEPTANCE'})
assert len({r['sha256']for r in new})==2
save('NEW_UNIQUE_FULL_READ_RECEIPTS.json',new)
newbytes=sum(r['bytes']for r in new);aliases=sum(r['logical_alias_count']for r in new)
save('READING_STATUS.json',{'at':now(),'HISTORY_READ_COVERAGE':'IN_PROGRESS','prior_full_unique':33,'new_full_unique':2,'total_full_unique':35,'prior_full_bytes':prior['total_full_read_unique_bytes'],'new_unique_bytes':newbytes,'total_full_bytes':prior['total_full_read_unique_bytes']+newbytes,'full_logical_aliases':prior['full_read_logical_aliases']+aliases,'all_content_unique_count':22339,'remaining_unread_partial_unclassified_unique':22304,'mathematical_total':'UNKNOWN','knowledge_percentage':'NOT_DEFINED','prior_23_receipts_and_W1_10_preserved':True,'all_archive_complete':False,'root_personal_read_not_inferred_from_reader_receipts':True})
save('REMAINING_CURSOR_DELTA.json',{'at':now(),'inherited_math_commit':'0d22f1192ab2bcc851446658ff98190d6d279c97','inherited_delta_path':'research/RETHLAS_CB_W1_RECOVERY_20261024/activations/20261024T053315Z/publication/archives/mathematics_001/files/reading/REMAINING_CURSOR_DELTA.json','inherited_delta_sha256':sha((W1/'reading/REMAINING_CURSOR_DELTA.json').read_bytes()),'remove_additional_fully_read_sha256':[r['sha256']for r in new],'remaining_unique_all_content':22304,'reconstruction':'Apply inherited immutable delta first, then remove only these two exact byte identities. All other unread/partial/unclassified objects and original source versions remain.','no_all_history_completion':True})
oldpartial=get(W1/'reading/PARTIAL_READ_CURSORS.json'); ids={r['sha256']for r in new}
save('PARTIAL_READ_CURSORS.json',{'preserved':[r for r in oldpartial if r.get('sha256')not in ids],'superseded_by_current_full_receipts':[r for r in oldpartial if r.get('sha256')in ids],'supersession_is_global_ledger_not_retroactive_personal_read':True})
(A/'reading/READING_DELTA.md').write_text('''# Independent historical reading delta

The inherited 23 full receipts and W1 ten new byte identities remain intact. W2 adds two personally read complete original sources: 9c6765dbbdd8695f (2491 lines) and edce6d1507222d53 (1796 lines). Each reader supplied bounded untruncated chunk attestations, physical EOF and a scope summary; hash delivery alone is not credited as reading.

9c supplies fixed-geometry whole-exterior weak inversion and local uniform C6/H4 conormal estimates. Its constants depend on the actual geometry, separation and atlas; it is not a uniform control-price theorem. Its embedded C054 audit remains about its own exact statement.

edce retains full original-wall sources and uncontrolled complete-wall current terms. Its desired independent lower estimate is conditional, not a new uniqueness proof. Its review status is not inferred from phrases naming accepted predecessors.

These two readings do not accept W2 and are not a global novelty audit. The ledger now records 35 full unique byte objects; 22304 remain unread, partial or unclassified. The total number of mathematical proofs remains unknown. The exact inherited cursor plus the two removals is the recovery interface; no whole-corpus restart is required.
''',encoding='utf8')
c=get(A/'RUN_CONTRACT.json');c.update(history_batches_started=2,history_batches_completed=2,review_jobs_started=1,status='ACTIVE_INDEPENDENT_PUBLIC_REVIEW');(A/'RUN_CONTRACT.json').write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n')
registry={'at':now(),'owner_activation':c['activation_id'],'root':'ACTIVE_COORDINATOR','roles':[],'max_roles':3,'max_native_review_inflight':1}
for role in ['author_001','history_001','history_002','review_001']:
 r=A/'runtime'/role;t=get(r/'THREAD_START.json');ret=get(r/'RETURN.json')if(r/'RETURN.json').exists()else None
 registry['roles'].append({'role':role,'thread_id':t['thread_id'],'state':ret['turn']['status']if ret else'IN_FLIGHT','model_requested':t['model'],'reasoning_effort':t['reasoningEffort'],'backend_attestation':t['backend_response_attestation']})
(A/'runtime/ROLE_REGISTRY.json').write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
with(A/'runtime/PREMODEL_SETUP_CORRECTIONS.md').open('a',encoding='utf8')as f:f.write('\nThe first review freeze check used the packet root for author CHECKSUMS, whose names are relative to the author workspace. It raised FileNotFoundError before any review dispatch. Corrected only the check base, verified every original hash and the identical packet copies; no author bytes changed.\n')
print(json.dumps({'new_unique':2,'newbytes':newbytes,'new_aliases':aliases,'total_unique':35,'remaining':22304}))
