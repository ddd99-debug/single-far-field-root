# Exact-bound independent review of R4 static rank and symmetry theorem v1

Terminal verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY. SPECTRAL_GEOMETRY_NONAUTHOR; history-aware separate reviewer.
Requested model gpt-6-astra/ultra; effective backend UNVERIFIED.
Original unrestricted problem remains UNRESOLVED.

## Frozen inputs and exact passed scope

Full phase_080/tasks/R4/PROOF.md:
SHA256 c2c8863263aba0b68cc7a62c63efafd1551dc9900ff007867f1a15aa50c24c0d.

Full phase_080/tasks/R4/STATEMENT.md, computed on disk:
SHA256 31635ba9c16d90206a5c57e9e9a3dd766aed78f94fb1e9a165c78465b15b3512.

Complete exact carrying Module0a (statement and proof) and relevant true-defect Lemma1/foundations were read from
staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md,
SHA256 7b29df9d480b0ab4736fe3cb0275c6b8a517ab0ea8d4c5a18a5d62150c1f027a.
The prior verdict is not a proof premise.

No unsupported mathematical implication was found in the five selected assertions under the explicit one-active static-pair scope in the frozen proof. The exact rank identity itself holds for every single nonempty admissible obstacle as stated. The geometry-symmetry consequence is conditional, and the cyclic sector statement needs individual invariance.

This report is bound to v1. A proposed subsequent direct original-multiple-component extension has been discussed with the root but is not silently incorporated into the v1 acceptance.

## Complete real/complex rank audit

Let S contain N distinct directions and I=S intersect (-S). I is itself antipodally symmetric.

A relation among U_e and conjugate(U_e) on ANY nonempty open subset of the connected actual exterior extends by analytic unique continuation through that actual exterior. Its finite incident sum is O(1/r) because every physical scattered field and its conjugate is O(1/r). Spatial averaging of |P|^2 kills cross frequencies and gives sum of squared combined coefficients; the O(1/r) decay gives zero limiting mean. Thus the incident frequency coefficients vanish separately. This gives precisely a=b=0 off I and b_e=-a_(-e) on I, with no missing scalar or conjugation.

The remaining scattered relation has one outgoing and one incoming part. The radial sequences r=2pi n/k and r=(2pi n+pi/2)/k separate the two far-field amplitudes. Outgoing Rellich applied to A and conjugate(B), then continuation in the connected exterior, makes both zero. The whole physical boundary condition therefore gives P_a=0 on EVERY boundary component.

Conversely, a whole-wall-zero finite incident polynomial P_a has zero scattered solution by actual exterior uniqueness. Its conjugate is also whole-wall-zero; because I=-I, its coefficient vector is conjugate(a_(-e)). Conjugating that physical zero scattered combination gives exactly the incoming combination needed for b_e=-a_(-e). Hence the complex relation kernel is linearly and bijectively N_D(I), and its complex nullity is r_D(I). This proves exactly 2N-r_D(I), not merely a bound and not 2N-2r.

The complete E_j is the complexification of its real eigenspace, so its complex dimension equals the REAL dimension of real modes. Counting U and conjugate(U) in that space does not double m_j. No freely prescribed cavity basis or independently introduced incident experiment is substituted.

## Full-wall affine-plane lemma

If all relevant directions obey t dot e=beta for one fixed nonzero real t, the entire finite polynomial has the exact translation identity
P(x+s t)=exp(ik beta s)P(x).
For nonzero P choose an interior material point with P nonzero, possible by analyticity. The first exit of its ray from the connected interval of the bounded open material has a finite boundary endpoint; the translation factor remains nonzero there. This contradicts the COMPLETE zero wall. All material components are subject to that wall condition. No actual physical field is evaluated inside its own solid; only the entire incident polynomial is.

This proves r_D(I)=0 whenever I is empty or affine-planar, as stated. It also proves independence of the scattered far fields for an affine-plane S using actual Rellich and boundary data. The condition on I is correctly weaker than the condition on S.

## Exact rough-defect dependency and hidden geometry

The carrying reduction proves finite separated filled components without assuming finitely many hidden-fluid components or finitely many wall intersections. It assigns complete material components, constructs smooth artificial enclosures with whole boundaries in E, and proves recombined-exterior connectivity by first exits along ORIGINAL physical-exterior paths. Its nonempty-obstacle check retains the coefficient-one plane. Its actual open gluing matches fields and derivatives on open overlaps, not just zero traces. All retained C is physical and positively separated from the selected active K.

In the one-active class, Omega_j=int(K) intersect G_j is a bounded open true-fluid defect. At an own physical wall the actual field has zero trace. At any other defect-boundary point lying in G_j, the point lies on the other material wall at the outer boundary of K and is approached from E; actual field equality in E transfers that zero trace. A bounded hidden-fluid component is inside K; its internal material boundaries are handled by the own-wall condition and no equality of the two fields inside it is assumed.

The actual smooth field extended by zero across its OWN smooth wall is Lipschitz near compact K. This gives |U|<=L dist(x,boundary Omega_j). Distance cutoffs have error gradients uniformly bounded on shrinking interior boundary layers whose measure tends to zero. Mollification of each compactly supported cutoff proves H_0^1(Omega_j). This works on every disconnected/rough part at once and uses no artificial trace theorem. The restricted field solves Helmholtz weakly on its true fluid domain. Zero extension into a cube and compact embedding make the ENTIRE eigenspace finite dimensional.

These facts apply separately to every actual direction whose data equality has been established, since K and the domains are geometric and unchanged. Restriction of all physical fields to any nonempty open subset of Omega_j retains the exact rank by continuation through G_j. Thus m_j>=2N-r. Equality of the original actual far-field columns on I makes their zero-combination kernels, and hence N_(D1)(I),N_(D2)(I), equal. This is not inferred merely from equality at the single original d.

## Pair-permuting covariance versus individual action

For g(x)=Qx+b, direct substitution checks the unit-amplitude covariance:
U_(gD)(x;Qd)=exp(ik(Qd) dot b)U_D(g^-1x;d).
The scattered far-field phase is exp(ik(Qd-theta) dot b), from the outgoing radial translation asymptotic. Both formulas retain the ORIGINAL incident amplitude, and the multiplier is identical for the two transformed obstacles.

Therefore a symmetry of the COMPLETE unordered pair propagates the originally supplied equality at d to each actual orbit direction Q_gd. It may exchange the labels. This uses physical covariance, not a second measurement, time-reversal reciprocity, or equality of an exterior operator. Symmetry of A_j alone with a nonsymmetric retained C does not suffice.

In the v1 one-active class, the unique differing filled K is invariant under the unordered pair action. An exchange symmetry maps Omega_1 to Omega_2; it does NOT act on one fixed individual eigenspace. The orbit rank count does not require such an individual action and is valid nonetheless. A reflection or central inversion with Qd distinct from d gives two distinct directions, so m_j>=4 on every genuine defect. If Qd=d only the inherited bound m_j>=2 follows.

IMPORTANT ASSEMBLY LIMIT: C084 recombination of a general multi-active symmetric pair need not preserve the original symmetry. V1 cannot be read as proving that the one-active reduction preserves the symmetry assumptions. Its single-active hypothesis must remain explicit unless a separate direct multi-component proof is frozen and reviewed. The root has been notified.

## Cyclic phase normalization and every sector

For individual invariance under the order-N rotation about o, the entire actual exteriors and their defects are invariant. In centered coordinates,
W_l(y)=exp(-ik d_l dot o)U_(d_l)(o+y)
=exp(-ik d dot o)U_d(o+R^-l y).
I checked the translation phase using b=o-R^l o; it cancels exactly as displayed.

Hence T W_l=W_(l+1) for T v(y)=v(R^-1y). Orthogonal pullback preserves H_0^1 and weak Helmholtz on a rough invariant open defect. The DFT sign gives T V_q=omega^q V_q. Since T is real, T conjugate(V_(-q))=omega^q conjugate(V_(-q)), placing both vectors in the SAME q-sector.

The orbit is in an affine plane in direction space and has N distinct directions when d is nonaxial. Thus the original 2N fields and conjugates are all independent by the exact physical rank theorem. Invertibility of the DFT, applied independently to the unbarred and barred families with the q->-q reindexing, retains all 2N independent vectors. Each sector therefore contains two independent vectors, including the self-conjugate q=0 and, when applicable, q=N/2 sectors. No sector is omitted and no total-dimension argument is substituted for these individual lower bounds.

This use of T would be invalid for a rotation only exchanging the obstacles; the frozen proof correctly excludes that case.

## Independent provenance/same-scope test

The original S={d} bound m_j>=2 is exactly carried two-phase independence, not a new original static consequence. The use of finite eigenspace dimension against independent incident fields is classical Schiffer methodology. Native theorem search was actually performed in this audit and returned no directly applicable exact doubled-rank theorem; its raw result is retained. Absence of a hit proves no novelty.

A targeted native memory search exposed historical C059/C064/C077 records, including large proof-containing records that were truncated in the tool display. This reviewer therefore does NOT claim pristine blindness or complete reading of that broad returned history. The raw returned object is preserved as provenance, not as proof evidence.

After the root designated precise comparison files, this reviewer fully read phase_071/SUBMITTED_STATEMENT.md and phase_071/P_CORE.md. Their C077 result starts from exact quartic circular-contact jets and local C3 sheet invariance, excludes the complete nontrivial local characters by a resonance/finite-boundary-order argument, and propagates a local equality to the far sphere under a checked common-access hypothesis. Its additional finite-aperture construction has separate geometric hypotheses. It does not assert the current complete-defect sector dimension bound.

The hypotheses and conclusion are thus distinct: R4 requires individual COMPLETE obstacle symmetry for the sector count, but no quartic exposed circular collar or smooth defect mouth, and it allows both sectors provided their complete multiplicities are sufficiently large. C077 supplies a local character annihilation under its explicit collar jets and obtains a global contradiction via checked access. They share character projectors, physical continuation and prescribed-plane forcing as methods. No global priority or literature novelty is certified by this review.

R4's R2 countertest is explicitly diagnostic only, not a premise of the five selected assertions. Its detailed construction was not re-audited here. Dropping r for arbitrary direction supports is not part of the passed theorem. The displayed off-center-ball fixed-direction symmetry diagnostic checks directly from translation covariance and the nonzero actual ball far field.

## First open original arrow and reproduction

No symmetry group, additional independently matching direction, low multiplicity, or deficient character sector follows from the original unrestricted hypotheses. The first open original arrow is obtaining a restrictive static physical condition for an arbitrary original matched pair without assuming one of those extra properties. In particular S={d} alone returns only m_j>=2.

Reproduce by recomputing the exact hashes, reconstructing the relation-kernel bijection and full-wall ray argument, following the complete rough-defect zero trace, and checking the two separate kinds of group action and their phase normalization. The proof does not require a numerical residual, added wall, repair path, fictitious incidence, or a model verdict. No verifier service, descendant, Git or Goal operation was performed by this reviewer.

Terminal verdict: CHECKPOINT.

