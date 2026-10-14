---
fact_id: c199c6b3b0cd3c89
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [d7d67e80115d22f9, 13151e527ea18cb0, 352e15c5acb74e86, e134fee5ad2d6fa8, 2c98210dc59fde04, edce6d1507222d53]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Complete proof attempt: finite paired adjoint and original-source radiation

Stage 20261014T075449Z, author stage11r2b, round08. PHAROS.
Complete B06 version v02 with the regular-C entrance clarification G1.
This is the whole native-review proof; only the native receipt and actual
fact graph determine acceptance.
This whole proof uses accepted facts d7d67e80115d22f9,
13151e527ea18cb0, 352e15c5acb74e86, e134fee5ad2d6fa8,
2c98210dc59fde04 and edce6d1507222d53 at the scopes identified below.
B04 is source advice; its moment calculation is reconstructed here.
All symbols and original physical hypotheses are in STATEMENT.md.

## 1. Actual-fluid entrance and endpoint Taylor data

Accepted e134fee5ad2d6fa8 identifies the full exposed one-sided jets.
Locally put y_1=Y-f_1(t,X), y_2=X+f_2(t,Y). The own fluids are y_1>0
and y_2>0. The positive quadrant is connected and meets E, so the
fields agree there. They glue only on the union of these two fluids;
the negative-negative quadrant is missing material. Every Taylor
coefficient below is a jet of a smooth own-fluid extension, not a PDE
extension through that missing quadrant. Hidden components elsewhere
are retained separately in the actual difference field.

Fact 352e15c5acb74e86 makes delta flat at 0 since tau is flat there.
Fact e134fee5ad2d6fa8 makes delta=0 on I. The statement fixes eta so
C is nowhere zero on [-eta,0] BEFORE defining the least degree n and
assuming independence of Re A,Im A on that same I=(-eta,0). A finite
least normal degree exists by the whole physical-phase finite-order
conclusion of 2c98210dc59fde04. This does not assert finite order of
any selected section or transfer independence from a longer singular-C
arc. The lower sections W_m, m<n, vanish on this fixed I and are smooth
across 0; all their t derivatives are therefore flat at 0. Fact
d7d67e80115d22f9 now applies on exactly its regular endpoint interval:
it gives w_0!=0 and excludes n=2,4 in precisely this alternative.
No claim is made that the lower sections vanish on the positive side.

The complete conormal conversion of that fact is

 q_1=mu_1 W_Y(t,r,f_1),
 mu_1=h^(-1/2){1+f_(1,r)^2
          +h^-2[f_(1,t)+tau(r+f_1 f_(1,r))]^2}^(1/2),
 q_2=mu_2 W_X(t,-f_2,r),
 mu_2=h^(-1/2){1+f_(2,r)^2
          +h^-2[f_(2,t)+tau(r+f_2 f_(2,r))]^2}^(1/2).          (1.1)

The h in each multiplier is evaluated on its wall. These are actual
material-outward normals and positive real multipliers. Put l=n-1,
sigma=(-1)^(n/2), A_0=A(0), A_1=A'(0), and use a subscript 0 for
geometric evaluation at 0. The first odd section is
W_(n+1)=-nA[a C_(n+1)+e H_(n+1)]. Thus (1.1) gives

 q_1(t,r)=nA_0 r^l+nA_1 t r^l
              +n[x_0/2-(n+1)e_0]A_0 r^(l+1)+O((|t|+|r|)^(l+2)),
 q_2(t,r)=-n sigma A_0 r^l-n sigma A_1 t r^l
              -n sigma[y_0/2+(n+1)a_0]A_0 r^(l+1)
                                                   +O((|t|+|r|)^(l+2)). (1.2)

All lower flat coefficients are included in these remainders by finite
Taylor's theorem. They are not set to zero as functions on t>0.

In the fixed Cartesian coordinates centered at o, the original wall maps
have complete degree-two terms

 Gamma_1: (xi_1,xi_2,z)=(r+x_0t^2/2,
                   a_0r^2+y_0t^2/2,t-x_0tr)+O((|t|+|r|)^3),
 Gamma_2: (xi_1,xi_2,z)=(-e_0r^2+x_0t^2/2,
                   r+y_0t^2/2,t-y_0tr)+O((|t|+|r|)^3).        (1.3)

This follows from the frame equations; tau(0)=0 removes the degree-two
mixed normal rotation. The area factors are 1-x_0r+O((|t|+|r|)^2)
and 1-y_0r+O((|t|+|r|)^2). Writing rho_0=sqrt(t^2+r^2), the first
cutoff corrections are

 -x_0 r t^2 chi'(rho_0/R)/(2R rho_0),
 -y_0 r t^2 chi'(rho_0/R)/(2R rho_0),                         (1.4)

respectively. They are even in t. Near rho_0=0, chi is constant, so
the formulas are smooth. These terms are needed for both moment pairs.

## 2. Complete finite rows and the cosine-defect correction

Here the entire finite construction is specified so that no lower load
means an unspecified error. Put rho=xX+yY, J=-Y partial_X+X partial_Y,
D_t=partial_t-tau J, beta_geo=D_t rho, K=x^2+y^2. The exact gauged
operator supplied by 352e15c5acb74e86 is

 Lcal=Delta_perp+D_t(h^-2 D_t)+k^2+K/(4h^2)
                    +(D_t beta_geo)/(2h^3)+5beta_geo^2/(4h^4). (2.1)

Its degree-a part outside Delta_perp is

 Q_a=(a+1)rho^a(D_t^2+K/4)
       +a(a+1)rho^(a-1)beta_geo D_t
       +a(a+1)rho^(a-1)(D_t beta_geo)/4
       +5a(a-1)(a+1)rho^(a-2)beta_geo^2/24+k^2 1_(a=0).      (2.2)

Terms with zero prefactor are omitted before powers are taken.
The degree-r source and both ENTIRE lower-wall shifts are

 G_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a),
 S_(i,r)=sum_(ell<r) sum_(q=1)^ell
       [(partial_(w_i)^q W_ell)(v_i)/q!]
                            [u^(r-ell+q)] f_i(t,u)^q,         (2.3)

where v_1=(1,0),w_1=(0,1),v_2=(0,1),w_2=(-1,0). The last bracket
is coefficient extraction, with no discarded wall coefficient.
Let P_r be the harmonic-free inverse of Delta_perp: on a term
(X^2+Y^2)^q H_m or its cosine counterpart, it multiplies by X^2+Y^2
and divides by 4(q+1)(m+q+1). The identity obtained by applying
Delta_perp verifies this inverse, including C_0=1.

Set c_r^ray=-S_(1,r)-(P_r G_r)(v_1). At odd r the section is

 W_r=P_rG_r+c_r^ray C_r+
             [-S_(2,r)-(P_rG_r)(v_2)]H_r/sin(rpi/2).          (2.4)

At positive even r it is W_r=P_rG_r+c_r^ray C_r+z_r H_r, and its
compatibility is the full residual

 Rcal_r=Pi_r G_r+r[S_(1,r)-sigma_r S_(2,r)],
 Pi_r P=int_0^(pi/2) sin(rtheta)P(cos theta,sin theta)dtheta,
 sigma_r=(-1)^(r/2).                                        (2.5)

W_0=W_1=0. Integration by parts gives
Pi_r Delta_perp W_r=r[W_r(v_1)-sigma_rW_r(v_2)], proving (2.5).
Only nonzero integer constants have been divided out.

At degree n+2 the new A column and its whole odd response have residual
K_n T_n A. Consequently

    Rcal_(n+2)=K_n T_n A+F_n[zeta].                         (2.6)

F_n is computed by (2.2)--(2.5) with A=0 and every earlier coordinate
unchanged. At degree n+4, set A=Z=0 in the same recursion to define
G_n^raw[zeta]. It includes the entire forced degree-n and degree-(n+2)
sections caused by lower coordinates. By linearity the full row is

    Rcal_(n+4)=K_j T_j Z+M_n A+G_n^raw[zeta], j=n+2.       (2.7)

We now identify M_n without losing the lower first-row source. For a
test amplitude A, the averaged raw column of accepted
352e15c5acb74e86 Sections 3--4 is

 V_n=A H_n,
 V_(n+1)=-nA[a C_(n+1)+e H_(n+1)],
 V_(n+2)=r_perp^2(P H_n+Q C_n)+B_n C_(n+2),
 P=-[A''+(k^2+K/4-n^2tau^2)A]/[4(n+1)],
 Q=n(2tau A'+tau' A)/[4(n+1)],
 B_n=n[(f-b)/2+(n+1)ae]A.                                (2.8)

Here r_perp^2=X^2+Y^2. Define V_(n+3) by the complete odd prescription
(2.3)--(2.4) using these three polynomials, with all other lower
sections zero. Define R_n A by (2.5) at r=n+4 from this entire column.
This is an explicit finite definition for every coefficient of R_n,
equivalent to the complete raw formula (4.5) of the accepted fact.
No unknown Z or lower column is omitted from (2.7); they were separated
only by linearity and are restored there.

R_n is of order at most two. Indeed the only possible third/fourth
derivatives of A occur in Q_0[r_perp^2(PH_n+QC_n)]. That polynomial
has only angular modes H_n,C_n, both annihilated by Pi_(n+4).
Q_0(B_n C_(n+2)), Q_1 V_(n+1), Q_2 V_n, the degree-n+3 wall
response, and all remaining wall shifts have at most two derivatives.
This also explains why the complete radial particular section cannot
be dropped before taking the projection.

The first-wall convention in (2.4) instead uses C_j coefficient
n[-b+(n+1)ae]A-Q. Its difference from B_n is

    eta=-n T_n A/[2(n+1)].                                (2.9)

Adding eta C_j changes no degree-(j+1) section: the transverse source
at that degree does not see W_j, and the first normal derivatives of
C_j on both rays are zero. Its complete next residual is

 D_j eta=-(j+2)/(2(j+1))
       {eta''+[k^2+K/4-j^2tau^2
                      +j(j^2-1)(a^2+e^2)]eta}.             (2.10)

To check every term, Pi_(j+2)C_j=(j+2)/(2(j+1)) whereas
Pi_(j+2)H_j=0. Thus -Q_0(eta C_j) gives the first differential and
potential terms in (2.10). The two quadratic-wall shifts give
-j(j-1)(a^2+e^2)eta/2 in their signed difference; multiplying by
j+2 yields the remaining term. Cubic first-normal shifts are zero.
There is no odd response to contribute a further wall term.

Equations (2.7)--(2.10) prove

 M_n=R_n-D_j(K_n T_n)/(2j),
 G_n=G_n^raw+D_j F_n/(2j),
 Rcal_(n+4)+D_j Rcal_(n+2)/(2j)
             =R_n A+K_j T_j Z+G_n[zeta].                    (2.11)

The left side is zero for the actual field. This is the required
undivided finite differential row operation. In particular the
derivatives D_j F_n are retained, including all derivatives of each
lower coordinate and of its geometric multipliers.

On I, R_n=kappa_n L_n by accepted 13151e527ea18cb0, with the exact
constants in STATEMENT.md. At 0, tau,delta and all their derivatives
vanish. Formula (2.2), (2.3), and (2.8) are finite smooth differential
polynomials, so replacing tau=delta=0 changes each coefficient by a
function flat at 0. Hence the entire Taylor jet of R_n at 0 agrees
with kappa_n L_n. In particular c_2(0)=kappa_n C(0)!=0. Shrink the
neighborhood so c_2 stays nonzero; this does not divide by tau.

## 3. Exact complete finite Lagrange pairing and rank loss

For any scalar differential operator P=sum_(r=0)^m p_r partial_t^r,
define its formal adjoint and concomitant by

 P^*lambda=sum_(r=0)^m(-partial_t)^r(p_r lambda),
 B_P(lambda,u)=sum_(r=1)^m sum_(h=0)^(r-1)
                   (-1)^h partial_t^h(p_r lambda)u^(r-1-h). (3.1)

Differentiation telescopes to lambda Pu-uP^*lambda=partial_t B_P.
Apply this entry by entry to the FULL lower rows (2.6) and their
predecessors and the normalized last row (2.11). This defines one
finite differential matrix P_total on (zeta,A,Z), with no divided
coefficient. It gives

    lambda^T P_total z-z^T P_total^*lambda
                            =partial_t B_total(lambda,z). (3.2)

All operators on zeta are the coefficients produced by (2.2)--(2.5)
and (2.11); (3.1) specifies every derivative boundary term. The A,Z
part of B_total is precisely

 K_n tau alpha A+K_j tau beta Z
                +c_2 beta A'+[c_1 beta-(c_2 beta)']A.        (3.3)

There is no A contribution from earlier rows since they are triangular.
The last-column adjoint equation is K_j T_j^*beta=0. If lambda_0 and
lambda_1 are two smooth homogeneous adjoints, subtraction of their
last equations multiplied by beta_1,beta_0 yields

    tau(beta_0 beta_1'-beta_1 beta_0')=0.                    (3.4)

At nonzero-twist points the beta Wronskian is zero. Such points approach
0 by hypothesis; continuity makes it zero at 0. This uses neither a
single neighboring component nor a uniform fundamental matrix on
accumulating components.

All lower-state terms in (3.1) vanish at 0 because all derivatives of
zeta are flat. The two tau terms in (3.3) also vanish, since the adjoint
is smooth. The row on (A(0),A'(0)) is therefore

    ((c_1-c_2')beta-c_2 beta', c_2 beta)|_(t=0).            (3.5)

The determinant of two such rows is c_2(0)^2 times the beta Wronskian
in (3.4), hence zero. This proves the stated adjoint rank loss for the
whole finite system, not merely for an isolated leading scalar row.
Even when the earlier adjoint equations are left unsolved, annihilation
of Z still imposes (3.4), so the same endpoint limitation holds.

This conclusion is not applied to singular adjoints. If alpha grows
so that tau alpha has a nonzero endpoint trace, or beta lacks the needed
smooth traces, terms previously zero may survive. No bound for such
singular solutions is inferred from this calculation.

## 4. The original two moments paired with all finite rows

The zero Dirichlet trace and accepted edce6d1507222d53 give
Lw=S for the compact relative zero extension w. Its values in each
hidden common-fluid component are U_1-U_2, never set to zero. The
cutoff product rule gives exactly

    L(chi_R w)=S_R+f_R,
    <S_R,phi>=-<f_R,phi>                              (4.1)

for every entire Helmholtz test phi. No radiation boundary term is
introduced because chi_R w is compactly supported.

Here is an exact finite connection to the adjoint in Section 3. Put
N=n+3 and W^[N]=sum_(m=0)^N W_m, using the full recursion above.
Define q_i^[N] by (1.1) with W replaced by W^[N], retaining the EXACT
wall maps f_i and exact multipliers mu_i. The finite expression is

    q_i^[N](t,r)=sum_(m even,2<=m<=n+2) sum_a
                       b_(i,m,a)(t,r) z_m^(a)(t),          (4.2)

where each b is specified by (1.1),(2.2)--(2.4); every sum is finite.
Let J_i(t,r) be the exact wall area factor. For b=0,1 define

 M_(b,m,a)(t;R)=sum_i epsilon_i int_R
       chi_R(Phi_i(t,r))phi_b(Phi_i(t,r))
                       b_(i,m,a)(t,r)J_i(t,r)dr,
 m_(b,m)=sum_a(-partial_t)^a M_(b,m,a),
 T_b^[N]=sum_i epsilon_i int_Gamma_i chi_R phi_b(q_i-q_i^[N]). (4.3)

Thus the ENTIRE moment is Q_b=int sum_m m_(b,m)z_m dt+T_b^[N].
All integration-by-parts boundary terms at the outer t limits vanish
because the moment coefficients have compact support in the chart.
The tail T_b^[N] is the displayed actual source integral, not a renamed
lower-state error. Smooth Taylor remainders give respectively
T_0^[N]=O(R^(2n+4)) and T_1^[N]=O(R^(2n+5)). They are not called flat.

For ANY smooth vector multiplier lambda_b on an interval containing
that support, the exact two-row pairing with the entire finite system is

 Q_b=int z^T(m_b-P_total^*lambda_b)dt
                         -[B_total(lambda_b,z)]+T_b^[N].   (4.4)

This follows by integrating (3.2) and using P_total z=0. Formula (4.4)
contains all lower derivatives, the A and Z responses, both original
sources, and the actual higher-source tail. It is valid for the two
moments together, with different lambda_b. It is not an asserted
representation of m_b in the adjoint range.

One can construct the multipliers for these PARTICULAR two source
functionals explicitly, without any singular inversion. Fix a small
epsilon>0 with [-epsilon,0) contained in I, c_2 nonzero on the whole
interval, and the cutoff support contained in |t|<epsilon/2. For each
b solve the regular terminal-value problem

    R_n^*beta_b=m_(b,A),
    beta_b(epsilon)=beta_b'(epsilon)=0,                   (4.4a)

and put every other row multiplier, including alpha_b, equal to zero.
This is a concrete smooth adjoint choice determined by the exact
moment kernels (4.3). The first transport is still fully used in the
row normalization (2.11): its entire D_j F_n contribution remains
inside G_n. Variation of constants for the real regular second-order
equation constructs beta_b. Set Y_beta=(beta_b,beta_b')^T,
B_adj=[[0,1],[-(c_2''-c_1'+c_0)/c_2,-(2c_2'-c_1)/c_2]],
and h_b=(0,m_(b,A)/c_2)^T. The solution is
Y_beta(t)=-int_t^epsilon Phi_adj(t,s)h_b(s)ds, where
partial_t Phi_adj=B_adj Phi_adj and Phi_adj(s,s)=Id.

The multipliers and all their derivatives vanish near the right endpoint,
because m_(b,A) is supported where |t|<=cR. At the left endpoint the
lower states and tau vanish. Hence (4.4) becomes the exact two-test
pairing

 Q_b=B_R(beta_b,A)(-epsilon)
       +int_(-epsilon)^epsilon
           {sum_(m<n)[m_(b,m)-G_(n,m)^*beta_b]z_m
               +[m_(b,Z)-K_j T_j^*beta_b]Z}dt+T_b^[N].    (4.4b)

Here G_(n,m) is the full coefficient operator of z_m in G_n, including
the correction D_j F_n/(2j). The companion integral is only a formula
for a known regular adjoint, not for the singular lower-state transfer.

Every fixed derivative norm of m_(b,A) has a finite polynomial bound
in R^-1: (4.3) uses finitely many smooth coefficients, cutoff derivatives,
and an r integral on a set of length O(R). On the fixed interval the
smooth regular companion evolution is bounded. Its integral and the
differentiated equation therefore give a finite polynomial R^-1 bound
for each fixed beta_b derivative norm. This bound is proved for (4.4a),
which divides only by c_2, never by tau. Since beta_b=0 for t>cR,
tau=delta=0 for t<0, and tau,delta,zeta are flat at 0, all integrals
in (4.4b) containing G_(n,m)^*beta_b z_m or T_j^*beta_b Z are flat in
R. The same is true of the direct lower moments m_(b,m)z_m.

The direct Z moment and the actual tail remain explicit. Its complete
column is ZH_j-jZ[aC_(j+1)+eH_(j+1)] through N, giving direct bounds
O(R^(2n+2)) and O(R^(2n+3)) in the two original tests. Thus the
nonflat leading pair in Q_b is carried by the left-arc boundary
concomitants in (4.4b); it is not forced to be flat by the lower state.
This closes the specified regular paired calculation with all terms
accounted for. It neither drops that nonzero boundary state nor
substitutes a polynomial bound for a singular inverse.

There is also a concrete regular adjoint choice retaining both endpoint
data. Solve R_n^*beta_b=0 with initial conditions chosen so that
B_R(beta_0,A)(0)=A(0), B_R(beta_1,A)(0)=A'(0). Explicitly,

 beta_0(0)=0, (c_2 beta_0)'(0)=-1,
 beta_1(0)=1/c_2(0),
 (c_2 beta_1)'(0)=c_1(0)/c_2(0).

These are regular second-order initial-value problems. Put
H=K_j T_j Z+G_n[zeta]. The last actual row and (3.1) give

 E_b(0)=B_R(beta_b,A)(t)+int_0^t beta_b H,
 E_0(0)=A(0), E_1(0)=A'(0).                              (4.5)

After integrating each complete load by (3.1), this becomes

 E_b(0)=B_R(beta_b,A)(t)+K_j tau(t)beta_b(t)Z(t)
       +B_G(beta_b,zeta)(t)
       +int_0^t [K_j T_j^*beta_b Z
                              +zeta^T G_n^*beta_b].        (4.6)

There are no omitted lower endpoint terms: they vanish at 0 by flatness.
The Z endpoint at 0 vanishes because tau(0)=0. The functions beta_b
chosen here have nonzero Wronskian at 0 and therefore cannot both solve
T_j^*beta_b=0. The complete retained Z integrals in (4.6) are exactly
the difference between this rank-two forced reconstruction and the
rank-deficient annihilator in Section 3.

For an equivalent current calculation, multiply (2.6),(2.11) by conj(A)
and take imaginary parts. With w_A=Im(conj(A)A'), one obtains

 K_n tau w_A=-Im(conj(A)F_n),
 (c_2 w_A)'+(c_1-c_2')w_A=-Im(conj(A)H).                 (4.7)

Differentiating the first and combining with the second without division
gives the entire paired identity

 tau Im(conj(A)H)
  -(c_2/K_n)Im(conj(A')F_n+conj(A)F_n')
                      +(tau c_1-c_2 tau')w_A=0.           (4.8)

Every derivative in F_n' is of the complete lower load. H retains the
current n+2 response. Conversely (4.8) is obtained by exactly those
linear combinations of (4.7); it is not an additional row. At 0 the
first row and (4.8) are zero identities, while the second is the
regular zero-arc Wronskian equation with its endpoint Taylor jet.

It remains to reconstruct the constants of the original moments. Both
phi_b in STATEMENT.md solve Helmholtz because their normal polynomial
is harmonic and their z factor solves v''+k^2v=0. On wall 1,
phi_0=r^l+O((|t|+|r|)^(l+1)); on wall 2 its leading term is zero.
Equation (1.2) and rescaling (t,r)=R(s,u) give
Q_0=n I_n A_0 R^(2n)+O(R^(2n+1)). For the second test, the necessary
complete terms are

 phi_1|Gamma1=t r^l-x_0t r^(l+1)+(l x_0/2)t^3r^(l-1)
                                      +O((|t|+|r|)^(l+3)),
 phi_1|Gamma2=-l sigma t r^(l-1)(-e_0r^2+x_0t^2/2)
                                      +O((|t|+|r|)^(l+3)). (4.9)

Every A_0 contribution at orders R^(2n+1),R^(2n+2) is odd in t.
This includes both walls, both area corrections, and both first cutoff
corrections (1.4). The sole even contribution at the latter order is
n A_1 t^2 r^(2l) on wall 1. Hence

 Q_1=n J_n A_1 R^(2n+2)+O(R^(2n+3)),
 Im(conj(Q_0)Q_1)=n^2 I_n J_n w_0 R^(4n+2)+O(R^(4n+3)).    (4.10)

These estimates follow from finite Taylor remainders on a fixed
rescaled compact disk; they hold for both actual real phases together.
Strict positivity of I_n,J_n follows from chi=1 near the origin and
their nonnegative, nonzero integrands. No scalar division or unobserved
source component enters this determinant calculation.

## 5. The full curved-tube current and longitudinal commutator

This section keeps the PDE commutator which a differentiated-current
argument would otherwise miss. In coordinates (t,X,Y), let

 d_vec=(1,tau Y,-tau X), a_metric=h^-2,
 A_metric=diag(0,1,1)+a_metric d_vec d_vec^T,
 V_metric=k^2+K/(4h^2)+(D_t beta_geo)/(2h^3)
                                      +5beta_geo^2/(4h^4).

Then Lcal=div(A_metric grad)+V_metric, with coordinate measure
dt dX dY. The divergence of d_vec is zero, which verifies this form
directly from (2.1). For real smooth u,v in an actual own-fluid sector
define the full symplectic current

    J(u,v)=u A_metric grad v-v A_metric grad u.             (5.1)

Its divergence is u Lcal v-v Lcal u. In particular the two actual
phases u=Re W,v=Im W have divergence-free current. Its t component is
h^-2 Im(conj(W)D_t W), its normal radial component is
Im(conj(W)W_r), and its angular component is
r^-1 Im(conj(W)W_theta)-tau r h^-2 Im(conj(W)D_t W).

The complete longitudinal commutator is

 C_t=[Lcal,partial_t]
       =-div((partial_t A_metric)grad)-partial_t V_metric,
 partial_t A_metric=2(x'X+y'Y)h^-3 d_vec d_vec^T
       +h^-2[(partial_t d_vec)d_vec^T+d_vec(partial_t d_vec)^T],
 partial_t d_vec=(0,tau'Y,-tau'X).                         (5.2)

Thus Lcal u_t=C_t u, Lcal v_t=C_t v. It follows exactly that

 partial_t J(u,v)=J(u_t,v)+J(u,v_t)
                       +u A_metric,t grad v-v A_metric,t grad u,
 div[J(u_t,v)+J(u,v_t)]=u C_t v-v C_t u
                 =-div[u A_metric,t grad v-v A_metric,t grad u]. (5.3)

The second equality follows by expanding (5.2); the potential cancels,
and the mixed gradient terms cancel because A_metric,t is symmetric.
Consequently (5.3) is precisely the derivative of div J=0. It is not a
second conservation law after deletion of the metric term. At 0 the
tau' terms vanish, but the x',y' terms generally do not.

If instead one uses the current of BOTH differentiated phases, its
entire equation is

    div J(u_t,v_t)=u_t C_t v-v_t C_t u.                    (5.4)

Its right side is retained. On the first wall W_t=-f_(1,t)W_Y, and
on the second W_t=f_(2,t)W_X. The differentiated fields therefore do
not have zero Dirichlet data in general. In (5.3) the two individual
wall fluxes J(u_t,v) and J(u,v_t) cancel because their gradients and
traces have the same real defining-function factors. They may not be
deleted separately; (5.4) also has its actual wall flux. The identities
hold separately on each actual sector, with every original interface
and outer truncation face retained.

The nonzero regular-C Wronskian is visible directly in (5.1). On I,
write P=-(A''+(k^2+K/4)A)/[4(n+1)] and retain the arbitrary Z.
The full terms at the first relevant radial order are

 J_t=w_A r^(2n)sin^2(n theta)+O(r^(2n+1)),
 J_r=2r^(2n+1){Im(conj(A)P)sin^2(n theta)
                 +Im(conj(A)Z)sin(n theta)sin((n+2)theta)}
                                                    +O(r^(2n+2)). (5.5)

The degree n+1 response and the B_n cosine response are real multiples
of A, so their contributions to these displayed imaginary products
vanish. The Z term is present pointwise. On the exposed quadrant it
has zero angular integral, whereas integral sin^2(n theta)=pi/4.
The cap and radial fluxes therefore satisfy

 F(t,R)=pi w_A R^(2n+2)/[8(n+1)]+O(R^(2n+3)),
 G(t,R)=-pi w_A' R^(2n+2)/[8(n+1)]+O(R^(2n+3)).          (5.6)

The actual moving-wall contributions vanish at this order because the
displayed sine factors vanish on the leading rays. Their full flux is
included in the exact divergence identity. Thus F'+G=0 at this order
is the identity w_A'-w_A'=0. In particular F(0,R) has a NONZERO
leading coefficient; it was not replaced by a scalar current times tau.
For the specified finite rows, the symplectic pairing is precisely the
multiply-and-subtract operation (4.7), with its entire forced response;
its longitudinal combination is (4.8). This does not identify the
unweighted cap alone with R_n. The coordinate projection and both wall
substitutions defining R_n are (2.3)--(2.11). Applying those operations
before pairing retains all of their coefficient derivatives. Relation
(5.3), which is exactly the derivative of the full PDE current identity,
cannot be counted as a further homogeneous conservation law after those
derivative and wall terms are omitted.

## 6. Exact annular and interface terms for the original sources

For comparison with (5.2), use physical space and set X_op=B_vec dot
grad, where B_vec(Phi(t,X,Y))=partial_t Phi(t,X,Y). Extend B_vec
smoothly beyond the small chart; all cutoffs below stay in the chart,
so its arbitrary outer extension is immaterial. Let

    C_X=[L,X_op]=(Delta B_vec)dot grad
                         +2 sum_(a,b)(partial_a B_vec^b)partial_ab.

Since w is continuous with zero-extension gradients and its Hessian
has exactly the interface measure q_i nu_i tensor nu_i, one has

 C_X w=sum_i epsilon_i 1_(G_i) C_X U_i
        +2 sum_i epsilon_i q_i[nu_i^T(grad B_vec)nu_i]delta_Gamma_i,
 X_op S=sum_i epsilon_i X_op(q_i delta_Gamma_i),
 <X_op(q_i delta_Gamma_i),phi>
                    =-int_Gamma_i q_i[X_op phi+(div B_vec)phi]. (6.1)

Also X_op w=sum_i epsilon_i 1_(G_i)X_op U_i, and its boundary jumps
are (B_vec dot nu_i)q_i. Therefore the entire cutoff commutator is

 [L,chi_R]X_op w
 =sum_i epsilon_i 1_(G_i)
       [2 grad chi_R dot grad(X_op U_i)+(Delta chi_R)X_op U_i]
   +2 sum_i epsilon_i (partial_(nu_i)chi_R)(B_vec dot nu_i)
                                                   q_i delta_Gamma_i. (6.2)

These identities can be checked against compact tests by integrating
by parts in each original own fluid. The own-fluid outward normal is
-nu_i, which gives the displayed plus signs for the Hessian measures.
All products of distributions in (6.1)--(6.2) are multiplication by
smooth functions; no undefined product of interface distributions occurs.

For either entire phi_b, the exact differentiated source identity is

 0=<chi_R X_op S+chi_R C_X w+[L,chi_R]X_op w,phi_b>.

Let T_0 be the constant Cartesian vector at o and put

 E_b=<S,chi_R(X_op-partial_z)phi_b
                         +[X_op chi_R+(div B_vec)chi_R]phi_b>,
 H_b=<chi_R C_X w+[L,chi_R]X_op w,phi_b>.

Because partial_z phi_0=-k^2 phi_1 and partial_z phi_1=phi_0,
the complete paired rows are

    -k^2 Q_1+E_0=H_0,       Q_0+E_1=H_1.               (6.3)

Every E_b,H_b is the explicit original wall/own-fluid integral in
(6.1)--(6.2). In particular H_b has the annular interface term even
when one chooses a constant Cartesian derivative and its bulk
commutator vanishes. Formula (6.3) follows from Lw=S by applying X_op
and the cutoff; substitution reverses the calculation. Thus this
specific differentiated test is completely dependent with all source
terms paid, rather than a new estimate on Q_0,Q_1.

No current or derivative in Sections 5--6 is evaluated as a physical
PDE solution in the missing material quadrant. The distributional
extensions carry exactly the displayed surface sources.

## 7. Alternative complete-source adjoint: low angular harmonics

The remaining sections execute a different comparison. They use smooth
free-space Herglotz adjoints and the actual outgoing potential of S_R,
instead of another row of the normal transport.

Define g_0,g_1,psi_0,psi_1 as in STATEMENT.md. Differentiation under the
finite sphere integral proves L psi_b=0. Reflection theta -> -theta
shows the functions are real. The sphere moments

 int theta_1^2=4pi/3, int theta_1^2 theta_z^2=4pi/15

follow by rotational symmetry and integration in polar coordinates.
Expansion of the exponential then gives

    psi_0=xi_1+O(|x-o|^3),
    psi_1=z xi_1+O(|x-o|^4),
    ||g_0||_2^2=3/(4pi k^2),
    ||g_1||_2^2=15/(4pi k^4),  <g_0,g_1>=0.              (7.1)

The error jets and any fixed number of their derivatives are uniform
on a fixed small ball. These are fixed mathematical tests and involve
no new measured incidence or response operator.

Substitute (1.2)--(1.4). The first test has leading value r on wall 1
and zero on wall 2, yielding

    P_0=n I_hat_n A_0 R^(n+2)+O(R^(n+3)).                (7.2)

For the second test its necessary full terms are

 psi_1|Gamma1=tr-x_0tr^2+x_0t^3/2+O((|t|+|r|)^4),
 psi_1|Gamma2=t(-e_0r^2+x_0t^2/2)+O((|t|+|r|)^4).    (7.3)

All A_0 contributions at orders R^(n+3),R^(n+4) are odd in t,
including both wall, area, and cutoff corrections. The only even term
at the latter order is n A_1 t^2 r^n on wall 1. Therefore

 P_1=n J_hat_n A_1 R^(n+4)+O(R^(n+5)),
 D_P:=Im(conj(P_0)P_1)
           =n^2 I_hat_n J_hat_n w_0 R^(2n+6)+O(R^(2n+7)).   (7.4)

The higher actual source terms, including Z and its complete response,
are still in P_b. Their first possible contributions are above the
orders used in (7.2)--(7.4). This is a finite Taylor estimate, not
replacement by freely chosen polynomial sources.

Define F_R^R,F_R^I as the centered FF4 far fields of the explicit
outgoing potentials Phi_k*S_R^R,Phi_k*S_R^I. Their formula in the
statement follows by expanding |x-y| at large |x|; S_R^a is a finite
compactly supported smooth surface density, so this expansion and
integration are legitimate. Each is the far field of the ENTIRE
localized signed original source. For a=R,I, Fubini gives

 P_b^a=int_S2 g_b(theta)F_R^a(-theta)dtheta
                         =int_S2 F_R^a(omega)conj(g_b(omega))domega. (7.5)

The last equality uses conj(g_b(-omega))=g_b(omega), true for both
densities in (7.1). The two numbers P_b^a are real because psi_b and
S_R^a are real. Let M_R have rows (P_b^R,P_b^I). Orthogonal projection
of the two far-field columns onto span_C{g_0,g_1} gives

    G_R >= M_R^T diag(||g_0||_2^-2,||g_1||_2^-2)M_R.       (7.6)

This is a positive-semidefinite matrix inequality: the difference is
the Gram matrix of their orthogonal remainders. The squared exterior
product of two vectors dominates that of their projection, so

    det G_R >= (det M_R)^2/(||g_0||_2^2 ||g_1||_2^2)
                    =(16pi^2 k^6/45)D_P^2.                (7.7)

Equations (7.4),(7.7) prove the explicit liminf in (S8). Thus the new
comparison retains a nonzero entire paired radiation determinant;
positivity alone does not make it an o(R^(4n+12)) quantity.

The exact kernel formula also follows without a spectral truncation:

 int_S2 exp(ik omega dot(x-y))domega=4pi sinc(k|x-y|).

Inserting both signed surface sources proves (S7). It includes four
original wall-pair integrals. Equivalently the matrix obtained by
pairing these real sources against Im Phi_k is kG_R/(16pi^2).
Its positivity is an exact full-source radiation statement, with no
real-frequency layer inverse and no removal of an interior kernel.

## 8. Matching radiation upper scales, complete successor retained

The upper estimates require actual cancellations and are not supplied
by the mere L2 size of f_R. For any unit real phase projection v,
the first source term on either wall is a real constant times
A_0[v]r^(n-1), odd in r. The leading rescaled cutoff and area are
radial and one, and the leading plane test is one. Its integral
therefore vanishes. Taylor's theorem on the fixed rescaled disk gives

    ||F_R[v]||_(L2(S2)) <= C R^(n+2)                     (8.1)

uniformly in v. The constants are for the fixed actual field and its
two-dimensional phase space.

Choose a unit constant phase v_0 with A_0[v_0]=0. Such a phase exists,
and w_0!=0 implies A_1[v_0]!=0. Its first full spatial Taylor term
has degree n+1 and is A_1[v_0] t H_n. On wall 1 its degree-n source
term is n A_1[v_0] t r^(n-1); wall 2 has the factor -sigma. Each has
zero radial-disk integral by separate t and r parity. Thus the possible
R^(n+2) term is zero for this phase.

All degree-(n+1) terms of its conormal Taylor polynomial are retained.
They include multiples of t^2r^(n-1), tr^n, and r^(n+1). In particular
the arbitrary Z(0)[v_0] enters the last type through its entire degree
n+2 harmonic, and A''(0)[v_0] enters through the radial particular
section. Every polynomial of total degree n+1 is odd under
(t,r)->(-t,-r), since n is even. Its radial-disk integral vanishes.

The first area correction, first rescaled cutoff correction, and first
plane-wave correction are all odd under the same simultaneous
inversion. Multiplying them by the degree-n source term, which is even
under simultaneous inversion, again gives an odd integrand. The plane
wave correction is -ik(omega_z t+omega_normal r); its two terms also
vanish by separate parity. Hence the entire possible R^(n+3)
coefficient vanishes. These statements include the curved embedding
(1.3), not just the tangent plane.

Taylor's theorem one order further, uniformly on the compact sphere,
now yields

    ||F_R[v_0]||_2 <= C R^(n+4).                        (8.2)

No n+2 amplitude was set to zero to obtain (8.2); it contributes at
order R^(n+4) and above. Let v_1 be a perpendicular unit phase. The
Gram determinant is unchanged by this real orthogonal change of basis,
and Cauchy--Schwarz gives

    det G_R <= ||F_R[v_1]||_2^2 ||F_R[v_0]||_2^2
                                            <= C R^(4n+12). (8.3)

For the largest singular value, (7.2),(7.5) give a lower bound
cR^(n+2) because A_0!=0; (8.1) gives its upper bound. The determinant
lower bound (7.7), divided by that upper singular bound, gives the
smallest singular value at least cR^(n+4). Equation (8.2) gives the
matching upper bound. This proves (S8)--(S9).

## 9. All remaining original source and annular compensation

Accepted edce6d1507222d53 gives the complete source far field
F_i(omega)=-int_Gamma_i exp(-ik omega dot(y-o))q_i(y)dS_y,
with the common centering factor understood. Equality F_1=F_2 says
the outgoing potential of S has zero far field. Apply Lw=S separately
to the real and imaginary parts: both w^R,w^I are compactly supported,
so BOTH real signed sources S^R,S^I have zero outgoing far field.
This does not identify the far field of a real-part density with the
pointwise real part of a complex far field. Since S_R^out=S-S_R,
its two real-phase far fields are exactly -F_R^R,-F_R^I. This is an
identity for the complete remaining original walls, not an estimate
for a formal omitted tail.

Likewise L(chi_Rw)=S_R+f_R and L Phi_k=-delta give

    Phi_k*(S_R+f_R)=-chi_Rw.                            (9.1)

One can verify (9.1) directly by integration by parts with the compact
distribution chi_Rw. The right side is zero outside its compact
support, so the far field of f_R is exactly -F_R. Thus the complete
annular load has the same two singular scales and radiation Gram
determinant as S_R. Its interface structure is already paid in (6.2).

The four-column local/complementary Gram matrix is consequently
[[G_R,-G_R],[-G_R,G_R]]. The exact two-column rank is two for small R
by (7.7), and the full matrix has rank two. This describes the two
independent radiative cancellations required of the SAME original
sources at every sufficiently small cutoff scale.

The original determinant D_Q=Im(conj(Q_0)Q_1) and the new one D_P
have the precise comparison

 D_P/D_Q=(I_hat_n J_hat_n/(I_n J_n)) R^(4-2n)(1+O(R)).      (9.2)

In particular no incompatibility follows by comparing their different
powers. Both calculations retain the same invertible endpoint matrix.
The full radiation determinant is comparable to
R^(8-4n)D_Q^2, by (4.10),(7.7),(8.3). An independent bound making it
o(R^(4n+12)) would contradict the nonzero coefficient, but no such
bound from the flat lower conormal state has been proved here.

## 10. Exact status

The finite two-row adjoint is completely constructed, including its
cosine representative correction and every lower derivative. Its regular
homogeneous endpoint pairing has rank at most one; keeping two endpoint
coordinates forces the complete successor/load terms in (4.6). The
full differentiated PDE/source test is paid by (5.2)--(6.3) and gives
the same forced identity. This diagnoses the specified test rather
than declaring the endpoint branch refuted.

The alternative actual-source comparison is fully executed: the fixed
smooth Herglotz adjoints, exact full four-wall kernel, explicit positive
determinant coefficient, matching radiation singular scales, and exact
complementary-source cancellation are (7.1)--(9.2). This is a necessary
full-source restriction, not a reverse bound from lower observations.
The assignment's hoped-for o(R^(4n+2)) original determinant restriction
or another contradiction has not been obtained. General N/X/CB/SC and
the same-origin n>=6 endpoint exclusion remain open.

This whole object's verification status is determined by the native
terminal receipt and fact graph. No internal subclaim is separately
promoted or used as an unverified predecessor.

## Appendix A. Complete leading radiation determinant and the successor

This strengthens (7.7) by calculating both leading radiation profiles,
including every contribution at their orders. It also shows precisely
why the free n+2 response cannot cancel the forced quadrupole. The
version-v01 whole statement/proof are preserved in versions/v01/.

Use the real orthogonal phase rotation for which A_0=a_*>0, and let
b_*=Im A_1=w_0/a_*. This is only a basis of the same two actual real
fields. It does not change the incident wave or the obstacles. Set
v_normal=e_1(0)+sigma e_2(0), so |v_normal|^2=2 and T(0) dot v_normal=0.

For an arbitrary real phase with endpoint amplitude A_0, compute the
order-R^(n+2) monopole directly from (1.2)--(1.4). The first-wall
source and area together contribute
n[-x_0/2-(n+1)e_0]A_0 I_hat_n. The signed second-wall contribution is
n sigma[-y_0/2+(n+1)a_0]A_0 I_hat_n. The cutoff terms are determined by

 int_R2 r^n t^2 chi'(sqrt(t^2+r^2))/sqrt(t^2+r^2)dt dr
                                      =-I_hat_n.           (A1)

Indeed integrate partial_t[t chi(sqrt(t^2+r^2))] against r^n;
compact support removes the endpoint term. Thus the cutoff terms add
n(x_0+sigma y_0)A_0 I_hat_n/2. All curvature terms cancel in this
monopole, leaving n(n+1)(sigma a_0-e_0)A_0 I_hat_n.

The linear plane-wave term contributes
-ik n A_0 I_hat_n(omega_1+sigma omega_2). The possible A_1 terms are
odd in t or r and vanish. This proves the entire first limit in
(S11), not only its degree-one projection:

    F_R^R/R^(n+2) -> n a_* I_hat_n(c_geo-ik v_normal dot omega).

For the imaginary phase A_0=0, Section 8 proves that the mass begins
at order R^(n+4), and the dipole has no term below that order. The
absence of the dipole term of order R^(n+3) follows by integrating
t r^(n-1)(tT+r e_i): its two components are separately odd. These
statements concern exact finite source Taylor coefficients, and imply
existence of the limits m_*,p_* in (S10).

For clarity, here are complete finite prescriptions for those limits.
Let Phi_i(t,r) be the physical original wall maps and J_i their exact
surface area factors. Define their divided rescalings and signed densities

 gamma_i(R,s,u)=[Phi_i(Rs,Ru)-o]/R,
 D_i(R,s,u)=epsilon_i chi(|gamma_i(R,s,u)|)
                                q_i^I(Rs,Ru)J_i(Rs,Ru).

The gamma_i extend smoothly to R=0. The apparent norm at gamma_i=0
causes no loss of smoothness because chi is constant near zero.
All integrations can be made over one fixed compact disk containing
their supports for small R. Coefficients [R^m] mean Taylor coefficients
with factorials included. Then, exactly,

    m_*=sum_i int [R^(n+2)]D_i(R,s,u)ds du,
    p_*=sum_i int [R^(n+1)](gamma_i(R,s,u)D_i(R,s,u))ds du. (A2)

In (A2), q_i^I may equivalently be replaced by q_i^[n+3] from (4.2):
the omitted actual Taylor coefficients are of higher order. Thus (A2)
is the complete finite original-source prescription of Sections 1--2,
including Z(0), Z'(0), the full forced radial sections, and all lower
derivatives. It is not an arbitrary density or an unspecified remainder.

The leading second moment has no such free coefficient. For wall 1 its
source is n b_* t r^(n-1), and for signed wall 2 it is
n sigma b_* t r^(n-1). Integrating their tensor products with the
leading wall positions gives

 R^(-n-4)<S_R^I,(x-o) tensor (x-o)>
       -> n b_* J_hat_n[T(0) tensor v_normal
                                  +v_normal tensor T(0)]. (A3)

The tangential square term contains t^3 r^(n-1), and the normal square
contains t r^(n+1); both integrate to zero. The cross term is exactly
t^2r^n and yields J_hat_n. All corrections to the surface density,
position, cutoff, and area enter (A3) only at a higher order. All third
and higher spatial moments of this imaginary source are O(R^(n+5))
at the first possible order needed for the exponential remainder.

Expanding exp(-ik omega dot(x-o)) through degree two, and using
(A2)--(A3), proves the second complete limit in (S11). In particular
the quadratic term is a genuine degree-two spherical harmonic, since
T(0) is perpendicular to v_normal. It is not a constant angular term
whose trace could mix with m_*.

Orthogonality on the sphere now evaluates the entire limiting Gram
determinant. The needed integrals, all for real vectors, are

 int (v_normal dot omega)^2=8pi/3,
 int (p_* dot omega)^2=4pi|p_*|^2/3,
 int (T(0) dot omega)^2(v_normal dot omega)^2=8pi/15.

The constant, linear, and displayed harmonic-quadratic terms are
mutually orthogonal. The inner product of the two limits in (S11) is
4pi n a_* I_hat_n[c_geo m_*+(k^2/3)v_normal dot p_*].
Their norms and this inner product give exactly (S12).

The part of (S12) involving only m_*,p_* is nonnegative by the
two-vector Gram inequality in the constant-plus-linear angular space.
Retaining the entire positive quadratic contribution and using
a_*^2 b_*^2=w_0^2 gives (S13). In particular the previous universal
constant 16pi^2 k^6/45 can be strengthened to 64pi^2 k^6/45, even when
c_geo=0. A symmetric pair of smooth tests with normal coordinate
(xi_1+sigma xi_2)/sqrt(2) gives this weaker form of (S13) directly.

This calculation is not an opposite estimate. It demonstrates that
every permissible choice of the actual successor data in (A2) leaves
a nonzero radiative quadrupole in the phase with A(0)=0. The COMPLETE
complementary original source and the COMPLETE annular load must
cancel that quadrupole, as well as the other modes, by Section 9.
No claim that such a cancellation is impossible follows from the
positive Gram calculation alone.

For an explicit accounting of the current n+2 amplitude, put j=n+2,
v_successor=e_1(0)-sigma e_2(0), z_*=Im Z(0) in the same rotated
phase basis, and

    c_successor=(n+3)(-sigma a_0-e_0),
    r_*=j I_hat_j z_*.

The COMPLETE contribution of this successor column to the second
limiting profile is

    r_*[c_successor-ik v_successor dot omega].            (A4)

To verify this, its degree-j source is the exact degree-j leading
harmonic column, with signed coefficients j Z r^(j-1) and
j(-sigma) Z r^(j-1), and its whole degree-(j+1) response is
-jZ[a C_(j+1)+e H_(j+1)]. Repeating the explicit monopole/dipole
calculation (A1) at degree j gives (A4), including the odd response.
The Z'(0) source term is proportional to t r^(j-1); its mass at this
order integrates to zero. Higher Z derivatives have higher total
degree. Thus they have been integrated, not declared absent from the
actual tower.

In particular (A2) decomposes exactly as

    m_*=m_A+r_* c_successor,
    p_*=p_A+r_* v_successor,                              (A5)

where m_A,p_A are obtained from the SAME complete coefficient extraction
with only the Z column set to zero. All lower coordinates are flat at
0, so there is no additional lower-column contribution to these Taylor
coefficients. The remaining A derivatives are retained in m_A,p_A.
They are fixed real multiples of b_*: differentiate the regular
zero-arc equation L_n A=0 at 0 to determine its required finite jet
from A(0)=0,A'(0)=b_*. This determines those multiples from the actual
geometry without division by tau or any claim of physical realization
of a freely specified source.

Since v_normal dot v_successor=0 and both squared lengths are two,
substitution of (A5) into (S12) makes its leading determinant a strictly
convex quadratic function of the actual scalar r_*. Its r_*^2
coefficient, before the common positive factor
(4pi)^2 n^2 a_*^2 I_hat_n^2, is

    (2k^2/3)(c_geo^2+c_successor^2)+4k^4/9>0.             (A6)

This identifies every successor contribution to the leading paired
radiation. No choice of that scalar cancels the positive quadratic
angular contribution already bounded in (S13). It still does not
forbid the complete remaining original source from compensating it.

## intuition
Complete regular-C endpoint source/adjoint theorem. G1 fixes the regular interval before least normal degree and phase independence. The entire B06 S1–S14, full forced finite rows and source tails, both moment determinants, both radiation scales, full limiting profiles/successor dependence and exact compensation are included. No B07 premise, endpoint exclusion, novelty claim or general CB uniqueness claim.
