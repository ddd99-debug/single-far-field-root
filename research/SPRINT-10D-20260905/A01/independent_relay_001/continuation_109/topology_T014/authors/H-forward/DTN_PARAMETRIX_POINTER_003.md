# DtN consequence to test after the lens estimate

H-forward, AUTHOR_RESEARCH. This is an independent differentiation of the exact reference Green representation, not a replacement outgoing boundary condition.

For inner real level a, inner analytic width tau>0, outer real level b with ell=b-a>tau, write theta(t)=min(tau+t-a,b-t). Let g=y(a), h=y(b) for the SAME actual outgoing solution, A=N+1/2, and

    L_a(t)=sinh(A(b-t))/sinh(A ell).

The reference DD Green derivative at the inner endpoint is G_s(a,t)=-L_a(t). Therefore exactly on smooth data,

    (B(a)+A)g
      =-2 A/(exp(2A ell)-1) g
         +A/sinh(A ell) h +integral_a^b L_a(t) W(t)y(t) dt.

This keeps the ACTUAL h and its entire outgoing branch, all finite modes, and pole-regular W. No physical shell inverse is taken. The expression is an actual parametrix for the gauged DtN remainder, rather than just its principal symbol.

If the lead's lens estimate is proved on this actual domain, it gives a COMPLETE same-width order-zero bound

    ||(B(a)+A)g||_(A_tau^p) <= C_B ||g||_(A_tau^p), p=1/4.

Indeed the first diagonal is bounded; the actual h in ordinary H^p is mapped by the second term to A_tau^p with norm bounded using ell-tau>0; the integral uses |theta(t)-tau|<=t-a and L_a(t)<=c_ell exp(-A(t-a)), followed by the multiplier norm and the lens norm. Constants are finite explicitly through c_ell=(1-exp(-ell))^-1, sup_l 2(l+1/2)/(exp(2(l+1/2)ell)-1), sup_l (l+1/2)exp(-(ell-tau)l), actual physical forward/lifting bounds and ell sup||W||_mult C_lens.

This statement claims order ZERO for C=B+A, not an unproved one-order analytic gain. It is stronger than the old one-order-loss bound for the full conormal, with the actual global branch retained. It depends on the same substantive far-real-level hypothesis as the lens theorem. For the original interval a=s in [log Q,delta], tau=H+s, the remaining radial margin is b-H-2s >= b-H-2delta>0. The coefficient annulus lower bound is always exp(-H).

My examination of lens001 found its capped exponential/high-output absorption argument compatible with the physical H1 trace bound supplied in GEOMETRY_CONSTANTS_002. I have not identified a counterexample. This is an author check only, and the far-level condition cannot be inferred from a short collar. A full written DtN/moving-domain proof is being prepared.
