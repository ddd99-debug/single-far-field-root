# Entire-wall rotational reduction

Status: AUTHOR_RESEARCH, not independently verified. This is a necessary-condition lemma, not T_sph.

## Statement and hypotheses

Fix the exact data of T_sph. Write y=x-c, r=|y|, mu=y dot d/r and let U be the full continued sphere total field. Let D be a bounded smooth admissible obstacle with connected own exterior G_D, c in D and closure(D) compactly contained in B_a(c). If its complete complex far field equals the ball's for the original coefficient-one incident plane, then U=0 on every component of boundary D, the rotation field X(y)=d cross y is tangent to every such component, and D is invariant under every rotation about the axis c+R d.

No assertion of a radial graph, star-shapedness, convexity, spectral simplicity or absence of critical zeros is part of this lemma.

## Dependencies

The C059 complete proof, `data/c138.refs/C059_P.md`, Sections 1, 2, 4 and 6: the specified full field and every finite derivative converge locally uniformly for r>0; the continuation solves Helmholtz; outgoing far-field uniqueness; local Cauchy uniqueness by zero extension and harmonic lift. Its acceptance is limited to S(A-D). No C137 local estimate is used.

## Proof

Equal far fields give equality of the two outgoing scattered fields outside the outer ball. The full sphere continuation and U_D both solve Helmholtz in G_D: the excluded center is in D. Their difference is real analytic there and vanishes on a nonempty open set. Connectedness of G_D implies equality throughout G_D. Smooth boundary regularity and the full trace condition give U=0 on all of boundary D. This compares physical fields only in G_D; evaluating the explicit analytic continuation is not evaluating a physical solution through its solid.

Let nu point from D into G_D and q=partial_nu U. All tangential derivatives of the zero boundary trace vanish, so grad U=q nu on the entire wall. Axisymmetry of each Legendre term, with the locally uniform derivative tails, gives XU=0. Therefore

    0=XU=q (X dot nu)                                      (1)

on the entire wall.

The function q is continuous and cannot vanish on any relatively open boundary patch. Indeed, if U and q both vanish on a patch, restrict U to one side of a smaller smooth patch and extend it by zero to the other side. Green's formula shows that the extension solves (Delta+k^2)w=0 distributionally: both the Dirichlet and normal interface terms are zero. Interior elliptic regularity, or the harmonic lift w(x) exp(ks), implies real analyticity. It vanishes on one open side, hence on the full local neighborhood. The original U thus vanishes on a nonempty open set of punctured space. Analytic continuation on the connected punctured space makes U identically zero. That contradicts its incident plane plus an outgoing O(1/r) field along real rays at infinity.

Consequently {q != 0} is dense in each component of the wall. Equation (1) implies X dot nu=0 on that dense subset. Continuity extends this equality across every q-zero. At axis points X=0, so the same statement remains valid without dividing by X or by cylindrical radius.

A smooth vector field tangent to a compact smooth embedded boundary has a complete intrinsic flow there. Its intrinsic flow solves the same ambient ODE as the rotation field. Uniqueness of ODE solutions identifies it with ambient rotations. Thus rotations preserve the whole boundary (and each connected component, by continuity in the rotation parameter). The rotation orbit of any point outside the boundary cannot cross the boundary, since the inverse rotation would put its initial point on the boundary. Membership in D is locally constant along that orbit, so all rotations preserve D as well.

## Scope and first open arrow

This proves only the required necessary symmetry. The first open arrow is exclusion of an enclosing closed simultaneous real/imaginary zero wall for this specified axisymmetric field in 0<r<a. Rotation invariance alone supplies no radial-graph or constant-radius conclusion.

## Reproduction

Check the derivative convergence in C059 Section 6, then the zero-extension integration by parts, equation (1), density/continuity, and the complete rotation flow. No numerical computation is used.
