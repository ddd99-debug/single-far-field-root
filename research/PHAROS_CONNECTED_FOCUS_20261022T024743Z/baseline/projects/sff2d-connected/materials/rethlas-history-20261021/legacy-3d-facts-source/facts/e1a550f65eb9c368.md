---
fact_id: e1a550f65eb9c368
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2, 9777c4cd61c4e2fd, 0432438feecbf0d8]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Proof of the complete critical source/current proposition

This submission includes the ENTIRE N13 local source/current derivation and its separate original-pair consumer proof. Facts ccec61f8b1a236b2, 9777c4cd61c4e2fd and 0432438feecbf0d8 are used only in their stated control, analytic-source and regular-divisor scopes. No round12 gauge result is an accepted premise; all required algebra is reproduced here. MAIN23/24 supplied the proposed local mechanism, and the component-period argument is credited to root finding 639c83813e0f3042. N13, MAIN27 and the root1252 fixed-loop calculation overlap and are counted once. These exposed author materials are not used as correctness premises; their carrying proofs follow in full. No new external theorem is invoked.

## 1. Objects, hypotheses and the precise result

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

The proposition is the following, with constants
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

## 2. Exact root displacement, with its real part and units

In these Fermi coordinates the field equation is

 U_nn+H_geom U_n+Delta_(Gamma_n)U+k²U=0.                   (2.1)

At n=0, U=0, U_n=a, and all tangential derivatives of U vanish.
Consequently

 U_nn|0=-H_geom a,
 U_nnn|0=(H_geom²-partial_n H_geom-k²)a-Delta_Gamma a.    (2.2)

In the second equation differentiate (2.1) once; the derivative of
Delta_(Gamma_n) acting on the zero boundary function contributes zero.
Thus the analytic function f=U/n has expansion

 f=a-(H_geom|0/2)n a
     +(n²/6)[(H_geom²-partial_n H_geom-k²)|0 a
                                      -Delta_Gamma a]+O(n³).       (2.3)

At (t,n)=(0,0), f=0 and f_t=b_0(s,0)!=0.
Here is a limited construction of the analytic root, without a
geometric realization assumption. Complexify the actual analytic
chart. On a fixed small t disc |t|<=delta and small complex n,
uniformly in a complex neighborhood of each s subinterval, choose
|1-f_t/b_0(s,0)|<=1/2 and |f(s,0,n)/b_0(s,0)|<=delta/2.
The map t -> t-f(s,t,n)/b_0(s,0) then maps that disc to itself
and is a contraction. Iteration from t=0 converges uniformly on
smaller parameter domains, so its limit zeta(s,n) is analytic.
The fixed-point estimate also gives
|zeta|<=2|f(s,0,n)/b_0(s,0)|<=C|n|².
Uniqueness glues these roots on overlapping s neighborhoods;
compactness of I supplies fixed choices.

The divided difference

 b(s,t,n)=integral_0^1
        f_t(s,zeta(s,n)+u(t-zeta(s,n)),n)du              (2.4)

is analytic, nonzero on a smaller domain, and satisfies
f=b(t-zeta). We have zeta(s,0)=zeta_n(s,0)=0.
Substituting t=zeta=O(n²) in (2.3) gives

 zeta(s,n)= [Delta_Gamma a/(6b_0)]_(t=0)n²+O(n³).
                                                                  (2.5)

Since a=t b_0,

 Delta_Gamma a|t=0=b_0 Delta_Gamma t+2grad_Gamma b_0.grad_Gamma t.

This proves (1.8), including the SIGN of Im zeta. Put

 x(s,n)=Re zeta(s,n), eta(s,n)=-Im zeta(s,n), T=t-x(s,n).
                                                                  (2.6)

Then eta=gamma n²+O(n³), x=mu n²+O(n³),
|eta| is between positive fixed multiples of n², and

 x_n,eta_n=O(n), x_s,eta_s=O(n²).                         (2.7)

The exact factor is U=n b(T+i eta). The real translation x has not
been erased: T_n=-x_n and T_s=-x_s remain in every derivative below.

At n=0, (2.4) or division of (2.3) by t gives, identically in t,

 b(s,t,0)=b_0(s,t), b_n(s,t,0)=-(H_geom(s,t,0)/2)b_0(s,t). (2.8)

In particular the normal derivative of arg b is zero at the wall.
All curvature terms enter this assertion before later error bounds.
No claim that b itself is real or constant is made.

## 3. The full actual source in the factor coordinates

For h in Hcal, phase compatibility at t!=0 in (1.2) gives
Im(w_h/r_0)=0; continuity and analyticity extend this through t=0.
Thus v_h/b is real at n=0. There are exact real analytic functions
C=C_h and H=H_h such that

 v_h/b=C+i n H,
 C(s,t,0)=c_h(s,t)/e(s,t).                               (3.1)

Division by n in the imaginary part is justified by its zero wall
value; explicitly it is the integral of its normal derivative along
the normal segment. In the following formula z_h is the actual
INWARD normal trace, not an independently prescribed datum:

 z_h(s,t)=partial_n v_h|0
       =-integral_Gamma- h(y)q(y)partial_n P(X(s,t,0),y)dS_y,
 H(s,t,0)=Im[z_h/(e r_0)],
 C_n(s,t,0)=Re[z_h/(e r_0)]
                 +(H_geom/2)c_h/e.                     (3.2)

These equalities use (2.8). Every normal-vector and reciprocal-unit
derivative belongs inside the differentiated kernel.

For every fixed integer m, the C^m norms of C,H on a smaller fixed
collar are at most C_m||h||. Indeed the separated kernel in (1.1)
and each required derivative are bounded on the compact product
with the COMPLETE inner wall; Cauchy--Schwarz gives uniform source
bounds. Divide by the fixed nonzero b and use the integral normal
division just described. The analytic extensions are also fixed by
9777c4cd61c4e2fd; no h-dependent analytic neighborhood is needed.

In particular the coefficients in

 C(s,t,n)=C_0(s)+n C_1(s,t,n)+T C_2(s,t,n)                (3.3)

have uniformly bounded derivatives, linear in ||h||.
To obtain (3.3), first subtract C(s,x(s,n),n), divide that difference
by T using the integral tangential derivative, and then divide
C(s,x(s,n),n)-C_0(s) by n. The latter vanishes at n=0 since x=O(n²).
It retains both the actual normal trace and the real center shift.

Let G=|b|² and, for n>0,

 epsilon²=tau²/(G n²), Q=T²+eta²+epsilon².

The exact source quotient formulas are

 D_tau=G n² Q,
 B_tau=(H T-C eta/n)/Q,
 A_tau=(C T/n+H eta)/Q.                                 (3.4)

For tau=0 these describe B and the real quotient on the patch.
In particular the possibly singular normal source H has not been
dropped by replacing v_h with its wall value.

Here are complete quadratic source kernels for the finite-tau quantities.
For x in a compact fluid subset or this outer collar, put

 k_B(x,y)=Im[q(y)P(x,y)bar U(x)]/D_tau(x),
 k_A(x,y)=Re[q(y)P(x,y)bar U(x)]/D_tau(x),
 k_R(x,y)=2tau² q(y)
    [grad bar U(x).grad_x(P(x,y)/D_tau(x))
                                  -k²P(x,y)bar U(x)/D_tau(x)].     (3.5)

Then B_tau=-integral h k_B, A_tau=-integral h k_A,
R_tau=-integral h k_R, and

 E_tau=integral_Gamma- integral_Gamma- h(y)h(z)
          integral psi² D_tau grad k_B(x,y).grad k_B(x,z)dV dS_y dS_z,

 C_tau=2integral_Gamma- integral_Gamma- h(y)h(z)
          integral psi² k_B(x,y)J.grad k_A(x,z)dV dS_y dS_z,

 P_tau=integral_Gamma- integral_Gamma- h(y)h(z)
          integral psi² k_B(x,y)Im k_R(x,z)dV dS_y dS_z.             (3.6)

Symmetrization in y,z, if desired, leaves these real quadratic forms
unchanged. Re and Im act on real variables before complexification.
No complex q is moved through them. All gradients in (3.5)--(3.6)
use the actual metric. Fubini here is legitimate by separation.
At the inner wall the global identities below use the actual smooth
solution traces, not an unlicensed differentiated diagonal integral.

## 4. Exact global imaginary identity and the other wall regions

For smooth real h in Hcal, all fields in (1.5) are smooth on the
CLOSED ORIGINAL shell for every tau>0. Direct differentiation gives

 div(D_tau grad F_tau)+2iJ.grad F_tau=R_tau, div J=0.     (4.1)

For a check without dividing by U, use
D_tau grad F_tau=grad(v_h bar U)-F_tau grad S,
-grad S+2iJ=-2U grad bar U, and LU=Lv_h=0.
After applying divergence, the remaining expression is
2grad bar U.grad(v_h-UF_tau)-2k²tau²F_tau.
Since v_h-UF_tau=tau²v_h/D_tau, it equals (1.5).

Taking the imaginary part yields

 div(D_tau grad B_tau)+2J.grad A_tau=Im R_tau.           (4.2)

Multiply by psi² B_tau and integrate. On BOTH complete walls U=0,
hence F_tau=B_tau=0. Thus the boundary term with B_tau is exactly
zero at positive tau. This is not an assumption about a limiting
quotient trace. The result is

 E_tau=L_tau+C_tau-P_tau.                               (4.3)

For psi=1 it is the exact global identity on every zero stratum.
The unweighted complex flux is not in general zero pointwise:

 D_tau partial_nuOmega F_tau=h|q|² on Gamma_-,
 D_tau partial_nuOmega F_tau=w_h bar r on Gamma_+.        (4.4)

Their imaginary parts vanish for actual h in Hcal; their complete
real integrals cancel by the accepted Green pairing. The vanishing
of the boundary term in (4.3) already follows from F_tau=0, so no
extra Neumann condition was substituted.

For comparison, MAIN23's noncritical-wall improvement can be checked
on either actual wall. Let n now denote the local inward distance and
a the corresponding nonzero inward derivative on a fixed compact patch.
The Taylor equations give

 U=n a-(H_geom/2)n²a+O(n³), v_h=w+n z+O(n²).

On the inner wall w=-hq and a=q; on the outer wall a=-r and
Im(w bar r)=0. Thus Im(w bar a)=0 at BOTH walls, and

 S=n² alpha, Im(v_h bar U)=n² beta, alpha>=c>0.            (4.5)

B=beta/alpha is smooth there and B_tau=(1-theta_tau)B, where
theta_tau=tau²/(n²alpha+tau²). Bounds for derivatives of this scalar
rational function give

 ||B_tau-B||²_L² <=C tau,
 integral D_tau|grad(B_tau-B)|²<=C tau.                 (4.6)

For example its largest normal term is bounded by
C integral_0^a tau^4 n²/(n²+tau²)^3 dn=C' tau.
The remaining coefficient and tangential terms are smaller or of this
order. The constants depend on the noncritical lower bound for |a|.

The same wall Taylor coefficients give J_tan=O(n²), J_n=O(n³).
The real quotient is A=A_-1/n+A_0 with smooth real coefficients.
The exact local residual can therefore be written

 Im R_tau=tau² div(B grad S/D_tau)
                       -2J.grad(theta_tau A).           (4.7)

Differentiating the displayed rational functions bounds its magnitude
by C tau²/(n²+tau²), hence its L¹ norm is O(tau). Also
|J.grad A_tau|<=C n. These estimates justify the finite noncritical
weighted imaginary limit and retain its signed current.

They are NOT uniform as a approaches zero. The critical analysis below
is precisely what is needed at (1.2); it is not an exhaustion over all
remaining zeros. The global finite-tau equation (4.3) continues to include
gamma=0, higher multiplicity, singular outer strata, critical inner
points and every interior zero without any classification or deletion.

## 5. Uniform rational estimates through the critical layer

We give estimates before passing to any scaled limit. All t integrals
are on one FIXED finite interval, including the support of psi.
Its endpoints stay a fixed distance from T=0 after decreasing n_0.
Coefficients and their finitely many derivatives below are bounded by
a fixed constant, times M=||h|| when source dependent.

Freeze only G_0=|b_0(s,0)|², and retain the exact x and eta:

 epsilon_0²=tau²/(G_0 n²),
 ell²=eta²+epsilon_0²,
 Q_0=T²+ell²,
 B^0=-C_0 eta/(nQ_0), A^0=C_0 T/(nQ_0),
 D^0=G_0 n²Q_0.                                       (5.1)

The regulator scale epsilon_0² is distinct from the analytic unit e in (1.2).
One has

 ell comparable to n²+tau/n, Q comparable to Q_0,
 |G-G_0|<=C(n+|T|), Q-Q_0=epsilon_0²(n l_1+T l_2),           (5.2)

with bounded smooth l_1,l_2. The second identity follows by decomposing
G_0/G-1 at (t,n)=(0,0), exactly as in (3.3).

The rational integrations needed below follow from T=ell u. For example,

 integral_R Q_0^(-1)dT=pi/ell,
 integral_R T² Q_0^(-3)dT=pi/(8ell³),
 integral_R Q_0^(-3)dT=3pi/(8ell^5),
 integral_R T² Q_0^(-2)dT=pi/(2ell),
 integral_R |T| Q_0^(-2)dT=ell^(-2).                    (5.3)

The first formula is the arctangent integral. The next three follow
by T=ell tan u and integration of powers of sine and cosine on
(-pi/2,pi/2). More generally, when 2p>2m+1,

 integral_R T^(2m)/(T²+ell²)^p dT=C_(m,p)ell^(2m+1-2p). (5.4)

If ell is large compared with the fixed t interval, ALSO use the
finite-interval bound C ell^(-2p) for integrals with bounded
numerators. In particular

 integral_finite T² Q_0^(-3)dT
           <=C min(ell^(-3),ell^(-6)).                  (5.5)

This finite-interval bound is essential near n=0 with tau fixed.

We first prove

 integral_finite D_tau |partial_t(B_tau-B^0)|²dt <=C M²,
 integral_0^{n_0} integral_finite D_tau
             [(partial_n B_tau)²+(partial_s B_tau)²+B_tau²]dt dn
                                                    <=C M².       (5.6)

For the first bound, (3.3) expresses the numerator of B_tau-B^0
as bounded-coefficient copies of T/Q and eta/Q, together with

 C_0 (eta/n) epsilon_0²(n l_1+T l_2)/(Q Q_0).                 (5.7)

Signs do not affect this estimate. Differentiate these actual rational
expressions. Since Q_t=2T+O(epsilon_0²) and epsilon_0²<=ell², the terms from
T/Q and eta/Q have weighted squared integral at most
C M²(n²/ell+n²). For clarity, the possible denominator-derivative
term from T/Q has integral
C M² n² epsilon_0^4 integral_finite T²/Q_0³.
By (5.5) it is bounded by
C M²n² min(ell,ell^(-2))<=C M²n²/ell.
The other terms use (5.3)--(5.4) directly.

Split (5.7) into its n l_1 and T l_2 terms before differentiating.
Their weighted squared integrals are bounded, respectively, by
C M²n²eta²/ell³ plus C M²n²eta²/ell, and by
C M²eta²/ell, together with smaller finite-interval terms.
These are bounded by C M²(n²/ell+n²), since |eta|<=C n²,
|eta|<=ell and n_0 is fixed small. When ell>=1, (5.5) and its
p=5 versions bound the coefficient-derivative terms with T factors;
they are no larger. Finally n²/ell<=C by (2.7).
This proves the transverse error bound without discarding unit
or regulator derivatives.

For the other derivatives, put N=H T-C eta/n, so B_tau=N/Q.
The actual derivative estimates following from (2.7),(3.1) are

 |N|<=CM(|T|+n), |N_n|<=CM,
 |Q_n|<=C(n|T|+n³+epsilon_0²/n).

The inequalities n²|T|<=C Q_0 and n^4<=C Q_0 reduce their quotient
rule to

 |partial_n B_tau|<=CM[Q_0^(-1)
                           +epsilon_0²|T|/(nQ_0²)].          (5.8)

Consequently the normal energy at fixed n is bounded by

 CM²[n²/ell+
              min(ell,ell^(-2))].                      (5.9)

The second term comes from (5.5), not from an infinite-line
estimate at arbitrary n. For n<=tau, ell>=c tau/n and that term
is at most C n²/tau². Its integral is O(tau).
For n>=tau it is at most C ell<=C(n²+tau/n), whose integral is
bounded by C(1+tau|log tau|). This proves the normal bound in (5.6).

For s derivatives, Q_s=O(n²|T|+n^4+epsilon_0²)=O(Q_0),
N_s=O(M(|T|+n)). It follows that

 integral_finite D_tau[(partial_s B_tau)²+B_tau²]dt
       <=CM²(n²+n^4/ell)<=CM² n².                      (5.10)

This completes (5.6). For tau=0 all these estimates hold at fixed n;
in particular the normal slice bound is C M², not an assumed
finite-energy consequence of smooth v_h.

Every estimate is uniform in s on the fixed compact interval.
All constants come from the actual separated source bounds in Section3.
They therefore apply uniformly to the L² source ball in Hcal.

## 6. Energy limit, its constant, and all tails and cross terms

The exact model derivative and its whole-line weighted integral are

 partial_t B^0=2C_0 eta T/(nQ_0²),

 integral_R D^0(partial_t B^0)²dT
                 =pi G_0 C_0² eta²/(2ell³).             (6.1)

For tau=0, eta=gamma n²+O(n³). Thus (6.1) equals
pi G_0 C_0²/(2|gamma|n²)+O(M²/n).
The transverse error in (5.6) has norm O(M), while the model's
weighted norm is O(M/n), so their cross term is O(M²/n).
The normal and s terms have the bounds just proved. The g^{st}
term is controlled by the product of the transverse and s norms;
the Fermi metric has no mixed normal term.

Replacing psi² j g^{tt} G by its value at (s,0,0) costs an
O(n+|T|) factor. At tau=0 its contribution to (6.1) is O(M²/n):
the n part is n times the main slice bound; the |T| part uses
integral_R |T|³/Q_0³=C/ell². The fixed interval endpoints are away
from the center, so extending just this model integral to R adds
O(M²n^4). Together these bounds prove (1.9), with every metric
and mixed term accounted for.

For positive tau, the model total energy is O(M²tau^(-1/3)).
Here and below an additional bounded term can be absorbed.
The source-error norm in (5.6) is O(M), so the total cross term
is O(M²tau^(-1/6)). The normal and s energies are bounded, and
the metric's s,t mixed term has the same O(M²tau^(-1/6)) bound.

The metric, cutoff and G replacement errors have integrals bounded by

 CM² integral_0^{n_0}
           [n eta²/ell³+eta²/ell²]dn
          <=CM²(1+|log tau|).                           (6.2)

For the first term split at n=tau^(1/3). Below that point its
bound is C n^8/tau³, with bounded integral. Above it the bound
is C/n. The second term is bounded. Thus a frozen metric was
not presumed exact.

The t tails beyond the fixed interval are O(M²) after n integration,
since there eta² T²/Q_0³<=C n^4/T^4. Retaining eta rather than
gamma n² changes the whole-line model by at most (6.2):
for f(z)=z²/(z²+epsilon_0²)^(3/2),

 |d log f/d log|z||=|2-3z²/(z²+epsilon_0²)|<=2,

and eta/(gamma n²)=1+O(n). This also explains why the actual
real shift x and the higher imaginary coefficient do not change
the leading constant while remaining present in all errors.

It remains to integrate the leading n profile. By (6.1) it is

 (pi/2)G_0 C_0² gamma²
             n^7/(gamma² n^6+tau²/G_0)^(3/2).           (6.3)

Set l=(tau/(sqrt(G_0)|gamma|))^(1/3), n=l u. Its integral on
0<n<n_0 is

 tau^(-1/3)(pi/2)G_0^(7/6)C_0²|gamma|^(-2/3)
           integral_0^{n_0/l} u^7/(1+u^6)^(3/2)du.      (6.4)

The small-u integrand is O(u^7), and the large-u integrand is O(u^-2).
The omitted upper tail in (6.4), after its prefactor, is O(M²).
With z=u^6 the limiting integral is
(1/6)Beta(4/3,1/6). This proves the first equation of (1.10),
because 1+|log tau| is bounded by C tau^(-1/6) for 0<tau<=1/2.

This proof handles the two scaled variables simultaneously:
n is of size tau^(1/3) and t-x(s,n) of size tau^(2/3).
It also handles n much smaller, n much larger and transverse tails.
It does not assume that a formal profile is valid on the entire collar.

If C_0=0, B^0=0 and (5.6) gives the uniform positive-tau bound directly;
the tau=0 slice bounds give finite local unregularized energy.
If Q_psi(h)>0, (1.10) and (1.9) give the two stated divergences.
These implications concern the actual moment (1.4), not freely
chosen outer data.

## 7. The complete signed current at the same scale

We estimate the actual current independently of the energy identity.
This avoids obtaining its leading coefficient by an assumption about
the regulator forcing.

Let vartheta_j=Im(b_j/b), j=s,t,n. Formula (2.8) gives
vartheta_n=O(n); vartheta_s,vartheta_t are bounded.
For the EXACT U=n b(T+i eta), its covariant current components are

 J_t=-n²G eta+S vartheta_t,
 J_s=n²G(T eta_s+eta x_s)+S vartheta_s,
 J_n=n²G(T eta_n+eta x_n)+S vartheta_n.                  (7.1)

These formulas retain the real shift, every phase derivative of the
unit and the actual normal current. The dot product is

 J.grad A_tau =
  g^{tt}J_t(A_tau)_t+g^{st}[J_t(A_tau)_s+J_s(A_tau)_t]
          +g^{ss}J_s(A_tau)_s+J_n(A_tau)_n.             (7.2)

The model uses only the first root term in J_t, and its derivative
is exact:

 (A^0)_t=C_0(ell²-T²)/(nQ_0²),

 2B^0(-G_0n²eta)(A^0)_t
           =2G_0C_0²eta²(ell²-T²)/Q_0³.                (7.3)

Its whole-line t integral is

 2G_0C_0²eta²[
       ell² 3pi/(8ell^5)-pi/(8ell³)]
          =pi G_0 C_0²eta²/(2ell³).                   (7.4)

It is EXACTLY (6.1), for every n and tau in the model, including
the regulator contribution in ell².

Here are bounds for everything omitted from (7.3). From (3.3),(5.2)
and their derivatives,

 |B_tau-B^0|<=CM(|T|+n²)/Q_0,
 |(A_tau-A^0)_t|
    <=CM[Q_0^(-1)+T²/(nQ_0)+|T|ell²/(nQ_0²)],
 |(A_tau)_t|<=CM/(nQ_0),
 |(A_tau)_s|<=CM(|T|+n²)/(nQ_0),
 |(A_tau)_n|<=CM[|T|/(n²Q_0)+Q_0^(-1)].               (7.5)

For example, differentiating T²/(nQ) gives
2T(T²+eta²+epsilon²)-T²Q_t over nQ²;
its leading numerator is 2T(eta²+epsilon²).
The derivative of G inside epsilon² gives the displayed
T²/(nQ_0) term. Thus the real 1/n quotient has not been suppressed.
The G-G_0 correction has factors epsilon_0²(n l_1+T l_2)/(Q Q_0);
differentiation gives the same bounds in (7.5).
The normal bound uses Q_n from Section5, including epsilon_0²/n.

For the root transverse current, replacing B_tau by B^0 costs a
t integral bounded by

 CM²[n³/ell²+n^5/ell³].                                (7.6)

Replacing its A derivative costs, in addition to terms of these
orders, bounded integrals of

 CM²[n^4/ell²+n^4/ell+
             n³ log(1+C/ell)+n³/ell].                  (7.7)

To check (7.6), multiply the first and third bounds in (7.5) by
n²|eta|, and use the |T|/Q_0² and 1/Q_0² integrals.
For (7.7), the three derivative terms in the second bound give,
respectively, integrals of n^4(n+|T|)/Q_0²,
n³(n+|T|)T²/Q_0², and
n³(n+|T|)|T|ell²/Q_0³. Formulas (5.3)--(5.5) give (7.6)--(7.7).
In particular the two possibly logarithmic terms n³/ell² and
n^5/ell³ have bounded integral below tau^(1/3), and at most C/n
above it. Their total is O(1+|log tau|).

Freezing G, j, psi and g^{tt} in (7.3) has the same O(n+|T|)
cost as (6.2), also for the absolute value of (7.3).
Its integrated error is O(M²(1+|log tau|)).

For completeness the other components of (7.1)--(7.2) are uniformly
integrable. The following estimates make their scale explicit.
In the unit-phase tangential term use
S<=Cn²Q_0, |B_tau|<=CM(n+|T|)/Q_0 and |(A_tau)_t|<=CM/(nQ_0).
Its t integral is bounded by

 CM²[n²/ell+n log(1+C/ell)].                            (7.8)

For the root s component, eta_s,x_s=O(n²), so
|J_s-S vartheta_s|<=C n^4(|T|+n²).
The mixed metric terms use
(|T|+n²)²<=C Q_0 and (7.5); their t integrals are bounded
by a constant plus Cn log(1+C/ell).
The g^{ss} term is smaller with the same bound.

Finally the root normal component obeys
|J_n-S vartheta_n|<=C n³(|T|+n²).
Multiplication by the last bound of (7.5) and by B_tau yields
integrals of

 CM² (n+|T|)[n|T|(|T|+n²)+n³(|T|+n²)]/Q_0².           (7.9)

The terms with the n in the first factor are bounded by
CM²(n²/ell+n^4/ell²+n^6/ell³)<=CM².
Those with |T| are bounded by CM² times
n log(1+C/ell)+n³/ell+n^5/ell², also integrable uniformly.
The unit normal term, with vartheta_n=O(n), is bounded by using
S<=Cn²Q_0 in the same product; it is no larger.
For these logarithms ell>=c n², so their n integrals are finite
uniformly in tau. This establishes the claimed bounds through
the fixed interval, including its tails.

Thus the complete actual current differs from the integral of
(7.3), with the frozen weight, by
O(M²(1+|log tau|)). Applying (6.3)--(6.4) to (7.4) proves the
second equation of (1.10), independently of R_tau.

The model even satisfies the EXACT transverse differential equation

 partial_t(D^0 partial_t B^0)
                 +2(-G_0n²eta)partial_t A^0=0.          (7.10)

Its energy minus current density is

 partial_t[-2G_0 C_0² eta² T/Q_0²].                     (7.11)

The whole-line integral of (7.11) is zero. This is the mechanism
behind the repeated source quadratic. Positivity of the energy
does not discard the signed current.

## 8. Regulator forcing, cutoffs and the unpaid source functional

From (5.10) the integral of D_tau B_tau² on the patch is bounded by
CM². Cauchy--Schwarz and the proved energy bound imply

 |L_tau|<=CM² tau^(-1/6).                               (8.1)

The EXACT forcing is (1.5), or its full source kernel (3.5).
We have already derived energy and current asymptotics independently.
Therefore their substitution in the exact identity (4.3) proves

 |P_tau|<=CM² tau^(-1/6), tau^(1/3)P_tau ->0             (8.2)

uniformly on the source ball. This proves the SIGNED forcing limit;
it does not infer it from v_h smoothness or replace R_tau by zero.
Equation (7.10) also checks directly why there is no leading
transverse imaginary forcing in the scaled model.
Actual normal traces, unit derivatives and metric derivatives are
all contained in the remainders and in the exact R_tau kernel.

The scaled complete identity now reads, on this critical patch,

 Q_psi(h)=0+Q_psi(h)-0.                                 (8.3)

Consequently this energy is a valid detector of a real remainder,
but the retained identity is not a producer of its vanishing.
The first exact unpaid source functional is

 h -> c_0(s)=-integral_Gamma- h(y)M_0(s,y)dS_y
                 on Hcal_0, for the ENTIRE s interval.  (8.4)

Equivalently the local positive quadratic (1.7) must vanish for
every such actual source. No finite-energy assumption on all smooth
phase-compatible controls has been proved. Such an assumption would
already pay the missing real moment and cannot be inserted into
the derivation. The same remains true of an o(tau^(-1/3)) estimate
for E_tau or for its leading current: either would imply (8.4),
whereas (1.10) gives only the exact proportionality to that moment.

Both source-transpose conditions remain in force. For a complex
outer distribution lambda, define the actual probe
Z_lambda(z)=<bar lambda(x),G_out(z,x)>.
The full transpose has the two components

 -Re(q partial_nu- Z_lambda), Re(r bar lambda).         (8.5)

For the point divisor test in (1.4), the outer component is zero
distributionally, while the inner component is -M_0
with the sign in (8.5). The outer phase equation gives
the imaginary quadrature N_0; no new joint transpose annihilator or
actual correlation making M_0 perpendicular to Hcal_0 has appeared.

The limiting quadratic itself has the complete real source kernel
Q_psi(h)=integral h(y)h(z)K_crit(y,z)dS_y dS_z, where

 K_crit(y,z)=K_* integral_I psi_0² j_0 g_0^{tt}
   G_0^(7/6)|gamma|^(-2/3)e(s,0)^(-2)M_0(s,y)M_0(s,z)ds.           (8.5a)

It is positive, but no estimate makes it zero on Hcal_0.

Nor does the smooth global conservation field add that condition.
Directly from the actual PDE,

 W_h=Im(bar U grad v_h-v_h grad bar U), div W_h=0,
 W_h=0 on both walls,
 W_h=S grad Im(v_h/U)+2Re(v_h/U)J on U!=0.               (8.6)

The polynomial definition holds at every zero. Its curl is
2Im(grad bar U cross grad v_h); it is not assumed zero.
Testing its divergence reorganizes the same phase/current identity.
For an actual translation b, direct differentiation gives
W_(h_b)=-(b.grad)J. No general small-current premise follows.

At arbitrary outer zero strata the endpoint remains the COMPLETE
primitive-divisor remainder criterion of accepted9777, retaining
every analytic factor, multiplicity and coefficient function.
Neither the present simple-layer calculation nor (8.4) replaces
that endpoint. The global formula (4.3) leaves all unanalysed
strata and both original wall regions present.

## 9. Checks using the actual matched rigid controls

Fact ccec61f8b1a236b2 provides, on the SAME original pair,

 h_b=b.nu_-, g_b=b.nu_+,
 v_b=i k(d.b)U-b.grad U,

 h_K=(Kx).nu_-, g_K=(Kx).nu_+,
 v_K=-(Kx).grad U, K^T=-K, Kd=0.                        (9.1)

Each has w=-r g=a g=e t r_0 g. Thus c_h=e t g and C_0=0
on the entire divisor chart. Sections5--6 prove their bounded local
imaginary energies. This is a different test from the raw full
quotient energy which diverged on actual translations in round12.

Their actual normal source is not discarded. Let X be b or Kx,
let X_n=X.normal_in=-g, and let X_T be its tangential part.
Let kappa_X=k(d.b) for translations and 0 for these rotations.
At n=0, differentiation of (9.1), using (2.2), gives

 z_h=i kappa_X a+H_geom X_n a-X_T.grad_Gamma a.           (9.2)

For rotations the additional differentiated X term is
a (K normal_in).normal_in=0 by skew symmetry.
At t=0, divide (9.2) by b_0=e r_0:

 z_h/b_0=-X_T.grad_Gamma t.                             (9.3)

It is real and can be nonzero for a suitable actual translation.
Thus H_h(s,0,0)=0 for these rigid controls, but C_n can be nonzero.
The normalized imaginary quotient can still develop an n^-2
critical profile from this real normal term. The estimates above
show that its weighted energy is integrable; they do not set
the normal term to zero.

These checks use no new geometry, free outer trace, extra incident
data or hypothetical family of nonliftable controls. They do not
refute automatic lifting, and they do not show that the rigid
controls span Hcal or Hcal_0.

## 10. Separate original-pair consumer: what is and is not paid

The source conclusion (8.4) is tangent information. Even a future
proof of it at every factor would not integrate an equal-data path
or exclude an isolated original matching pair.

There is a separate original-field phase necessity, proposed in
MAIN24 and checked here. At either COMPLETE original wall the
actual Taylor expansion gives

 J.normal_in=O(n³)                                      (10.1)

uniformly, including where its inward derivative a vanishes.
Indeed the n² coefficient in U is a real multiple of a; the first
possible imaginary normal product is at order n³.

Suppose a smooth real theta on the whole open shell obeyed
J=S grad theta. With a distance cutoff chi_sigma, zero within
sigma of either wall and one beyond 2sigma, the divergence test by
chi_sigma arctan theta gives

 integral chi_sigma S|grad theta|²/(1+theta²)
        =-integral arctan(theta) J.grad chi_sigma.       (10.2)

The right side is O(sigma³): bounded arctangent, the normal current
O(sigma³), gradient cutoff O(1/sigma), and collar volume O(sigma).
The two disjoint collars are both retained. Fatou's lemma makes
the nonnegative left integrand zero throughout the shell.
Thus J=0. On a nonempty open U!=0 patch a local argument is constant,
so one fixed real phase projection of U is zero there. Analytic
continuation in the CONNECTED ACTUAL G_- propagates it to that
whole exterior. Along sufficiently large points t_j d with
k t_j-theta_*=pi/2 modulo 2pi the prescribed incident plane gives
Im(exp(-i theta_*)U(t_j d))=1+O(1/t_j), a contradiction.

The newly exposed root note
OPERATOR_HEARTBEAT_1222_NODAL_COMPONENT_PERIOD.md strengthens this to
a nonzero period on EVERY connected component of {U!=0} in Omega.
That complete proof is included in Part II below, with its |U|-cutoff error and original-source scope. It is credited to that exposed advice and is not an independent reconstruction or a new source-annihilation estimate.

For example, if U had no zeros in the open shell and all periods of
Im(dU/U) were zero, path integration would give the prohibited theta.
A global factorization U=f V with smooth real f and nonvanishing V
would have the same implication if Im(dV/V) had zero periods.
Those are EXTRA premises. The local analytic primitive factors of
r supplied by accepted9777 do not produce a global real factor of U,
do not make the phase periods zero, and do not make the shell simply
connected. No claim about existence or absence of a rank-two nodal
stratum is drawn from these local divisions.

There is also a precise limit to linearizing the phase-period
necessity in the actual direction v_h. On every fixed loop where
U!=0, the field-direction differential of its phase one-form is

 delta[Im(dU/U)] = Im[(U dv_h-v_h dU)/U²]
                = d Im(v_h/U).                         (10.3)

The integral of (10.3) over that loop is zero for EVERY actual h,
before imposing outer phase compatibility or real divisibility.
This is a differential identity, not an asserted equal-data path.
It does not control creation or movement of nodal components.
Thus integer-period invariance on existing loops supplies no new
linear equation making the moment in (8.4) vanish.

This completes the local calculation. Part II supplies the complete componentwise global argument. General N/X/CB/SC remain unresolved.



# Part II. Complete original-pair component-period proof

## 1. Exact actual-field scope

Use the original strict nested equal-data pair from accepted
ccec61f8b1a236b2, with the fixed k>0, d and coefficient-one plane.
The actual total field U is smooth on the closure of the bounded
shell Omega, satisfies (Delta+k²)U=0 there, and vanishes on BOTH
complete original walls. It extends analytically through the outer
wall into the connected actual inner exterior G_-, with

 U(x)=exp(ik d.x)+O(1/|x|) at infinity.                   (1.1)

No additional physical illumination, Cauchy datum or free shell
eigenfunction is used. Put S=|U|² and J=Im(bar U grad U).
Direct differentiation gives div J=0.

The claim checked here is a NECESSARY condition for that hypothetical
actual pair:

For EVERY connected component C of {x in Omega: U(x)!=0}, there is
a closed piecewise smooth curve gamma contained in C with

 integral_gamma Im(dU/U)=2pi m, m a nonzero integer.      (1.2)

Thus no such component admits a single continuous real argument of U.
It is not a statement that every loop has nonzero winding, a
classification of nodal strata, or a proof of uniqueness.

## 2. Why a zero-period component supplies an admissible phase test

On C the smooth real one-form alpha=Im(dU/U) is closed: locally U
has a smooth argument and alpha is its differential. Suppose every
closed piecewise smooth curve in C had zero alpha period.
An open connected subset of Euclidean space is piecewise-smooth
path connected: the points reachable by finite polygonal paths
form a nonempty relatively open and relatively closed subset.
Fix a base point and integrate alpha along such paths. Zero
periods make the integral independent of path. Local primitives
show that the resulting function theta is smooth, and its
additive constant can be chosen so that

 U/|U|=exp(i theta), J=S grad theta on C.                (2.1)

Theta need not be bounded as zeros or either wall are approached.

Choose smooth chi on [0,infinity), zero on [0,1] and one on [4,infinity),
with 0<=chi<=1 and bounded derivative. For epsilon>0 define on the
WHOLE shell

 phi_epsilon=chi(S/epsilon²) arctan(theta) on C,
 phi_epsilon=0 off C.                                  (2.2)

This extension is admissible without a smooth boundary for C.
Every relative boundary point of C inside Omega has U=0: at a
nonzero point a sufficiently small ball is in {U!=0}, is connected,
and lies in exactly one component. Near any boundary point with
U=0 the cutoff in (2.2) is identically zero for fixed epsilon.
Furthermore U vanishes on the compact entire physical boundary,
so the cutoff is zero on a full neighborhood of BOTH original
walls. Its support is compact in Omega.

On its remaining support |U|>=epsilon,
|grad theta|=|J|/S<=|grad U|/epsilon. Arctan(theta) is bounded,
and its derivative is at most |grad theta|. Hence phi_epsilon
has finite H¹ norm, with no estimate on theta itself required.
It belongs to H_0¹(Omega) and can be used in the divergence test;
locally the zero extension is also smooth wherever it meets
the boundary of C. No capacity or nodal measure assumption
is involved in this admissibility argument.

## 3. Full zero-set and wall cutoff error

Testing the WHOLE-SHELL equation div J=0 by (2.2) gives

 integral_C chi(S/epsilon²) S|grad theta|²/(1+theta²)
   =-integral_C arctan(theta) J.grad[chi(S/epsilon²)].   (3.1)

The right integrand is supported in
A_epsilon={epsilon<=|U|<=2epsilon}. On this set,

 |J|<=|U||grad U|, |grad S|<=2|U||grad U|,
 |J.grad chi(S/epsilon²)|
     <=8||chi'||_infinity |grad U|².                    (3.2)

Thus the right side in absolute value is at most

 4pi||chi'||_infinity
                integral_(C intersect A_epsilon)|grad U|² ->0.    (3.3)

This limit uses dominated convergence on the bounded original
shell. The integrable dominating function is |grad U|², because
U is smooth up to both complete walls. For every fixed x, the
annulus indicator tends to zero; at U(x)=0 it is already zero
for every epsilon>0. In particular this proof does NOT need
the nodal set to have measure zero, finite capacity, a
stratification or a rank-two regular part.

The left side of (3.1) is nonnegative and its cutoff tends to
one at each point of C. Fatou's lemma gives

 integral_C S|grad theta|²/(1+theta²)=0.                 (3.4)

Since its integrand is continuous and S>0 on C, grad theta=0
on C. Its connectedness makes theta a constant theta_*.

## 4. The connected actual exterior and the unit plane

The real Helmholtz field Im(exp(-i theta_*)U) now vanishes on the
nonempty OPEN set C. The inherited interior analyticity on the
CONNECTED ACTUAL G_- makes it zero everywhere in G_-.
No equality in a disconnected hidden fluid component and no
simple-connectedness of the shell has been inserted.

For sufficiently large t_j>0 with
k t_j-theta_*=pi/2 modulo 2pi, the points t_j d belong to G_-:
the original inner obstacle is bounded. Equation (1.1) gives

 Im(exp(-i theta_*)U(t_j d))=1+O(1/t_j),

contradicting its identical vanishing. Hence a nonzero period
exists on each C.

Every closed-loop period of alpha is in 2pi Z. Subdivide the
loop into finitely many local-argument neighborhoods and add
the argument increments. Initial and final U/|U| agree, so
the total change is an integer multiple of 2pi. This proves
the full integer assertion in (1.2).

## 5. Comparison with MAIN24's two-wall test

The weaker MAIN24 premise was one smooth real theta on the entire
open shell such that J=S grad theta. It too is prohibited, and
its sharper wall error checks as stated.

At either complete wall use the inward coordinate n. Smooth
Dirichlet/Helmholtz data give
U=n a-(H_in/2)n²a+O(n³), uniformly even where a=0.
The n² coefficient is a REAL multiple of a, hence
J.normal_in=O(n³). Choose a distance cutoff chi_sigma which
vanishes within sigma of both walls and equals one beyond
2sigma. The test chi_sigma arctan(theta) has error bounded by

 C sigma³ * sigma^(-1) * sigma=C sigma³

after integrating each collar. The bounded arctangent controls
a phase that diverges near a wall. Fatou again forces J=0,
followed by the connected-G_- contradiction in Section4.
There is no suppressed second-wall flux.

The |U| cutoff in Sections2--3 is stronger: it works with a
phase on only one component and simultaneously controls all
physical walls and all intervening interior zeros. This stronger
argument is the exposed ROOT contribution, read and checked
within the existing N13 assignment. Both arguments are included in the present submission; no prior acceptance of either is assumed.

## 6. The exact topology/source premise still missing

If U were nowhere zero in the shell, zero periods of Im(dU/U)
would supply the prohibited global phase by path integration.
If U=f V with a GLOBAL smooth real f and GLOBAL nonvanishing
complex V, then

 J=f² Im(bar V grad V)=S Im(dV/V).

Zero periods of Im(dV/V) would again supply a prohibited phase,
including through zeros of f. The same applies if that phase
one-form extends smoothly and exactly over the complete shell.

These are additional premises. Accepted9777 supplies LOCAL
primitive factors of the outer normal derivative and local
actual-source divisibility criteria. It gives neither a global
real factorization of U nor zero periods, a simply connected
shell, or control of the phase map on every nodal component.
A nonzero period may arise from an original shell handle,
from zeros, or from another global loop arrangement not
classified here. No small-meridian or rank-two-stratum
conclusion is inferred.

In the critical patch of the round13 source calculation,
gamma!=0 pushes the transverse root off the real n>0 slice.
The field is consequently nonzero in that LOCAL collar and
has a local smooth argument on a small contractible chart.
This does not contradict (1.2): the chart is not an entire
component of the nodal complement, and testing only its
divergence would leave its artificial side-boundary flux.

Finally (1.2) concerns U alone. It sets no additional actual
control moment c_h(s,0) equal to zero. The source calculation
has the positive quantity

 Q_psi(h)=K_* integral psi_0² j_0 g_0^{tt}
           |e r_0|^(7/3)|gamma|^(-2/3)[c_h(s,0)/e]² ds

on BOTH sides of its leading signed identity.
Its first unpaid step is M_0(s,.) perpendicular to Hcal_0,
plus all other factor and stratum conditions from accepted9777.
There is no identified correlation between the forced global
period and that real moment which makes it vanish.

There is a direct test of the suggested phase/source connection.
On any fixed closed loop with U!=0, the field-direction differential
of the one-form in the ACTUAL v_h direction is

 delta[Im(dU/U)]=Im[(U dv_h-v_h dU)/U²]=d Im(v_h/U).

Its period is zero for every actual h, without using Ah=0.
No equal-data path is assumed; this is a pointwise differential
formula for the field and its actual derivative. It shows why
preservation of the integer winding on existing loops adds no
linear divisor-moment equation. It makes no assertion about
creation, motion or topology changes of zeros.

Route assessment: no for obtaining source annihilation from
the leading imaginary energy identity alone; uncertain for a
new estimate that uses the actual complete source and the
global phase periods together. The consumer remains a necessary
condition compatible with unexcluded original pairs.
General N/X/CB/SC remain unresolved.


## Part III. Explicit assembly checks

For the cutoff kernel in the statement, insert B_tau=-integral h k_B and grad B_tau=-integral h grad k_B into L_tau=-2integral psi D_tau B_tau grad B_tau.grad psi. Both negative signs cancel inside the product, yielding the displayed negative double-source formula. Compact separation justifies Fubini exactly as for (3.6).

For the final fixed-loop source formula, compactness of the loop and its separation from Gamma_- give uniform differentiated qP kernels, and min_ell|U|>0. Differentiate the quotient under the source integral. For each y the real function Im[q(y)P(X,y)/U(X)] is single valued on the loop; the integral of its differential is zero by endpoint cancellation on its finitely many smooth segments. This proves the stated kernelwise identity for every real L2 h, before the phase constraint.

In Section5 of Part I, the precise quotient decomposition behind the first estimate is
B_tau-B^0=(H_h-C_2 eta/n)T/Q-C_1 eta/Q+C_0(eta/n)(Q-Q_0)/(Q Q_0),
where C_h=C_0+n C_1+T C_2 and Q-Q_0=epsilon_0^2(n l_1+T l_2). Its coefficients and their derivatives have the uniform bounds given there. This clarifies that every denominator remains in the argument; no numerator-only approximation is taken.

## intuition
The actual simple critical divisor displaces quadratically off the real transverse slice. Its complete imaginary quotient energy and signed current have the same positive tau^(-1/3) source coefficient. The separate original-field component-period necessity cannot supply the missing moment by fixed-loop linearization.
