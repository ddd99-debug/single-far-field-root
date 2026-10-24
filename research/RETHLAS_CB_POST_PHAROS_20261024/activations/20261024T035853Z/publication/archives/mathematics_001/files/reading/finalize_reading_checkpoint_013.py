from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,csv,re,collections
A=Path(__file__).resolve().parents[1];R=A/'reading';now=lambda:datetime.now(timezone.utc).isoformat()
REF='4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def rows(p):return [json.loads(l)for l in p.read_text(encoding='utf8').splitlines()if l]
U=json.loads((R/'UNIQUE_CONTENT_INITIAL.json').read_text(encoding='utf8'));by={u['sha256']:u for u in U}
receipts=[];reader_summary_reads=[]
for role in ['reader_A','reader_B']:
 w=A/'native'/role
 for v in rows(w/'results/staged_002/READ_RECEIPTS.jsonl'):
  h=v['sha256'];u=by[h];assert v['bytes']==u['bytes']
  summary=w/v['summary_path'];assert summary.is_file()and summary.stat().st_size>1000
  ints=sorted(v['coverage']['intervals']);end=0
  for l,r in ints:assert l<=end+1 and r>=l;end=max(end,r)
  assert ints[0][0]==1 and v['coverage']['complete']and v['coverage']['eof_reached']
  # The reader's per-delivery coverage is separately retained. This structural
  # validation is not itself a claim that source bytes were understood.
  v['summary_path']=summary.relative_to(A).as_posix();v['summary_sha256']=sha(summary.read_bytes())
  v['canonical_content_id']=h
  v['coverage']['batch_receipts']=['native/'+role+'/'+p for p in v['coverage'].get('batch_receipts',[])]
  v['coordinator_summary_read']={'at':now(),'complete':True,'basis':'Actual displayed full summaries in this coordinator turn; A 4c1 and 5fac reread after aggregate truncation.'}
  receipts.append(v);reader_summary_reads.append({'source_sha256':h,'summary_path':v['summary_path'],'summary_sha256':v['summary_sha256'],'coordinator_full_summary_read':True,'source_full_read_by':role})
delivery=rows(R/'ROOT_DELIVERY_INTERVALS.jsonl')
root_hashes=[p.stem for p in (R/'root_summaries').glob('*.md')]
for h in root_hashes:
 u=by[h];ds=[x for x in delivery if x['sha256']==h];assert ds
 ints=sorted({(x['start_line'],x['end_line'])for x in ds});end=0
 for l,r in ints:assert l<=end+1 and r>=l;end=max(end,r)
 assert ints[0][0]==1 and end==ds[-1]['lines']and any(x['eof']for x in ds)
 p=R/'root_summaries'/f'{h}.md'
 evidence=['CURRENT_DOCUMENT_READ_ONLY']
 if h.startswith('43eb7')or h.startswith('93b8a'):evidence+=['HISTORICAL_NATIVE_CORRECT_RETURN','NO_NEW_REVIEW']
 elif h.startswith('0415f'):evidence+=['HISTORICAL_NATIVE_WRONG_RETURN','REPAIR_NOT_ACCEPTED_BY_THIS_RETURN']
 elif h.startswith('20e70')or h.startswith('60dc6'):evidence+=['HISTORICAL_FULL_PROOF_READ','DEPENDENCY_READING_INCOMPLETE']
 else:evidence+=['HISTORICAL_CONTROL_SCOPE_ONLY']
 receipts.append({'source_commit':REF,'canonical_content_id':h,'logical_paths':u['logical_paths'],'sha256':h,'bytes':u['bytes'],'reader':{'id':'coordinator','mode':'CURRENT_FULL_READ'},'coverage':{'unit':'lines','intervals':ints,'eof_reached':True,'complete':True,'batch_receipts':['reading/ROOT_DELIVERY_INTERVALS.jsonl'],'interval_convention':'one-based inclusive'},'status':'FULL_READ','summary_path':p.relative_to(A).as_posix(),'summary_sha256':sha(p.read_bytes()),'claim_evidence_status':evidence,'classification':'MATH','limitations':['All cited predecessors are not thereby read.','No new independent mathematical verification.'],'at_utc':now()})
assert len({v['sha256']for v in receipts})==len(receipts)
rd={v['sha256']:v for v in receipts}
(R/'READ_RECEIPTS.jsonl').write_text(''.join(json.dumps(v,ensure_ascii=False)+'\n'for v in receipts),encoding='utf8')
save(R/'COORDINATOR_SUMMARY_READS.json',{'at':now(),'entries':reader_summary_reads,'source_reading_not_claimed_by_coordinator':True,'aggregate_truncation_repaired':True})
counts=collections.Counter();classified=collections.Counter()
with (R/'READ_MANIFEST_INITIAL.jsonl').open(encoding='utf8')as src,(R/'READ_MANIFEST.jsonl').open('w',encoding='utf8')as out:
 for line in src:
  v=json.loads(line);h=v['sha256'];v['canonical_content_id']=h
  v['project']='cb-uniqueness-20261010t153933z'if'/cb-uniqueness-20261010t153933z/'in v['logical_path']else'sff2d-connected'if'/sff2d-connected/'in v['logical_path']else'SHARED'
  if h in rd:
   rr=rd[h];v.update({'status':'FULL_READ','classification':'MATH','read_basis':{'receipt':'reading/READ_RECEIPTS.jsonl#sha256='+h,'reader':rr['reader'],'summary_path':rr['summary_path'],'summary_sha256':rr['summary_sha256']}})
   if'content_dimension'in rr:v['content_dimension']=rr['content_dimension']
  else:v['read_basis']={'hash_verified':True,'semantic_read':False,'reason':'Not fully read or classified in this incomplete activation; extension/name alone is not an exclusion.'}
  counts[v['status']]+=1;classified[v['classification']]+=1;out.write(json.dumps(v,ensure_ascii=False)+'\n')
unread=[u for u in U if u['sha256']not in rd]
save(R/'REMAINING_UNIQUE_CONTENT.json',{'source_commit':REF,'status':'UNREAD_NEEDS_CLASSIFICATION','count':len(unread),'items':unread})
facts=json.loads((R/'HISTORICAL_FACT_LOCATOR.json').read_text(encoding='utf8'));runs=json.loads((R/'HISTORICAL_RUN_LOCATOR.json').read_text(encoding='utf8'))
uniqfacts={x['sha256']:x for x in facts};uniqruns={(x['dimension'],x['run_id']):x for x in runs}
bound={'ac6edaca56e3ddfa':('20261023T091656Z_438f95713f5a','correct','43eb7aa5e00f927f281054d9921ce36410feef115122935cb885cf003d3dba84'),'a29d2dae13ff679c':('20261023T141403Z_61eec56d2899','correct','93b8af730d0b97cf07472300b1a5d033378ed52310e8a092bd52904d6f099660')}
field=['claim_id','dimension','original_statement_path','complete_proof','dependencies','frozen_hash','native_run','native_verdict','acceptance_scope','current_usable_scope','summary_path','first_gap','evidence_status']
with(R/'CLAIM_STATUS_MAP.csv').open('w',encoding='utf8',newline='')as f:
 w=csv.DictWriter(f,fieldnames=field);w.writeheader()
 for h,v in sorted(uniqfacts.items(),key=lambda z:z[1]['path']):
  m=re.search(r'fact_id:\s*(\S+)',v['header']);fid=m.group(1)if m else'UNKNOWN';deps=re.search(r'predecessors:\s*(\[[^\n]*\])',v['header']);b=bound.get(fid)
  w.writerow({'claim_id':fid,'dimension':v['dimension'],'original_statement_path':v['path'],'complete_proof':'FULL_DOCUMENT_READ'if h in rd else'UNREAD','dependencies':deps.group(1)if deps else'UNKNOWN','frozen_hash':h,'native_run':b[0]if b else'UNBOUND_IN_CURRENT_READING','native_verdict':b[1]if b else'UNKNOWN_UNTIL_RETURN_BOUND','acceptance_scope':'Historical correct only; full detailed scope in summary and original return'if b else'Not inferred from fact_graph filename or author heading','current_usable_scope':'Reading-only scope; global reading gate incomplete','summary_path':rd[h]['summary_path']if h in rd else'','first_gap':'See full summary; dependencies not all read'if h in rd else'Full original not yet read','evidence_status':'HISTORICAL_CORRECT_BOUND_NO_NEW_ACCEPTANCE'if b else'FULL_TEXT_READ_REVIEW_UNBOUND'if h in rd else'INDEX_ONLY_UNREAD'})
rr=[]
for(_,run),v in sorted(uniqruns.items()):
 z=dict(v);z['return_full_read']=v['sha256']in rd;z['binding_status']='READ_RETURN_AND_FULL_SOURCE_PROOF_BOUND'if any(t[0]==run for t in bound.values())else'RETURN_READ_ONLY_PROOF_UNREAD'if z['return_full_read']else'INDEXED_VERDICT_NOT_FULLY_READ';rr.append(z)
save(R/'NATIVE_RETURN_STATUS_INDEX.json',{'source_commit':REF,'unique_runs':len(rr),'counts_by_dimension_verdict':dict(collections.Counter(str(v['dimension'])+':'+str(v['verdict'])for v in rr)),'entries':rr})
status={'at':now(),'source_commit':REF,'logical_files':sum(counts.values()),'logical_classification':dict(classified),'logical_status':dict(counts),'unique_contents':len(U),'exact_duplicate_paths':sum(len(u['logical_paths'])for u in U)-len(U),'current_full_read_unique':len(rd),'current_full_read_unique_bytes':sum(v['bytes']for v in rd.values()),'current_full_read_by_reader':dict(collections.Counter(v['reader']['id']for v in receipts)),'prior_receipts_reused':0,'unread_unique':len(unread),'unclassified_unique':len(unread),'confirmed_missing':0,'unrepaired_truncated_source_reads':0,'non_math_exclusions':0,'mathematical_unique_total':'UNKNOWN_UNCLASSIFIED_REMAINDER','math_unique_known_lower_bound':len(rd),'full_read_complete':False,'stage_outcome':'READ_INCOMPLETE','W1_started':False,'W2_started':False,'W3_started':False,'native_verification_requests':0,'new_mathematical_claims':0,'capacity_boundary_kind':'READERS_SELF_REPORTED_FINITE_CONTEXT_RESERVE_BOUNDARY','hard_context_exhaustion_observed':False,'quota_exhaustion_observed':False,'additional_batches_mathematically_impossible_claimed':False}
save(R/'READ_COMPLETION_COUNTS.json',status)
lines=['# Full-read completion status','', '**CHECKPOINT / READ_INCOMPLETE. FULL_READ_COMPLETE is false.**','',f"The fixed manifest contains {status['logical_files']:,} logical paths and {len(U):,} exact-byte unique contents. Hashes were verified for every path; that was not semantic reading.",'',f"Actual complete source reads: {len(rd)} unique contents / {status['current_full_read_unique_bytes']:,} bytes; coordinator {status['current_full_read_by_reader'].get('coordinator',0)}, reader A {status['current_full_read_by_reader'].get('reader_A',0)}, reader B {status['current_full_read_by_reader'].get('reader_B',0)}. The coordinator fully read all 17 helper summaries. No historical reading receipt was reused.",'',f"Logical full-read paths: {counts['FULL_READ']:,}. Logical unread paths: {counts['UNREAD']:,}. Unique unread/unclassified contents: {len(unread):,}. Non-math exclusions: 0. No missing source was found by the full hash pass. No truncated corpus delivery is counted complete.",'','## Honest execution boundary','','Both finite native readers returned at their self-reported context-reserve boundary. Their last visible context sizes were below the reported maximum; no backend context-overflow or quota exhaustion was observed. This is an incomplete finite reading checkpoint, not proof that further correctly bounded reading batches are impossible. The coordinator did not launch further batches or the gated research work. The user-requested all-corpus reading and W1–W3 are NOT completed.','','Initial WSL-share input reads were sandbox-denied and elevation was declined by the controller. Those failures remain archived. Already-authorized public input bytes were then staged inside the reader workspaces, with exact source hashes; staged reading succeeded without permission/config changes. Neither error is a mathematical rejection or a user stop.','','The structural scan of 2,073 public log/jsonl contents and 70,809 sections is only a locator. Unique mathematical log content has NOT all been extracted and read. PDFs, code, numeric certificates and older drafts are not silently excluded.','','The per-file ledger accounts for every original logical path; NEEDS_CLASSIFICATION is deliberate. Rejected and unfinished maps remain partial; no false exhaustive evidence audit is claimed.','','First execution arrow: every remaining mathematical content and carrying dependency -> actual full reading with valid coverage and a specific summary. Until that gate is met, there is no W1 author job, no new mathematical verification, and no new physical state.']
(R/'FULL_READ_COMPLETION.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
print(json.dumps(status,ensure_ascii=False))
