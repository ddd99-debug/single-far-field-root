# Local actual response and exposed-access audit for the real-phase candidate

AUTHOR_RESEARCH ONLY. This is an optional elaboration of ROOT_REAL_PHASE_DIRECTION_TEST.md, not an accepted result or a replacement for native independent review. The original static ambiguity is assumed, never constructed or excluded. All old walls and the actual same-plane background remain.

Let x0 belong to an open strict exposed patch of Gamma1 inside G2, with its Gamma1 fluid half contained in E. Let q=partial_nu1 U1(x0) be nonzero. Because U2 is genuinely analytic in a full neighborhood of x0 and equals U1 from that fluid half, U2(x0)=0 and grad U2(x0)=q nu1. Fix z in E for which B=Im[U(z) G2(x0,z) conjugate(q)] is nonzero. Such centers are the claim to be checked by the separate actual plane-times-outgoing argument, not a freely prescribed phase.

## Full local error follows from the existing exact sphere solve

Choose a compact neighborhood W of x0 wholly in G2 and disjoint from z. For the complete D2 Green function, the actual new-ball field is

    U2,a(x) = U2(x) - a integral_S2 G2(x,z+a eta) sigma_a(eta) dS_eta.

The exact whole-sphere equation from R2 gives sigma_a=U(z)+O_L2(S2)(a). On W times a fixed source ball, G2 and its x derivatives through order two and first source derivatives are bounded. Cauchy-Schwarz and Taylor's formula therefore yield

    ||U2,a - U2 + 4 pi a U(z) G2(.,z)||_C2(W) <= K a^2.

This is an actual local field estimate, with all old D2 responses already in G2. It does not infer a near-field bound from far-field smallness. The sphere is disjoint from W and all old walls. Constants depend on this fixed actual geometry and fixed center.

On the real normal fiber x(s)=x0+s nu1, |s|<delta, multiplication by conjugate(q) yields

    conjugate(q) U2,a(x(s)) = |q|^2 s - 4 pi a U(z) G2(x0,z) conjugate(q) + R(s,a),
    |R(s,a)| <= K0(s^2+a|s|+a^2).

After choosing delta and a0 so K0(delta+a0)<=|q|^2/2, the real part of a putative zero implies |s|<=C a with C finite. Substituting that bound in the imaginary part gives 4 pi a |B|<=K1 a^2, impossible for 0<a<min(a0,2 pi |B|/K1). Thus one entire short normal fiber contains no zero of the complete physical U2,a for every sufficiently small positive ball radius. No division by a wall-dependent q, global phase choice or first-order-only zero test is made.

## Uniform access for nearby complete real normal graphs

This step is essential: equality in the unbounded common exterior cannot simply be transferred to an arbitrary moved boundary point.

Choose an exposed tubular patch about x0 whose closure is contained in G2 and whose positive-side collar is in E. Choose a positive normal anchor x0+s_* nu1 in that collar, with s_* larger than the permitted absolute graph displacement and smaller than its fixed length. Choose a compact path in E from this anchor to the exterior of a large ball, avoiding z; such a path exists because removing one interior point from the connected open E in three dimensions preserves path connectedness. Its compact part has positive clearance from both old closed materials and from z. Choose the graph neighborhood and new-ball radius below these clearances.

A complete real normal graph Gamma1,rho with sufficiently small C1 norm is implemented by a tubular ambient diffeomorphism, so its exterior remains connected and its own positive normal-coordinate side is exactly t>rho(y) within the patch. The open normal segment from x0+rho(x0)nu1 up to the fixed anchor is in the fluid of D1,rho, also in G2, and away from the inserted ball. The fixed path beyond the anchor remains in both perturbed fluids by its positive clearance. Consequently this whole segment belongs to the UNBOUNDED common fluid of D1,rho union B_a(z) and D2 union B_a(z).

Equal full far fields would imply equality of the two actual total fields on that common component by Rellich and continuation. Taking the true fluid-side trace at x0+rho(x0)nu1 would then force U2,a to vanish there, contradicting the preceding zero-free-fiber estimate. This argument can allow movement of the entire old Gamma1, provided the fixed small chart and path-clearance restrictions hold; it never evaluates U1,rho inside its solid. Any strict old material-difference witness ball persists after shrinking the chart, although the unequal-data conclusion itself already rules out coincident perturbed obstacles.

## Exact remaining scope

The other old obstacle D2 is fixed; its sole change is the same added physical ball. Moving both old obstacles changes the coefficient and the local field and is not covered. The result concerns fixed good z and all sufficiently small positive a, not a moving center approaching a phase-zero set. It does not exclude the original hypothetical pair at a=0, a remote replacement outside the chart, topology changes, or general original ambiguities. Formal proof, novelty and scope still require native attack and fresh review before acceptance.
