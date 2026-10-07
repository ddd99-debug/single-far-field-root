# C1 hidden mismatch theorem and exact C2 core arrow

CLAIM_ID=C122-C1-HIDDEN-ANGLE-001, version 001. Author derivation; no independent acceptance. Object: the actual pair C122-C1-GEOM-001 in 004, with its fixed original k,d,p and Sigma. This is a mechanism test, not a proposed same-data counterexample.

## Precise local theorem

Let D_1,D_2 be any bounded one-sided smooth obstacles with connected own exteriors, and let U_j be their actual sound-soft total fields for the same fixed coefficient-one plane p. Let H be any connected component of their common fluid. Suppose q belongs to both walls and boundary(H), the wall normals are nonparallel there, and their angle alpha satisfies alpha/pi irrational. Then U_1-U_2 is not identically zero on ANY nonempty open subset of H.

No equality of far fields is assumed. H may be bounded or unbounded. The statement concerns actual p-fields, so the required nontrivial real component is proved from the physical source, not posited for an arbitrary Helmholtz germ.

## Dependencies and complete proof

The nearest carrying proof is inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md, read in full, particularly its finite-boundary-order lemma and Lemma E. Only the local finite-jet argument is reused; its final global exposed-set conclusion is not extended by fiat.

Assume U_1-U_2 vanishes on some open subset of H. Interior Helmholtz analyticity and connected continuation, in H only, give U_1=U_2 throughout H. At q, take smooth extensions of Re U_j across their own walls solely to represent boundary jets; neither extension is asserted to solve the PDE in material. Every derivative of these two extensions agrees at q, because those derivatives agree on H and have their actual smooth boundary limits.

Re U_1 cannot vanish on an open subset of its connected own exterior: interior continuation would make it zero globally, whereas at x=(2 pi n/k)d one has Re U_1=1+O(1/n). The C033 finite-boundary-order lemma therefore supplies a least finite nonzero order m of its jet at q. Let P_m be the common nonzero leading real homogeneous polynomial. The true-side equation implies Delta P_m=0. Substituting the two smooth wall parametrizations in the two zero Dirichlet traces shows that P_m vanishes on both tangent planes.

Choose the z-axis along the intersection line of those tangent planes. Write P_m=sum_a z^a p_a(x,y), and choose the largest a with p_a nonzero. Harmonicity implies Delta_(x,y)p_a=0, since p_(a+2)=0. Each p_a vanishes on the two transverse lines obtained from the tangent planes. Its homogeneous degree n=m-a cannot be zero. In polar coordinates it is rho^n(A cos(n theta)+B sin(n theta)). After rotating one zero line to theta=0, A=0 and B is nonzero. The other zero line then gives sin(n beta)=0. The angle beta between the two lines is alpha or pi-alpha, so alpha/pi is rational. This contradicts the hypothesis. All PDE continuation stayed in actual common fluid or in one actual own exterior.

Thus the difference is not zero on any open subset of H. In particular, for every ball B compactly contained in H,

    ||U_1-U_2||_(L2(B)) > 0.

This is qualitative positivity, with no uniform lower bound, stability estimate or numerical certificate.

## Application to the frozen finite CB geometry

004 supplies exactly one hidden common-fluid component H. Either inner intersection circle has angle alpha=pi/sqrt(2), so the theorem applies to the actual fields of the frozen pair. Hence their hidden fields differ on every nonempty open part of H. The exposed circles instead have angle pi/6, satisfying the old necessary rational-angle condition.

The norm of the EXTERIOR response R remains UNKNOWN. This construction is NOT a counterexample to CB uniqueness and is NOT a logical counterexample to an implication conditional on R=0. It proves that, on this lawful geometry, any attempt to force hidden equality from R=0 must do substantive physical work and would yield a subclass exclusion if successful. Geometry and connectedness alone do not provide that step.

## Frozen core arrow for a fresh C2

FIRST_OPEN_ARROW=C122-C1-EXTERIOR-TO-HIDDEN-001:

    For the same frozen C122-C1-GEOM-001 actual pair,
    R=Tr_Sigma(U_1-U_2)=0  ==>  (U_1-U_2)|H=0.

This arrow is NOT proved and is not asserted as a general theorem. If C2 proves it, combine it with the proved local hidden mismatch to obtain R!=0 for this geometry. If C2 finds that it is merely another statement of the unresolved physical matching problem, the appropriate outcome is a recorded failed route, not an invented uniqueness proof. A different nonlocal contradiction from R=0 is also a lawful replacement, provided it uses this same object and both actual Cauchy datasets.

## First unsupported line in a whole-boundary propagation attempt

On each outer exposed wall face, equality in O provides the opponent's zero trace and the common jets. To reach that wall's hidden inner face along the connected entire torus, one must pass through a wall strip buried in the OTHER material. The other actual total field is not defined there. Continuing the equality along this path therefore leaves its mathematical domain. No boundary connectedness or scalar phase identity repairs the missing field.

In the base coordinates, the exposed outer and hidden inner faces of wall i have |theta_i|<pi/2. The intervening wall strips pi/2<|theta_i|<L lie in the other material; this remains true after the common diffeomorphisms. The four intersection circles, the two material-overlap components and all hidden interfaces are retained. This is an exact geometric failure of the proposed continuation argument, not a spectral guess.

## Actual full source constraint, to prevent a free-annihilator replacement

With nu_j material-outward and q_j=partial_nu_j U_j on the COMPLETE physical wall, define

    S_j q_j(x)=integral_(boundary D_j) exp(ik|x-y|)/(4pi|x-y|) q_j(y) dS_y.

Distributional Green representation gives E_j=p-S_jq_j, where E_j is the actual U_j in G_j and zero in D_j. Consequently S_jq_j=p on the whole OPEN D_j. This is a sourced interior identity; it does not evaluate U_j in its solid. On common fluid,

    U_1-U_2 = S_2q_2-S_1q_1.

Under a hypothetical R=0 this difference is zero on O, and it is also zero on the two material-overlap components because both single-layer potentials equal the SAME original p there. On H it is rigorously nonzero by the local theorem. The two q_j are fixed by their actual exterior scattering problems, not freely chosen densities satisfying only a far-field annihilation condition. Mere zero outer radiation does not erase the hidden field or its two traces.

The representation sign can be checked from (Delta+k^2)Phi=-delta and (Delta+k^2)E_j=q_j delta_(boundary D_j). The residual E_j-p+S_jq_j is an entire outgoing Helmholtz field and hence zero by the read Rellich/continuation argument. Every wall source is retained. No boundary-only single-layer equation is used to evade an interior resonance.

## Novelty, scope, and reproducibility

The local irrational-angle exclusion is a direct scoped corollary of the old C033 proof. The contribution of this author attempt is the fully specified complementary CB geometry, its exposed-versus-hidden distinction, and the concrete source-specific failure test for a proposed global continuation. No world-first or corpus-wide novelty claim. C2 must not substitute a sphere, infinite cylinder, free two-phase field or an independently loaded chamber.

Check 004's exact geometry first, then reconstruct the local finite-jet proof here from C033. Reproduce the source sign independently. There are no finite-mode truncations, floating calculations, actual scattering simulations, optimization steps or verifier requests.
