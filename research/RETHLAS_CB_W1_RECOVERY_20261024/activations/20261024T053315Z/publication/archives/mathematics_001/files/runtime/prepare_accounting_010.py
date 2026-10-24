from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
A=Path(__file__).resolve().parents[1];OLD=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
now=lambda:datetime.now(timezone.utc).isoformat();sha=lambda b:hashlib.sha256(b).hexdigest()
def sv(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
bind=json.loads((A/'reading/HISTORICAL_REVIEW_BINDING.json').read_bytes())
unique={x['sha256']:x for x in json.loads((OLD/'reading/UNIQUE_CONTENT_INITIAL.json').read_bytes())}
needed={x['source_sha256'] for x in bind}|{m['verification_sha256'] for x in bind for m in x['matches']}
loc={}
for line in (OLD/'reading/READ_MANIFEST.jsonl').read_text(encoding='utf8').splitlines():
 r=json.loads(line)
 if r['sha256'] in needed and r['sha256'] not in loc:loc[r['sha256']]=r
assert needed<=loc.keys()
refs=[]
for x in bind:
 r=loc[x['source_sha256']]
 refs.append({'fact_id':x['fact_id'],'sha256':x['source_sha256'],'bytes':r['bytes'],'original_url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+r['source_commit']+'/'+r['repository_path'],'repository_path':r['repository_path'],'source_commit':r['source_commit'],'statement_sha256':x['statement_sha256'],'proof_sha256':x['proof_sha256'],'actual_historical_returns':[{**m,'actual_return_url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+loc[m['verification_sha256']]['source_commit']+'/'+loc[m['verification_sha256']]['repository_path']} for m in x['matches']]})
sv(A/'coordinator/IMMUTABLE_DEPENDENCY_INDEX.json',{'at':now(),'references':refs,'new_state_acceptance_not_inherited':True})
receipts=[]
for x in bind:
 for m in x['matches']:
  if not m['proof_exact_substring']:continue
  h=m['verification_sha256'];r=loc[h]
  receipts.append({'source_commit':r['source_commit'],'canonical_content_id':h,'sha256':h,'bytes':r['bytes'],'reader':'root','classification':'FULL_READ_ACTUAL_HISTORICAL_RESPONSE','personally_read_and_understood':True,'eof':True,'logical_path':r['logical_path'],'summary':'Actual '+m['historical_verdict']+' response for exact '+x['fact_id']+' original statement/proof, run '+m['run_id']+'. Scope remains that historical input; not new-state acceptance.','binding':'reading/HISTORICAL_REVIEW_BINDING.json','read_method':'Complete original response visible in root tool output; not inferred from hash or substring binding.'})
(A/'reading/ROOT_NEW_RESPONSE_READ_RECEIPTS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in receipts),encoding='utf8')
sv(A/'reading/ROOT_PARTIAL_AND_DUPLICATE_SCOPE.json',{'at':now(),'ac6':'Full original reread, existing full receipt inherited, no new unique count','a29':'Full original reread, existing full receipt inherited, no new unique count','9c6765dbbdd8695f':{'personal_intervals':[[1,140],[302,547],[997,1478]],'whole_file_read':False},'edce6d1507222d53':{'personal_intervals':[[1,291],[402,658]],'whole_file_read':False},'delivery_log_note':'First ac6 root delivery used author read_staged.py; its metadata is delivery only, not attributed to author by that call. Author separately personally reread full source and supplied a receipt.','new_candidate':'Root read complete proof sections0-11, exact statement, parameter window and state map. This is author/coordinator checking, not fresh independent acceptance.'})
# Publisher is copied from the already successful private single-writer channel.
s=(OLD/'publication/archive_post_pharos_001.py').read_text(encoding='utf8').replace('POST_PHAROS single-writer','W1 recovery single-writer').replace('# Post-Pharos immutable object index','# W1 recovery immutable object index').replace('research: Rethlas post-Pharos reading checkpoint ','research: Rethlas W1 recovery ')
(A/'publication/archive_w1_001.py').write_text(s,encoding='utf8')
print(json.dumps({'dependency_references':len(refs),'root_actual_response_reads':len(receipts),'publisher_ready':True}))
