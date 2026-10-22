started_at_utc: 2026-10-11T13:17:03.661505+00:00
command: /home/ddd/.local/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.155.0
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12b1c-1b26-7e71-88b7-8d17310a153e
--------
user
Run_id: 20261011T131703Z_6aa4b4de12be. Statement: # Actual critical imaginary source energy, signed current, and component phase necessity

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json.
codex
I’ll use the required sequential-verification, reference-checking, and report-synthesis skills to check the proof and its cited facts, then write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../fact_graph/facts/ccec61f8b1a236b2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.

exec
/bin/bash -lc 'cat ../fact_graph/facts/9777c4cd61c4e2fd.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9777c4cd61c4e2fd
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: [{"key": "MAL1966", "authors": ["Bernard Malgrange"], "title": "Ideals of Differentiable Functions", "year": 1966, "cited_for": "Chapter III section 2 definitions and section 3 Corollaries 3.6 (analytic and formal division), 3.7 (Weierstrass preparation), Theorem 3.9 (factoriality); carrying Theorem 3.1 and Lemma 3.10 proofs read. The exact statements and two-real-variable applicability checks are in PROOF section 0. Chapter VI Theorem 1.1-prime is not used.", "arxiv_search_status": "A complete-statement query returned formal-ring analogues, none used. This book has no arXiv identifier.", "local_pdf": "stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf", "publisher": "Oxford University Press for the Tata Institute of Fundamental Research", "series": "TIFR Studies in Mathematics 3", "url": "https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf"}, {"key": "HUNTER2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Chapter 2 Theorems 2.7, 2.9 and 2.10, printed pages 23-25, including the proofs: harmonic gradient and factorial derivative bounds and Taylor analyticity. Applied to the real and imaginary parts of exp(k t)P(x,y) in four real dimensions. The uniform-in-y estimates and fixed complex-neighborhood argument are given in PROOF section 2.", "arxiv_search_status": "No arXiv identifier is assigned to these author notes; the original author PDF was read.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author notes, revision 18 June 2014 as checked in round7"}]
---

## statement
# Actual-source analytic lifting and the radiation of its jet tests

AUTHOR CANDIDATE — UNVERIFIED. Worker max, controlled round8.
No fact_submit is authorized in this round. This is one proposed
intermediate proposition, not a proof of general N, X, CB or SC uniqueness.
The mathematical predecessor is fact ccec61f8b1a236b2. Historical C055
outer-wall analyticity is reconstructed in the accompanying proof.

Fix \(k>0\), \(d\in S^2\), and the coefficient-one incident plane
\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
\(D_-\Subset D_+\) be the original strictly nested CB pair: both are
nonempty bounded open subsets of \(\mathbb R^3\), their complete boundaries
\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
complete boundary and own exterior \(G_\pm=\mathbb R^3\setminus\overline
D_\pm\) is connected. Here \(D_-\Subset D_+\) means
\(\overline D_-\) is compactly contained in \(D_+\).
Let \(U_\pm=p+s_\pm\) be their sound-soft total fields, with outgoing
\(s_\pm\), and assume equality of the complete complex far fields in FF4:
\[
 s_\pm(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).
\]
Put \(U=U_-\), \(\Omega=D_+\setminus\overline D_-\), and \(L=\Delta+k^2\).
Then \(U=0\) on both original walls. The normals \(\nu_\pm\) point out of
their respective materials, and
\[
 q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U.
\]
Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
with \(L_zG(z,x)=-\delta_x\), and
\(P(x,y)=\partial_{\nu_y}G(x,y)\) for \(y\in\Gamma_-\).
For real \(h\in L^2(\Gamma_-)\) define, away from the inner wall,
\[
 v_h(x)=-\int_{\Gamma_-}h(y)q(y)P(x,y)\,dS_y,\qquad Vh=v_h|_{\Gamma_+}.
 \tag{1}
\]
For smooth \(h\), this is exactly the outgoing physical shape derivative
with complete inner boundary value \(-hq\). Define real-linear operators
\[
 Ah=\operatorname{Im}(\overline r\,Vh),\qquad
 B(h,g)=Vh+rg .
\]
All \(L^2\) pairings below use surface area, and complex target spaces
are regarded as real when a real adjoint or orthogonality is specified.

The proposition has the following conclusions.

**1. Analytic actual traces, without an analytic-boundary assumption.**
The entire original outer wall is real analytic. The functions
\(r\) and \(Vh\) are real analytic in its analytic charts, for every
real \(L^2\) source \(h\). At each outer point the real germ
\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
cover and fixed complex neighborhoods of the chart centers, independent
of \(h\), on which the holomorphic extensions of
\(\operatorname{Re}Vh\) and \(\operatorname{Im}Vh\) have norm at most
\(C\|h\|_{L^2}\). All constants and neighborhoods depend on the fixed
pair. The zero set of \(r\) has surface measure zero; no distribution
supported on that set is discarded.

**2. The complete closed smooth-lifting domain.**
There exists a bounded real-linear operator
\(\mathcal Q:L^2(\Gamma_-;\mathbb R)\to C^\infty(\Gamma_+;\mathbb R)\),
where boundedness means
\(\|\mathcal Qh\|_{C^j}\le C_j\|h\|_{L^2}\) for every integer \(j\ge0\),
such that
\[
 \begin{split}
 \mathcal M
 &:=
 \{h\in L^2(\Gamma_-;\mathbb R):
          Vh=rc\text{ for a real }c\in C^\infty(\Gamma_+)\}\\
 &=\ker(V-r\mathcal Q).
 \end{split}                                                    \tag{2}
\]
Consequently \(\mathcal M\) is closed in real \(L^2\).
For \(h\in\mathcal M\), \(c=\mathcal Qh\) is unique, is in fact real
analytic, and has bounded holomorphic extensions on fixed smaller
neighborhoods in the finite cover. Its matching outer speed is
\(g_h=-\mathcal Qh\). The map \(h\mapsto g_h\) on \(\mathcal M\) is
compact into every fixed \(C^j\) space.

The complete smooth shape-matching domain is precisely
\(\mathcal M\cap C^\infty(\Gamma_-;\mathbb R)\). The projection of the
full \(L^2\) kernel of \(B\) is instead exactly
\[
 \mathcal M_2=
 \left\{h\in\ker A:
 c_h=\frac{\operatorname{Re}(\overline r\,Vh)}{|r|^2}
            \text{ on }\{r\ne0\}\text{ belongs to }L^2(\Gamma_+)\right\}.
 \tag{3}
\]
The outer \(L^2\) speed, when it exists, is uniquely \(-c_h\) almost
everywhere. Only \(\mathcal M\subset\mathcal M_2\subset\ker A\) is
asserted for the actual pair. No equality of these three spaces or
closedness of \(\mathcal M_2\) is asserted. Nor does (2) claim closedness
of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.

**3. Complete finite-jet source tests.**
In any analytic chart at \(x\in\Gamma_+\), let
\(R_N=\mathbb R[X_1,X_2]/(\text{monomials of total degree}>N)\);
\(J_x^N\) is the Taylor polynomial with factorial denominators.
Let
\[
 M_{x,N}:R_N\longrightarrow R_N+iR_N,\qquad
 c\longmapsto (J_x^N r)c\pmod{\deg>N}.
 \tag{4}
\]
An actual \(h\in L^2_\mathbb R\) lies in \(\mathcal M\) if and only if
\[
 \ell(J_x^N Vh)=0                                                \tag{5}
\]
for every \(x,N\) and every real functional \(\ell\) annihilating
\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
suffices to use all \(N\) at the finitely many centers of the adapted
cover in part 2. For \(h\in\ker A\), testing all zero points of \(r\)
instead of all outer points also suffices.

Every equation in (5) is the exact complete-inner-source moment
\[
 \ell(J_x^N Vh)=-\int_{\Gamma_-}h(y)K_{x,N,\ell}(y)\,dS_y,\qquad
 K_{x,N,\ell}(y)=
       \ell\!\left(J_{x,z}^N[q(y)P(z,y)]\right).                  \tag{6}
\]
The kernel is real and smooth. In particular \(q(y)\) remains inside
the real functional. A real basis of each finite cokernel in the
finite-center formulation gives a countable collection \(\mathscr K\)
of these actual kernels, and
\[
 \mathcal M=(\overline{\operatorname{span}_{\mathbb R}\mathscr K}
                    ^{\,L^2})^\perp .                         \tag{7}
\]

**4. The exact primitive-divisor remainder.**
At any outer point, in the real analytic germ ring, write
\[
 r=\rho(a_0+ib_0),\qquad \gcd(a_0,b_0)=1,                       \tag{8}
\]
where \(\rho\) is the greatest common divisor of \(\operatorname{Re}r\)
and \(\operatorname{Im}r\), with every prime multiplicity retained.
It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
need not be the unit ideal. For every actual \(h\in\ker A\), there is
a unique real analytic germ \(t_h\) such that
\[
 Vh=(a_0+ib_0)t_h.                                              \tag{9}
\]
A real smooth matching speed exists near that point exactly when
\(\rho\) divides \(t_h\) in the analytic germ ring.

More explicitly choose real linear coordinates \((z,t)\) and write
\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
distinguished of degree \(m\) in \(t\). For \(m=0\) there is no
remainder. Otherwise analytic division gives
\[
 t_h=DQ_h+\sum_{j=0}^{m-1}R_{h,j}(z)t^j.                         \tag{10}
\]
The complete extra source conditions are \(R_{h,j}\equiv0\) as
analytic germs. Fixed nested contour division constructs real-linear
operators \(\mathscr L_j\) on the local analytic complex traces,
independent of \(h\), with
\[
 R_{h,j}(z)=-\int_{\Gamma_-}h(y)
       \mathscr L_j[q(y)P(\,\cdot\,,y)](z)\,dS_y,\quad h\in\ker A.
 \tag{11}
\]
Their kernels are smooth in \(y\), analytic in \(z\), and all their
Taylor moments are bounded source functionals. Thus finitely many
remainder functions can mean infinitely many scalar source equations.
No real zero curve, simple zero, normal crossing, or generic-position
assumption enters (8)–(11); isolated real zeros and singular strata
are included.

Here is the exact remaining quantifier for physical smooth controls.
Put \(\mathcal H=\ker A\) in real \(L^2\), and
\[
 \mathcal H_0=\overline{\mathcal H\cap C^\infty(\Gamma_-;\mathbb R)}
                    ^{\,L^2}.
 \tag{12}
\]
Then every smooth phase-compatible source lifts if and only if
every \(K\in\mathscr K\) belongs to \(\mathcal H_0^\perp\).
Every \(L^2\) phase-compatible source lifts if and only if
\[
 \mathscr K\subset\mathcal H^\perp
            =\overline{\operatorname{Ran}A^*}^{\,L^2}.          \tag{13}
\]
Neither inclusion is proved by this proposition. In particular no
density of the smooth kernel in the full \(L^2\) kernel is assumed.

**5. Global radiation identity and the support of the singular tests.**
Represent a real finite-jet functional at \(x\) by its unique complex
tangential point distribution \(\lambda\) on \(\Gamma_+\):
\(\ell(J_x^N w)=\operatorname{Re}\langle\overline\lambda,w\rangle\).
Finite sums at finitely many points are allowed. Pairings of complex
distributions here are complex-linear in the test function. Set
\[
 Z_\lambda(z)=\langle\overline{\lambda(x)},G(z,x)\rangle,\qquad
 K_\lambda(y)=\operatorname{Re}
                  (q(y)\partial_{\nu_-}Z_\lambda(y)).          \tag{14}
\]
Off the finite support, \(Z_\lambda\) is the actual outgoing Green
probe in the original inner exterior; no obstacle or incident data
is added. Equation (6) becomes
\(\operatorname{Re}\langle\overline\lambda,Vh\rangle
=-\int hK_\lambda\).

Let \(\Psi(\theta,x)\) be the FF4 far field of \(G(\,\cdot\,,x)\).
The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
\(G_-\times G_-\), including the diagonal, and
\[
 H(x,z)=\frac{k}{16\pi^2}\int_{S^2}
                    \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
 \tag{15}
\]
Writing \(\mathcal F_\lambda\) for the FF4 far field of \(Z_\lambda\),
\[
 \begin{split}
 \mathcal Q_{\rm rad}(\lambda)
 &:=\langle\overline{\lambda(x)}\otimes\lambda(z),H(x,z)\rangle\\
 &=\frac{k}{16\pi^2}\|\mathcal F_\lambda\|_{L^2(S^2)}^2\ge0,\\
 \mathcal F_\lambda(-d)&=0 .
 \end{split}                                                   \tag{16}
\]
For finite sums of tangential point distributions the inequality is
strict whenever \(\lambda\ne0\). More generally, (14)–(16) have a
distributional meaning for every
complex distribution \(\lambda\) on the outer wall, with the field
evaluated off its support. The equality is nonnegative in general,
and it is strictly positive whenever \(\lambda\ne0\) and
\(\operatorname{supp}\lambda\) is a proper closed subset of
\(\Gamma_+\). In particular every nonzero distribution supported on
\(\{r=0\}\) radiates, including curve-supported and singular-stratum
distributions. It need not belong to a finite-energy class.
Multiplication by \(r\) on such distributions is still interpreted
distributionally; support on \(\{r=0\}\) alone does not make
\(r\overline\lambda\) zero. No singular boundary self-product or
\(H^1\) energy of \(Z_\lambda\) is asserted.

**6. What the complete shell space can and cannot remove.**
Let
\[
 E_{\mathbb C}=\{e\in H_0^1(\Omega;\mathbb C):Le=0\}
 \]
be the entire shell eigenspace, and put
\(q_e=\partial_{\nu_-}e,\ r_e=\partial_{\nu_+}e\).
Every actual source, with no phase or division restriction, satisfies
\[
 \int_{\Gamma_+}(Vh)r_e=-\int_{\Gamma_-}hqq_e
                 \quad(e\in E_{\mathbb C}).                   \tag{17}
\]
If it lifts to \(g_h\), this is
\(\int g_hrr_e=\int hqq_e\). In particular the two physical modes
\(U,\overline U\) give the \(q^2,r^2\) and \(|q|^2,|r|^2\) identities.

For every \(e\in E_{\mathbb C}\), the Green potential with density
\(r_e\) is \(e\) in \(\Omega\) and zero in \(G_+\). Hence, for a
nonzero \(\lambda\) supported on a proper closed part of the outer wall,
\[
 \mathcal F_{\lambda+\overline{r_e}}=\mathcal F_\lambda,\qquad
 \mathcal Q_{\rm rad}(\lambda+\overline{r_e})
              =\mathcal Q_{\rm rad}(\lambda)>0.                \tag{18}
\]
Thus addition of any retained full-shell mode cannot remove the
radiation of a nonzero jet test or zero-stratum distribution.

All common translations and axial rotations from fact
ccec61f8b1a236b2 belong to \(\mathcal M\cap C^\infty\):
\[
 (h,g)=(b\cdot\nu_-,b\cdot\nu_+),\qquad
 (h,g)=((Kx)\cdot\nu_-,(Kx)\cdot\nu_+),\quad K^T=-K,\ Kd=0.
 \tag{19}
\]
They satisfy every source remainder moment. The forced physical
adjoint mode \(\lambda=ir\), represented by
\(e=-i\overline U\), is unchanged and remains nonradiating.
In particular every jet-test kernel from (5), or a finite sum of
such tests, obeys the necessary global identities
\[
 \int_{\Gamma_-}(b\cdot\nu_-)K_\lambda=0,\qquad
 \int_{\Gamma_-}((Kx)\cdot\nu_-)K_\lambda=0.                    \tag{20}
\]

Equations (11), (16)–(18) locate the physical remainder without
claiming that it vanishes. The complete Green identities (17) hold
for all sources before matching is imposed. Radiation positivity
does not show that \(K_\lambda\) annihilates the smooth phase kernel
in (12), and the full finite shell space cannot cancel its probe's
radiation. Even an affirmative answer to the missing inclusion in
(12) or (13) would establish lifting of tangent controls, not
exclusion of an isolated original equal-data pair. The separate full
adjoint radiation question of ccec61f8b1a236b2 and the global
fixed-plane uniqueness implication remain open.

## proof
# Proof candidate: actual-source lifting and radiating jet tests

UNVERIFIED author proof, max controlled round8. This accompanies
STATEMENT.md in the same directory. Its only mathematical fact-graph
predecessor is ccec61f8b1a236b2. No native verification or independent
review is claimed. All domains, normals, measures and FF4 normalizations
are those in the statement.

## 0. Exact dependencies and what has been replaced

Fact ccec61f8b1a236b2 supplies the outgoing Green representation (1),
smoothness of its separated kernel, the complete real and distributional
adjoints, exterior uniqueness and the actual shape interpretation,
the rigid matching directions, the finite shell space and its regularity.
Its full proof was read. We also use its proof's Green reciprocity and
the source asymptotic
\(\Psi(-d,x)=U(x)\), and recall their precise uses below.
Its bibliographic note corrects the CWGLS2012 trace passage to Appendix
A.3, pp.279–281; no mathematical assertion is changed.

The only newly imported standard algebra is from Bernard Malgrange,
Ideals of Differentiable Functions, TIFR Studies in Mathematics 3,
Oxford University Press, 1966, Chapter III §2 and §3:

* Write \(\mathcal O_n\) for real convergent power-series germs and
  \(\mathcal F_n=\mathbb R[[x_1,\ldots,x_n]]\).
* III Corollary 3.6: if \(a(0,t)\) has finite order \(m\), every analytic
  germ \(f\) has a unique decomposition \(f=aQ+R\), with \(Q\) analytic
  and \(R\) polynomial in \(t\) of degree less than \(m\), with analytic
  coefficients in the other variables. The same assertion holds for
  formal series.
* III Corollary 3.7 prepares \(a=uP\), with \(u\) an analytic unit
  and \(P\) monic distinguished of degree \(m\).
* III Theorem 3.9 states that \(\mathcal O_n\) and \(\mathcal F_n\)
  are unique factorization domains.

These statements apply to real-valued germs in two real analytic wall
coordinates. Regularity in \(t\) is obtained by choosing a real direction
where the first nonzero homogeneous Taylor polynomial does not vanish.
An analytic unit has nonzero value at the chart center. Distinguished
means all lower coefficients of the monic polynomial vanish at that
center. No algebraic closure of the real numbers is assumed.

The primary text was read at its definitions, III3.1's preparation proof,
III3.6–3.10 including the induction and prime-polynomial argument.
The original is
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf .
The stage-local PDF and its existing text extraction are in
literature/analytic_outer_wall/. The book has no arXiv identifier.
A targeted arXiv theorem search returned formal-ring analogues, not
these exact carrying results; none of those analogues is imported.

For the quantitative harmonic input we additionally read John K.
Hunter, Notes on Partial Differential Equations, revision 18 June
2014, Chapter 2 Theorems 2.7, 2.9–2.10 and their proofs, printed
pp.23–25, at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf .
For a harmonic \(H\) on a neighborhood of a closed ball \(B_R\)
in \(\mathbb R^n\), the used consequence is
\[
 |\partial^\alpha H(0)|
 \le (ne/R)^{|\alpha|}|\alpha|!\sup_{B_R}|H| .
\]
The source gives a slightly stronger constant. Section 2 supplies
the needed iteration and checks its uniformity for the kernel.

Historical C055 S/P at fixed source commit
35219379611d7b9d278a77239e939e99072511fc was read. Section 1 below
reconstructs its needed smooth-root argument and strict-N application;
historical approval is not used as a correctness premise.
The exposed MAIN_09, MAIN_11 and operator all-jet/primitive drafts
are the provenance of the question, not mathematical predecessors.

We do not use Malgrange VI1.1-prime, its all-points smooth-ideal
theorem, or a Fréchet open mapping theorem. We prove closedness only
for the domain of the actual uniformly analytic source map. We do not
claim the stronger arbitrary-smooth-dividend ideal theorem.

## 1. The original outer wall is analytic

We first prove the exact smooth-root assertion needed here. Suppose a
nonzero real analytic germ \(f\) vanishes on a smooth embedded
hypersurface \(M\) through the origin. Choose a direction transverse to
\(M\) on which the first nonzero homogeneous term of \(f\) is nonzero.
Both requirements exclude closed sets with empty interior among
directions, so such a choice exists. In linear coordinates
\((x,y)\in\mathbb R^{n-1}\times\mathbb R\), \(M\) is the graph
\(y=g(x)\), with \(g\) smooth, \(g(0)=0\), and \(f(0,y)\) has finite
order \(m\).

Complexify \(f\) on a small polydisc. Choose a circle \(|y|=b\)
containing no zero of \(f(0,\cdot)\) except its order-\(m\) zero at
the center and no zero on the circle. For small complex \(x\),
the argument principle gives exactly \(m\) zeros inside, with
multiplicity. The contour integrals
\[
 s_j(x)=\frac1{2\pi i}\int_{|\xi|=b}
              \xi^j\frac{\partial_\xi f(x,\xi)}{f(x,\xi)}\,d\xi,
       \qquad 1\le j\le m,
\]
are their holomorphic power sums. Newton's finite polynomial identities
give the monic polynomial \(P(x,y)\) with precisely those roots.
Its coefficients are holomorphic, and real on real \(x\), by conjugation
of the root multiset. Thus \(P\) is real analytic, \(P(0,y)=y^m\),
and \(P(x,g(x))=0\) after shrinking the real graph domain.

Here is the one-variable smooth-root step, including branch switching.
Let \(P(t,y)\) be monic with analytic coefficients, and \(b(t)\) a smooth
real root. Around any chosen \(t_0\), translate \(t_0\) to zero and
work over the field of convergent meromorphic germs in \(t\). Remove
repeated factors by the Euclidean greatest common divisor of \(P\)
and \(P_y\). The resulting square-free monic polynomial has the same
distinct roots and nonzero meromorphic discriminant. On a sufficiently
small punctured complex disc its coefficients have no poles and its
discriminant has no zeros. Its distinct roots therefore continue
holomorphically along paths there. Continuation around the puncture
permutes finitely many branches. A substitution \(t=z^N\), with \(N\)
a multiple of the permutation's order, makes each branch single-valued
on a punctured \(z\)-disc.

Each such branch remains a root of the original monic \(P\), so its
modulus is bounded by \(1+\max_j|P_j(t)|\), where \(P_j\) are the
lower coefficients. It extends holomorphically across \(z=0\):
Cauchy estimates on shrinking circles kill every negative Laurent
coefficient. On \(z>0\), the continuous root \(b(z^N)\) follows one
fixed branch, since the distinct branch index is locally constant.
Its smooth Taylor series has only powers divisible by \(N\).
The holomorphic branch has exactly that Taylor series, hence is a
convergent series in \(z^N\). This proves analytic equality on \(t\ge0\).
Repeating for \(P(-t,y)\) gives the negative side with the same Taylor
coefficients, because \(b\) is smooth at zero. Thus \(b\) is analytic
at the chosen point. This proof works at every point of its interval.

Write the formal Taylor series of the graph as
\(\sum_{j\ge0}g_j(x)\), where \(g_j\) is homogeneous of degree \(j\).
For every real vector \(v\), the function \(t\mapsto g(tv)\) is a
smooth root of \(P(tv,y)\), and the preceding step makes it analytic
at every point of its graph interval. In particular
\(\sum_jg_j(v)t^j\) converges near zero. On the complete cube
\([-1,1]^{n-1}\) the closed sets
\[
 E_N=\{v: |g_j(v)|\le N^{j+1}\ \hbox{for every }j\ge0\}
\]
cover the cube. The Baire nested-ball argument implies one \(E_N\)
contains a real cube \(v_0+[-b,b]^{n-1}\) of positive side.
For completeness, the Baire argument is obtained by assuming all
closed sets have empty interior, choosing successively a closed ball
disjoint from the next set and inside the previous ball, with radii
tending to zero, and using completeness to produce a point omitted
by every set.

A polynomial of degree at most \(j\), bounded by \(M\) on that
subcube, has a product-Chebyshev expansion after the change
\(v=v_0+bu\). Its coefficients have modulus at most
\(2^{n-1}M\), by the cosine Fourier coefficient integrals.
There are at most \((j+1)^{n-1}\) products. The recurrence
\(T_{\ell+1}=2uT_\ell-T_{\ell-1}\) bounds the sum of monomial
coefficient moduli of \(T_\ell\) by \(3^\ell\).
After the affine change of coordinates these bounds imply a bound
\(C^{j+1}M(j+1)^{n-1}\) for the coefficient sum, with fixed \(C\).
Apply this to each \(g_j\), with \(M=N^{j+1}\), and absorb the
polynomial factor into another exponential. The multivariable
Taylor series therefore converges on a fixed complex polydisc.
Call its analytic sum \(g_{\rm an}\).

On a small real ball, the restrictions of \(g\) and \(g_{\rm an}\)
to each line through the center are analytic throughout the line
segment and have the same Taylor series at the center. The
one-variable identity principle makes them equal on the segment.
Every point of the ball lies on such a segment. Thus \(g=g_{\rm an}\)
and the hypersurface is analytic, including critical zeros of \(f\).

Apply this to the actual pair. Fact ccec61f8b1a236b2 gives \(U=0\)
on \(\Gamma_+\). Positive separation puts a full neighborhood of this
wall inside \(G_-\), where \(U\) is analytic. Its real part is a nonzero
germ at every point of that connected exterior: otherwise analytic
continuation would make \(\operatorname{Re}U\) identically zero,
contradicting
\(\operatorname{Re}U(Rd)=\cos(kR)+O(R^{-1})\).
The smooth-root result makes all of \(\Gamma_+\) analytic. This
argument says nothing about analytic continuation through the inner
material or about arbitrary CB walls outside this strict-N hypothesis.

The normal of an analytic embedded hypersurface is analytic in its
oriented charts, so \(r\) is analytic. Moreover
\(a=\operatorname{Re}r\) has a nonzero germ at every outer point.
If it vanished on a wall patch, \(\operatorname{Re}U\) would have
both zero value and zero normal derivative there. Zero extension
through the patch and constant-coefficient elliptic regularity give
zero-Cauchy continuation, as proved in ccec61f8b1a236b2.
It again contradicts the cosine sequence at infinity.

This also proves the claimed measure-zero statement without a
generic-zero assumption. At any point choose a real direction and
an integer \(j\) for which \(\partial_t^j a\ne0\) there.
It stays nonzero on a smaller product box. Each line parallel to
that direction has at most \(j\) zeros of \(a\), by repeated Rolle's
theorem; for \(j=0\) it has none. Fubini gives measure zero in the box.
A finite subcover of the compact wall handles the whole zero set.
Since \(\{r=0\}\subset\{a=0\}\), it also has measure zero.

## 2. Uniform complex source neighborhoods

Individual analyticity of \(v_h\) is not enough for the estimates in
the statement. We give the uniform construction.
Take any outer point \(x_0\) and a real ball \(B(x_0,2R)\) whose
closure is a positive distance from \(\Gamma_-\).
The full kernel \(P(x,y)\) is smooth on
\(\overline{B(x_0,2R)}\times\Gamma_-\) and solves \(L_xP=0\).
All suprema of this kernel on the indicated compact set are finite,
uniformly in \(y\).

For each \(y\), \(e^{kt}P(x,y)\) is harmonic in four real variables
\((x,t)\). Its real and imaginary parts are uniformly bounded
on a fixed four-ball by a constant independent of \(y\).
Here is the quantitative harmonic argument. The mean-value
formula and the divergence theorem give
\[
 |\partial_i H(a)|\le n\,s^{-1}\sup_{B_s(a)}|H|
\]
for a harmonic function in dimension \(n\). Each derivative
is harmonic. For a multi-index of total order \(j\ge1\),
iterate this estimate through \(j\) concentric radii with
successive gaps \(R/j\). This gives
\[
 |\partial^\alpha H(0)|\le (nj/R)^j\sup_{B_R}|H|
       \le (ne/R)^j j!\sup_{B_R}|H| .
\]
The last inequality follows from
\(\log j!\ge\int_1^j\log t\,dt=j\log j-j+1\).
Use slightly smaller radii first if a closed-ball supremum
lies at an endpoint. The same bounds hold uniformly at
nearby real centers with, for example, \(R/2\) in place of \(R\).
They also follow from the exact Hunter theorem stated in Section 0.

At the center, the sum of absolute Taylor terms of degree \(j\)
at a complex displacement \(\zeta\) is at most
\[
 \sup_{B_R}|H|\,(ne|\zeta|_1/R)^j,
\]
by the multinomial identity
\(\sum_{|\alpha|=j}j!|\zeta^\alpha|/\alpha!=|\zeta|_1^j\).
Thus the power series converges and is uniformly bounded on
a fixed smaller complex polydisc. The same derivative estimates
at real centers bound the Taylor remainder by a geometric sequence,
so the series equals the original harmonic function on a smaller
real neighborhood. Take \(n=4\) and restrict the additional
coordinate to zero. This constructs the claimed holomorphic
extension of \(P(x,y)\) in a fixed complex \(x\)-neighborhood,
with a bound independent of \(y\).
Differentiation in smooth \(y\) charts preserves the harmonic
equation and supplies the same argument for every fixed
\(y\)-derivative.

The analytic parametrization of a small outer-wall chart has a
holomorphic extension whose image lies in that complex ball after
shrinking its parameter polydisc. This choice is made before \(h\)
is chosen. Since \(q(y)\) is smooth on the compact inner wall,
the real and imaginary parts of \(q(y)P(x,y)\), restricted to the
real chart, have holomorphic complexifications bounded uniformly
in \(y\). Cauchy–Schwarz in (1) now bounds both complexified
components of \(Vh\) by \(C\|h\|_{L^2}\) on that polydisc.
Integration and differentiation commute by the uniform bounds.
Choose finitely many smaller real charts covering \(\Gamma_+\).
This proves precisely the fixed-neighborhood analytic estimate in
part 1, not an estimate uniform over obstacle pairs.

## 3. A fixed contour quotient and the closed compatible domain

At a chosen center take real linear coordinates \((z,t)\) in which
the nonzero germ \(a=\operatorname{Re}r\) is regular in \(t\).
Preparation gives \(a=uP_0\), where \(u\) is an analytic unit and
\(P_0(z,t)\) is monic distinguished of degree \(m\).
All representatives are chosen on a polydisc contained in the
fixed source neighborhood of Section 2. Choose \(b>0\) inside its
\(t\)-radius and then shrink the \(z\)-disc so all roots of
\(P_0(z,\cdot)\) lie in \(|t|<b_0<b\).
There is \(\mu>0\) with
\[
 |P_0(z,\xi)|\ge\mu
       \quad (|z|\le\epsilon,\ |\xi|=b),
\]
and \(u^{-1}\) is bounded on the chosen closed polydisc.
These are fixed compact-set bounds, independent of \(h\).

Write \(c_h=\operatorname{Re}Vh\) in this paragraph only, and
\(F_h=c_h/u\). For \(|t|<b'<b\) set
\[
 \begin{split}
 Q_h(z,t)&=\frac1{2\pi i}\int_{|\xi|=b}
       \frac{F_h(z,\xi)}{P_0(z,\xi)(\xi-t)}\,d\xi,\\
 R_h(z,t)&=\frac1{2\pi i}\int_{|\xi|=b}
       \frac{F_h(z,\xi)[P_0(z,\xi)-P_0(z,t)]}
                     {P_0(z,\xi)(\xi-t)}\,d\xi .
 \end{split}                                                   \tag{21}
\]
Cauchy's formula gives \(F_h=P_0Q_h+R_h\).
The difference quotient in the second line is polynomial in \(t\)
of degree less than \(m\). Analytic division uniqueness identifies
these as the quotient and remainder. In particular they have real
coefficients on real parameters. For \(m=0\) use \(Q_h=c_h/a\)
and no remainder.

The first line has the explicit bound
\[
 |Q_h|\le\frac{b}{\mu(b-b')}\sup|F_h|
             \le C\|h\|_{L^2}.
 \tag{22}
\]
Shrinking both variables once more, Cauchy estimates give
\(|\partial^\alpha Q_h|\le C\alpha!\delta^{-|\alpha|}\|h\|_{L^2}\)
for a fixed \(\delta>0\). They prove every required \(C^j\) bound
and a fixed holomorphic radius.

Suppose now \(Vh=rc\) on a real neighborhood, with \(c\) real
smooth. Then \(F_h=P_0c\). Passing to Taylor series in (21)
and comparing with this formal quotient, uniqueness of formal
Weierstrass division forces the Taylor series of \(R_h\) to vanish.
Its analytic coefficients therefore vanish as germs and then on the
connected smaller polydisc. Hence \(c_h=aQ_h\).
On the dense real set \(a\ne0\), \(c=Q_h\), and continuity gives
equality everywhere. The imaginary equation follows as well.
This proves that every smooth actual quotient is analytic and
is recovered by the fixed contour, with the fixed estimates (22).

Choose such smaller charts as a finite cover and a fixed real
smooth partition \(\chi_i\) subordinate to them. Define on all
real \(L^2\) sources
\(\mathcal Qh=\sum_i\chi_iQ_{i,h}\).
It is real-linear, smooth, and bounded into every \(C^j\).
For a compatible source all local quotients equal the unique global
quotient, so \(\mathcal Qh=c\).
Conversely \(Vh-r\mathcal Qh=0\) itself gives a smooth real
quotient. This proves (2). The map \(V-r\mathcal Q\) is bounded
from \(L^2_\mathbb R\) to, for example, complex \(L^2\); its kernel
is closed. No open mapping theorem has been used.
On that kernel the local quotients have the holomorphic bounds
already proved. The estimates one order above \(j\) and the finite
chart Arzelà–Ascoli argument give compactness into \(C^j\).

The real speed is \(-c\), so the smooth physical statement follows
from the exact matching interpretation in ccec61f8b1a236b2.
For the \(L^2\) graph, multiplication by \(r\) is injective almost
everywhere because its zero set has measure zero. On \(\{r\ne0\}\)
the necessary phase condition and unique quotient are precisely
(3). If that quotient is \(L^2\), it solves \(B(h,-c_h)=0\)
almost everywhere; if a solution exists it must be that quotient.
This proves the exact formula for \(\mathcal M_2\).
An \(L^2\) quotient has not been subjected to the Taylor-series
argument for smooth quotients, and no extra regularity for it
is inferred.

## 4. Compatible finite jets and the exact source kernels

Necessity of (5) is the Taylor product rule. For sufficiency first fix
one center. Let \(e\) be the order of the nonzero real germ
\(a=\operatorname{Re}r\), with first homogeneous term \(a_e\).
The finite cokernel tests mean that for every \(N\) there is a real
polynomial quotient through order \(N\).
Multiplication by \(a_e\) is injective on each space of homogeneous
real polynomials: the polynomial ring is an integral domain.
The real equation at degree \(e\) uniquely determines the constant
quotient term whenever a truncated solution exists. After terms
through degree \(j-1\) have been determined, the equation at degree
\(e+j\) uniquely determines the degree-\(j\) term. Truncated
solutions at larger orders have those same lower terms.
This constructs one compatible real formal series \(C\), rather
than a collection of unrelated jet solutions.

For any fixed degree in the complex equation, choose a truncation
large enough both to enforce that equation and to fix every quotient
coefficient which enters it by the real-part recursion. Hence
\(T(Vh)=(Tr)C\) as complex formal series.
Use the fixed contour division of Section 3 on
\(\operatorname{Re}Vh/a\). Formal uniqueness makes its analytic
remainder zero. Its analytic quotient \(Q_h\) has Taylor series \(C\).
The analytic function \(\operatorname{Im}Vh-(\operatorname{Im}r)Q_h\)
has zero Taylor series and is therefore zero as a germ.
Analytic identity on the connected contour polydisc makes both
equations hold on that fixed smaller chart.

Doing this at the finite adapted chart centers covers the whole wall.
The local quotients agree on overlaps where \(r\ne0\), and then
everywhere by continuity. They give the smooth global quotient.
This proves the finite-center and all-points forms of (5).
If \(Ah=0\) is already imposed, the real analytic quotient on
\(\{r\ne0\}\) is explicit. The same argument at the remaining zero
points proves the zero-set-only formulation.
The single-center argument is legitimate because the dividend is
analytic; it is not a single-point substitute for a theorem about
arbitrary smooth dividends.

Each finite real jet functional is a finite real linear combination
of derivatives of the real and imaginary components of its argument.
The separated-kernel estimates justify moving those derivatives
under (1), and real \(h\) commutes with the real functional. This
gives exactly (6). No complex scalar \(q(y)\) is moved through
\(\ell\). The resulting kernel is real and smooth on the entire
inner wall, including every zero of \(q\).
Choosing a real basis in each finite-dimensional cokernel gives
countably many kernels for the finite cover. A vector is orthogonal
to their closed real span exactly when all the moments vanish,
which proves (7).

## 5. Primitive division and its actual-source remainders

The real analytic germ ring is a domain and is factorial by the
precisely stated Malgrange theorem. Let
\(a=\rho a_0,\ b=\rho b_0\) be the greatest-common-divisor
factorization in (8). If \(w=c+ie\) obeys the phase identity
\(ae-bc=0\), cancellation of nonzero \(\rho\) gives
\[
 a_0e=b_0c .
 \tag{23}
\]
Since \(\gcd(a_0,b_0)=1\), prime factorization in (23) makes \(a_0\)
divide \(c\). Here \(a_0\) is a nonzero germ since \(a\) is one.
Write \(c=a_0t\); cancellation gives \(e=b_0t\).
The germ \(t\) is real analytic and unique. This proves (9).
It uses divisibility of prime factors, not a Bézout representation
of 1 by \(a_0,b_0\). Their simultaneous zero may be singular.

If \(w=rc\) with \(c\) smooth, cancellation on the dense set
\(a_0+ib_0\ne0\) gives \(t=\rho c\) there and then everywhere.
The formal/analytic division argument of Section 3 makes the
smooth quotient analytic. Conversely analytic divisibility
\(t=\rho c\) gives \(w=rc\) and the real matching speed \(-c\).
Thus the exact local quotient module of phase-compatible analytic
traces by analytically matched traces is
\[
 \frac{(a_0+ib_0)\mathcal O_2}
      {\rho(a_0+ib_0)\mathcal O_2}
          \simeq \mathcal O_2/(\rho).                          \tag{24}
\]
All prime factors and their multiplicities remain in this quotient.
In particular a factor with only an isolated real zero is not a
unit merely because it has no real smooth zero arc.

Prepare \(\rho=uD\) after a real linear coordinate choice. Formula
(21), with divisor \(D\), gives (10), and its analytic uniqueness
proves that divisibility is exactly vanishing of all coefficients
\(R_{h,j}\) as analytic germs. Unit factors do not affect this
condition. Changing coordinates or changing a greatest common
divisor by a unit gives an isomorphic quotient (24), so no
particular choice deletes a stratum.

We next construct the operators in (11) rather than replacing
actual traces by arbitrary outer data. In a possibly different
real linear coordinate system, prepare the nonzero germ \(a_0\).
The fixed contour construction, applied to \(\operatorname{Re}w\),
defines a real-linear analytic quotient operator
\(\mathscr T(w)\) on every local analytic complex trace.
It need not divide that real component exactly for arbitrary \(w\).
For \(w=Vh\) and \(h\in\ker A\), (23) proves analytic divisibility,
so the contour remainder is zero as a germ and then on the
fixed polydisc. Therefore \(\mathscr T(Vh)=t_h\) there.
The Section 2 uniform bounds and (22) give a fixed bound
\(C\|h\|_{L^2}\), and the same bound for the integrand kernel
uniformly in \(y\).

Shrink to a polydisc on which \(\rho=uD\) and on which the
holomorphic extension of \(\mathscr T(w)\) is defined.
This is possible after either real linear change, by choosing
nested domains before the second contour. Apply the remainder
formula in (21) for \(D\) to \(\mathscr T(w)\), and extract its
coefficient of \(t^j\). Call the resulting real-linear operator
\(\mathscr L_j(w)(z)\). There are finitely many contours, all with
nonvanishing denominators and positive fixed distances to their
smaller evaluation domains. Thus these operators have uniform
holomorphic bounds on the chosen source family.

In this construction taking a real component means first taking
that component on the real chart and then its unique holomorphic
complexification; it is not the nonholomorphic operation
\(w(\zeta)\mapsto\operatorname{Re}w(\zeta)\).
The uniform bounds and the finite contour integrals permit Fubini
with the complete inner integral (1). They give (11) exactly,
with \(qP\) inside each real-linear operation.
Differentiating its remaining analytic \(z\) variable gives every
Taylor moment of the remainder. Vanishing of all these Taylor
coefficients is equivalent to vanishing as an analytic germ.
The inner kernels remain smooth since the original separated
kernel and each of its fixed \(y\)-derivatives satisfy the same
contour argument. This proves all the analytic and source claims
in part 4.

For clarity, the finite jets really do detect the quotient (24).
If an analytic phase-compatible germ failed divisibility but passed
every finite cokernel test, Section 4 would give an analytic quotient,
a contradiction. At a point with nonunit \(\rho\), this quotient of
test spaces is nontrivial even if both primitive components vanish:
let \(s\) be the order of \(a_0+ib_0\). Its degree-\(s\) jet is
nonzero whereas every multiple of \(r\) has order greater than \(s\).
A real functional of degree \(s\) can therefore vanish on multiples
of \(r\) and detect \(a_0+ib_0\). This is an algebraic identification
of a genuine divisor test, not a claim that this primitive trace is
an independently realizable physical source.

Finally, (7) gives the two different quantifiers in (12)–(13).
All smooth phase controls lift precisely when every \(K\in\mathscr K\)
annihilates \(\mathcal H\cap C^\infty\), equivalently its \(L^2\)
closure \(\mathcal H_0\). For all \(L^2\) phase controls the criterion
is \(K\perp\ker A\). The real Hilbert orthogonal-range theorem
proved in ccec61f8b1a236b2 identifies this with
\(K\in\overline{\operatorname{Ran}A^*}\).
There is no automatic passage between these quantifiers.
More concretely, if the orthogonal projection of any \(K\) onto
\(\mathcal H_0\) is nonzero, some smooth phase control has a
nonzero \(K\)-moment: otherwise continuity would make the whole
projection zero. This conditional test does not assert that such
a projection is nonzero for an actual matching pair.

## 6. The radiation carried by the point-jet tests

Every real continuous functional on complex finite jets has a unique
representation \(\operatorname{Re}\langle\overline\lambda,w\rangle\)
with a complex tangential point distribution \(\lambda\).
Indeed write the functional as \(T(\operatorname{Re}w)+
S(\operatorname{Im}w)\) with real jet functionals \(T,S\),
and set \(\lambda=T+iS\).
This also checks all conjugations in (14).
Applying (1) under this finite pairing gives
\[
 \operatorname{Re}\langle\overline\lambda,Vh\rangle
       =-\int_{\Gamma_-}h\,\operatorname{Re}
                            (q\,\partial_{\nu_-}Z_\lambda).
 \tag{25}
\]
In particular this is the full first distributional transpose
component of \(B\), with the sign already fixed in the accepted
fact. If the functional is one of (5), its second transpose
component \(\operatorname{Re}(r\overline\lambda)\) is zero.

We prove (15) with its constant. For distinct fluid points \(x,z\),
apply Green's formula to \(G(\,\cdot\,,x)\) and
\(\overline{G(\,\cdot\,,z)}\) on a large truncated inner exterior,
with little balls about both poles removed.
Both fields have zero inner trace. Equivalently retaining their
delta sources in the distributional formula, the volume pairing is
\[
 -G(z,x)+\overline{G(x,z)}=-2i\operatorname{Im}G(x,z),
\]
where Green reciprocity \(G(x,z)=G(z,x)\) is used.
At a large sphere the outgoing/incoming Wronskian tends to
\[
 -\frac{2ik}{16\pi^2}\int_{S^2}
             \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
\]
Each leading field coefficient is divided by \(4\pi\), which
accounts for \(16\pi^2\). Equating the two expressions gives (15).
The small spheres give exactly the displayed point-source terms;
there is no interior-frequency inverse.

Write \(G(x,z)=\Phi_k(x-z)+H_0(x,z)\).
On a compact fluid product, \(H_0\) is jointly smooth, including
the diagonal: it is the outgoing correction to the smooth
inner-wall datum \(-\Phi_k(y-z)\), whose pole stays a positive
distance from that wall; differentiate that datum and use the
fixed outgoing inverse and separated-set estimates from
ccec61f8b1a236b2. Also
\[
 \operatorname{Im}\Phi_k(x-z)
       =\frac{\sin(k|x-z|)}{4\pi|x-z|}
\]
is analytic at \(x=z\) by its power series in \(|x-z|^2\).
Thus \(H=\operatorname{Im}G\) is jointly smooth there.
The far-field kernel is jointly smooth in its bounded source
variable and angular variable, by the same outgoing representation.
Consequently (15) extends over the diagonal, together with all
derivatives.

Pairing the smooth identity (15) with
\(\overline\lambda\otimes\lambda\) proves the nonnegative equality
in (16). The same equality is meaningful for every distribution
on the compact wall; the tensor pairing is with a smooth kernel.
One can define its outgoing potential distributionally as the
free fundamental solution convolved with the ambient surface
distribution plus its smooth inner-Dirichlet correction.
Off the support its field and far field are the pairings in
(14) and (16). No boundary value of that singular field has
been multiplied by its source.

In fact strictness holds for every nonzero surface distribution
with support a proper closed subset \(S\) of \(\Gamma_+\).
We first pay the needed connectedness, using the original geometry.
The shell \(\Omega\) is connected. Given a point of it, take a path
in the connected open set \(G_-\) to a point outside a large ball.
Until its first exit from \(D_+\), the path is in \(\Omega\).
Immediately before that exit it enters a thin inner tubular collar
of \(\Gamma_+\). This collar lies in \(\Omega\) by the positive
gap and is connected because the complete outer boundary is connected.
Every shell point connects to this same collar, proving the claim.
Both \(\Omega\) and \(G_+\) are therefore path connected.
Since \(S\) is proper and closed, there is a source-free open patch
of \(\Gamma_+\), and a small ball across it joins these two domains
without meeting \(S\). Every remaining point of
\(\Gamma_+\setminus S\) lies in such a ball. Hence
\(G_-\setminus S\) is connected.

If the far field of \(Z_\lambda\) vanished, Rellich would make it
zero in \(G_+\), and elliptic regularity and analytic continuation
would make it zero throughout \(G_-\setminus S\). As a distribution
on \(G_-\) it would be supported on \(S\subset\Gamma_+\).
We show directly that such a distribution cannot have only a
surface single-layer source under \(L\).

In a small smooth Fermi chart \((y,t)\), the wall is \(t=0\) and
the scalar differential operator has the form
\[
 \partial_t^2+b(y,t)\partial_t+\Delta_{\Gamma_t}+k^2.
 \tag{26}
\]
Changing the density convention for distributions only changes
lower-order coefficients; the coefficient of \(\partial_t^2\)
stays 1 and the other second-order terms are tangential.
A distribution \(T\) supported on \(t=0\) is locally a finite sum
\[
 T=\sum_{j=0}^{m}T_j(y)\,\partial_t^j\delta(t) ,                 \tag{27}
\]
with tangential distribution coefficients \(T_j\).
To justify precisely the local form used here, take an order bound
\(m\) for \(T\) on a compact subchart and subtract from a test
function its Taylor polynomial in \(t\) of order \(m\), multiplied
by a fixed normal cutoff. The remainder has every normal derivative
through order \(m\) zero on the wall. Multiplying it by a cutoff
supported in \(|t|<\epsilon\) does not change its value under \(T\).
All derivatives through the total order \(m\) of that product
are \(O(\epsilon)\), by Taylor's remainder and the scaled cutoff.
The distributional order bound makes the value zero.
Thus \(T\) depends only on those normal Taylor coefficients,
which defines (27), with distributions in \(y\).
Its coefficients are unique by prescribing the individual normal
jets of test functions.

If \(T_m\ne0\) in a representation with maximal normal order,
(26) applied to (27) has coefficient \(T_m\) at
\(\partial_t^{m+2}\delta(t)\).
Multiplication by smooth coefficients can only lower a delta
derivative order; the first-order normal term has order at most
\(m+1\), and the tangential terms have order at most \(m\).
Consequently this top normal coefficient cannot cancel.
But the source
\(-\overline\lambda\,\delta_{\Gamma_+}\), expressed in these
coordinates, has normal order zero, even when its tangential
coefficient is an arbitrary distribution. Therefore the equation
\(LT=-\overline\lambda\,\delta_{\Gamma_+}\) forces \(T_m=0\).
Descending through the finite representation gives \(T=0\)
and then \(\lambda=0\). These local conclusions cover the compact
wall. The supposed zero far field of a nonzero \(\lambda\) is
impossible. This proves the strengthened strict positivity.

For a finite point jet there is also a useful principal-symbol
check of this conclusion. A nonzero point-supported potential
with highest polynomial \(Q(\xi)\) produces highest source
polynomial \(|\xi|^2Q(\xi)\). A tangential point source has
highest polynomial independent of the normal covariable.
The former has normal degree at least two and cannot equal the
latter. The normal-order proof above is its distributional
surface version and also covers zero curves and singular strata.
It does not apply to arbitrary ambient sources containing normal
derivatives of order two, which are not surface single layers.

Finally the complete Green reciprocity asymptotic in
ccec61f8b1a236b2 is
\(\Psi(-d,x)=U(x)\). Its proof expands a distant pole
\(\Phi_k(x+Rd)\) and applies the fixed outgoing inverse to
its boundary correction; it holds with every fixed derivative
on compact fluid source sets. Restricting to the analytic
outer wall and pairing any tangential distribution gives
\[
 \mathcal F_\lambda(-d)
       =\langle\overline\lambda,U|_{\Gamma_+}\rangle=0 .
\]
The entire trace is zero, so every tangential jet is zero.
This proves the angular zero and shows explicitly why it
coexists with the strictly positive full angular norm.

## 7. Full-shell comparison and retained physical directions

Every \(e\in E_{\mathbb C}\) is smooth up to both original
walls, including at any resonant multiplicity, by the regularity
already carried in ccec61f8b1a236b2. For smooth \(h\), apply
the bilinear Green formula to \(v_h\) and \(e\) on the whole
shell. Both solve \(L=0\), and \(e\) has zero value on both
walls. The shell normals are \(\nu_+\) and \(-\nu_-\), hence
\[
 0=\int_{\Gamma_+}(Vh)r_e
           -\int_{\Gamma_-}(-hq)q_e .
\]
This is (17), with its sign. Approximation of real \(L^2\)
sources by smooth sources extends the identity to (1):
the outer traces converge smoothly and the inner integral
converges by Cauchy–Schwarz. No \(H^1\) trace for a general
\(L^2\) source is used.

Extend \(e\) by zero from \(\Omega\) to \(G_+\).
It has zero Dirichlet trace on \(\Gamma_-\), belongs locally
to \(H^1\), vanishes near infinity, and
\[
 L(e\,1_\Omega)=-r_e\,\delta_{\Gamma_+}
       \quad\hbox{in }G_- .
\]
The negative sign is the exterior-minus-shell normal jump.
Outgoing uniqueness identifies it with
\(\int_{\Gamma_+}G(\,\cdot\,,x)r_e(x)\,dS_x\).
Thus its full far field is zero. This uses every
\(e\in E_{\mathbb C}\), not only the subspace satisfying
adjoint phase constraints.
Linearity of the distributional far-field map and (16)
give (18), including its strengthened proper-support scope.
All mixed radiation pairings with a shell density vanish,
so no choice of a full-shell correction can remove the
positive quadratic norm of a nonzero jet or zero-stratum probe.

For a lifted source, substitute \(Vh=-g_hr\) in (17).
Taking \(e=U\) and \(e=\overline U\) retains the two physical
identities stated. The latter is the forced mode already
present in the accepted proposition; it is not a new
positivity obstruction.

Fact ccec61f8b1a236b2 gives the exact common translations
and axial rotations (19), with their smooth matching speeds.
Part 2 therefore places them in \(\mathcal M\), and their
outer speeds are analytic by part 1. Every functional (5)
annihilates their outer traces \(-rg\). Equation (25) proves
both identities in (20). They apply to finite sums of
jet tests annihilating real multiplication by \(r\), not to
an arbitrary finite-jet functional.
The physical adjoint mode \(\lambda=ir\) is the density
of \(e=-i\overline U\), so it is retained in the same
nonradiating shell construction.

## 8. The precise physical gap after these calculations

The full inner-source condition has now been computed twice:
by finite real jet cokernels in (6), and by the actual
primitive-divisor contour remainders in (11). Their common
zero set is exactly the smooth lifting domain. This
establishes neither that those equations follow from
\(Ah=0\) for every smooth physical speed, nor that they
fail for any such speed in an actual matching pair.
The exact unproved inclusion is the one in (12), or
the stronger \(L^2\) version (13).

The three tested possible payments do not supply that
inclusion in the present proof.

First, (17) is an operator identity for every complete
source \(h\); it is available before divisibility is
imposed. After inserting local decompositions (10)
and a smooth partition, it gives finitely many
linear pairings of the remainders and the quotient
terms against the complete \(r_e\), with the retained
inner source on the right. It does not give the
vanishing of each remainder function. No independence
of the remainders from the actual source is assumed.

Second, even the whole finite shell space gives only
nonradiating densities. Equation (18) proves that it
cannot cancel the radiation carried by a nonzero
finite-jet test, including a genuine divisor test
from (24). This is a proved limitation of that proposed
correction, not a physical counterexample.

Third, radiation positivity yields the nonzero
quantity (16), not its required vanishing. Indeed
positivity alone does not even distinguish a divisor
test from a jet consequence of the phase equation:
both kinds of nonzero tangential point probes
radiate. One must still connect their complete
inner kernels to the actual phase-compatible source
space as in (12). No singular boundary self-energy
may be substituted for this missing connection.

For comparison, every nonzero common translation
already has positive derivative radiation despite
being in the smooth matching domain. Its far field
is \(ik((d-\theta)\cdot b)F(\theta)\), by the accepted
fact. The common \(F\) is not identically zero:
zero \(F\) would make the scattered field zero
outside, hence \(U=p\), which cannot vanish on a
nonempty boundary. A nonzero continuous \(F\) is
nonzero on an angular open set, on which the
nontrivial affine linear function
\((d-\theta)\cdot b\) cannot vanish identically.
Thus that derivative norm is strictly positive.
There is no valid zero-flux premise on all matching
controls.

These conclusions keep the actual fixed plane,
both complete original walls, full Green response,
all shell modes, all critical strata, and the
separate full distributional transpose. No new
physical illumination, obstacle, equal-data path,
or target counterpair has been constructed.
Even complete local lifting would leave the
full adjoint/global uniqueness implication open.

## intuition
Actual analytic source traces admit fixed contour division on a closed compatible domain. Primitive-divisor failures are exact inner-source moments. Their singular adjoint probes have a positive imaginary-Green radiation form whenever their support is a proper part of the original connected outer wall, which no full-shell nonradiating correction can remove. Automatic lifting of the actual phase kernel and original-pair uniqueness remain open.

exec
/bin/bash -lc 'cat ../fact_graph/facts/0432438feecbf0d8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 0432438feecbf0d8
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [9777c4cd61c4e2fd, ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual regular-divisor source layers and limitations of signed energy tests

Fix k>0 and d in S^2, before choosing obstacles, and use the single
incident plane p(x)=exp(ik d dot x) with coefficient one. Let D_- and
D_+ be nonempty bounded open subsets of R^3 with complete smooth
embedded one-sided boundaries Gamma_- and Gamma_+. Each material,
complete boundary and own exterior G_±=R^3 minus closure(D_±) is
connected, and closure(D_-) is compactly contained in D_+.
Let U_±=p+s_± be their sound-soft total fields, with outgoing s_± and
equal complete complex far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Put U=U_-, Omega=D_+ minus closure(D_-), and L=Delta+k^2.
The material-outward normals are nu_±, and q=partial_nu- U,
r=partial_nu+ U. In particular U=0 on both original walls.

Let G(z,x) be the outgoing Dirichlet Green function of G_-, normalized
by L_z G(z,x)=-delta_x, and set P(x,y)=partial_nu_y G(x,y) for
y in Gamma_-. For real h in L^2(Gamma_-), define away from Gamma_-

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=Vh=v_h|Gamma+,  Ah=Im(conjugate(r)w_h),  B(h,g)=w_h+rg.

For smooth real h, v_h is the actual outgoing shape derivative with
complete inner trace -hq. The separated integral, rather than an
unasserted H^1 inner trace, defines it for general L^2 h.
All L^2 spaces use surface area. Set
H=ker A in real L^2 and H0=closure_L2(H intersect C-infinity_R).
These spaces are not assumed equal. The analytic-source and control
properties used below are the precise conclusions of facts
9777c4cd61c4e2fd and ccec61f8b1a236b2.

Assume an actual outer-wall analytic chart x=x(s,t) has a neighborhood
of a compact rectangle on which

 r(s,t)=rho(s,t)r0(s,t),  rho(s,t)=e(s,t)t^m,

where m is an integer at least one, e is a nowhere-zero real analytic
function, and r0 is a nowhere-zero complex-valued real analytic
function. The curve t=0 is a regular real divisor of this actual r.
This is an additional local hypothesis, not an assertion about every
zero of r. Fixed smaller rectangles may be used below.
For h in H put c_h=w_h/r0; it is real analytic.
For epsilon>0 define on the complete outer wall

 f_epsilon=epsilon^2/(epsilon^2+|r|^2),
 g_epsilon=-Re(conjugate(r)w_h)/(epsilon^2+|r|^2),
 E_epsilon=B(h,g_epsilon)=f_epsilon w_h  (h in H).

Every g_epsilon is a real smooth outer velocity. No uniform bound on
its norm or deformation interval is assumed. Let D=partial_t,
g_ab=partial_a x dot partial_b x, g^{ab}=(g_ab)^(-1), and
J=sqrt(det g_ab), where a,b range over s,t. Let chi be a real smooth
cutoff supported in the chart, equal to one on a smaller rectangle
meeting t=0. Define

 N_epsilon(h)=integral chi^2 J |D^m E_epsilon|^2 dsdt,
 c_j(s)=D^j c_h(s,0)/j!,
 M_j(s,y)=D^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!,
 N_j(s,y)=D^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!.

Re and Im act on real chart variables before holomorphic
complexification; all reciprocal-unit derivatives are included.
The following is one local source-layer and energy-test proposition.

1. Exact source layers and both energy transpose terms.

For all h in H the entire phase equation gives

 integral_Gamma- h(y)Im[q(y)P(x(s,t),y)/r0(s,t)]dS_y=0,
 integral h N_j(s,.)=0,  c_j(s)=-integral h M_j(s,.).

Put delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|^2, and for
0<=ell<=m and A>0 set

 I_(m,ell)(A)=integral_R |partial_u^m[u^ell/(1+A u^(2m))]|^2 du.

This number is finite and positive. On the actual source subspace of
H where c_j vanishes identically on the chart for every j<ell,

 delta^(2m-2ell-1) N_epsilon(h)
  -> integral chi(s,0)^2 J(s,0)|r0(s,0)|^2 I_(m,ell)(A_*(s))
                    [integral_Gamma- h(y)M_ell(s,y)dS_y]^2 ds.

Convergence is uniform on its L^2 unit ball. If the first nonzero
coefficient of a fixed actual source has order ell<m and
chi(s,0)c_ell(s) is not identically zero, then for small epsilon
N_epsilon(h)>=C_h epsilon^((2ell-2m+1)/m) with C_h>0.
If all c_j for j<m vanish, then on each fixed smaller rectangle

 ||E_epsilon||_H^m <= C epsilon^(1/(2m))||h||_L2,

where H^m uses the induced metric, equivalently all coordinate
derivatives through order m. Consequently, for each fixed actual h,
an o(epsilon^(-1/(2m))) bound for ||D^m E_epsilon|| on every smaller
rectangle would force c_h to be divisible by rho in real analytic
functions. No such bound on all H or all smooth H is asserted.

The norm is the complete real quadratic source form

 N_epsilon(h)=integral_Gamma- integral_Gamma- h(y)h(z)
                                   M_epsilon(y,z)dS_y dS_z,
 P_epsilon,m(s,t;y)=sum_(j=0)^m binom(m,j)(D^j f_epsilon)
                                           D^(m-j)P(x(s,t),y),
 M_epsilon(y,z)=Re{q(y)conjugate(q(z)) integral chi^2 J
                 P_epsilon,m(s,t;y)conjugate(P_epsilon,m(s,t;z))dsdt}.

For a complex smooth multiplier lambda, or a tangential distribution,
define Z_lambda(z)=<conjugate(lambda(x)),G(z,x)> on the complete outer
wall, K_lambda=Re(q partial_nu- Z_lambda), and
C_lambda=Re(r conjugate(lambda)). Distribution pairings are complex
linear in the test function. Extend by zero the smooth multiplier

 lambda_epsilon=(-1)^m J^(-1)D^m[J chi^2 D^m E_epsilon].

Then

 N_epsilon=-integral_Gamma- h K_(lambda_epsilon)
                       +integral_Gamma+ g_epsilon C_(lambda_epsilon)
           =-integral_Gamma- h K_(f_epsilon lambda_epsilon).

Neither K_lambda=0 nor C_lambda=0 is assumed for this multiplier.

2. Complete signed energy identity.

Use shell-side Fermi coordinates
X(s,t,n)=x(s,t)+n nu_+(x(s,t)) for -a<n<=0, with a>0 smaller than the
wall gap and tubular radius. Now g_ab,g^{ab},J_n are the actual metric,
inverse metric and surface density at n=constant. Put
b_geom=partial_n log J_n and beta^b=J_n^(-1)partial_a(J_n g^{ab}), so

 L=partial_n^2+b_geom partial_n+g^{ab}partial_a partial_b
                                              +beta^b partial_b+k^2.

Extend f_epsilon constantly in n. Choose real smooth eta(n), gamma(n)
equal to one near zero and zero near -a, with gamma>=0, and set
alpha=eta chi, p_der=m-1, z=D^p_der(f_epsilon v_h), and
phi_epsilon=alpha z. Extend phi by zero outside this chart in the
complete Omega. Its exact forcing F_epsilon=L phi_epsilon is

 F_epsilon=alpha{D^p_der[(Delta f_epsilon)v_h
                         +2g^{ab}(f_epsilon)_a(v_h)_b]
                        +[L,D^p_der](f_epsilon v_h)}
          +2[alpha_n z_n+g^{ab}alpha_a z_b]+(Delta alpha)z,
 [L,D^p_der]u=-sum_(j=1)^p_der binom(p_der,j){
       (D^j b_geom)partial_n D^(p_der-j)u
      +(D^j g^{ab})partial_a partial_b D^(p_der-j)u
      +(D^j beta^b)partial_b D^(p_der-j)u}.

The empty sum is zero. Delta is the actual Euclidean Laplacian in
these coordinates. In particular Delta f=g^{ab}f_ab+beta^b f_b and
Delta alpha=alpha_nn+b_geom alpha_n+g^{ab}alpha_ab+beta^b alpha_b.
Every unit, denominator, cutoff and metric derivative is retained.
Equivalently,

 F_epsilon(X)=-integral_Gamma- h(y)q(y)
                    L_X{alpha D^p_der[f_epsilon P(X,y)]}dS_y.

Write zeta_h=partial_nu+ v_h=-integral_Gamma- hq partial_nu_x P.
At n=0, phi=chi D^p_der E_epsilon and
phi_n=chi D^p_der(f_epsilon zeta_h).
For the vector field gamma(n)nu_+, extended by zero, the full-shell
Rellich identity is

 integral_Gamma+ (|phi_n|^2-|grad_Gamma phi|^2+k^2|phi|^2)
                         =integral_Omega R_epsilon dV,
 R_epsilon=2gamma Re(F_epsilon conjugate(phi_n))
       +(gamma'-b_geom gamma)|phi_n|^2
       -[gamma partial_n g^{ab}+(gamma'+b_geom gamma)g^{ab}]
                                         Re(phi_a conjugate(phi_b))
       +(gamma'+b_geom gamma)k^2|phi|^2.

The inner flux is zero because the test vanishes near that wall.
The integration domain and inner source remain complete.

Set a_h(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)) and
C_m(s)=I_(m,0)(A_*(s)). For each actual h, uniformly for bounded
L^2 source norm on this fixed collar,

 delta^(2m-1) integral R_epsilon(s,t,n)J_n(s,t)dt
   -> -C_m(s)partial_n[J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_h(s,n)|^2]

in L^1(ds dn). In particular

 delta^(2m-1) integral_Omega R_epsilon dV
   -> -integral C_m(s)J(s,0)g^{tt}(s,0)chi(s,0)^2
                       |r0(s,0)|^2 [integral h M_0(s,.)]^2 ds.

This is exactly the leading limit of the negative tangential outer
flux. It repeats that actual source quadratic on both sides of the
identity and does not set it equal to zero.

3. Limitation witnessed by actual translations.

For every actual regular-divisor chart of the stated kind there are
allowed cutoffs and a nonzero constant real vector b such that the
fixed actual translation control h_b=b dot nu_- (rescaled to L^2 norm
one if desired) has

 v_b=ik(d dot b)U-b dot grad U,  w_b=-r(b dot nu_+).

All its boundary divisor remainders vanish, and its local H^m matching
error has the decay in part 1. Nevertheless for this SAME control,

 liminf_(epsilon->0) delta^(2m-1)integral_Omega |R_epsilon[v_b]|dV>0.

That absolute integral diverges at least as epsilon^((1-2m)/m),
although the signed leading integral is zero. This is a conditional
limitation of this absolute estimate, not a construction of a matching
pair or a nonliftable source.

4. Divisor transpose tests and the actual normal source.

For fixed s and 0<=j<m let T_j f=D^j[f(x(s,t))]_(t=0)/j! and set

 Z_j(z;s)=T_j[G(z,x)/r0(x)],
 Y_j(z;s)=T_j[partial_nu_x G(z,x)/r0(x)].

The actual normal vector and reciprocal unit are differentiated.
Then M_j=Re(q partial_nu- Z_j), N_j=Im(q partial_nu- Z_j).
Define lambda_j by conjugate(lambda_j)=r0^(-1)T_j, with
<r0^(-1)T_j,f>=T_j(f/r0). One has

 C_(lambda_j)=rho T_j=0,  K_(lambda_j)=M_j,
 C_(i lambda_j)=0,        K_(i lambda_j)=N_j.

A joint transpose multiplier requires BOTH K_lambda=0 on the complete
inner wall and C_lambda=0 on the complete outer wall.
The wanted boundary source conclusion is M_j perpendicular to H0;
it is not asserted or replaced by M_j=0.
Locally lambda_j cannot be a distributional limit of L^2 multipliers
with C_lambda=0: those satisfy Re(r0 conjugate(lambda))=0, whereas
Re(r0 conjugate(lambda_j))=T_j.

Extend r0 constantly in n and write z_h=v_h/r0=a_h^0+i b_h^0,
omega_a=(partial_a r0)/r0, W=(Delta_(Gamma_n) r0)/r0. Its equation is

 (z_h)_nn+b_geom(z_h)_n+Delta_(Gamma_n)z_h+k^2 z_h
                         +2g^{ab}omega_a(z_h)_b+W z_h=0.

At n=0 its real and imaginary equations retain

 (b_h^0)_nn+b_geom(b_h^0)_n
        =-2g^{ab}Im(omega_a)partial_b c_h-Im(W)c_h,
 (b_h^0)_n=-integral_Gamma- h Im[q partial_nu_x P/r0],
 (a_h^0)_nn+b_geom(a_h^0)_n
        =-Delta_Gamma c_h-k^2 c_h
                     -2g^{ab}Re(omega_a)partial_b c_h-Re(W)c_h.

For a constant translation vector b, put b_n=b dot nu_+,
b_T=b-b_n nu_+, and H_geom=b_geom(s,t,0). Its exact normal trace is

 zeta_b/r0=ik(d dot b)rho+H_geom b_n rho
                  -b_T dot grad_Gamma rho
                  -rho b_T dot (grad_Gamma r0/r0).

In particular the complete normal-jet source moment of order m-1 is

 -integral_Gamma- (b dot nu_-)q partial_nu- Y_(m-1)
                      =-m e(s,0)b_T dot grad_Gamma t.

It is real and nonzero at a curve point for a suitable constant b,
although every target BOUNDARY moment M_j for that translation is zero.
Moreover every nonempty open subchart contains a point and an actual
translation with

 Im(zeta_b/r0)=rho[k d dot b-b_T dot Im(grad_Gamma r0/r0)] !=0.

Thus real outer boundary phase for actual matching controls does not
in general extend as real v_b/r0 through an open collar.

5. Scope of the remaining source and global questions.

Every identity retains the same complete hqP source. For every u in
the full shell eigenspace {u in H_0^1(Omega;C):Lu=0}, put
q_u=partial_nu- u, r_u=partial_nu+ u. One still has

 integral_Gamma+ g_epsilon r r_u
        =integral_Gamma- hq q_u+integral_Gamma+ E_epsilon r_u.

Both u=U and u=conjugate(U) are retained. Common translations and
axial rotations about an axis parallel to d annihilate the boundary
divisor remainders; they are not asserted to span H or H0.
The unpaid regular-chart source conclusion is

 integral_Gamma- h(y)M_j(s,y)dS_y=0
              for every h in H0, every j<m, and the entire s interval.

At arbitrary zero strata the endpoint remains the complete analytic
primitive-divisor remainder criterion of fact 9777c4cd61c4e2fd, with
all factors, multiplicities and analytic coefficient functions.
The proof recalls its full contour source formula; the regular-chart
calculation does not claim to treat every singular or isolated zero.
No uniform derivative bound on all phase controls, automatic lifting,
equal-data path, exclusion of an isolated original pair, or general
N/X/CB/SC uniqueness theorem is asserted.

## proof
# Complete proof of the regular-divisor source-layer and energy-test proposition

This submission uses exactly the accepted facts 9777c4cd61c4e2fd and
ccec61f8b1a236b2. No new external theorem is imported. The historical
source-scope and version labels in the following preserved N11 v2 body
record its authoring round; they are not a claim about this submission's
service status. Every mathematical line of that entire body is retained.
References in it to MAIN18 identify the calculation being checked; the
calculation, source bounds, limits, metric identity and actual-control
tests are proved here and do not use that unverified advice as a premise.
The proof's b in its Fermi operator is b_geom in the statement; its
b_vec or translation b is the constant real translation vector. These
local names designate different objects. Its section numbers are internal
equation locators, not undeclared external results.

# Differentiated physical energy at a regular divisor

AUTHOR DERIVATION v2 — UNVERIFIED. max, controlled round11, same project
and stage20261011T061631Z. No fact_submit turn is allocated or used.
This is one coherent source/norm/energy calculation, not a replacement
or resubmission of accepted9777c4cd61c4e2fd or ccec61f8b1a236b2.
The prior round10 bodies remain unchanged. MAIN18 is checked below,
not used as an accepted premise. General N/X/CB/SC remain OPEN.

The outcome is a concrete failure of one proposed energy-estimation
step, together with the exact actual-source term still requiring a
bound. No nonliftable source or original matching pair is constructed.

## 1. Original objects, regular chart, and the claimed producer

Fix k>0 and d in S2 before the obstacles and use only the incident
plane p(x)=exp(ik d.x), with coefficient one. Suppose the original
strictly nested CB pair D_- compactly contained in D_+ has equal
complete complex FF4 far fields. Both complete original smooth
one-sided boundaries Gamma_-/Gamma_+, their materials and their own
exteriors are connected. Keep the complete shell
Omega=D_+ minus closure(D_-), every shell mode, and the original
physical total field U=U_-; U=0 on both walls. The normals nu_-/nu_+
point out of their respective materials. Write

  L=Delta+k²,  q=partial_nu- U,  r=partial_nu+ U.

Let G(z,x) be the outgoing inner-exterior Dirichlet Green function,
L_z G(z,x)=-delta_x, and P(x,y)=partial_nu_y G(x,y). The accepted
facts supply, for real smooth h,

  v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
  w_h=Vh=v_h|Gamma+,  Ah=Im(bar(r)w_h),  B(h,g)=w_h+r g.       (1.1)

They also supply the separated-kernel extension for real L2 h,
the full real/distributional transpose, outer analyticity, and uniform
analytic source bounds. An L2 source is not assigned an inner H1 trace.
Set H=ker A in real L2 and
H0=closure_L2(H intersect C-infinity_R). These remain distinct.

On the ACTUAL regular divisor chart under investigation suppose

  x=x(s,t),  r=rho r0,  rho=e(s,t)t^m,  m>=1,                 (1.2)

where e is a nonzero real analytic unit and r0 is complex real-analytic
and nowhere zero on a compact rectangle. This is a conditional chart
of the original r, not an assertion that it occurs or a substituted
global model. The real zero curve is t=0. In this file "transverse jet"
means differentiation in t within Gamma_+; "normal jet" means
differentiation in the material normal nu_+.

For every actual h in H, accepted9777 gives

  w_h=r0 c_h,                 c_h real analytic.             (1.3)

All estimates below on such a chart may shrink it by fixed amounts
independent of h. Since r0 is nonzero, c_h=w_h/r0 and all its fixed
derivatives there have bounds C_N||h||_L2.

For the SAME h define on the complete outer wall

  Q=|r|², d_epsilon=epsilon²+Q, f_epsilon=epsilon²/d_epsilon,
  g_epsilon=-Re(bar(r)w_h)/d_epsilon,
  E_epsilon=B(h,g_epsilon)=f_epsilon w_h,  h in H.            (1.4)

The last equality follows from
E_epsilon=(epsilon² w_h+i r Ah)/d_epsilon, before imposing Ah=0.
Each g_epsilon is real and smooth and is an actual allowed outer
shape velocity. Its norm and deformation interval need not be uniform.

The desired producer is a uniform bound, preferably a positive power
of epsilon, on partial_t^m E_epsilon for smooth h in H with
||h||_L2<=1. Sections2--3 identify its full source content.
Sections4--6 perform the differentiated physical energy test.
Section7 directly tests the remaining point/transverse/normal jets.

## 2. Complete differentiation and the source quadratic form

Let g_ab=partial_a x.partial_b x, g^{ab} its inverse, and
J=sqrt(det g_ab)>0, with a,b in {s,t}. These are the ACTUAL metric
coefficients. Choose a real smooth cutoff chi compactly supported
in the chart, equal to1 on a smaller rectangle meeting t=0.
Write D=partial_t and

  N_epsilon(h)=integral chi² J |D^m E_epsilon|² dsdt.          (2.1)

No coefficient derivative is omitted in the following recurrences.
For a multi-index alpha in (s,t), put f_alpha=partial^alpha f_epsilon.
Then

  f_0=epsilon²/d_epsilon,
  f_alpha=-d_epsilon^(-1)
        sum_(0<beta<=alpha) binom(alpha,beta) Q_beta
                                      f_(alpha-beta),       (2.2)

where

  Q_alpha=sum_(alpha1+alpha2+alpha3+alpha4=alpha)
     multinomial(alpha;alpha1,alpha2,alpha3,alpha4)
     rho_alpha1 rho_alpha2 (r0)_alpha3 (bar r0)_alpha4.        (2.3)

Here Q=rho² r0 bar(r0); all conjugations are on real chart variables.
For rho=e t^m,

  partial_s^a partial_t^j rho
    =sum_(l=0)^min(j,m) binom(j,l) m!/(m-l)!
                    t^(m-l) partial_s^a partial_t^(j-l)e.    (2.4)

Thus derivatives of the actual unit e and both components of r0,
including cross terms, are present. Recurrence (2.2) is obtained by
differentiating d_epsilon f_epsilon=epsilon²; it is valid at t=0.
For example f_t=-epsilon² Q_t/d_epsilon² and
f_tt=2epsilon² Q_t²/d_epsilon³-epsilon² Q_tt/d_epsilon².

The full differentiated source is

  D^m E_epsilon(s,t)
    =-integral_Gamma- h(y)q(y) P_epsilon,m(s,t;y)dS_y,
  P_epsilon,m=sum_(j=0)^m binom(m,j) f_(0,j)
                                     D^(m-j)P(x(s,t),y).    (2.5)

All derivatives of the chart map in D^j P are included by composition
with the displayed x(s,t). No q component is replaced by a free load.
Consequently (2.1) is the exact real quadratic source form

  N_epsilon(h)=integral_Gamma- integral_Gamma- h(y)h(z)
                         M_epsilon(y,z)dS_y dS_z,
  M_epsilon(y,z)=Re{q(y)bar(q(z))
       integral chi² J P_epsilon,m(s,t;y)
                         bar(P_epsilon,m(s,t;z)) dsdt}.      (2.6)

This positive semidefinite form is evaluated only on the actual h.
It is not positivity of a mixed stress, nor an independent choice of
any of its source coefficients.

There is also an exact integration-by-parts/Green version. Extend by
zero outside the chart the smooth function

  lambda_epsilon=(-1)^m J^(-1)
                 D^m[J chi² D^m E_epsilon].                (2.7)

Thus every derivative of J and chi in this formal adjoint is retained.
For example the D^m numerator is
sum_(a+b+c=m) multinomial(m;a,b,c)(D^a J)(D^b chi²)
D^(m+c)E_epsilon. There are no edge terms because chi is compactly
supported. The actual Green transpose from ccec gives

  N_epsilon
    =-integral_Gamma- h K_(lambda_epsilon)
                         +integral_Gamma+ g_epsilon C_(lambda_epsilon)
    =-integral_Gamma- h K_(f_epsilon lambda_epsilon),        (2.8)
  K_lambda=Re(q partial_nu- Z_lambda),
  C_lambda=Re(r bar(lambda)),
  Z_lambda(z)=integral_Gamma+ G(z,x)bar(lambda(x))dS_x.

The second equality uses E_epsilon=f_epsilon w_h with real f_epsilon.
The complete outer term in the first equality has not disappeared
by the phase equation. In general neither C_(lambda_epsilon)=0 nor
C_(f_epsilon lambda_epsilon)=0 holds. Imposing also K_lambda=0 would be
an additional transpose condition, not a consequence of choosing an
energy test. Formula (2.8) names the exact signed physical pairing
that a derivative-energy estimate would have to bound.

## 3. Uniform source-layer calculation and check of MAIN18

Take real components BEFORE any holomorphic extension, and define
the two complete original-source kernels

  M_j(s,y)=(1/j!) D^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0),
  N_j(s,y)=(1/j!) D^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0).     (3.1)

Derivatives of r0^(-1) are part of these kernels. Explicitly, if
u=1/r0, then u_0=1/r0 and
u_alpha=-r0^(-1)sum_(0<beta<=alpha)binom(alpha,beta)
(r0)_beta u_(alpha-beta). In (3.1) one uses the product sum
D^j(uP)=sum_a binom(j,a)(D^a u)(D^(j-a)P).
Thus q, both phase components, and all inverse-unit derivatives stay.

For h in H the ENTIRE local phase equation is

  integral_Gamma- h(y)Im[q(y)P(x(s,t),y)/r0(s,t)]dS_y=0.     (3.2)

Indeed Ah=-rho |r0|² times that integral. Cancel the nonzero analytic
factor as a germ and then continue on the real chart. In particular
every s and t derivative of (3.2) is zero. Define

  c_j(s)=(1/j!)D^j c_h(s,0)
        =-integral_Gamma- h(y)M_j(s,y)dS_y.                 (3.3)

Equation (3.2) gives the corresponding N_j moments, not the M_j
moments. This distinction does not assert that an M_j moment is
actually nonzero on H.

Here is a quantitative version that retains the source family.
Put delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|²>0, and

  I_(m,l)(A)=integral_R
      |partial_u^m[u^l/(1+A u^(2m))]|² du,   0<=l<=m.       (3.4)

This is finite and strictly positive. The rational function is not a
polynomial of degree<m; its m-th derivative cannot vanish identically.
At infinity that derivative is O(|u|^(l-3m)), including l=m.

For 0<=l<=m restrict, if needed, to the ACTUAL sources whose coefficient
functions c_j vanish identically for j<l on this chart. No existence of
a source with c_l nonzero is assumed. Taylor's integral formula then
writes c_h=t^l beta_h with bounds for every fixed derivative of beta_h
by C||h||_L2 on a smaller rectangle. For l=0 this just says beta_h=c_h.
The exact rescaled expression is

  delta^(m-l)D^m E_epsilon(s,delta u)
   =partial_u^m[
       u^l r0(s,delta u)beta_h(s,delta u)
        /(1+|e(s,delta u)r0(s,delta u)|² u^(2m))].            (3.5)

On each fixed bounded u interval this tends uniformly to
r0(s,0)c_l(s) partial_u^m[u^l/(1+A_*(s)u^(2m))].
The convergence is uniform for ||h||_L2<=1 in the specified actual
source subspace.

We give the tail justification, so no assertion rests on convergence
on expanding intervals. Let A(s,t)=|e r0|². It has a positive lower
bound, and all required derivatives are bounded. For |u|>=1 within
the rescaled chart, the product rule and (2.2) give

  |partial_u^a(1+A(s,delta u)u^(2m))^(-1)|
                                  <=C_a |u|^(-2m-a).      (3.6)

Every derivative of A(s,delta u) costs delta; delta|u| is bounded
on the fixed chart, which pays each lost power of u. The same
observation gives
|partial_u^b[r0(s,delta u)beta_h(s,delta u)]|
<=C_b||h|| |u|^(-b). Applying the product rule to u^l proves that
the absolute value of (3.5) is bounded by
C||h||(1+|u|)^(l-3m), uniformly in epsilon. This square is integrable.
For |u|<=1 the uniform bound follows directly from (2.2).
These estimates also apply after the finitely many s derivatives
used below.

Dominated convergence, or a fixed tail followed by uniform convergence
on its complement, now proves

  delta^(2m-2l-1) N_epsilon(h)
   -> integral chi(s,0)² J(s,0)|r0(s,0)|²
                       c_l(s)² I_(m,l)(A_*(s)) ds.         (3.7)

The convergence of these quadratic forms is uniform on the unit ball
of the indicated actual source subspace. This is more than a freely
prescribed-trace rescaling: substitution of (3.3) makes the limit

  integral chi(s,0)² J(s,0)|r0(s,0)|² I_(m,l)(A_*(s))
          [integral_Gamma- h(y)M_l(s,y)dS_y]² ds.           (3.8)

Every source is the SAME h and the full original qP appears twice.
No sign of h or missing source component was assumed.

If a fixed actual source has a first nonzero coefficient l<m, shrink
the s interval until its magnitude is bounded below. Formula (3.7)
gives N_epsilon>=c epsilon^((2l-2m+1)/m). This checks MAIN18's divergent
lower bound. If all j<m coefficients vanish, take l=m in (3.5)--(3.6)
and apply the same bounds to mixed derivatives of total order<=m.
They give

  ||E_epsilon||_H^m(smaller chart)
                 <=C epsilon^(1/(2m))||h||_L2              (3.9)

on that locally divisible source subspace. This does not require
asserting global membership in the smooth lifting domain.
The real-coordinate and metric Sobolev norms are equivalent on the
fixed compact chart, since their smooth coefficient matrices and
inverses are bounded.

Thus MAIN18's fixed-source criterion and exponents are correct at
author level, with no amendment to round10. Even the weaker bound
||D^m E_epsilon||=o(epsilon^(-1/(2m))) would force local divisibility:
the least divergent possible nonzero coefficient is l=m-1.
But none of (3.7)--(3.9) proves that bound on all of H intersect smooth.
The actual producer still needs to kill (3.8). Continuity of each
source kernel would extend a proved vanishing on smooth H to H0,
not automatically to H.

## 4. Complete differentiated PDE, including the collar metric

Use shell-side Fermi coordinates

  X(s,t,n)=x(s,t)+n nu_+(x(s,t)),        -a<n<=0,

with a fixed positive a smaller than the original wall gap. The collar
is a place for a TEST; the integration domain below is the COMPLETE
Omega. Write g_ab(s,t,n), g^{ab}(s,t,n), J_n=sqrt(det g_ab),
b=partial_n log J_n, and

  beta^b=J_n^(-1)partial_a(J_n g^{ab}).

The exact scalar operator is

  L=partial_n²+b partial_n+g^{ab}partial_a partial_b
                         +beta^b partial_b+k².             (4.1)

All metric derivatives below are of these actual functions.
They can equivalently be generated by
partial_t^j(g^{-1})=-g^{-1}sum_(l=1)^j binom(j,l)
(partial_t^l g)partial_t^(j-l)(g^{-1}), and
partial_a log J_n=(1/2)tr(g^{-1}partial_a g).
Thus derivatives of the inverse, determinant and beta coefficients
are not treated as constants.

Extend f_epsilon(s,t) constantly in n. Let p_der=m-1,
eta(n)=1 near0 and zero near -a, and alpha(s,t,n)=eta(n)chi(s,t).
Put

  phi_epsilon=alpha D^p_der(f_epsilon v_h).                (4.2)

The cutoff is smooth, supported inside the displayed collar chart,
and identically zero near the COMPLETE inner wall. Set z=D^p_der(fv).
The complete forcing is

  F_epsilon=L phi_epsilon
    =alpha{D^p_der[(Delta f)v_h+2g^{ab}f_a(v_h)_b]
                             +[L,D^p_der](f v_h)}
       +2[alpha_n z_n+g^{ab}alpha_a z_b]+(Delta alpha)z,    (4.3)
  Delta f=g^{ab}f_ab+beta^b f_b,
  Delta alpha=alpha_nn+b alpha_n+g^{ab}alpha_ab+beta^b alpha_b,
  [L,D^p_der]u
    =-sum_(j=1)^p_der binom(p_der,j){
        (D^j b)partial_n D^(p_der-j)u
       +(D^j g^{ab})partial_a partial_b D^(p_der-j)u
       +(D^j beta^b)partial_b D^(p_der-j)u}.                (4.4)

For p_der=0 the sum is empty. The signs in (4.4) follow by expanding
D^p_der(b partial_n u), and the same product rule for the other variable
coefficients. All outer-cutoff and normal-cutoff derivatives in (4.3)
are retained. The first D^p_der block, for example, is exactly

  sum_(j+l+v=p_der) multinomial(p_der;j,l,v){
   (D^j g^{ab})(D^l f_ab)(D^v v_h)
   +(D^j beta^b)(D^l f_b)(D^v v_h)
   +2(D^j g^{ab})(D^l f_a)(D^v (v_h)_b)}.                  (4.5)

Equations (2.2)--(2.4) provide every denominator/rho/r0 derivative in
this expression and in (4.4). In particular the term
alpha g^{tt}(D^(m+1)f)v_h is present in the highest transverse order.
It is not removed by Ah=0.

There is an exact full-source form for ALL these terms:

  phi_epsilon(X)=-integral_Gamma- h(y)q(y)
                  alpha D^p_der[f_epsilon P(X,y)]dS_y,
  F_epsilon(X)=-integral_Gamma- h(y)q(y)
                    L_X{alpha D^p_der[f_epsilon P(X,y)]}dS_y. (4.6)

No boundary integral was truncated in y. Every original qP component
enters the volume forcing, not just a selected leading moment.
At the actual outer wall,

  phi_epsilon=chi D^p_der E_epsilon,
  partial_n phi_epsilon=chi D^p_der(f_epsilon zeta_h),
  zeta_h=partial_nu+ v_h
        =-integral_Gamma- h q partial_nu_x P(x,y)dS_y.       (4.7)

The normal vector's s,t derivatives are included when differentiating
the last kernel. Coordinates commute before evaluation, so (4.7)
has no suppressed commutator. eta'=0 near0.

For completeness, the uncut bilinear shell Green formula, for any
smooth test Z, is

  integral_Omega v_h LZ
    =integral_Gamma+ (w_h partial_nu+ Z-Z zeta_h)
      +integral_Gamma- (h q partial_nu- Z
                                    +Z partial_nu- v_h).  (4.8)

Both signs use the shell inner normal -nu_-. With tests vanishing
near Gamma_- these last terms are exactly zero; the physical source
in (4.6)--(4.7) is still the complete hq. A cutoff in a mathematical
test neither deletes a wall nor changes the fluid domain.

## 5. Exact real energy identity and its leading physical term

Choose a real vector field X_vec=gamma(n)nu_+ in the outer collar, with
gamma=1 near0, gamma>=0, and gamma zero before the collar ends.
Extend it by zero to the rest of the full shell. It need not be
tangent to the physical walls. For any smooth phi the Euclidean
vector field

  T=2Re[(X_vec.grad bar(phi))grad phi]
                             -X_vec(|grad phi|²-k²|phi|²)

satisfies

  div T=2Re[(Lphi)X_vec.grad bar(phi)]
       +2Re(partial_i phi partial_j bar(phi))partial_i (X_vec)_j
                         -(div X_vec)(|grad phi|²-k²|phi|²). (5.1)

This follows by the ordinary product rule: the second-derivative
cross terms cancel and the k² term restores L. Integrating over
the complete Omega with phi=phi_epsilon gives

  integral_Gamma+ (|partial_n phi|²-|grad_Gamma phi|²+k²|phi|²)
                    =integral_Omega R_epsilon dV,          (5.2)

where in the collar, exactly,

  R_epsilon=
     2gamma Re(F_epsilon bar(phi_n))
    +(gamma'-b gamma)|phi_n|²
    -[gamma partial_n g^{ab}+(gamma'+b gamma)g^{ab}]
                                      Re(phi_a bar(phi_b))
    +(gamma'+b gamma)k²|phi|².                              (5.3)

To verify the metric term, div X_vec=gamma'+b gamma, while the tangential
part of twice the symmetric gradient of X_vec has contravariant
coefficients -gamma partial_n g^{ab}. Its normal part is 2gamma'.
Thus (5.3) includes the normal variation of the surface metric.
The inner boundary flux is zero because phi and its derivatives
are zero there. No patch-edge terms occur. Omega has no boundary
at infinity; no radiation term has been asserted zero for v_h.

Every outer boundary term in (5.2) is kept. In particular
|partial_n phi|² is (4.7), not an imposed zero. The tangential term is

  g^{tt}|chi D^m E+chi_t D^p_der E|²
  +2g^{st}Re[(chi D^m E+chi_t D^p_der E)
                 conjugate(chi partial_s D^p_der E+chi_s D^p_der E)]
  +g^{ss}|chi partial_s D^p_der E+chi_s D^p_der E|²,        (5.4)

integrated with J. This gives the target norm and all its lower
cross/cutoff terms explicitly. The positive definiteness of the
fixed metric makes it comparable to the corresponding coordinate
derivatives; no sign is assigned to the right side of (5.2).

The leading singular scale can be computed, including its metric
cancellation. Put delta=epsilon^(1/m), let

  F_s(u)=1/(1+A_*(s)u^(2m)),
  a_h(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)),
  C_m(s)=integral_R |F_s^(m)(u)|²du>0.                     (5.5)

This a_h is still the complete original source integral (1.1).
There is no change of h with epsilon. On bounded u intervals,

  phi(s,delta u,n)=delta^(-p_der)a_h(s,n)F_s^(p_der)(u)
                                                   +O(delta^(1-p_der)),
  phi_n=delta^(-p_der)(a_h)_n F_s^(p_der)+O(delta^(1-p_der)),
  phi_t=delta^(-m)a_h F_s^(m)+O(delta^(1-m)),
  F_epsilon=delta^(-m-1)g^{tt}(s,0,n)a_h F_s^(m+1)
                                                   +O(delta^(-m)). (5.6)

All errors here are uniform on compact (s,n,u) sets for bounded
actual source norm. They follow from (4.1)--(4.6), or by directly
applying L to (4.2). The rational derivative bounds (3.6), with
the smooth n coefficients on a compact collar, give integrable
majorants for the products in (5.3). Hence the following limit is
also valid after integrating in t and then in (s,n), and in L1(s,n):

  delta^(2m-1) integral R_epsilon(s,t,n)J_n(s,t)dt
     -> -C_m(s)partial_n{
           J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_h(s,n)|²}.       (5.7)

Here is the full principal cancellation. The first term of (5.3)
contributes, before multiplication by J_n,

  2gamma g^{tt} Re(a_h bar((a_h)_n))
                        integral F_s^(m+1)F_s^(m-1)
   =-gamma g^{tt}partial_n|a_h|² C_m.

Integration by parts in u is legitimate by the decay in (3.6),
and gives integral F_s^(m+1)F_s^(m-1)=-C_m. The only other term at
this scale is the tt metric stress

  -[gamma partial_n g^{tt}+(gamma'+b gamma)g^{tt}]
                                               |a_h|² C_m.

Multiplying by J_n, with partial_n J_n=bJ_n, their sum is EXACTLY
the derivative in (5.7). The nn, ss, st, mass and cutoff effects
of smaller transverse order tend to zero at this leading scale;
they remain in the exact identities (4.3)--(5.4). No derivative
of r0, e or the metric was set to zero to obtain this cancellation.

At the inner end of the test collar eta=0. At n=0, gamma=eta=1.
Thus integration of (5.7) gives

  delta^(2m-1) integral_Omega R_epsilon
   -> -integral C_m(s)J(s,0)g^{tt}(s,0)
                          chi(s,0)²|w_h(s,0)|² ds.         (5.8)

The outer normal-derivative and mass terms of (5.2) are smaller by
delta² at this scale, and its tangential term has precisely the
negative limit on the right of (5.8). The phase equation makes
w_h(s,0)=r0(s,0)c_0(s); it does not make this expression zero.
Consequently the leading physical energy balance is the same
positive source quadratic (3.8), with the metric factor g^{tt},
on BOTH sides of (5.2). It is a normal fundamental-theorem identity,
not a new equation setting the source quadratic to zero.

This identifies the first uncontrolled term without prescribing
c_0 independently:

  integral C_m J g^{tt} chi(s,0)² |r0(s,0)|²
             [integral_Gamma- h(y)M_0(s,y)dS_y]² ds.        (5.9)

If this happens to vanish for all actual phase sources, the higher
j<m source terms in (3.8) still remain. No claim of a nonzero
value of (5.9) on H has been made.

## 6. A definite failure of absolute energy estimation, using an actual control

One might try to bound the right side of (5.2) in absolute value
term by term by a small source norm. That step fails on an ACTUAL
matching control, conditionally on the regular chart (1.2).

For a constant real vector b, accepted ccec gives the common
translation control h_b=b.nu_- and actual field

  v_b=ik(d.b)U-b.grad U,   w_b=-r(b.nu_+).                  (6.1)

Its outer matching speed is b.nu_+, so c_h=-rho(b.nu_+) and
ALL its primitive remainders vanish. Its actual regularization
therefore satisfies (3.9); normalize h_b in L2 if needed.

We show that some such b has v_b(X(s,0,n)) not identically zero
in the test collar. This is a finite local consequence of the
original PDE, not a chosen lower source. At a point of the regular
curve choose orthonormal tangent coordinates, with t normal to the
curve within the wall and s along it; this preserves the form (1.2)
by changing the unit e. The leading normal trace is
r=a_0 t^m plus higher-degree terms, a_0=e(s0,0)r0(s0,0)!=0.

The Taylor equations for U in Fermi coordinates show that every
homogeneous term of degree<=m vanishes: each has zero value and
zero normal derivative on n=0 and its normal second derivative
is determined by the lower-degree equation. At degree m+1 the
principal Euclidean Laplacian is the only term of that degree.
The unique HARMONIC polynomial with zero value and normal derivative a_0 t^m
on n=0 is

  U_(m+1)(s,t,n)=a_0 Im[(t+i n)^(m+1)]/(m+1).              (6.2)

Uniqueness follows by the same polynomial recursion in n; no
separate harmonic polynomial with zero Cauchy data can be added.
There is no s term in its prescribed leading Cauchy data.
For m even its normal derivative on t=0 is a nonzero multiple of
a_0 n^m; for m odd its t derivative is such a multiple. Choose
the corresponding CONSTANT ambient vector b at the chart center.
The term ik(d.b)U in (6.1) has higher order. Hence v_b on t=0
is nonzero at some sufficiently small negative n, and by continuity
on a nonempty set of (s,n). The chosen nonzero constant b has
h_b not identically zero on the complete bounded inner wall
(use an extremum of the linear function b.x).

Choose chi positive around that s and eta,gamma positive at such n.
For this SAME normalized actual control, let

  H_b(s,n)=J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_b(s,n)|².

It is nonnegative and positive somewhere, but is zero at n=0
because r=0 on t=0, and zero at the inner end because eta=0.
Therefore its normal derivative has nonzero absolute integral.
The L1 convergence in (5.7) and
|integral_t R J_n dt|<=integral_t |R|J_n dt imply

  liminf_(epsilon->0) delta^(2m-1)
                       integral_Omega |R_epsilon[v_b]|dV
       >=integral C_m(s)|partial_n H_b(s,n)|dsdn>0.         (6.3)

The unscaled absolute integral thus diverges at least as
epsilon^((1-2m)/m), although the TRUE H^m boundary error tends to0
at rate epsilon^(1/(2m)). Even the absolute value of the combined
Rellich volume density is too large; summing absolute values of its
individual forcing/stress terms is no improvement.

Its signed leading integral is zero, as (5.8) requires. The
cancellation is essential even on these exactly liftable physical
controls. This is a definite obstruction to THIS absolute weighted
energy estimate, not a counterexample to a sharper signed identity,
automatic lifting, existence/nonexistence of a matching pair, or
general uniqueness. The actual phase-compatible source estimate is
not refuted by this test.

## 7. Direct full point, transverse-jet and normal-jet source test

The first possible unpaid implication is already

  h in H intersect smooth  ==>  integral h M_0(s,.)=0
                                      for all s.          (7.1)

If (7.1) holds, (3.8) requires the analogous statement for each
j<m. Work directly with the SAME original Green function. For
fixed s and j<m let T_j f=(1/j!)D^j f(x(s,t))_(t=0) and put

  Z_j(z;s)=T_j[G(z,x(s,t))/r0(s,t)],
  Y_j(z;s)=T_j[partial_nu_x G(z,x(s,t))/r0(s,t)].            (7.2)

The T_j includes every derivative of the reciprocal unit. In Y_j
it also differentiates the actual normal field. These are point
Green probes with the indicated jets, not independent physical
sources or new illuminations. By separation from Gamma_-,

  M_j=Re(q partial_nu- Z_j), N_j=Im(q partial_nu- Z_j),
  Re/Im(q partial_nu- Y_j)
    =T_j Re/Im[q partial_nu_x P(x(s,t),y)/r0(s,t)].          (7.3)

In particular c_j=-integral h M_j and integral h N_j=0.
All kernels are smooth on the COMPLETE inner wall and analytic
in s. No evaluation away from the real chart is followed by a
nonholomorphic Re operation.

Both real transpose equations can now be checked explicitly.
Let bar(lambda_j)=(1/r0)T_j as a tangential point distribution.
Then Z_(lambda_j)=Z_j and

  C_(lambda_j)=Re(r bar(lambda_j))=rho T_j=0,               (7.4)
  K_(lambda_j)=M_j.

For the phase quadrature use lambda_j^phase=i lambda_j.
Its potential is -i Z_j, and

  C_(lambda_j^phase)=0, K_(lambda_j^phase)=N_j.              (7.5)

Equation (3.2) proves N_j perpendicular to H; it does NOT prove
N_j=0 on all inner controls. Similarly the wanted conclusion is
M_j perpendicular to H0, not the stronger condition M_j=0.
A joint B* multiplier would require BOTH C_lambda=0 and
K_lambda=0 on the complete inner wall. Neither (7.4) nor support
at r=0 supplies that second equation. No joint-transpose kernel
is claimed from these point probes.

An attempted local continuation of the phase condition encounters
a further explicit actual kernel. To see this with every unit term,
extend r0 constantly in n and define in the original collar

  z_h=v_h/r0=a_h^0+i b_h^0,
  omega_a=(partial_a r0)/r0,
  W=(Delta_(Gamma_n) r0)/r0.

These a_h^0,b_h^0 are real components, unrelated to the cutoff a_h
of (5.5). Direct substitution into Lv_h=0 gives

  (z_h)_nn+b(z_h)_n+Delta_(Gamma_n)z_h+k²z_h
                        +2g^{ab}omega_a(z_h)_b+W z_h=0.   (7.6)

In particular W=g^{ab}(r0)_ab/r0+beta^b(r0)_b/r0;
all metric and first/second unit derivatives are retained.
On the outer wall, b_h^0=0 and a_h^0=c_h. Hence

  (b_h^0)_nn+b(s,t,0)(b_h^0)_n
    =-2g^{ab}Im(omega_a)partial_b c_h-Im(W)c_h,             (7.7)
  (b_h^0)_n(s,t,0)
    =-integral_Gamma- h(y)Im[
            q(y)partial_nu_x P(x(s,t),y)/r0(s,t)]dS_y.     (7.8)

All s,t derivatives of b_h^0's boundary value vanish, but (7.8)
is not supplied by the phase equation. At (s,0), (7.7) is the
first precise normal-jet physical pairing that a Cauchy-continuation
attempt would also have to control. It is the SAME h, with the
whole qP normal derivative retained. If one writes r0=R exp(i theta)
locally, its right side is
-2grad theta.grad c_h-(Delta theta+2grad log R.grad theta)c_h;
there is no positive multiple of |c_h|².

For clarity the real equation at the same wall is also retained:

  (a_h^0)_nn+b(a_h^0)_n
    =-Delta_Gamma c_h-k²c_h
        -2g^{ab}Re(omega_a)partial_b c_h-Re(W)c_h.          (7.9)

Repeated normal differentiation of (7.6), with the full derivatives
of b,g^{ab},beta^b and W, determines higher normal jets from the
two initial actual traces c_h and zeta_h/r0. This is a recurrence,
not a further zero Cauchy condition. Equations (7.7)--(7.9) therefore
do not turn the known imaginary point moments into (7.1). No free
normal trace is chosen here to argue otherwise.

The actual translation controls give a further check of these NORMAL
kernels, without selecting any new trace. Write H_geom=b(s,t,0)
for the mean-curvature coefficient in (4.1), let b_vec be a constant
real translation vector, and put
b_n=b_vec.nu_+, b_T=b_vec-b_n nu_+. Since the whole wall trace of U
is zero, its Hessian satisfies
Hess U(nu_+,tau)=partial_tau r for tangent tau and
Hess U(nu_+,nu_+)=-H_geom r. Differentiating the actual field (6.1)
therefore gives the exact identity

  zeta_(b_vec)/r0
    =ik(d.b_vec)rho+H_geom b_n rho
       -b_T.grad_Gamma rho
       -rho b_T.grad_Gamma(log r0).                       (7.10)

Here grad(log r0) means grad r0/r0 and needs no global choice of a
logarithm. Thus for j=m-1 the complete normal-jet source moment is

  -integral_Gamma- (b_vec.nu_-)q partial_nu- Y_(m-1)
       =-m e(s,0)b_T.grad_Gamma t,                        (7.11)

which is REAL and nonzero at a chosen curve point when b_vec is
chosen transverse to the curve within its tangent plane. In
particular the real normal-jet kernel at this order does not
annihilate all smooth phase sources; its imaginary part does
annihilate these particular translations. Formula (7.11) does not
contradict the target boundary moments M_j, all of which vanish
for the same translations. It prevents replacing the full normal
kernel by a zero source in (7.6).

There is also an actual obstruction to extending boundary phase
through an entire open collar. From (7.10),

  Im(zeta_(b_vec)/r0)
       =rho[k d.b_vec-b_T.grad_Gamma(arg r0)].             (7.12)

Every nonempty open chart of the compact connected analytic outer
wall contains a point with d.nu_+!=0: otherwise analyticity would
give d.nu_+=0 on the whole wall, contradicting a maximum of d.x.
The nonzero set of rho is dense too. Choose a point in the chart
where both are nonzero and set the CONSTANT b_vec equal to its
outer normal. At that point b_T=0 and (7.12) is nonzero. The
corresponding actual translation has real v_b/r0 on the entire
outer chart but a nonzero imaginary normal derivative there.
Therefore boundary phase implies collar phase is false even on
these original-source matching controls. This does not assert a
nonzero imaginary normal jet of order j<m on the critical curve;
the precise critical-stratum claim remains (7.11).

There is an unconditional local caution about approximating the
point test. Every L2 multiplier with C_lambda=0 on this chart obeys
Re(r0 bar(lambda))=0 almost everywhere, since rho is real and nonzero
almost everywhere. The equation survives distributional limits.
But Re(r0 bar(lambda_j))=T_j, whereas
Re(r0 bar(lambda_j^phase))=0. Thus the real point probe (7.4) cannot
be approximated in distributions by these regular phase multipliers,
even locally on the chart. This concerns the outer test topology
only. It neither proves nor disproves M_j perpendicular to H0
after the actual source map is applied.

The accepted radiation identity remains another scope check:
each nonzero proper-support lambda_j has positive radiation norm
and the backward angular zero; adding any complete-shell conormal
density leaves its radiation unchanged. These are precisely the
conclusions of9777, not a proof that the source moments vanish.
We do not repeat an incoming radiation-return field as an outgoing
shape source, or turn mixed stress into a nonnegative pairing.

## 8. Arbitrary factors, complete shell checks, and the endpoint

The regular chart probe does not replace the general analytic divisor.
For completeness the retained general source operator is as follows.
Write the actual primitive factorization r=rho(a0+i b0),
gcd(a0,b0)=1, and prepare a0=e0 P0, rho=e_rho D in a common
regular direction. Let P0 have degree n (P0=1 if n=0),
D(s,t)=sum_(l=0)^M d_l(s)t^l be monic with M>=1, and d_M=1.
Use nested fixed contours |xi|=R0>|zeta|=Rrho outside all the
prepared roots, and set

  beta_j(s,zeta)=sum_(l=j+1)^M d_l(s)zeta^(l-1-j),
  K_j(s,y)=(1/(2pi i)^2)oint_zeta oint_xi
     beta_j(s,zeta) Re[q(y)P(x(s,xi),y)]
       /[D(s,zeta)P0(s,xi)e0(s,xi)(xi-zeta)] dxi dzeta.      (8.1)

The Re in (8.1) denotes the holomorphic complexification of the
real-chart component, not taking a real part at complex xi.
For every actual h in H the primitive remainder coefficient is
-integral_Gamma- h K_j. Its entire analytic s function, every
prime multiplicity, and all isolated/singular real zeros are kept.
The nonzero unit e_rho enters the quotient; it does not enter the
ideal's remainder test. No unit is commuted through an arbitrary
source-kernel quotient. This is the accepted9777 contour construction
in the explicit round10 convention, preserved unchanged.

The complete shell pairing for EVERY shell mode e is still

  integral_Gamma+ g_epsilon r r_e
     =integral_Gamma- h q q_e+integral_Gamma+ E_epsilon r_e, (8.2)

where q_e=partial_nu- e and r_e=partial_nu+ e. It follows from
accepted9777 by substituting E_epsilon=w_h+r g_epsilon.
Taking e=U and e=bar(U) retains separately q²/r² and |q|²/|r|².
No shell truncation or sign on h,g is used. The actual translations
and axial rotations from ccec annihilate all coefficients in (8.1);
they are not asserted to span H or H0.

The outcome of the two finite producer attempts is now concrete.

* The exact differentiated Green and Rellich identities are (2.8)
  and (4.3)--(5.4). Their first singular source term is (5.9).
  The phase equation does not algebraically cancel it. Its leading
  signed balance is (5.7), not coercivity.
* The absolute-value energy estimate fails already on the actual
  common translation in Section6. This is a method failure with
  the original source, not a counterexample to source divisibility.
* Direct application of the full point and normal-jet Green kernels
  gives (7.3)--(7.9). The remaining real moments are M_j; the known
  phase moments are N_j, and the first normal phase trace is the
  physical pairing (7.8). No vanishing of the real M_j moments has
  been proved, nor any actual nonzero one constructed.

The unpaid regular-stratum arrow is therefore

  h in H0 ==> integral_Gamma- h(y)M_j(s,y)dS_y=0
                     for every j<m and the ENTIRE s interval. (8.3)

The full endpoint remains the same statement for (8.1) on every
actual factor chart. There is no claim that one fixed finite Sobolev
order treats all isolated/singular factors. H0 is not replaced by H.

Even a positive completion of (8.3) would concern tangent controls
at a hypothetical matching pair. No integrability into an equal-data
path, exclusion of an isolated original pair, or general N/X/CB/SC
theorem follows from the current calculation. That separate global
consumer remains unpaid.

## intuition
The regularized boundary norm detects every lower real divisor jet. The signed physical energy repeats its leading actual-source quadratic, while actual translations prove that taking absolute volume energy loses essential cancellation and that real boundary phase need not propagate into a collar. No automatic source divisibility or original-pair exclusion is asserted.

exec
/bin/bash -lc 'cat ../fact_graph/facts/639c83813e0f3042.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
cat: ../fact_graph/facts/639c83813e0f3042.md: No such file or directory

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

exec
/bin/bash -lc "rg -n '\"(CB|FF4|N|X|SC|G_-|D_-)\"|CB|FF4|N/X/CB/SC' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

exec
/bin/bash -lc "rg -n '"'^## (statement|proof|intuition)|''^# |''^predecessors:|''^external_refs:'"' ../fact_graph/facts/ccec61f8b1a236b2.md ../fact_graph/facts/9777c4cd61c4e2fd.md ../fact_graph/facts/0432438feecbf0d8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/0432438feecbf0d8.md:5:predecessors: [9777c4cd61c4e2fd, ccec61f8b1a236b2]
../fact_graph/facts/0432438feecbf0d8.md:7:external_refs: []
../fact_graph/facts/0432438feecbf0d8.md:10:## statement
../fact_graph/facts/0432438feecbf0d8.md:11:# Actual regular-divisor source layers and limitations of signed energy tests
../fact_graph/facts/0432438feecbf0d8.md:307:## proof
../fact_graph/facts/0432438feecbf0d8.md:308:# Complete proof of the regular-divisor source-layer and energy-test proposition
../fact_graph/facts/0432438feecbf0d8.md:323:# Differentiated physical energy at a regular divisor
../fact_graph/facts/0432438feecbf0d8.md:1132:## intuition
../fact_graph/facts/9777c4cd61c4e2fd.md:5:predecessors: [ccec61f8b1a236b2]
../fact_graph/facts/9777c4cd61c4e2fd.md:7:external_refs: [{"key": "MAL1966", "authors": ["Bernard Malgrange"], "title": "Ideals of Differentiable Functions", "year": 1966, "cited_for": "Chapter III section 2 definitions and section 3 Corollaries 3.6 (analytic and formal division), 3.7 (Weierstrass preparation), Theorem 3.9 (factoriality); carrying Theorem 3.1 and Lemma 3.10 proofs read. The exact statements and two-real-variable applicability checks are in PROOF section 0. Chapter VI Theorem 1.1-prime is not used.", "arxiv_search_status": "A complete-statement query returned formal-ring analogues, none used. This book has no arXiv identifier.", "local_pdf": "stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf", "publisher": "Oxford University Press for the Tata Institute of Fundamental Research", "series": "TIFR Studies in Mathematics 3", "url": "https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf"}, {"key": "HUNTER2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Chapter 2 Theorems 2.7, 2.9 and 2.10, printed pages 23-25, including the proofs: harmonic gradient and factorial derivative bounds and Taylor analyticity. Applied to the real and imaginary parts of exp(k t)P(x,y) in four real dimensions. The uniform-in-y estimates and fixed complex-neighborhood argument are given in PROOF section 2.", "arxiv_search_status": "No arXiv identifier is assigned to these author notes; the original author PDF was read.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author notes, revision 18 June 2014 as checked in round7"}]
../fact_graph/facts/9777c4cd61c4e2fd.md:10:## statement
../fact_graph/facts/9777c4cd61c4e2fd.md:11:# Actual-source analytic lifting and the radiation of its jet tests
../fact_graph/facts/9777c4cd61c4e2fd.md:302:## proof
../fact_graph/facts/9777c4cd61c4e2fd.md:303:# Proof candidate: actual-source lifting and radiating jet tests
../fact_graph/facts/9777c4cd61c4e2fd.md:1100:## intuition
../fact_graph/facts/ccec61f8b1a236b2.md:5:predecessors: []
../fact_graph/facts/ccec61f8b1a236b2.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
../fact_graph/facts/ccec61f8b1a236b2.md:10:## statement
../fact_graph/facts/ccec61f8b1a236b2.md:11:# Real boundary controls at an original nested matching pair
../fact_graph/facts/ccec61f8b1a236b2.md:303:## proof
../fact_graph/facts/ccec61f8b1a236b2.md:304:# Proof of the real boundary-control proposition
../fact_graph/facts/ccec61f8b1a236b2.md:1305:## intuition

exec
/bin/bash -lc "rg --files ../fact_graph -g '*gloss*' -g '*639c83813e0f3042*'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc "sed -n '10,302p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.


exec
/bin/bash -lc "sed -n '10,301p' ../fact_graph/facts/9777c4cd61c4e2fd.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual-source analytic lifting and the radiation of its jet tests

AUTHOR CANDIDATE — UNVERIFIED. Worker max, controlled round8.
No fact_submit is authorized in this round. This is one proposed
intermediate proposition, not a proof of general N, X, CB or SC uniqueness.
The mathematical predecessor is fact ccec61f8b1a236b2. Historical C055
outer-wall analyticity is reconstructed in the accompanying proof.

Fix \(k>0\), \(d\in S^2\), and the coefficient-one incident plane
\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
\(D_-\Subset D_+\) be the original strictly nested CB pair: both are
nonempty bounded open subsets of \(\mathbb R^3\), their complete boundaries
\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
complete boundary and own exterior \(G_\pm=\mathbb R^3\setminus\overline
D_\pm\) is connected. Here \(D_-\Subset D_+\) means
\(\overline D_-\) is compactly contained in \(D_+\).
Let \(U_\pm=p+s_\pm\) be their sound-soft total fields, with outgoing
\(s_\pm\), and assume equality of the complete complex far fields in FF4:
\[
 s_\pm(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).
\]
Put \(U=U_-\), \(\Omega=D_+\setminus\overline D_-\), and \(L=\Delta+k^2\).
Then \(U=0\) on both original walls. The normals \(\nu_\pm\) point out of
their respective materials, and
\[
 q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U.
\]
Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
with \(L_zG(z,x)=-\delta_x\), and
\(P(x,y)=\partial_{\nu_y}G(x,y)\) for \(y\in\Gamma_-\).
For real \(h\in L^2(\Gamma_-)\) define, away from the inner wall,
\[
 v_h(x)=-\int_{\Gamma_-}h(y)q(y)P(x,y)\,dS_y,\qquad Vh=v_h|_{\Gamma_+}.
 \tag{1}
\]
For smooth \(h\), this is exactly the outgoing physical shape derivative
with complete inner boundary value \(-hq\). Define real-linear operators
\[
 Ah=\operatorname{Im}(\overline r\,Vh),\qquad
 B(h,g)=Vh+rg .
\]
All \(L^2\) pairings below use surface area, and complex target spaces
are regarded as real when a real adjoint or orthogonality is specified.

The proposition has the following conclusions.

**1. Analytic actual traces, without an analytic-boundary assumption.**
The entire original outer wall is real analytic. The functions
\(r\) and \(Vh\) are real analytic in its analytic charts, for every
real \(L^2\) source \(h\). At each outer point the real germ
\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
cover and fixed complex neighborhoods of the chart centers, independent
of \(h\), on which the holomorphic extensions of
\(\operatorname{Re}Vh\) and \(\operatorname{Im}Vh\) have norm at most
\(C\|h\|_{L^2}\). All constants and neighborhoods depend on the fixed
pair. The zero set of \(r\) has surface measure zero; no distribution
supported on that set is discarded.

**2. The complete closed smooth-lifting domain.**
There exists a bounded real-linear operator
\(\mathcal Q:L^2(\Gamma_-;\mathbb R)\to C^\infty(\Gamma_+;\mathbb R)\),
where boundedness means
\(\|\mathcal Qh\|_{C^j}\le C_j\|h\|_{L^2}\) for every integer \(j\ge0\),
such that
\[
 \begin{split}
 \mathcal M
 &:=
 \{h\in L^2(\Gamma_-;\mathbb R):
          Vh=rc\text{ for a real }c\in C^\infty(\Gamma_+)\}\\
 &=\ker(V-r\mathcal Q).
 \end{split}                                                    \tag{2}
\]
Consequently \(\mathcal M\) is closed in real \(L^2\).
For \(h\in\mathcal M\), \(c=\mathcal Qh\) is unique, is in fact real
analytic, and has bounded holomorphic extensions on fixed smaller
neighborhoods in the finite cover. Its matching outer speed is
\(g_h=-\mathcal Qh\). The map \(h\mapsto g_h\) on \(\mathcal M\) is
compact into every fixed \(C^j\) space.

The complete smooth shape-matching domain is precisely
\(\mathcal M\cap C^\infty(\Gamma_-;\mathbb R)\). The projection of the
full \(L^2\) kernel of \(B\) is instead exactly
\[
 \mathcal M_2=
 \left\{h\in\ker A:
 c_h=\frac{\operatorname{Re}(\overline r\,Vh)}{|r|^2}
            \text{ on }\{r\ne0\}\text{ belongs to }L^2(\Gamma_+)\right\}.
 \tag{3}
\]
The outer \(L^2\) speed, when it exists, is uniquely \(-c_h\) almost
everywhere. Only \(\mathcal M\subset\mathcal M_2\subset\ker A\) is
asserted for the actual pair. No equality of these three spaces or
closedness of \(\mathcal M_2\) is asserted. Nor does (2) claim closedness
of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.

**3. Complete finite-jet source tests.**
In any analytic chart at \(x\in\Gamma_+\), let
\(R_N=\mathbb R[X_1,X_2]/(\text{monomials of total degree}>N)\);
\(J_x^N\) is the Taylor polynomial with factorial denominators.
Let
\[
 M_{x,N}:R_N\longrightarrow R_N+iR_N,\qquad
 c\longmapsto (J_x^N r)c\pmod{\deg>N}.
 \tag{4}
\]
An actual \(h\in L^2_\mathbb R\) lies in \(\mathcal M\) if and only if
\[
 \ell(J_x^N Vh)=0                                                \tag{5}
\]
for every \(x,N\) and every real functional \(\ell\) annihilating
\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
suffices to use all \(N\) at the finitely many centers of the adapted
cover in part 2. For \(h\in\ker A\), testing all zero points of \(r\)
instead of all outer points also suffices.

Every equation in (5) is the exact complete-inner-source moment
\[
 \ell(J_x^N Vh)=-\int_{\Gamma_-}h(y)K_{x,N,\ell}(y)\,dS_y,\qquad
 K_{x,N,\ell}(y)=
       \ell\!\left(J_{x,z}^N[q(y)P(z,y)]\right).                  \tag{6}
\]
The kernel is real and smooth. In particular \(q(y)\) remains inside
the real functional. A real basis of each finite cokernel in the
finite-center formulation gives a countable collection \(\mathscr K\)
of these actual kernels, and
\[
 \mathcal M=(\overline{\operatorname{span}_{\mathbb R}\mathscr K}
                    ^{\,L^2})^\perp .                         \tag{7}
\]

**4. The exact primitive-divisor remainder.**
At any outer point, in the real analytic germ ring, write
\[
 r=\rho(a_0+ib_0),\qquad \gcd(a_0,b_0)=1,                       \tag{8}
\]
where \(\rho\) is the greatest common divisor of \(\operatorname{Re}r\)
and \(\operatorname{Im}r\), with every prime multiplicity retained.
It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
need not be the unit ideal. For every actual \(h\in\ker A\), there is
a unique real analytic germ \(t_h\) such that
\[
 Vh=(a_0+ib_0)t_h.                                              \tag{9}
\]
A real smooth matching speed exists near that point exactly when
\(\rho\) divides \(t_h\) in the analytic germ ring.

More explicitly choose real linear coordinates \((z,t)\) and write
\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
distinguished of degree \(m\) in \(t\). For \(m=0\) there is no
remainder. Otherwise analytic division gives
\[
 t_h=DQ_h+\sum_{j=0}^{m-1}R_{h,j}(z)t^j.                         \tag{10}
\]
The complete extra source conditions are \(R_{h,j}\equiv0\) as
analytic germs. Fixed nested contour division constructs real-linear
operators \(\mathscr L_j\) on the local analytic complex traces,
independent of \(h\), with
\[
 R_{h,j}(z)=-\int_{\Gamma_-}h(y)
       \mathscr L_j[q(y)P(\,\cdot\,,y)](z)\,dS_y,\quad h\in\ker A.
 \tag{11}
\]
Their kernels are smooth in \(y\), analytic in \(z\), and all their
Taylor moments are bounded source functionals. Thus finitely many
remainder functions can mean infinitely many scalar source equations.
No real zero curve, simple zero, normal crossing, or generic-position
assumption enters (8)–(11); isolated real zeros and singular strata
are included.

Here is the exact remaining quantifier for physical smooth controls.
Put \(\mathcal H=\ker A\) in real \(L^2\), and
\[
 \mathcal H_0=\overline{\mathcal H\cap C^\infty(\Gamma_-;\mathbb R)}
                    ^{\,L^2}.
 \tag{12}
\]
Then every smooth phase-compatible source lifts if and only if
every \(K\in\mathscr K\) belongs to \(\mathcal H_0^\perp\).
Every \(L^2\) phase-compatible source lifts if and only if
\[
 \mathscr K\subset\mathcal H^\perp
            =\overline{\operatorname{Ran}A^*}^{\,L^2}.          \tag{13}
\]
Neither inclusion is proved by this proposition. In particular no
density of the smooth kernel in the full \(L^2\) kernel is assumed.

**5. Global radiation identity and the support of the singular tests.**
Represent a real finite-jet functional at \(x\) by its unique complex
tangential point distribution \(\lambda\) on \(\Gamma_+\):
\(\ell(J_x^N w)=\operatorname{Re}\langle\overline\lambda,w\rangle\).
Finite sums at finitely many points are allowed. Pairings of complex
distributions here are complex-linear in the test function. Set
\[
 Z_\lambda(z)=\langle\overline{\lambda(x)},G(z,x)\rangle,\qquad
 K_\lambda(y)=\operatorname{Re}
                  (q(y)\partial_{\nu_-}Z_\lambda(y)).          \tag{14}
\]
Off the finite support, \(Z_\lambda\) is the actual outgoing Green
probe in the original inner exterior; no obstacle or incident data
is added. Equation (6) becomes
\(\operatorname{Re}\langle\overline\lambda,Vh\rangle
=-\int hK_\lambda\).

Let \(\Psi(\theta,x)\) be the FF4 far field of \(G(\,\cdot\,,x)\).
The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
\(G_-\times G_-\), including the diagonal, and
\[
 H(x,z)=\frac{k}{16\pi^2}\int_{S^2}
                    \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
 \tag{15}
\]
Writing \(\mathcal F_\lambda\) for the FF4 far field of \(Z_\lambda\),
\[
 \begin{split}
 \mathcal Q_{\rm rad}(\lambda)
 &:=\langle\overline{\lambda(x)}\otimes\lambda(z),H(x,z)\rangle\\
 &=\frac{k}{16\pi^2}\|\mathcal F_\lambda\|_{L^2(S^2)}^2\ge0,\\
 \mathcal F_\lambda(-d)&=0 .
 \end{split}                                                   \tag{16}
\]
For finite sums of tangential point distributions the inequality is
strict whenever \(\lambda\ne0\). More generally, (14)–(16) have a
distributional meaning for every
complex distribution \(\lambda\) on the outer wall, with the field
evaluated off its support. The equality is nonnegative in general,
and it is strictly positive whenever \(\lambda\ne0\) and
\(\operatorname{supp}\lambda\) is a proper closed subset of
\(\Gamma_+\). In particular every nonzero distribution supported on
\(\{r=0\}\) radiates, including curve-supported and singular-stratum
distributions. It need not belong to a finite-energy class.
Multiplication by \(r\) on such distributions is still interpreted
distributionally; support on \(\{r=0\}\) alone does not make
\(r\overline\lambda\) zero. No singular boundary self-product or
\(H^1\) energy of \(Z_\lambda\) is asserted.

**6. What the complete shell space can and cannot remove.**
Let
\[
 E_{\mathbb C}=\{e\in H_0^1(\Omega;\mathbb C):Le=0\}
 \]
be the entire shell eigenspace, and put
\(q_e=\partial_{\nu_-}e,\ r_e=\partial_{\nu_+}e\).
Every actual source, with no phase or division restriction, satisfies
\[
 \int_{\Gamma_+}(Vh)r_e=-\int_{\Gamma_-}hqq_e
                 \quad(e\in E_{\mathbb C}).                   \tag{17}
\]
If it lifts to \(g_h\), this is
\(\int g_hrr_e=\int hqq_e\). In particular the two physical modes
\(U,\overline U\) give the \(q^2,r^2\) and \(|q|^2,|r|^2\) identities.

For every \(e\in E_{\mathbb C}\), the Green potential with density
\(r_e\) is \(e\) in \(\Omega\) and zero in \(G_+\). Hence, for a
nonzero \(\lambda\) supported on a proper closed part of the outer wall,
\[
 \mathcal F_{\lambda+\overline{r_e}}=\mathcal F_\lambda,\qquad
 \mathcal Q_{\rm rad}(\lambda+\overline{r_e})
              =\mathcal Q_{\rm rad}(\lambda)>0.                \tag{18}
\]
Thus addition of any retained full-shell mode cannot remove the
radiation of a nonzero jet test or zero-stratum distribution.

All common translations and axial rotations from fact
ccec61f8b1a236b2 belong to \(\mathcal M\cap C^\infty\):
\[
 (h,g)=(b\cdot\nu_-,b\cdot\nu_+),\qquad
 (h,g)=((Kx)\cdot\nu_-,(Kx)\cdot\nu_+),\quad K^T=-K,\ Kd=0.
 \tag{19}
\]
They satisfy every source remainder moment. The forced physical
adjoint mode \(\lambda=ir\), represented by
\(e=-i\overline U\), is unchanged and remains nonradiating.
In particular every jet-test kernel from (5), or a finite sum of
such tests, obeys the necessary global identities
\[
 \int_{\Gamma_-}(b\cdot\nu_-)K_\lambda=0,\qquad
 \int_{\Gamma_-}((Kx)\cdot\nu_-)K_\lambda=0.                    \tag{20}
\]

Equations (11), (16)–(18) locate the physical remainder without
claiming that it vanishes. The complete Green identities (17) hold
for all sources before matching is imposed. Radiation positivity
does not show that \(K_\lambda\) annihilates the smooth phase kernel
in (12), and the full finite shell space cannot cancel its probe's
radiation. Even an affirmative answer to the missing inclusion in
(12) or (13) would establish lifting of tangent controls, not
exclusion of an isolated original equal-data pair. The separate full
adjoint radiation question of ccec61f8b1a236b2 and the global
fixed-plane uniqueness implication remain open.


exec
/bin/bash -lc "sed -n '10,306p' ../fact_graph/facts/0432438feecbf0d8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual regular-divisor source layers and limitations of signed energy tests

Fix k>0 and d in S^2, before choosing obstacles, and use the single
incident plane p(x)=exp(ik d dot x) with coefficient one. Let D_- and
D_+ be nonempty bounded open subsets of R^3 with complete smooth
embedded one-sided boundaries Gamma_- and Gamma_+. Each material,
complete boundary and own exterior G_±=R^3 minus closure(D_±) is
connected, and closure(D_-) is compactly contained in D_+.
Let U_±=p+s_± be their sound-soft total fields, with outgoing s_± and
equal complete complex far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Put U=U_-, Omega=D_+ minus closure(D_-), and L=Delta+k^2.
The material-outward normals are nu_±, and q=partial_nu- U,
r=partial_nu+ U. In particular U=0 on both original walls.

Let G(z,x) be the outgoing Dirichlet Green function of G_-, normalized
by L_z G(z,x)=-delta_x, and set P(x,y)=partial_nu_y G(x,y) for
y in Gamma_-. For real h in L^2(Gamma_-), define away from Gamma_-

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=Vh=v_h|Gamma+,  Ah=Im(conjugate(r)w_h),  B(h,g)=w_h+rg.

For smooth real h, v_h is the actual outgoing shape derivative with
complete inner trace -hq. The separated integral, rather than an
unasserted H^1 inner trace, defines it for general L^2 h.
All L^2 spaces use surface area. Set
H=ker A in real L^2 and H0=closure_L2(H intersect C-infinity_R).
These spaces are not assumed equal. The analytic-source and control
properties used below are the precise conclusions of facts
9777c4cd61c4e2fd and ccec61f8b1a236b2.

Assume an actual outer-wall analytic chart x=x(s,t) has a neighborhood
of a compact rectangle on which

 r(s,t)=rho(s,t)r0(s,t),  rho(s,t)=e(s,t)t^m,

where m is an integer at least one, e is a nowhere-zero real analytic
function, and r0 is a nowhere-zero complex-valued real analytic
function. The curve t=0 is a regular real divisor of this actual r.
This is an additional local hypothesis, not an assertion about every
zero of r. Fixed smaller rectangles may be used below.
For h in H put c_h=w_h/r0; it is real analytic.
For epsilon>0 define on the complete outer wall

 f_epsilon=epsilon^2/(epsilon^2+|r|^2),
 g_epsilon=-Re(conjugate(r)w_h)/(epsilon^2+|r|^2),
 E_epsilon=B(h,g_epsilon)=f_epsilon w_h  (h in H).

Every g_epsilon is a real smooth outer velocity. No uniform bound on
its norm or deformation interval is assumed. Let D=partial_t,
g_ab=partial_a x dot partial_b x, g^{ab}=(g_ab)^(-1), and
J=sqrt(det g_ab), where a,b range over s,t. Let chi be a real smooth
cutoff supported in the chart, equal to one on a smaller rectangle
meeting t=0. Define

 N_epsilon(h)=integral chi^2 J |D^m E_epsilon|^2 dsdt,
 c_j(s)=D^j c_h(s,0)/j!,
 M_j(s,y)=D^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!,
 N_j(s,y)=D^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!.

Re and Im act on real chart variables before holomorphic
complexification; all reciprocal-unit derivatives are included.
The following is one local source-layer and energy-test proposition.

1. Exact source layers and both energy transpose terms.

For all h in H the entire phase equation gives

 integral_Gamma- h(y)Im[q(y)P(x(s,t),y)/r0(s,t)]dS_y=0,
 integral h N_j(s,.)=0,  c_j(s)=-integral h M_j(s,.).

Put delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|^2, and for
0<=ell<=m and A>0 set

 I_(m,ell)(A)=integral_R |partial_u^m[u^ell/(1+A u^(2m))]|^2 du.

This number is finite and positive. On the actual source subspace of
H where c_j vanishes identically on the chart for every j<ell,

 delta^(2m-2ell-1) N_epsilon(h)
  -> integral chi(s,0)^2 J(s,0)|r0(s,0)|^2 I_(m,ell)(A_*(s))
                    [integral_Gamma- h(y)M_ell(s,y)dS_y]^2 ds.

Convergence is uniform on its L^2 unit ball. If the first nonzero
coefficient of a fixed actual source has order ell<m and
chi(s,0)c_ell(s) is not identically zero, then for small epsilon
N_epsilon(h)>=C_h epsilon^((2ell-2m+1)/m) with C_h>0.
If all c_j for j<m vanish, then on each fixed smaller rectangle

 ||E_epsilon||_H^m <= C epsilon^(1/(2m))||h||_L2,

where H^m uses the induced metric, equivalently all coordinate
derivatives through order m. Consequently, for each fixed actual h,
an o(epsilon^(-1/(2m))) bound for ||D^m E_epsilon|| on every smaller
rectangle would force c_h to be divisible by rho in real analytic
functions. No such bound on all H or all smooth H is asserted.

The norm is the complete real quadratic source form

 N_epsilon(h)=integral_Gamma- integral_Gamma- h(y)h(z)
                                   M_epsilon(y,z)dS_y dS_z,
 P_epsilon,m(s,t;y)=sum_(j=0)^m binom(m,j)(D^j f_epsilon)
                                           D^(m-j)P(x(s,t),y),
 M_epsilon(y,z)=Re{q(y)conjugate(q(z)) integral chi^2 J
                 P_epsilon,m(s,t;y)conjugate(P_epsilon,m(s,t;z))dsdt}.

For a complex smooth multiplier lambda, or a tangential distribution,
define Z_lambda(z)=<conjugate(lambda(x)),G(z,x)> on the complete outer
wall, K_lambda=Re(q partial_nu- Z_lambda), and
C_lambda=Re(r conjugate(lambda)). Distribution pairings are complex
linear in the test function. Extend by zero the smooth multiplier

 lambda_epsilon=(-1)^m J^(-1)D^m[J chi^2 D^m E_epsilon].

Then

 N_epsilon=-integral_Gamma- h K_(lambda_epsilon)
                       +integral_Gamma+ g_epsilon C_(lambda_epsilon)
           =-integral_Gamma- h K_(f_epsilon lambda_epsilon).

Neither K_lambda=0 nor C_lambda=0 is assumed for this multiplier.

2. Complete signed energy identity.

Use shell-side Fermi coordinates
X(s,t,n)=x(s,t)+n nu_+(x(s,t)) for -a<n<=0, with a>0 smaller than the
wall gap and tubular radius. Now g_ab,g^{ab},J_n are the actual metric,
inverse metric and surface density at n=constant. Put
b_geom=partial_n log J_n and beta^b=J_n^(-1)partial_a(J_n g^{ab}), so

 L=partial_n^2+b_geom partial_n+g^{ab}partial_a partial_b
                                              +beta^b partial_b+k^2.

Extend f_epsilon constantly in n. Choose real smooth eta(n), gamma(n)
equal to one near zero and zero near -a, with gamma>=0, and set
alpha=eta chi, p_der=m-1, z=D^p_der(f_epsilon v_h), and
phi_epsilon=alpha z. Extend phi by zero outside this chart in the
complete Omega. Its exact forcing F_epsilon=L phi_epsilon is

 F_epsilon=alpha{D^p_der[(Delta f_epsilon)v_h
                         +2g^{ab}(f_epsilon)_a(v_h)_b]
                        +[L,D^p_der](f_epsilon v_h)}
          +2[alpha_n z_n+g^{ab}alpha_a z_b]+(Delta alpha)z,
 [L,D^p_der]u=-sum_(j=1)^p_der binom(p_der,j){
       (D^j b_geom)partial_n D^(p_der-j)u
      +(D^j g^{ab})partial_a partial_b D^(p_der-j)u
      +(D^j beta^b)partial_b D^(p_der-j)u}.

The empty sum is zero. Delta is the actual Euclidean Laplacian in
these coordinates. In particular Delta f=g^{ab}f_ab+beta^b f_b and
Delta alpha=alpha_nn+b_geom alpha_n+g^{ab}alpha_ab+beta^b alpha_b.
Every unit, denominator, cutoff and metric derivative is retained.
Equivalently,

 F_epsilon(X)=-integral_Gamma- h(y)q(y)
                    L_X{alpha D^p_der[f_epsilon P(X,y)]}dS_y.

Write zeta_h=partial_nu+ v_h=-integral_Gamma- hq partial_nu_x P.
At n=0, phi=chi D^p_der E_epsilon and
phi_n=chi D^p_der(f_epsilon zeta_h).
For the vector field gamma(n)nu_+, extended by zero, the full-shell
Rellich identity is

 integral_Gamma+ (|phi_n|^2-|grad_Gamma phi|^2+k^2|phi|^2)
                         =integral_Omega R_epsilon dV,
 R_epsilon=2gamma Re(F_epsilon conjugate(phi_n))
       +(gamma'-b_geom gamma)|phi_n|^2
       -[gamma partial_n g^{ab}+(gamma'+b_geom gamma)g^{ab}]
                                         Re(phi_a conjugate(phi_b))
       +(gamma'+b_geom gamma)k^2|phi|^2.

The inner flux is zero because the test vanishes near that wall.
The integration domain and inner source remain complete.

Set a_h(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)) and
C_m(s)=I_(m,0)(A_*(s)). For each actual h, uniformly for bounded
L^2 source norm on this fixed collar,

 delta^(2m-1) integral R_epsilon(s,t,n)J_n(s,t)dt
   -> -C_m(s)partial_n[J_n(s,0)gamma(n)g^{tt}(s,0,n)|a_h(s,n)|^2]

in L^1(ds dn). In particular

 delta^(2m-1) integral_Omega R_epsilon dV
   -> -integral C_m(s)J(s,0)g^{tt}(s,0)chi(s,0)^2
                       |r0(s,0)|^2 [integral h M_0(s,.)]^2 ds.

This is exactly the leading limit of the negative tangential outer
flux. It repeats that actual source quadratic on both sides of the
identity and does not set it equal to zero.

3. Limitation witnessed by actual translations.

For every actual regular-divisor chart of the stated kind there are
allowed cutoffs and a nonzero constant real vector b such that the
fixed actual translation control h_b=b dot nu_- (rescaled to L^2 norm
one if desired) has

 v_b=ik(d dot b)U-b dot grad U,  w_b=-r(b dot nu_+).

All its boundary divisor remainders vanish, and its local H^m matching
error has the decay in part 1. Nevertheless for this SAME control,

 liminf_(epsilon->0) delta^(2m-1)integral_Omega |R_epsilon[v_b]|dV>0.

That absolute integral diverges at least as epsilon^((1-2m)/m),
although the signed leading integral is zero. This is a conditional
limitation of this absolute estimate, not a construction of a matching
pair or a nonliftable source.

4. Divisor transpose tests and the actual normal source.

For fixed s and 0<=j<m let T_j f=D^j[f(x(s,t))]_(t=0)/j! and set

 Z_j(z;s)=T_j[G(z,x)/r0(x)],
 Y_j(z;s)=T_j[partial_nu_x G(z,x)/r0(x)].

The actual normal vector and reciprocal unit are differentiated.
Then M_j=Re(q partial_nu- Z_j), N_j=Im(q partial_nu- Z_j).
Define lambda_j by conjugate(lambda_j)=r0^(-1)T_j, with
<r0^(-1)T_j,f>=T_j(f/r0). One has

 C_(lambda_j)=rho T_j=0,  K_(lambda_j)=M_j,
 C_(i lambda_j)=0,        K_(i lambda_j)=N_j.

A joint transpose multiplier requires BOTH K_lambda=0 on the complete
inner wall and C_lambda=0 on the complete outer wall.
The wanted boundary source conclusion is M_j perpendicular to H0;
it is not asserted or replaced by M_j=0.
Locally lambda_j cannot be a distributional limit of L^2 multipliers
with C_lambda=0: those satisfy Re(r0 conjugate(lambda))=0, whereas
Re(r0 conjugate(lambda_j))=T_j.

Extend r0 constantly in n and write z_h=v_h/r0=a_h^0+i b_h^0,
omega_a=(partial_a r0)/r0, W=(Delta_(Gamma_n) r0)/r0. Its equation is

 (z_h)_nn+b_geom(z_h)_n+Delta_(Gamma_n)z_h+k^2 z_h
                         +2g^{ab}omega_a(z_h)_b+W z_h=0.

At n=0 its real and imaginary equations retain

 (b_h^0)_nn+b_geom(b_h^0)_n
        =-2g^{ab}Im(omega_a)partial_b c_h-Im(W)c_h,
 (b_h^0)_n=-integral_Gamma- h Im[q partial_nu_x P/r0],
 (a_h^0)_nn+b_geom(a_h^0)_n
        =-Delta_Gamma c_h-k^2 c_h
                     -2g^{ab}Re(omega_a)partial_b c_h-Re(W)c_h.

For a constant translation vector b, put b_n=b dot nu_+,
b_T=b-b_n nu_+, and H_geom=b_geom(s,t,0). Its exact normal trace is

 zeta_b/r0=ik(d dot b)rho+H_geom b_n rho
                  -b_T dot grad_Gamma rho
                  -rho b_T dot (grad_Gamma r0/r0).

In particular the complete normal-jet source moment of order m-1 is

 -integral_Gamma- (b dot nu_-)q partial_nu- Y_(m-1)
                      =-m e(s,0)b_T dot grad_Gamma t.

It is real and nonzero at a curve point for a suitable constant b,
although every target BOUNDARY moment M_j for that translation is zero.
Moreover every nonempty open subchart contains a point and an actual
translation with

 Im(zeta_b/r0)=rho[k d dot b-b_T dot Im(grad_Gamma r0/r0)] !=0.

Thus real outer boundary phase for actual matching controls does not
in general extend as real v_b/r0 through an open collar.

5. Scope of the remaining source and global questions.

Every identity retains the same complete hqP source. For every u in
the full shell eigenspace {u in H_0^1(Omega;C):Lu=0}, put
q_u=partial_nu- u, r_u=partial_nu+ u. One still has

 integral_Gamma+ g_epsilon r r_u
        =integral_Gamma- hq q_u+integral_Gamma+ E_epsilon r_u.

Both u=U and u=conjugate(U) are retained. Common translations and
axial rotations about an axis parallel to d annihilate the boundary
divisor remainders; they are not asserted to span H or H0.
The unpaid regular-chart source conclusion is

 integral_Gamma- h(y)M_j(s,y)dS_y=0
              for every h in H0, every j<m, and the entire s interval.

At arbitrary zero strata the endpoint remains the complete analytic
primitive-divisor remainder criterion of fact 9777c4cd61c4e2fd, with
all factors, multiplicities and analytic coefficient functions.
The proof recalls its full contour source formula; the regular-chart
calculation does not claim to treat every singular or isolated zero.
No uniform derivative bound on all phase controls, automatic lifting,
equal-data path, exclusion of an isolated original pair, or general
N/X/CB/SC uniqueness theorem is asserted.


codex
The three cited fact-graph statements support the source, transpose, and rigid-control properties used here. I’ve also checked the root displacement and quotient formulas. Next I’m checking the estimates across the regulator layer, including the normal-source and metric terms.
codex
The critical-layer estimates give the stated leading coefficient for both energy and signed current. The forcing bound follows from their exact identity without a circular estimate. I’m now checking the rigid-control formulas and the global component-period argument.
codex
The rigid-control formulas and component-period argument check out. The cutoff test handles both walls and arbitrary interior zeros, and the fixed-loop differential is exact for every source. I found no critical errors or gaps and will write a “correct” verdict.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0c53875bf35f159d32b153f65311d7ee1b306459
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0c53875bf35f159d32b153f65311d7ee1b306459
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0c53875bf35f159d32b153f65311d7ee1b306459
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0c53875bf35f159d32b153f65311d7ee1b306459
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T131703Z_6aa4b4de12be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
58,241
{
  "verification_report": {
    "summary": "The proof is correct within its stated scope. Sequential checking verifies the analytic root factorization and displacement signs, the actual-source quotient formulas, and the finite-tau equations and boundary fluxes. The rational estimates control the normal source, variable coefficients, mixed metric terms, and regulator tails uniformly in the stated L2 source norm. The slice coefficient and beta-integral constant are correct. Independent energy and signed-current estimates give the same leading quadratic; the exact identity then yields the claimed signed forcing bound without circular reasoning. The boundedness assertions for vanishing moments and matched rigid controls follow with their actual normal traces retained. The cited facts ccec61f8b1a236b2, 9777c4cd61c4e2fd, and 0432438feecbf0d8 support the inherited properties in the scopes used and introduce no prohibited conditional narrowing. No new external-paper theorem requires verification. The componentwise phase test is admissible across arbitrary nodal boundaries, its cutoff error tends to zero, and analytic continuation with the prescribed incident plane supplies the contradiction. The fixed-loop differential and each kernel differential have zero period. The distinctions between Hcal and Hcal_0 and the limitations concerning source annihilation, lifting, and uniqueness are preserved. No critical errors, gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
