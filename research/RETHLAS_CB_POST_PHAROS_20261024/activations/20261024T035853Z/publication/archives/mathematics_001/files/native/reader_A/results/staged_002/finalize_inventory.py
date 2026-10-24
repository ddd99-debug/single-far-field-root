"""Finalize this reading pass from queue metadata and explicit reader assessments.
Never reads corpus bytes, executes archived code, or creates a mathematical verdict.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json, re

R = Path(__file__).resolve().parent
W = R.parent.parent
assert R == W/'results/staged_002'
REF = '4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f'
queue_bytes = (W/'input/QUEUE.json').read_bytes()
queue = json.loads(queue_bytes)
schema = json.loads((W/'input/READ_RECEIPT_SCHEMA.json').read_text(encoding='utf-8'))
receipts = [json.loads(s) for s in (R/'READ_RECEIPTS.jsonl').read_text(encoding='utf-8').splitlines()]
deliveries = [json.loads(s) for s in (R/'DELIVERED_INTERVALS.jsonl').read_text(encoding='utf-8').splitlines()]
events = [json.loads(s) for s in (R/'CLASSIFICATION_PARTIAL_EVENTS.jsonl').read_text(encoding='utf-8').splitlines()]
now = datetime.now(timezone.utc).isoformat()

def dump(path, obj):
    (R/path).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def jsonl(path, rows):
    with (R/path).open('w',encoding='utf-8') as f:
        for row in rows:
            f.write(json.dumps(row,ensure_ascii=False)+'\n')

def validate(v, s, loc='$'):
    # Implements every validation keyword present in the supplied receipt schema.
    if 'const' in s: assert v == s['const'], (loc,'const')
    if 'enum' in s: assert v in s['enum'], (loc,'enum')
    if 'type' in s:
        types = s['type'] if isinstance(s['type'],list) else [s['type']]
        ok = {'object':isinstance(v,dict),'array':isinstance(v,list),
              'string':isinstance(v,str),'integer':isinstance(v,int) and not isinstance(v,bool),
              'boolean':isinstance(v,bool),'null':v is None}
        assert any(ok.get(t,False) for t in types), (loc,'type')
    if isinstance(v,dict):
        assert all(k in v for k in s.get('required',[])), (loc,'required')
        for k, sub in s.get('properties',{}).items():
            if k in v: validate(v[k],sub,loc+'.'+k)
    if isinstance(v,str):
        if 'minLength' in s: assert len(v) >= s['minLength'], (loc,'minLength')
        if 'pattern' in s: assert re.search(s['pattern'],v), (loc,'pattern')
    if isinstance(v,int) and not isinstance(v,bool) and 'minimum' in s:
        assert v >= s['minimum'], (loc,'minimum')
    if isinstance(v,list):
        if 'minItems' in s: assert len(v) >= s['minItems'], (loc,'minItems')
        if 'maxItems' in s: assert len(v) <= s['maxItems'], (loc,'maxItems')
        prefix = s.get('prefixItems',[])
        for i,sub in enumerate(prefix[:len(v)]): validate(v[i],sub,loc+f'[{i}]')
        if 'items' in s:
            for i in range(len(prefix),len(v)): validate(v[i],s['items'],loc+f'[{i}]')
    for sub in s.get('allOf',[]): validate(v,sub,loc)
    if 'if' in s:
        try: validate(v,s['if'],loc)
        except AssertionError: pass
        else:
            if 'then' in s: validate(v,s['then'],loc)

qmap = {x['sha256']:x for x in queue}
rmap = {x['sha256']:x for x in receipts}
assert len(qmap) == len(queue) and len(rmap) == len(receipts)
assert list(rmap) == [x['sha256'] for x in queue[:len(receipts)]], 'expected sequential prefix'
assert len(receipts) == 9
assessments = {}
for rec in receipts:
    validate(rec,schema)
    sha = rec['sha256']; q = qmap[sha]
    assert rec['source_commit'] == REF and rec['bytes'] == q['bytes']
    assert rec['logical_paths'] == q['logical_paths']
    assert rec['reader'] == {'id':'reader_A','mode':'CURRENT_FULL_READ','prior_receipt_path':None}
    assert rec['status'] == 'FULL_READ' and rec['coverage']['complete'] and rec['coverage']['eof_reached']
    summary = (W/rec['summary_path']).resolve()
    assert summary.is_relative_to(R/'summaries')
    assert len(summary.read_text(encoding='utf-8').strip()) > 150
    a = json.loads((R/'assessments'/f'{sha}.json').read_text(encoding='utf-8'))
    assert a['actually_read_full_untruncated'] is True
    assert a['read_intervals'] == rec['coverage']['intervals']
    ds = [d for d in deliveries if d['sha256'] == sha]
    cursor = 1
    for lo, hi in a['read_intervals']:
        assert lo == cursor
        assert any(d['start']==lo and d['end']==hi and d['bytes']==q['bytes'] for d in ds)
        cursor = hi+1
    assert ds[-1]['eof'] and cursor-1 == ds[-1]['total_lines']
    assert len(ds) == len(a['read_intervals']), 'unexpected duplicate delivery'
    assessments[sha] = a
assert set(d['sha256'] for d in deliveries) == set(rmap)
assert {e['sha256'] for e in events} == set(rmap)

all_paths = [p for q in queue for p in q['logical_paths']]
assert len(all_paths) == len(set(all_paths)), 'logical-path hash conflict'
remaining = [q for q in queue if q['sha256'] not in rmap]
dump('REMAINING_QUEUE.json',remaining)
ledger = []
for i,q in enumerate(queue):
    rec = rmap.get(q['sha256']); a = assessments.get(q['sha256'])
    ledger.append({
        'queue_index':i,'source_commit':REF,'canonical_content_id':'sha256:'+q['sha256'],
        'sha256':q['sha256'],'bytes':q['bytes'],'representative':q['representative'],
        'logical_paths':q['logical_paths'],'queue_dimension':q['dimension'],
        'content_dimension':a['content_dimension'] if a else None,
        'classification':a['classification'] if a else 'NEEDS_CLASSIFICATION',
        'classification_reason':a['classification_reason'] if a else 'Source content not attempted before this pass context boundary; no extension-based exclusion.',
        'attempted':bool(rec),'status':'FULL_READ' if rec else 'UNREAD',
        'read_intervals':rec['coverage']['intervals'] if rec else [],
        'eof_reached':bool(rec),'complete':bool(rec),
        'summary_path':rec['summary_path'] if rec else None,
        'actual_read_basis':'Explicit reader assessment plus untruncated staged deliveries through EOF' if rec else None,
        'hash_byte_check':'PASSED_BY_READ_STAGED_BEFORE_EACH_DELIVERY' if rec else 'QUEUE_METADATA_ONLY_NOT_CHECKED_THIS_PASS',
        'first_gap':a['first_gap'] if a else 'NOT_ASSESSED',
        'claim_evidence_status':a['claim_evidence_status'] if a else []})
jsonl('CLASSIFICATION_PARTIAL_LEDGER.jsonl',ledger)

def manifest_rows():
    for row in ledger:
        for p in row['logical_paths']:
            yield {'source_commit':REF,'logical_path':p,'repository_path':None,
                'repository_path_note':'Not supplied by assigned QUEUE.json; no external manifest lookup performed.',
                'project':p.split('/')[1] if p.startswith('projects/') else 'shared_or_operational',
                'sha256':row['sha256'],'bytes':row['bytes'],'canonical_content_id':row['canonical_content_id'],
                'queue_index':row['queue_index'],'classification':row['classification'],
                'status':row['status'],'content_dimension':row['content_dimension'],
                'summary_path':row['summary_path'],'actual_read_or_exclusion_basis':row['actual_read_basis'] or row['classification_reason']}
jsonl('READ_MANIFEST.jsonl',manifest_rows())

fields=['claim_id','dimension','original_statement_path','complete_proof_read','dependencies','frozen_hash','native_run','native_verdict','acceptance_evidence_in_read_item','source_scope','current_usable_scope','first_unresolved_arrow','summary_path']
with (R/'CLAIM_STATUS_MAP.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader()
    for rec in receipts:
        a=assessments[rec['sha256']]; q=qmap[rec['sha256']]
        writer.writerow({'claim_id':a.get('claim_id','problem:'+rec['sha256'][:16]),
            'dimension':a['content_dimension'],'original_statement_path':q['representative'],
            'complete_proof_read':'YES_WITHIN_THIS_FILE_DEPENDENCIES_SEPARATE' if 'claim_id' in a else 'NO_PROOF_IN_PROBLEM_STATEMENT',
            'dependencies':' | '.join(a.get('dependencies',[])), 'frozen_hash':rec['sha256'],
            'native_run':'NOT_PRESENT_IN_ITEM', 'native_verdict':a.get('native_verdict','NOT_APPLICABLE_PROBLEM_STATEMENT'),
            'acceptance_evidence_in_read_item':'Fact-graph location/submission text is not the actual native return; historical status unchanged.' if 'claim_id' in a else 'Problem definition, no verdict.',
            'source_scope':' | '.join(a['claim_evidence_status']),
            'current_usable_scope':'Source inventory only; see specific hypotheses and scope in summary.',
            'first_unresolved_arrow':a['first_gap'],'summary_path':rec['summary_path']})

counts={
    'assigned_unique_contents':len(queue),'assigned_logical_paths':len(all_paths),
    'assigned_unique_bytes_from_queue':sum(q['bytes'] for q in queue),
    'duplicate_alias_paths_from_queue':len(all_paths)-len(queue),
    'corpus_unique_attempted':len(receipts),'corpus_unique_not_attempted':len(remaining),
    'corpus_full_read_unique':len(receipts),
    'corpus_full_read_logical_paths':sum(len(r['logical_paths']) for r in receipts),
    'covered_duplicate_alias_paths':sum(len(r['logical_paths'])-1 for r in receipts),
    'corpus_full_read_bytes':sum(r['bytes'] for r in receipts),
    'corpus_full_read_lines':sum(r['coverage']['intervals'][-1][1] for r in receipts),
    'corpus_hash_verified_unique':len(receipts),'reused_prior_full_reads':0,
    'corpus_unread_unique':len(remaining),'corpus_partial_unique':0,'corpus_truncated_unique':0,
    'corpus_confirmed_missing_unique':0,'remaining_logical_paths':sum(len(q['logical_paths']) for q in remaining),
    'remaining_unique_bytes_from_queue':sum(q['bytes'] for q in remaining),
    'math_unique_classified':len(receipts),'non_math_unique':0,
    'needs_classification_unique':len(remaining),'total_mathematical_unique':'UNKNOWN_UNREAD_CONTENT_UNCLASSIFIED',
    'fully_read_content_dimensions':dict(Counter(str(a['content_dimension']) for a in assessments.values()))}
assert counts['corpus_full_read_lines'] == 4200
assert counts['corpus_full_read_bytes'] == 215619
nextq=remaining[0]
first_arrow='Unprocessed assigned content beginning at queue[9] ('+nextq['sha256']+') -> actual full reading, classification and truthful receipts.'
status={
    'task_id':'RETHLAS_CB_POST_PHAROS_20261024','reader':'reader_A','problem_id':'reader_A_staged_002',
    'at_utc':now,'source_commit':REF,'queue_sha256':hashlib.sha256(queue_bytes).hexdigest(),
    'RH_MODE':'RETHLAS_ONLY','history_visibility':'V2_FULL_HISTORY restricted to assigned queue and local task inputs',
    'terminal_verdict':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE',
    'finite_role_stopped':True,'queue_pass_complete':False,'full_read_complete':False,
    'delivery_complete':False,'boundary_report_complete':True,'counts':counts,
    'boundary':{'kind':'CONTEXT_CAPACITY','description':'The finite single-context pass read sequential queue items 0 through 8 to EOF. Remaining context was reserved for complete inventory, validation and final reporting. No automatic continuation, resubmission or additional reader was launched.',
        'new_permission_denial':False,'next_queue_index':9,'next_sha256':nextq['sha256'],
        'next_logical_path':nextq['representative'],'next_bytes':nextq['bytes'],
        'next_read_start_line':1,'next_item_attempted':False},
    'first_open_arrow':first_arrow,
    'mathematical_status':'No new theorem, counterexample or verification. Historical claim status unchanged.',
    'first_unproved_mathematical_arrow_in_latest_read_source':assessments[receipts[-1]['sha256']]['first_gap'],
    'governing_documents_fully_read':['input/TASK.md','input/FULL_READ_PROTOCOL.md','input/EXECUTION_CONTRACT.md'],
    'additional_local_material_read':['input/ACTUAL_DISPATCH_STAGED_002.md','input/READ_RECEIPT_SCHEMA.json','read_staged.py','prior results/FINAL_READ_STATUS.json'],
    'queue_handling':'Full metadata parsed, not corpus reading. One early alias-rich metadata preview was output-truncated; no reading receipt was based on that preview. All 9 corpus reads were untruncated.',
    'remaining_inventory':'results/staged_002/REMAINING_QUEUE.json',
    'classification_ledger':'results/staged_002/CLASSIFICATION_PARTIAL_LEDGER.jsonl',
    'manifest':'results/staged_002/READ_MANIFEST.jsonl',
    'receipt_ledger':'results/staged_002/READ_RECEIPTS.jsonl',
    'prior_results':'results/ (outside staged_002) preserved; earlier WSL denial/escalation rejection remains historical evidence.',
    'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra',
    'runtime_model_identity':'NOT_INDEPENDENTLY_EXPOSED_TO_READER','fallback_requested_or_launched':False,
    'external_model_calls':0,'subagents_launched':0,'native_verification_calls':0,
    'goals_created_or_modified':0,'Pharos_invocations':0,'archived_scripts_run':0,
    'new_mathematical_verification':False,'Lean':'NOT_RUN','Horizon':'NOT_RUN',
    'usage':{'tokens':'UNKNOWN','cost':'UNKNOWN'},'owned_background_processes_launched':0,
    'old_goal_state':'NOT_INSPECTED','historical_claim_status_changes':[],
    'limitations':['No full-read gate or W1 authorization.',
        'Five fact-graph files contain full S/P but no actual own native return in the read bytes; review binding remains separately unread.',
        'No external reference or predecessor is counted read solely from a citation in these files.',
        'No non-math classification is inferred from filename or extension.',
        'Queue dimension is retained; one item is mathematically 2D despite queue dimension 3.',
        'The assigned queue is not the complete global archive.']}
dump('FINAL_READ_STATUS.json',status)
dump('STATE_DELTA.json',{'terminal_verdict':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE',
    'role':'reader_A','source_commit':REF,'authoritative_control_changes':[],
    'historical_claim_status_changes':[],'new_mathematical_claims':[],
    'reading_receipts_added':len(receipts),'full_read_gate_passed':False,
    'first_open_arrow':first_arrow,'next_work_authorized_by_this_result':False})

(R/'RESULT.md').write_text(f'''# reader_A staged_002 reading result

Terminal verdict: CHECKPOINT
Stage outcome: READ_INCOMPLETE

Actually read to EOF: **{len(receipts)} unique mathematical files**, **{counts['corpus_full_read_lines']:,} lines**, **{counts['corpus_full_read_bytes']:,} bytes**, covering **{counts['corpus_full_read_logical_paths']} logical paths**. They comprise four problem/context versions and five full statement/proof documents. No prior full-read receipt was reused.

The finite pass stopped at a context-capacity boundary after queue items 0–8. **{len(remaining):,} unique items / {counts['remaining_logical_paths']:,} logical paths remain unread and NEEDS_CLASSIFICATION.** Their exact entries are preserved in [REMAINING_QUEUE.json](REMAINING_QUEUE.json). No mathematical file was excluded by extension, and there were no partial or truncated corpus deliveries in this pass.

First open arrow: {first_arrow}

The latest read source gives a real linear price for an initial family around the original torus; it explicitly leaves restoration of the source/passive structure and affordable control on the actual moved successor unproved. Other read files distinguish exposed-annulus existence from price, strict nesting from general uniqueness, bare-target obstruction from coupled-wall targets, and enlarged mathematical phase controls from physical realization. These are source-scope readings, not new proof judgments.

The five fact files do not print their own terminal native review returns. Their historical fact-graph placement and preserved AUTHOR wording are recorded without promotion or downgrade. General CB uniqueness remains unresolved and no exact 3D counterexample is constructed by this role.

All summaries, per-content receipts, delivery intervals, classifications, logical-path manifest, claim map and checksums are under this directory. [FINAL_READ_STATUS.json](FINAL_READ_STATUS.json) is the machine-readable coverage result. Prior results and access-denial evidence were preserved. No WSL/UNC retry, escalation, Goal operation, Pharos invocation, external model, subagent, native verification, archived computation or new mathematical research occurred. Requested model/effort: gpt-6-astra/ultra; runtime identity and token/cost use are not independently exposed. No fallback was requested or launched.

The full-read gate is unmet. This finite reading role has stopped; no automatic restart or research stage is dispatched.
''',encoding='utf-8')

(R/'FULL_READ_COMPLETION.md').write_text(f'''# Reading coverage — incomplete

Status: READ_INCOMPLETE. This is a boundary report, not a full-read completion certificate.

| Measure | Count |
|---|---:|
| Assigned unique contents | {len(queue)} |
| Assigned logical paths | {len(all_paths)} |
| Exact-byte alias paths beyond unique contents | {len(all_paths)-len(queue)} |
| Actually fully read unique math contents | {len(receipts)} |
| Covered logical paths | {counts['corpus_full_read_logical_paths']} |
| Reused prior full reads | 0 |
| Unread / NEEDS_CLASSIFICATION unique contents | {len(remaining)} |
| Partial / truncated / confirmed missing unique contents | 0 / 0 / 0 |
| Non-math exclusions | 0 |

All {len(queue)} unique entries are reconciled in CLASSIFICATION_PARTIAL_LEDGER.jsonl. All {len(all_paths)} logical entries are represented in READ_MANIFEST.jsonl. The total number of mathematical files remains unknown because the remainder was not classified. Every completed receipt has an actual nonempty source-specific summary, contiguous line coverage and EOF, with staged byte/SHA checks before each delivery. Metadata parsing, hashes and copied aliases are not additional readings.

One early metadata preview was truncated; it generated no corpus receipt. No source delivery was truncated. Source dependencies and actual review artifacts cited in the five fact entries remain separate reading obligations. No full-read gate or entry to W1 is certified.
''',encoding='utf-8')

(R/'CROSS_DIMENSION_TRANSFER_MAP.md').write_text('''# Dimension inventory from this read prefix only

The 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 problem is mathematically 2D although its queue location labels it 3D. Both metadata and actual content dimension are retained.

| Content | Transfer scope / missing bridge |
|---|---|
| Fixed k,d before obstacles; unit incident coefficient; complete complex far field | Shared data discipline in the two problem statements, not a theorem transfer. |
| 2D Hankel kernel, exp(iπ/4)/sqrt(8πkr) normalization and S¹ data | Cannot substitute for 3D FF4 exp(ikr)/(4πr), S² or their flux constants; a dimension-specific derivation is required. |
| 2D connected smooth boundary / Jordan interior | No implication to simply connected general 3D CB material; 3D handles remain allowed and C096 is separately cited. |
| Equality first on the common unbounded exterior | Neither problem permits automatic equality on hidden fluid cells; continuation and all resonance treatment require proof. |
| Five read 3D proposition/proof files | No 2D versions or dimension-transfer proofs were read. All their source hypotheses remain 3D. |

No 2D work was launched. The unread queue is not represented by this limited comparison.
''',encoding='utf-8')

lines=['# Rejected, unfinished and review-status inventory — partial coverage','',
    'No actual own correct/wrong native return was reached for the five fact files. This is missing review evidence in the read prefix, not a finding that the archived claims are false or were never accepted. No rejected original or revision is silently replaced by a later summary; the unread queue retains them as separate obligations.','',
    '| Read claim | Preserved evidence/status | First unproved consumer arrow |','|---|---|---|']
for sha,a in assessments.items():
    if 'claim_id' in a:
        lines.append('| '+a['claim_id']+' | '+', '.join(a['claim_evidence_status'])+' | '+a['first_gap']+' |')
lines.extend(['','The cavity-access file mentions a correction ledger not supplied in that item; its contents are not reconstructed. The capacity-neighborhood proof cites historical C043/C029 review sources but those returns were not separately read. Four problem statements provide no proof or verdict. Every read item is indexed in CLAIM_STATUS_MAP.csv and every remaining item in REMAINING_QUEUE.json.',''])
(R/'REJECTED_AND_UNFINISHED_MAP.md').write_text('\n'.join(lines),encoding='utf-8')

graph=['flowchart TD','  gate[Full reading gate unmet]','  rest[17640 unread unique assigned contents] --> gate',
       '  gate --> blocked[W1 not entered]','  note[Dashed arrows are source citations; dependencies not thereby read]']
for sha,a in assessments.items():
    if 'claim_id' in a:
        cid=a['claim_id']; graph.append(f'  f{cid}[{cid}: statement and proof read]')
        for dep in a.get('dependencies',[]):
            key=hashlib.sha256(dep.encode()).hexdigest()[:12]
            label=dep.replace('"',"'")
            graph.append(f'  d{key}["{label}"] -. cited dependency .-> f{cid}')
graph.append('')
(R/'DEPENDENCY_GRAPH.mmd').write_text('\n'.join(dict.fromkeys(graph)),encoding='utf-8')

validation={'at_utc':now,'status':'PASS_RECORD_INTEGRITY_ONLY_NOT_MATHEMATICAL_VERIFICATION',
    'receipt_schema_checked':True,'schema_keywords':'All validation keywords occurring in input schema implemented by local validator.',
    'receipts_checked':len(receipts),'contiguous_eof_coverage_checked':True,
    'unique_sha_and_logical_path_consistency_checked':True,'sequential_queue_prefix_checked':True,
    'summary_presence_checked':True,'human_semantic_attestations_required':True,
    'assigned_unique_reconciled':len(ledger),'assigned_logical_reconciled':len(all_paths),
    'remaining_inventory_exact_queue_entries':True,'source_corpus_reread_by_bookkeeping':False,
    'corpus_hash_checks':'Already performed by read_staged.py before each delivery; not repeated by this validator.',
    'mathematical_correctness_checked':False,'private_or_external_sources_accessed':False}
dump('VALIDATION_REPORT.json',validation)
check_paths=sorted(p for p in R.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
with (R/'CHECKSUMS.sha256').open('w',encoding='utf-8') as f:
    for p in check_paths:
        f.write(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(R).as_posix()+'\n')
print(json.dumps({'counts':counts,'status':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE',
    'validation':validation['status'],'checksummed_files':len(check_paths),'first_remaining':nextq['representative']},ensure_ascii=False))
