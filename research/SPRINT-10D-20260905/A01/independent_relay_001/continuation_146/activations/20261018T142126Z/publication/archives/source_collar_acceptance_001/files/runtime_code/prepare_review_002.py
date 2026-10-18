from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path(__file__).resolve().parents[1]; G=A/'native/generation'; M=G/'results/c146'; R=G/'data/c146.refs'
P=M/'review_002'; V=Path('C:/Users/dell/src/Rethlas/agents/verification'); VD=V/'data/c146_20261018T142126Z_review002.refs'
now=datetime.now(timezone.utc); sha=lambda b:hashlib.sha256(b).hexdigest()
K=json.loads((A/'RUN_CONTRACT.json').read_bytes()); reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())
assert now<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert reg['native_verifications_inflight']==0 and len([r for r in reg['roles'] if r['state']=='active'])<2
assert not P.exists() and not VD.exists()
P.mkdir(); VD.mkdir(); (P/'dependencies').mkdir()
def put(n,t): (P/n).write_text(t,encoding='utf-8')
def save(n,x): put(n,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
statement=r'''# T_C146_actual_level_source_collar — precise route obstruction

This is a NEW limited candidate, not T_QN, a new middle arrival or global novelty claim. No previous verdict is inherited.

Fix the exact C146 hypothetical equal-data pair: P(v)=sum_j(v_j^4+v_j^2)-1, K={P<0}, any permitted smooth connected-boundary D compactly contained in K, fixed kappa>0, original coefficient-one plane exp(i kappa delta.v), and its full sharp. Retain the complete physical fields and their original D-wall normal sources. Use the ACTUAL C145 endpoint A=(r,alpha,beta) in boundary D, r>=alpha>=beta>=0, r>0, D contained in {v1<=r}, and t=(0,t2,t3) real unit with Y_*=A+B_*(e1+i t) in Q={P=0}, B_*>0. The supplied complete antecedent proves this endpoint and its original field germs; these are not arbitrary parameters.

Let delta_D=-max_closure(D) P>0. There exist epsilon in (0,delta_D) and a sufficiently small, explicitly controlled positive rho with the following properties.

A. The real level Gamma_epsilon={P=-epsilon} lies in the actual shell and encloses D. The original physical fields and BOTH their Green traces are holomorphic in a complex neighborhood of the closure of C_rho={v in M_epsilon:dist(v,Gamma_epsilon)<rho}, M_epsilon={P=-epsilon} in C^3. The branch of the complex normal is fixed from the real normal; chi=grad P dot grad P is nonzero on the closed collar. The proof gives a real-D-distance radius and actual source-norm bound, retaining the original plane and complete sharp. The surface is a source surface, not a new obstacle; its field value is not set to zero.

B. For every Y in Q, q(Y,v)=(Y-v)^2 has no source critical zero in that collar: q=0 and d_v q restricted to T_v M_epsilon=0 cannot occur there. This is a finite-source statement only, not properness or a global continuation assertion.

C. At the SPECIFIED Y_*, the source divisor Z={v in C_rho:q(Y_*,v)=0} meets the real source cycle Gamma_epsilon in a finite nonempty collection of transverse points. Its pieces can be separated inside this chosen thin collar so that each relatively closed piece has intersection index +1 or -1 with Gamma_epsilon. Consequently no compact closed oriented 2-cycle, homologous to Gamma_epsilon inside C_rho, can be disjoint from Z. The conclusion extends to finite integer cycles and compact homology chains as explained in the proof.

D. An original closed source cycle transported from a real physical target to Y_* cannot simultaneously remain in this collar, preserve that projected homology class and avoid all kernel zeros. It must leave the collar, meet a divisor, or introduce the full boundary/contact/side contributions of a more general construction. This does NOT prove a nonzero physical period, an actual field singularity, failure of a larger paid collar, failure of every compensated chain or an original-pair exclusion. Indeed the full field germ at Y_* is already known from the old proof. All source data in the test are actual data from the same original field.

Acceptance is only A-D and the finite-collar failure of the asserted implication from noncriticality to closed-cycle transport. The local complete-Green residue calculations in later coordinator inputs005/006 and any later author files are NOT submitted here. No new normal-data transport beyond all old zero domains, common-correction budget, T_QN, general CB uniqueness or Lean proof is claimed.
'''
put('STATEMENT_PACKET_002.md',statement)
raw=(M/'SOURCE_CYCLE.md').read_bytes(); (P/'FROZEN_SOURCE_CYCLE.md').write_bytes(raw)
proof='# Complete frozen actual source-collar proof, C146 packet002\n\n'+raw.decode('utf-8-sig')
put('PROOF_PACKET_002.md',proof)
deps='''# C146 packet002 exact dependency scope
The submitted new proof is FROZEN_SOURCE_CYCLE.md, in full. It uses the actual C145 support/endpoint existence and properties, whose complete proof is supplied, and the original physical Green/plane/sharp derivation (complete C143 packet002 and C048 Appendix F section2). Read the actual carrying originals rather than inheriting correct labels.
The new quartic expansion, real incidence-circle calculation, generic regular-value choice for a nonconstant finite trigonometric polynomial, source cut-gap estimate and oriented intersection-chain argument are included in full. No outside theorem about nonproper fibrations or unprovided global continuation is invoked.
All 39 complete C145 dependencies are provided with immutable byte bindings for traceability; use only the relevant antecedents. Frozen C146 review001 is NOT needed to prove this packet. Inputs004/005/006 are not accepted premises. The actual source traces are never independent loading; value layer, normal layer, original plane and full sharp remain present. The chosen collar may deliberately be smaller than other paid domains; the theorem is about this specified collar and must not be generalized to the largest available domain.
'''
put('DEPENDENCIES_PACKET_002.md',deps)
rows=[]; extras=[]
for e in json.loads((R/'SOURCE_BINDINGS.json').read_bytes())['sources']:
    if not e['local_name'].startswith('C145_dependencies/'): continue
    src=R/e['local_name']; b=src.read_bytes(); assert len(b)==e['bytes'] and sha(b)==e['sha256']
    dst=P/'dependencies'/src.name; dst.write_bytes(b); (VD/src.name).write_bytes(b)
    rows.append({'packet_path':dst.relative_to(P).as_posix(),'actual_bytes':len(b),'actual_sha256':sha(b),'original_binding':{'ref':e['ref'],'path':e['path'],'bytes':len(b),'sha256':sha(b)},'verification_relative_path':(VD/src.name).relative_to(V).as_posix(),'actually_provided':True})
for n in ('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md','FROZEN_SOURCE_CYCLE.md'):
    b=(P/n).read_bytes(); (VD/n).write_bytes(b); extras.append({'name':n,'bytes':len(b),'sha256':sha(b)})
instructions='''# One new non-author native audit, C146 packet002 only
Independently check A-D, neither presuming truth nor failure. In particular: actual support endpoint and all quantified D assumptions; existence of the permitted real level entirely in the shell; true source distance, complex radius, phase bounds and both Green terms/orientations; no critical zero for every target Y in Q; the quartic H expansion and B_*<1; the actual incidence circle and selection of a regular level; equivalence to a rank-two source intersection; every compact source gap; separation and relative closedness of divisor pieces in the chosen collar; integer intersection invariance for a compact homology 3-chain; and the exact projected-cycle conclusion with root labels preserved.
Look for hidden assumptions that D is analytic/convex, for use of field values inside solid, and for any unjustified implication from geometric intersection to nonzero physical period. The field at the endpoint is already regular, so field singularity is NOT a conclusion. The theorem must explicitly allow larger paid domains and compensated chains. Read all actual carrying dependencies in full. Later author results and native review001 are not accepted by this review.
Do not spawn roles, invoke nested verification or Horizon, create/resume a Goal, launch Pharos, alter shared configurations or permissions, or retry a refused tool through another route. Root coordinator and author are the other two active roles. Requested model gpt-6-astra/ultra, backend attestation UNKNOWN; per-call bound3600s; activation hard stop2026-10-19T00:21:26Z. Return the installed structured verdict with exact errors if any. A local correct does not end C146.
'''
index='\n# Complete actually provided dependencies\n'+''.join('\n- '+r['verification_relative_path']+'; '+str(r['actual_bytes'])+' bytes; SHA-256 '+r['actual_sha256']+'.' for r in rows)
put('ACTUAL_REVIEW_PROMPT.md',instructions+index)
request=json.dumps({'statement':statement,'proof':proof+'\n\n'+deps+'\n\n'+instructions+index},ensure_ascii=False).encode()
(P/'REQUEST.json').write_bytes(request)
save('DEPENDENCY_BINDINGS.json',{'sources':rows,'complete_supplied':True,'no_verdict_inherited':True})
save('NATIVE_DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'files':rows,'native_workspace':str(V),'provided_root':str(VD),'complete_packet_files':extras})
save('REQUEST_BINDING.json',{'at':now.isoformat(),'request_sha256':sha(request),'request_bytes':len(request),'statement_sha256':sha((P/'STATEMENT_PACKET_002.md').read_bytes()),'proof_sha256':sha((P/'PROOF_PACKET_002.md').read_bytes()),'dependencies_sha256':sha((P/'DEPENDENCIES_PACKET_002.md').read_bytes()),'new_non_author_context':True,'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','source_count':len(rows),'dispatch_performed':False,'later_author_notes_not_accepted':True})
save('INFLIGHT_STATE.json',{'status':'PREPARED_NOT_DISPATCHED','at':now.isoformat(),'request_sha256':sha(request)})
(P/'NATIVE_PREPARATION_SCRIPT.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'status':'PREPARED_NOT_DISPATCHED','source_count':len(rows),'request_bytes':len(request),'request_sha256':sha(request)}))
