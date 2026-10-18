from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]; G=A/'native/generation'; M=G/'results/c146'; R=G/'data/c146.refs'
P=M/'review_001'; V=Path('C:/Users/dell/src/Rethlas/agents/verification'); VD=V/'data/c146_20261018T142126Z_review001.refs'
K=json.loads((A/'RUN_CONTRACT.json').read_bytes()); reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())
now=datetime.now(timezone.utc); sha=lambda b:hashlib.sha256(b).hexdigest()
assert now<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert reg['native_verifications_inflight']==0 and len([r for r in reg['roles'] if r['state']=='active'])<2
assert not P.exists() and not VD.exists()
P.mkdir(); VD.mkdir(); (P/'dependencies').mkdir()
def save(n,v): (P/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def put(n,t): (P/n).write_text(t,encoding='utf8')
s=r"""# T_C146_actual_principal_boundary — limited author candidate
No existing verdict is inherited. This is not T_QN, a new Q bridge, or a claim of global novelty.

Fix the actual C145 support endpoint from the original hypothetical equal-data pair D compactly contained in K, with the unchanged CB hypotheses and unit plane. Let A be a real supporting point of the smooth material D, nu its real unit support normal, t,l an orthonormal tangent frame, B_*>0, a0=2B_*. Use null target coordinates a=z_n-i z_t, b=z_n+i z_t, s=z_l relative to A. The endpoint is (a0,0,0). The actual Q is locally a=phi(b,s), phi(0,0)=a0. All source fields and original root labels are as in the complete supplied physical/endpoint dependencies.

Write the real wall near A as v=A-f(eta,xi)nu+eta t+xi l, with f>=0, f(0)=df(0)=0, f smooth; h_jk are its second derivatives at 0, and d0=1+a0*h_22/2>0. The exact original-source quadratic is
q_v=(a+f+i eta)(b+f-i eta)+(s-xi)^2.
The domain A0 consists of complex targets with real center in the actual exterior and closed real incidence disk disjoint from closure(D); equivalently each q_v avoids the nonpositive real axis with that real-center condition.

A. Near this endpoint, solve Im q_v=0 uniquely for eta=H(a,b,s,xi), and minimize F=Re q_v(H,xi) over the remaining real source coordinate. The minimizer xi_c is unique, smooth and interior in a sufficiently small fixed chart. All other sources have a uniform cut gap. Thus a smooth function m=min_xi F defines the actual domain A0 by m>0, with m=0 its boundary and m<0 outside A0. This classifies the source representation domain, not full-field singularities.

B. Put u=a-a0, v_b=Im b, s_R=Re s, s_I=Im s. Its full second jet is
m=a0 Re b+(Re u)(Re b)+s_R^2-s_I^2+(a0 h_11/2)v_b^2
 -[s_R-(a0 h_12/2)v_b]^2/d0+O(|(u,b,s)|^3).
On Q, r_Q=-m(phi(b,s),b,s)/a0 has complex tangent b=0 at the endpoint and Levi coefficient
partial_s partial_bar_s r_Q(0)=1/(2 a0 d0)>0.
This holds for every allowed positive-semidefinite source Hessian, including zero curvature; no analytic D or strict curvature assumption is made.

C. The local A0-Q component is a connected epigraph and carries the same two actual zero-Q phases, by matching with the original tube approach and holomorphic identity. If h_22>0, the actual points s=tau real, Im b=0, Re b=-h_22*tau^2/(4d0), a=phi(b,s), have m>0 but are outside the old supporting tube for all sufficiently small nonzero tau. These are already-paid A0 points, not new transport. On compact subsets of this component the original source formula gives the full normal quotient g=(partial_x U)/P_x and its full differentiated bounds.

D. The supporting-tube defining function is plurisubharmonic in the complete (B,zeta) chart, so a mixed analytic disc whose entire boundary is supplied only by that tube cannot escape it. A quadratic shear does give a Hartogs filling at a genuine exposed transverse corner of two matching zero-germ domains, with the complete side and bottom inequalities in the proof. Its actual placement beyond ALL old zero domains has NOT been established. The conditional shear calculation is not an actual new middle arrival.

Acceptance, if any, is restricted to A-D and their complete local proofs. No new full same-Q continuation, independent common-correction bound, original-pair exclusion, T_QN, general CB result, or Lean proof is claimed. Later author files are not included.
"""
put('STATEMENT_PACKET_001.md',s)
raw=(M/'ACTUAL_Q_TRANSPORT.md').read_bytes(); (P/'FROZEN_ACTUAL_Q_TRANSPORT.md').write_bytes(raw)
proof="# Complete frozen C146 local proof packet001\n\n"+raw.decode('utf-8-sig')
put('PROOF_PACKET_001.md',proof)
d="""# Dependency boundary — C146 packet001
The new complete source is FROZEN_ACTUAL_Q_TRANSPORT.md, frozen at preparation. It reconstructs the actual physical domains, all source variables and the whole local second-jet/Levi calculation. Its last scope section is part of the submitted limitation.
Use C145009 for the actual support choice, unique endpoint source incidence, physical Q approach, P_x and P_a conditions. Its full proof is supplied, not just a prior verdict.
Use the original C048 Appendix F section2 and C143 packet002 full physical/source/plane/sharp derivation for the actual fields and original source integral. Use C145003 for the precise A0 domain and C145011-013/015 only for comparison with already-paid domains, never to assert a new Q branch.
All complete C145 carrying dependencies are supplied below for full traceability. Read those actually used; do not re-audit unrelated historical results or import their old continuation instructions.
Cauchy/source differentiation on compact strict cut-gap sets, smooth real implicit/minimization theorems, the explicit finite Taylor expansion, holomorphic identity, elementary convex/subharmonic composition and one-variable Cauchy filling are the elementary tools used with their hypotheses.
No external searched paper is a theorem dependency. No rejected service result is evidence. In particular the source-specific boundary calculation does not prove a full side ring beyond the old domain, and the conditional corner theorem does not assert actual placement.
"""
put('DEPENDENCIES_PACKET_001.md',d)
bindings=json.loads((R/'SOURCE_BINDINGS.json').read_bytes())['sources']; rows=[]; extras=[]
for e in bindings:
    name=e['local_name']
    if not name.startswith('C145_dependencies/'): continue
    src=R/name; b=src.read_bytes(); assert len(b)==e['bytes'] and sha(b)==e['sha256'],name
    dest=P/'dependencies'/src.name; dest.write_bytes(b); (VD/src.name).write_bytes(b)
    rows.append({'packet_path':dest.relative_to(P).as_posix(),'actual_bytes':len(b),'actual_sha256':sha(b),'original_binding':{'ref':e['ref'],'path':e['path'],'bytes':len(b),'sha256':sha(b)},'verification_relative_path':(VD/src.name).relative_to(V).as_posix(),'actually_provided':True})
for n in ('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md','FROZEN_ACTUAL_Q_TRANSPORT.md'):
    b=(P/n).read_bytes(); (VD/n).write_bytes(b)
    extras.append({'name':n,'bytes':len(b),'sha256':sha(b)})
instructions="""# One fresh non-author native audit, C146 packet001 only
Independently reconstruct the submitted actual local domain and Levi calculation A-D. Do not presume either correctness or failure and do not inherit C145 verdicts.
Inspect exact q_v, elimination of Im q_v, source chart edge and global source cut gap, uniqueness/interiority of minimization, the FULL second jet including mixed terms, restriction to a=phi(b,s), Levi normalization/sign, smooth versus analytic dependence, and both physical phases/source traces. Check the concrete h22>0 comparison points, the same-zero-component identity, and g formula. Verify the complete Hartogs shear side/bottom inequalities while keeping actual placement unproved.
Pay all imported carrying assumptions by reading their supplied complete originals. The full physical premise includes every wall, the unit plane, arbitrary legal D topology and resonances. The packet is a local source-domain diagnosis, not an original-pair exclusion. Report exact errors and repairs in the installed structured format.
Do not spawn agents, call nested verification or Horizon, create/resume Goal, launch Pharos, alter shared config/permissions, or retry a refused tool by another route. Root plus native author are the other two roles. Request gpt-6-astra/ultra; backend attestation UNKNOWN. Per-call bound3600s; activation hard stop2026-10-19T00:21:26Z. A correct local packet does not finish this research stage.
"""
index="\n# Complete actually provided files\n"
for r in rows: index+='\n- '+r['verification_relative_path']+'; '+str(r['actual_bytes'])+' bytes; SHA-256 '+r['actual_sha256']+'.'
put('ACTUAL_REVIEW_PROMPT.md',instructions+index)
req=json.dumps({'statement':s,'proof':proof+'\n\n'+d+'\n\n'+instructions+index},ensure_ascii=False).encode()
(P/'REQUEST.json').write_bytes(req)
save('DEPENDENCY_BINDINGS.json',{'sources':rows,'complete_supplied':True,'no_verdict_inherited':True})
save('NATIVE_DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'files':rows,'native_workspace':str(V),'provided_root':str(VD),'complete_packet_files':extras})
save('REQUEST_BINDING.json',{'at':now.isoformat(),'request_sha256':sha(req),'request_bytes':len(req),'statement_sha256':sha((P/'STATEMENT_PACKET_001.md').read_bytes()),'proof_sha256':sha((P/'PROOF_PACKET_001.md').read_bytes()),'dependencies_sha256':sha((P/'DEPENDENCIES_PACKET_001.md').read_bytes()),'new_non_author_context':True,'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','source_count':len(rows),'dispatch_performed':False,'later_author_notes_not_accepted':True})
save('INFLIGHT_STATE.json',{'status':'PREPARED_NOT_DISPATCHED','at':now.isoformat(),'request_sha256':sha(req)})
(P/'NATIVE_PREPARATION_SCRIPT.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'status':'PREPARED_NOT_DISPATCHED','source_count':len(rows),'request_bytes':len(req),'request_sha256':sha(req)}))

