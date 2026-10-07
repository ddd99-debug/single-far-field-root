from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('ATTACK.md', '''# Downstream physical pair test while req1 is independently checked

The full req1/S/P is frozen after submission. Its current status is a complete candidate awaiting the actual verifier. This file records further author research; it is not included in req1 and is not claimed to be covered by its eventual verdict. The original Goal is unresolved.

## 1. The exact third-member inference cannot be used for an isolated pair

Let D_1,D_2 be an actual same-plane pair and E their unbounded common exterior. At an edge of an opening, both fields have the same exterior jets whenever the point is on both boundaries. That assertion does not force the two outward normals to agree if the common gradient is zero. In the new proof, tangency came instead from TWO OTHER boundaries, D_j,D_l, which coincide on the opening and have E as their own pairwise exterior. Their common tangent normal produces an entire exterior halfspace in the tangent cone of E. The third obstacle cannot enter that halfspace. For a pair there is only one other boundary: the exterior cone is generally the intersection of two different halfspaces, and this inference fails.

I tested whether the first nonzero actual field jet repairs that missing inference. Suppose a contact of a pair is transverse, so the exterior halfspaces meet in an open cone. Approaching the contact through E identifies all jets of U_1,U_2. Each real component is smooth up to its own wall and is nonzero in its connected exterior. The direct finite-order lemma then gives a nonzero common homogeneous harmonic leading polynomial P. The whole Dirichlet traces make P vanish on both tangent planes. These Cauchy restrictions are weaker than P=partial_n P=0 on ONE plane, which was the contradiction at a tangent opening.

The leading-jet test only quantizes a possible transverse angle. For a harmonic polynomial zero on a plane, reflection gives odd symmetry: P(x)+P(Tx) is harmonic with both zero value and zero normal derivative on the plane, hence is zero by the polynomial coefficient recursion in N. Two such odd reflections imply invariance under their composition, a rotation through twice the angle alpha about the intersection line. If alpha/pi is irrational, continuity of the rotation action forces invariance under every axial rotation. Since P vanishes on a meridian plane, this would force P=0. Thus a transverse actual contact must have rational alpha/pi. This is a local necessary test, not a classification of its global physical realization. Finite order does not exclude all rational angles. I am not claiming a new general nodal-angle theorem or submitting it as a separate result.

## 2. The remaining local case is not eliminated by complex phase

It would be incorrect to force the common leading polynomial to have a constant complex phase and then extend that conclusion to the whole physical field. Two real components can have different leading orders, and higher harmonic terms can carry phase variation. The complete same-plane solutions have linearly independent real parts on every nonempty open exterior set; the finite-order contact proof uses one such real component, not a global real-phase reduction. No arbitrary polynomial or prescribed load has been substituted for an actual physical pair.

## 3. Nested separated zero walls have no opening edge to test

For an actual nested pair D_- strictly inside D_+, connectedness gives E=G_+. Equality of the far field makes the SAME actual p+s zero on both complete boundaries, with s outgoing on G_-. The outer wall can be separated from the inner wall everywhere. The opening of the inner obstacle in boundary(K)=boundary(D_+) is then a whole closed surface (or a union of whole components); it has no edge. This is compatible with the clopen-opening conclusion, and the accessible-contact proof has no point at which to apply.

The exact remaining conditions in this case are the full Helmholtz equation for p+s on G_-, coefficient-one p=exp(ik d dot x), outgoing s, nonzero total field, and simultaneous whole zero traces on two distinct admissible real walls. Restricting to the bounded difference yields a Dirichlet eigenfield, but that implication was already known and does not produce the required global p+s. The new boundary-frequency proof supplies no inverse for the actual outer regular source. It cannot be used to interchange the radius/parameter quantifiers in the earlier canonical constructions. Their full first field and their fixed-nonzero-parameter entire-incidence question remain unexcluded.

I also tested a direct Green energy contradiction for this actual nested field. On the bounded difference, the zero traces give integral |grad U|^2=k^2 integral |U|^2. The imaginary flux is zero on both walls. These are compatible with a nonzero complex eigenspace and do not force the outgoing part to vanish in the exterior. Extending the restricted field by zero introduces its actual normal-derivative surface sources on the two walls. Applying Rellich to that zero extension would delete those sources and repeat the excluded inference. No sign-definite new identity was obtained from the full plane in this test.

## 4. Why finiteness itself does not generate a continuation or a contradiction

A finite same-data class has inclusion-minimal members and maximal members. This alone gives neither a continuous same-data path between two of them nor an admissible same-data intersection. For a crossing pair, intersecting or filling the obstacles changes the boundary to an envelope with a potential corner. Smoothing that envelope need not preserve its exact zero trace. For disconnected bounded common exteriors, the two actual field branches have not been shown to agree there. No third smooth member with the same pairwise hull has been constructed for a general pair; assuming one would reinsert the hypothesis that the contact proof needs.

Therefore the new full-fiber finiteness candidate would remove the genuine infinite geometric-degeneration alternative without deciding whether the remaining finite class can contain two members. This downstream attack has been executed, rather than treating the finite theorem as original success. It has not yielded a complete new pair exclusion or an admissible counterexample.

Exactly one first unproved physical arrow at this checkpoint: exclude or exactly realize a distinct pair remaining in the finite same-plane fiber, including the possibility of separated nested whole zero walls for one actual p+s. An auxiliary incidence, local jet, or additional geometric restriction cannot discharge this arrow.
''')
put('RESEARCH_MAP.md', '''# Compact phase009 scope comparison

The completed phase006 map and the frozen phase008 map remain unchanged. Only the newly consequential finiteness/contact relation is compared here.

| Source assertion | Relation to phase009 candidate | Proof status and use |
|---|---|---|
| C015 supplied f018.md: data radius, finite inclusion chains, volume per filled-difference component; explicitly leaves nonnested fiber finiteness open. It also reports earlier local discreteness/no continuous path. | Full-fiber finiteness is stronger than these stated conclusions. The local contact tool is not counted as a new local-discreteness principle. | f018's exact statement was re-read. Its absent carrying proof is not imported. The required radius/menu facts are rederived in the complete phase008 proof supplied in req1. |
| Phase008 S1/P and S2b/P2b: finite complete exterior menus and finite upper fibers; infinite fixed-hull reduction; actual source-bearing compactness, macroscopic cavities and shrinking openings. | The new candidate closes the remaining infinite fixed-hull alternative via three-member geometry and accessible tangent contact. It does not improve the numerical cavity constant or use a source-free limit. | Exact S1/P mathematics is reproduced in C/P/req1 and independently checked afresh with the candidate. S2b compactness and its old verdict are not premises. |
| Phase008 EDGE: at a relative opening edge every field has zero value/gradient and common exterior jets. | The new argument proves the needed edge geometry directly, adds common tangency using a third actual member, chooses an accessible contact, and excludes it through finite boundary order. | EDGE was read, but is not used as a historical certified premise. Its proof and scope stay frozen. |
| Banerjee--Garofalo 1605.02363v1, Theorem 1.1, carrying frequency/shifted-center proof. | Classical boundary unique continuation supplies the method. N proves the exact qualitative constant-coefficient smooth-boundary case directly, with harmonic lift and every weighted boundary term. No claim of novelty for boundary unique continuation. | Primary PDF/text obtained and relevant proof read. The general variable-coefficient theorem is stated for provenance and not used as a black box. Kenig--Zhao's downloaded longer singular-set paper is not a dependency. |

The finite original fiber need not yet be a singleton. The actual post-submission pair test is ATTACK.md and is outside req1's verification scope. No global literature-priority claim is made. The earlier canonical affine/exponential-gap global-incidence route remains unchanged and unexcluded; no F/core application is claimed in phase009.
''')
put('DEPS.json',json.dumps({
 'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'009','original':'UNRESOLVED',
 'candidate':'S.md','request':'req1.json','proof':'P.md',
 'closure':[
  {'node':'physical_PDE','assumptions':'original fixed k,d, coefficient-one plane, entire boundary zero, outgoing scattered field, connected exteriors, C-infinity one-sided boundary','proof':'C.md basic local analytic/Rellich/regularity facts'},
  {'node':'finite_menu','statement_source':'../phase_008/S1.md','proof_source':'../phase_008/P.md','materialized':'C.md','use':'uniform locally finite exterior-menu graph and infinite homogeneous subfamily','old_verdict_is_premise':False},
  {'node':'finite_boundary_order','proof':'N.md Lemma 1','inputs':'harmonic lift, weighted Rellich identity, O(r^2) center shift, dyadic log-convexity','external_black_box':False},
  {'node':'accessible_tangent_contact','proof':'N.md Lemma 2','inputs':'finite boundary order, smooth Taylor expansion, exact positive-gap integral, harmonic polynomial Cauchy recursion'},
  {'node':'actual_three_member_geometry','proof':'N.md Lemmas 3--4','inputs':'one actual pairwise E, complete matching physical zero traces, real one-sided smooth walls, accessible surface disk'},
  {'node':'finite_fiber','proof':'N.md Lemma 5 and final theorem','inputs':'disjoint clopen openings on one compact smooth boundary and the full finite-menu reduction'}],
 'not_dependencies':['old PASS','phase008 normalized limits','phase008 cavity volume constant','phase008 EDGE verdict (none existed)','canonical F/core','Kenig-Zhao singular-set theorem'],
 'post_submission_author_only':'ATTACK.md',
 'first_open_arrow':'Exclude or exactly realize a distinct pair remaining in the finite same-plane fiber, including separated nested whole zero walls for one actual p+s.'
},indent=2))
(p/'RESUME0.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md','''Phase009 ACTIVE; req1 is currently in the actual independent verify_proof_service, invoked with exact S/P strings. Do not alter S.md, N.md, C.md, P.md, req1.json or the frozen phase008 sources. Read NEXT_ACTION, N and ATTACK. The complete new candidate proves unconditional full-fiber finiteness through a direct boundary-frequency lemma, three-member tangency, accessible opening contact and finite components of one actual boundary. It is not yet accepted pending the real verifier. Original Goal UNRESOLVED. ATTACK records the actual downstream isolated-pair test, outside the request. Exactly one first open original physical arrow: exclude or exactly realize a distinct pair remaining in the finite same-plane fiber, including separated nested whole zero walls. No source-free limit, pure-plane endpoint, uniform normalization or original uniqueness has been inferred. Preserve all sources and any response/failure. Continue substantive repairs if the verifier finds an error.
''')
print('saved downstream attack, bounded map, dependency closure, and active resume')
