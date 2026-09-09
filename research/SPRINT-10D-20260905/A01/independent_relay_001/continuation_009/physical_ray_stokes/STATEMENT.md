# Exact statement: actual physical-ray two-saddle contrast

Fix k=1 and the first two positive j1 roots a<b. Use precisely the complete canonical first-order solution and actual central quadratic defect N of the carrying M33/SECOND_ORDER_RANGE_AUDIT/actual completed-contrast proofs, with all finite coefficients, completed products, and the positive Psi P_l' convention retained. The carrying full proofs are part of this statement's mathematical dependencies; no prior verdict is a premise.

Let

    xi=a/b, C=xi/[2b^2(1-xi^2)], A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    kappa_R=j1'(R)=cos(R),
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    C_*=8 A_b gamma_b B_*/sqrt(3) != 0,
    Ev f(t)=[f(t)+f(-t)]/2.

For T>0 put r=(b^3T/4)^(1/3). Then the actual full-series contrast obeys

    Ev N(iT)=C_* r^5 exp(bT+3r/2)
        [cos(3sqrt(3)r/2+2pi/3)+O(1/r)]

as T tends to infinity. The error is additive and bounded uniformly for all sufficiently large positive real T. The proof retains both roots w_+=r exp(i pi/3) and w_-=r exp(-i pi/3) of the negative real cubic argument. It does not extrapolate the previous strict-sector asymptotic.

For

    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3,

all sufficiently large integers n satisfy

    |Ev N(iT_n)| >= (|C_*|/2)r_n^5 exp(bT_n+3r_n/2).

The actual N has real coefficients, so |N(iT_n)| has the same lower bound. In particular no bound C(1+T)^M exp(bT), with fixed finite C,M, holds on the entire positive imaginary ray. No such lower bound is claimed for every sufficiently large T: the even contrast has infinitely many zeros there.

The proof also establishes the needed completed-product interface without a zero-free assumption. Take a closed wedge |arg t-pi/2|<=eta<pi/4 and a slightly enlarged wedge still of this kind; define w_+,w_- there by the root branches in PROOF.md Section 3, at any fixed positive cubic scale. Suppose G is globally entire with bound C exp(A(1+|z|)^sigma), some sigma<1, and has on the enlarged wedge a bound by a finite sum of envelopes |z|^p[exp(3Re w_+(z))+exp(3Re w_-(z))]. Then, for s in a fixed compact subinterval of (0,1] and a fixed carrier z_0=-ic, c>0,

    S_s[e^(z_0 dot)G](t)
       =s^2e^(s z_0t)[G(st)+O(E(st)/|t|)],
    S_s(P_l')=s^(l+1)P_l'.

This is an additive envelope estimate for the full completed product; it remains valid at zeros of G. The exact pure multiplier, full translated resolvent tail, standing Mellin integrals, and final V multiplier are all retained.

The endpoint comparison with a finite-order real-direction Herglotz field uses the elementary bound C(1+||z||)^M exp(|Im z|). Applying it to a second-order incident correction still requires the separate exact incident-to-defect equation. This statement does not independently assert that equation, classify every first-order choice, prove a nonlinear continuation obstruction for unrestricted families, or solve the original fixed coefficient-one plane obstacle problem.
