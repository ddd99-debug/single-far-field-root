# M005 — the two actual level derivatives and the first missing sign

AUTHOR_RESEARCH / interface stress test, SAME J034/v1, not a theorem of physical obstruction. This tests the optional ROOT same-source two-weight suggestion. No finite modal cancellation is asserted to be physically realizable.

With M001's complete actual coefficients, put w_n=S_n(1)^2 omega_n(a1) sin(2 Delta_n), r_n=omega_n(a2)/omega_n(a1)>0. Simultaneous vanishing of the two complete level derivatives is exactly

    sum w_n=0,   sum r_n w_n=0.

The sums are absolutely convergent by the actual source and differentiated source tails in B002. If the ACTUAL w_n had exactly one sign change and the ACTUAL r_n were strictly monotone, these two identities would be incompatible: subtract the first multiplied by a value between the two adjacent r's at the sign change. All resulting nonzero terms would have the same strict sign. The argument also covers one-sided zero terms; infinitely many terms are handled by the proved absolute sums.

Neither hypothesis has been proved here for the actual prolate pair. Positive outward radial flux gives omega>0, not monotonicity in the separation eigenvalue, nor a bound on how many multiples of pi/2 the actual phase gaps cross. Even monotone ratios are insufficient if the signs change twice: abstract weights (-2,3,-1) at ratios (1,2,4) have both sums zero. This is an algebraic hypothesis test only, NOT actual modal weights or a physical counterexample.

There is an exact way to see the remaining radial sign obligation. For a continuous real separation parameter lambda, let H_lambda be the outgoing radial solution with the SAME leading coefficient exp(if xi)/xi. It solves

    (P H')'+(f^2 xi^2-lambda)H=0, P=xi^2-1.

On a compact real lambda interval, outgoing Volterra construction at sufficiently large xi (integrable O(xi^-2) transformed potential), followed by ODE propagation, differentiates this family. Conserved positive outgoing flux excludes real zeros. Differentiating the equation gives the exact Wronskian identity

    partial_lambda(H'/H)(a)
       =- [P(a) H(a)^2]^-1 integral_a^infinity H(xi)^2 dxi.

The integral is absolutely convergent at infinity since H=O(xi^-1); the differentiated Wronskian tends to zero there. This is a complex square, not a modulus square. Consequently

    partial_lambda log[omega(a2)/omega(a1)]
      =2 Re integral_a1^a2 [P(xi) H(xi)^2]^-1
                              integral_xi^infinity H(s)^2 ds dxi.

No sign is granted for this actual outgoing kernel. Replacing H^2 by |H|^2 would change the problem. A new positive-kernel representation or exact sign bound, together with an actual phase-gap sign-count bound (or a stronger source-weight estimate), would be needed to use the two-level moment criterion.

This calculation does not claim r_n is nonmonotone, that either derivative vanishes, or that descent is impossible. It identifies the first unpaid substitution in this proposed joint screen. It supplies no useful a/B comparison and does not replace the nonconfocal full real response.
