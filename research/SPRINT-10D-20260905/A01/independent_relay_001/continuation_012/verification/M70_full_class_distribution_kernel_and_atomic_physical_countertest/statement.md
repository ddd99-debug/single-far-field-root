# Distributional scattering kernels and an exact geometric countertest

RH_MODE=RETHLAS_ONLY. DEVICE=A. Required preset: gpt-6-astra / ultra;
effective backend UNVERIFIED. Author candidate, not native-verifier evidence.

Fix the original k>0. For each original admissible obstacle D let
f_D(theta,omega) be the physical sound-soft far field for the coefficient-one
plane wave exp(ik x dot omega), with the common normalization
u^s(r theta)=exp(ikr)f_D(theta,omega)/r+O(r^-2). Define

    F_D g(theta)=g_omega(f_D(theta,omega)),  g in distributions(S^2).

Distributions act complex-linearly; an integrable function acts by integration
without conjugation. In particular F_D delta_d is exactly the original data.
Using this operator as a mathematical device supplies no additional measured
incidences.

## Candidate theorem 1: the full-class reduction

For any two distinct original admissible D1,D2,

    K(D1,D2)=ker_distributions(F_D1-F_D2)

is finite-dimensional. After possibly interchanging the labels, let G_inf be
the unbounded component of G1 intersect G2 and

    E=G2 minus closure(G_inf).

Then E is nonempty, bounded and open. It need not have a regular boundary.
The map g -> U_D2^g restricted to E injects K(D1,D2) into

    {v in H_0^1(E): -Delta v=k^2 v weakly in E}.

This uses no connectivity of either obstacle or its boundary, no connectivity
of the common exterior, and no spectral multiplicity or geometric restriction.

## Candidate theorem 2: singular kernels occur for actual analytic obstacles

There exist two nested, distinct, bounded, real-analytic, star-shaped domains
O1,O2 with connected exteriors, at this same k, and a nonzero finite positive
antipodally symmetric atomic probability measure g on S^2, such that

    ker_distributions(F_O1-F_O2)=span_C{g},
    ker_L2(F_O1-F_O2)={0}.

The exact entire wave W(x)=g(exp(ik x dot omega)) has zero trace on both
complete boundaries, and its scattered field for either obstacle is zero.
Thus a one-dimensional geometric distributional kernel need not contain
only functions. An explicit finite formula for g, with N=10^8 and at most
2N^2 atoms, is given in PROOF.md; no numerical evaluation is needed.

For every unit direction d, however, delta_d is not in this kernel. Therefore
these very same two obstacles have distinct original fixed-plane far fields.
The construction refutes the attempted regularity bridge; it is not original
alternative B and its special geometries do not prove original alternative A.

## Dependencies, evidence and limitations

The complete arguments are in PROOF.md. Standard tools are explicitly stated
there. The public-source comparison is in PUBLIC_SOURCES.md. A separate
background Green-response calculation is in PHYSICAL_RESPONSE.md. The bounded
helper's complete NONPHYSICAL operator countermodel is in operator_countertest.

No complete original proof has been obtained. No native verifier has been
called on these scoped candidates, in accordance with the current input's
controller-owned verification boundary. No blueprint_verified.md is authorized.

The one first open implication for the selected original route is:

    distinct original admissible D1,D2
    => delta_d not in K(D1,D2).

All original unrestricted geometries and multiplicities remain in that arrow.
