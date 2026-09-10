# Sharp two-sign volume obstruction for filled mismatches

RH_MODE=AUDIT_RH. Visibility: the current native definitions and complete
Lemmas 1–2, the exact original-class statement, and the specifically read
primary source recorded in SOURCES_AND_SCOPE.md. Requested configuration:
gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

This is a new independently derived candidate, awaiting fresh verification.
It does not claim either original inverse-scattering alternative.

## T1. A general variational statement

Let k>0 and let Q be a nonempty bounded open subset of R^3. Define H^1_0(Q)
as the closure of C^\infty_c(Q) in H^1(Q). Suppose there are two linearly
independent real functions u_1,u_2 in H^1_0(Q) satisfying

    integral_Q grad u_j · grad phi = k^2 integral_Q u_j phi
    for every real phi in H^1_0(Q), j=1,2.

Then

    |Q| >= 8 pi^4 / (3 k^3).                                      (1)

No connectedness, Lipschitz boundary, classical boundary trace, or finiteness
of nodal components is assumed in T1. The bound is attained by the abstract
Dirichlet problem on a disjoint union of two balls of radius pi/k.

## T2. The original physical filled-mismatch components

Fix the original k>0 and d in S^2. Let D_1,D_2 be bounded open sets with the
original smooth one-sided C^\infty boundary and connected individual
exteriors G_j=R^3\overline(D_j). Neither D_j nor its boundary is required to
be connected. Impose no convexity, symmetry, nesting, size, analyticity or
spectral-multiplicity assumption.

Let U_j=exp(ik d·x)+s_j be the coefficient-one sound-soft physical total
fields, with outgoing scattered fields, and suppose their full complex
far fields agree at this same k,d and normalization. Let E be the unbounded
connected component of G_1 intersect G_2, and define

    C_j = G_j \overline(E).

Every nonempty connected component Q of either C_j satisfies, in fact,

    |Q| > 8 pi^4 / (3 k^3).                                       (2)

If D_1 != D_2, at least one such Q exists. Q may contain bounded cavities
of the common exterior. It is not replaced by D_other\D_j or by a symmetric
difference. No regularity of the boundary of Q or of a nodal component is
assumed.

The strict inequality in T2 uses the verified standard Faber–Krahn
equality implication for arbitrary bounded open domains: equality makes
the domain a ball up to a set of Lebesgue measure zero. A full argument
excluding equality for this connected Q is included in PROOF.md. It does
not infer an actual ball from equality modulo a null set.

## Exact dependency and endpoint

The standard spectral input is Faber–Krahn, with its stated equality
implication. PROOF.md includes the passage from smooth domains to arbitrary
open sets for the inequality, the necessary Sobolev truncation and
restriction arguments, the exact ball constant, and the original physical
construction of the eigenfunctions. It supplies the zero-mean argument
directly; it does not invoke a finite-nodal-domain conclusion.

The book's Krahn–Szego theorem independently corroborates the constant.
This is an application of a classical sharp spectral inequality, not a
new spectral-geometry theorem or a priority claim. No optimal constant or
uniform positive excess is established for the connected physical
mismatch class.

The first unproved original-target arrow remains:

    The necessary constraints on all filled mismatches rule out every
    distinct original-class equal-far-field pair.

That implication is not proved here. The double-ball equality example
is only an interior spectral example, not a physical scattering pair.
