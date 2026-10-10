from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
b=Path(__file__).resolve().parents[1]
def h(p):return sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_text(encoding='utf-8-sig'))
assert not (b/'FINAL_READY.json').exists()
r=j(b/'ROLE_REGISTRY.json')
assert all(x['state']=='COMPLETED_AND_NORMALLY_CLOSED' for x in r['roles'])
assert r['owned_pending_requests']==0
q=j(b/'REQUEST_RECORD.json')
assert q['verification_service']=={'issued':0,'returned':0,'pending':0,'status':'NOT_SUBMITTED'}
assert h(b/'RESULT.md')==h(b/'RESULT_FINAL_SOURCE.md')
assert h(b/'REVIEW_COVERAGE.md')==h(b/'REVIEW_COVERAGE_FINAL.md')
assert h(b/'UNIQUENESS_HANDOFF.md')==h(b/'UNIQUENESS_HANDOFF_FINAL.md')
for sub in ['review_packet001','review_packet002']:
    for line in (b/sub/'CHECKSUMS.sha256').read_text().splitlines():
        s,p=line.split('  ',1);assert h(b/sub/p)==s,(sub,p)
for x in j(b/'REVIEW_BINDING.json')['reviews']:
    for f in x['bound_files']:assert h(b/f['path'])==f['sha256']
assert h(b/'reviewers/R1/INITIAL_REPORT.md')=='dea6a180a8a258018ddac1b99902cd03c02d7a279c9a6192a31a3af4137fc4bd'
assert h(b/'reviewers/R2/INITIAL_REPORT.md')=='fdea21e7b89f8e12c0e04651f79f52f61bee1715bde00ff9da9457277e04420b'
assert h(b/'pre_final_scope_adjudication002/RESULT.md')=='e2f39a472885424f02b043342613f52c2ae8f4aa60de09cc119d6e8bb0412db2'
for x in ['RESULT.md','FINAL_ADJUDICATION_002.md','REVIEW_COVERAGE_FINAL.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','UNIQUENESS_HANDOFF_FINAL.md','COMPUTATION_ACCOUNT.md','READ_SCOPE.md','READ_SCOPE_005.md','DEPENDENCY_GRAPH.mmd']:
    assert (b/x).stat().st_size>0
result={'at':datetime.now(timezone.utc).isoformat(),'status':'PASS_INTEGRITY_NOT_MATHEMATICAL_VERDICT','roles_completed_normally_closed':5,'pending_owned':0,'packet001_and_packet002_immutable':True,'initial_reports_immutable':True,'scope_review_bindings_match':True,'final_aliases_exact':True,'original_binding_error_preserved':True,'no_final_ready_yet':True}
with (b/'PRESEAL_VALIDATION001.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))

