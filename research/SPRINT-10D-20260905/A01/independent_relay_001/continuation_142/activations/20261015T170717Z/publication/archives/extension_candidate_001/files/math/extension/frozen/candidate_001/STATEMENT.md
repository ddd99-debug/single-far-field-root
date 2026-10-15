# C142 extension — exact quartic actual-field continuation obstruction

RH_MODE=RETHLAS_ONLY. Same activation C142_20261015T170717Z. Author candidate; independent acceptance is false. The main T_ell proof and its actual acceptance remain frozen and unchanged. The present candidate has two distinct outputs: the structural conditional criterion in TRANSFERABLE_CRITERION.md and the new actual-field statement below. Only the latter is the nonellipsoid probe result.

## Fixed physical data and hypotheses

Fix any a>0, c in R^3, real orthogonal matrix O whose columns are the specified orthonormal frame, real k>0, and real unit direction d. Write y=O^T(x-c)/a, delta=O^T d, q=ka. For any one fixed epsilon in (0,1], let

    K_epsilon={x in R^3: |y|^2+epsilon(y1^4+y2^4+y3^4)<1}.

Let U_epsilon=p+u_epsilon^s be its actual sound-soft total field, where p(x)=exp(ik d.x) has coefficient exactly one, (Delta+k^2)U_epsilon=0 in R^3\closure(K_epsilon), the whole Dirichlet trace is zero, and u_epsilon^s satisfies the outgoing Sommerfeld condition. The complete outgoing response is used at this same k,d. No extra incidence, source choice, spectral truncation, smallness or nonresonance condition is permitted.

## Theorem T_quartic_product (author candidate)

The set K_epsilon is a bounded nonempty strictly convex real analytic obstacle with connected smooth full boundary and connected exterior, and it is not an ellipsoid for every epsilon in (0,1]. Set

    rho_epsilon=sqrt(2/(1+sqrt(1+4epsilon))),
    Q={omega in C^3: omega.omega=1}.

For every real R with 0<R<rho_epsilon there is NO single-valued holomorphic function H on (C\[-R,R]) x Q such that, for every positive real z and real omega in S^2 with c+a O z omega in the physical exterior,

    H(z,omega)=exp(-ik d.c) U_epsilon(c+a O z omega).

Here the physical exterior points automatically have z>=rho_epsilon>R. Complex dot products in Q are bilinear; norms of complex vectors are Hermitian. All assertions quantify analytically over the displayed interval, with epsilon held fixed throughout each physical proof. No uniform bound on exterior inverse or source norms as epsilon tends to zero is asserted.

## Precisely delimited consumer

This excludes that specific whole angular-quadric, compact radial-cut product continuation of the actual original field. It neither excludes all alternative continuation domains nor gives a pair of equal far fields, nonuniqueness, or a uniqueness theorem for K_epsilon against competitors. It is not a contraposition of the sufficient criterion: the contradiction is derived directly from the actual quartic wall, its exact common-zero continuation curve, and both actual Green sources.

The first unsupported stronger conclusion would be: this product-domain obstruction decides single-incidence uniqueness for K_epsilon against arbitrary CB competitors. That implication is not used or claimed. A different usable continuation domain or another physical mechanism would be new input; none is supplied here.

The original full extension instruction is preserved in INPUT_PROMPT.md. Main T_ell continues to cover every ellipsoid reference and every TASK-defined smooth connected-boundary competitor for every original real k>0 and real unit d, with equality of the complete complex far field. The new positive-epsilon obstacles are outside that reference class.
