from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path(__file__).resolve().parents[1]; G=A/'native/generation'; M=G/'results/c146'; R=G/'data/c146.refs'
P=M/'review_003'; V=Path('C:/Users/dell/src/Rethlas/agents/verification'); VD=V/'data/c146_20261018T142126Z_review003.refs'
now=datetime.now(timezone.utc); sha=lambda b:hashlib.sha256(b).hexdigest()
K=json.loads((A/'RUN_CONTRACT.json').read_bytes()); reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())
assert now<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert reg['native_verifications_inflight']==0 and len([r for r in reg['roles'] if r['state']=='active'])<2
assert not P.exists() and not VD.exists()
P.mkdir(); VD.mkdir(); (P/'dependencies').mkdir()
def put(n,t): (P/n).write_text(t,encoding='utf-8')
def save(n,x): put(n,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
statement=r'''# C146 packet003: complete real-shell reset and its actual noncancellation

This is a limited method-exclusion candidate, not the main same-Q transport theorem, not T_QN, and not general CB uniqueness. Do not inherit any previous verdict for the new proof.

Use the exact original C146 hypothetical same-data pair D compactly contained in K={sum(y_j^4+y_j^2)<1}, with the specified smooth CB assumptions, fixed kappa>0, original unit plane p_+=exp(i kappa delta.y), complete sharp p_- and fields U_sigma, and real material-to-fluid normal densities q_D^sigma. Let Y_*=A+B(n+i t) be the actual support endpoint, B>0, with the supplied full matching ambient ball G and same-Q zero labels. All supporting geometries and actual traces are those of this pair; q_D is not a free load.

A. In the actual neighboring real contact family A', with outward normal n', tangent t' and source graph v=A'-f(eta,xi)n'+eta t'+xi l', the targets Y_s=A'+(B-s)n'+iBt' have the unique actual constrained source minimum m_s=-2Bs+s^2 for small s>=0; the complementary-source cut gap persists. Set d_{A',0}=1+B f_xixi(0)>0. For the principal real-D layer, evaluated at s>0, the full-target antiholomorphic derivative satisfies

lim_(s down to0) sum_j n'_j partial_barY_j S_D,pr^sigma q_D^sigma(Y_s) = q_D^sigma(A')/(4 sqrt(d_{A',0})),

with a controlled local O(sqrt(s)) error for this actual compact family. The proof must include all Jacobians, the exact coarea/Morse change, and all actual source points. No delta pullback is evaluated directly at the fold.

B. In every ambient neighborhood of Y_* contained in G, the principal-reset full expression Uhat_sigma=p_sigma-S_D,pr^sigma q_D^sigma has a nonzero distributional antiholomorphic derivative represented by a continuous function on a smaller open set, in one fixed real direction there, for both original phases. This holds even if q_D vanishes to infinite order at A. Therefore this reset cannot be a holomorphic continuation on an endpoint neighborhood. The already known true U_sigma remains holomorphic; its local correction cancels this defect. This does not assert nonvanishing at all targets, at a new Q point, or at a far arriving branch.

C. For the real artificial source Gamma_epsilon and the actual fluid shell between it and D, the complete slit/rim/outer-edge/D-cap transfer described in FULL_GREEN_PERIODS section6 gives exactly Uhat_sigma (G16). The finite-excision identity (G14) retains both Green terms and all fluid boundary pieces. The weak limit is only the full-target distributional limit specified in the proof; no standalone divergent rim term is discarded or assigned a finite value. Material penetration does not require a field in solid. This PARTICULAR transfer consequently fails as a new holomorphic entrance by A-B. This is not an exclusion of every compensated source construction.

D. For a real outer sphere Sigma_R enclosing K and O_R={X+iI:|X|+|I|<R}, the complete actual two-trace sphere Green period is p_sigma on O_R, with the original radiating/sharp labels. Hence using p_sigma minus that period alone gives the identically zero ambient function and fails the actual initial normal Cauchy germ. The missing inner full Cauchy face is retained by (G21); its traces at an unpaid target are not known. Expanding spheres containing balanced far targets cannot be treated as fixed compact sources with a uniform O(1/L) estimate. Their two exact periods have product one. This rules out only the specified outer-enclosure shortcut.

The source-current formula and Green identities have antecedents; the added noncancellation test is their actual-density Abel limit and the completed route diagnosis. Correctness, novelty and terminal contribution must remain separate. No new middle-useful Q-zero crossing, far correction estimate, original-pair exclusion, T_QN, general CB result or Lean proof is claimed. Sections of the supplied appendices not needed for A-D are not silently accepted.
'''
put('STATEMENT_PACKET_003.md',statement)
parts=[]; extras=[]
for name in ('ABEL_FOLD_TEST.md','FULL_GREEN_PERIODS.md'):
    raw=(M/name).read_bytes(); dest='FROZEN_'+name; (P/dest).write_bytes(raw)
    parts.append('\n\n---\n\n# Complete author original '+name+'\n\n'+raw.decode('utf-8-sig'))
proof='# Complete frozen proof for C146 packet003\n\nExact submitted scope is A-D in STATEMENT_PACKET_003.md. Original author status sentences are provenance; no earlier acceptance is inherited for these new parts. Other auxiliary calculations in the full appendices are supplied for context and are not stronger conclusions.\n'+''.join(parts)
put('PROOF_PACKET_003.md',proof)
deps='''# Exact dependencies for C146 packet003
The complete actual support/endpoint source-gap proof and physical Green/plane/sharp foundations are supplied in the 39 immutable C145 dependency originals. The actual local A0 minimum calculation used here is supplied as the complete C146 packet001 proof, and the artificial real source construction as complete packet002 proof. Check the original statements and proofs rather than importing correct labels. The current formula from author C145019/020 is not accepted by inheritance: the complete proof must derive/check the specific current used by A-D. Source019 is present in the bound complete proof; source020 is included as an actual complete original.
The new actual coarea/Abel limit and nearby-contact/nonzero-density argument are in FROZEN_ABEL_FOLD_TEST.md. The complete slit/rim/cap and outer-sphere calculations are in sections6-7 of FROZEN_FULL_GREEN_PERIODS.md. Independent checking should identify any missing distributional trace/regularization or unjustified target holomorphy. All source values are in actual fluid; no analytic smooth-D complexification is assumed. The endpoint ball is old and is not a new Q arrival. No external continuation theorem or new source-search result is used.
'''
put('DEPENDENCIES_PACKET_003.md',deps)
rows=[]
for e in json.loads((R/'SOURCE_BINDINGS.json').read_bytes())['sources']:
    if not e['local_name'].startswith('C145_dependencies/'): continue
    src=R/e['local_name']; b=src.read_bytes(); assert len(b)==e['bytes'] and sha(b)==e['sha256']
    dst=P/'dependencies'/src.name; dst.write_bytes(b); (VD/src.name).write_bytes(b)
    rows.append({'packet_path':dst.relative_to(P).as_posix(),'actual_bytes':len(b),'actual_sha256':sha(b),'original_binding':{'ref':e['ref'],'path':e['path'],'bytes':len(b),'sha256':sha(b)},'verification_relative_path':(VD/src.name).relative_to(V).as_posix(),'actually_provided':True})
for n in (1,2):
    for kind in ('STATEMENT','PROOF','DEPENDENCIES'):
        src=M/f'review_{n:03}'/f'{kind}_PACKET_{n:03}.md'; b=src.read_bytes(); name=f'C146_REVIEW{n:03}_{src.name}'
        (P/'dependencies'/name).write_bytes(b); (VD/name).write_bytes(b)
        rows.append({'packet_path':'dependencies/'+name,'actual_bytes':len(b),'actual_sha256':sha(b),'original_local_path':str(src),'verification_relative_path':(VD/name).relative_to(V).as_posix(),'actually_provided':True,'no_verdict_substitution':True})
for n in ('STATEMENT_PACKET_003.md','PROOF_PACKET_003.md','DEPENDENCIES_PACKET_003.md','FROZEN_ABEL_FOLD_TEST.md','FROZEN_FULL_GREEN_PERIODS.md'):
    b=(P/n).read_bytes(); (VD/n).write_bytes(b); extras.append({'name':n,'bytes':len(b),'sha256':sha(b)})
instructions='''# One fresh non-author native audit, C146 packet003 only
Independently check A-D without presuming truth or failure. Focus on all-source complementary cut gaps for moving contact centers without convexity/analyticity of D; exact coarea factor and real normal sign; actual smoothness of the current on a full open m<0 target neighborhood; flat density zeros and the legitimate zero-extension argument; both phases; complete two-layer signs, cut/rim/D-cap and artificial-wall terms; legality of the weak target regularization with smooth D and no lost edge term; the actual outer-sphere radiation and entire plane charge; and the initial full Cauchy-germ mismatch.
Reject a formal current with unproved noncancellation, an illicit field-in-solid evaluation, or a distributional operation not justified by the exact finite-excision/weak formulation. Do not infer main transport, a new zero-Q point, or physical uniqueness from this method exclusion. State exactly what is accepted and what is not. Read every carrying original in full as needed; do not inherit their verdict in place of proof. Later author files are outside this request.
Do not spawn roles, invoke nested verification or Horizon, create/resume a Goal, launch Pharos, modify shared configurations or permissions, or retry refused tools through another entry. Root coordinator and original author are the other two roles. Requested gpt-6-astra/ultra, backend attestation UNKNOWN; per-call bound3600s; hard stop2026-10-19T00:21:26Z. Return the installed structured verdict and exact errors if any. This local review does not terminate C146.
'''
index='\n# Complete actually supplied dependency paths\n'+''.join('\n- '+r['verification_relative_path']+'; '+str(r['actual_bytes'])+' bytes; SHA-256 '+r['actual_sha256']+'.' for r in rows)
put('ACTUAL_REVIEW_PROMPT.md',instructions+index)
request=json.dumps({'statement':statement,'proof':proof+'\n\n'+deps+'\n\n'+instructions+index},ensure_ascii=False).encode(); (P/'REQUEST.json').write_bytes(request)
save('DEPENDENCY_BINDINGS.json',{'sources':rows,'complete_supplied':True,'no_verdict_inherited':True})
save('NATIVE_DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'files':rows,'native_workspace':str(V),'provided_root':str(VD),'complete_packet_files':extras})
save('REQUEST_BINDING.json',{'at':now.isoformat(),'request_sha256':sha(request),'request_bytes':len(request),'statement_sha256':sha((P/'STATEMENT_PACKET_003.md').read_bytes()),'proof_sha256':sha((P/'PROOF_PACKET_003.md').read_bytes()),'dependencies_sha256':sha((P/'DEPENDENCIES_PACKET_003.md').read_bytes()),'new_non_author_context':True,'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','source_count':len(rows),'dispatch_performed':False,'later_author_notes_not_accepted':True})
save('INFLIGHT_STATE.json',{'status':'PREPARED_NOT_DISPATCHED','at':now.isoformat(),'request_sha256':sha(request)})
(P/'NATIVE_PREPARATION_SCRIPT.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'status':'PREPARED_NOT_DISPATCHED','source_count':len(rows),'request_bytes':len(request),'request_sha256':sha(request)}))
