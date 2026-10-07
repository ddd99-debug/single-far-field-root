# Complete tail and core: calculation and boundary of the attempt

This is a failure analysis with explicit physical equations. It is not a
new solved nonlinear tail or a theorem extending C095.

## Actual real derivative and exact normalization

At FULL ZERO use a=e^(-i chi)partial_nuA U, b=e^(-i chi)partial_nuB U,
E=Tr_B P_A, M f=f|B-E(f|A). For real normal velocities h,k,

    -E(a h)+b k+M(e^(-i chi)delta_g)=0.

Define R f=Re f-(u/v)Im f, S f=Im f/v, b_R=R b and
J_b f=S f-(S b/b_R)R f. This chart is legal only with its proved complex
reciprocal bound. Its positive-inner real operator and source are

    A h=(v alpha/gamma)J_b E(a h),
    e(f)=(v alpha/gamma)J_b M(e^(-i chi)f).

The real outer speed is k=-R[M(e^(-i chi)f)-E(a h)]/b_R when the complete
phase equation holds. No normal zero is canceled by illegal division. Away
from full zero, the actual evaluation/tangential/area terms must be retained.

For the common-meridian geometry let m_1,m_Q be its actual real gauge
factors, N the angular degree operator, and

    K=Q^(-N) m_1^(1/2) E Q^(-1/2) m_Q^(-1/2),
    C_Q(f)=Q^(-N) M_f Q^N.

Here M_f denotes multiplication. Before dividing by the phase denominator,
the exact normalized real operator is

    Q^(-N) Im(b# E(a h))
      =Q^(1/2)/(2i) [
         C_Q(b# m_1^(-1/2)) K M_(m_Q^(1/2)a)
        -C_Q(b m_1^(-1/2)) K# M_(m_Q^(1/2)a#)] h.

The symbol # is coefficient reflection, including the FULL kernel of K.
This follows by inserting the exact transfer factorization and reflecting
real h; reflection commutes with real Q^N. Invertibility of K alone gives
no lower bound for this DIFFERENCE. Its multipliers and their transported
complex norms come from the same actual source and geometry.

At a full zero they can be computed physically as

    a=e^(-i chi)D_A g, b=e^(-i chi)D_B g,
    D_C f=partial_nuC f-T_C(f|boundary C),

where T_C is the complete outgoing exterior DtN. The formula at B is legal
because the actual outgoing field restricts to its exterior. Both normals
contain the (1-t) auxiliary and t plane responses. Varying geometry changes
both D_C, K, Q and all gauge/pullback factors; no fixed seed polynomial can
replace them.

## All rows, all source columns and centering

The inner space is real A_sigma^(1/4); output is nonconstant real
A_(sigma+log(1/Q))^(1/4). High row n+3 matches input n and is divided by
D_n(Q)=(Q/Qbar)^(n+1)D_n(u). The seed definitions of D_n distinguish n<32
and n>=32. For a head n<N, the output tail begins at N+3. Finite output
rows 1,...,N+2 survive. The physical flux determines row0 with the actual
weight J_B b_R; it is not identically the seed zero row on deformed states.

Only if the full real tail T=A_TT is invertible in the declared spaces:

    hT=T^-1(eT-A_TH hH),
    K_core hH=r, K_core=A_HH-A_HT T^-1 A_TH,
    r=eH-A_HT T^-1 eT.

The actual barycenter derivative ell(h)=|A|^-1 integral_Awall
(y3-centroid3(A))h dS gives the additional row

    (ell_H-ell_T T^-1 A_TH)hH=-ell_T T^-1 eT.

Each real source column gets BOTH feedbacks as well. The complete source is

    delta_g=(p-H)delta_t+(1-t)[H_z delta_z+H_u delta_u+iH delta_chi
                                  +Q1,z delta_c1+Q2,z delta_c2].

H_z and H_u include derivatives of the controlled terms. At a full zero,
M(p-H)=Mp/(1-t)=-MH/t on the respective nonzero-denominator domains.
These identities do not create a state or a freely adjustable forcing.

For tau_A=e3 dot nu_A and tau_B=e3 dot nu_B,
ell(tau_A)=1 and A tau_A=-e((1-t)H_z). Hence, after solving ALL high rows,
the source-center column has exactly zero remaining two-row compatibility.
It fits the centering coordinate; it is not a third independent source
compatibility control. At a hypothetical plane endpoint the same translation
is a kernel; a late-tail inverse can coexist with a singular finite core.

## The actual local estimate obtained and its limit

Author B works on precisely the old selected zero-control set, properly
centered. With spare width eta>0 and all old hypotheses, the normalized
operator differs from its seed by O(t) at sigma and sigma+eta. Its true
two-row affine forcing is O(t). The control matrix is -epsilon I+O(epsilon t),
epsilon=1-t; center compatibility is exactly zero and lambda columns are O(t).
The resulting augmented tangent has bounded analytic wall/center norm and
c_dot=O(t), with no assertion that c_dot=0.

For sufficiently late N the full local tail inverse has norm <=4. Its
explicit source-specific bound is

    ||hT||_sigma <=4[2 W_N+C t exp(-eta N)
             +(20 sqrt(3)exp(3 sigma)rho_N+C t)||hH||_sigma],
    W_N^2=sum_(n>=N)exp(2 sigma n)(n+1)^(-1/2)
                        [20000*70^n/(2n-1)!!]^2,
    rho_N=16*7^(2N+1)/[(2N+1)!!(2N-1)!!].

The factorial term is the OLD seed contribution. The moved-state terms
are only bounded at the declared stronger analytic width. They are not
silently assigned the same factorial constant. This is a proved-form
old-neighborhood perturbation calculation at author level, not a new tube.

On a fixed-first-field actual augmented germ, A further computes the
complete source-driven inner normal variation

    a_dot=e^(-i chi)D_a p-a0-(T_a+2/a_seed)(a0 h).

Its infinite angular terms survive centering. In the common-meridian
coordinates, the tangential transport and derivatives of K,m_1,m_Q,Q
must still be included. This term alone cannot be called a high-row
ellipticity loss or a new inverse bound.

## A source-specific finite-core test, after the COMPLETE solve

Write C_s(f) for the actual two-row compatibility after solving all shape
high rows at a state where that solve is proved. This is REAL-linear.
Decompose the actual source, with every real control retained, as

    H=H0+zeta K0,
    H0=e^(i(chi-z))[-i H_0(a_seed)]j0(|y+z e3|).

K0 is exactly H_u: it includes the degree-three term and both controlled
degree-one/two terms with their u derivatives. Let

    r=C_s(p-H), ri=C_s(i(p-H)), m=C_s(H0/zeta), D=|zeta|^2.

The diagnostic quadrature ri is not a freely allowed second incident wave.
From M g=0, real linearity gives C_s(p)=epsilon r,
C_s(i p)=epsilon ri, C_s(H)=-t r and C_s(iH)=-t ri. Thus the TRUE
lambda columns, not an arbitrary model matrix, are

    au=-epsilon[t(u r-v ri)/D+m], achi=-epsilon t ri.

For t_dot=1 the full remaining equation is

    r+au u_dot+achi chi_dot+epsilon D_s c_dot=0,
    D_s=[C_s(Q1,z),C_s(Q2,z)].

The center column cancels in these rows exactly, while remaining in the
actual barycenter equation. Set Delta=det(r,ri) and
kappa=(t u/D)Delta+det(m,ri). In a NONDEGENERATE chart, direct Cramer's
rule gives, when c_dot=0,

    u_dot=Delta/(epsilon kappa),
    chi_dot=[(t v/D)Delta+det(m,r)]/(epsilon t kappa).

This identifies the required SOURCE-RELATIVE comparison rather than a
worst-direction inverse norm. Neither a useful bound on these ratios nor
a proved passage when kappa=0 has been established beyond the old section.
If kappa=0, the undivided real column equation must be used; it is not
permissible to divide or declare impossibility. This is the author B
closure test, independently algebra-checked by the lead, not a new
nonconditional continuation theorem.

## First unproved arrow

No estimate controls the complete reflected product difference and its
true forcing on an attained, genuinely larger centered geometry set.
The local O(t) residual and O(t) lambda columns give no finite-core lower
bound, regular choice or cumulative continuation. The nonlinear tail also
requires the full scale iteration and its width/geometry budget. A generic
Schur formula or fixed-space IFT does not establish these missing estimates.

The independent physical-current route retains both Cauchy datasets and
reduces to M_A=M_B; it supplies no strict ordering to replace this missing
analytic estimate. Therefore no route selected here establishes a new
original-plane return or full-class CB/SC exclusion.

Not established here does NOT mean impossible. In particular, if the old
selected control map is real analytic in finite parameters (t,u,chi), a
finite-dimensional curve-selection argument may supply a ramified locally
integrable zero selection, even though the walls contain complete infinite
modes. No such local corollary is ruled out or counted as a new C102 result.
It would not enlarge the old t interval. The main missing arrow is the
protected actual state set BEYOND the old section, not an assertion that
the known local zero set forbids any continuous selection.
