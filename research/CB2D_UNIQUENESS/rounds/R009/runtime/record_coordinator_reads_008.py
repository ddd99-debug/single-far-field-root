from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
expected={
'results/frozen/R1_COVARIANCE_REVIEW_004/FIRST_REPORT_004.md':'86d9c7e6c47edc3aec2d17a895661de533f9332c3f96c3012d3df7dbeddbc90f',
'results/frozen/R1_COVARIANCE_REVIEW_004/PERSONAL_RECONSTRUCTION_004.md':'b67a4c75916f02d7bb95e255dbe74267543e94e9e78764473c2b9f804e216b6d',
'results/frozen/R1_COVARIANCE_REVIEW_004/RESULT_004.md':'4e8b072caf67fefa61a8fd88501e26fc76a44006d0188496c46fa599be805b5e',
'native/R2/results/R009_R2/FIRST_REPORT_004.md':'2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14'}
rows=[]
for rel,sha in expected.items():
 b=(ROOT/rel).read_bytes();assert hashlib.sha256(b).hexdigest()==sha
 rows.append({'path':rel,'bytes':len(b),'sha256':sha,'scope':'Full visible text read by outer coordinator. R1 reconstruction reread in full after final freeze. R2 first report has its own immutable freeze but reviewer stage is still running.','independent_acceptance':'No new independent acceptance is conferred by coordinator reading; retain each review exact scope and additions.'})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows}
with (ROOT/'results/coordinator/READ_LEDGER_008.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_texts':len(rows)}))
