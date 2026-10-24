"""Bookkeeping only: no corpus access, no mathematical computation or model calls.
Receipts require a human/model-written assessment explicitly attesting actual reading.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, sys

R = Path(__file__).resolve().parent
W = R.parent.parent
Q = {x['sha256']: x for x in json.loads((W/'input/QUEUE.json').read_text(encoding='utf-8'))}
sha = sys.argv[1]
x = Q[sha]
a = json.loads((R/'assessments'/f'{sha}.json').read_text(encoding='utf-8'))
assert a['actually_read_full_untruncated'] is True
summary = R/'summaries'/f'{sha}.md'
assert len(summary.read_text(encoding='utf-8').strip()) > 150
deliveries = [json.loads(s) for s in (R/'DELIVERED_INTERVALS.jsonl').read_text(encoding='utf-8').splitlines()]
ds = [d for d in deliveries if d['sha256'] == sha]
assert ds and all(d['bytes'] == x['bytes'] for d in ds)
intervals = a['read_intervals']
assert all(any(d['start'] == lo and d['end'] == hi for d in ds) for lo,hi in intervals)
cursor = 1
for lo,hi in intervals:
    assert lo == cursor and hi >= lo
    cursor = hi+1
assert cursor-1 == ds[-1]['total_lines'] and ds[-1]['eof']
receipt_path = R/'READ_RECEIPTS.jsonl'
existing = [json.loads(s) for s in receipt_path.read_text(encoding='utf-8').splitlines()] if receipt_path.exists() else []
assert not any(e['sha256'] == sha for e in existing), 'duplicate receipt'
receipt = {
    'source_commit':'4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f',
    'canonical_content_id':'sha256:'+sha,
    'logical_paths':x['logical_paths'], 'sha256':sha, 'bytes':x['bytes'],
    'reader':{'id':'reader_A','mode':'CURRENT_FULL_READ','prior_receipt_path':None},
    'coverage':{'unit':'lines','intervals':intervals,'eof_reached':True,'complete':True,
        'batch_receipts':['results/staged_002/DELIVERED_INTERVALS.jsonl#sha256='+sha],
        'interval_convention':'one-based inclusive','covered_bytes':x['bytes']},
    'status':'FULL_READ','summary_path':'results/staged_002/summaries/'+sha+'.md',
    'claim_evidence_status':a['claim_evidence_status'],
    'limitations':a['limitations'], 'at_utc':datetime.now(timezone.utc).isoformat(),
    'classification':a['classification'], 'content_dimension':a['content_dimension'],
    'assessment_path':'results/staged_002/assessments/'+sha+'.json'}
with receipt_path.open('a',encoding='utf-8') as f:
    f.write(json.dumps(receipt,ensure_ascii=False)+'\n')
event = {'sha256':sha,'representative':x['representative'],'classification':a['classification'],
    'classification_reason':a['classification_reason'],'status':'FULL_READ','read_intervals':intervals,
    'total_lines':ds[-1]['total_lines'],'eof_reached':True,'summary_path':receipt['summary_path'],
    'content_dimension':a['content_dimension'],'queue_dimension':x['dimension'],
    'claim_evidence_status':a['claim_evidence_status'],'first_gap':a['first_gap'],'at_utc':receipt['at_utc']}
with (R/'CLASSIFICATION_PARTIAL_EVENTS.jsonl').open('a',encoding='utf-8') as f:
    f.write(json.dumps(event,ensure_ascii=False)+'\n')
print(json.dumps({'registered':sha,'lines':cursor-1,'bytes':x['bytes'],'aliases':len(x['logical_paths'])}))
