# N10 first carrying formulas — AUTHOR_UNVERIFIED

Execution backend PHAROS. Same activation20261014T075449Z and original canonical source. No fact_submit or helpers authorized. This file records an evolving whole derivation, not an accepted premise.

For an actual rank-one finite-type arc, use arclength s and normal coordinates with first-order orthonormal frame, exact real coordinate Re(e^{-i alpha(s)}U)=A(s)x, A>0, and actual imaginary part B(s,y)+x c(s,x,y), B=b(s)y^ell+O(y^(ell+1)), b nonzero, ell>=2. The finite-order restriction to the real-zero sheet is an additional hypothesis.

The candidate collapsed loads are

    w_sigma(s)=A(s)[2(p-e_a)(gamma(s))
                   - integral_0^pi phi_a(alpha(s)+sigma theta)sin(theta)dtheta],
    sigma_+=sign(b), sigma_-=sign(b)(-1)^ell.

A quantitative proof should give a scale-R weak error O(R^3) for three-dimensional C^1 test functions whose derivative costs R^-1. This is the estimate needed for an O(r) value remainder, and is stronger than weak source convergence. The proposed coefficient is

    c_y=-(w_+-w_-)/(2pi), c_x=0,

so c_y=A sign(b)/(2pi) integral_0^(2pi) phi_a(alpha+theta)sin(theta)dtheta for odd ell and is zero for even ell.

NEW ENERGY WARNING. With rho_epsilon=sqrt(rho^2+epsilon^2), the leading x part of V_epsilon is

    A^2(B^2+epsilon^2)/(A^2 x^2+B^2+epsilon^2)^2,
    integral_R V_epsilon dx = pi A/(2 sqrt(B^2+epsilon^2)).

Thus the curve measure scale is epsilon^(1/ell-1), with density

    K_ell(s)=pi A(s)|b(s)|^(-1/ell) I_ell,
    I_ell=integral_0^infinity (1+t^(2ell))^(-1/2)dt.

This replaces, and does not reuse, the rank-two log coefficient. For fixed smooth comparisons and the actual continuous response, the expected leading limit is epsilon^(1-1/ell) E_epsilon^chi(w) -> integral eta K_ell |w_C|^2 ds.

A trace-invisible smooth mode proportional to y^j on the sheet has local unregularized potential cost integral |y|^(2j-ell)dy. It need not have the bounded invisible block used in accepted84ae. In particular j=1 is logarithmically costly at ell=3 and more singular at ell>3. An epsilon-dependent entire-E minimum cannot be exchanged with a fixed-vector limit.

If the value expansion v_a-v_C=c_y y log(r)+O(r) is paid, cancellation of v_C by any FIXED smooth E shift still leaves |w| at least const |y log y| throughout a central strip |x|<=const |y|^ell wherever c_y!=0. There |partial_x log rho| has size const |y|^-ell on a substrip, so the quotient cost dominates integral |y|^(2-ell)log^2|y|dy. This diverges for every odd ell>=3. It is a new local conditional necessity, not a canonical-source sign or outer-response conclusion.

The whole-E boundedness equivalence can be proved without bounded minimizing coefficients a priori: a fixed open region away from the zero set has a positive definite quotient form on E; a bounded total local energy sequence forces its E coefficients to be bounded there. Subsequence/Fatou then supplies one fixed finite-energy adjustment. Therefore the above odd-ell obstruction should force the actual whole-E minimum to diverge, though no rate has yet been proved.

Remaining work: exact bounded-phase weak error, full potential/curve regularity, actual regulator remainder and source/radiation consumer. No general N/X/CB/SC conclusion.
