# B1.005 — exposed/hidden localization and failure of the proposed sign

Same J-U001, same fixed original plane and own-fluid fields. Author checkpoint only. This record finishes the nonlocal test proposed in B1.003. The radiation identity itself is reused from B29 as audited in B1.004.

## 1. Boundary measure convention retaining contacts

The boundary of E is contained in the compact smooth surfaces Γ1∪Γ2. On bounded sets, E has finite perimeter. One elementary way to see the needed BV bound is to smooth its indicator: its gradient is supported in an ε-neighborhood of Γ1∪Γ2, bounded by C/ε, while smooth tubular neighborhoods have volume O(ε). Taking distributional limits gives finite perimeter. The reduced boundary ∂*E carries its normal trace; its complement in these surface flux formulas has zero perimeter measure. No assertion that every geometric contact point is a regular face is made.

At almost every reduced-boundary point, the material-outward normal(s) of the incident wall(s) coincide and point into E. Transverse intersections have zero surface measure. Oppositely oriented coincident sheets have no common-fluid halfspace there and cannot make an ordinary reduced boundary of E. Tangential contacts and positive-area coincident sets are included whenever they carry reduced-boundary measure.

If just Γj carries such a point, set e_j=1 and e_(3-j)=0. If both carry it, set e1=e2=1/2. Set e_j=0 elsewhere on Γj. At a shared exposed point the physical jets of U1 and U2 are equal by smooth limits from E, so their density matrices agree. These weights count the boundary once, and never assert that hidden fields agree.

The flux identity used below is Gauss–Green for a finite-perimeter set with a smooth ambient vector field: ∫_A div J=∫_∂*A J·n_A. Here the E-current admits such a smooth extension on every bounded region by extending the smooth own-exterior U1 across its own smooth wall; the extension is not claimed to solve Helmholtz there. Approximation of the indicator establishes the formula with its distributional boundary measure. Thus no regularity or finite-stratification hypothesis is added to E.

## 2. Full matrix localization

Let C_H,j be the Hermitian density (2.5), before discarding its imaginary antisymmetric part. Integrating its corresponding mixed divergence-free currents on E between its reduced boundary and an enclosing sphere gives

    Σ_j ∫Γj e_j C_H,j = R(F).                              (5.1)

The normals at the inner boundary are -νj, so the sign is the same as the own-exterior identity. The sum of the two complete own-wall identities is 2R(F). Subtraction yields

    Σ_j ∫Γj (1-e_j) C_H,j = R(F)>0.                        (5.2)

The real part gives the identical equation with C_R,j. One may NOT first integrate by parts separately on a nonclosed exposed patch and drop the boundary or contact term. Retaining C_H until (5.1) avoids that error.

If there is no positive-area shared exposed wall, (1-e_j) selects exactly the unexposed parts. It includes both buried original wall portions and original wall portions facing hidden common fluid. If there is shared exposed wall, its multiplicity correction remains explicitly in (5.2); it is not mislabeled hidden area.

Taking the trace gives the complete source-specific scalar consequence

    Σ_j ∫Γj (1-e_j)(d·νj)|qj|²
       = -k²/(8π²)∫S²(1-d·ω)|F(ω)|² dω < 0.               (5.3)

This is an exact necessity for the SAME actual pair, not an arbitrary-input estimate. At least one nonzero unexposed/multiplicity-corrected contribution faces against d in the weighted sense of (5.3).

## 3. Why this does not yet separate the pair

The desired opposite sign in (5.3) does not follow from the geometry of two zero walls. On a smooth buried wall the actual local matrix remains sym(ν⊗b), b=Im(conjugate(q)∇Γq)-k|q|²d. It has no pointwise semidefinite sign, as record 002 explicitly tests. The original Helmholtz stress or the positive definite whole radiation matrix does not change that algebra.

Nor does a geometric incidence argument supply the missing sign. With no shared exposed area, the *unweighted* total normal integral on the unexposed pieces is zero:

    Σ_j∫Γj(1-e_j)νj=0.

Indeed each complete closed wall has zero normal integral, and the once-counted exposed boundary also has zero normal integral by Gauss–Green against constant vector fields on the bounded complement of E. Therefore any claim that all these nontrivial bounded internal interfaces have d·νj>=0 would already be an exceptional geometric restriction, not a property of a general intersecting pair. The physical weights |qj|² cannot be replaced by a common constant or by each other.

The full cut-domain relation gives the remaining correlation in a different form:

    a(V,V)=-2 Re a_K(U1,U2).

There is no sign on either side at the fixed real Helmholtz frequency. In particular substituting this identity into (5.2) does not convert the hidden pairing into a nonnegative square; it changes a quadratic form involving values and gradients into a boundary current with retained phase terms. A comparison between those different quantities is additional mathematics, not an algebraic cancellation.

## 4. Test on the actual source interface

For every a, (3.8) says that the compact relative differentiated field has the two whole-wall sources (g_j,a,-f_j,a), including hidden cuts. Its outgoing farfield is exactly zero because its two physical farfields are identical. Pairing its farfield norm with itself therefore returns the diagonal kernel from B29 §9, not (5.2) with the opposite sign. This is the explicit nonautomatic attempted implication and its failure:

    each complete wall has positive radiation
    + equality on exposed E
    + actual compact relative source
      DOES NOT yield nonpositive unexposed radiation matrix.

The exact computation yields positive R on the right of (5.2), while the relative-source norm is zero. They are different quadratic expressions. Conflating them would incorrectly delete the cross term and hidden physical traces.

## 5. Reproduction, scope and next boundary

Reproduce (5.1) by integrating the component currents in B1.002 over E with the stated weights; subtract it from the two whole-wall equations without altering the densities. Reproduce the failure by evaluating [[R,-R],[-R,R]] at (a,a), which gives zero for every a although R is strictly positive.

The completed mechanism boundary is thus precise: the full source/radiation conservation law localizes correctly, but provides no incompatible sign. No general N/X/CB/SC result follows. The finite compartment conclusion in B1.003 remains a valid limited author result; it does not remove infinitely many internal cells or supply the missing sign.

One first open arrow remains: derive, from the unchanged plane reproduction conditions Sjqj=p inside EACH actual material and the correlated hidden transmission system, a pair-specific constraint incompatible with the nonzero cut fields. The tested sign shortcut and the enlarged radiation-matrix shortcut do not furnish it. No verifier submission or formalization has occurred.
