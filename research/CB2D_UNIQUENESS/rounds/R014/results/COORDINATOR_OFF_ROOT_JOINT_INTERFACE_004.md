# R014 coordinator 004 — moving trace and moving far-field are different off a root

2026-10-20, current R014 activation. AUTHOR_DIAGNOSTIC only; no independent
acceptance. This calculation follows the public MAIN/R progress about actual
outer density and optical compatibility, before their complete first drafts
were frozen/read. It is not an independent reconstruction of those drafts.

Keep the original unit plane wave and smooth separated nested trial walls.
The inner material is D, the trial outer material is Ω with boundary Σ.
The actual inner field restricted to the exterior of Ω is U₋. The actual
outer-material field is U₊. Both use precisely the same original p. Set

    T = U₋|Σ,     b = ∂ν U₋|Σ,
    q₊ = ∂ν U₊|Σ,     r = F₋ − F₊.

Here ν points out of Ω. Let Λ be the outgoing exterior Dirichlet-to-Neumann
operator for Σ, and B its full far-field map. These are mathematical solution
operators, not additional measured illuminations. Then the outgoing difference
w=U₋−U₊ has trace T, so exactly

    r=B T,     b−q₊=ΛT.                                      (1)

No interior Dirichlet resonance is discarded in defining these exterior
operators. Work in smooth shape charts so products and the displayed pairings
are legitimate; the identities extend only to spaces where those operations
are actually justified. They do not assert a right inverse.

For real inner/outer normal speeds h,g, let W₋ be the actual inner shape
derivative, with complete boundary condition −h q₋. Let W₊ be the actual
outer shape derivative, with complete boundary condition −g q₊.
Write a₋=F(W₋), a₊=F(W₊). Thus

    a₊=−B(g q₊).

The proposed full Newton equation for the *moving trace* is

    W₋|Σ + g b = −T.                                        (2)

If (2) is solved, exterior uniqueness and (1) give

    a₋ = −r − B(gb),
    a₋−a₊ = −r − B(g ΛT).                                  (3)

In particular, one cannot impose a₋−a₊=−r as an exactly equivalent equation
at a nonzero residual. The difference B(gΛT) is bilinear in g,T, not identically
zero. It is second order only after a bound g=O(T) in appropriate spaces has
actually been proved. At an exact root T=0 this distinction disappears.

There is a useful full-source scalar consequence of (2). Original U₋ vanishes
on its complete inner wall, hence conservation of its current gives

    Im ∫Σ conjugate(T) b ds = 0.                            (4)

The actual real shape derivative W₋ has −h q₋ on that inner wall. Bilinear
Green identity for W₋ and conjugate(U₋), followed by imaginary parts, gives

    ∫Σ Im(W₋ conjugate(b)) ds
       = ∫Σ Im(conjugate(T) Λ(W₋|Σ)) ds.                    (5)

This is the off-root identity, not a claim that the left side always vanishes.
Substitute (2). Since g is real, (4) makes the left side zero. With the problem's
two-dimensional normalization, outgoing w has

    Im ∫Σ conjugate(T) ΛT ds = ||r||²_{L²(S¹)}/(8π).

Therefore any solution of the actual moving-trace Newton equation must obey

    Im ∫Σ conjugate(T) Λ(g b) ds
             = − ||r||²_{L²(S¹)}/(8π).                    (6)

All of T,b,q₊ are actual fields for the same original incident wave. No normal
derivative is divided out, so b=0 points have not been removed. The expression
does not replace the complete pointwise equation (2), or the inner response
condition on W₋.

For a smooth fixed trial geometry, one may expose the actual real scalar
coefficient using the adjoint of Λ in the standard complex L² pairing:

    ℓ(g) = ∫Σ g Im[b conjugate(Λ* T)] ds.

Thus (6) requires ℓ(g)=−||r||²/(8π). If ℓ is not the zero functional, this single
condition alone is solvable by a real g, and is not a contradiction. If ℓ=0 and
r≠0, this particular exact Newton equation is unsolvable at that trial. A
nonlinear or different continuation mechanism is not thereby excluded.

The dual-norm lower bound

    ||g|| ≥ ||r||² / (8π ||ℓ||)

has meaning only with explicitly chosen compatible real spaces and nonzero
||ℓ||. It is a cost, not a no-go theorem; no opposite upper bound is available
here. Nor does this file identify a non-diagonal near root, supply an inverse,
bound all tails, or solve a full original branch.

Use in the second attack: compare this precise full-trace condition with the
authors' optical residual formulas and their q₊ versus b conventions. Retain
the B(gΛT) term when moving between shape-trace and far-field formulations.
Neither a fixed-outer obstruction nor the ordinary joint optical chord law
alone decides the permitted two-moving-wall construction.
