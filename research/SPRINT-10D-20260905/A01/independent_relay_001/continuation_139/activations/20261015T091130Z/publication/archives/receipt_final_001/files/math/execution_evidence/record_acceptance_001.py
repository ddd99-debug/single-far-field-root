"""Record only an actual successful bound review; never infer acceptance from an upload."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c139';O=M/'review_001';sha=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(n,v):(M/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
r=load(O/'ACTUAL_RESPONSE.json');b=load(O/'RESPONSE_BINDING.json');n=load(O/'NATIVE_RETURN_BINDING.json');q=load(O/'REQUEST_BINDING.json');nb=load(O/'NATIVE_REQUEST_BINDING.json')
assert r.get('verdict')=='correct';report=r['verification_report'];assert report.get('critical_errors')==[] and report.get('gaps')==[]
assert n['semantic_match'] is True and n['api_response_sha256']==sha((O/'ACTUAL_RESPONSE.json').read_bytes())
for x in q['files']:assert sha((M/x['file']).read_bytes())==x['sha256']
assert b['request_sha256']==sha((O/'REQUEST.json').read_bytes())
statement=(M/'STATEMENT.md').read_text(encoding='utf8')
v={'task':'C139','status':'RETHLAS_VERIFIED','accepted_theorem':'B_all','scope':'For every k>0,d in S2,a>0,c in R3, equality of complete complex far fields for the same coefficient-one plane wave between B_a(c) and any nonempty bounded path-connected smooth one-sided compact connected-boundary obstacle D with connected own exterior implies D=B_a(c), with no relative-position or center-location assumptions.','files':q['files'],'actual_native_verdict':r['verdict'],'actual_return_utc':b['at'],'native_run_id':n['native_run_id'],'native_request_binding':nb,'request_sha256':b['request_sha256'],'response_sha256':b['response_sha256'],'complete_predecessors_provided':'review_001/DEPENDENCY_PROVISION.json; full exact sources inline and physically copied into verifier workspace','historical_acceptance_not_used_as_premise':True,'old_C138_scope_unchanged':True,'critical_errors':[],'gaps':[],'formalized':False,'Horizon_used':False,'human_peer_review_claimed':False,'world_first_claimed':False,'general_N':'UNRESOLVED','general_X':'UNRESOLVED','general_CB':'UNRESOLVED','canonical_updated':False,'no_C140':True}
save('ACCEPTANCE.json',v)
save('FINAL_STATE_DELTA.json',{'at':datetime.now(timezone.utc).isoformat(),'B_all':'RETHLAS_VERIFIED','removed_assumptions':['c in D','closure(D) strictly inside B_a(c)'],'retained_class':'exact stipulated smooth CB class','general_N':'UNRESOLVED','general_X':'UNRESOLVED','general_CB':'UNRESOLVED','old_Goal':'see actual final read-only state, not changed here','new_Goal':False,'new_nonspherical_research':False,'old_frozen_bytes_unchanged':True})
body='''# C139 final mathematical result

**B_all has an exact bound native independent `correct` return. Evidence level: RETHLAS_VERIFIED.**

For every fixed k>0, d in S², a>0 and c in R³, a sound-soft ball B_a(c) is identifiable from the complete complex far field of the single coefficient-one plane exp(ik d·x) against every competitor in the stated smooth CB class. Equal data imply D=B_a(c). There is no assumed nesting, center inclusion, or restriction to spherical competitors.

The new scope closure is PROOF §§3–6: compare the actual competitor field with the explicit sphere continuation only on G_D minus the center; prove actual Neumann regular-point density; at every off-axis regular point produce a common complex zero germ; apply the unrestricted positive-radius law; pass from the dense set to the entire boundary and then the entire material. This handles a center in material, in fluid, and on the wall without evaluating a singular center trace or continuing the competitor through its solid.

C138 §§1–9 and the full C059 response are reused at their actual mathematical range, not by importing a verdict. Their full originals were supplied to this verifier inline and as byte-identical local files with source commit/path/hash bindings. C138's old accepted T_sph record was not rewritten. The first author's pending labels remain frozen historical labels; ACCEPTANCE.json and the actual response identify the later status.

The new theorem removes both old geometric assumptions. It does not settle general N, X or CB for two nonspherical obstacles, and does not assert stability, phaseless/finite-aperture recovery, or pointwise absence of isolated field zeros. No Lean proof, human final review, or worldwide novelty claim is made. The native review is independent authorship review, not operating-system-level blind discovery.

Within B_all no mathematical gap was reported by this native review. For the suggested nonspherical next step, the first unproved arrow remains the actual full axial spheroidal response -> a specified global analytic continuation and exceptional set that allows the required arbitrary-competitor comparison. NEXT_DECISION.md proposes exactly that interface assessment; no spheroidal research or C140 was started.

Read PROOF.md, DEPENDENCIES.md, SCOPE_DELTA.md, review_001/ACTUAL_RESPONSE.json and RESULT_INDEX.json together. GitHub publication and remote readback are separate evidence and are not the reason for mathematical acceptance.
'''
(M/'FINAL_RESULT.md').write_text(body,encoding='utf8')
(M/'RESUME.md').write_text('# C139 saved boundary\n\nThis finite C139 run has completed the B_all proof and its exact native review; use FINAL_RESULT.md and ACCEPTANCE.json. Keep all old and new frozen bytes. Do not resume C138, old Goal, Pharos, timers, or start C140. Runtime state is recorded separately in FINAL_RUNTIME_STATE_INDEX.json after actual stop. The only next proposition is the unproved interface assessment in NEXT_DECISION.md; it has not been researched here.\n\nGeneral N/X/CB remain UNRESOLVED. No next run is authorized by this recovery note.\n',encoding='utf8')
print(json.dumps({'status':v['status'],'theorem':'B_all','native_run_id':v['native_run_id'],'actual_return':v['actual_return_utc'],'general_CB':'UNRESOLVED'}))
