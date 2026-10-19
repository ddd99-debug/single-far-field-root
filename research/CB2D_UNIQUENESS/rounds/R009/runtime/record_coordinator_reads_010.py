from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
items=[
('results/frozen/MAIN_004/PERSONAL_CONFLUENCE_004.md','953f8f8eb560e452212afdf0370a0071662a9711f2105e4e4585e6e42d2625a5','Full preseal read in READ_LEDGER_009; final frozen bytes identical.'),
('results/frozen/MAIN_004/RESULT_004.md','7c50cf13be0d0f3e91e34de6c60e8d6c2c143263ed0b28ef4999a78d72857260','Full preseal result read; final frozen bytes identical.'),
('results/frozen/MAIN_004/DEPENDENCIES_004.md','482eb7b051b721a33db8d93ee3e18ad694788e2f52523c5f9f04c4cf422c1ec3','Full frozen text read.'),
('results/frozen/R2_TRANSPORT_REVIEW_004/PERSONAL_RECONSTRUCTION_004.md','80e27493b8b1e95d4c1d539701e41ed43ca0dad3662af4800b7f17dc6a5e0546','Full preseal read in READ_LEDGER_009; final frozen bytes identical.'),
('results/frozen/R2_TRANSPORT_REVIEW_004/FIRST_REPORT_004.md','2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14','Full immutable first report read in READ_LEDGER_008; unchanged.'),
('results/frozen/R2_TRANSPORT_REVIEW_004/REVIEWER_SUPPLEMENT_004.md','a8d21e7da724e7a4d368780b4a7bab1492a4106d890f03fe1b82a13ca4af0fa6','Full preseal text read with same byte-snapshot hash; final frozen bytes identical. Reviewer addition is not independently re-reviewed.'),
('results/frozen/R2_TRANSPORT_REVIEW_004/RESULT_004.md','a5a928bdf898482c2a803f00b736369c5e619e2ff599aa21b73f854425fcf98b','Full frozen text read.')]
rows=[]
for rel,sha,scope in items:
 b=(ROOT/rel).read_bytes();assert hashlib.sha256(b).hexdigest()==sha
 rows.append({'path':rel,'bytes':len(b),'sha256':sha,'scope':scope,'independent_acceptance':False})
with (ROOT/'results/coordinator/READ_LEDGER_010.json').open('x',encoding='utf-8') as f:json.dump({'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows},f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'frozen_objects_covered':len(rows)}))
