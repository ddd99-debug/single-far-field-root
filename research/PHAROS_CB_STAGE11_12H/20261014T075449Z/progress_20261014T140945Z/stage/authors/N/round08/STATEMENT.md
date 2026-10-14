# Actual canonical vortex asymptotics and the complete spatial source consumer

Stage 20261014T075449Z, worker stage11r2n, round08. PHAROS.
**AUTHOR_UNVERIFIED — one whole author object, no fact submission.**
Accepted inputs: ddd197d425ff2446, a47c11bc04d476f2,
ccec61f8b1a236b2 at the interfaces audited in SOURCE_READINGS.md.
MAIN22, its scope clarification, MAIN23, and N07 are exposed advice,
not predecessors. Their used calculations are reconstructed in PROOF.md.

## 1. Fixed original setting

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
Let D_-,D_+ be nonempty bounded open subsets of R³, with path-connected
materials, connected complete compact embedded one-sided smooth walls
Gamma_-,Gamma_+, and connected own exteriors G_-,G_+. Assume
closure(D_-) is compactly contained in D_+. Their actual sound-soft
fields U_±=p+s_± solve L U_±=0 in their respective complete own exteriors,
where L=Delta+k², vanish on their whole walls, and have outgoing scattered
fields with equal complete complex FF4 far fields. Thus
s_±(R omega)=exp(ikR)F_far(omega)/(4pi R)+O(R^-2).

Put Omega=D_+ minus closure(D_-), U=U_- on G_-, rho=|U| on Omega,
and Z={U=0} in Omega. The accepted inputs identify U=U_+ on G_+ and
make U smooth on the closed shell, zero on both complete walls. Let
q=partial_nu- U and r=partial_nu+ U, with material-to-own-fluid normals
nu_±. The shell normal at Gamma_- is -nu_-. Define, off Z,

    J=Im(conjugate(U) grad U), a=|J|²/rho³, mu=rho a,
    vartheta=U/rho, theta=arg U modulo 2pi.

Set a=mu=0 on Z. In this object mu is the bounded function rho a, not
the positive-part measure appearing elsewhere. Let E be the ENTIRE
complex space {z in H_0¹(Omega):Lz=0}. Its elements are smooth up to
both walls. Put H_a=L²(Omega,a dx), with inner product linear first,
and let P_a be conditional expectation onto the closed subspace T_a
of functions of vartheta. The accepted unique minimizer is

    e_a=argmin_(e in E) ||(I-P_a)(p-e)||_a²,
    g=p-e_a, phi_a=P_a g, psi_a=g-phi_a,
    f_a=a psi_a, delta_a²=||psi_a||_a²>0.

Circle representatives of phi_a are bounded. All source pairings below
are F_a(w)=integral a psi_a conjugate(w), also for w in H_a by the
literal L²(a dx) pairing. The accepted normal equations
are F_a(E)=0 and P_a psi_a=0. Write Q_a for the orthogonal projection
of H_a onto (T_a+E)^perp; the sum is closed and psi_a=Q_a p.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), with L Phi_k=-delta_0, and let
G_-(x,y) be the complete outgoing inner-obstacle Dirichlet Green kernel.
The ORIGINAL response is

    v_a(x)=integral_Omega G_-(x,y) f_a(y)dy,
    Lv_a=-f_a, Tr_-v_a=0, v_a outgoing.

It is locally H¹ on bounded fluid truncations and continuous on G_-;
its compact-set modulus is O(h(1+|log h|)). Let t_a=Tr_+v_a,
A_a its FF4 far field, q_va its full source-defined inner conormal,
and r_va=Lambda_+^out t_a its outer conormal. These global objects are
retained throughout. A shell addition from E is only a variational
comparison and does not replace this outgoing response.

## 2. Actual regular arc and the author proposition

Suppose there is an ACTUAL compact regular interior zero arc, contained
in a slightly larger embedded tubular chart disjoint from both walls,
on which rank d(Re U,Im U)=2. Let gamma(s), s in an open interval I,
be its arclength parametrization, with smooth orthonormal normal frame
N_1,N_2 and tube X(s,y)=gamma(s)+y_1 N_1(s)+y_2 N_2(s). All assertions
are uniform on a fixed compact subinterval I_0 compactly contained in I.
Shrink the tube so its only zeros are y=0. Define

    D(s)=d_y(Re U,Im U)(s,0), G(s)=D(s)^T D(s)>0,
    v(alpha)=(cos alpha,sin alpha)^T, u(theta)=(cos theta,sin theta)^T,
    b_phi=integral_0^(2pi) phi_a(theta)u(theta)dtheta in C²,
    c(s)=|det D(s)| D(s)^(-1)b_phi/(2pi).

The dot product of c with a real normal vector is bilinear, without
complex conjugation. The following is one conditional local-source
and complete-consumer proposition, not a pair exclusion.

**A. Full actual response, at bounded phase regularity.** Put

    F_s(alpha)=det G(s)/|D(s)v(alpha)|³
       [g(gamma(s))-phi_a(arg(D(s)v(alpha)))].             (A1)

For each finite 1<=p_0<infinity,

    sup_(s in I_0) ||R f_a(X(s,Rv(.)))-F_s||_L^p_0(S¹) ->0,
    integral_0^(2pi) R f_a(X(s,Rv(alpha)))v(alpha)dalpha
                   =-|det D(s)|D(s)^(-1)b_phi+O(R).      (A2)

These statements are insensitive to null-set representative choices.
They do not assert a pointwise O(1) remainder for the source in (A1).
The ACTUAL curve trace v_C(s)=v_a(gamma(s)) is C-infinity in I, and

    v_a(X(s,y))-v_C(s)=(c(s)·y)log|y|+O(|y|)             (A3)

uniformly for s in I_0 and all normal directions. This proves a stronger
form of MAIN23's proposed little-o coefficient using only bounded phi_a.
It is not an all-H¹ curve trace theorem and does not assert that v_a
is C¹ across the arc. In fact v_a is C¹ on the PUNCTURED tube and

    grad v_a(X(s,y))=N(s)c(s)log|y|+O(1),               (A4)

uniformly, where N(s)c=c_1N_1+c_2N_2. Consequently the gradient is
locally bounded across this regular arc iff b_phi=0; in that case
v_a belongs locally to W^(1,infinity). No C¹ conclusion across the
arc follows even in that case. For every fixed z in the entire E, the same
coefficient c occurs for v_a+z. It also persists uniformly for families
bounded in E. The same b_phi is used on every actual regular arc.

**B. Evaluate the coefficient on the original canonical data.** Set
kappa=(2pi)^(-1) integral_Omega mu>0. The complete phase pushforwards
and their densities satisfy

    vartheta_*(mu dx)=kappa dtheta,
    vartheta_*(a dx)=lambda(theta)dtheta,
    lambda>=kappa/||rho||_infinity almost everywhere.     (B1)

On all regular phase charts, summed over EVERY fiber component,

    lambda(theta)=integral_(Sigma_theta) rho |grad theta| dH²,
    m_g(theta)=integral_(Sigma_theta) rho |grad theta| g dH²,
    n_g(theta)=integral_(Sigma_theta) rho²|grad theta| g dH².

Here Sigma_theta denotes this chartwise complete phase fiber; the
critical remainder has zero a and mu weight. With phi_a=m_g/lambda,
the actual covariance C_g=n_g-kappa phi_a has both first moments zero:
integral C_g exp(i theta)=integral C_g exp(-i theta)=0. Consequently

    b_phi=integral (m_g/lambda)u dtheta
         =kappa^(-1) integral_Omega mu(p-e_a)u(theta)dx. (B2)

For any real basis e_1,...,e_m spanning all of E over C, put
h_j=(I-P_a)e_j, C_ij=(h_j,h_i)_a and beta_i=(p,h_i)_a. Then C is
positive definite and e_a=sum_j(C^(-1)beta)_j e_j. This specifies
every resonance coefficient in (B2); none is set to zero.

For l=1,2 define the auxiliary free potential

    B_l(x)=integral_Omega Phi_k(x-y)mu(y)u_l(theta(y))dy.

The SAME original q/r identities U=p-S_-q in G_- and S_+r=p in all
of D_+, with S_± their free single layers, give the full comparison

    kappa b_phi,l
      =integral_Gamma+ r B_l - integral_Omega mu e_a u_l
      =integral_Gamma- q B_l + integral_Omega mu(U-e_a)u_l. (B3)

All layer pairings here are bilinear. Their difference is exactly the
shell identity for U; it is not a second restriction forcing b_phi.

**C. Whole local energy minimum, including invisible modes.** Choose
smooth eta>=0 supported in I_0, positive on a nonempty interval, and a
nonnegative smooth radial cutoff zeta equal to one near zero. Put
chi(X(s,y))=eta(s)zeta(|y|), extended by zero, with 0<=chi<=1, and

    gamma_C(s)=pi tr G(s)/sqrt(det G(s)),
    dnu_C=eta(s)gamma_C(s)ds,
    rho_epsilon=sqrt(rho²+epsilon²),
    V_epsilon=mu/(rho²+epsilon²)
       +epsilon²|grad rho|²/(rho²+epsilon²)²
       +k²epsilon²/(rho²+epsilon²),
    E_epsilon^chi(w)=integral chi rho_epsilon²|grad(w/rho_epsilon)|²,
    P_epsilon^chi(w)=integral chi V_epsilon|w|²,
    H_C={z|_C:z in E} subset L²(nu_C),
    d_C²=dist²(v_C,H_C)_L²(nu_C).

The cutoff is contained entirely in the original shell. For every
fixed z in E, both local forms on v_a+z equal
log(1/epsilon)||v_C+z|_C||²_L²(nu_C)+O(1). For each epsilon>0 the
minimum over the ENTIRE E is attained at a unique z_epsilon^loc, and

    ||z_epsilon^loc||_E=O(1),
    min_(z in E) E_epsilon^chi(v_a+z)
                     =log(1/epsilon)d_C²+O(1).          (C1)

The kernel K_C={z in E:z|_C=0 in L²(nu_C)} is retained. Its limiting
matrix is the positive definite form
integral chi rho²|grad(z/rho)|². Its positive block, not a discarded
zero block, controls all trace-invisible minimizing coefficients.

The local minimum is bounded iff d_C=0, equivalently some FIXED z in
E makes integral chi rho²|grad((v_a+z)/rho)|² finite. A nonzero c(s)
does not violate this implication: after matching the curve value,
v_a+z=O(|y|(1+|log|y||)), and its quotient contribution is integrable.
More precisely, if this fixed adjustment cancels the curve value,
its weighted quotient energy in the active tube |y|<delta is at most
C delta²(1+|log delta|²). This remains valid when b_phi is nonzero.
The whole-shell energy dominates (C1) for every epsilon-dependent E
vector. Bounded local minimizing coefficients do not bound the global
minimizers of ddd197, and its 1/epsilon asymptotic does not determine
this logarithmic coefficient.

**D. The complete original-source value of the curve obstruction.**
For h in L²(nu_C) define

    k_h(y)=integral_C conjugate(G_-(gamma(s),y))h(s)dnu_C(s),
    zeta_h=Q_a k_h,
    Y_h^in(x)=integral_Omega Phi_k(x-y)a(y)conjugate(zeta_h(y))dy.

Then k_h belongs to H_a with ||k_h||_a<=C||h||_L²(nu_C), and the
last potential has its compact-source H^-1-to-local-H¹ meaning. One
does not project the point-pole G_-(gamma(s),.) in H_a: that point
kernel need not belong to H_a. The averaged comparison is

    B_a(h):=(v_C,h)_L²(nu_C)
      =F_a(k_h)=(p,zeta_h)_a
      =integral_Gamma- q Y_h^in
      =integral_Gamma+ r Y_h^in.                        (D1)

Let h_*=v_C-Pi_(H_C)v_C. It is smooth on the active interval, lies in
H_C^perp, and

    d_C²=B_a(h_*)=(p,Q_a k_(h_*))_a
       =integral_Gamma- q Y_(h_*)^in
       =integral_Gamma+ r Y_(h_*)^in,
    0<=d_C²<=C delta_a².                               (D2)

This is the evaluated actual obstruction, not a free projected test.
It includes the case h_*=0. Nonzero Q_a k_h alone does not make its
correlation with the unchanged p nonzero.

For smooth h, also retain the outgoing and incoming LINE responses

    Z_h^out(x)=integral_C G_-(x,gamma(s))h(s)dnu_C(s),
    Z_h^in(x)=integral_C conjugate(G_-(x,gamma(s)))h(s)dnu_C(s)=k_h(x).

They are auxiliary mathematical responses, not additional measurements.
They have logarithmic line singularities; no H¹ membership across C
is asserted. Nevertheless they lie in H_a. Let t_h, q_h, and A_h be
the complete outer trace, inner conormal, and FF4 far field of Z_h^out;
its outer conormal is r_h=Lambda_+^out t_h.
Put kappa_ff=k/(16pi²), and
Y_h^out=Phi_k*(a conjugate(Q_a Z_h^out)). The full comparison is

    F_a(Z_h^out)-B_a(h)
       =-2i kappa_ff integral_S² A_a conjugate(A_h)
       =integral_Gamma- q(Y_h^out-Y_h^in)
       =integral_Gamma+ r(Y_h^out-Y_h^in),               (D3)
    integral_Gamma+ t_h conjugate(r_z)
                          =integral_C h conjugate(z|_C)dnu_C (z in E),
    <q_h,p|_Gamma->=integral_C h conjugate(p|_C)dnu_C-A_h(d).

For h=h_*, (D3) reads F_a(Z_(h_*)^out)=d_C² minus the displayed
radiation correlation. The original response still satisfies

    integral_Gamma+ t_a conjugate(r_z)=0 (all z in E),
    r_va=Lambda_+^out t_a,
    <q_va,p|_Gamma->=delta_a²-A_a(d).                   (D4)

The full signed shell reconstruction, its complete E component, both
wall returns, and every radiation term are given in PROOF §9.

## 3. Exact reach of the conclusion

(A3) resolves the analytic rough-phase obligation for this actual regular
arc. (B2)--(B3) evaluate its coefficient using the original canonical
data. (C1)--(D4) compute its local energy and whole physical consumer.
They do not supply a forced zero or nonzero value of b_phi or d_C for
an actual matching pair. In particular the positive canonical gap
does not make (D2) strictly positive, and (A3) does not prevent finite
local quotient energy when d_C=0. The normal-equation logical tests in
FAILED_TESTS.md are not physical scattering examples.

The first unpaid physical step is a new estimate or identity determining
the ORIGINAL correlation in (D2), or the outer response in (D4), from
the same pair. Even proving outer nonradiation would leave the separate
opposite-inner-return issue in ddd197. No such estimate is claimed.
If no regular interior rank-two arc exists, this conditional proposition
has no such arc to test. Other interior zero strata, regular nodal
sheets, both wall-critical configurations, general N, X, CB and SC
remain explicitly OPEN.
