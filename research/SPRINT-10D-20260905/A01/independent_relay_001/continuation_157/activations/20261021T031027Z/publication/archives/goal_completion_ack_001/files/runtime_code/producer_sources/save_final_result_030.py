"""Save the final human-readable C157 result after actual Goal completion."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[2];C=A/'coordinator';P=A/'publication'
state=json.loads((C/'goal_completion_001/ACTUAL_FINAL_STATE.json').read_bytes())
assert state['native_goal_status']=='complete' and state['A157']=='COMPLETE_ORIGINAL_CLOSED_BOX'
links=json.loads((C/'terminal_receipt_001/FIXED_OBJECT_INDEX.json').read_bytes())
math='b870aae0268625860d67faac331282ac61d74acd';receipt='55e63bed0d84830572bf2c2301429ed6a94b3edd'
body='''# C157 final result and actual completion

C157 A157 is **CERTIFIED_NUMERIC**, with an actual independent native
`correct` return covering the complete original closed parameter box.

For
K={x in R^3: sum_j(x_j^4+x_j^2)<1}, d=e1, p=exp(i k x1),
and r_*^2=(sqrt(5)-1)/2, the accepted theorem is

    Re U_(rho K)(r_*e2;k,e1) > 701/1000

for every rho in [19/25,77/100] and every k in [16,65/4].
Consequently the complete outer-wall residual is nonzero, so K and rho K
have different full complex far fields for that same unit plane wave.
Every resonance and multiplicity within the box is included.

The new physical step is the complete continuous response certificate:
an exact finite-source PDE approximant has a fully bounded boundary H1
error; an exterior multiplier bound and both Green terms transfer this
to the actual infinite-mode physical field. Frequency tails, inter-node
remainders, exact geometry and arithmetic errors are all retained.
The physical error is below17.5G+1.25T, with G<.002967, T<.037248,
and the finite field is strictly above.8 at the same observation.

The exact proof and accepted numerical premises are in the linked frozen
packet. These premises are binary64 round-to-nearest basic operations/sqrt,
gradual underflow, no overflow and classical real dot products with
arbitrary association/FMA as bounded. This is not a Lean proof or a formal
hardware/binary audit. Independent review rechecked all continuous bounds,
all coverage logs and rational assembly; it reran all8192 point nodes and
one complete18432-node surface stripe, not every surface node.

The verifier's MCP approval failures and its actual activation-local
upstream persistence path are recorded rather than called successful
connector requests. The returned native CLI mathematical verdict is real,
separate from those transport failures and from the root adjudication.

## Scope and the remaining arrow

There is no remaining unproved arrow within A157 under its declared
numerical premises. The whole homothetic family, T_QN and general CB
uniqueness remain UNRESOLVED. In particular, this fixed-geometry,
fixed-direction, bounded-parameter exclusion supplies no reduction of
arbitrary CB pairs to that box and no universal noncollision estimate.

Unique next decision: retain this box as excluded and stop refining its
margin. Any separately authorized next study should target actual physical
nonzero data in an explicitly identified still-uncovered range. C158 is
not started.

## Real execution and lifecycle

- Same activation: C157_20261021T031027Z.
- Provenance T0:2026-10-21T03:10:27.046261Z, unchanged.
- Goal-driven amendment:bacb482f252ff18eca4e468414f1781671df81d4.
- Fixed total research deadline:null, actually removed from owned controls.
- Own native Goal:01a15c73-b2bc-7573-8dbe-d658bcae0b6c.
- Actual thread/goal/get returned status complete at2026-10-21T06:34:35.374765Z.
- Actual author thread/read returned notLoaded; native in-flight zero.
- Owned author, verifier, serial computation, resource guard and idle
  legacy archiver identities are settled. No old Goal was resumed.
- Both protected prior Goals were read back paused.
- Main, original fork/index, C064, canonical/control and PR91 are preserved.
- No reset purchase, paid-backend switch or automatic next stage occurred.

The mathematics commit is '''+math+''' and the independent terminal receipt
is '''+receipt+'''. Their complete newly added paths were raw-byte read back.
This final status acknowledgement is an additive successor, not a rewrite
of the author candidate, verifier record or earlier receipt.

## Fixed proof and evidence

'''
for key,row in links.items():body+='- ['+key+']('+row['url']+')\n'
(C/'FINAL_RESULT_030.md').write_text(body,encoding='utf8')
mapping={'at':datetime.now(timezone.utc).isoformat(),'activation_id':state['activation_id'],'goal_id':state['goal_id'],'goal_status':'complete',
'fixed_research_deadline':None,'mathematical_grade':'CERTIFIED_NUMERIC','native_run':'20261021T061334Z_982b7f567516','math_commit':math,'separate_receipt_commit':receipt,
'task_result_map':[
 {'input':'Original C157 task757193979e253f1d2b9b8802868ed09005d1e91a','obligation':'Original full closed-box physical nonzero R','output':'accepted_math_001/ACCEPTANCE.json; fixed PROOF.md and FULL_BOX_CERTIFICATE_001.json','state':'COMPLETE_CERTIFIED_NUMERIC'},
 {'input':'Goal-driven amendmentbacb482f252ff18eca4e468414f1781671df81d4','obligation':'Same activation/author; actual own Goal, no fixed research deadline','output':'runtime/goal_amendment actual binding and coordinator/goal_completion_001 actual supported API records','state':'EFFECTIVE_THEN_COMPLETED'},
 {'input':'ACTUAL_AUTHOR_STEER_021.md','obligation':'Finish existing serial pipeline, freeze and safely unload','output':'AUTHOR_FREEZE_READY_005.json; SERIAL_COMPUTATION_EXIT_005.json; actual author exit','state':'ACTUALLY_COMPLETED'},
 {'input':'review_packet_001/ACTUAL_SUBMITTED_NATIVE_PROMPT.md','obligation':'Independent full-chain native review of exact statement/proof','output':'accepted_math_001/native_actual/results/verification.json and SEQUENTIAL_REVIEW.md','state':'ACTUAL_CORRECT_WITH_RECORDED_CONNECTOR_EXCEPTION'}],
'first_unproved_arrow_A157':None,'general_CB':'UNRESOLVED','no_automatic_C158':True,'completion_ack_raw_readback':'PENDING_THIS_ADDITIVE_PUBLICATION'}
(C/'FINAL_STATUS_MAP.json').write_text(json.dumps(mapping,indent=2)+'\n',encoding='utf8')
print(json.dumps({'final_result_saved':True,'goal_actual_status':'complete','mathematical_grade':'CERTIFIED_NUMERIC','automatic_next_stage':False}))

