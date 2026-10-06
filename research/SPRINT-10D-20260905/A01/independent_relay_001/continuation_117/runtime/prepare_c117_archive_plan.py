from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117'); R=A.parent; H=A/'runtime/publication'; G=R/'continuation_097/native/generation'
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
def add(src,dest,scope):
 b=src.read_bytes()
 rows.append({'source':str(src),'archive':'dependencies/'+dest,'bytes':len(b),'sha256':sha(b),'scope':scope})
old=G/'inputs/c117/C116'
for name in ['A002_COMPLETE_RESPONSE.md','A_NOTES_AND_CORRECTIONS.md','C095_analytic_foundations.tex','C095_central.tex','C095_certificate.tex','C095_infinite_inverse.tex','C105_PROOF.md','C105_STATEMENT.md','C110_CENTER_REPAIR.md','C111_PROOF.md','C111_STATEMENT.md','C112_OFF_ZERO_PDE.md','SHARED_FAMILY.md','DEPENDENCY_SCOPE_OLD.md','INPUT_SOURCE_BINDINGS.json']:
 add(old/'topology_T021/review_packet001'/name,'old_physical_proofs/'+name,'Used frozen source/forward/real-response/tail/transport or exact old-domain prerequisite; no old verdict imported and no certificate replay.')
for name in ['RESULT.md','RESUME.md','topology_T021/ERRATA_AND_SCOPE_QUALIFICATION.md','topology_T021/ACTUAL_AUGMENTED_SEED_FAMILY.md','topology_T021/AUGMENTED_RESPONSE_AND_CONTROL_DRIFT.md','topology_T021/review_packet001/B003.md','topology_T021/review_packet001/A005.md','topology_T021/review_packet001/LEAD002.md']:
 add(old/name,'C116/'+name,'Mandatory predecessor discovery/scope/correction; specified feedback failure not generalized to free-control continuation.')
for role,validation in [('R1','INPUT_HASH_VALIDATION.json'),('R2','INPUT_VALIDATION.json')]:
 for name in ['FIRST_REPORT.md','READ_SCOPE.md','REQUEST_RECORD.json',validation]:
  add(old/'topology_T021/reviews'/role/name,'C116/reviews/'+role+'/'+name,'Historical literal independent report/read/byte-binding; not a current C117 review or mathematical verdict.')
c111=R/'continuation_111/topology_T016/packet001'
for name in ['DEPENDENCIES.md','REPRODUCTION.md','SOURCE_BINDINGS.json','CHECKSUMS.sha256','code/C095_CERT.json','code/determinant_derivative_001.js','code/recurrence_trial_002.js','code/trial_core_002.js','outputs/DETERMINANT_DERIVATIVE_001.txt','outputs/RECURRENCE_TRIAL_002.txt','dependencies/C095_seed_interval.py','dependencies/C105_B_SEED.md']:
 add(c111/name,'C111/'+name,'Original supporting complete-tail/finite-dual certificate source or returned evidence, copied without replay or renewed acceptance; source reading scope is separately recorded.')
f=H/'DEPENDENCY_COPY_PLAN.json';assert not f.exists()
f.write_text(json.dumps({'schema':'c117-targeted-dependency-copy-plan-v1','baseline':'2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6','files':rows,'full_primary_old_proofs':'Selected exact frozen proofs and required predecessor evidence; no new carrying theorem or blanket historical verdict','omitted_noncarrying':'No C064, old terminal manuscript, compact-return degree, full C107 corpus or unused current-input files; index/ancestry navigation not elevated to dependencies','semantics':'A hash/copy is not a semantic FULL read or a revalidation. No old source amended.'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'selected_dependencies':len(rows),'plan_only':True,'Goal_or_remote_actions':False}))

