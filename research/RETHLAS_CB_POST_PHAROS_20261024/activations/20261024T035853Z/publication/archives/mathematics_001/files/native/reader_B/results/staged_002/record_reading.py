"""Ledger administration only. Never opens staged corpus or runs archived code.

ack is an explicit reader attestation, not an inference from delivery.
finish requires a manually written summary and contiguous reader attestations.
"""
from pathlib import Path
import json, sys, hashlib
from datetime import datetime, timezone

R = Path(__file__).resolve().parent
W = R.parent.parent
SOURCE = '4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f'
Q = json.loads((W / 'input/QUEUE.json').read_text(encoding='utf8'))
BY_SHA = {x['sha256']: x for x in Q}

def records(name):
    p = R / name
    return [json.loads(s) for s in p.read_text(encoding='utf8').splitlines() if s] if p.exists() else []

def append(name, row):
    with (R / name).open('a', encoding='utf8', newline='\n') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')

def write_rows(name, rows):
    (R / name).write_text(''.join(json.dumps(x, ensure_ascii=False)+'\n' for x in rows), encoding='utf8')

def refresh():
    receipts = {x['sha256']: x for x in records('READ_RECEIPTS.jsonl')}
    acks = records('READ_INTERVALS.jsonl')
    deliveries = records('DELIVERED_INTERVALS.jsonl')
    rows = []
    for i, x in enumerate(Q, 1):
        sha = x['sha256']
        a = [r for r in acks if r['sha256'] == sha]
        d = [r for r in deliveries if r['sha256'] == sha]
        receipt = receipts.get(sha)
        rows.append(dict(x, queue_position=i, source_commit=SOURCE,
            canonical_content_id=sha,
            classification='MATH' if a or receipt else 'NEEDS_CLASSIFICATION',
            status='FULL_READ' if receipt else ('PARTIAL' if a else 'UNREAD'),
            reader='reader_B' if a else None,
            read_intervals=[[r['start'],r['end']] for r in a],
            eof_reached=any(r['eof'] for r in a),
            delivered_intervals=[[r['start'],r['end']] for r in d],
            summary_path=receipt['summary_path'] if receipt else None,
            classification_reason='Explicit reader inspection of source mathematical content' if a or receipt else 'Not inspected; extension and title do not establish classification',
            repository_path=None,
            repository_path_note='Not supplied by the assigned queue; logical aliases retained without invented repository binding'))
    write_rows('CLASSIFICATION_PARTIAL_LEDGER.jsonl', [x for x in rows if x['delivered_intervals'] or x['read_intervals'] or x['status']=='FULL_READ'])
    write_rows('UNIQUE_CONTENT_INVENTORY.jsonl', rows)
    write_rows('REMAINING_INVENTORY.jsonl', [x for x in rows if x['status']!='FULL_READ'])
    logical = []
    for row in rows:
        for alias in row['logical_paths']:
            logical.append(dict(row, logical_path=alias))
    write_rows('READ_MANIFEST.jsonl', logical)
    print(json.dumps({'unique_assigned':len(Q),'logical_assigned':len(logical),'full_read':len(receipts),'partial':sum(r['status']=='PARTIAL' for r in rows),'unread':sum(r['status']=='UNREAD' for r in rows),'full_read_bytes':sum(x['bytes'] for x in receipts.values()),'total_assigned_bytes':sum(x['bytes'] for x in Q)}))

cmd = sys.argv[1]
if cmd == 'ack':
    sha, start, end = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    matches = [x for x in records('DELIVERED_INTERVALS.jsonl') if x['sha256']==sha and x['start']==start and x['end']==end]
    assert matches, 'Cannot attest an interval without its actual delivery metadata'
    assert not any(x['sha256']==sha and x['start']==start and x['end']==end for x in records('READ_INTERVALS.jsonl')), 'Duplicate acknowledgment'
    d = matches[-1]
    append('READ_INTERVALS.jsonl', dict(d, delivery_not_reading=False, reader='reader_B',mode='CURRENT_FULL_READ',attested_at=datetime.now(timezone.utc).isoformat(),attestation='Reader actually inspected the complete untruncated tool output for this exact interval'))
    print('Acknowledged', sha, start, end)
elif cmd == 'finish':
    sha = sys.argv[2]
    x = BY_SHA[sha]
    assert not any(r['sha256']==sha for r in records('READ_RECEIPTS.jsonl')), 'Receipt exists'
    a = sorted([r for r in records('READ_INTERVALS.jsonl') if r['sha256']==sha],key=lambda r:r['start'])
    pos = 1
    for r in a:
        assert r['start']==pos, 'Gap or overlap in read coverage'
        pos=r['end']+1
    assert a and a[-1]['eof'] and pos==a[-1]['total_lines']+1
    summary = R/'summaries'/f'{sha}.md'
    assert summary.exists() and summary.stat().st_size>300, 'Manual substantive summary required'
    append('READ_RECEIPTS.jsonl', {'source_commit':SOURCE,'canonical_content_id':sha,'logical_paths':x['logical_paths'],'sha256':sha,'bytes':x['bytes'],'reader':{'id':'reader_B','mode':'CURRENT_FULL_READ'},'coverage':{'unit':'lines','interval_convention':'1-based inclusive','intervals':[[r['start'],r['end']] for r in a],'eof_reached':True,'complete':True,'batch_receipts':['results/staged_002/READ_INTERVALS.jsonl','results/staged_002/DELIVERED_INTERVALS.jsonl']},'status':'FULL_READ','summary_path':str(summary.relative_to(W)).replace('\\','/'),'claim_evidence_status':sys.argv[3:],'limitations':['Historical source reading only; no new proof verification or computation.','Referenced dependencies are not covered unless separately receipted.','Requested gpt-6-astra/ultra; runtime pair not independently visible.']})
    refresh()
elif cmd == 'refresh':
    refresh()
else:
    raise SystemExit('Use ack SHA START END, finish SHA EVIDENCE..., or refresh')
