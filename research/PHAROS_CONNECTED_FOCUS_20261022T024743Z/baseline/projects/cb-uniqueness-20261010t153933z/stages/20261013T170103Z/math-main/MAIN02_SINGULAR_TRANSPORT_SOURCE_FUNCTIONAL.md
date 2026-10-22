# Main02 — the full local source functional at a simple twist zero

Main derivation, Stage11, about17:29UTC. UNVERIFIED algebra for B's full forced successor, not an assertion that the physical forcing meets an incompatible sign. The leading homogeneous simple-zero restriction itself is already accepted in e134fee5ad2d6fa8 and must not be resubmitted as new.

Consider the UNDIVIDED smooth real scalar equation

    tau(t)y'(t)+a(t)y(t)=f(t),
    tau(t)=t kappa(t), kappa(0)!=0,
    a(t)=tau'(t)/2+(j+1)delta(t).

Here t is signed arclength relative to the actual simple zero. Set

    alpha=-a(0)/kappa(0),
    b(t)=[a(t)/kappa(t)+alpha]/t,
    mu(t)=exp(integral_0^t b(u)du),
    x=mu y, g=mu f/kappa.

The numerator defining b vanishes at0, so b and mu are smooth across0, with mu(0)=1. Direct differentiation gives the exact equation

    t x'-alpha x=g.                                      (1)

No division by a vanishing function of the unknown/source has occurred; the t factor remains in (1).

If alpha=ell is a nonnegative integer, a smooth local solution requires

    R_ell(f):=[t^ell](mu f/kappa)=0.                      (2)

This is sufficient as well. Write g=sum_(h<ell) g_h t^h+t^(ell+1)H(t), using smooth Taylor remainder and (2). Then every smooth solution is

    x=sum_(h<ell) g_h t^h/(h-ell)
       +c t^ell+t^ell integral_0^t H(u)du.                (3)

Differentiating proves (1). The same c is required on both sides by the ell-th derivative at0, so no two independent side constants survive smooth gluing. For ell=0 the empty sum is zero and the formula still holds. For f=0 this is the complete local one-dimensional homogeneous kernel, with order ell.

If alpha is not a nonnegative integer, choose an integer N>=0 with N>alpha. Taylor-expand g=sum_(h=0)^N g_h t^h+t^(N+1)H(t). All denominators h-alpha are nonzero, and a smooth solution is

    x=sum_(h=0)^N g_h t^h/(h-alpha)
       +t^(N+1) integral_0^1 u^(N-alpha) H(ut)du.         (4)

The integral and all its t derivatives converge because N-alpha>0. Integration of the u derivative verifies (1). Every smooth homogeneous solution has all Taylor coefficients zero; on each side it is a constant times |t|^alpha, which is smooth at0 only when that constant is zero in this nonresonant case. Hence (4) is unique. This conclusion concerns smooth germs, not analytic series.

For a full physical successor row f is the COMPLETE propagated PDE/two-wall residual. Equation (2) is then a concrete linear pairing of the actual old amplitudes and their constants. It must be evaluated with those constants retained. A coefficient multiplying an old constant may allow that constant to be fixed and is not automatically an extra geometry obstruction. Its exact normalization/sign and finite jet depth come from the carrying row, which author B is deriving. Main does not set f or its lower-state terms to zero.

The leading value is alpha_n=-1/2-(n+1)delta(0)/tau'(0). Under the older e134 coordinates tau_old=-tau and delta_old=6delta, its odd/odd rational condition is exactly the same integer resonance, not a new theorem. Higher-order/flat zeros are not covered by (1): flat homogeneous solutions can occur across irregular singularities, and finite order of the whole physical field does not imply nonflatness of every individual leading coefficient. Zero arcs and arbitrary zero sets remain on the coverage board.

Classification: explicit unverified source/matching tool. The unpaid arrow is an actual full successor f yielding a new restriction incompatible with two original phases, beyond accepted homogeneous arithmetic.
