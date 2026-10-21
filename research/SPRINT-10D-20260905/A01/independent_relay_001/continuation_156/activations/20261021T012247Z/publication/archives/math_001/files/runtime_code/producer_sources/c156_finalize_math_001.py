from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
R=A/'runtime';O=A/'native/generation/results/c156';P=O/'review_001';F=O/'final_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
 assert not p.exists(),str(p)
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
acc=json.loads((P/'ACCEPTANCE.json').read_bytes())
assert acc['verdict']=='correct','Do not promote or finalize an unaccepted packet with this producer'
assert json.loads((R/'ROLE_REGISTRY.json').read_bytes())['native_verifications_inflight']==0
F.mkdir(exist_ok=False)
prompt=json.loads((P/'ACTUAL_PROMPT_BINDING.json').read_bytes())
result='''# C156 final mathematical checkpoint

## Outcome

CHECKPOINT. A156 is UNPROVED. No additional physical parameter region of the
original quartic homothetic family has been excluded. No counterexample,
new Xi interval, new middle reach, T_QN proof, or general CB proof is obtained.

## Strongest result of this research

For the complete actual shell eigenspace, the compressed outgoing radiation
matrix satisfies ker C=ker C*=ker A and the original unit-plane forcing
b(d) belongs to Ran C for every d. This includes singular matrices and all
multiplicities. Hence a left-null vector of this compressed matrix cannot
separate that forcing. It does NOT establish C z0=b(d) for the particular
coefficient selected by the low Hankel rows.

The same-candidate spherical calibration makes C z0=b with C nonsingular
while higher Hankel plane rows fail. It tests the method, not the quartic.
Only when rho Rmax<r_* does the paid outer-layer representation justify the
complete wall series for C z0-b; FT.24 gives its complete omitted-tail bound.
No strict signed lower bound for the actual quartic residual was proved.

## Evidence and novelty

The distinct native run RUN_ID returned correct for the frozen S1--S5
packet. This is RETHLAS_VERIFIED_NONFORMAL for the precise mechanism and
representation statements, not acceptance of A156. The physical equivalence,
rank, Green and radiation formulas are reused or standard preparation.
The research contribution is the exact limitation of the proposed compressed
test and its correctly restricted same-candidate correlation. No worldwide
novelty or new physical exclusion is claimed. No Lean/Horizon proof ran.

The first Rellich attempt, full polynomial volume correction, rejected
whole-inner-wall Taylor integration, and unsuccessful Python alias execution
remain preserved. Node/BigInt performed finite exact algebra only.

## First unproved arrow and unique next decision

For the ORIGINAL complete surviving block and prescribed unit plane, prove
low-block incompatibility or show B_(N,M] z0-c_(N,M] != 0 for an actual finite
M>N, with the same z0 and complete physical/tail control on a declared range.
Neither C's rank nor its radiation positivity supplies this arrow.

Recommendation: stop expanding the compressed radiation annihilator and
concentrate any separately authorized next study on strict separation by the
uncompressed physical Hankel rows at the same complete-block candidate.
No next round is dispatched by this checkpoint.

## Preserved history

C155's exact exclusions remain unchanged; the open endpoint is not added.
The old Xi interval is still [b,b+s_tr], s_tr=min(s0,mu_src/(4 M1)), C0!=0.
No new middle is obtained. Old Goal remains read-only; its final observation
and all owned process closures are recorded in the separate terminal receipt.

## Fixed proof objects

../review_001/STATEMENT.md -- exact accepted scoped statement.
../review_001/PROOF.md -- full frozen proof, with complete carrying bodies.
../review_001/DEPENDENCIES.md and DEPENDENCY_BINDINGS.json -- scope and sources.
../review_001/NATIVE_VERIFICATION.json and ACCEPTANCE.json -- actual return.
../review_001/ACTUAL_PROMPT_BINDING.json -- raw versus newline-normalized binding.
../FOLLOWTHROUGH_RADIATION_DUAL.md -- direct reading of FT.1--FT.9.
../FIRST_UNPROVED.md -- sole first open main-target arrow.

Private publication and raw-byte readback are separate operational evidence;
uploading does not change the mathematical verdict.
'''.replace('RUN_ID',acc['native_run_id'])
(F/'RESULT.md').write_text(result,encoding='utf8',newline='\n')
state={'at':now(),'activation_id':'C156_20261021T012247Z','status':'CHECKPOINT',
 'evidence_level':acc['evidence_level'],'native_run_id':acc['native_run_id'],'verdict':acc['verdict'],
 'accepted_scope':acc['accepted_if_correct'],'not_accepted':acc['not_accepted'],
 'A156':'UNPROVED','new_physical_exclusion':False,'homothetic_family':'UNRESOLVED',
 'T_QN':'UNRESOLVED','general_CB':'UNRESOLVED','new_middle':False,
 'Xi':'[b,b+s_tr], s_tr=min(s0,mu_src/(4 M1)); C0!=0; unchanged',
 'first_unproved':'Strict finite original Hankel residual at the same low-compatible z0, or low-block incompatibility.',
 'formalization':'NONE','world_novelty_claim':False,'continued_research_dispatched':False,
 'actual_request_fields_raw_equal':True,'saved_native_prompt_raw_equal':prompt['raw_byte_equal'],
 'saved_native_prompt_normalized_equal':prompt['normalized_equal'],
 'author_files_unchanged':True,'old_goal_mutated':False}
save(F/'STATE_DELTA.json',state)
save(O/'DECISION.json',state)
(F/'RESUME.md').write_text('''# C156 recovery point

This activation is closing at a scoped mathematical CHECKPOINT, not resuming
any old Goal. A156 remains unproved. Read final_001/RESULT.md, the exact native
acceptance, FOLLOWTHROUGH_RADIATION_DUAL.md, and FIRST_UNPROVED.md.

Do not restart the completed author or automatically begin C157. Any new
research requires a new authorization. Current native author was stopped
before independent review. The subsequent operational receipt records actual
review/controller/watchdog/archiver exit and the unchanged paused Goal.

Reused dependencies retain their immutable source commits and all prior
wrong/repair/correct evidence. C064, main, PR91, canonical/control, old fork
and unrelated projects are not modified. No unknown strict nonzero residual,
complex continuation defect or new transport interval may be inherited.
''',encoding='utf8',newline='\n')
rows=[]
for p in sorted(P.rglob('*')):
 if p.is_file():raw=p.read_bytes();rows.append({'path':p.relative_to(O).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
for p in sorted(F.rglob('*')):
 if p.is_file():raw=p.read_bytes();rows.append({'path':p.relative_to(O).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
save(F/'FINAL_ARTIFACT_BINDINGS.json',{'at':now(),'objects':rows,'self_hash_excluded':True})
(F/'CHECKSUMS.sha256').write_text(''.join(r['sha256']+'  '+r['path']+'\n' for r in rows),encoding='utf8',newline='\n')
binding={'at':now(),'producer':str(Path(__file__)),'sha256':sha(Path(__file__).read_bytes()),'math_result':state,'frozen_object_count':len(rows)}
save(R/'FINAL_MATH_BINDING_AUDIT.json',binding)
print(json.dumps({'status':'CHECKPOINT','native_verdict':acc['verdict'],'native_run_id':acc['native_run_id'],'new_physical_exclusions':0,'objects':len(rows)}))
