# B06 complete source comparison

Author stage11r2b, round06, activation 20261014T075449Z. PHAROS.
AUTHOR_UNVERIFIED. Carrying statement/proof: STATEMENT.md and PROOF.md,
version v02, including the complete Appendix A. No native submission.

## What the paired transport test actually does

The original q_i=partial_(nu_i)U_i are never prescribed or truncated as
physical data. Their exact cutoff moments are

 Q_b=int_Gamma1 chi_R q_1 phi_b-int_Gamma2 chi_R q_2 phi_b
                         =-int f_R phi_b,
 f_R=2 grad chi_R dot grad(U_1^0-U_2^0)
                               +(Delta chi_R)(U_1^0-U_2^0).

Here U_i^0 is zero only in its own material. Every hidden-fluid
difference remains in the compact relative field. The original entire
tests are phi_0=cos(kz)Re(xi_1+i xi_2)^(n-1) and
phi_1=sin(kz)Re(xi_1+i xi_2)^(n-1)/k. Their exact endpoint coefficients
are n I_n A(0), n J_n A'(0), with

 I_n=int_R2 chi(sqrt(t^2+r^2))r^(2n-2)dt dr,
 J_n=int_R2 chi(sqrt(t^2+r^2))t^2 r^(2n-2)dt dr.

These are bare source integrals, with no 4pi factor. If
c_m=int_0^(2pi) sin^m(theta)dtheta for nonnegative even m, then

 c_m=2pi m!/[2^m((m/2)!)^2],
 I_n=c_(2n-2) int_0^2 chi(rho)rho^(2n-1)drho,
 J_n=c_(2n-2)/(2n) int_0^2 chi(rho)rho^(2n+1)drho.

The angular formulas follow from integration by parts and c_0=2pi.
The signs use e_1=nu_2,e_2=nu_1 and the second wall (-f_2,r), so the
leading q_2 coefficient is -n(-1)^(n/2)A. Taylor factorials are included
in the wall and source coefficients throughout.

The complete finite source functional is proof (4.2)--(4.4). Its two
transport rows are obtained from the exact first-wall recursion by

 Rcal_(n+4) -> Rcal_(n+4)+D_(n+2)Rcal_(n+2)/(2(n+2)).

This operation is necessary: the averaged raw second-order column and
the first-wall column differ by a cosine response proportional to
T_n A. In the actual forced tower T_n A is not zero. The new lower
load is G_n^raw+D_(n+2)F_n/(2(n+2)), including F_n'' and all coefficient
derivatives, rather than the old homogeneous raw row.

With this correction the smooth two-row adjoint has the complete
concomitant

 K_n tau alpha A+K_(n+2)tau beta Z
                 +c_2 beta A'+[c_1 beta-(c_2 beta)']A
                 +the explicit lower concomitants of proof (3.1).

Eliminating Z forces T_(n+2)^*beta=0. Two smooth beta's then have
zero endpoint Wronskian because tau!=0 at points approaching 0.
Every lower concomitant vanishes at 0; the resulting endpoint matrix
has determinant zero. The result does not require one adjacent twist
component. It is a complete limitation of this regular elimination,
not a statement that singular adjoints or all PDE tests fail.

Two regular adjoints of R_n alone recover (A(0),A'(0)); their retained
load is exactly

 int beta[K_(n+2)T_(n+2)Z+G_n],

or its full integrated-by-parts expression in proof (4.6). The resulting
current identity is c_2 w_A'+c_1 w_A=-Im(conj(A)H), H being that full
load. Combining it with the lower row gives proof (4.8), which is
dependent by explicit undivided algebra. It does not make w_0 zero.

## The PDE and interface terms that must accompany that calculation

Proof (4.4a)--(4.4b) constructs the adjoints for the two actual moment
kernels: solve R_n^*beta_b=m_(b,A) with zero right terminal data. The
regular companion formula is explicit, and its finite polynomial
cutoff bounds are proved without tau division. All lower-state and
tau-weighted integrals in that pairing are flat; the nonflat source
moments remain in the left zero-arc boundary concomitants. The direct
Z moment and the complete higher-source tail are still printed. This
is the complete dependence calculation for the specified paired test,
not just a statement that an adjoint might exist.

The exact gauged PDE is div(A_metric grad W)+V_metric W=0, and

 [Lcal,partial_t]=-div(A_metric,t grad)-V_metric,t.

The longitudinal derivative of the current includes
u A_metric,t grad v-v A_metric,t grad u. Its divergence cancels the
inhomogeneity of the differentiated phases exactly. The current of
both differentiated phases instead has the complete right side
u_t C_t v-v_t C_t u. Neither is a new zero-source conservation law.

In physical coordinates the differentiated source relation is proof
(6.3), with all terms printed in (6.1)--(6.2). In particular it includes

 2 sum_i epsilon_i q_i[nu_i^T(grad B_vec)nu_i]delta_Gamma_i,
 2 sum_i epsilon_i(partial_(nu_i)chi_R)(B_vec dot nu_i)
                                                    q_i delta_Gamma_i.

The second surface term remains even for a constant Cartesian derivative.
The longitudinal derivative does not acquire free zero boundary data.
The same-origin cap current is pi w_0 R^(2n+2)/[8(n+1)] at the endpoint;
it is nonzero. Its radial derivative response contains both P and Z
in proof (5.5). This avoids the earlier distinct-origin scalar current
which carried a factor tau.

## A different actual-source comparison, carried through completely

The fixed smooth Herglotz adjoints with sphere densities

 g_0=3theta_1/(4pi i k),
 g_1=-15theta_1theta_z/(4pi k^2)

have leading terms xi_1 and zxi_1. They are entire Helmholtz tests;
no additional physical measurements are supplied. Their source moments
are

 P_0=n I_hat_n A(0)R^(n+2)+O(R^(n+3)),
 P_1=n J_hat_n A'(0)R^(n+4)+O(R^(n+5)),

where I_hat_n=int_R2 chi r^n and J_hat_n=int_R2 chi t^2r^n.
In radial form these are c_n int chi rho^(n+1) and
c_n/(n+2) int chi rho^(n+3). They are positive for every even n.

Let F_R^R,F_R^I be the outgoing FF4 far fields of the ENTIRE two
real signed sources chi_R(q_1 delta_Gamma1-q_2 delta_Gamma2).
Their Gram matrix is the full four-wall-pair sinc integral (S7), not
a selected diagonal energy. Orthogonal projection on g_0,g_1 gives

 det G_R >=(16pi^2 k^6/45)Im(conj(P_0)P_1)^2.

The sharp singular scales are R^(n+2) and R^(n+4). The upper estimate
for the smaller scale retains Z and its whole forced odd response:
all possible lower terms vanish by finite Taylor parity, and Z enters
the order R^(n+4) radiation rather than being discarded.

Appendix A computes the complete leading profiles, not only a lower
bound. With sigma=(-1)^(n/2), v_normal=e_1+sigma e_2,
c_geo=(n+1)(sigma a_0-e_0), and the phase basis A_0=a_*>0,
b_*=w_0/a_*, they are

 n a_* I_hat_n[c_geo-ik v_normal dot omega],
 m_*-ik p_* dot omega
       -k^2 n b_* J_hat_n(T dot omega)(v_normal dot omega).

The real m_*,p_* are fully specified by finite original-source
coefficient extraction in (A2). All their contributions remain in
the exact limiting Gram determinant (S12). The forced quadratic
spherical harmonic is orthogonal to the entire degree-zero and
degree-one response; the latter has a nonnegative Gram contribution.
Consequently

 lim det G_R/R^(4n+12)
  >=(32pi^2 k^4/15)n^4 I_hat_n^2 J_hat_n^2 w_0^2
                                        (c_geo^2+2k^2/3)>0.

This includes the stronger universal constant 64pi^2 k^6/45. The
unrestricted actual successor cannot cancel that quadratic harmonic.
Its entire leading response is also explicitly evaluated in proof
(A4)--(A6): it is a constant-plus-dipole profile along the orthogonal
normal vector e_1-sigma e_2, with coefficient (n+2)I_hat_(n+2)Im Z(0).
The exact determinant is strictly convex in that actual scalar, and
Z'(0) contributes zero at this order by integration parity. No response
is discarded or chosen freely to stand in for the original field.

Both the COMPLETE remaining original source (1-chi_R)S and the COMPLETE
annular load f_R radiate with the exact opposite far fields. The full
local/complementary Gram matrix is [[G_R,-G_R],[-G_R,G_R]]. Thus two
correlated radiating channels must be compensated by the rest of the
original source. This is a full-source restriction, not a claim that
those compensating terms are absent or small.

## What is still needed

No step above proves that the original determinant is o(R^(4n+2)).
The adjoint elimination has been evaluated, and the alternate source
comparison has a complete nonzero coefficient and matching upper
scales. The remaining route to exclusion would require an independent
restriction on the actual compensating source, strong enough to make
the entire radiation determinant o(R^(4n+12)), or an incompatible
condition retaining the same source state. Flat lower edge coefficients
alone do not give that restriction in these calculations.

Whole-field doubling, scalar current conservation, and positivity of a
selected diagonal Gram entry are not substituted for it. No conclusion
that the entire endpoint mechanism is refuted is made. General X and
the same-origin n>=6 endpoint exclusion remain open.
