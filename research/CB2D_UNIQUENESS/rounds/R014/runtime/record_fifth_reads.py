from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
groups={
 'MAIN004':(['results/frozen/MAIN_004/PERSONAL_CONFLUENCE_004.md'],'Full completed body reread untruncated after a combined display was truncated. New main author derivation, not independent acceptance.'),
 'P004':(['results/frozen/P_004/MAIN003_RECONSTRUCTION_004.md','results/frozen/P_004/FIRST_REPORT_004.md','results/frozen/P_004/NEW_AUTHOR_WORK_004.md'],'Complete bodies read earlier in this same R014 run. The pure-band whole-function cancellation is later P author work, not independently accepted.'),
 'R005':(['results/frozen/R_005/ACTUAL_RHS_CHALLENGE_005.md','results/frozen/R_005/FIRST_REPORT_005.md','results/frozen/R_005/READ_LEDGER_CORRECTION_005_v2.md'],'Full completed proof and first report read untruncated; raw-log availability correction retained. C003 cost only, no C004 acceptance.'),
 'C004':(['results/frozen/C_004/PERSONAL_RANGE_ATTACK_004.md','results/frozen/C_004/range_certificate_004.cjs','results/frozen/C_004/interval_core_004.cjs'],'Full carrying text and code read while author stage was finalizing. Final proof hash checked against that read version; no manual claim to read every entry of the large rational matrix, and no coordinator replay of this new certificate. Pending nonauthor reconstruction.')
}
expected='e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec'
p=ROOT/'results/frozen/C_004/PERSONAL_RANGE_ATTACK_004.md'
assert hashlib.sha256(p.read_bytes()).hexdigest()==expected,'Read final changes before recording a complete read'
out=ROOT/'runtime/COORDINATOR_FIFTH_READ_RECEIPT.json'
with out.open('x',encoding='utf-8') as f:
 json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','not_independent_mathematical_acceptance':True,'groups':{
  k:{'scope':scope,'files':[{'path':name,'bytes':(ROOT/name).stat().st_size,'sha256':hashlib.sha256((ROOT/name).read_bytes()).hexdigest()} for name in paths]}
  for k,(paths,scope) in groups.items()}},f,ensure_ascii=False,indent=2);f.write('\n')
print(str(out))
