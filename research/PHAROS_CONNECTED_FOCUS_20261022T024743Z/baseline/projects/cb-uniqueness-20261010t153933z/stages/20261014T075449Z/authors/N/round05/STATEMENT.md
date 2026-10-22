# Actual half-vorticity, complete source pairing, and its resolvent obstruction

Stage 20261014T075449Z, author N, controlled round05.
Execution backend PHAROS. Version 02. **AUTHOR_UNVERIFIED.**
Zero fact_submit calls are authorized or made. Every new assertion below
is part of one proof attempt; none is an accepted predecessor.

## Fixed objects and domains

Fix k>0 and d in S² before the original strictly nested CB pair
closure(D_-) compactly contained in D_+. Materials, complete smooth
embedded one-sided boundaries Gamma_±, and own exteriors G_± are
connected. The actual sound-soft fields U_±=p+s_±, with
p(x)=exp(ik d.x) of coefficient one, have equal complete complex FF4
far fields: s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Put Omega=D_+ minus closure(D_-), L=Delta+k², U=U_- on G_-,
q=partial_nu- U, r=partial_nu+ U, where the normals point out of
their respective materials. U is smooth on the closed shell and is
zero on both walls. No PDE is extended through material.

In the shell put rho=|U|, S=rho², J=Im(bar U grad U),
a=|J|²/rho³ off {U=0}, a=0 there, mu=rho a, and
vartheta=U/rho off {U=0}. Values of vartheta on that zero set do not
affect a dx integrals. The amplitude identity of a47c11bc04d476f2 is
L rho_tilde=a dx+sigma>=0, where rho_tilde is the zero extension and
sigma contains both physical walls and all its stated regular sheets.
It is used for a weighted trace estimate, never as a vorticity
classification.

Let E={z in H_0^1(Omega;C):Lz=0} be the ENTIRE shell eigenspace.
In H_a=L²(Omega,a dx;C), with inner product (g,h)_a=int a g bar h
linear first, let T_a be the closed subspace of functions of vartheta.
Let Q_a be the orthogonal projection onto (T_a+E)^perp. Define

    psi_a=Q_a p, f_a=a psi_a, delta_a=||psi_a||_a,
    w=R_-^out f_a, t_a=Tr_+ w.

Here R_-^out f is the unique outgoing solution of Lw=-f in the
complete G_- with zero complete inner trace. R_-^in has the incoming
radiation condition. Compact sources are zero extended from Omega.
PROOF §1 reconstructs this particular canonical source, its bounded
psi_a, and the all-H¹ entrance needed below internally; N04 is not
cited as an accepted fact. In particular delta_a>0,
(psi_a,T_a+E)_a=0, and int f_a bar p=delta_a².

Set N=(-Delta)^(-1), convolution with 1/(4pi|x|). For epsilon>0 set

    beta_e=1_Omega J/(S+epsilon²), omega_e=curl beta_e,
    C=w grad bar U-bar U grad w, C0=1_Omega C,
    A_w=N curl C0,
    V_w=N(t_a bar r delta_Gamma+)-N(1_Omega f_a bar U).

The vector and distribution pairings below are complex bilinear.
Surface distributions use Euclidean area. A_w has a continuous
representative; V_w is continuous. All finite-epsilon pairings are
ordinary integrals or the equivalent weak pairings specified in the proof.

## Proposed result

### 1. Complete finite-regulator source and its evaluated limit

On R³, without nodal excision,

    omega_e=1_Omega 2epsilon² grad(Re U) cross grad(Im U)/(S+epsilon²)²,
    div C0=1_Omega f_a bar U-t_a bar r delta_Gamma+,
    curl C0=2 1_Omega grad w cross grad bar U,
    C0=curl A_w+grad V_w.                                      (1)

There is no wall delta in either curl at positive epsilon. The
complete scalar identity is

    int C0.beta_e=int A_w.omega_e-int V_w div beta_e.             (2)

Define the actual scalar load, zero extended from Omega,

    h_e=2 grad bar U.beta_e+bar U div beta_e.

For every fixed z in H¹(Omega), with no equation imposed on z,

    int z h_e -> -2i int a z bar vartheta.                       (3)

These are continuous all-H¹ functionals uniformly in epsilon.
The proof controls the whole regulator remainder using the accepted
positive amplitude regularization; no vorticity remainder is deleted.
Consequently the exact complete canonical-source evaluation is

    lim_e [int A_w.omega_e-int V_w div beta_e]
        =-2i M_a,
    M_a=(w,vartheta)_a=(psi_a,Q_a z_phi)_a,
    z_phi=R_-^in(a vartheta)|Omega.                             (4)

The finite-epsilon source version is

    int C0.beta_e=int w h_e
        =int f_a R_-^out h_e
        =(psi_a,Q_a conjugate(R_-^out h_e))_a.                 (5)

More explicitly set P_T beta=curl N curl beta and
P_L beta=-grad N div beta. The two individual finite-epsilon loads are

    h_e^T=2 grad bar U.P_T beta_e,
    h_e^L=2 grad bar U.P_L beta_e+bar U div beta_e.

Then int A_w.omega_e=int f_a R_-^out h_e^T and
-int V_w div beta_e=int f_a R_-^out h_e^L, while
h_e^T+h_e^L=h_e. This factorizes BOTH full terms through the same
canonical source, including the outer surface source in V_w.

The trace relation int_Gamma+ t_a conjugate(r_z)=0 holds for every
z in E, including U and bar U. It is not t_a=0. Formula (4) states
the limit of the COMPLETE difference. No global separate limit for
its two terms, and no global vorticity measure classification, is asserted.

For comparison, if A_J=curl N J0 with J0=1_Omega J, then

    int A_J.omega_e=int |J|²/(S+epsilon²) -> int mu>0.            (6)

The positive original-current identity (6) has not been transferred
to the different, generally complex, canonical C0 in (4).

### 2. Actual simple outer divisor: full local measure limit

Only in this part impose exactly the local hypotheses in accepted
e1a550f65eb9c368. In inward Fermi coordinates
X(s,t,n)=x(s,t)-n nu_+(x(s,t)), n>=0, the ACTUAL field has

    U=n b(s,t,n)(t-zeta(s,n)), b nowhere zero,
    x_c=Re zeta=mu_c(s)n²+O(n³),
    eta=-Im zeta=gamma(s)n²+O(n³), |gamma|>=gamma_*>0.

The original wall derivative is partial_n U=e(s,t)t r_0(s,t),
b(s,t,0)=b_0=e r_0, with e real nonzero and r_0 complex nonzero;
gamma=-(1/3)(grad_Gamma arg r_0.grad_Gamma t) at t=0.
All remainders have the derivative bounds of that accepted fact.
No such hypothesis is imposed elsewhere in Omega.

Let Z_c={X(s,0,0)} on a fixed compact subpatch. Extend t by its Fermi
coordinate, let n be inward distance, and orient its unit tangent by

    tau_c=(grad t cross grad n)/|grad t cross grad n| on Z_c.

The regularized vorticities have uniformly bounded total variation
on every compact subpatch and converge there as vector measures to

    (-nu_+ cross grad_Gamma arg b_0) dS|Gamma+
        +pi sign(gamma) tau_c dH¹|Z_c.                         (7)

The first term extends smoothly across t=0; off the divisor it is
exactly -nu_+ cross grad_Gamma arg r. The second coefficient is pi,
not 2pi. It has no amplitude factor, reciprocal metric factor, or
additional real-root-shift term. All those factors are retained in
the proof before the invariant limit is taken.

For a real smooth compact cutoff chi in this patch, define

    W_chi(A_w)=int_Gamma+ chi A_w.(-nu_+ cross grad_Gamma arg b_0)dS
          +pi int_Zc chi sign(gamma) A_w.tau_c dH¹.

This is the actual limit of int chi A_w.omega_e, even though w
need not be C¹. On the interior of the patch put

    alpha=grad arg b+(T grad eta-eta grad T)/(T²+eta²),
    T=t-x_c.

alpha is in L¹ up to the wall and beta_e -> alpha there in L¹.
The COMPLETE local longitudinal scalar has the limit

    lim int chi V_w div beta_e
       =W_chi(A_w)+int A_w.(grad chi cross alpha)
          -int V_w grad chi.alpha-I_chi,
    I_chi=int w bar vartheta (J/rho).grad chi
                        -2i int chi a w bar vartheta.          (8)

All volume integrals in (8) are on Omega. This is an evaluated
compensation identity, including the half-line, regular wall, and
cutoff terms. It supplies no additional annihilation of the half-line.

For completeness, on noncritical inner-wall patches the limit is
nu_- cross grad_Gamma arg q; on noncritical outer patches it is
-nu_+ cross grad_Gamma arg r. Regular interior zero sheets have zero
signed sheet term, and transverse interior zero curves have 2pi times
their tangent oriented by grad Re U cross grad Im U. All other strata
remain in (1)--(5); no estimate removes them.

### 3. Original-source comparison of the line and the full phase moment

For a real smooth density lambda compactly supported on Z_c, set

    m_lambda=lambda tau_c dH¹|Z_c,
    B_lambda=curl N m_lambda,
    h_lambda=2 grad bar U.B_lambda in Omega,
    z_lambda=R_-^out h_lambda.

Then h_lambda is bounded, despite the line kernel, because grad U
vanishes on the actual wall-critical curve. With the complete source,

    int_Zc lambda A_w.tau_c dH¹
        =int_Omega w h_lambda
        =(psi_a,Q_a conjugate(z_lambda))_a,
    |int_Zc lambda A_w.tau_c|
        <=delta_a ||Q_a conjugate(z_lambda)||_a
        <=C delta_a ||lambda||_infinity.                       (9)

Putting lambda=pi sign(gamma) chi|Z_c gives exactly the line term
of (7)--(8). No arbitrary response replaces w in (9).

There is a strict structural conclusion for the full phase moment:

    kappa_phi:=||Q_a z_phi||_a>0,
    M_a=(Q_a p,Q_a z_phi)_a,
    |M_a|<=delta_a kappa_phi.                                  (10)

Its proof uses the nonconstant phase of the ORIGINAL q on an inner
wall patch: the incoming response to the actual smooth local load
a vartheta cannot belong to T_a+E. Thus source orthogonality does
not annihilate the dual response by subspace membership. Equation
(10) does NOT imply M_a!=0 for this particular p. Neither the sign
nor vanishing of that actual cross correlation is proved.

## Consumer and exact limitation

Equations (1)--(5) identify the entire MAIN19 source row as a forced
Green identity with the same canonical source. Equations (7)--(9)
compute its actual half-vorticity coefficient and retain its compensating
longitudinal load. The further comparison (10) rules out eliminating
the moment by phase-plus-resonance membership, at this same original field;
it is not a physical counterpair construction.

No nonradiation of w, opposite inner-plane return, or exclusion of an
original nested pair follows. No new phase-period or fixed-loop result
is claimed. General N, X, CB, and SC remain independently OPEN.
