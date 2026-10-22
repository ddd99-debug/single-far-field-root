# Paired endpoint adjoints and the complete localized-source radiation

Author stage11r2b, activation 20261014T075449Z, round08. PHAROS.
Whole native-review payload derived from the complete B06 version v02,
with the regular-C interval clarification G1. Acceptance is determined
only by the native terminal receipt and fact graph. Its conclusions are
a scoped adjoint limitation and necessary actual-source restrictions,
not a pair exclusion.

## 1. Original physical hypotheses

Fix k>0 and a unit vector d in R3 before choosing the obstacles, and retain
p(x)=exp(ik d dot x), with coefficient exactly one. For i=1,2 let D_i be
nonempty bounded open sets with path-connected materials, complete compact
connected embedded one-sided smooth boundaries Gamma_i, and connected own
exteriors G_i=R3 minus closure(D_i). Let U_i=p+s_i be their actual
sound-soft fields, smooth from their own fluids to their walls, with
(Delta+k^2)U_i=0 in the whole G_i, zero trace on the whole Gamma_i, and
outgoing s_i. Use FF4: s_i(r omega)=exp(ikr)F_i(omega)/(4pi r)+O(r^-2).
Assume F_1=F_2, and let E be the unbounded common-fluid component.

Let gamma be an exposed smooth closed orthogonal intersection curve in
Gamma_1 intersect Gamma_2 intersect boundary(E). Material-outward normals
are nu_i, arclength t is oriented by T=nu_1 cross nu_2, and

    e_1=nu_2, e_2=nu_1,
    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

Here x,y,tau are real smooth functions. The actual tube is
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). The original walls have equations

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

All coefficients include Taylor factorials; every higher actual wall
coefficient is retained. Set delta=b+f, h=1-xX-yY, W=sqrt(h)U,
H_m=Im(X+iY)^m and C_m=Re(X+iY)^m. The common W is used only in the
local union of the two own fluids and in their common exposed jets.
The fourth local material sector is not filled with a PDE solution.

Assume tau=0 on I=(-eta,0), nonzero-twist points approach 0 from the
positive side, and

    C=-2ae-b-ax+ey+xy/2,                 C(0)!=0.

Choose eta>0 sufficiently small that C is nowhere zero on [-eta,0],
and fix I=(-eta,0) with this choice BEFORE defining n or imposing the
leading-phase independence below. Independence on a longer zero arc
containing zeros of C is not a substitute for this hypothesis on I.

Let n be the least nonzero complex normal section degree on I. Define
z_m as the top H_m coefficient of the actual degree-m section W_m in
the harmonic-free normal polynomial convention in the proof. Thus n is
positive even, W_n=A H_n on I, A=z_n, and all lower sections are flat
at 0. Suppose Re A and Im A are independent on I. Accepted
d7d67e80115d22f9 then gives n>=6 and

    w_0=Im(conj(A(0))A'(0)) !=0.

No adjacent nonzero interval is assumed. Infinitely many accumulating
components of {tau!=0} are allowed.

## 2. Complete finite paired adjoint

Put j=n+2, Z=z_j, zeta=(z_2,z_4,...,z_(n-2)),
K_m=m(m+2)/(m+1), and T_m=tau partial_t+tau'/2+(m+1)delta.
The finite prescription in proof Sections 2--3 defines complete smooth
differential loads F_n[zeta], G_n[zeta] and a real second-order operator
R_n=c_2 partial_t^2+c_1 partial_t+c_0, without any division by tau.
It retains every forced section and both full wall substitutions.
The exact actual rows are

    K_n T_n A+F_n[zeta]=0,
    R_n A+K_j T_j Z+G_n[zeta]=0.                    (S1)

This includes the explicit cosine-defect correction between the
first-wall representative and the averaged raw representative. In
particular no lower derivative hidden in that correction is removed.
At 0 the entire Taylor jet of R_n equals that of kappa_n L_n, where

    kappa_n=n(n+4)/[(n+1)(n+3)],
    D=2(ae)'+b'+xa'-ye',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(x^2+y^2)C/4-(2ae+b)k^2+(-ax''+ey'')/4
                              +(xy''+yx'')/8+5x'y'/24,
    L_n A=C A''+[C'+(n+2)D]A'
                 +[(n+1)(n+3)B+(n+1)D'/2+V]A.

For real smooth multipliers alpha,beta the A,Z part of the complete
Lagrange concomitant is

    B_n(alpha,beta;A,Z)=K_n tau alpha A+K_j tau beta Z
                  +c_2 beta A'+[c_1 beta-(c_2 beta)']A.          (S2)

All lower concomitants are the explicit finite integration-by-parts
sums in the proof. At 0 they vanish by actual lower-state flatness.
The formal adjoint of T_m is
T_m^*=-tau partial_t-tau'/2+(m+1)delta.

Consider any two smooth solutions of the homogeneous formal adjoint of
the COMPLETE finite system through (S1), including any of its earlier
lower rows. Let beta_0,beta_1 be their multipliers of the last row.
The endpoint rows on (A(0),A'(0)) furnished by their full concomitants
have determinant

    c_2(0)^2[beta_0(0)beta_1'(0)-beta_1(0)beta_0'(0)]=0.         (S3)

This conclusion also holds for any smooth two-row annihilation that
eliminates Z, whether or not the lower adjoint equations are solved.
It follows from T_j^*beta_b=0 and nonzero-twist points approaching 0.
It does not assume a polynomial bound for a singular inverse.

Conversely two regular solutions of R_n^*beta=0 can recover A(0),A'(0),
with the complete Z and lower-load integrals in proof (4.5). Thus the
nonzero endpoint determinant is retained by a forced adjoint identity.
For the two actual moment kernels themselves, proof (4.4a)--(4.4b)
constructs the regular inhomogeneous adjoints with zero right terminal
data. All lower-state and tau-weighted integrals in that construction
are flat in R, with polynomial cutoff bounds proved only for the
regular R_n adjoint. The nonflat moments remain in the left zero-arc
boundary concomitants, with the direct Z response and entire actual
higher-source tail retained. No singular inverse bound is inferred.
Its scalar current is exactly

    K_n tau w_A=-Im(conj(A)F_n),
    (c_2 w_A)'+(c_1-c_2')w_A
                 =-Im(conj(A)[K_j T_j Z+G_n]),
    w_A=Im(conj(A)A').                              (S4)

The differentiated curved-tube current and distributional source test
in proof Sections 5--6 include their full coefficient, annular, and
interface commutators. They reproduce these forced identities; they
do not supply a second homogeneous restriction on w_0.

The limitation in (S3) is only for this specified regular finite adjoint
elimination. No statement about all possible source comparisons or
about nonexistence of the endpoint branch is claimed.

## 3. Original moments and exact cutoff source

Let o=gamma(0), and use Cartesian coordinates (xi_1,xi_2,z) at o along
(e_1(0),e_2(0),T(0)). Choose a fixed smooth nonnegative radial function
chi, equal one on [0,1] and zero on [2,infinity). Put chi_R(x)=chi(|x-o|/R).
Let U_i^0 be the zero extension only into D_i, and put

    w=U_1^0-U_2^0,
    S=q_1 delta_Gamma1-q_2 delta_Gamma2,
    q_i=partial_(nu_i)U_i,
    S_R=chi_R S, S_R^out=(1-chi_R)S,
    f_R=2 grad chi_R dot grad w+(Delta chi_R)w.

All hidden-fluid values of w are retained. Exactly Lw=S and
L(chi_R w)=S_R+f_R, with L=Delta+k^2. These are distributional zero
extensions and do not assert a physical PDE in material.

For

    phi_0=cos(kz) Re(xi_1+i xi_2)^(n-1),
    phi_1=sin(kz) Re(xi_1+i xi_2)^(n-1)/k,
    Q_b=<S_R,phi_b>=-<f_R,phi_b>,
    I_n=int_R2 chi(sqrt(t^2+r^2))r^(2n-2)dt dr,
    J_n=int_R2 chi(sqrt(t^2+r^2))t^2 r^(2n-2)dt dr,

the full original sources satisfy

    Q_0=n I_n A(0)R^(2n)+O(R^(2n+1)),
    Q_1=n J_n A'(0)R^(2n+2)+O(R^(2n+3)),
    Im(conj(Q_0)Q_1)=n^2 I_n J_n w_0 R^(4n+2)+O(R^(4n+3)).   (S5)

I_n,J_n are strictly positive. Proof Section 4 pairs the ENTIRE finite
source functionals with (S1), with the exact actual higher-source tail
displayed, so (S5) is not obtained by substituting a leading polynomial
for the complete source.

## 4. A different full-source comparison: two radiating channels

On the unit sphere with ordinary area measure define the fixed smooth
Herglotz densities

    g_0(theta)=3 theta_1/(4pi i k),
    g_1(theta)=-15 theta_1 theta_z/(4pi k^2),
    psi_b(x)=int_S2 g_b(theta) exp(ik theta dot(x-o))dtheta.

Both psi_b are real entire Helmholtz solutions, with
psi_0=xi_1+O(|x-o|^3), psi_1=z xi_1+O(|x-o|^4).
They are mathematical adjoints, not additional observed illuminations.
Put P_b=<S_R,psi_b> and define

    I_hat_n=int_R2 chi(sqrt(t^2+r^2))r^n dt dr>0,
    J_hat_n=int_R2 chi(sqrt(t^2+r^2))t^2 r^n dt dr>0.

Then the COMPLETE paired source moments satisfy

    P_0=n I_hat_n A(0)R^(n+2)+O(R^(n+3)),
    P_1=n J_hat_n A'(0)R^(n+4)+O(R^(n+5)),
    Im(conj(P_0)P_1)=n^2 I_hat_n J_hat_n w_0 R^(2n+6)
                                                    +O(R^(2n+7)). (S6)

For each of the two actual real phases a=R,I, let S_R^a be the
corresponding real signed surface source and define its exact outgoing
potential and FF4 far field by

    V_R^a(x)=int Phi_k(x-y) dS_R^a(y),
    Phi_k(z)=exp(ik|z|)/(4pi|z|),
    F_R^a(omega)=int exp(-ik omega dot(y-o))dS_R^a(y).

The radiation Gram matrix is G_R=(int_S2 conj(F_R^a)F_R^b)_(a,b=R,I).
It is real symmetric. It includes both same-wall and both cross-wall
terms, and its entries also equal

    4pi sum_(i,l=1)^2 epsilon_i epsilon_l
      int_Gamma_i int_Gamma_l chi_R(x)chi_R(y)q_i^a(x)q_l^b(y)
                   sinc(k|x-y|)dS_y dS_x,            (S7)

where epsilon_1=1,epsilon_2=-1 and sinc(s)=sin(s)/s, sinc(0)=1.
No cross-wall term or critical source zero is omitted.

For all sufficiently small R, G_R is positive definite, and

    liminf_(R->0) det G_R/R^(4n+12)
       >=(16pi^2 k^6/45)n^4 I_hat_n^2 J_hat_n^2 w_0^2 >0,
    det G_R <= C_rad R^(4n+12).                      (S8)

Equivalently, the singular values of the real map
(v_R,v_I) -> v_R F_R^R+v_I F_R^I in L2(S2) satisfy

    c R^(n+2)<=s_max<=C R^(n+2),
    c R^(n+4)<=s_min<=C R^(n+4).                     (S9)

The constants depend on the fixed actual pair, k,chi and its smooth
jets, not on R. The proof explicitly retains the arbitrary n+2 response
when establishing the upper estimate for the phase with A(0)=0.

The entire complementary ORIGINAL source S_R^out radiates with far
fields -F_R^R,-F_R^I. The complete annular load f_R does so as well.
Consequently the local/complementary four-column radiation Gram matrix
is exactly [[G_R,-G_R],[-G_R,G_R]]. It has rank two, with the scales in
(S8)--(S9); the complementary source is not replaced by a remainder.

There is a stronger complete leading-coefficient statement. Put
sigma=(-1)^(n/2), v_normal=e_1(0)+sigma e_2(0), and
c_geo=(n+1)(sigma a(0)-e(0)). Rotate only the real phase basis so that
A(0)=a_*=|A(0)|>0, and write b_*=Im A'(0)=w_0/a_* in that basis.
For its imaginary phase, define the real scalar m_* and real vector p_*
by the actual source moment limits

    m_*=lim_(R->0) R^(-n-4)<S_R^I,1>,
    p_*=lim_(R->0) R^(-n-4)<S_R^I,x-o>.               (S10)

These limits exist; proof Appendix A gives finite coefficient-extraction
formulas retaining the entire n+2 response and every required wall term.
The two complete leading radiation profiles are

 F_R^R/R^(n+2) -> n a_* I_hat_n[c_geo-ik v_normal dot omega],
 F_R^I/R^(n+4) -> m_*-ik p_* dot omega
       -k^2 n b_* J_hat_n (T(0) dot omega)(v_normal dot omega), (S11)

uniformly on the sphere. Thus det G_R/R^(4n+12) has an actual limit,
not only a liminf. Its exact value is

 (4pi)^2 n^2 a_*^2 I_hat_n^2
  { (c_geo^2+2k^2/3)
       [m_*^2+(k^2/3)|p_*|^2+(2k^4/15)n^2 b_*^2 J_hat_n^2]
                   -[c_geo m_*+(k^2/3)v_normal dot p_*]^2 }. (S12)

In particular this limit is at least

 (32pi^2 k^4/15)n^4 I_hat_n^2 J_hat_n^2 w_0^2
                                      (c_geo^2+2k^2/3)>0. (S13)

The arbitrary successor and all other terms in m_*,p_* remain in the
nonnegative degree-zero/degree-one Gram contribution of (S12). They
cannot cancel the displayed degree-two spherical harmonic in (S11).
This is a restriction on the radiation of the complete actual source,
not a claim that the successor itself or its wall current vanishes.
More explicitly, writing z_*=Im Z(0) in that same phase basis, its
entire contribution to the second profile is

 (n+2)I_hat_(n+2) z_*
   [(n+3)(-sigma a(0)-e(0))-ik(e_1(0)-sigma e_2(0))dot omega]. (S14)

All Z'(0) terms at this order cancel by the displayed Taylor parity;
higher Z derivatives remain at higher orders. The exact determinant
(S12) is strictly convex in this actual successor scalar, as evaluated
in proof (A6), while the nonzero quadratic harmonic persists for every
value. This does not prescribe or optimize a physical source.

## 5. Scope and first unresolved implication

The new adjoint rank statement (S3) prevents a particular regular finite
elimination from observing the two endpoint coordinates. The alternative
(S6)--(S9) is a full-source radiation restriction with exact constants
and actual compensating sources. It does not give an upper bound from
the flat lower conormal state. A contradiction would still require an
independent o(R^(4n+12)) upper bound for this entire radiation determinant,
or another incompatible original-source condition. Such a bound is not
assumed or proved. Whole-field doubling is not used.

No physical counterpair, changed wall, extra measured data, analytic
boundary, removed resonance, or hidden-fluid equality occurs. General
N, X, CB and SC remain OPEN. This whole object's verification status
is determined only by its native terminal receipt and actual fact graph.
