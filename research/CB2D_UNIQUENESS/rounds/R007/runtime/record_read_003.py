from pathlib import Path
import json, hashlib, datetime
R=Path(__file__).resolve().parents[1]
paths=[
 'results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md',
 'results/frozen/C_002/C002_ACTUAL_SOURCE_ATTACK.md',
 'reviews/challenge/C_first_002/CHALLENGE_FIRST_REPORT_002.md',
 'results/frozen/R1_REFERENCE_002/FIRST_REPORT_002.md',
 'results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md',
 'results/frozen/MAIN_002/CONFLUENCE_001.md',
 'results/frozen/A_RESPONSE_003/A003_QUALIFIED_COMPARISON_ADDENDUM.md',
 'results/frozen/A_RESPONSE_003/A003_REVIEW_RESPONSE.md',
 'native/C/results/R007_C/SOURCE_THEOREM_FIRST_REPORT_003.md',
 'native/C/results/R007_C/SOURCE_ROUTE_ASSESSMENT_003.md',
]
rows=[]
for rel in paths:
 b=(R/rel).read_bytes()
 rows.append({'path':rel,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),
              'read_scope':'full body, sections/delta where necessary; truncated combined output supplemented by full missing tail',
              'native_author_note_may_still_be_packaging':rel.endswith('SOURCE_ROUTE_ASSESSMENT_003.md')})
p=R/'delivery/COORDINATOR_READ_LEDGER_003.json'
assert not p.exists()
p.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'reader':'outer coordinating agent, distinct from original mathematical main',
 'scope':'mathematical synthesis preparation; not an independent acceptance verdict',
 'files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'recorded_full_bodies':len(rows)}))
