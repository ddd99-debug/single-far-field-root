# Additional exact physical nonlinear range test

Retain the exact radii a,b, eta=log(b/a), normalized zonal Legendre spaces H^s_sigma, actual outgoing extension E_a and physical coefficient-one pure inner-ball field U_a from the complete integrated proof. Fix any real s and sigma>0. Choose sigma<beta<sigma+eta and set

    z0=cosh(beta), H(mu)=1/(z0-mu),
    r_epsilon(mu)=b+epsilon H(mu),                 epsilon>0.

Let D_- be the ball of radius a, and D_+(epsilon) the bounded domain inside the radial graph r=r_epsilon(omega dot d). For every positive epsilon these are strictly nested distinct admissible real-analytic obstacles; for epsilon tending to zero their outer displacement tends to zero in H^s_sigma and in every fixed C^m norm. In particular H belongs to H^s_sigma.

Define the actual physical residual and the actual moving outgoing transfer, both pulled back to the real angular interval, by

    R_epsilon(mu)=U_a(r_epsilon(mu),mu),
    (P_epsilon f)(mu)=(E_a f)(r_epsilon(mu),mu).

Then for every epsilon>0,

    R_epsilon not in P_epsilon(H^s_sigma).

For every real t, R_epsilon and R_epsilon-R_0 also do not belong to H^t_(sigma+eta). By contrast R_0=U_a(b,.) is angular-entire and belongs to P_0(H^s_sigma). More generally for every concentric B>a the pure residual U_a(B,.) belongs to P_(a,B)(H^s_sigma), with unique preimage coefficients

    i^l sqrt(2l+1)[j_l(B)h_l(a)/h_l(B)-j_l(a)].

The precise supporting continuation estimate is included: for any f in H^s_sigma and beta<sigma+eta, E_a f has a joint holomorphic continuation near all real pairs r>=b, z in [-1,cosh beta], and is uniformly O(1/r) on that angular segment. The same statement holds for U_a-exp(ir z) for every finite beta. Hence a hypothetical moving-range equality continues along z tending to z0 from below, where r_epsilon(z) tends to positive infinity, and would equate the coefficient-one plane factor of modulus one to a quantity tending to zero. Bernstein-ellipse coefficient and continuation lemmas are supplied in full.

The theorem refutes a specific actual nonlinear residual-membership claim in a proposed moving analytic range. It neither supplies equal-data obstacles nor proves universal uniqueness. It does not assert nonmembership for every possible input space, for beta>=sigma+eta, for negative epsilon, or for outer surfaces constrained by an independently solved real-root equation. It does not exclude formulations that move the inner continuation domain and its singularities, provided they prove their own membership and convergence estimates. The original k,d are recovered exactly by y=kx and division of every radius by k, preserving coefficient-one incidence, outgoing radiation and all geometric admissibility conditions.
