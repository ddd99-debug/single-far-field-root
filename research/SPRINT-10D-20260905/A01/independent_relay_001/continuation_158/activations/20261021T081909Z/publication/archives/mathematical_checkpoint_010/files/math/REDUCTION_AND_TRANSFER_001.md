# C158 exact reduction and transfer derivation, revision 001

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. Author research; independent C158 acceptance has not occurred.

## Statement and hypotheses

For the original smooth sound-soft quartic body K, the unchanged coefficient-one incident plane, and all six coordinate axes, it suffices to exclude collisions on the surviving part of the closed rectangle [3/4,5/6] x [29/2,20]. For an outgoing homogeneous exterior error w at 0<kappa<=50/3, define G=||w||_(L2 boundary) and T=||grad_Sigma w||_(L2 boundary). Then |w(x/rho)|<=29G+(8/5)T for every original outer-wall point x and every rho in [3/4,5/6]. This does not assert G,T are small for any new candidate.

## Dependencies and complete reduction

The full C155 proof, its embedded C154/C152 foundations, and its actual accepted statement were read. Its accepted Claim 2 excludes 0<rho<=rho_new for every positive k and incidence, and all ratios for 0<k<=k_new. Here P(s)=2s^3-15s^2+24s+1, s_* is its root >5, r_c^2=2/[sqrt(s_*)(s_*-3)], rho_new=(147/125)r_c, R^2=(sqrt(21)-3)/2 and k_new^2=[pi^2/(1-rho_new)^2+6]/R^2. The embedded C154 symmetry projection under collision forces a nonzero shell eigenfunction without harmonic degrees 0 and 1. Radial Dirichlet energy plus that component's angular energy gives k^2 R^2>pi^2/(1-rho)^2+6. This bound is not asserted for every shell function.

P'(s)=6(s-1)(s-4)>0 for s>5, P(5)<0 and P(644/125)=3093/1953125>0. Since (227/100)^2>644/125, rho_new^2>(147/125)^2*2/[(227/100)(269/125)]>(1881/2500)^2. Thus rho_new>1881/2500>3/4. Machin's identity with the alternating arctangent series gives pi>157/50, and (3+2*99/125)^2>21 gives R^2<99/125. Substitution shows k_new^2>(29/2)^2. Finally rho>=5/6 and k<=20 imply k^2R^2<320<330<pi^2/(1-rho)^2+6, contradicting the necessary collision inequality. Both lower sides overlap the old closed exclusions strictly; the upper rho side is excluded; k=20 is retained.

Scaling follows directly from exterior uniqueness: U_(rho K)(x;k,e1)=U_K(x/rho;rho*k,e1). The incident term on the right is exactly exp(ik*x1). The rectangle maps into [87/8,50/3] in kappa, but its actual image is the slanted band (29/2)rho<=kappa<=20rho. No collision is inferred outside or excluded merely by this outer envelope.

## Full-Green transfer

The supplied source is Spence, Chandler-Wilde, Graham and Smyshlyaev, *A New Frequency-uniform Coercive Boundary Integral Equation for Acoustic Scattering*, DOI:10.1002/cpa.20378, Lemmas 2.2, 2.4, 2.5, arXiv id not identified. The exact used statement is: for a C2 Helmholtz solution on a bounded smooth domain V in dimension three, putting Mw=w_r-i*kappa*w+w/r, the integral of |w_r-i*kappa*w|^2+|grad w|^2-|w_r|^2 equals the boundary integral of 2 Re(conjugate(rMw)*partial_n w)+(kappa^2|w|^2-|grad w|^2)y.n. For an outgoing solution on the exterior of a ball the outer-sphere term tends to zero. Its full derivation and differentiated radiation expansion were read in the supplied scom.txt, Lemmas 2.1--2.5. Smooth truncated exteriors of K avoid r=0 and meet the hypotheses.

Let h=y.nu>=r_* by convexity and inner-ball inclusion, R>=|y|, t=grad_Sigma g, q=partial_nu w. The inner boundary normal for the exterior domain is -nu. Expanding the identity therefore yields integral Q<=0 with Q=h|q|^2+2Re[(y_T.t+(1-i*kappa*|y|)g)conjugate(q)]+h(kappa^2|g|^2-|t|^2). Cauchy--Schwarz and removal of the nonnegative kappa^2 term give r_*X^2<=2BX+RT^2, B=RT+sqrt(1+(kappa R)^2)G. Solving the quadratic and using sqrt(a+b)<=sqrt(a)+sqrt(b) gives X<=2B/r_*+sqrt(R/r_*)T<=39G+(17/5)T. All inequalities are weak at zero error.

The exact radial area density is J=r(theta)^3/(y.nu)<9/10, using r_*>393/500 and R<89/100. For z=x/rho, Z=|z|>943/1000>R. Set mu=(z/Z).theta, a=(53/1000)^2 and b=37/25. Then |z-y|^2>a+b(1-mu). Integrating the true radial density gives I2=int_Sigma|z-y|^-2<2*pi*(9/10)/b*log((a+2b)/a)<28 and I4=int_Sigma|z-y|^-4<4*pi*(9/10)/[a(a+2b)]<1400. The logarithm is <7 by the positive partial series for exp(7), not a floating logarithm.

Consequently ||Phi||_2<9/20, and the full normal derivative, with both kappa/r and 1/r^2 terms, has norm <11. Exterior Green is w=Dg-Sq, so |w(z)|<=11G+(9/20)X<=(571/20)G+(153/100)T<=29G+(8/5)T. The zero case follows from X=0 and Green. This uses the actual quartic surface measure; the radius bounds never replace K by a ball.

## Computation, reproduction and scope

The inspected arithmetic scripts were copied byte-for-byte into results/c158/checks_001 before execution. initialize_002.py executed all 11 reduction and 22 transfer comparisons with Fraction arithmetic. The logs and owned-process identity are saved. These executions check the constants, not the PDE proof. initialize_001 failed because an input path was 267 characters; extended Windows path syntax in revision 002 resolved that path API limitation without changing files or permissions.

The first unproved arrow for A158 is: every uncovered ledger leaf -> continuous H1 finite-source certificate and a strictly positive full physical observation margin. New code, new coefficients, and new frequencies require their own analytic and arithmetic audit. No C158 nonauthor acceptance is claimed.
