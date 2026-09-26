# Countertest with any fixed common background retained

This is a strengthening of the individual-obstacle countertest, not a statement about a same-data pair. The remote-separation proof is standard; the new use is to preserve an arbitrary background in the certified phase-half-plane failure. It does not reuse the old pressure-sign argument as a new theorem.

## Statement

Fix the original k,d and coefficient-one plane. Let C be ANY fixed bounded one-sided smooth obstacle with connected exterior, with any permitted number of components or topology. The empty C is allowed. Put B=B_(3/k)(0), choose any unit e, and define

    D_R=C union (R e+B)

for sufficiently large R. Let U_R be its actual total field and q_R its actual outward normal derivative. At the three translated points x_i(R)=R e+(3/k)omega_i, d.omega_i in {-1,1/2,1}, the convex hull of

    q_R(x_i(R))/(k p(x_i(R)))

contains the closed disk of radius 1/240 strictly inside it for every sufficiently large R. Thus the every-phase sign change and strictly positive smooth cancellation weight conclusions of STATEMENT.md hold for this actual D_R, with sign margin k/240. The cancellation weight can be taken strictly positive on ALL components of boundary(D_R), including the retained boundary(C).

No geometry or response of C is discarded. R_0 may depend on k,C,e. No estimate uniform over all backgrounds is claimed.

## Fixed-obstacle dependency, with its exact use

The full fixed-obstacle foundation F in carrying_inputs/C085_PROOF.md, Module0b, was read for this extension. Its proof uses the bounded annular variational form with exact outgoing spherical DtN, compact perturbation of a coercive form, direct uniqueness, and local regularity. It proves bounded outgoing solution operators at every fixed positive k, without interior nonresonance. Only that fixed-domain argument is used; its frequency derivative and all C085 repair theorems are unnecessary.

Here is the required nonzero-boundary variant spelled out. For a fixed smooth obstacle Q, let

    E_Q:H^(7/2)(boundary Q) -> H^4(local exterior collars)

map f to the outgoing Helmholtz field with complete trace f. Choose a bounded H^4 lifting of f supported in a fixed wall collar. Subtracting it reduces to the homogeneous-inner-trace variational operator from foundation F with bounded compact forcing. Its inverse bounds the H^1 solution. Tangential difference quotients and the equation for the second normal derivative, iterated to order4, give the fixed-collar H^4 bound by ||f||_(H^(7/2)). The normal trace is consequently bounded in H^(5/2), hence in C^0 on the two-dimensional compact wall. On a larger enclosing sphere, interior estimates give bounds on any finite number of Cauchy-data derivatives by the same norm. All constants are for this fixed Q and k.

Outgoing Green representation on that larger sphere has separated kernel exp(ik|x-y|)/(4pi|x-y|). Every fixed finite number of x derivatives and source normal derivatives of this kernel is O(1/|x|), uniformly for y on the fixed sphere. This follows by differentiating the explicit kernel: derivatives of the oscillatory factor contribute bounded factors of k and derivatives of |x-y|, while the leading 1/|x-y| remains. Therefore

    |partial_x^alpha E_Q f(x)| <= M_(Q,m) ||f||_(H^(7/2))/|x|,
    |alpha|<=m,

outside a sufficiently large ball. This includes derivatives required for H^(7/2) traces on another fixed-size translated smooth wall: a bound for four derivatives on a neighborhood controls that trace norm. No new inverse-scattering theorem is involved.

## Complete two-body solution and error

Write X_C=H^(7/2)(boundary C) and X_B=H^(7/2)(boundary B). Define translation E_(B,R)f(x)=E_B f(x-R e). Define the full off-diagonal trace maps

    T_CB^R f=(E_(B,R)f)|boundary C,
    T_BC^R g=(E_C g)(R e+.)|boundary B.

The preceding separated-kernel estimate gives, for large R,

    ||T_CB^R|| <= M/R,  ||T_BC^R|| <= M/R,

where M depends only on the two fixed shapes and k. Let p_C=p|boundary C and p_(B,R)=exp(ik R e.d)p|boundary B. In particular ||p_(B,R)||_(X_B)=||p_B||_(X_B).

Solve the COMPLETE boundary equations for the component scattered traces c_R in X_C and b_R in X_B:

    c_R+T_CB^R b_R=-p_C,
    b_R+T_BC^R c_R=-p_(B,R).                                  (1)

For epsilon=M/R<1/2, their Schur inverse is the convergent Neumann series for I-T_CB^R T_BC^R. It gives

    ||c_R|| <= (||p_C||+epsilon||p_B||)/(1-epsilon^2),
    ||b_R+p_(B,R)|| <= epsilon ||c_R||.                         (2)

The full field

    p+E_C c_R+E_(B,R)b_R

is outgoing after subtraction of p, solves Helmholtz on the whole common exterior, and (1) enforces zero trace on EVERY wall of C and the translated ball. This is the ACTUAL total field by direct uniqueness. A sufficiently distant disjoint ball preserves connected exterior: any exterior path that crosses it can be detoured through its obstacle-free surrounding annulus, disjoint from C. All smooth one-sided boundary and boundedness requirements therefore hold.

The isolated translated-ball density is exp(ik R e.d)q_B(y). Taking normal derivatives on its wall, the error is the sum of

    partial_nu E_B[b_R+p_(B,R)](y)

and the normal derivative there of E_C c_R. The bounded fixed-ball normal-trace map, (2), and the separated-kernel derivative estimate imply

    sup_(y in boundary B)
      |q_R(R e+y)-exp(ik R e.d)q_B(y)| <= M'/R.                (3)

Since p(R e+y)=exp(ik R e.d)p(y) and |p|=1, division by k p removes the translation phase EXACTLY. Thus the demodulated ball density converges uniformly to that in STATEMENT.md, with error at most M'/(kR).

## Transfer of the strict certificate

Choose R so large that M'/(kR)<1/240. The support function of the convex hull of three points changes by at most their largest pointwise displacement. The original triangle has support function strictly above 1/120 in every unit direction, by PROOF.md Section4. Its perturbed triangle therefore has support function strictly above 1/240 in every direction. The separating-hyperplane characterization of a closed convex set then implies that it contains the closed disk of radius1/240 strictly inside. This also shows the perturbed triangle is nondegenerate and contains0 strictly.

Choose the three smooth bumps on the translated ball as in PROOF.md Section5. To get a weight positive on ALL of boundary(D_R), add a small positive constant on the complete boundary, including C, then adjust two of the positive bump coefficients. The right-hand side to be canceled is now the full integral of q_R/(kp) over all walls. It is finite, and the two independent bump averages solve the same two-real-dimensional equation. Taking the constant small preserves positive coefficients. This gives exactly a strictly positive complete-wall b with integral b q_R/p=0.

## Scope and first open arrow

The extension proves that keeping a prescribed arbitrary C does not salvage the tested individual-density phase-half-plane or positive-weight premise. It neither starts from nor constructs a distinct same-data pair. It supplies no new relation between q_1 and q_2 induced by their equal outer data. That genuinely joint static implication is still the first open arrow.

No new computation is needed: the exact certificate supplies an open quantitative margin and (3) is a complete analytic uniform error bound with finite fixed-background constants. The constants are not claimed numerically evaluated.
