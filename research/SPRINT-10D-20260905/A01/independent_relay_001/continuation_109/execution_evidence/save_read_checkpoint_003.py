"""Freeze exact root-read checkpoints; not another independent mathematical verdict."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace']);P=G/'results/c018_topology/T014'
paths=[
'packet01/STATEMENT.md','packet01/PROOF.md','packet01/DEPENDENCIES.md','packet01/priors/C037_A.md',
'packet02/STATEMENT.md','packet02/PROOF.md','packet02/DEPENDENCIES.md','packet02/priors/C037_A.md',
'reviews/R1/FIRST_REPORT.md','reviews/R2/FIRST_REPORT.md','reviews/R1/PACKET02_ADDENDUM.md','reviews/R2/PACKET02_ADDENDUM.md',
'reviews/R1/PACKET02_EXPOSURE.md','reviews/R2/PACKET02_EXPOSURE.md',
'verification01/ACTUAL_ARGUMENTS.json','verification01/ACTUAL_RETURN.json',
'ACTUAL_CORE_SOURCE_AND_STEP.md','CLAIM_DIFFERENCE.md','READ_SCOPE_AND_PREDECESSORS.md',
'ATTEMPTS_AND_REPAIRS.md','GAUGED_DTN_AND_CRITICAL_COLLAR.md','ROUTE_SELF_REVIEW.md','COMPUTATION_ACCOUNT.md','REQUEST_RECORD.md','ROLE_REGISTRY.json',
'lead/PACKET02_CHANGE_RECORD.md','lead/PRE_SERVICE_ADJUDICATION.md'
]
rows=[]
for rel in paths:
    raw=(P/rel).read_bytes()
    rows.append({'path':rel,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'read_scope':'FULL current theorem/proof or scoped report/metadata; proof of binding is distinct from mathematical acceptance.'})
d={'schema':'c109-root-read-checkpoint-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'read_across_context_compactions':True,'current_files':rows,'carrying_object':'packet02 exact five-conclusion complex outgoing forward theorem only','historical_read_limit':'Complete C037 comparator, used C095 foundational gauge/Green/normal blocks, C105 Parts I-X used core/branch arguments; old embedded certificates and all public papers were not re-audited. Source alias possession is not a FULL label.','independence':'Root and native lead are author/scope adjudicators. First nonauthor reports were frozen independently; packet02 addenda are explicitly outcome-aware.','scope':'No new actual original-p pair, near-root, zero-control range or real core inverse; NOT_FORMALIZED.'}
dst=A/'runtime/ROOT_READ_CHECKPOINT_003.json';assert not dst.exists();dst.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'read_objects':len(rows),'theorem_sha256':rows[4]['sha256'],'scope':'forward tool only'}))
