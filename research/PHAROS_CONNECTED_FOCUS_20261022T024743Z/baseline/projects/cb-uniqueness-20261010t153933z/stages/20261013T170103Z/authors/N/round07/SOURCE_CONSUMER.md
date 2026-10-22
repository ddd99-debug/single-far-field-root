# N07 actual-source consumer and the exact dependence

AUTHOR_UNVERIFIED. The whole proof and all definitions are in DERIVATION.md.
No fact_submit is authorized; main owns publication and review.

For the original U=p-S_-q and canonical g=p-e_* with the ENTIRE E retained,
let rho=|U|, theta=arg U, beta=Im(dU/U), a=rho|beta|^2, n_g=a_T phi,
phi=E_(a dx)[g|theta], and psi=g-phi(theta). Both g and U,bar U are
Helmholtz fields. The complete radial-gradient finite part is

    J_g=theta_*(g grad rho.beta dx)=H_g-n_g',
    H_g(t)=int_(theta=t)rho(beta/|beta|).grad g dH^2.

The J_g notation means the logarithmic-cutoff limit proved in the body;
uncut absolute integrability is not presumed. For sigma=+1,-1,

    K_sigma=exp(sigma i t)(H_g-J_g-sigma i n_g),
    exp(-sigma i t)[K_sigma'+exp(sigma i t)W_g]
                                =n_g''+n_g+W_g.

Thus the two complete first-order phase equations have the SAME residual.
At a finite regular amplitude level lambda the stronger exact identity is

 exp(-sigma i t)[K_sigma,lambda'-R_sigma,lambda]
   =n_lambda''+n_lambda+M_lambda-P_lambda-T_lambda'.

Here M_lambda is the actual g|grad rho| level measure, P_lambda is lambda
times the radial derivative of g, and T_lambda is lambda times g beta.n_rho.
All three are defined in DERIVATION (4.3). This is also the complete scalar
Green identity on {rho>lambda}. The radial derivative flux is retained.

The surviving zero-level source contains

 W_g(exp(sigma i t)h)
 =int_R |a_R|g exp(sigma i theta_R)[h(theta_R)-h(theta_R+pi)]
    +int_Gamma- p q_sigma h(arg q)
    -int_Gamma+ p r_sigma h(arg(-r)),

where q_+=q,q_-=bar q and r_+=r,r_-=bar r. Both physical wall values
are the unit plane p. Both sides of every regular nodal sheet remain.

For the canonical transverse field, n_psi=0 but

    H_psi=J_psi=H_g-a_T phi', K_sigma[psi]=0.

This projection cancels the very flux whose correlation is needed:

 C_psi=int (H_g-a_T phi')bar phi'
   =int overline(phi'(theta))rho beta.
                      [ik d p-grad e_*-phi'(theta)beta].

Its complete radial/divergence identity is

 W_psi=W_g-phi W=-a_T phi''-2a_T'phi' dt-k^2 phi M,

which is precisely the existing covariance equation. The BV derivative
and every phase mismatch are retained, not suppressed.

For F(v)=int a psi bar v, let v_F be the actual outgoing zero-inner-wall
forced response. In the nonradiating branch w=v_F|Omega has outer Cauchy
data zero. Its complete Green work is

    <q_w,p>_- - <r_w,p>_+=F(g)=delta2>0.

The phase-response coefficient eta is DIFFERENT from canonical phi:
eta_m=c_m/[kappa(m^2-1)] for odd |m|>=3, with
c(t)=int_(theta=t)rho psi dmu_t. Set w_H=rho eta(theta), w_T=w-w_H.
Then

    Lw_T=-a[psi-c_H(theta)/kappa],
    r_T=|r|eta(arg(-r)),
    Z_H=F_H(p)=R_H^-+R_H^+,
    <q_T,p>-<r_T,p>=delta2-Z_H, <r_T,p>=R_H^+,
    <q_w,p>=<q_T,p>+R_H^-=delta2.

No zero-outer-conormal condition is transferred to w_T. The entire E
freedom remains; no unchanged L2 resonant coefficients are asserted.
The vanishing phase current of psi does not force c=0 and does not
constrain the actual outer response through these identities.

The missing opposite comparison is therefore NOT supplied by adding
these two projected first-order laws: their exact residuals coincide
with the already available angular equation. This is a dependence
statement for the specified equations, not a refutation of the full
Wronskian method or of uniqueness. The next useful input would have
to involve information not eliminated in this projection and couple
the same original source correlation to the full response in (7.9).
