# Exact two-wall countertest of the straight blind-indentation pair

AUTHOR_RESEARCH. This is an elementary application of actual-fluid analytic escape, a method with historical antecedents including the C069 index. It is not a new general uniqueness theorem. No historical acceptance is a premise.

## Statement and geometry

Fix the original k,d and coefficient-one p. Let D1,D2 be smooth bounded one-sided ball-like materials with closure(D1) contained in D2, each full exterior connected. Let G1,G2 be their own exteriors. Suppose a complete cylindrical patch

    C0={(r2 cos(phi),r2 sin(phi),z): phi mod 2pi, z in (z1,z2)}

is part of partial D2. Suppose also that the whole half-cylinder

    C+={(r2 cos(phi),r2 sin(phi),z): phi mod 2pi, z>z0}, z0<z1,

lies strictly in G1. Then the two materials cannot have equal full complex far fields for this p.

These hypotheses hold for the concrete nested north-opening cups with D1 neck radius r1>r2, D2 narrower cylindrical neck, and a mouth of D1 which flares outward without an overhang across radius r2. Choose z0 below the D2 patch but within the common straight segment. Above that segment the D1 neck and flare retain every point of radius r2 as fluid, and above the finite material body the cylinder is plainly exterior. A small positive parallel offset of D1 gives such a D2 when the original exact straight segment has positive length; use a shorter subsegment away from transition roundings. All boundaries are displaced. No common open wall is present. The argument has no small-gap estimate; the explicitly stated cylinder escape condition, not proximity itself, is its restriction.

## Complete proof

Assume equality of the two far fields. Outside a ball containing both materials, the outgoing difference s1-s2 has a spherical harmonic expansion with coefficients uniquely determined by the far-field coefficients. Equality of the full complex pattern makes each coefficient zero, so s1=s2 there. The Helmholtz equation has unique continuation in connected domains (constant-coefficient solutions are real analytic; a local harmonic lift e^(kt)u is one direct justification). Since strict nesting and the connected exterior give G2 subset G1, the common unbounded exterior is G2 and U1=U2 throughout G2.

At C0, the entire surface is strictly inside G1. Taking the limit from G2 and using the actual U2 Dirichlet boundary condition yields U1=0 on C0. This uses the physical field of D1 only in its own fluid. The restriction

    V(phi,z)=U1(r2 cos(phi),r2 sin(phi),z)

is a real-analytic complex-valued function on the connected analytic manifold S1 x (z0,infinity), because C+ lies strictly inside G1 and the cylinder parametrization is analytic. It vanishes on its open subset S1 x (z1,z2). The real-analytic identity theorem gives V=0 everywhere on that connected manifold. For completeness, the identity theorem follows by vanishing of every Taylor coefficient on the initial open set and continuation through overlapping coordinate balls along any finite path; all these balls are inside the actual fluid.

On the other hand, the outgoing spherical expansion, or outgoing Green formula on a containing sphere, gives |s1(x)|<=C/|x| uniformly outside a sufficiently large ball. Since |p(x)|=1 for real x,

    |U1(x)|=|p(x)+s1(x)| >=1-C/|x|.

This is positive for all sufficiently far points of C+, a contradiction. No eigenvalue simplicity, full-response truncation, q division or extension through material is used.

## Strongest countertests and limitations

Do NOT replace the hypothesis C+ subset G1 by mere three-dimensional fluid access. A smoothly bent or baffled neck may leave the exterior connected while the analytic cylinder continuation hits D1. The proof then stops exactly there. A curved path carrying zero values is also insufficient: zeros on a surface do not propagate through arbitrary open fluid volumes.

Do NOT apply the proof to a cylindrical patch of partial D1 itself. At the nonanalytic smooth transition to its mouth, U1 need only be smooth up to that physical wall; interior analyticity across the wall has not been supplied. The correct use above is the D2 zero patch strictly inside G1.

Changing both cups so that neither relevant analytic zero sheet reaches infinity escapes this test; no equal-data pair is supplied. In a bend the two full fields and port spectra must be rebuilt, and the exact straight-neck block in PROOF.md applies only to any genuine straight subsegment. General CB/SC uniqueness remains open.

## Physical return consequence

The explicit straight nested blind-indentation pair cannot be the required original-plane return, even if its chamber inverse is resonant and even if a finite-mode port calculation appears solvable. The complete second zero wall already imposes the impossible escaping nodal cylinder. This is stronger for this model than the conditional norm budget B2, but does not classify other connected realizations.

No new numerical computation or public theorem is used. The old C069 method is credited as provenance only; the argument is reconstructed above. The fixed p is essential for the nonvanishing magnitude at infinity. Auxiliary q0 instead of p does not supply that lower bound.
