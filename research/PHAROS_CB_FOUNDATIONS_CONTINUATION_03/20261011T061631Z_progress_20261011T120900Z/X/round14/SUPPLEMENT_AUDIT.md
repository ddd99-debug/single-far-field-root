# The same actual residual audit: the two exposed refinements

Author max2, round14. UNVERIFIED internal calculation, not submitted.
This extends the whole round13 derivation; it does not promote that
derivation to a fact. The accepted recurrence and canonical convention
are facts 9186596065d1c965 and c3b12ad171482057. All original lower
coefficients and both original walls remain present.

For q a positive multiple of three, use L=kappa^2(d_theta^2+1/4),
lambda_q=-kappa^2 b(q+1)(q+2), T_q=L-lambda_q,
sigma_q=cos(q alpha), eta=cos(3alpha), zeta=sin(alpha), and

    K_q=sigma_q kappa zeta q/[8(q+1)(q+2)],
    Delta_q=lambda_q-lambda_(q+3)=6kappa^2 b(q+3),
    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    H_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g.

Here a_q is an operator coefficient and is unrelated to the constant
first-wall coefficient a1. The scalar s_q and f_q are the complete
round13 expressions. R=R_q^0 and C=C_q^old are the exact residuals of
the same inherited state, not separately chosen loads. Write A=A_q,
B=A_(q+3), K=K_q, K+=K_(q+3). The two complete rows are

    T_q A=-R/K,
    T_(q+3)B=H_q A-S_q R/K-C/K+.

These include the entire earlier radial, harmonic, curvature and wall
composition state through the finite source extractor. For q=3 that
earlier sum is empty; for later q it is not replaced by zero.

## Reusing the actual first row

The prior transform Btilde=B-S_q A gives

    T_(q+3)Btilde=
      [a_q Delta_q L+(f_q-Delta_q s_q)
       +(c_q+gamma_q)[L,g]
       +gamma_q(Delta_q-k^2-lambda_q)g]A-C/K+.

Substitute the ACTUAL equation LA=lambda_q A-R/K. The result is

    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K+,

    Chat=C+beta_q R,
    beta_q=(K+/K)a_q Delta_q
      =eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)].

The ratio uses sigma_(q+3)=eta sigma_q, so both signs are retained.
The factor beta_q has limit eta 9kappa^3 b/8. The operation moves a
derivative into a correlated old residual; it does not annihilate it.
This confirms OPERATOR_X_CONSTRAINED_OLDER_LOAD.md at its finite scope.

## Keeping the residual as a coordinate

Set alpha_q=a_q/K=3(q+7)/[2sigma_q zeta(q+3)] and Bhat=B-alpha_q R.
Since alpha_q is independent of theta,

    T_(q+3)Bhat=H_q A-Cbar/K+,
    Cbar=C+(K+/K)(s_q-gamma_q g-a_q lambda_(q+3))R.

Indeed S_q+a_q T_(q+3)=s_q-gamma_q g-a_q lambda_(q+3), so the
derivatives of R cancel exactly. The commutator remains inside H_q A.
For m_q=-a_q lambda_q+s_q-gamma_q g,

    Bhat=Btilde+m_q A,
    Cbar=Chat+(K+/K)m_q R.

The equality |alpha_q|<=5/(2zeta) follows from q>=3. For any scalar
norm, the sum-norm maps (B,R)<->(Bhat,R) therefore have norms at most
1+5/(2zeta), uniformly in q. This proves exactly the enlarged-pair
reconstruction asserted by MAIN17. It controls neither R nor Cbar nor
the other coefficients of V. In particular replacing R by zero would
invalidate the calculation for a general later amplitude.

At a weighted sequence level the same map remains bounded if B and
its paired R both carry the weight rho^(q+3). It still provides no
estimate from kernel inputs to that enlarged state. The full-cutoff
investigation below retains this unpaid map explicitly.

There is a useful conditional sequence bound once the actual amplitudes
are controlled. On the accepted strict-slope family the full degree-q
support has |ell|<=mu(q). Since R_q^0=-K_q T_q A_q, its multiplier obeys

    ||R_q^0||_tau<=C_R q ||A_q||_tau,
    C_R=kappa^3 zeta(b+1/80)/8, q>=3.                       (6)

Indeed |K_q| kappa^2 mu(q)^2
=kappa^3 zeta q[b+1/(4(q+1)(q+2))]/8, and
(q+1)(q+2)>=20. Thus for any s>rho>0,

    sum_q rho^(q+3)||R_q^0||_tau
      <=C_R rho^3/[exp(1)log(s/rho)]
                                *sum_q s^q||A_q||_tau.     (7)

For every q, q exp(-q log(s/rho))<=1/[exp(1)log(s/rho)]; summing
proves (7) with a constant independent of the cutoff. This pays one
fixed radius loss for the residual coordinate, conditional on an
analytic amplitude bound. It is not iterated at every row. The latter
amplitude bound from all kernel inputs, and all remaining pure
coefficients of V, are still unpaid. This neither treats R as free nor
declares it small; it quantifies its relation to the actual A state.

## Full-read acknowledgment

Both exposed notes, the supplement1047 control note, and native entries
54c24c4733f6e29b, 47db4afa2be39cdf, cd057946509d029b were read in full
in this round before the calculation. This is author-exposed checking,
not an independent review and not a new acceptance.
