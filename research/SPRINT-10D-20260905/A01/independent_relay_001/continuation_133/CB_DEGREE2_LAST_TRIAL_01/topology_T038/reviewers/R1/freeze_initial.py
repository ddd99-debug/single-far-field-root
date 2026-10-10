"""Freeze R1 initial review evidence; no access to other roles or original sources."""
import pathlib, json, hashlib, datetime
out=pathlib.Path(__file__).resolve().parent
root=out.parents[4]
packet=root/'results/c018_topology/T038/review_packet001'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inventory=json.loads((out/'INITIAL_INVENTORY.json').read_text(encoding='utf-8'))
reads=[json.loads(s) for s in (out/'READ_LOG.jsonl').read_text(encoding='utf-8').splitlines() if s]
by={}
for r in reads:by.setdefault(r['path'],[]).append(r)
scope=[]
for item in inventory:
    rel=item['path']; p=root/rel
    assert sha(p)==item['sha256'], 'Input byte drift: '+rel
    rr=by.get(rel,[])
    if rr:
        assert all(x['sha256']==item['sha256'] for x in rr)
        n=rr[0]['total_lines']; covered=set()
        for x in rr:covered.update(range(x['start'],x['end']+1))
        missing=[i for i in range(1,n+1) if i not in covered]
        state='FULL' if not missing else 'PARTIAL'
        ranges=', '.join(str(x['start'])+'-'+str(x['end']) for x in sorted(rr,key=lambda x:x['start']))
        assert not missing, 'Unexpected partial read: '+rel
    else:
        assert '/exact_checks/' in rel, 'Unread carrying text: '+rel
        state='HASH_ONLY'; ranges='No semantic lines read'; n=None
    scope.append({**item,'semantic_status':state,'read_ranges':ranges,'total_lines':n})
lines=['# R1 full read scope and byte binding','',
       'All paths below are workspace-relative. FULL means all numbered source lines were returned and semantically reviewed. HASH_ONLY means bytes were hashed without opening or using their mathematical contents. Hashing is not a semantic read. No PARTIAL carrying dependency remains.','',
       'The initial direct authority read was display-truncated; FULL coverage below comes from the repaired numbered reads in READ_LOG.jsonl. T038.md was reread as lines 1–62 and 63–181. USER_TASK.md was reread as lines 1–159. No claim relies on recovering unseen text from a truncated return.','',
       'The four new modules, all old carrying mathematical modules/statement, single-determinant clarification, A008, and current binding/scope files were read in full. The original paths listed in SOURCE_BINDING were not opened; their packet copies are the reviewed evidence. Packet exact-check code/returns were deliberately not semantically read.','',
       '| Path | Status | Numbered ranges / total | Bytes | SHA256 |',
       '|---|---|---|---:|---|']
for s in scope:
    ranges=s['read_ranges']+(('/'+str(s['total_lines'])) if s['total_lines'] is not None else '')
    lines.append('| '+s['path']+' | '+s['semantic_status']+' | '+ranges+' | '+str(s['bytes'])+' | '+s['sha256']+' |')
lines+=['','R1-authored artifacts are outputs, not additional source evidence. Their hashes are frozen in INITIAL_BINDING.json and CHECKSUMS.sha256. Independent exact code and returns, actual command arguments, and analytical reconstruction are saved separately. The scripts use no external mathematical package or author check content.','']
(out/'READ_SCOPE.md').write_text('\n'.join(lines),encoding='utf-8')
(out/'READ_SCOPE.json').write_text(json.dumps(scope,indent=2)+'\n',encoding='utf-8')
ret1=json.loads((out/'INDEPENDENT_EXACT_RETURN.json').read_text(encoding='utf-8'))
ret2=json.loads((out/'SUPPLEMENTARY_EXACT_RETURN.json').read_text(encoding='utf-8'))
assert ret1['all_passed'] and ret2['all_passed']
for h,p in [line.split(None,1) for line in (packet/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines()]:
    assert sha(packet/p.strip())==h
payload_files=[p for p in sorted(out.iterdir()) if p.is_file() and p.name not in {'INITIAL_BINDING.json','CHECKSUMS.sha256','FREEZE_RAW.log'}]
binding={
  'schema':'independent-initial-review-binding-v1',
  'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'role':'R1','problem_id':'c018_topology/T038','RH_MODE':'RETHLAS_ONLY',
  'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','fork_context':False,'actual_backend':'UNKNOWN',
  'packet':'results/c018_topology/T038/review_packet001',
  'packet_checksums_sha256':sha(packet/'CHECKSUMS.sha256'),
  'statement_sha256':sha(packet/'STATEMENT.md'),
  'proof_sha256':sha(packet/'PROOF.md'),
  'family_sha256':sha(packet/'FAMILY_FREEZE.json'),
  'verdict':'PROVED','verdict_scope':'exact fixed-family theorem, one independent mathematical review only',
  'supports_declared_theorem':True,'first_unsupported_arrow':'NONE',
  'author_repair_content':False,
  'initial_report_sha256':sha(out/'INITIAL_REPORT.md'),
  'before_any_peer_discussion':True,'peer_report_read':False,
  'author_checks_semantically_read':False,'exact_check_files_hashed_only':True,
  'external_source_originals_opened':False,
  'carrying_read_coverage':'FULL','independent_exact_checks':len(ret1['checks'])+len(ret2['checks']),
  'memory':'NOT_INITIALIZED','search':'NOT_SUBMITTED','verification_service':'NOT_SUBMITTED',
  'owned_descendants':0,'owned_pending_requests_at_return':0,
  'artifacts':[{'path':str(p.relative_to(root)).replace('\\','/'),'bytes':p.stat().st_size,'sha256':sha(p)} for p in payload_files]
}
with (out/'INITIAL_BINDING.json').open('x',encoding='utf-8') as f:f.write(json.dumps(binding,indent=2)+'\n')
checks=[p for p in sorted(out.iterdir()) if p.is_file() and p.name not in {'CHECKSUMS.sha256','FREEZE_RAW.log'}]
with (out/'CHECKSUMS.sha256').open('x',encoding='utf-8') as f:
    f.write(''.join(sha(p)+'  '+p.name+'\n' for p in checks))
print(json.dumps({'initial_report_sha256':binding['initial_report_sha256'],'initial_binding_sha256':sha(out/'INITIAL_BINDING.json'),'full_semantic_files':sum(s['semantic_status']=='FULL' for s in scope),'hash_only_files':sum(s['semantic_status']=='HASH_ONLY' for s in scope),'partial_files':0,'exact_checks':binding['independent_exact_checks'],'packet_unchanged':True,'pending':0,'frozen_at_utc':binding['frozen_at_utc']},indent=2))
