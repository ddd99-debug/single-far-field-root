# Finite canonical work of the full phase cut, and the surviving radiation correlation

Stage 20261014T075449Z; worker stage11r2n; bounded author round N07.
Execution backend PHAROS. **AUTHOR_UNVERIFIED.**
This is one complete author object. No fact_submit, helper, or native review
is authorized or performed. No assertion below is a new accepted premise.

## Original setting

Fix k>0 and d in S² before choosing two nonempty bounded original CB
obstacles D_-,D_+ in R³. Their materials are path connected, their complete
one-sided embedded C-infinity boundaries Gamma_-,Gamma_+ are connected,
their own exteriors G_-,G_+ are connected, and closure(D_-) is compactly
contained in D_+. Let p(x)=exp(ik d.x), with coefficient exactly one.
Assume the actual sound-soft fields U_±=p+s_± have equal complete complex
far fields, with outgoing convention
s_±(R omega)=exp(ikR) F_far(omega)/(4pi R)+O(R^-2).
Set Omega=D_+ minus closure(D_-), L=Delta+k², U=U_- and
q=partial_nu- U, r=partial_nu+ U. The normals point out of the respective
materials, so the shell normal is -nu_- on the inner wall and nu_+ on the
outer wall. Thus U is smooth on the closed shell and zero on both walls.

Set rho=|U|, vartheta=U/rho off Z={U=0},
J=Im(conjugate(U) grad U), a=|J|²/rho³ off Z and zero on Z, and mu=rho a.
Use local theta=arg U only; circle functions of theta are single valued.
Let E be the ENTIRE complex Dirichlet eigenspace ker(L:H_0^1(Omega)->H^-1).
In H_a=L²(Omega,a dx), P_a is conditional expectation onto functions of
vartheta. Let e_a minimize ||(I-P_a)(p-e)||_a over all e in E; put
g=p-e_a, phi=P_a g, psi=g-phi, f0=a psi and delta_a²=||psi||_a².
Let Q_a be the orthogonal projection onto (T_a+E)^perp, where T_a is the
phase-function space. Then psi=Q_a p. All pairings are linear first.

The verified input ddd197d425ff2446 supplies delta_a>0, bounded psi,
F0(w)=integral f0 conjugate(w) as a literal continuous functional on ALL
H¹(Omega), F0(E)=0, P_a psi=0, F0(p)=delta_a², the full measure trace bound,
and the original outgoing response. Facts a47c11bc04d476f2 and
ccec61f8b1a236b2 supply the complete amplitude measure and original
q/r/Green framework. They are used only at their accepted scopes.

For s=+1,-1 define f_s=a vartheta^s and F_s(w)=integral f_s conjugate(w).
Let R_out and R_in solve Lv=-f in G_- with complete zero inner trace and
the indicated radiation condition; R_in f=conjugate(R_out conjugate(f)).
Write g_j=R_out f_j, t_j=Tr_+ g_j and A_j for its FF4 far field, for
j=0,+,-. Set H_jl=F_j(g_l), and v^out=R_out f0, v^in=R_in f0.
The outgoing Dirichlet kernel is G_out(x,y), with L_x G_out=-delta_y;
G_in=conjugate(G_out). Write c_k=k/(16pi²).

## Author proposition

**1. Full phase-source entrance and exact mixed work.**
The phase sources have the same all-H¹ and bounded-truncation response
scope as the canonical source. For EVERY z in E,

    integral_Gamma+ t_j conjugate(r_z)=F_j(z),
    r_z=partial_nu+ z.                                      (1.1)

No phase-source resonance is deleted. With
M=integral_Omega mu=2pi kappa>0, the complete current pushforward is
vartheta_*(mu dx)=kappa dt, and the two tested modes give

                    j=0     j=+     j=-
    integral t_j bar r   0       M       0
    integral t_j r       0       0       M.                  (1.2)

For s=±1 the FOUR mixed entries are fixed, before estimates, by

    H_0s = integral f_-s v^in
         = integral integral f0(x) G_in(x,y) f_-s(y) dxdy,
    conjugate(H_s0)=integral f_-s v^out
         = integral integral f0(x) G_out(x,y) f_-s(y) dxdy. (1.3)

These are literal iterated integrals, with the inner integral taken first
and the resulting outer product absolutely integrable; no global absolute
double-kernel bound at the inner wall is assumed. The same quantities have actual q/r source
representations in PROOF §6, with no freely prescribed density.

**2. Complete phase-cut source and its divergent norm.**
Choose a real even nonnegative smooth eta supported in (-1/4,1/4), of
integral one. Periodize eta_delta(t)=delta^-1 eta(t/delta) with period pi.
Let h_delta,c be the real mean-zero pi-periodic function with
h_delta,c'=1-pi eta_delta(t-c). It converges to the sawtooth
h_c(t)=((t-c) mod pi)-pi/2, with value zero at its jumps. Put

    U_s=rho vartheta^s, r_+=r, r_-=bar r, q_+=q, q_-=bar q,
    V_sdelta=U_s h_delta,c(theta) in Omega, zero elsewhere,
    D_sdelta=pi f_s[eta_delta'(theta-c)+2is eta_delta(theta-c)],
    B_sdelta=r_s h_delta,c(arg r) delta_Gamma+.

Then V_sdelta is H_0¹(Omega) and the COMPLETE ambient equation is

    L V_sdelta=2is f_s-D_sdelta
       +q_s h_delta,c(arg q) delta_Gamma-
       -r_s h_delta,c(arg r) delta_Gamma+.                (2.1)

Every regular sheet and exceptional critical set is accounted for;
the sheet contribution cancels because the cut is pi-periodic. In G_-,

    2is R_tau f_s=R_tau(D_sdelta+B_sdelta)-V_sdelta,
                             tau=in,out.                 (2.2)

With I_eta=integral_R eta²,

    Q(V_sdelta,V_sdelta)=kappa(2pi² I_eta/delta-2pi),
    lim_(delta->0) sqrt(delta)||R_tau D_sdelta||_H¹(Omega)
                         =sqrt(2kappa pi² I_eta)>0.        (2.3)

Here Q(w,z)=integral(grad w.grad bar z-k² w bar z); no positive
Helmholtz spectral assumption is made.

**3. The finite canonical cut limit is evaluated.**
Use the folded phase circle T_pi=R/(pi Z), with coordinate t and
map pi_theta(x)=theta(x) modulo pi. For v=v^out or v^in put

    C_s^v(t)dt=(pi_theta)_*(a vartheta^-s v dx),
    K_s(t)dt=(pi_theta)_*(mu psi vartheta^-s dx),
    B_s^v=(arg r modulo pi)_*(bar r_s Tr_+v dS),
    F_s^v=B_s^v-K_s(t)dt,
    X_s^v=integral_0^pi C_s^v(t)dt.

The wall density is zero where r=0. The finite measures include the
complete outer wall; there is no noncritical-wall restriction. They obey

    (C_s^v)''+2is(C_s^v)'=F_s^v,
    F_s^v(T_pi)=integral exp(2ist) dF_s^v(t)=0.            (3.1)

The density C_s^v has a Lipschitz representative. Let P_s^v be the
unique mean-zero periodic BV primitive of F_s^v. Its precise value
P_s^{v,*}(c) is the average of its two one-sided values, including at
atoms. Explicitly,

    pi P_s^{v,*}(c)
      = integral_Gamma+ bar r_s Tr_+v h_c(arg r) dS
          - integral_Omega mu psi vartheta^-s h_c(theta) dx. (3.2)

No boundary atom is discarded. For tau=in,out let opp denote the
opposite radiation condition. Then the limits of all three pieces exist:

    lim F0(R_tau D_sdelta)
                  =-2is X_s^(v^opp)-pi P_s^(v^opp,*)(c),
    lim F0(R_tau B_sdelta)=B_s^(v^opp)(h_c),
    lim F0(V_sdelta)=integral_0^pi h_c K_s dt.             (3.3)

The notation P_s^(v^opp,*) means the precise value just defined.
In particular the last two limits differ by pi P_s^(v^opp,*)(c).
Their cancellation with the first is exact, and leaves

    X_s^(v^in)=H_0s,   X_s^(v^out)=conjugate(H_s0).       (3.4)

For fixed original geometry and U, a constant C_U independent of
delta,c,s,tau gives the nontrivial norm/pairing comparison

    sup_(0<delta<1,c) |F0(R_tau D_sdelta)|<=C_U delta_a.  (3.5)

Thus the pairing is bounded although the response norm has the
strict delta^-1/2 growth in (2.3). This is not a bound that vanishes
with the cut width.

The conditional covariance in (3.2) is completely explicit. On the
FULL 2pi phase circle let Sigma_t={theta=t, rho>0, |grad theta|>0},
and define, for almost every t,

    lambda(t)=integral_Sigma_t rho |grad theta| dH²,
    m_g(t)=integral_Sigma_t rho |grad theta| (p-e_a) dH²,
    n_g(t)=integral_Sigma_t rho² |grad theta| (p-e_a) dH².

All components of each fiber are included, through chart exhaustion.
One has integral_Sigma_t rho²|grad theta|=kappa,
lambda>=kappa/||rho||_infinity>0, phi(t)=m_g(t)/lambda(t), and, putting
Ccal(t)=n_g(t)-kappa m_g(t)/lambda(t),

    K_s(t)=exp(-ist)[Ccal(t)-Ccal(t+pi)] on T_pi.         (3.6)

There is no substitution of conditional expectation for the mu weight
in place of the original a weight. Formula (3.6), with U=p-S_-q,
evaluates the full radial covariance and gives
|Ccal|<=kappa||psi||_infinity. Its two resonant moments vanish by
F0(U)=F0(bar U)=0; it is not asserted to vanish pointwise.

**4. Exact limitation and independent full-source comparison.**
For Fourier coefficients on T_pi, use
Fhat_n=(1/pi)integral exp(-2int)dF and C_hat_n=(1/pi)integral C exp(-2int)dt.
The complete solution of (3.1) is

    C_s^v(t)=X_s^v/pi +(X_-s^v/pi)exp(-2ist)
       -sum_(n notin {0,-s}) Fhat_n exp(2int)/(4n(n+s)). (4.1)

The two coefficients left uninverted are EXACTLY the two actual
phase-source works (3.4), rather than unspecified radial remainders.
Varying the cut center does not create an equation for them. This is a
limitation of this calculated test, not freedom to vary a physical source.

Independently, the full outgoing/incoming difference gives

    Rcal_s=integral integral a(x)psi(x) Im G_out(x,y)
                                      a(y)vartheta(y)^-s dxdy,
    H_0s-conjugate(H_s0)=-2i Rcal_s,
    integral_S² A0 bar A_s=Rcal_s/c_k.                    (4.2)

Every physical-wall term and every shell mode remains in this identity.
PROOF §7 supplies the full lift/spectral form, in particular the
nonzero phase-source resonant conormals in the reverse entries and ALL
denominators lambda_n-k² below, at, and above resonance. It supplies
no sign for the original cross correlation.

The phase radiation block is positive definite and A0 is in the span
of A+,A- if and only if A0=0, by (1.2) and exterior uniqueness. Nothing
in (3.1)--(4.2) gives a rank-at-most-two upper bound. The precise next
source comparison remains a relation controlling the actual imaginary-kernel
Green pairings Rcal_s together with the canonical diagonal, beyond
their positive radiation Gram matrix. Even knowing Rcal_+=Rcal_-=0
alone would not prove A0=0.

For every j=0,+,- the original coefficient-one plane still has

    <partial_nu- g_j,p|Gamma->=F_j(p)-A_j(d).             (4.3)

Here F0(p)=delta_a²>0, and F_s(p)=integral a vartheta^s bar p is its
actual phase moment, not zero or an adjustable constant. No opposite
inner-return estimate, nonradiation, nodal-image conclusion, or exclusion
of the original matching pair is proved. General N/X/CB/SC remain OPEN.
