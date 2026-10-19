from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os
A=Path(__file__).resolve().parents[1]; O=A/'native/generation/results/c150'; P=O/'review_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
request=json.loads((P/'REQUEST.json').read_bytes()); response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
 h,n=line.split('  ',1);assert sha((P/n).read_bytes())==h,(n,'frozen byte mismatch')
assert request['statement']==(P/'STATEMENT.md').read_text(encoding='utf8')
assert request['proof']==(P/'PROOF.md').read_text(encoding='utf8')
binding=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes())
assert binding['request_sha256']==sha((P/'REQUEST.json').read_bytes())
assert binding['native_verification_sha256']==sha((P/'NATIVE_VERIFICATION.json').read_bytes())
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert response['verdict']=='correct'
accepted={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C150_20261019T102211Z','native_run_id':binding['native_run_id'],'evidence_level':'RETHLAS_VERIFIED','native_return':'correct','frozen_statement_sha256':request['statement_sha256'],'frozen_proof_sha256':request['proof_sha256'],'request_sha256':binding['request_sha256'],'actual_response_sha256':sha((P/'ACTUAL_RESPONSE.json').read_bytes()),'native_verification_sha256':binding['native_verification_sha256'],'accepted_scope':request['claimed_scope'],'excluded_scope':request['excluded_scope'],'no_lean_claim':True,'canonical_changed':False,'terminal_problem_status':'UNRESOLVED','round_status':'ACTIVE','post_freeze_author_files_inherit_verdict':False}
assert not (P/'ACCEPTANCE.json').exists();save(P/'ACCEPTANCE.json',accepted)
(O/'ACCEPTED_SCOPE_MAP.md').write_text('''# C150 actual accepted scope — interim

Native run `20261019T105038Z_28bdc16d1b91` returned **correct** on the exact immutable `review_001/STATEMENT.md` and `PROOF.md`. See `review_001/ACCEPTANCE.json` for all byte bindings and `ACTUAL_RESPONSE.json` for the complete actual response. This is Rethlas textual verification, not Lean formalization or a canonical promotion.

| Object | Exact accepted conclusion | Excluded extension |
|---|---|---|
| R | Every original support foot has a physical shrinking-amplitude root lift with strictly positive real part, and both actual Q-open zero labels before the endpoint | No unique right root or simple endpoint assertion |
| G | If that physical endpoint has P_a nonzero, a convergent Goursat construction supplies a compatible full ambient Helmholtz germ, including chi=0 | P_a=0 remains unpaid |
| L | The exact 007 construction gives compact same-leaf continuation, and finite compatible collars for compact E contained in M_simple | M_simple=M and full K_M are not established |

The common physical tube, complete two-phase identity, ORIGINAL_009 and ORIGINAL_007 texts are included in the submitted proof and were checked by the verifier. Old verdicts alone were not used as proof inputs.

The symmetric endpoint certificate, finite-contact calculations, primary-literature fit tests and all later author files are AUTHOR_RESEARCH unless separately submitted and accepted. They do not inherit this verdict.

The complete Xi, its nonzero ambient period, all source faces, sides, root covers and compensations remain unchanged. No new carrying interval or useful middle arrival is accepted. T_QN and general CB remain UNRESOLVED. C150 continues within its original clock.
''',encoding='utf8')
save(O/'STATE_DELTA.json',{'round_status':'ACTIVE','evidence_level':'RETHLAS_VERIFIED_R_G_L_ONLY','whole_M_root_lift':True,'simple_projection_full_field_seed':True,'chi_zero_allowed_when_Pa_nonzero':True,'Pa_zero_seed':False,'whole_K_M_cover':False,'new_Xi_connection':False,'new_carrying_interval':False,'new_middle':False,'T_QN':'UNRESOLVED','general_CB':'UNRESOLVED','first_unproved_arrow':'Actual compatible full ambient seed on a required original leaf whose available physical endpoint has P_a=0','old_goal':'READ_ONLY_PAUSED','next_round_authorized':False})
cmd=A/'runtime/commands/008_review001_actual_correct.json'
save(cmd,{'action':'steer','text':'Actual independent native run 20261019T105038Z_28bdc16d1b91 returned correct for frozen review_001 R/G/L only. Complete ACTUAL_RESPONSE.json, NATIVE_RETURN_BINDING.json and coordinator-bound ACCEPTANCE.json are in review_001. No gaps/critical errors were reported; all Pa=0, whole-M, Xi, middle and terminal exclusions were explicit. Continue the same-object Pa=0 finite-contact/full-field problem; later drafts do not inherit this verdict. Do not alter frozen packet or start any verifier yourself. We are still within the same original T0/end.'})
print(json.dumps(accepted,ensure_ascii=False))
