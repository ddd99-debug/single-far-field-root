# Actual critical imaginary source energy, signed current, and component phase necessity

Fix k>0 and d in S² before choosing the original strictly nested CB pair
D_- compactly contained in D_+. Each material, complete smooth embedded
one-sided boundary Gamma_±, and own exterior G_± is connected. Suppose
the outgoing sound-soft total fields for p(x)=exp(ik d.x), coefficient one,
have equal complete complex FF4 far fields. Let U=U_- and
Omega=D_+ minus closure(D_-). The accepted facts give LU=0,
L=Delta+k², on G_-, and U=0 on BOTH complete original walls.

The normals nu_± point out of their respective materials. Put
q=partial_nu- U, r=partial_nu+ U. Let G_out be the actual outgoing
inner-exterior Dirichlet Green function, L_x G_out(x,y)=-delta_y,
and P(x,y)=partial_nu_y G_out(x,y) for y in the complete Gamma_-.
For real h in L²(Gamma_-) set, away from that wall,

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=v_h|Gamma+, A h=Im(bar r w_h),
 Hcal=ker A, Hcal_0=closure_L²(Hcal intersect C-infinity_R).       (1.1)

For smooth h, v_h is the actual outgoing shape derivative with complete
inner trace -hq. We never identify Hcal_0 with Hcal. A general L² h
is used only in separated collars, where (1.1) is smooth and analytic.

Use an analytic chart x=x(s,t) of the ACTUAL outer wall. The inward
Fermi coordinates are

 X(s,t,n)=x(s,t)-n nu_+(x(s,t)), 0<=n<n_0.

Write the Euclidean metric as dn²+g_ab(s,t,n)dy^a dy^b, y=(s,t);
g^{ab} is its inverse and j=sqrt(det g_ab). Put
H_geom=partial_n log j. Subscript 0 on a geometric coefficient below
means its value at (s,0,0). The actual inward wall derivative is
a=partial_n U|n=0=-r. Assume on a neighborhood of a compact rectangle

 a(s,t)=e(s,t)t r_0(s,t),                                  (1.2)

where e is real analytic and nowhere zero and r_0 is complex valued,
real analytic and nowhere zero. This is a SIMPLE REGULAR DIVISOR
hypothesis on the actual field, not a description of every zero.
Let b_0=e r_0 and define, using the actual wall metric,

 gamma(s)=-(1/3) Im[(grad_Gamma b_0/b_0).grad_Gamma t]_(t=0)
         =-(1/3)(grad_Gamma arg r_0.grad_Gamma t)_(t=0).   (1.3)

The expression is independent of a local choice of argument. Work on
a fixed compact s interval I where |gamma|>=gamma_*>0. This is an
additional LOCAL assumption, not supplied by CB or by simple division.

Let psi(s,t,n) be a fixed real smooth cutoff with compact tangential
support in this rectangle, zero near n=n_0, and possibly nonzero at
the original wall. Extend it by zero off this outer collar. All patches
may be decreased once depending on the fixed field and geometry,
independently of h and of the regulator. Put psi_0(s)=psi(s,0,0).

For every h in Hcal, phase compatibility makes
w_h=r_0 c_h with c_h real analytic. Define the ACTUAL real moment

 c_0(s)=c_h(s,0)=-integral_Gamma- h(y)M_0(s,y)dS_y,
 M_0(s,y)=Re[q(y)P(x(s,0),y)/r_0(s,0)].                    (1.4)

The same full phase equation annihilates the imaginary kernel
N_0(s,y)=Im[qP/r_0](s,0,y); it does not annihilate M_0.

On the complete shell put S=|U|², J=Im(bar U grad U), and for tau>0,

 D_tau=S+tau²,
 F_tau=v_h bar U/D_tau=A_tau+iB_tau,
 R_tau=2tau²[grad bar U.grad(v_h/D_tau)-k²F_tau].          (1.5)

The localized imaginary energy, signed current, forcing pairing and
cutoff term are

 E_tau=integral psi² D_tau |grad B_tau|²,
 C_tau=2integral psi² B_tau J.grad A_tau,
 P_tau=integral psi² B_tau Im R_tau,
 L_tau=-2integral psi D_tau B_tau grad B_tau.grad psi.    (1.6)

Integrals in (1.6) use the actual volume and metric. Define

 G_0(s)=|e(s,0)r_0(s,0)|²,  C_0(s)=c_0(s)/e(s,0),
 K_*=(pi/2) integral_0^infinity u^7/(1+u^6)^(3/2)du
    =(pi/12) Beta(4/3,1/6),

 Q_psi(h)=K_* integral_I psi_0² j_0 g_0^{tt}
               G_0^(7/6) |gamma|^(-2/3) C_0² ds.        (1.7)

Here Beta(a,b) is defined by
integral_0^infinity z^(a-1)/(1+z)^(a+b)dz; no special-function theorem
is needed. The integral in K_* is finite and strictly positive.

The following proposition holds, with constants
depending on the fixed patch, cutoffs, field and geometry only.

* There is an exact analytic transverse factorization
  U=n b(s,t,n)(t-zeta(s,n)), with b nonzero,
  Re zeta=mu(s)n²+O(n³), Im zeta=-gamma(s)n²+O(n³), and

  mu=(Delta_Gamma t)/6+
                (grad_Gamma log|e r_0|.grad_Gamma t)/3 at t=0.       (1.8)

  All derivatives of the remainders used below are uniform on I.
  In particular U has no real zero for 0<n<n_0 in this patch.

* For B=Im(v_h/U), which is defined for n>0 in this patch, let

  E(n)=integral_I integral psi² j S
       [(partial_n B)²+g^{ss}(partial_s B)²
         +2g^{st}(partial_s B)(partial_t B)
         +g^{tt}(partial_t B)²]dt ds.

  Then, uniformly on the L² unit ball of Hcal,

  n² E(n) =
    integral_I [pi psi_0² j_0 g_0^{tt}|r_0(s,0)|²/(2|gamma|)]
                                                  c_0(s)²ds + O(n). (1.9)

* Uniformly on that same source ball, as tau decreases to zero,

  E_tau=tau^(-1/3) Q_psi(h)+O(tau^(-1/6))||h||²,
  C_tau=tau^(-1/3) Q_psi(h)+O(1+|log tau|)||h||²,
  L_tau=O(tau^(-1/6))||h||²,
  P_tau=O(tau^(-1/6))||h||².                              (1.10)

  These are SIGNED estimates for C_tau, L_tau and P_tau. In particular
  tau^(1/3)P_tau tends uniformly to zero; no assertion about the
  corresponding absolute forcing integral is inserted.

* If c_0 vanishes throughout a fixed neighborhood of the tangential
  support, E_tau<=C||h||² uniformly, and the local unregularized energy
  integral_0^{n_0}E(n)dn is finite. If Q_psi(h)>0, E_tau instead diverges
  with the positive coefficient in (1.10), and (1.9) gives infinite
  unregularized local energy. Every matched translation and axial
  rotation has c_0=0 on this SAME geometry and passes the boundedness
  test, with its actual normal trace retained.

* For smooth h in Hcal the exact full-shell identity is
  E_tau=L_tau+C_tau-P_tau, and E_tau=C_tau-P_tau for psi=1.
  The localized collar identity extends to all L² h in Hcal. The leading real
  source quadratic in (1.7) therefore occurs on BOTH sides. The
  calculation does not prove c_0=0 on Hcal_0, does not produce an
  actual nonzero c_0 there, and does not establish automatic lifting.

The first two bullets do not import a zero-free hypothesis into the
whole shell. The finite-tau identity covers all other wall regions,
interior zeros, multiple divisors, gamma=0 and singular strata.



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
