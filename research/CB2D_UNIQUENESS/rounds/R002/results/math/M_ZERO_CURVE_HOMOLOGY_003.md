# M / R002 / global zero-curve homology and meromorphic-end exclusion

RH_MODE=RETHLAS_ONLY. Exact scoped author derivation, not N2 exclusion and not final nonauthor review. The original target remains UNRESOLVED.

## Hypothetical physical pair and bearing inputs

Assume the original preselected k,d and coefficient-one p, with a hypothetical strict nested pair D_- compactly contained in D_+. The actual U=U_- is zero on Gamma_+. Let G=C\cl(D_-), choose a0 in D_-, and put Omega=G x G*, using independent characteristic variables z,w.

The complete I proof GLOBAL_PRODUCT_SOURCE_GROWTH_002.md was read in full. It derives from the actual inner single layer, without an inner Schwarz function,

    U=V-H L/(4pi),
    L=log(z-a0)+log(w-conjugate(a0)),

on the universal cover of Omega. V is single-valued holomorphic on Omega, H is the entire Herglotz wave H_F from the actual far field, and a deck (n_z,n_w) changes U by

    -(i/2)(n_z+n_w)H.                                  (1)

The outer wall is real analytic, including critical zeros, by the reconstructed signed-radius proof in I/INTERFACE_CHECK.md. The actual outer source q_+ satisfies

    integral_Gamma+ q_+ conjugate(H) ds=-||F||²/(2pi)<0. (2)

This strict pairing uses the original actual source and nonempty material. It is reused from the complete R001 proof B/MONODROMY_SOURCE_PAIRING_001.md and rederived in I/ZERO_WALL_RIEMANN_PERIODS_001.md, both fully read. No determinant obtained by eliminating L is substituted for U=0.

## Scoped statement

Let S be a connected Riemann surface with a holomorphic map j:S->Omega. Suppose a physical lift of an open arc of Gamma_+ is contained in j(S), and on a neighborhood of that arc the actual zero germ U vanishes identically along S. Suppose further that the original full outer-wall germ is connected to this arc through its analytic collar, as it is for the analytic Jordan wall.

Then every closed loop gamma in S has

    wind(z o j o gamma-a0)+wind(w o j o gamma-conjugate(a0))=0. (3)

Thus the coordinate product (z-a0)(w-conjugate(a0)) admits a single-valued holomorphic logarithm on S. This does NOT assert that z or w individually has zero winding. The physical wall loop has winding (1,-1), which is fully allowed.

In particular, S cannot contain a punctured-disk end t->(z(t),w(t)) for which both coordinates are meromorphic at t=0 and at least one has a pole, while the whole punctured disk maps into Omega and remains in this zero-germ continuation.

## Proof of (3), with the legal continuation paid

Pass to the universal cover S_tilde. The map j lifts to the universal cover of Omega after fixing the actual branch at one point of the wall arc. Pulling back U gives a holomorphic function on S_tilde. It vanishes on a nonempty open set by the zero-germ hypothesis, hence identically on connected S_tilde.

Let gamma be a closed loop based at any regular point of S. Continuing along gamma ends above the same j-point on the deck indexed by its two coordinate winding numbers. On a small lifted neighborhood, both the original restriction and the continued restriction of U vanish. Subtract them using the EXACT actual-source deck formula (1). If n_z+n_w is nonzero, H o j vanishes on that neighborhood.

The function H o j is single-valued holomorphic on connected S, so it is identically zero. Consequently H vanishes on the original real wall arc. The restriction of H to the connected analytic Gamma_+ is real analytic, hence vanishes on the entire wall. This contradicts the strict actual-source pairing (2). Therefore n_z+n_w=0 for every gamma.

For a nowhere-zero holomorphic function, existence of a holomorphic logarithm is equivalent to vanishing winding on every closed loop: integrate its logarithmic derivative from a base point, with path independence following from these zero periods. Applying this elementary construction to the coordinate product proves the stated consequence.

The argument does not assume that arbitrary physical loops cause a radial deck change. It computes the precise image of each LEGAL loop on the actual zero continuation surface.

## Proof of the meromorphic-end exclusion

Take a sufficiently small circle t=epsilon exp(i theta) in the proposed punctured end. If z has a pole of order m_z>0, then z-a0 has winding -m_z along this positively oriented t-circle. If z is removable, its limiting value cannot lie in cl(D_-): an interior value contradicts continuity from G, and a boundary value of a nonconstant holomorphic extension contradicts the open mapping theorem, because every neighborhood of a smooth Jordan boundary point meets D_-. A constant boundary value is excluded by the map into G. Hence a removable z has its limiting value in G and winding zero. The same argument applies to w and G*.

Thus the sum of the two windings is

    -m_z-m_w<0,

where removable coordinates contribute zero and at least one pole order is positive. This contradicts (3). The proof covers both coordinates tending to infinity, or one tending to infinity with the other remaining in a compact source-separated set.

The same reasoning excludes a finite compactification of this entire continuation surface by finitely many punctures with meromorphic coordinate functions, unless both coordinates are constant: every nonconstant meromorphic function on a compact Riemann surface has a pole. Constancy cannot contain the physical outer wall arc.

## Why this still does not exclude a nested pair

The actual zero continuation may meet the finite characteristic source boundary

    (Gamma_- x G_-*) union (G_- x Gamma_-*),

or have essential, nonproper, infinite-sheeted, or other noncompact ends not covered by the meromorphic hypothesis. None of these possibilities has been removed.

For example, the geometric complexification zw=R² of an outer circle, restricted to the product exterior of an inner disk of radius a<R, is the annulus a<|z|<R²/a. Its fundamental generator has winding (1,-1); it has finite boundary circles, not punctured meromorphic ends wholly inside Omega. It satisfies the allowed topology. This is a domain model, not a physical same-data example.

Therefore this proposition is an additional exact global restriction on any successful endpoint mechanism. It cannot be used to assume the very properness or endpoint accessibility that a complete N2 proof must establish.

## First unpaid implication

The two actual walls and the full fixed-source relation force a zero continuation end or loop outside the possibilities allowed by (3).

The proposition proves the contradiction once such a legal end/loop is supplied. It does not supply it. In particular it does not erase hidden fluid or assert anything about complete X2 exclusion.

## Reproducibility and status

Read the complete source-product and source-pairing proofs, lift the proposed zero surface, compute its deck action, and evaluate the two argument-principle windings at a meromorphic end. All hypotheses and the missing endpoint implication are explicit. No numerical claim, external classification theorem, or new illumination is used. No whole-problem verifier call is authorized by this partial result.

