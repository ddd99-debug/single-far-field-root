# H-P3: a full-operator restriction for the actual strictly nested pair

AUTHOR_UNVERIFIED. Direct corollary of the strict-separation monotonicity
reconstruction in SOURCE_NOTES.md; not a claim of novelty or single-plane
uniqueness. No measured incident data beyond the original plane are assumed.

## Statement

Let D1,D2 be the smooth sound-soft J-U001 obstacles, and suppose
cl(D1) subset D2. For each obstacle let F_j be its entire angular FF4
far-field operator at the same k>0 (defined mathematically through the unique
forward solutions for test Herglotz waves). Then

    Re(F_1-F_2)

has infinitely many strictly positive eigenvalues on L^2(S2), counted with
multiplicity. This statement does not require the hypothetical original
single-plane data equality, nonresonance, simple spectrum or a size bound.

## Proof

Choose a ball B with cl(B) subset D2\cl(D1), and set
T_B=(H_B^0)^*H_B^0 as typed in SOURCE_NOTES. Write A_j=Re F_j+T_B.
For D2, the inclusion argument gives a finite-dimensional V2 such that
<A2 g,g><=0 on V2^perp. For D1, the disjoint-ball localization argument gives,
for every finite-dimensional V, densities psi_n in (V+V2)^perp with
||H_B^0 psi_n||->infinity and ||G_1^dagger psi_n||->0.
The exact factorization gives <A1 psi_n,psi_n>->infinity. Hence

    <Re(F_1-F_2)psi_n,psi_n>
       =<A1 psi_n,psi_n>-<A2 psi_n,psi_n> -> +infinity.

If the compact self-adjoint Re(F_1-F_2) had only finitely many positive
eigenvalues, choose V to be their total eigenspace. Its quadratic form would
be nonpositive on V^perp, contradicting the preceding calculation. This
proves the statement. The unbounded norms of psi_n are harmless; this is
an exact sign/multiplicity argument, not a numerical stability assertion.

## Exact source and dependencies

Albicker--Griesmaier 2020, DOI 10.1088/1361-6420/ab98a3,
Theorem 5.3 with Theorem 4.1, definitions and full relevant proofs read.
The source's closure conditions and all functional spaces are expanded in
SOURCE_NOTES.md, which provides the independently typed L^2-boundary
reconstruction for our strict ball separation and the corrected
orthogonality pullback. No generalization to touching walls is used.

## Why this does not solve the original problem

J-U001's data equality says (F_1-F_2)delta_d=0. It does not say F_1=F_2,
Re(F_1-F_2)=0, or that the localized densities have zero quadratic form.
An infinite positive spectral subspace of an operator is compatible with
a distributional nullvector. The latter lies outside L^2, and even an L^2
kernel need not vanish merely because infinitely many other eigenvalues
are positive. The singular-profile issue remains unchanged.

## First open applicability arrow

Extract an additional constraint from the actual two complete wall Cauchy
datasets that excludes delta_d from the relative fixed space. The exact
spectral statement above gives no such implication by itself.

## Reproducibility and acceptance

Check the strict ball inclusion, apply the two precisely scoped operator
arguments, and subtract their quadratic forms with the same T_B. No modes
are truncated. No verifier or fresh nonauthor was invoked;
FRESH_NOT_SUBMITTED. General N/X/CB/SC remain OPEN.
