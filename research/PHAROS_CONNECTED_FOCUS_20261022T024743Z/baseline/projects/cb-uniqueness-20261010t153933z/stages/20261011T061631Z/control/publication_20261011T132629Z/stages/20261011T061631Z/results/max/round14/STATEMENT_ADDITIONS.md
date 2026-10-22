
## Complete source, boundary and global clauses

The FF4 convention used here is
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2), with the same complete
complex F on S². All source norms are real L²(Gamma_-) norms with surface
area; volume integrals use Euclidean volume in the indicated coordinates.
Every occurrence of O(||h||² times a regulator rate) is uniform on Hcal.
The slice O(n) in (1.9) is O(n)||h||². Regulators satisfy 0<tau<=1/2.
The full-shell formulas below require smooth h; the separated outer-collar
formulas and estimates apply to all h in Hcal in L².

The analytic factor in (1.8) also satisfies
b(s,t,0)=e(s,t)r_0(s,t) and b_n(s,t,0)=-(H_geom(s,t,0)/2)b(s,t,0).
Define x_c=Re zeta, eta=-Im zeta, T=t-x_c, and G_b=|b|². Thus
eta=gamma n²+O(n³), x_c=mu n²+O(n³), and |eta| is comparable to n².
For each h in Hcal there are real analytic C_h,H_h with

 v_h/b=C_h+i n H_h, C_h(s,t,0)=c_h(s,t)/e(s,t),
 z_h(s,t)=partial_n v_h(X(s,t,0))
          =-integral_Gamma- h(y)q(y)partial_n P(X(s,t,0),y)dS_y,
 H_h(s,t,0)=Im[z_h/(e r_0)],
 (C_h)_n(s,t,0)=Re[z_h/(e r_0)]+(H_geom/2)c_h/e.

For each nonnegative integer m their C^m norms on a fixed smaller collar
are at most C_m||h||. In particular the actual inward normal source z_h
is retained. With Q=T²+eta²+tau²/(G_b n²), for n>0 the exact quotients are

 D_tau=G_b n²Q,
 B_tau=(H_h T-C_h eta/n)/Q,
 A_tau=(C_h T/n+H_h eta)/Q.

Here are the full finite-tau kernels, on a separated fluid compact or the
outer collar. For spatial point X and source y in the complete Gamma_- put

 k_B(X,y)=Im[q(y)P(X,y)bar U(X)]/D_tau(X),
 k_A(X,y)=Re[q(y)P(X,y)bar U(X)]/D_tau(X),
 k_R(X,y)=2tau²q(y)[grad bar U(X).grad_X(P(X,y)/D_tau(X))
                         -k²P(X,y)bar U(X)/D_tau(X)].

Then B_tau=-integral h k_B, A_tau=-integral h k_A and R_tau=-integral h k_R.
In each following double-source integral y,z range over all Gamma_-:

 E_tau=integral h(y)h(z) integral psi²D_tau
                  grad k_B(X,y).grad k_B(X,z)dV_X dS_y dS_z,
 C_tau=2integral h(y)h(z) integral psi²k_B(X,y)
                  J.grad k_A(X,z)dV_X dS_y dS_z,
 P_tau=integral h(y)h(z) integral psi²k_B(X,y)
                  Im k_R(X,z)dV_X dS_y dS_z,
 L_tau=-2integral h(y)h(z) integral psi D_tau k_B(X,y)
                  grad k_B(X,z).grad psi dV_X dS_y dS_z.

All reciprocal-unit, metric and normal derivatives in these expressions
are included; Re and Im act on real variables before complexification.
These separated Fubini formulas do not claim differentiated diagonal
Green traces at the inner wall. The limiting quadratic (1.7) equals
integral h(y)h(z)K_crit(y,z)dS_y dS_z, where

 K_crit(y,z)=K_* integral_I psi_0² j_0 g_0^{tt}
  G_0^(7/6)|gamma|^(-2/3)e(s,0)^(-2)M_0(s,y)M_0(s,z)ds.

For smooth h in Hcal, with grad and div the Euclidean operators, the exact
equations on the complete closed shell at each positive tau are

 div J=0,
 div(D_tau grad F_tau)+2iJ.grad F_tau=R_tau,
 div(D_tau grad B_tau)+2J.grad A_tau=Im R_tau.

F_tau vanishes on both complete original walls. If nu_Omega is the shell
outward normal, its complete boundary fluxes are

 D_tau partial_nuOmega F_tau=h|q|² on Gamma_-,
 D_tau partial_nuOmega F_tau=w_h bar r on Gamma_+.

Their imaginary parts vanish, while their real integrals sum to zero by
the accepted Green identity. Multiplication by psi²B_tau gives exactly
E_tau=L_tau+C_tau-P_tau. The same definitions with psi=1 give the global
formula E_tau=C_tau-P_tau. All interior zeros and all unanalysed wall
strata occur in these positive-tau equations. No classification of them
is claimed by the additional simple-divisor, |gamma|>0 local hypotheses.

On any compact noncritical patch of either original wall, let n denote
inward distance and a its nonzero inward derivative of U. Write
U=n a-(H_geom/2)n²a+O(n³), v_h=w+n z+O(n²). Then
S=n²alpha and Im(v_h bar U)=n²beta with alpha>=c>0 and smooth real
alpha,beta. The unregularized B=Im(v_h/U)=beta/alpha extends smoothly,
and B_tau=(1-tau²/(n²alpha+tau²))B satisfies, on a fixed such collar,

 ||B_tau-B||²_L²<=C tau,
 integral D_tau|grad(B_tau-B)|²<=C tau,
 ||Im R_tau||_L¹<=C tau, |J.grad A_tau|<=C n.

These constants may depend on the fixed smooth h and patch. They are
not uniform as a tends to zero and do not remove any other stratum.

For each constant real vector b and each real skew-symmetric matrix K
with Kd=0, the actual matched controls from fact ccec61f8b1a236b2 are

 (h_b,g_b)=(b.nu_-,b.nu_+), v_b=ik(d.b)U-b.grad U,
 (h_K,g_K)=((KX).nu_-,(KX).nu_+), v_K=-(KX).grad U.

They have c_h=e t g and hence c_0=0 on this whole divisor chart. Their
bounded local imaginary energy assertion in (1.10) retains the actual
normal trace: at t=n=0, z_h/(e r_0)=-X_T.grad_Gamma t for X=b or KX,
where X_T is its tangential component at the wall. This is real and may
be nonzero for a suitable translation.

For smooth h in Hcal, the globally smooth vector field

 W_h=Im(bar U grad v_h-v_h grad bar U)

satisfies div W_h=0 and W_h=0 on both walls. Off {U=0} it equals
S grad Im(v_h/U)+2Re(v_h/U)J. Its curl is
2Im(grad bar U cross grad v_h); no zero-curl assumption is made.
For translations W_(h_b)=-(b.grad)J. These identities do not remove the
signed current from (1.10).

The inherited full transpose remains, for any complex outer distribution
lambda with Z_lambda(z)=<bar lambda(X),G_out(z,X)>,

 B_match^*lambda=(-Re(q partial_nu- Z_lambda), Re(r bar lambda)),
 B_match(h,g)=w_h+rg.

The point test <bar lambda_s,f>=f(x(s,0))/r_0(s,0) has outer component
zero and inner component -M_0(s,.). The phase equation instead
annihilates N_0. Both transpose conditions and the distinction between
Hcal_0 and Hcal are retained. The additional real source condition
M_0(s,.) perpendicular to Hcal_0 for the entire s interval is not proved.
Every other factor, multiplicity and singular stratum keeps the full
primitive-divisor endpoint of fact 9777c4cd61c4e2fd. The leading exact
identity here is Q_psi(h)=Q_psi(h), not a vanishing assertion.

Finally, independently of the extra LOCAL divisor assumptions, there
is the following necessary original-pair conclusion. For EVERY connected
component C of {X in Omega:U(X)!=0}, the closed phase one-form
alpha_ph=Im(dU/U) has a nonzero period: some closed piecewise smooth
curve ell in C satisfies integral_ell alpha_ph=2pi m for an integer
m!=0. In particular no such component admits one continuous real
argument of U. The proof uses a |U| cutoff with error bounded by
C integral_{epsilon<=|U|<=2epsilon}|grad U|² ->0; no smooth nodal
boundary, capacity, simple-connectedness or rank-two stratum is assumed.
A putative smooth global theta with J=S grad theta is also excluded by
the complete two-wall arctangent test with O(sigma³) wall error.
Constant phase on a nonempty component would propagate in the connected
actual exterior G_- and contradict U=exp(ikd.X)+O(|X|^-1) at infinity.

For ANY real h in L²(Gamma_-), without Ah=0, on every fixed closed
piecewise smooth loop ell contained in {U!=0}, the pointwise field
differential is

 beta_h=Im[(U dv_h-v_h dU)/U²]=d Im(v_h/U)
       =-integral_Gamma- h(y)d_X Im[q(y)P(X,y)/U(X)]dS_y,
 integral_ell beta_h=0.

Every kernel period in the last display is separately zero. Hence this
fixed-loop linearization imposes no additional real divisor moment.
No assertion that U+epsilon v_h stays double-Dirichlet, that nodal
components stay fixed, or that a matching derivative integrates to an
equal-data path is made. The result is a local source/current theorem
with a separate global necessary-condition and limitation audit; it
does not exclude an isolated original matching pair or prove general
N/X/CB/SC uniqueness.
