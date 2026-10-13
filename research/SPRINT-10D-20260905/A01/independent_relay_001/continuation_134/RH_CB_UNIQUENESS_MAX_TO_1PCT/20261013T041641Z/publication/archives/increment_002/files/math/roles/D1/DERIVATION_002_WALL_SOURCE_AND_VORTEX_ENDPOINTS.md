# D1: what the actual wall PDE does and does not impose on phase

AUTHOR derivation on J-U001; FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
This extends FIRST_DERIVATION_001.md without changing its bytes.

## Statement and hypotheses

At any smooth patch of one actual complete sound-soft wall, let t>=0 be distance into its own fluid, nu the material-outward normal, H=div(nu) the sum of the principal curvatures, B the second fundamental form, and q=partial_nu U. All coefficients below are evaluated at t=0. Write Delta_Gamma for the surface Laplacian.

The actual field has the expansion

    U(y,t)=t q(y) - (t^2/2) H(y)q(y)
      + (t^3/6)[(H^2+|B|^2-k^2)q-Delta_Gamma q](y)+O(t^4). (5)

The error and its needed derivatives are uniform on compact smooth patches. Hence the current J=Im(conj(U) grad U) satisfies

    J_tan=t^2 Im(conj(q) grad_Gamma q)+O(t^3),
    J.nu=-(t^3/3) div_Gamma Im(conj(q) grad_Gamma q)+O(t^4). (6)

In particular the boundary PDE does not give div_Gamma Im(conj(q)grad_Gamma q)=0. It supplies the balancing normal current in (6).

If q has a simple zero at y0 (the real 2-by-2 derivative of q along Gamma is invertible), there is a unique smooth nearby interior zero curve of U for small t>0. It meets the wall normally. In surface coordinates centered at y0 its expansion is

    y(t)=y0+(t^2/6)(D_Gamma q(y0))^(-1)Delta_Gamma q(y0)+O(t^3). (7)

Its small transverse circulation has the index of q at y0, with both signs possible in the local PDE. These are conditional local conclusions. No regularity, simplicity, finiteness, or exhaustion assertion is made for the whole zero set.

## Complete derivation

In normal coordinates the Helmholtz operator is

    partial_t^2 + H_t partial_t + Delta_{Gamma_t}+k^2,

where H_0=H and partial_t H_t at 0=-|B|^2. The latter follows by differentiating each parallel-surface principal curvature kappa/(1+t kappa). Put U=tq+t^2 a+t^3 b+O(t^4). The constant coefficient in the PDE is 2a+Hq=0. The coefficient of t is

    6b+2Ha-|B|^2 q+Delta_Gamma q+k^2 q=0.

These two equations give (5). The t derivative of Delta_{Gamma_t} acting on U contributes only at order t^2, since U at t=0 is identically zero; it does not alter the displayed coefficient.

For the normal current, terms of order t and t^2 in conj(U) partial_t U are real. The order t^3 imaginary part is

    Im(3 conj(q)b+2|a|^2+conj(b)q)
      =2 Im(conj(q)b)=-(1/3)Im(conj(q)Delta_Gamma q).

Because grad_Gamma conj(q).grad_Gamma q is real, the last expression is -(1/3)div_Gamma Im(conj(q)grad_Gamma q). The tangential expansion is immediate from (5), and proves (6). Where q!=0 one may also divide (5) by tq and obtain

    partial_t arg U=-(t/3)Im(Delta_Gamma q/q)+O(t^2).

This is a derivative of a local phase only; it does not assume a global phase branch.

The quotient f(y,t)=U(y,t)/t extends smoothly to t=0 by the integral identity f(y,t)=integral_0^1 partial_t U(y,st) ds. At (y0,0), f=0 and D_y f=D_Gamma q is invertible. The implicit function theorem gives the claimed zero curve. Equation (5) shows partial_t f(y0,0)=0 and the coefficient at t^2 is -Delta_Gamma q(y0)/6. Solving its Taylor equation gives (7). For a small oriented circle in a transverse plane at fixed t, f is an orientation-preserving or orientation-reversing real diffeomorphism to first order according to sign det D_y f. Multiplication by the positive t does not change winding; its index is sign det D_Gamma q at t=0. The invertibility and charge persist for small positive t.

## Exact logical test of the tempting boundary equation

This is only a test of a local proposed lemma; it is not an admissible physical obstacle field or an inverse construction. Use Cartesian coordinates (x,y,t), a flat zero wall t=0, arbitrary real c, and the same positive k. Set

    A(t)=sin(kt)/k,
    B_c(t)=c(kt cos(kt)-sin(kt))/k^3,
    U_loc=A(t)[x+i(y+c x^2)]+i B_c(t).                 (8)

Here A''+k^2 A=0 and B_c''+k^2 B_c=-2c A. The tangential Laplacian of x+i(y+c x^2) is 2ic. Therefore (Delta+k^2)U_loc=0 exactly, U_loc=0 on t=0, and partial_t U_loc at t=0 is

    q_loc=x+i(y+c x^2).

The surface-current divergence is 2cx, which is not identically zero when c!=0. The zero of q_loc at (0,0) is simple with index +1. The actual local zero curve for small t>0 is

    x=0,
    y=c[1-kt cot(kt)]/k^2=c t^2/3+O(t^4),

in agreement with (7). Complex conjugation supplies the opposite local charge. This exact test keeps a full zero wall and the Helmholtz equation; it deliberately makes no coefficient-one incident-plus-outgoing or finite-material assertion. Thus it rejects only a derivation of surface-current conservation from the local wall PDE. It does not reject a theorem that uses the full actual source.

## The complete source relation that remains to be used

Let V_Gamma be the boundary trace of S_Gamma and K'_Gamma the principal-value normal derivative in the material-outward orientation. The actual density obeys both

    V_Gamma q=p|Gamma,
    (1/2 I+K'_Gamma)q=partial_nu p=ik(d.nu)p.       (9)

The second relation is the interior derivative of H=p; the first is its continuous trace. The single-layer jump is partial_nu^+H-partial_nu^-H=-q. Thus partial_nu^+H=ik(d.nu)p-q, consistent with H=-s in its own fluid. These are the complete actual Cauchy data, not a freely chosen boundary density.

At interior resonances the first equation alone must not replace (9). A density with zero single-layer boundary trace may generate an interior eigenfield while its exterior potential is zero. The second equation and the original identity H=p throughout D select the actual source. No inverse of V_Gamma is taken here, and no kernel is omitted.

The normal-derivative jump formula here can also be read distributionally: H is continuous and solves (Delta+k^2)H=-q delta_Gamma. A piecewise smooth continuous function has surface source equal to its outer-minus-inner normal derivative. The +/- half-traces define K' by their average, so no sign convention is hidden.

## Attempt, first gap, and scope

The proposed improvement was to deduce a homogeneous weighted phase equation on the complete connected wall, then use a phase lift to force constant q phase. Formula (6) shows exactly why that deduction fails: the first allowed normal current balances the surface divergence. The actual exterior does not have a reflecting boundary condition at a positive t collar. The local field (8) rules out silently deleting this term.

It remains possible that the complete nonlocal equations (9), together with a second zero wall in the same actual field, constrain charges. No such constraint has been established. The first open arrow is still a full-source incompatibility with the required discrepancy periods, now explicitly beyond any local wall-PDE argument.

The complete source is preserved in (9); there is no altered p, physical test incidence, tail truncation, chosen two-phase field, or extension of physical U through material. Formula (8) is labeled as a limited logical countertest and never substituted into J-U001. The general zero set, handles, hidden components, and all shell resonances remain allowed. N/X/CB/SC OPEN.

## Reproducibility

Differentiate (8) twice in x,y,t to check its exact PDE; the formulas for A and B above suffice. Substitute the Taylor polynomial into the stated normal-coordinate operator to check (5), then multiply the two polynomials to obtain (6). This is exact symbolic mathematics; no numerical claim or executable computation is used.

Terminal verdict: CHECKPOINT
