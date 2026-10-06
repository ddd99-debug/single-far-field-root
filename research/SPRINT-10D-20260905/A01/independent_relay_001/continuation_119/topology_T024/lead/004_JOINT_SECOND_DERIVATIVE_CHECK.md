# Independent check of A002 on the actual local test

AUTHOR_RESEARCH. Read A002 in full and checked the actual equations directly. This is a source-specific derivation, not independent nonauthor review or a new protected range.

Let tau=t_b+s, x_i(s)=x_i^0+tau Z_i with fixed actual Z_i=rho_i omega/t_b, I_s=q0+tau V. Define D_s=(U_s-U0)/tau, j_i(s)=int theta Hess U0(x_i^0+theta tau Z_i)[Z_i,Z_i]dtheta, r_i(s)=Z_i.grad D_s+j_i(s), F_s=E_s r_A-r_B. These objects are evaluated only at actual fluid-side traces; explicit U0 alone uses the radial segments.

The inner condition holds along the whole short TEST path. Its derivative gives U'_s=D_s-tau P_A[r_A] and D'_s=-P_A[r_A] as Euler fields. On B_s no zero trace is assumed away from s=0. The explicit endpoint Taylor identity yields the complete exact off-zero relation

    R_s=tau R'_s+tau^2 F_s.                            (J1)

Indeed U0|B=tau grad U|B.Z_B-tau^2 r_B, and U'_s=D_s-tau P_A[r_A]. This proof preserves the material tangential trace inside R'_s. It gives (R_s/tau)'=-F_s, not a vanishing-residual ODE.

At s=0 set q=P_A[Rhat_A]. Differentiation of E uses the complete outgoing q on both own exteriors. Consequently

    F'_0=E K_A-K_B,
    K_i=Hess Dcal[Z_i,Z_i]-2Z_i.grad q
        +int_0^1 theta^2 D^3 U0(x_i^0+theta t_b Z_i)[Z_i,Z_i,Z_i]dtheta,
    R''_0=-2F-t_b F'_0.                               (J2)

The derivative -2Z.grad q is essential: one contribution comes from changing D_s, another from E/material transport. Removing either would falsely improve the source norm. Both Q loads occur within V,Dcal and q, not as a separate two-dimensional span. The explicit seed cancellation Hess U0(endpoint)[Z,Z]-2j=t_b int theta^2 D^3U0[Z,Z,Z] is exact. It removes an apparent singular quotient; it supplies no sign or extra smallness for the complete F response.

A002's polar identity also checks: with d(omega)=Dcal(R(omega)omega), v=partial_rDcal on the graph and g=grad_S R,

    Delta_S d=(Delta_S Dcal)|R+2g.grad_S v-|g|^2 D_rr+v Delta_S R.

Together with Helmholtz this gives the stated factor (1+|g|^2/R^2)D_rr. At the actual zero anchor d=-U0|B/t_b; OFF zero on B it is instead d=(R_s-U0|B)/tau. That distinction must be retained in any integrated estimate. The real positive factor is not automatically a zero-free complex multiplier; its old chart bound and full derivative input are still paid.

## What has actually been tested

The leading joint derivative cannot be estimated by simply omitting the derivative of the same-field outgoing remainder. The radial Hessian reformulation moves a derivative to the true boundary data and to a tangential derivative with coefficient t_b grad z; it does not make the latter a bounded same-space small perturbation. Current old stronger-input estimates give only a finite old-domain product bound. No all-tail estimate for E K_A-K_B or the complete real/strong response better than the old sufficient majorant has been established.

If a full chord in common fixed spaces is separately paid, integrating J1 gives an equivalent endpoint identity, not an independent new inequality. The short local calculation itself uses no unpaid whole-chord analytic norm and is therefore preserved as the reliable current test. Missing gain is not a disproof for actual F.
