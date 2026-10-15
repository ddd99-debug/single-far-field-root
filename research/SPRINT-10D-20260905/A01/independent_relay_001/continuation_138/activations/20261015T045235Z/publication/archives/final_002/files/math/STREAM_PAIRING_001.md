# Complete cross-degree stream pairing

Status: AUTHOR_RESEARCH; no sign theorem is asserted.

## Definitions and convergence

Use the dimensionless variables t=kr, A=ka and the exact C_l,R_l from RADIAL_PHASE_DERIVATION_001. Set a_l(t)=C_l R_l(t,A), lambda_l=l(l+1), and

    V(t,mu)=sum_l a_l(t)P_l(mu).

All derivatives below converge uniformly on compact t>0 intervals and real -1<=mu<=1 by C059's full-tail estimates. Products may therefore be expanded into absolutely convergent double sums. Primes on R denote t differentiation, and primes on P denote mu differentiation.

Define a dimensionless stream function S by

    S_mu=-t^2 Im(conjugate(V)V_t),
    S_t=(1-mu^2) Im(conjugate(V)V_mu),
    S(A,mu)=0.

Compatibility is exactly the weighted three-dimensional Helmholtz current conservation. The physical stream function in the coordinator's orientation is Psi=S/k. The zero values on both axis rays follow from smoothness and the normalization at t=A.

## Exact full pair expansion

For l<m put

    b_lm=Im(conjugate(C_l) C_m),
    W_lm=R_l R_m'-R_m R_l',
    H_lm=(1-mu^2)(P_l P_m'-P_l' P_m)/(lambda_l-lambda_m).

The Legendre equation gives H_lm'=P_l P_m and H_lm(1)=H_lm(-1)=0. Therefore

    S(t,mu)=-t^2 sum_(l<m) b_lm W_lm(t) H_lm(mu).      (1)

The radial equation gives

    (t^2 W_lm)'=(lambda_m-lambda_l)R_l R_m,
    t^2 W_lm=(lambda_m-lambda_l) integral_A^t R_l(s,A)R_m(s,A) ds.

Substitution in (1) yields the equivalent expression

    S(t,mu)=(1-mu^2) sum_(l<m) b_lm
      [P_l P_m'-P_l'P_m](mu)
      integral_A^t R_l(s,A)R_m(s,A) ds.                (2)

The double-series equality can first be established for compact-annulus partial sums, with the integral from A to t in a common compact positive interval, then passed to the limit. It retains every degree and every phase interaction.

## Why this could carry the whole target

If one proves S(t,mu) is never zero for 0<t<A and -1<mu<1, then a full enclosing smooth rotation-invariant zero wall is impossible. On any connected wall S is constant because V=0 implies its current is zero. A wall component intersecting the rotation axis has S=0. Any smooth boundary separating the center from infinity has such a component: along the positive axis the component of D containing c has a first exit; that boundary component intersects the axis. A smooth two-dimensional boundary component cannot consist only of axis points, so it also contains points with rho>0. Those points would contradict the asserted nonzero S. This uses no radial graph and keeps possible other components.

For an all-component formulation avoiding component identification, follow a path on the boundary component through the first axis exit to a nearby off-axis point. Smooth rotation invariance gives a surface patch there, and S stays zero along the path.

## Exact unresolved sign

Neither b_lm nor the angular determinant nor the radial integral has an established common sign for all l<m. Positivity of adjacent angular determinants alone does not control (2), which contains all nonadjacent pairs. Low radial modes may oscillate. The first open arrow in this route is a genuine all-pair sign or a different exact closure obstruction for (2); term deletion is not permissible.

The small-ka diagnostic in AXIAL_CURRENT_COUNTERTEST_001 is consistent with negative S in the punctured meridian interior, but it does not prove this sign at arbitrary A.
