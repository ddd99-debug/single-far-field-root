# H003: actual nonconstant phase multiplier cannot commute modulo compactness

AUTHOR_RESEARCH. This is a bounded real test on the actual C105 positive zero-control state S0. It refutes one proposed simplification of its operator; it does not refute any original scattering target or the full principal decomposition.

## Claim being tested

The tempting step is

    C_Q(m)=Q^(-N) M_m Q^N = M_m + compact on A_sigma^(1/4),

where m=(S b)/(R b) is the ACTUAL outer phase ratio. This step would replace its H-width symbol by its sigma-width symbol. We show that it is false at S0.

The chart b_R=R b is nonzero on its prescribed complex ellipse. No individual normal is divided out. Q is the actual modulus in (0,1), and m is the real-coefficient analytic function of that actual state.

## The actual source forces m to be nonconstant

This uses the complete physical argument already present in C102 author A PROOF, sections 1–3 (blob 7377b840f3691c2e5d778452fd0699ce8c662108), not its verdict. Here is the needed part.

For c_sec=0 the centered entire auxiliary q_z has a finite-L2 Herglotz density eta(omega), obtained from the original degree-zero/three solid waves multiplied by exp(i z(omega3-1)). Thus the actual incident is t p+(1-t)q_z with t>0, and its complete normalized regular coefficients are

    G_l0=4pi i^l [t c_l+(1-t)eta_l0],
    c_l=sqrt((2l+1)/(4pi)),    |eta_l0|<=||eta||_L2.

The actual B contains a positive ball, is bounded and smooth, and its actual complete normal b_phys is L2 on the full boundary. Whole-exterior and interior Green representation gives, at every point inside B,

    g(x)=integral_boundaryB exp(i|x-y|)/(4pi|x-y|) b_phys(y)dS_y.

It needs no interior spectral inverse. Comparing its full regular coefficients gives

    G_l0=i integral_B H_l(|y|)Y_l0(yhat)b_phys(y)dS_y.

Suppose b_phys had one constant phase theta, so exp(-i theta)b_phys is real. Taking imaginary parts, dividing by c_l, and using |P_l|<=1 yields

    |Im(exp(-i theta)G_l0)|/c_l
      <= sqrt(area B) ||b_phys||_2 sup_(r<=r_plus)|j_l(r)|.

The right side tends to zero factorially by the entire spherical Bessel series. For one of every adjacent pair l=n,n+1 the plane term on the left is at least 4pi t/sqrt(2), minus a term bounded by 4pi(1-t)||eta||/c_l that tends to zero. Contradiction. This is an all-degree coefficient argument with the original unit plane retained.

If m were a real constant, b=b_R(1+zeta m) would have constant phase on the real wall, which has just been excluded. Hence the ACTUAL m is nonconstant. This conclusion does not use the small distance to the seed; it uses the positive plane coefficient and the actual finite-L2 auxiliary source. Phase normalization does not change it.

## A bounded real sequence at the exact analytic width

Let M_m be multiplication in the normalized Legendre basis. For each fixed integer d, its high matrix diagonal has the limit

    (M_m)_(n+d,n) -> mu_d,
    mu_d=(1/(2pi)) integral_0^(2pi) m(cos theta) exp(-i d theta)dtheta.

For a polynomial this follows by multiplying the Legendre Jacobi recurrence, whose two off-diagonal coefficients tend to 1/2. For continuous m, uniform polynomial approximation on [-1,1] and the L2 multiplication norm pass to the limit. Since m(cos theta) is nonconstant and even, at least one d>=1 has mu_d!=0.

Take the REAL vectors

    h_n=exp(-sigma n)(n+1)^(-1/4)Y_n0.

They are unit vectors in A_sigma^(1/4) and converge weakly to zero. Their (n+d)-th weighted output coordinate under C_Q(m)-M_m equals

    (Q^(-d)-1) exp(sigma d)
        ((n+d+1)/(n+1))^(1/4) (M_m)_(n+d,n),

which tends to the NONZERO real number
(Q^(-d)-1) exp(sigma d) mu_d. Both operators are bounded: the C_Q multiplier uses the actual width-H bound, and the ordinary multiplier uses sigma.

A compact operator sends a bounded weakly null sequence to a norm-null sequence. The displayed nonzero coordinate therefore proves noncompactness. No floating computation or spectral scan is used.

To impose the actual barycenter gauge, replace h_n by

    h_n^c=h_n-ell(h_n)tau_A,

where ell is the true normal barycenter functional and tau_A=e3.nu_A, ell(tau_A)=1. Both belong to the actual fixed analytic domain, ell is bounded, and ell(h_n)->0. Thus h_n^c is a bounded real centered sequence with the same nonzero output limit. Adding any finite-rank low-row or finite-source adjustment cannot repair the failed compactness claim.

These test inputs are legitimate real inner normal velocities at the actual state. They are not asserted to solve the full two-wall compatibility equation. A claim about compactness on the operator's whole real domain must hold on them nonetheless.

## Precise impact and limits

The failure is the attempted compact commutation of an actual phase multiplier through Q^(-N). It does not prove that the full reflected operator is non-Fredholm, loses ellipticity, lacks an inverse, or cannot continue. The correct principal symbol keeps m(mu_H(z)) beside a_R(mu_sigma(z)), as in H_OPERATOR_DERIVATION.md.

Nearest predecessor: C102 SOURCE_MULTIPLIER_TEST section 1 already warns that replacing C_Q(f) by unweighted M_f drops width transport; its sections 2–3 reject phase-orbit degeneration and preserve all moving normal terms. The explicit bounded-sequence proof here makes that warning a scoped countertest. Repository firstness is NOVELTY_UNRESOLVED, and this diagnostic alone is not H1.

