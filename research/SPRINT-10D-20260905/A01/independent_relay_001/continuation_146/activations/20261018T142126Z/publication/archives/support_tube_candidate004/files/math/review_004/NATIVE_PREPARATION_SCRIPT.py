from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];G=A/'native/generation';M=G/'results/c146';R=G/'data/c146.refs'
P=M/'review_004';V=Path('C:/Users/dell/src/Rethlas/agents/verification');VD=V/'data/c146_20261018T142126Z_review004.refs'
now=datetime.now(timezone.utc);sha=lambda b:hashlib.sha256(b).hexdigest()
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())
assert now<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert reg['native_verifications_inflight']==0 and len([r for r in reg['roles'] if r['state']=='active'])<2
assert not P.exists() and not VD.exists()
P.mkdir();VD.mkdir();(P/'dependencies').mkdir()
def put(n,t): (P/n).write_text(t,encoding='utf8')
def save(n,x):put(n,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
statement=r'''# C146 packet004: actual support-tube root periods and the full relative-cap obstruction

This is a new limited mechanism theorem, not T_QN, not general CB uniqueness and not a new target arrival. No verdict is inherited for this proof.

Keep the exact C146 hypothetical equal-data pair: K={sum_j(y_j^4+y_j^2)<1}, D compactly contained in K with the prescribed smooth connected-boundary/material/exterior hypotheses, arbitrary allowed genus, fixed kappa>0, original coefficient-one plane and its complete sharp, and the SAME actual full Helmholtz source fields e_sigma. No free density, new illumination, convexity/analyticity of D or spectral simplicity is assumed. Use the actual paid support endpoint Y_*=A+B_*(n+i t), its whole support tube T, and the original full ambient ball G. In the oriented null frame (a,b,s) centered at A, T={Re b>0, Re a Re b>(Im s)^2}, Y_*=(a0,0,0), a0=2B_*>0.

A. The actual finite null intersections of the real analytic level Gamma_epsilon with q(Y_*,v)=0 can be joined by the explicit compact divisor arcs N2-N3 entirely in T, carrying both original source fields and all their traces. This does not give a closed root lift or a transported target germ. The thin-level-collar obstruction is not an obstruction to those larger-domain arcs.

B. At Y_* and for every full ambient target Y=(A_t,B_t,S_t) with Re A_t>0 and Re B_t<0, the COMPLETE ramified cover {v in T,w^2=(v-Y)^2} is smooth and contractible by the explicit homotopies N4-N9, retaining every root. The full two-term Green form has the GLOBAL identity eta=d beta+H in N10-N13: beta is global off w=0, while H is holomorphic and closed across w=0. Consequently every compact genuinely closed finite lifted two-cycle in T avoiding w=0 has zero complete Green period, for both original phases. Unpaired root edges, chains through a pole without their limiting terms, D caps outside T and Cauchy faces outside T are not covered. Contractibility alone is not used to integrate a meromorphic form through its pole.

C. For the SAME actual Gamma_epsilon, choose the actual h,R and open target ball V contained in the old G as in N16-N18. The original left piece Gamma^- and the explicitly oriented outer cap C_out=S_R^+-A_h have a complete closed original root lift and period p_sigma on V. Every compact finite root-lifted cap C wholly supported in T, avoiding q=0, with EXACTLY the same lifted boundary as C_out has the same period when combined with Gamma^- for targets in the open wedge V intersect{Re A_t>0,Re B_t<0}. Equality of projected boundaries alone is insufficient.

D. For any such static compact cap at Y_*, its root lift extends on a full target neighborhood by the explicitly bounded near-one root ratio. The compact period is holomorphic there; C and the ambient-wedge identity show that its full germ equals p_sigma. Hence p_sigma minus this period is the identically zero ambient germ and cannot be the original nonzero full U_sigma germ. This excludes the ENTIRE specified tube-cap class, not just a single sphere, but does not exclude arbitrary complete source histories using other actually paid domains or extra faces. The local true Cauchy sphere from G retains the missing full Cauchy charge and restores the already known germ; it gives no new middle point. The pre-contact source critical point lies inside T, so the global B=b-B_t chart used in B cannot be extrapolated through it.

Exact accepted scope requested is A-D. The old-domain distance check and subsequent route assessment in the full appendix are supplied for context, not a new maximal-envelope theorem. No new useful Q-zero crossing, actual arriving R estimate, original-pair exclusion, T_QN, general CB uniqueness, global novelty or Lean formalization is claimed. Source-cycle membership of an actual arriving correction is not assumed or proved. The original zero-Q field labels and full ambient Cauchy germs remain distinct throughout.
'''
put('STATEMENT_PACKET_004.md',statement)
src=M/'CONVERGENCE.md';raw=src.read_bytes();assert raw==src.read_bytes(),'Source still changing; do not freeze a mixed read'
(P/'FROZEN_CONVERGENCE.md').write_bytes(raw)
proof='# Complete frozen proof for C146 packet004\n\nSubmitted scope is precisely STATEMENT_PACKET_004 A-D. The complete author original follows. Its AUTHOR_RESEARCH status records provenance; no old verdict is inherited for these new claims. Ancillary atlas/route statements outside A-D are not silently certified.\n\n'+raw.decode('utf-8-sig')
put('PROOF_PACKET_004.md',proof)
deps='''# C146 packet004 exact dependency scope
The complete new proof is FROZEN_CONVERGENCE.md, particularly sections2-6 and N2-N21. It uses the actual support endpoint, source tube and complete physical fields in the supplied C145 carrying proofs; the actual real level Gamma_epsilon and its source data from the complete C146 packet002 proof; and the complete plane/radiation and Cauchy-face calibrations in packet003. All carrying originals are actually supplied, not replaced by verdict labels. C146 packet001 is supplied for accurate scope but its local A0 calculation is not needed for the global cover/cap theorem.
The new q-preserving contractions, affine-minimum calculation for arbitrary S_t, ordered Green-form calculation, global second-kind regularization, complete closed-cycle Stokes argument, actual left-face/exterior region W and lifted-boundary cap comparison are all included in full. Check them directly. Source data stay in real physical fluid or the already paid holomorphic source tube. No field inside solid and no globally analytic D are assumed. Old source001-003 correctness is not inherited as a replacement for their precise hypotheses/proofs. No external global continuation theorem is imported.
The coordinator inputs010-014 were author proposals. The author has reconstructed their full proofs; they are not accepted premises. Original helper/memory/search refusal records remain unchanged. No new external service or numerical scattering is used.
'''
put('DEPENDENCIES_PACKET_004.md',deps)
rows=[];extras=[]
for e in json.loads((R/'SOURCE_BINDINGS.json').read_bytes())['sources']:
    if not e['local_name'].startswith('C145_dependencies/'):continue
    src=R/e['local_name'];b=src.read_bytes();assert len(b)==e['bytes'] and sha(b)==e['sha256']
    (P/'dependencies'/src.name).write_bytes(b);(VD/src.name).write_bytes(b)
    rows.append({'packet_path':'dependencies/'+src.name,'actual_bytes':len(b),'actual_sha256':sha(b),'original_binding':{'ref':e['ref'],'path':e['path'],'bytes':len(b),'sha256':sha(b)},'verification_relative_path':(VD/src.name).relative_to(V).as_posix(),'actually_provided':True})
for n in (1,2,3):
    for kind in ('STATEMENT','PROOF','DEPENDENCIES'):
        src=M/f'review_{n:03}'/f'{kind}_PACKET_{n:03}.md';b=src.read_bytes();name=f'C146_REVIEW{n:03}_{src.name}'
        (P/'dependencies'/name).write_bytes(b);(VD/name).write_bytes(b)
        rows.append({'packet_path':'dependencies/'+name,'actual_bytes':len(b),'actual_sha256':sha(b),'original_local_path':str(src),'verification_relative_path':(VD/name).relative_to(V).as_posix(),'actually_provided':True,'no_verdict_substitution':True})
for n in ('STATEMENT_PACKET_004.md','PROOF_PACKET_004.md','DEPENDENCIES_PACKET_004.md','FROZEN_CONVERGENCE.md'):
    b=(P/n).read_bytes();(VD/n).write_bytes(b);extras.append({'name':n,'bytes':len(b),'sha256':sha(b)})
instructions='''# One fresh non-author native audit: complete C146 packet004 A-D
Independently rebuild the actual divisor arcs, full ramified covers and the complete cap comparison. Check the actual source-field tube and root labels; the q-preserving homotopy over the WHOLE domain; the affine quadratic minimum for arbitrary complex S_t and the open ambient target wedge; smoothness at w=0; the exact Cartesian/null-coordinate volume and every ordered Green term; the GLOBAL beta and cancellation of all tangential poles; closedness of H; and legitimate compact-cycle Stokes across the regularized cover. No meromorphic pole may be discarded by topology.
For the physical use, check the actual level encloses D; h,R,d_A choices; all compact real-source gaps and the explicit target radius; orientations of all W faces and the cap boundary; the original plane and sharp radiation identity; the difference being a CLOSED ROOT-LIFTED cycle, not merely projected; and the static root-ratio continuation giving a FULL germ rather than a slice or zero Q value. Verify that the original U is not the zero germ. Preserve the additional Cauchy face and the pre-contact critical-point limitation.
Do not convert failure of this prescribed cap class into failure of all source systems or a physical-pair exclusion. No actual arriving correction is asserted to be in that class. State exact accepted scope and any true gap. Read every carrying original as needed, not its old verdict. Later author changes are outside this frozen request.
Do not spawn roles, invoke nested verification/Horizon, create/resume a Goal, launch Pharos, alter shared settings/permissions or retry refused tools through another entry. Coordinator plus original author are the other two roles. Requested gpt-6-astra/ultra, backend attestation UNKNOWN; per-call bound3600s, same activation hard stop2026-10-19T00:21:26Z. Return the installed structured verdict and exact errors if any. A correct result is not T_QN completion.
'''
index='\n# Actually supplied full dependency originals\n'+''.join('\n- '+x['verification_relative_path']+'; '+str(x['actual_bytes'])+' bytes; SHA-256 '+x['actual_sha256']+'.' for x in rows)
put('ACTUAL_REVIEW_PROMPT.md',instructions+index)
req=json.dumps({'statement':statement,'proof':proof+'\n\n'+deps+'\n\n'+instructions+index},ensure_ascii=False).encode();(P/'REQUEST.json').write_bytes(req)
save('DEPENDENCY_BINDINGS.json',{'sources':rows,'complete_supplied':True,'no_verdict_inherited':True})
save('NATIVE_DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'files':rows,'native_workspace':str(V),'provided_root':str(VD),'complete_packet_files':extras})
save('REQUEST_BINDING.json',{'at':now.isoformat(),'request_sha256':sha(req),'request_bytes':len(req),'statement_sha256':sha((P/'STATEMENT_PACKET_004.md').read_bytes()),'proof_sha256':sha((P/'PROOF_PACKET_004.md').read_bytes()),'dependencies_sha256':sha((P/'DEPENDENCIES_PACKET_004.md').read_bytes()),'new_non_author_context':True,'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','source_count':len(rows),'dispatch_performed':False,'later_author_notes_not_accepted':True})
save('INFLIGHT_STATE.json',{'status':'PREPARED_NOT_DISPATCHED','at':now.isoformat(),'request_sha256':sha(req)})
(P/'NATIVE_PREPARATION_SCRIPT.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'status':'PREPARED_NOT_DISPATCHED','source_count':len(rows),'request_bytes':len(req),'request_sha256':sha(req)}))
