"""Finalize reading evidence from queue/attestations, without reading corpus bytes."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, sys

R = Path(__file__).resolve().parent
W = R.parent.parent
SOURCE = '4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f'

def read_json(rel):
    return json.loads((W / rel).read_text(encoding='utf8'))

def rows(name):
    return [json.loads(s) for s in (R / name).read_text(encoding='utf8').splitlines() if s]

def save(name, data):
    (R / name).write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n', encoding='utf8')

q = read_json('input/QUEUE.json')
by_sha = {x['sha256']:x for x in q}
receipts = rows('READ_RECEIPTS.jsonl')
acks = rows('READ_INTERVALS.jsonl')
deliveries = rows('DELIVERED_INTERVALS.jsonl')
inventory = rows('UNIQUE_CONTENT_INVENTORY.jsonl')
remaining = rows('REMAINING_INVENTORY.jsonl')
manifest = rows('READ_MANIFEST.jsonl')
attempted = rows('CLASSIFICATION_PARTIAL_LEDGER.jsonl')
notes = json.loads((R/'CLAIM_SCOPE_NOTES.json').read_text(encoding='utf8'))
schema = read_json('input/READ_RECEIPT_SCHEMA.json')
assert len(by_sha)==len(q)==2608
assert len(receipts)==len(notes)==8
assert [x['sha256'] for x in receipts]==[x['sha256'] for x in q[:8]]
assert len(deliveries)==len(acks)==26
assert len({(x['sha256'],x['start'],x['end']) for x in deliveries})==26
assert len({x['sha256'] for x in receipts})==8
schema_validation = 'Draft202012Validator'
try:
    from jsonschema import Draft202012Validator
    validator = Draft202012Validator(schema)
except ImportError:
    validator = None
    schema_validation = 'jsonschema unavailable; explicit contract checks performed, not full JSON Schema evaluation'

for receipt in receipts:
    sha=receipt['sha256']
    item=by_sha[sha]
    if validator:
        validator.validate(receipt)
    assert set(schema['required'])<=set(receipt)
    assert receipt['source_commit']==SOURCE
    assert receipt['canonical_content_id']==sha
    assert receipt['bytes']==item['bytes']
    assert receipt['logical_paths']==item['logical_paths']
    assert receipt['reader']=={'id':'reader_B','mode':'CURRENT_FULL_READ'}
    assert receipt['status']=='FULL_READ'
    assert receipt['coverage']['complete'] and receipt['coverage']['eof_reached']
    aa=[x for x in acks if x['sha256']==sha]
    dd=[x for x in deliveries if x['sha256']==sha]
    assert receipt['coverage']['intervals']==[[x['start'],x['end']] for x in aa]
    assert len(aa)==len(dd)
    pos=1
    for a,d in zip(aa,dd):
        assert a['start']==d['start']==pos and a['end']==d['end']
        assert a['bytes']==d['bytes']==item['bytes']
        assert a['total_lines']==d['total_lines']
        assert a['eof']==d['eof']
        pos=a['end']+1
    assert pos==aa[-1]['total_lines']+1 and aa[-1]['eof']
    p=(W/receipt['summary_path']).resolve()
    assert p.is_relative_to(R/'summaries') and p.stat().st_size>300

read_hashes={x['sha256'] for x in receipts}
assert len(inventory)==2608 and len(remaining)==2600 and len(attempted)==8
assert {x['sha256'] for x in remaining}==set(by_sha)-read_hashes
assert [x['sha256'] for x in remaining]==[x['sha256'] for x in q[8:]]
for row in remaining:
    assert row['status']=='UNREAD' and row['classification']=='NEEDS_CLASSIFICATION'
    assert row['read_intervals']==[] and row['summary_path'] is None
assert len(manifest)==sum(len(x['logical_paths']) for x in q)==2837
assert sum(x['status']=='FULL_READ' for x in manifest)==10
assert sum(x['status']=='UNREAD' for x in manifest)==2827
assert sum(x['bytes'] for x in receipts)==252786
assert sum(x['bytes'] for x in remaining)==309556016
line_count=sum(sum(b-a+1 for a,b in x['coverage']['intervals']) for x in receipts)
assert line_count==4975

at=datetime.now(timezone.utc).isoformat()
stats={'assigned_unique_contents':2608,'assigned_logical_paths':2837,'assigned_unique_bytes':309808802,
       'current_full_read_unique_contents':8,'current_full_read_logical_paths':10,'current_full_read_bytes':252786,
       'current_full_read_lines':line_count,'completed_source_deliveries':26,'partial_unique_contents':0,
       'unread_unique_contents':2600,'unread_logical_paths':2827,'unread_unique_bytes':309556016,
       'known_math_unique_contents_read':8,'total_math_unique_contents':'UNKNOWN_NOT_ALL_CLASSIFIED',
       'needs_classification_unique_contents':2600,'non_math_exclusions':0,'reused_prior_receipts':0,
       'queue_duplicate_aliases':229,'covered_duplicate_aliases':2,'observed_missing_attempts':0,
       'observed_truncated_outputs':0,'unattempted_staged_availability':'NOT_CHECKED',
       'native_review_returns_read':0}
validation={'at':at,'passed':True,'schema_validation':schema_validation,
            'checks':['Queue retained in full with exact remaining hash/path/byte inventory',
                      'All eight receipts match source queue identity and aliases',
                      'Every read interval matches delivery; no overlap, gap, missing EOF or duplicate source delivery',
                      'Specific manual nonempty summary exists for each full-read source',
                      'Receipt/unique/logical/partial/remaining counts reconcile',
                      'All unread contents remain unclassified; no extension-based exclusion'],
            'limits':['Structural validation does not itself establish reading or mathematical correctness',
                      'Original review returns and external dependencies were not independently inspected',
                      'Source integrity was checked by read_staged.py before each delivery; this script does not reopen corpus files'],
            'statistics':stats}
if '--validate-only' in sys.argv:
    print(json.dumps(validation,ensure_ascii=False))
    raise SystemExit(0)

fields=['claim_id','dimension','original_statement_path','complete_proof','dependencies','frozen_hash',
        'native_run','native_verdict','evidence_level','accepted_scope','current_usable_scope','first_gap','summary_path']
with (R/'CLAIM_STATUS_MAP.csv').open('w',encoding='utf8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields)
    writer.writeheader()
    for note in notes:
        item=q[note['queue_position']-1]
        writer.writerow({'claim_id':note['claim_id'],'dimension':item['dimension'],
            'original_statement_path':item['representative'],
            'complete_proof':'NO_PROOF_IN_PROBLEM_FILE' if note['queue_position']==1 else 'SOURCE_TEXT_FULLY_READ; proof validity not reverified',
            'dependencies':' | '.join(note['dependencies']),'frozen_hash':item['sha256'],
            'native_run':'UNKNOWN_NOT_READ','native_verdict':note['review'],'evidence_level':note['evidence'],
            'accepted_scope':'NOT_REBOUND_TO_ORIGINAL_REVIEW',
            'current_usable_scope':note['hypotheses']+'; '+note['utility'],
            'first_gap':note['first_gap'],'summary_path':f"results/staged_002/summaries/{item['sha256']}.md"})

next_item=q[8]
first_arrow='Assigned unique-content reading -> FULL_READ_COMPLETE: queue position 9 and all later contents remain unread.'
status={'task_id':'RETHLAS_CB_POST_PHAROS_20261024','role':'reader_B','problem_id':'reader_B_staged_002',
        'source_commit':SOURCE,'at':at,'verdict':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE',
        'RH_MODE':'RETHLAS_ONLY','history_visibility':'assigned queue plus local task/receipt/dispatch contracts',
        'full_read_complete':False,'finite_pass_finished':False,'stopped_at_real_boundary':True,
        'reading_order':'single sequential prefix of original queue, positions 1-8; no restarted pass',
        'boundary':{'kind':'FINITE_CONTEXT_CAPACITY','description':'The fixed 309808802-byte queue exceeds this finite single-role context. After eight substantive source reads, close at EOF and preserve the entire remainder within the available context; no automatic restart or new role.','permission_denial_on_staged_inputs':False,'quota_rejection_observed':False,'numeric_token_limit':'NOT_EXPOSED'},
        'statistics':stats,'first_open_arrow':first_arrow,
        'next_unread':dict(next_item,queue_position=9,next_line=1),
        'remaining_inventory':'results/staged_002/REMAINING_INVENTORY.jsonl',
        'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra',
        'actual_model_pair':'NOT_INDEPENDENTLY_EXPOSED_TO_ROLE; no fallback invoked',
        'usage':{'current_reader_context':'used','additional_model_calls':0,'subagents':0,'native_verifications':0,'token_usage':'UNKNOWN','money_usage':'UNKNOWN'},
        'observed_native_capabilities':['memory_init','memory_append','branch_update'],
        'actions':{'Goal_created_or_modified':False,'Pharos_invoked':False,'WSL_UNC_retried':False,'escalation_requested':False,'new_math_research_started':False,'archived_scripts_executed':False,'other_projects_contacted':False,'external_search_run':False,'canonical_control_modified':False,'prior_results_modified':False,'Lean':'NOT_RUN','Horizon':'NOT_RUN'},
        'process_scope':{'owned_persistent_processes_started':0,'owned_native_jobs_in_flight':0,'old_goal_state':'NOT_QUERIED; outside current reading-only scope'},
        'preservation':'All newly written output files are under results/staged_002; requested native memory is under memory/reader_B_staged_002. Previous results were neither edited nor deleted.',
        'review_caution':'Two covered contents retain author/pending-gate wording; one alias says native_accepted. Actual eventual native verdicts are UNKNOWN because original returns were not read.',
        'mathematical_promotions':[],
        'original_problem_status':'No original uniqueness proof or exact original counterexample established by this reading role.'}
save('FINAL_READ_STATUS.json',status)
save('VALIDATION_LOG.json',validation)
save('STATE_DELTA.json',{'verdict':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE','source_commit':SOURCE,
     'canonical_updates':[],'claim_promotions':[],'new_read_receipts':8,'covered_aliases':10,
     'first_open_arrow':first_arrow,'remaining_inventory':'results/staged_002/REMAINING_INVENTORY.jsonl',
     'research_gate_passed':False,'native_memory_problem_id':'reader_B_staged_002'})

(R/'RESULT.md').write_text(f'''# reader_B staged_002 finite reading result

Verdict: CHECKPOINT

stage_outcome: READ_INCOMPLETE

Eight assigned unique mathematical contents were fully read, with 26 untruncated contiguous deliveries, 4,975 lines, 252,786 bytes, and EOF for each. Ten logical paths are covered by these eight receipts; two exact-byte aliases did not require rereading. Summaries preserve claims, hypotheses, mechanisms, dependencies, evidence levels and each source's first unresolved implication.

The original queue is still 2,608 unique contents, 2,837 logical paths and 309,808,802 unique bytes. The remaining 2,600 contents (2,827 logical paths; 309,556,016 bytes) are UNREAD and NEEDS_CLASSIFICATION. No non-text file was excluded by extension. Mathematical content total is unknown until classification finishes. No full-archive or full-math reading completion is claimed.

Boundary: finite single-role context capacity. Staged access succeeded. No quota rejection or new permission denial was observed, and no exact token limit is available. The pass stopped at an EOF boundary without restart, new role, or scope reduction; REMAINING_INVENTORY.jsonl retains every outstanding hash, byte size, extension and logical alias.

First open arrow: {first_arrow}

Next source: `{next_item['representative']}`, SHA-256 `{next_item['sha256']}`, {next_item['bytes']} bytes, next line 1.

No actual native review return was read. In particular 105d0fab9fdbe98a and 209e370a8eed8fc1 contain author-stage/pending-gate text; the latter also has an exact-byte alias named native_accepted. The eventual review statuses remain unbound. Historical acceptance references are preserved as references, never converted into a new correct verdict.

All covered corpus items are 2D. The reading establishes no 3D theorem, no original uniqueness result, no original counterexample, and no authorization to enter W1. Requested model/effort is gpt-6-astra/ultra; the runtime pair and token/money usage were not independently exposed. No additional model, verifier, Goal, Pharos, Horizon, Lean, external search, or archived computation was launched.

Receipts and coverage: READ_RECEIPTS.jsonl, READ_INTERVALS.jsonl, DELIVERED_INTERVALS.jsonl. Inventory: READ_MANIFEST.jsonl, UNIQUE_CONTENT_INVENTORY.jsonl, CLASSIFICATION_PARTIAL_LEDGER.jsonl, REMAINING_INVENTORY.jsonl. Source scope: summaries/, CLAIM_STATUS_MAP.csv, REJECTED_AND_UNFINISHED_MAP.md, CROSS_DIMENSION_TRANSFER_MAP.md, DEPENDENCY_GRAPH.mmd. Final machine state: FINAL_READ_STATUS.json and STATE_DELTA.json.

Integrity validation: VALIDATION_LOG.json checks schema/required fields, identity, complete intervals, EOF, summary existence, alias mapping and counts. It is evidence-accounting validation only, not mathematical verification. The read_staged.py helper checked source SHA-256 and bytes before each delivery. No source reread is needed to reproduce accounting: run the specified interpreter on `results/staged_002/finalize_inventory.py --validate-only` from the role workspace. CHECKSUMS.sha256 binds new result artifacts, excluding itself.

Prior error evidence and results remain untouched. OPERATIONAL_ERRORS.md records the new local helper syntax error, repaired before ledger use. All temporary shell processes exited; no persistent process or native research/verification job was started by this role. Native memory was initialized and appended under reader_B_staged_002.
''',encoding='utf8')

(R/'FULL_READ_COMPLETION.md').write_text('''# Reading gate accounting: INCOMPLETE

This filename records gate accounting and is not a completion assertion.

| Measure | Count |
| --- | ---: |
| Assigned unique contents | 2608 |
| Assigned logical paths | 2837 |
| Known mathematical contents fully read now | 8 |
| Covered logical aliases | 10 |
| Prior full-read receipts reused | 0 |
| Partially read contents at closure | 0 |
| Unread contents / NEEDS_CLASSIFICATION | 2600 |
| Non-math exclusions | 0 |
| Duplicate aliases in original queue | 229 |
| Duplicate aliases covered without rereading | 2 |
| Observed missing attempted files | 0 |
| Observed truncated source deliveries | 0 |
| Original native review returns read | 0 |

Unique classification reconciles as 8 MATH + 2600 NEEDS_CLASSIFICATION = 2608. Logical classification reconciles as 10 covered mathematical aliases + 2827 unclassified aliases = 2837. The total number of mathematical files, and availability of unattempted staged files, remain UNKNOWN. None was marked NON_MATH from its title or extension.

The finite role stopped at a context-capacity boundary after queue position 8. Every delivered source interval was explicitly acknowledged as read and completed to EOF. No prior-role receipt or summary was substituted for original bytes. READ_INCOMPLETE remains in force; the full-reading gate and any W1 transition are not satisfied. Exact remainder is in REMAINING_INVENTORY.jsonl.
''',encoding='utf8')

hash_lines=[]
for p in sorted(R.rglob('*')):
    if p.is_file() and p.name!='CHECKSUMS.sha256':
        hash_lines.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(R).as_posix())
(R/'CHECKSUMS.sha256').write_text('\n'.join(hash_lines)+'\n',encoding='utf8')
print(json.dumps({'validation_passed':True,'schema_validation':schema_validation,'statistics':stats,'checksummed_files':len(hash_lines),'final_status':'results/staged_002/FINAL_READ_STATUS.json'},ensure_ascii=False))
