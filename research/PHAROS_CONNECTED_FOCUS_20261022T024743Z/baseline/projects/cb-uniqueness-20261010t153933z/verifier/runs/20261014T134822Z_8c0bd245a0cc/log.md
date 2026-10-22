started_at_utc: 2026-10-14T13:48:22.501532+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a13aab-dc0b-78d0-8734-505eb5421095
--------
user
Run_id: 20261014T134822Z_8c0bd245a0cc. Statement: # Paired endpoint adjoints and the complete localized-source radiation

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, inspect its cited facts, and write the verdict JSON to the specified path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc "rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g glossary.json -g 'd7d67e80115d22f9.md' -g '13151e527ea18cb0.md' -g '352e15c5acb74e86.md' -g 'e134fee5ad2d6fa8.md' -g '2c98210dc59fde04.md' -g 'edce6d1507222d53.md' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/edce6d1507222d53.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/2c98210dc59fde04.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/d7d67e80115d22f9.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/e134fee5ad2d6fa8.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/352e15c5acb74e86.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/13151e527ea18cb0.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/research_archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261014T075449Z/independent/main_trace_01/source_snapshot/2c98210dc59fde04.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/fact_snapshots/e134fee5ad2d6fa8.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/research_archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T170103Z/authors/A/round05/sources/edce6d1507222d53.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T170103Z/independent/B_CUBIC/input/2c98210dc59fde04.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T170103Z/independent/B_CUBIC/input/e134fee5ad2d6fa8.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T170103Z/independent/B_CUBIC/input/352e15c5acb74e86.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T170103Z/independent/A04/checker/sources/predecessors/edce6d1507222d53.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/inputs/baseline/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/baseline/live-before/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/inputs/baseline/integrity/fact_snapshots/e134fee5ad2d6fa8.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T030350Z/results/max/round35/dependency_graph/edce6d1507222d53.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T030350Z/results/max/round36/dependency_graph/edce6d1507222d53.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/e134fee5ad2d6fa8.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/352e15c5acb74e86.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/e134fee5ad2d6fa8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/d7d67e80115d22f9.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

## intuition
The first resonance after an even transverse leading order produces a real scalar transport equation along an orthogonal exposed curve. Its periodicity and regular-singular compatibility give geometric exclusions while retaining the actual one-sided complex field. This is a scoped candidate, not general CB uniqueness.

 succeeded in 0ms:
---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof
# Complete proof candidate for finite-order twist zeros

Stage11 author stage11b, round02; PHAROS; AUTHOR_UNVERIFIED.
This is one whole candidate. Its only accepted mathematical inputs are
e134fee5ad2d6fa8, 2c98210dc59fde04, and the finite algebra of
5c672a0e2a039ba2 at the precisely explained scope below.
The earlier B01 and main advice are source drafts, not predecessors.
The delayed Q=3 work is separate and is not used here.

All geometric symbols are defined in STATEMENT.md. Temporary symbols
below are local to their displayed equations. In Sections3--5, the letter
M means the integer n+1; the primitive M(t) is used only from Section7.
The tube gauge h=1-rho in Sections2--6 is distinct from the integer
vanishing order h of tau in Sections6--10.

## 1. Actual jet entrance and a least section germ

Assume equality of the complete complex far fields. Facts
e134fee5ad2d6fa8 and 2c98210dc59fde04(4) identify U_1 and U_2 on E.
At every exposed transverse point the two fluid defining functions
and a curve coordinate form a smooth chart with a connected positive
quadrant. Exposure makes this quadrant meet E, so it lies in E.
Equality of all interior derivatives and their continuous own-fluid
limits gives a common full one-sided jet on the curve. Both original
wall traces may be substituted into it. A smooth extension can name
coefficients of this jet, but is not asserted to satisfy any PDE in
material. No bounded common-fluid component is used.

Let V=span_R{Re U_1,Im U_1}. A nontrivial real combination is a nonzero
constant multiple of Im(exp(-i theta)U_1). On the ray R d its incident
part is a sine of nonzero amplitude and the scattered part is O(R^-1).
The combination is therefore not the zero field. Thus dim_R V=2.
Fact 2c98210dc59fde04(1) states that every nonzero element of V has a
nonzero finite full boundary derivative at each original wall point.

For v0 in V, let W_r be the degree-r normal Taylor section of the real
gauged field defined in Section2. If every coefficient of every W_r
were flat in s at s0, every mixed tangential/normal derivative would
vanish there. The coordinate diffeomorphism and the nonzero smooth
gauge unit would make the whole boundary jet of v0 zero, contradicting
that fact. Consequently, for nonzero v0 some section has a nonzero
germ at s0. Let n be the least degree with a nonzero germ. Finitely
many lower section germs are zero, so on one sufficiently small arc
I about s0 all sections below n vanish identically. The section W_n
need not have a nonzero value at s0.

The lowest PDE is Delta_perp W_n=0, and its two tangent-wall values
are zero. Write C_r=Re(X+iY)^r and H_r=Im(X+iY)^r, with C_0=1,H_0=0.
For r>=1 these span the real degree-r harmonic polynomials; the
degree-zero case is the constants. The first ray eliminates C_n,
and the second eliminates H_n unless n is even. Constants and linear
polynomials cannot survive both rays. Thus n>=2 is even and
W_n=A(s)H_n, where A is a nonzero smooth germ.

In the predecessor e134fee5ad2d6fa8 the normal coordinates are u=Y,v=X,
its twist is tau_old=-tau, and its cubic derivatives are beta_1=6b,
beta_2=-6f. For sigma=(-1)^(n/2), Im(u+iv)^n=-sigma H_n.
Its undivided equation, or Section3 below, therefore gives

    T_n A=tau A'+[tau'/2+(n+1)delta]A=0.              (1.1)

Only this undivided identity is used before the zero geometry has been
analyzed. In particular nonflatness of A is not assumed. Section6 uses
the ENTIRE tower to rule out irregular cases in which individual
homogeneous amplitudes could indeed be flat.

## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

Set M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), and define smooth functions

    FH=A''-n^2 tau^2 A,
    FC=-n(2tau A'+tau' A),
    P=-[A''+(V0-n^2 tau^2)A]/(4M),
    Q=n(2tau A'+tau' A)/(4M),
    Bn=n[v+M ae]A.                                    (3.1)

The degree n+1 wall values determine the entire odd harmonic section:

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                (3.2)

Equation (2.4) and the two degree n+2 wall values then give

    W_(n+2)^0=r2(P H_n+Q C_n)+Bn C_(n+2),
    W_(n+2)=W_(n+2)^0+z(s)H_(n+2).                    (3.3)

Indeed the required two ray values are
A[-nb+nM ae] and sigma A[-nf-nM ae], whereas (3.3) gives Q+Bn
and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
(1.1); their difference gives Bn. The unknown z is retained as a
smooth function. No A^-1 or tau^-1 appears in (3.1)--(3.3).

For the degree n+3 particular column define

    Da=(Aa)'-M tau A e,    De=(Ae)'+M tau A a,
    Ua=(Aa)''-M^2 tau^2 Aa-M[2tau(Ae)'+tau' A e],
    Ue=(Ae)''-M^2 tau^2 Ae+M[2tau(Aa)'+tau' A a].       (3.4)

The complete source -L0 W_(n+1)-L1 W_n has the following four angular
coefficients, with radial powers restoring homogeneity as in (3.6):

    SplusC=n(Ua+V0 Aa)+y FH-x FC+xi2 A'+n tau xi1 A
                                           +(K y+eta2)A/4,
    SplusH=n(Ue+V0 Ae)-x FH-y FC-xi1 A'+n tau xi2 A
                                           -(K x+eta1)A/4,
    SminusC=-y FH-x FC-xi2 A'+n tau xi1 A-(K y+eta2)A/4,
    SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(K x+eta1)A/4.  (3.5)

The plus frequencies are n+1 and the minus frequencies are n-1.
For instance XH_n=(H_(n+1)+r2 H_(n-1))/2 and
YH_n=(r2 C_(n-1)-C_(n+1))/2; substituting these and the corresponding
C_n identities in (2.2) gives (3.5), including V0 a and V0 e.
A particular polynomial is

    P3=r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
         +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8M].   (3.6)

Set Ac=(n^2+3n-1)/3 and

    T1=n[(-c+M e b-Ac a^3)A-a P],
    T2w=n[(-g-M a f-Ac e^3)A-e P].                    (3.7)

These are the required ray values for the z=0 column, divided by
1 and sigma respectively. On wall1 the lower shifts are
nA c-n(n-1)(n-2)A a^3/6, -nM A e b+n^2 M A a^3/2, and n a P.
Their negative sum is T1. On wall2, after division by sigma, the
three shifts are nA g-n(n-1)(n-2)A e^3/6,
nM A a f+n^2 M A e^3/2, and n e P. They give T2w.
The entire z=0 odd column is consequently

    W_(n+3)^0=P3+[T1-P3(v1)]C_(n+3)
                          +[P3(v2)/sigma-T2w]H_(n+3). (3.8)

Define the two normal derivatives of this column by

    Z1=SplusH/2-SminusH/(2M)-(n+3)T2w,
    Z2=(n+3)T1-SplusC/2-SminusC/(2M).                  (3.9)

They equal partial_(w1)W_(n+3)^0(v1) and
partial_(w2)W_(n+3)^0(v2)/sigma. Differentiation of (3.6)--(3.8)
gives these factors: the plus radial/harmonic pair contributes a
factor 2(n+2), the minus pair a factor 4, and the sine ray signs are
sigma,-sigma,-sigma for n+1,n-1,n+3. Thus no endpoint term is omitted.

## 4. The complete smooth raw load and every resonant freedom

The degree n+4 lower wall difference, wall1 minus sigma wall2, is

    Sigma=n(d_1-d_2)A
       +n(n^2+5n-2)(a^2b-e^2f)A/2-nM(ec+ag)A
       +n^2 M(n-1)ae(a^2+e^2)A/6+nP(b-f)
       -M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2
       +aZ1-eZ2.                                    (4.1)

Here is an explicit accounting by lower section:

| Section | Contribution to the wall difference |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)(a^2b-e^2f)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M(a^2b-e^2f)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | nP(b-f)-M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2 |
| W_(n+3)^0 | aZ1-eZ2 |

Put r=n+4 and let P_r Q0 be integral_0^(pi/2) sin(r theta)
Q0(s,cos theta,sin theta) dtheta. Define

    VB=Bn''+[V0-(n+2)^2 tau^2]Bn,
    Zop=xUa-yUe+xi1 Da-xi2 De
                           +[(Kx+eta1)a-(Ky+eta2)e]A/4,
    G=xy FH+S A'+(2n+3)tau E0 A+Kxy A/4+T2 A/4
          +5xi1 xi2 A/12
          +(2n+3)(2tau A'+tau' A)(x^2-y^2)/2.          (4.2)

The complete source projection is

    P_r[-L0 W_(n+2)^0-L1 W_(n+1)-L2 W_n]
       =-r VB/[2(n+3)]+nr Zop/[2(n+3)]+nr G/(2N).      (4.3)

For an explicit check of (4.3), projections of H_n,H_(n+2),H_(n-2),
C_n vanish, and those of C_(n+2),C_(n-2) are r/[2(n+3)],r/[6M].
When n=2, H_0=0 and the C_0 projection is 1/3. The needed product
projections are

| Polynomial on the unit circle | P_r value |
| --- | --- |
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi1 r/[4(n+3)], -xi2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta1 r/[4(n+3)], -eta2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E0/(12N) |
| rho(D beta)H_n | -nr T2/(12N) |
| beta^2 H_n | -nr xi1 xi2/(6N) |

These follow by expanding products into sines and cosines and integrating.
For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta),
which gives the two rho^2 rows from the listed cosine projections.
Bilinear polarization gives the mixed rows. This accounts for each term
of L1 and L2. The radial P,Q terms under L0 retain angular frequency n
and have zero projection, including all their s derivatives.

For every homogeneous polynomial Q0 of degree r, integration by parts
in theta gives

    P_r Delta_perp Q0=r[Q0(v1)-sigma Q0(v2)].           (4.4)

The desired ray values are minus the two lower wall shifts. Accordingly
define the complete raw residual by

    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)

This is a smooth linear differential expression in A of order at most
two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
or tau. In particular they define the actual forcing at s0.

The full degree n+3 response to the retained zH_(n+2) is

    -(n+2)z[a C_(n+3)+e H_(n+3)].                    (4.6)

It is harmonic and supplies both necessary quadratic-wall shifts. Write
K_j=j(j+2)/(j+1). Its contribution together with zH_j, j=n+2, to the
raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
coefficient of -L0(zH_j) is j(2tau z'+tau'z), whose angular projection
multiplies it by (j+2)/(2(j+1)); the two complete wall shifts add
j(j+2)delta z, with the quadratic-wall products cancelling. Thus

    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)

This is the first complete forced row, including every source and wall
term. A new free function multiplying H_(n+4) also remains at degree
n+4 after (4.7) is satisfied; it has zero transverse Laplacian and both
ray values zero, so does not enter this row. The smooth unknown z was
never set to zero in the actual state. Taking z=0 in the named particular
column (3.3),(3.8) is only a coordinate choice restored by (4.6)--(4.7).

## 5. Pointwise rational reduction on a punctured arc

Here divisions are made **only where tau and A are nonzero**. Section 7
proves nonvanishing there. Set ell=A'/A, u=delta/tau, ell0=-tau'/(2tau).
By (1.1), ell=ell0-Mu. Define

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    Vaux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
        +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
        +3(ay+ex)/2+(x^2-y^2)/2,
    Sder=tau Vaux'+2delta Vaux.                       (5.1)

Using the B,R defined in the statement, the full rational identity is

    F_n:=Rraw_n[A]/[n(n+4)A]
       =(d_1-d_2)+n Lcal+B+R/(n+1)+(Sder-R)/(n+3).    (5.2)

This is a pointwise identity, before any integral or residue. To make
its algebra auditable, divide the smooth expressions (3.1)--(4.2) by A
and replace derivatives using

    (Az)'/A=z'+ell z,
    (Az)''/A=z''+2ell z'+(ell'+ell^2)z,
    ell'+ell^2=ell0'+ell0^2-M(u'+2ell0 u)+M^2 u^2,
    2tau ell+tau'=-2M delta,
    ell0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.                   (5.3)

Substitution in (4.5) gives the following full coefficient identity:

| Power of n in N[F_n-(d_1-d_2)] | Coefficient |
| --- | --- |
| 3 | Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+Sder |
| 0 | 3B+2R+Sder |
| greater than 3 | 0 |

In performing this collection the apparent factor 1/n cancels because
Bn=n[v+M ae]A. Details separating all derivative terms are as follows.
The second-derivative part of Sder is

    (ae)''-(tau'/tau)(ae)'
      +(a''x+a'x'-e''y-e'y')/2
      -(tau'/tau)(a'x-e'y)/2
      +(b''-f'')/4-(tau'/tau)(b'-f')/4.

Its delta terms are tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], plus 2delta times the first
four summands of Vaux. Its remaining terms are
3tau(ay+ex)'/2+3delta(ay+ex)+tau(xx'-yy')+delta(x^2-y^2).
The coefficient of the pole at n=-1 is precisely R, using
ell0'+ell0^2=-tau''/(2tau)+3(tau')^2/(4tau^2); the coefficient at
n=-3 is Sder-R. After subtracting these two rational terms, the
remaining expression is nLcal+B. Its wall-fourth-jet and cubic-product
terms are 2(ag+ec) and (-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
The remaining derivative, frame, and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These enumerate every term of B. Multiplication by
N=n^2+4n+3 gives the printed coefficient table and proves (5.2).
The k^2 part supplies a separate check: the two contributing normalized
terms are k^2[(n-1)ae+v]/[2(n+1)] and
-k^2[v+(n+1)ae]/[2(n+3)], whose sum is k^2(v-2ae)/N,
exactly the k^2 part of 2R/N. No division by n-2 occurs, so n=2 is
included, with the C_0 term already accounted for in (4.3).

This reconstructs the pointwise algebra in accepted
`5c672a0e2a039ba2` from the displayed finite rows. Its global theorem,
its periodic weights, and its assumption tau!=0 on a whole loop have
not been extended by assertion to the present zero.

## 6. The entire tower and the flatness induction

This section treats all normal degrees, not a truncation at the first
row. Let Q_a be the normal-degree-a term of the exact operator (2.1)
outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
Each Q_a is a finite smooth differential operator in s preserving
normal degree apart from its indicated increase a. The row for a
homogeneous section of degree r is

    Delta_perp W_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).    (6.1)

For r<2 the sum is empty. All derivatives in this row are of finite
order and all coefficients are smooth even when tau=0.

For clarity, choose a fixed polynomial right inverse of Delta_perp.
If F is homogeneous of degree r-2, let I_X mean integration in X with
zero constant term. Then

    P_r F=sum_(q>=0) (-1)^q I_X^(2q+2) partial_Y^(2q)F              (6.2)

is finite, homogeneous of degree r, and Delta_perp P_r F=F.
Indeed the X second derivatives give the sum with I_X^(2q), and
the Y second derivatives give the negative of its terms q>=1.
Only its q=0 term F remains. In particular the inverse acts by a
fixed finite linear map on polynomial coefficients and preserves
flatness of those coefficient functions at s0.

The lower wall shift at degree r is a finite polynomial expression
in lower section coefficients and actual wall Taylor coefficients.
It also preserves flatness of the lower sections. The harmonic
kernel of (6.1) is span{C_r,H_r}. When r is odd, the ray values of
these two harmonics are independent, so the two wall values uniquely
fix both coefficients. When r is positive even, the first wall fixes
the C_r coefficient and leaves a free real smooth coefficient z_r
multiplying H_r; the second wall gives a compatibility of lower
sections. We use this as a decomposition of an ACTUAL tower, so its
already occurring compatibilities are satisfied, not silently assumed
solvable for arbitrary lower data.

More precisely, for each positive even j, W_j has a particular part
determined by W_0,...,W_(j-1), plus z_j H_j. Its next odd section is
a lower-state part plus

    -j z_j[a C_(j+1)+e H_(j+1)].                     (6.3)

The reason is that (6.1) for W_(j+1) involves only sections through
j-1, so a change z_j H_j has a harmonic odd response; its two quadratic
wall shifts give exactly (6.3). Its contribution to the degree j+2
compatibility is

    K_j T_j z_j,   K_j=j(j+2)/(j+1).                 (6.4)

To verify the coefficient for arbitrary j, project against H_(j+2).
The C_j source coefficient of -L0(z_j H_j) is
j(2tau z_j'+tau' z_j), and its projection is multiplied by
(j+2)/(2(j+1)). The cubic wall shifts and (6.3) contribute
j(j+2)delta z_j, while the two quadratic-wall products cancel.
The sum is precisely (6.4). This is the calculation behind (4.6)--(4.7)
with arbitrary j, and entails no division by tau. Hence the actual row
has the triangular form

    K_j T_j z_j+F_j(W_0,...,W_(j-1))=0.              (6.5)

Here F_j is the complete linear lower-state load, obtained by (6.1),
(6.2), both wall substitutions, and the displayed angular projection.
It is a finite combination of derivatives of the lower coefficients
with smooth geometric multipliers. Therefore if all lower coefficients
are flat at s0, so is F_j. No source term has been dropped.

The initial sections W_0,W_1 are zero on the curve arc: both tangent-wall
values kill the degree-zero and degree-one harmonic polynomials.
Suppose now tau has finite order h>=1 and delta has finite order
l<h-1. For a smooth z with least nonzero Taylor coefficient z_m at
degree m, write tau=t^h b0 and delta=t^l d_l, with b0(0)d_l(0)!=0.
The product (j+1)delta z has first nonzero Taylor coefficient
(j+1)d_l(0)z_m at degree l+m. The other terms tau z' and tau'z/2
have Taylor order at least h+m-1, strictly larger; for m=0 the
derivative term has at least this order as well. Thus T_j z cannot
be flat. Equivalently,

    T_j z flat implies z flat                       (6.6)

in this case. If tau is flat and delta has finite order, both terms
containing tau have zero Taylor series and multiplication by delta
is injective on nonzero formal Taylor series. Equation (6.6) remains
valid. This reasoning concerns Taylor series of smooth functions
only; it does not assume their convergence.

Apply (6.5) at j=2. The lower load is flat, so z_2 is flat by (6.6).
Its particular part and the following odd section are flat by their
explicit finite constructions. Repeating for j=4,6,... shows that
EVERY coefficient of EVERY W_r is flat at s0. Consequently the full
boundary jet of v0 is zero, contradicting the accepted finite-order
statement in Section1. This works for any nonzero v0 in V.

We have proved the necessary inequality ord_0(delta)>=h-1 whenever
ord_0(tau)=h is finite, and proved that delta is flat whenever tau
is flat. In the latter case the proof stops: if both are flat,
(6.6) is unavailable and (6.5) by itself supplies no flatness
propagation or pair exclusion.

## 7. Legitimate reduction, exact order, and indicial arithmetic

At a finite zero write tau=t^h b0, with b0 smooth and nonzero after
shrinking I. The conclusion of Section6 and smooth Taylor division
give delta=t^(h-1)d0 with d0 smooth, possibly zero at zero for now.
Equation (1.1) factors as t^(h-1) times

    t b0 A'+[h b0/2+t b0'/2+(n+1)d0]A=0.            (7.1)

All coefficients in (7.1) are smooth. The equation holds for t!=0
by division and at t=0 by continuity. Conversely it implies (1.1)
by multiplication. There is no independent point-supported smooth
solution lost by this reduction.

Put c=d0(0)/b0(0) and

    alpha_n=-h/2-(n+1)c,
    mu(t)=(d0(t)/b0(t)-c)/t,
    M(t)=integral_0^t mu(u)du.                       (7.2)

The numerator of mu is smooth and vanishes at zero, so mu is smooth.
Off zero, (7.1) is

    A'/A=alpha_n/t-b0'/(2b0)-(n+1)mu                (7.3)

whenever A is nonzero. Its full homogeneous solution on each
punctured half is a real constant times

    |t|^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).       (7.4)

This expression solves the linear equation, and scalar regular ODE
uniqueness on each half shows it describes ALL solutions there,
including the zero solution. Since A is a nonzero germ, at least
one side constant is nonzero.

If alpha_n<0, a nonzero side solution is unbounded. If alpha_n>=0
is not an integer, differentiating the power through order
floor(alpha_n)+1 leaves a nonzero power of negative exponent;
the smooth unit cannot cancel its first singular derivative.
It therefore fails to be smooth. Thus a nonzero smooth germ requires
alpha_n to be a nonnegative integer. Its alpha_n-th derivative
at zero matches the two side constants with the sign of t^alpha_n.
A zero constant on one side forces the other to be zero.
Consequently the full smooth homogeneous kernel is one-dimensional:

    A=c_n h_n, h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),               (7.5)

with a single real constant c_n. A nonzero solution has precisely
finite order alpha_n and is nonzero on BOTH punctured halves.
This pays for every division by A in Section5.

If d0(0)=0, alpha_n=-h/2<0. Since a least nonzero section germ exists,
this is impossible. Thus ord_0(delta)=h-1 exactly. Moreover (7.2)
and alpha_n>=0 imply

    lambda=-2d0(0)/b0(0)=(2alpha_n+h)/(n+1)>0.       (7.6)

Reduce this rational number to P/Q. The denominator n+1 is odd,
so Q is odd. Cancellation is by an odd divisor and hence preserves
the parity of the numerator; P has the parity of h. Coprimality
gives Q|(n+1). Conversely, for any even n>=2 with Q|(n+1),
P congruent h modulo2, and P(n+1)/Q>=h, formula (7.5) is a
smooth nonzero homogeneous germ. This is a scalar converse only,
not realization of a physical field or complete tower.

In this notation (7.2) is precisely mu=delta/tau+lambda/(2t).
A local origin is defined by a nonzero section GERM. The proof did
not require A(s0)!=0 and in particular includes alpha_n=0 and
every positive alpha_n. It also does not say that the set of
admissible n is finite: after one admissible n, every n+2Q r,
r a nonnegative integer, is admissible with exponent alpha_n+Pr.

## 8. Full first successor, excess powers, and the necessary residue

Assume Q=1, write its numerator as P, and retain an actual origin n.
Then P>0, P congruent h modulo2, alpha_n>=0, and
alpha_(n+2)=alpha_n+P is also a nonnegative integer. Define w as in
the statement. From (7.5),

    h_n/h_(n+2)=t^(-P)e^(2M)=w,
    w'=2delta w/tau.                                (8.1)

The factor |b0|^(-1/2) in BOTH generators is essential; it cancels
in their ratio but not in either homogeneous equation. All powers
of t here are INTEGER powers, so these are identities on both
sides of zero with one common smooth unit.

Let A=c_n h_n, c_n!=0. Sections3--4 give the complete smooth raw
forcing, with every lower wall, frame, k^2 and odd-response term:

    T_(n+2)z=f_raw,
    f_raw=-Rraw_n[A]/K_(n+2).                        (8.2)

Here z is the actual coefficient of H_(n+2) after the printed
particular choice; it is a smooth real function on I. It was
never set to zero in the actual tower. Section5 and (8.1) imply,
on the two punctured halves,

    (z/h_(n+2))'
       =-c_n*n(n+3)/(n+2)*(w/tau)F_n.               (8.3)

Necessity of a residue condition follows directly from actual
smoothness: with beta=alpha_(n+2),
z/h_(n+2)=t^(-beta) times a smooth function. The derivative of a
finite Laurent-smooth function has zero t^(-1) coefficient. This
does not require any sufficiency theorem for (8.2).

For h>1 there are further, logically separate necessary conditions.
Its undivided left side is t^(h-1) times a smooth function. Thus

    f_raw^(r)(0)=0, 0<=r<h-1.                       (8.4)

Equivalently, write h_(n+2)=t^beta g, where g=|b0|^(-1/2)e^(-(n+3)M)
is a smooth nonzero unit. The function
f_raw/(tau h_(n+2))=t^(-h-beta) f_raw/(b0 g)
cannot have powers t^(-h-beta),...,t^(-beta-2), since the derivative
of t^(-beta) times a smooth function has lowest possible power
t^(-beta-1). Vanishing of these h-1 excess coefficients is
equivalent to (8.4). Even after (8.4), the coefficient at t^-1
must vanish. These are retained conditions on the COMPLETE f_raw.
We neither replace (8.4) by the residue nor claim residue sufficiency.

For the finite geometric evaluation, tau'/tau has pole order at
most1, tau''/tau at most2, and delta/tau has pole order1.
Inspection of the full B,R in the statement gives poles of order
at most2. Hence (w/tau)(d_1-d_2+B) and (w/tau)R have poles at most

    P+h+2.                                         (8.5)

The auxiliary Vaux of (5.1) has pole at most h+1, since its
delta/tau^2 term has that order; w Vaux remains Laurent-smooth
of finite integer pole order. This explicitly treats the
higher-order zero rather than using the simple-zero pole count.

If H=t^-q a with a smooth, finite Taylor expansion of a determines
all negative Laurent coefficients. Increasing q leaves the same
coefficients. Differentiation gives no t^-1 term: an integer power
t^r differentiates to r t^(r-1), whose possible r=0 contribution
is zero. The smooth remainder has no negative powers. Thus every
derivative of a finite Laurent-smooth function has zero residue
in the real definition of the statement.

Now use the COMPLETE pointwise identity (5.2). Equations(5.1),(8.1)
give exact derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)Sder=(w Vaux)'.                           (8.6)

They are valid on both punctured halves; both primitives have
finite integer Laurent orders across zero. Their derivative
residues vanish, but their source contributions have not been
deleted from (8.2). Taking the residue in (5.2) gives

    Res_0[(w/tau)F_n]
       =J_h+[1/(n+1)-1/(n+3)]R_h
       =J_h+2R_h/[(n+1)(n+3)].                      (8.7)

The left side is zero by (8.3), and its prefactor there is nonzero.
This proves the full first-successor NECESSARY condition, including
n=2. No negative-frequency truncation or division by n-2 occurs
in Sections3--5; the C_0 projection was included in (4.3).

A legitimate smooth particular-coordinate change at degree n+2
adds chi H_(n+2), with its entire odd response (4.6). Its raw
load changes by K_(n+2)T_(n+2)chi. After the corresponding division
its change is (chi/h_(n+2))', of zero residue. The added raw source
is also divisible by t^(h-1). Thus both (8.4) and the residue
necessity are invariant under such a coordinate change. A smooth
homogeneous multiple of h_(n+2) remains available whenever a smooth
particular solution exists; subsequent rows may restrict it. The
still higher free H_(n+4) section never enters (8.2).

The fifth-wall contribution provides a concrete nonzero coefficient
in the test, without any physical deformation:

    Res_0[(w/tau)(d_1-d_2)]
       =[t^(P+h-1)] e^(2M)(d_1-d_2)/b0.

The coefficient multiplying (d_1-d_2)^(P+h-1)(0) is exactly
1/[b0(0)(P+h-1)!], which is nonzero. Neither R_h nor the other
terms of J_h involve this fifth-wall derivative. This is only an
identity in the stated actual geometric data, not a construction
of an equal-data pair or a claim that its values are generic.

## 9. Two actual origins, including at a multiple zero

Choose two independent v_1,v_2 in V. Each has a least nonzero
transverse section germ by Section1 and an admissible even origin
by Section7. If their origins differ, label them n<m. If both
start at n, their leading coefficients are c_1 h_n,c_2 h_n with
nonzero REAL constants, on a common small arc around s0.
The field v_2-(c_2/c_1)v_1 is nonzero by independence in the actual
own exterior. Its sections through n are identically zero on that
arc, while finite boundary order at s0 supplies a finite next
origin m>n. Its amplitude again belongs to span_R{h_m}.
This yields two distinct actual origins without assuming either
leading value is nonzero at the distinguished point.

If Q=1, applying (8.7) to both gives

    J_h+2R_h/[(n+1)(n+3)]=0,
    J_h+2R_h/[(m+1)(m+3)]=0.

The two positive denominators differ strictly for n<m. Subtraction
gives R_h=0, and either equation then gives J_h=0. Therefore a
nonzero residue pair excludes the original equal-far-field pair.

Both original sources remain present. On wall1 the first coefficients
are nA and mA_m; on wall2 they are -(-1)^(n/2)nA and
-(-1)^(m/2)mA_m. Real normalizations, actual unit normals, and the
smooth gauge act triangularly in normal order. In particular these
are the two original real phases, not independent prescribed
densities. The amplitudes may vanish at s0 but have finite
tangential orders there; the accepted full finite-jet injection
is exactly what is used.

## 10. Explicit simple-zero specialization and precise boundary of scope

When h=1, lambda=P/Q has positive odd coprime numerator and denominator.
This is the accepted simple-zero arithmetic in the present coordinates.
For Q=1, P is positive odd and

    alpha_n=[P(n+1)-1]/2,
    h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),
    w=t^-P e^(2M), pole bound P+3.

To compare with B01's normalization, put
mu_old=(delta+(P/2)tau')/tau and M_old=int_0^t mu_old.
Then

    mu_old=mu+(P/2)b0'/b0,
    M_old=M+(P/2)log(|b0(t)|/|b0(0)|),
    tau^-P e^(2M_old)=b0(0)^(-P) w.                 (10.1)

The factor is nonzero, including when b0 is negative. The two residue
pairs differ by precisely this common nonzero factor and therefore
give the same vanishing tests on both sides. The old leading generator
tau^alpha_n e^(-(n+1)M_old) is also a nonzero real constant multiple
of (7.5). Thus the claimed simple-zero inclusion is an actual
specialization, not a change in hypotheses.

For h=1, (8.4) is empty. For h>1 its h-1 conditions are not omitted.
No sufficiency of the residue alone is asserted in either the theorem
or its physical consumer. All results are local at the selected zero;
other parts of the closed curve can contain arbitrary zeros or zero
arcs. No periodic inverse from a nowhere-zero loop is carried through
this zero.

The full proved-on-paper chain is: original equal-data pair ->
actual exposed two-wall jets and two independent real phases ->
entire-tower restriction on orders and regular-singular generators ->
complete first-successor residue equations -> contradiction if
(J_h,R_h)!=(0,0). The first arrow not supplied toward a general-CB
proof is that an arbitrary surviving pair has an applicable selected
zero with Q=1 and a nonzero residue pair, or another condition that
excludes the remaining actual two-origin towers. In particular Q>1,
both residues zero, simultaneous flat tau/delta, nonorthogonal
intersections, and the general nested branch are not resolved.

## intuition
Use every even transport row to force the entire boundary jet flat when the twist/cubic orders mismatch, then classify the regular-singular germs. In the integer-gap case the complete first inhomogeneous source has two finite geometric residues; two independent original real phases force two distinct origins and hence both residues vanish. This is a scoped finite-order twist-zero theorem, not general CB uniqueness.

 succeeded in 0ms:
# CURRENT independent ten-hour activation20261014T075449Z

Explicit human authorization supersedes only old timing/activation. Unique T0=2026-10-14T07:54:49.309805UTC, ALLSTOP17:54:49.309805UTC; same main/currentGoal, no reset. Old20261013T170103Z sealed. LIVE_STAGE and stages/20261014T075449Z/control/MAIN_INSTRUCTIONS.md plus complete fixed TASK/MATH_TARGETS govern.37 accepted unchanged. Current complete route/coverage record is this new stage delivery; three new authors stage11r2a/b/n only. Six actual actors INCLUDINGrootops, checker OR verifier sixth, one submit. GeneralN/X/CB/SCOPEN. No paid fallback, model/account switch, outer automation or nextstage. New stage conservative5% quota reserve applies. N seat first6h;30min controls and2h comparisons adjust methods, not early-stop gates.

---
Older dated entries below are historical.

# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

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

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

 succeeded in 0ms:
---
fact_id: d7d67e80115d22f9
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual phase rank transfer at a genuine zero-twist endpoint

Author stage11r2b. Stage 20261014T075449Z, round05. PHAROS.
Whole native-review payload based on the complete frozen round02 object.
NECESSARY_CONSTRAINT / SCOPED_PHASE_RESTRICTION. Proof: PROOF.md.
Acceptance is determined only by the native terminal receipt and fact graph.
This endpoint statement is separate from accepted zero-arc fact 13151e527ea18cb0.

Fix arbitrary k>0 and d in S^2 and retain p(x)=exp(ik d dot x), with
coefficient one. For i=1,2 let D_i be nonempty bounded open obstacles
with path-connected materials, complete compact connected embedded
one-sided smooth walls Gamma_i, and connected own exteriors
G_i=R^3 minus closure(D_i). Their actual sound-soft fields U_i=p+s_i
are locally H^1 up to their walls, solve (Delta+k^2)U_i=0 throughout G_i,
vanish on the whole Gamma_i, and have outgoing scattered fields s_i.
Use the complete complex FF4 convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Suppose F_1=F_2. Let E be the unbounded component of G_1 intersect G_2.
Assume the original walls meet orthogonally along a smooth embedded
closed curve gamma contained in Gamma_1 intersect Gamma_2 intersect
boundary(E). Orient its arclength t by T=nu_1 cross nu_2, with nu_i the
normal from material into its own fluid. Put e_1=nu_2,e_2=nu_1 and

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

At a chosen point t=0 use the actual tube
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). Write the walls as

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+O(r^4),
    f_2=e r^2+f r^3+O(r^4),
    delta=b+f, C=-2ae-b-ax+ey+xy/2.

The coefficients include their Taylor factorials; every higher actual
wall coefficient is retained in the proof. Assume tau=0 on I=(-eta,0)
and tau!=0 at points arbitrarily close to 0 on the positive side. Thus
0 is a genuine endpoint. The positive side may have a single adjacent
nonzero interval, infinitely many components, isolated zeros or
accumulating zero sets. Assume C(0)!=0 and shrink I so C is nonzero
there. No assumption is made on C away from this neighborhood.

The actual common exposed jets are named in the positive real gauge
W=(1-xX-yY)^(1/2)U. Write W_j for its degree-j homogeneous normal
section. For positive even j let z_j be the coefficient of
H_j=Im(X+iY)^j in the TOP harmonic part of W_j. This is a fixed finite
linear functional of the actual normal jet; it is defined smoothly
across all twist zeros. Let n be the least degree nonzero as a complex
section on I. Then n is positive even, W_j=0 for j<n on I, and
W_n=A H_n with A=z_n. Lower sections may be nonzero on the positive
side despite being flat at 0.

**Proposed endpoint restriction.** If Re A and Im A are independent real
functions on I, then w(0)=Im(conjugate(A(0))A'(0)) is nonzero. There is
a neighborhood of 0 with the following property. For any connected
component J of {tau!=0} on the positive side which either has 0 as
its endpoint or has BOTH endpoints in that neighborhood, and every
t_* in J, the finite actual matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2)

has real rank TWO. Its rank is independent of the interior point t_*.

Equivalently, take either original conormal source q_i=partial_(nu_i)U_i
in its graph coordinate r and write

    a_(i,ell)(t)=partial_r^ell q_i(t,0)/ell!.

Then the finite matrix with rows
(Re a_(i,j-1)(t_*),Im a_(i,j-1)(t_*)), j=2,4,...,n-2, has rank two.
All lower forced responses are included in the equivalence; the change
from z_j to these source coefficients is a real lower triangular matrix
with nonzero diagonal, reconstructed from the entire PDE and both wall
substitutions. This is a necessary condition on the actual source, not
an extra physical observation or a source prescription.

Consequently n=2 or n=4 cannot have two independent leading real phases
at such a genuine endpoint. For those two origins, A has one constant
complex phase on the connected regular-C zero arc. The other actual
real phase has a finite later normal origin after that constant phase
is eliminated; it has NOT been excluded. Thus this conclusion is a
scoped phase restriction, not a pair-uniqueness theorem.

For n=6 the required source condition is explicitly

    Delta_i(t)=Im(conjugate(a_(i,1)(t))a_(i,3)(t)) != 0

on every component under consideration. With all the original source
terms retained, these determinants satisfy

    Delta_2=-Delta_1,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i.

They are nevertheless flat at 0. Their nonzero values away from 0 do
not contradict finite boundary order of the higher whole field.

The complete finite transport is specified in PROOF.md
Sections 2--3. Its undivided rows are

    K_j{tau z_j'+[tau'/2+(j+1)delta]z_j}+F_j=0,
    K_j=j(j+2)/(j+1),

where F_j is evaluated by the full polynomial source and both exact
binomial wall substitutions, with every lower coordinate and forced
section retained. On each nonzero component this gives a real triangular
finite system for the two actual phase columns. Its homogeneous part
has diagonal -tau'/(2tau)-(j+1)delta/tau; all off-diagonal coefficients
are explicitly generated by that finite procedure. Endpoint limits are
taken only after adding the complete forced and homogeneous responses.
The entire first nontrivial F_4 is printed in proof Section 6.

For any surviving same-origin rank-two branch at n>=6, a further precise
norm consequence holds. Let J_i(t) be the lower source matrix just
defined and let E_0 have columns (Re z_n(0),(Re z_n)'(0)) and
(Im z_n(0),(Im z_n)'(0)). On the actual two-dimensional source image,
define T_i(t)[J_i(t)v]=E_0v for v in R^2. With the ordinary Euclidean
norms on these fixed finite-jet spaces, for every integer M>=0 one has

    ||T_i(t)|| >= c_M t^-M

on the relevant components sufficiently close to 0, for some c_M>0.
This follows from flatness of all lower source entries and invertibility
of E_0. It is a necessary growth cost, not a physical upper bound.

The proof also supplies an independent full own-fluid quotient argument
for the degree-two case. It factors both physical real phases by the
two actual wall defining functions, retains their conormal sources,
and derives 2tau R'=0 from the actual Helmholtz equations and symmetry
of the mixed Hessian. At higher multiplicity extra real nodal sheets
prevent the required quotient from being a smooth unit; their source
response is not discarded.

The blanket assertion that flat lower forcing divided by flat tau is
bounded is false at the auxiliary finite-operator level. Proof Section 7
gives an exact smooth construction satisfying the full first two tube
rows with C=1 on the zero arc and C(0)=1 (hence C nonzero near 0)
and a nonflat upper section, but F_4/tau unbounded.
It is neither a physical counterpair nor a realization of the infinite
tower or of the original scattering source.

Only accepted e134fee5ad2d6fa8, 352e15c5acb74e86 and 2c98210dc59fde04
are proposed mathematical predecessors. The regular second-order
zero-arc row is reconstructed internally from the accepted full raw row;
round01 is not adopted as a fact. No division by a possibly vanishing
physical amplitude, analytic wall, equality in hidden fluid, material
PDE extension, nonresonance, convexity, or changed incident field occurs.
The C(0)=0 class, two independent flat lower states at n>=6, later
distinct physical origins, and general N/X/CB/SC remain unresolved.

## proof
# Complete lower-state transfer at a genuine zero-arc endpoint

Stage 20261014T075449Z. Author stage11r2b, round05. PHAROS.
Whole native-review payload preserving the complete round02 derivation.
Acceptance is determined only by the native terminal receipt and fact graph.
The separate zero-arc theorem is accepted fact 13151e527ea18cb0; it is
an overlap check, not a predecessor of this endpoint object.
General N/X/CB/SC remain OPEN.

## 1. Original physical scope and precise question

Fix k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d dot x).
Let D_1,D_2 be the original nonempty bounded CB obstacles with complete
compact smooth embedded one-sided connected walls Gamma_i, path-connected
materials, and connected own exteriors G_i=R^3 minus closure(D_i). Their
actual fields U_i=p+s_i are locally H^1 up to their walls, solve
(Delta+k^2)U_i=0 in the WHOLE own G_i, vanish on the
WHOLE own Gamma_i, and have outgoing s_i. Use FF4 far fields
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).
Suppose F_1=F_2. Only in the unbounded common component E are the fields
identified. Let an exposed smooth closed orthogonal intersection curve have
arclength t, t=0 at the endpoint under study, frame

    T=nu_1 cross nu_2, e_1=nu_2, e_2=nu_1,
    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

The actual wall graphs in Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t) are

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+...,
    f_2=e r^2+f r^3+g r^4+d_2 r^5+....

All factorials are included in these real smooth Taylor coefficients;
all omitted higher actual coefficients are retained in the recursion.
Write delta=b+f, v=(f-b)/2. A prime means d/dt.

Assume tau=0 on I=(-eta,0), and that 0 is a genuine endpoint: there
are points with tau!=0 arbitrarily close on the positive side. A single
adjacent component (0,beta) is NOT assumed unless explicitly stated.
Smoothness makes tau flat at 0. Accepted 352e15c5acb74e86 then makes
delta flat at 0; accepted e134fee5ad2d6fa8 makes delta=0 on I.

Let h=1-xX-yY, W=h^(1/2)U, and W_r its degree-r homogeneous normal
Taylor section. The common exposed jets and their legitimate actual
own-fluid interpretation are those of accepted e134fee5ad2d6fa8.
Let H_r=Im(X+iY)^r, C_r=Re(X+iY)^r, H_0=0,C_0=1. The coefficient z_r
for even r>=2 will mean the TOP H_r harmonic in the Fischer decomposition
of W_r; this fixes its representative without dividing by a physical
amplitude. Its real and imaginary parts are the two actual phase data.

Take n to be the least complex normal degree nonzero on I. On I,
W_r=0 for r<n and W_n=A H_n, A=z_n. Such a finite n exists by accepted
2c98210dc59fde04, and n is positive even. All W_r with r<n are flat
at 0, but need not vanish on the positive side. No such vanishing is
assumed below.

For the same-origin phase conclusion, assume C is nonzero up to and
through 0, where the zero-arc coefficients are

    K=x^2+y^2,
    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+xa'-ye',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                              +(x y''+y x'')/8+5x'y'/24.

The zero-arc row, reconstructed below from the accepted full raw row, is

    L_n A=C A''+[C'+(n+2)D]A'
                 +[(n+1)(n+3)B+(n+1)D'/2+V]A=0.        (1.1)

The round01 manuscript is not used as a predecessor. For a self-contained
endpoint proof, Section 1.1 supplies the needed reduction directly from
accepted 352e15c5acb74e86. It is an internal calculation of this whole
unaccepted argument. In particular

    (C w)'+(n+2)D w=0, w=Im(conjugate(A)A'),           (1.2)

so two independent real leading amplitudes on I give w(0)!=0 when C
stays regular through 0. Conversely w(0)=0 forces w=0 on the connected
regular-C portion of I. The first transport at the endpoint is to be
computed using ALL lower sections, not by declaring T_n A=0 outside I.

### 1.1. Internal regularity calculation from the accepted raw row

Here the only input is the full undivided raw row in accepted
352e15c5acb74e86 Sections 3--4, with tau=delta=0 on I. It retains the
arbitrary next harmonic Z H_(n+2) and its whole odd response. That
column contributes exactly K_(n+2)T_(n+2)Z=0, so the complete row is
Rraw_n[A]=0; this is not an instruction to set Z=0 in the actual tower.

For explicit reduction put M=n+1,L=n+3,N=ML,V_0=k^2+K/4 and define

    H_op u=u''+V_0 u,
    R_x u=xu''+x'u'+(Kx+x'')u/4,
    R_y u=yu''+y'u'+(Ky+y'')u/4,
    B_0=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2),
    G_A=xyA''+(xy)'A'
              +[Kxy/4+(xy''+yx'')/4+5x'y'/12]A.

Substitute tau=delta=0, f=-b in that accepted COMPLETE source and BOTH
wall differences. Their unreduced scalar sum is

    Rraw_n[A]/[n(n+4)] =
      B_0 A+[a H_op(eA)+e H_op(aA)]/2
      -(b+L ae)H_op A/(2M)
      +[-a R_x A+e R_y A]/(2M)
      -H_op((M ae-b)A)/(2L)
      +[R_x(aA)-R_y(eA)]/(2L)+G_A/(2N).              (1.3)

For instance, the wall difference divided by n before the PDE projection
is B_0A+[aH_op(eA)+eH_op(aA)]/2+[-aR_xA+eR_yA]/(2M)
-(b+L ae)H_op A/(2M). The remaining three terms in (1.3) are exactly
the projected source, including the radial particular section whose
fourth longitudinal derivative has zero angular projection. This
identifies all parts of the accepted raw formula being collected.

There is no derivative higher than A'' in (1.3). After multiplying it
by N, its A'' coefficient is C: the ae terms give
N ae[1-L/(2M)-M/(2L)]=-2ae; the b terms give -b; the R_x,R_y pair gives
-ax+ey; G_A gives xy/2. Its A' coefficient is

    M[2(ae)'+b'+xa'-ye']-ax'+ey'+(xy)'/2
                                               =C'+(n+2)D.

The A coefficient is N(B_0-a'e')+M D'/2+V. To check the derivative
terms, the second derivatives of ae combine to (ae)''/L, those of b
to b''/(2L), and the x a', y e' terms to (xa'-ye')'/(2L); the remaining
product derivative is -a'e'. The remaining potential is

    -(2ae+b)V_0-[a(Kx+x'')-e(Ky+y'')]/4
                   +Kxy/8+(xy''+yx'')/8+5x'y'/24=V.

Thus Rraw_n=n(n+4)L_n/N, including n=2 where C_0 must be kept in the
accepted projection. This proves (1.1) internally. In fact the endpoint
rank argument only needs the real second-order character of (1.3) and
its nonzero A'' coefficient C, not a separate claim about the other
collected coefficients. Smooth regular second-order uniqueness up to 0
then makes independent leading amplitudes have nonzero endpoint
Wronskian. This pays the precise entrance used in Sections 4--5.

## 2. Complete finite reconstruction, with no suppressed lower load

Here is an explicit finite algorithm for every load used below. It is
the undivided tower of accepted 352e15c5acb74e86 Section 6, in the fixed
rotational polynomial inverse convention just specified.

Set rho=xX+yY, J=-Y partial_X+X partial_Y,
mathcal D=partial_t-tau J, beta=mathcal D rho. The exact gauged operator is

    Delta_perp+mathcal D(h^-2 mathcal D)+k^2+K/(4h^2)
                      +(mathcal D beta)/(2h^3)+5beta^2/(4h^4).

For a>=0 its normal-degree-a term outside Delta_perp is

    Q_a=(a+1)rho^a(mathcal D^2+K/4)
        +a(a+1)rho^(a-1)beta mathcal D
        +a(a+1)rho^(a-1)(mathcal D beta)/4
        +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0). (2.1)

Terms with a zero prefactor are omitted, so no negative power of rho
is used. Expanding h^-2,h^-3,h^-4 and differentiating rho^a proves
(2.1). It includes all longitudinal, twist, curvature and k terms.

Starting with W_0=W_1=0, for each degree r>=2 let

    G_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).              (2.2)

For a harmonic decomposition of a homogeneous source of degree r-2,
replace every term R2^q H_l or R2^q C_l, R2=X^2+Y^2, by respectively

    R2^(q+1)H_l/[4(q+1)(l+q+1)],
    R2^(q+1)C_l/[4(q+1)(l+q+1)].                    (2.3)

Call this finite linear right inverse P_r. The polynomial identity
Delta_perp(R2^(q+1)H_l)=4(q+1)(l+q+1)R2^q H_l and its cosine version
prove Delta_perp P_r G_r=G_r. There is no top harmonic in P_r G_r.

Put v_1=(1,0),w_1=(0,1),v_2=(0,1),w_2=(-1,0). The ENTIRE lower wall
shift is the finite coefficient sum

    S_(i,r)=sum_(ell<r) sum_(q=1)^ell
       [(partial_(w_i)^q W_ell)(v_i)/q!]
                      [u^(r-ell+q)] f_i(t,u)^q.     (2.4)

The bracket extracts the indicated Taylor coefficient. Formula (2.4)
is obtained by substituting u v_i+f_i(t,u)w_i into each homogeneous
W_ell; it includes every relevant wall coefficient and every lower
section, not just its leading harmonic.

Set c_r=-S_(1,r)-(P_rG_r)(v_1). For odd r>=3 the unique section is

    W_r=P_rG_r+c_r C_r+
             [-S_(2,r)-(P_rG_r)(v_2)]H_r/sin(rpi/2). (2.5)

For positive even r it is

    W_r=P_rG_r+c_r C_r+z_r H_r,                     (2.6)

subject to the second-ray compatibility. Here W_0=W_1=0. The divided
constants in (2.3),(2.5) are fixed nonzero numbers only.

For even r define sigma_r=(-1)^(r/2) and

    Pi_r G=integral_0^(pi/2)sin(rtheta)G(cos theta,sin theta)dtheta,
    R_r=Pi_r G_r+r[S_(1,r)-sigma_r S_(2,r)].          (2.7)

Integration by parts gives Pi_r Delta_perp W_r=r[W_r(v_1)-sigma_rW_r(v_2)],
so the actual compatibility is exactly R_r=0. For even j, insert z_j H_j
and its ENTIRE next odd response -jz_j[aC_(j+1)+eH_(j+1)] into (2.7)
at r=j+2. Their combined contribution is

    K_j T_j z_j,
    K_j=j(j+2)/(j+1),
    T_j=tau partial_t+tau'/2+(j+1)delta.              (2.8)

Indeed -Q_0(z_jH_j) has C_j coefficient j(2tau z_j'+tau'z_j),
whose projection is (j+2)/(2(j+1)); the complete two wall shifts add
j(j+2)delta z_j after their quadratic products cancel. Thus the exact
row is

    K_j T_j z_j+F_j=0.                              (2.9)

Here F_j is NOT an unspecified remainder: it is exactly (2.2)--(2.7)
at r=j+2 after setting ONLY the current coordinate z_j=0 in (2.6),
rebuilding its whole odd response, and retaining every earlier z_i
and every previously forced section. This finite recipe determines all
derivative coefficients in F_j from the original geometry. It preserves
flatness and is linear in the earlier z_i and their finite derivatives.

## 3. Exact first transport of both phase columns on a nonzero component

Let J be any connected component of {tau!=0} in the positive side.
Fix t_* in J and an even N. Write Z=(z_2,z_4,...,z_N)^T. Equations
(2.1)--(2.9) reduce to an EXPLICIT real lower triangular first-order
system on J,

    Z'=B_N(t)Z,  (B_N)_(j,j)=alpha_j
             =-tau'/(2tau)-(j+1)delta/tau.           (3.1)

The off-diagonal rows are obtained as follows, which fixes them fully.
Suppose earlier rows B_<j have been obtained. Write F_j as its finite
sum of differential operators on earlier z_i using (2.1)--(2.7).
Replace d^a z_i/dt^a by E_(i,a)Z_<j, starting with E_(i,0) the i-th
coordinate row and using

    E_(i,a+1)=E_(i,a)'+E_(i,a) B_<j.                 (3.2)

Then set the lower part of row j equal to -F_j/(K_j tau) after this
replacement. All lower derivatives, particular responses and source
terms are present. At j=2 the lower row is empty. Smooth coefficients
on each J suffice for ordinary first-order uniqueness on compact
subintervals; no boundedness at an endpoint is asserted.

Let Phi_N(t,t_*) be the real fundamental matrix with value Id at t_*.
The two ACTUAL real phase states obey

    [Z^R(t),Z^I(t)]=Phi_N(t,t_*)[Z^R(t_*),Z^I(t_*)]. (3.3)

This is the complete finite transfer, with no lost homogeneous
constants. Its lower block is invertible, so the real rank of the
matrix of lower even coordinates is constant on J. It is a finite-jet
test: z_j(t_*) is a fixed harmonic coefficient of the degree-j normal
jet of the original gauged field at that exposed curve point.

For additional detail at the first potentially nonflat degree n, put

    h_n(t)=|tau(t)|^(-1/2)
               exp(-(n+1) integral_(t_*)^t delta/tau),
    I_n(t)=integral_(t_*)^t F_n(u)/(K_n tau(u)h_n(u))du.

Then the whole last coordinate is

    z_n(t)=h_n(t)[z_n(t_*)/h_n(t_*)-I_n(t)].          (3.4)

It is understood componentwise for the two real phases, with their
own entire lower load F_n. Put c_n=z_n(t_*)/h_n(t_*). In an adjacent
component J=(0,beta), its
actual endpoint trace is the limit of the COMPLETE two-vector

    (z_n,z_n')=
      (h_n(c_n-I_n), alpha_n h_n(c_n-I_n)-F_n/(K_n tau)). (3.5)

No term in (3.5) is allowed a separate finite-limit assumption.
More explicitly, fix 0<epsilon<beta with t_* in (0,epsilon]. The trace
domain consists of those c in R^(N/2) for which Phi_N(t,t_*)c extends
to a C-infinity vector on [0,epsilon], with all components z_j for j<n
flat at 0. Its ordinary seminorms are the suprema of all coordinate
derivatives through any fixed order on this compact interval. The
undivided formulas then make every reconstructed section through N+1
smooth; R_(N+2)=0 is already the last system row, while the next free
harmonic at N+2 is unrestricted. This is an exact extension domain, not a claim
that arbitrary initial vectors are physical or smoothly extendable.
The actual states belong to it. All C^m seminorms refer to the complete
reconstructed smooth sections, never separately to the two summands
in (3.5).

The exact scalar current source at this row, without a phase rotation, is

    K_n tau Im(conjugate(z_n)z_n')
                         =-Im(conjugate(z_n)F_n).   (3.6)

Flatness of F_n at 0 does not by itself estimate the quotient in
(3.6). Sections 4--6 develop a finite rank consumer that avoids it.

### 3.1. Equivalent finite-jet test on either ORIGINAL conormal source

Let q_i=partial_(nu_i)U_i, using the original complex physical fields.
In each wall's graph parameter r write

    q_i(t,r)=sum_(ell>=1) a_(i,ell)(t) r^ell

as finite Taylor notation, with factorials included. The coefficient
a_(i,ell) is an actual source derivative, not an additional observed
field. Here is the complete reason its lower-state rank agrees with
(4.1), including curvature, twist and all forced sections.

For wall 1 set F=Y-f_1(t,X). The zero trace gives grad U_1=U_Y grad F
on that wall. The inverse tube metric and W=h^(1/2)U_1 give exactly

    q_1=mu_1 W_Y(t,r,f_1(t,r)),
    mu_1=h^(-1/2)
       sqrt(1+f_(1,r)^2+h^-2[f_(1,t)+tau(r+f_1 f_(1,r))]^2). (3.7)

All quantities in mu_1 are evaluated on that wall. It is real positive
and equals one at r=0. For wall 2, F=X+f_2(t,Y) instead gives

    q_2=mu_2 W_X(t,-f_2(t,r),r),
    mu_2=h^(-1/2)
       sqrt(1+f_(2,r)^2+h^-2[f_(2,t)+tau(r+f_2 f_(2,r))]^2). (3.8)

These are the actual material-outward normals. In (3.7), the new column
z_j H_j first contributes j z_j r^(j-1); in (3.8) it first contributes
-j(-1)^(j/2) z_j r^(j-1), for positive even j. All other terms in that
coefficient come from strictly lower normal coordinates and their
complete forced particular sections. In particular a top harmonic has
no earlier conormal contribution.

On a nonzero component, eliminate all such lower t derivatives by
(3.1)--(3.2). It follows that

    (a_(i,1),a_(i,3),...,a_(i,n-3))^T
                         =P_i(t)(z_2,z_4,...,z_(n-2))^T,           (3.9)

where P_i(t) is an exactly reconstructible REAL lower triangular
matrix with diagonal entries j for i=1 and -j(-1)^(j/2) for i=2.
Each is invertible at every interior component point. Formula (3.9)
retains the lower derivatives by conversion, not by omission; the
coefficients may grow towards the endpoint and no limit is claimed for
P_i separately.

Thus (4.1) has rank two exactly when the finite matrix of real and
imaginary parts of these odd conormal coefficients has rank two, on
EITHER wall. For n=6 the condition is the particularly concrete

    Im(conjugate(a_(i,1)) a_(i,3)) != 0,             (3.10)

at any chosen point of the component. For general n, at least one
minor Im(conjugate(a_(i,2r-1))a_(i,2s-1)) with 1<=r<s<n/2 must be
nonzero. Their values need not have a nonzero endpoint limit: the whole
lower state is flat there. The test concerns finite jets of the actual
unchanged source, not a new physical observation or a prescribed source.

For completeness the whole lower phase-minor matrix
mathcal W_(i,j)=Im(conjugate(z_i)z_j) obeys

    mathcal W'=B_<n mathcal W+mathcal W B_<n^T.      (3.11)

This follows by differentiating the two actual columns of (3.3); its
off-diagonal B entries contain all the eliminated forcing. On either
wall it is transformed to P_i mathcal W P_i^T, so no current coefficient
has been identified with its leading unforced approximation.

At the first remaining same-origin possibility n=6, write
D_24=Im(conjugate(z_2)z_4) and
Delta_i=Im(conjugate(a_(i,1))a_(i,3)). Since the two diagonal transports
are alpha_2,alpha_4, (3.11) and det P_1=8, det P_2=-8 give exactly

    Delta_1=8D_24, Delta_2=-8D_24,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i,
    Delta_i(t)=Delta_i(t_*) |tau(t_*)|/|tau(t)|
                    exp(-8 integral_(t_*)^t delta/tau).           (3.12)

Under the rank-two endpoint alternative these quantities must be
nonzero everywhere on each relevant nonzero component, while all their
endpoint Taylor coefficients at 0 vanish. This is a specific actual
source transition cost, not an exclusion: a flat nonzero determinant is
not inconsistent with finite boundary order of the higher full field.

## 4. Finite rank transfer restriction, first for an adjacent component

Suppose the two real leading amplitudes on I are independent. By (1.1)
with C(0)!=0, their initial value/derivative vectors at 0 are independent;
equivalently w(0)!=0. No nonzero constant real phase combination of
z_n can be flat at 0.

On an adjacent component J=(0,beta), form the finite actual lower matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2). (4.1)

**Claim inside this whole proof:** its rank must be TWO.

If its rank is zero, (3.1)--(3.3) make all lower sections zero on J for
both phases. Both z_n then solve the same real homogeneous T_n equation,
so their Wronskian is zero on J and at 0, a contradiction.

If its rank is one, there is a fixed nonzero real phase v in its kernel.
The lower-block uniqueness in (3.3) makes EVERY lower coordinate and
every reconstructed lower section of v zero on all of J. This is the
justified cancellation of the complete lower state, not a replacement
of the original forced equation by a homogeneous one. Hence its
g=z_n[v] solves T_n g=0 on J. It is not identically zero, since otherwise
w would vanish on J near 0. A nonzero solution is nowhere zero on J.

Choose an independent phase u. Its lower state is nonzero. Take its least
nonzero normal degree m<n on J. It is positive even and its leading
f=z_m[u] solves T_m f=0 and is nowhere zero on J. Both f and g extend
smoothly to 0 as actual coefficients, and f is flat there.

Eliminating delta from the two homogeneous equations gives the exact
integer-power relation, with a real nonzero constant c_J,

    g^(m+1)=c_J tau^((n-m)/2) f^(n+1).              (4.2)

For example, differentiation of logarithmic absolute values is
legitimate on J because f,g,tau have just been proved nonzero; it
gives (n+1)f'/f-(m+1)g'/g=-(n-m)tau'/(2tau).
The signs are absorbed into c_J. Relation (4.2) itself has no division
by either physical amplitude and extends to the endpoint.

Its right side is flat at 0. A smooth g with a finite first Taylor
order would give g^(m+1) a finite Taylor order, contradicting (4.2).
Thus g is flat. But on I it is a nonzero real combination of the two
independent solutions of the regular equation (1.1). The zero initial
data g(0)=g'(0)=0 force that solution to vanish, a contradiction.

This proves the rank-two requirement while retaining every lower forced
response. In particular n=2 or n=4 is impossible for this same-origin
rank-two alternative: (4.1) has respectively zero rows or one row.
If at any n a computed actual lower matrix has rank at most one, the
same conclusion holds. This is an actual-source finite-jet condition;
it is not asserted for arbitrary n or arbitrary actual fields.

## 5. The actual zero set: accumulating components, with no neighbor assumption

The restriction also yields the n=2,4 conclusion at a genuine endpoint
without a neighboring nonzero interval. Assume w(0)!=0 and shrink the
full coordinate neighborhood so w=Im(conjugate(z_n)z_n') is nonzero
there. Choose one constant phase so A_1=Re z_n never vanishes there.
Then (A_2/A_1)'=w/A_1^2 has a fixed nonzero sign. Consequently every
nonzero constant real combination of A_1,A_2 has at most ONE zero in
this neighborhood.

Consider a component J=(a,b) of {tau!=0} whose two endpoints lie in this
neighborhood. They satisfy tau(a)=tau(b)=0, regardless of their order
or whether other zeros accumulate at them. If the lower rank is zero,
w=0 on J as before. If the lower rank is one, the exact complete-state
cancellation produces f,g,m and (4.2) on J exactly as above. The actual
coefficient f is bounded at BOTH endpoints. Since n>m, (4.2) forces
g(a)=g(b)=0. These are two different zeros of the same nonzero real
combination of A_1,A_2, contradicting the preceding monotonicity.

Thus every such complete component must have lower rank two. If a
component has 0 as endpoint, Section 4 applies instead. If there is
no such adjacent component and nonzero points accumulate at 0, there
are arbitrarily close complete components contained in the chosen
neighborhood. One can see this by first selecting a zero point between
0 and its right boundary; all still closer nonzero components are
bounded by zeros inside that interval. Rank at most one on all these
components is impossible.

Therefore, for the ACTUAL zero set and a regular C endpoint, a leading
normal origin n=2 or 4 on the zero arc cannot carry two independent
real amplitudes. Its complex leading amplitude has constant phase on
the connected regular-C zero arc. The other physical phase persists:
accepted 2c98210dc59fde04 forces it to have some finite later normal
origin after constant phase elimination. This result does not exclude
the original pair by itself and does not delete that later phase.

For n>=6 the precise conclusion is the rank-two requirement on complete
nearby nonzero components (and on an adjacent one if present). Both
independent physical phases must already occur among their lower
states, despite those states being flat at 0. No universal bound on
their divided forcing has been derived.

## 6. Entire first nontrivial forcing: the order-four transfer

This section prints F_4 rather than leaving the first nontrivial load
inside the general coefficient-extraction recipe. Take A=z_2, with its
actual leading equation T_2 A=0 on the selected nonzero component.
The formulas are complex-linear and therefore transfer BOTH real phases.
No division by A occurs. Define

    V_0=k^2+K/4,
    xi_1=x'-tau y, xi_2=y'+tau x,
    eta_1=xi_1'-tau xi_2, eta_2=xi_2'+tau xi_1,
    S=x xi_2+y xi_1, E_0=x xi_1-y xi_2,
    T_0=x eta_2+y eta_1,
    F_H=A''-4tau^2 A, F_C=-2(2tau A'+tau'A),
    P=-[A''+(V_0-4tau^2)A]/12,
    Q=(2tau A'+tau'A)/6,
    J_2=2(v+3ae)A.                                  (6.1)

Here T_0 is a curvature expression, distinct from T_j in (2.8).
All second-order actual sections, including the free fourth section, are

    W_2=A H_2,
    W_3=-2A(aC_3+eH_3),
    W_4=R2(PH_2+QC_2)+J_2 C_4+z_4 H_4.             (6.2)

The identity Q=-delta A follows from T_2 A=0 and ensures BOTH ray
values of (6.2). Define

    D_a=(Aa)'-3tau Ae, D_e=(Ae)'+3tau Aa,
    U_a=(Aa)''-9tau^2 Aa-3[2tau(Ae)'+tau'Ae],
    U_e=(Ae)''-9tau^2 Ae+3[2tau(Aa)'+tau'Aa],
    S_+C=2(U_a+V_0 Aa)+yF_H-xF_C+xi_2 A'
                                      +2tau xi_1 A+(Ky+eta_2)A/4,
    S_+H=2(U_e+V_0 Ae)-xF_H-yF_C-xi_1 A'
                                      +2tau xi_2 A-(Kx+eta_1)A/4,
    S_-C=-yF_H-xF_C-xi_2 A'+2tau xi_1 A-(Ky+eta_2)A/4,
    S_-H=-xF_H+yF_C-xi_1 A'-2tau xi_2 A-(Kx+eta_1)A/4,
    P_5=R2(S_+C C_3+S_+H H_3)/16
                              +R2^2(S_-C C_1+S_-H H_1)/24,
    T_1=2[(-c+3eb-3a^3)A-aP],
    T_2w=2[(-g-3af-3e^3)A-eP],
    W_5^0=P_5+[T_1-P_5(v_1)]C_5
                              +[-P_5(v_2)-T_2w]H_5,
    Z_1=S_+H/2-S_-H/6-5T_2w,
    Z_2=5T_1-S_+C/2-S_-C/6.                         (6.3)

The COMPLETE fifth section is

    W_5=W_5^0-4z_4(aC_5+eH_5).                     (6.4)

Thus the forced response of the unknown fourth harmonic is retained.
The total sixth-degree lower-wall difference, excluding only that named
z_4 column which is restored by (6.4), is

    Sigma=2(d_1-d_2)A+12(a^2b-e^2f)A-6(ec+ag)A
          +2ae(a^2+e^2)A+2P(b-f)-6J_2(a^2+e^2)
          +aZ_1-eZ_2.                              (6.5)

Its contributions come respectively from W_2,W_3,W_4^0,W_5^0 under
both original graph substitutions; (2.4) gives the same sum.
The full source projection uses

    V_J=J_2''+(V_0-16tau^2)J_2,
    Z_op=xU_a-yU_e+xi_1D_a-xi_2D_e
                            +[(Kx+eta_1)a-(Ky+eta_2)e]A/4,
    G=xyF_H+S A'+7tau E_0 A+Kxy A/4+T_0 A/4
       +5xi_1xi_2 A/12+(7/2)(2tau A'+tau'A)(x^2-y^2).

Then the ENTIRE first forcing is

    F_4=Rraw_2[A]=6[Sigma-V_J/10+Z_op/5+G/15],
    (24/5){tau z_4'+[tau'/2+5delta]z_4}=-F_4.        (6.6)

These formulas are obtained by specializing the full smooth raw row of
accepted 352e15c5acb74e86 Sections 3--4 to n=2. The coefficient of C_0
in the angular source is retained: its projection against H_6 is 1/3.
There are no singular integer denominators at this lowest origin.
The free degree-six H_6 harmonic is still absent from this row and has
not been prescribed zero in the actual tower.

At t=0, modulo flat coefficient functions, F_4=(4/5)L_2 A, so the
normalized transfer reads T_4 z_4=-(1/6)L_2 A modulo such flat terms.
That congruence is NOT used to divide by tau on the positive side;
(6.6), not its Taylor quotient, is the full transport there. In
particular every term involving the actual k, curvature derivatives,
wall coefficients and the forced lower A survives in (6.6).

## 7. Failed flat-forcing estimate: an exact auxiliary operator diagnostic

The proposed implication under test is: smooth flat lower sections and
a smooth nonflat upper section make the lower forcing divided by flat
tau bounded, or make it controlled by a finite unweighted C^r norm.
This is false at the auxiliary transport level, even with a compatible
lower homogeneous row and a regular second-order successor operator.
The following is NOT a physical pair, original-wall construction, or
claim that the full geometric F_j can be replaced by this model.

For small positive t put

    f_0(t)=exp(-1/t^2), a_0(t)=cos(kt),
    L_0=partial_t^2+k^2, lambda=1/6,
    tau_0(t)=3lambda a_0(t)^3 f_0(t)^(-5)
       integral_0^t f_0(u)^5 L_0 f_0(u)/a_0(u)^4 du,
    delta_0(t)=-[tau_0(t) f_0'(t)/f_0(t)+tau_0'(t)/2]/3. (7.1)

Take t small enough that a_0>0 and L_0 f_0>0. Set f_0=tau_0=delta_0=0
for t<=0 and retain the smooth a_0=cos(kt) there. Each of f_0,tau_0,
delta_0 is C-infinity and flat at 0, while tau_0>0 for t>0.

Here is a written check of the regularity rather than an appeal to a
formal expansion. The integrand is
e^(-6/t^2)(4t^-6-6t^-4+k^2)/a_0(t)^4. Every derivative is bounded by
C_r t^-M_r e^(-6/t^2). The integral itself has the same kind of bound,
by monotonicity of t^-M e^(-6/t^2) on a sufficiently small interval.
Product differentiation of f_0^-5 times this integral therefore bounds
every derivative of tau_0 by a power of t^-1 times e^(-1/t^2).
The formula for delta_0 has the same property because f_0'/f_0=2t^-3.
Extension by zero is consequently smooth and flat.

Differentiation of the integral in (7.1) gives exactly

    tau_0'+[5 f_0'/f_0-3a_0'/a_0]tau_0
                                      =3lambda L_0 f_0/a_0.       (7.2)

Define T_j^0=tau_0 partial_t+tau_0'/2+(j+1)delta_0. Then

    T_2^0 f_0=0,
    T_4^0 a_0=-lambda L_0 f_0,
    L_0 a_0=0.                                      (7.3)

All equalities hold smoothly across 0. Thus both the flat lower state
and the nonflat smooth upper state obey their complete chosen rows.
One can retain an entire explicitly defined nearest-neighbor auxiliary
hierarchy by setting z_2=f_0,z_4=a_0,z_j=0 for j>=6 and imposing

    K_j T_j^0 z_j+d_j L_0 z_(j-2)=0,
    d_j=(j-2)(j+2)/[(j-1)(j+1)], z_0=0.              (7.4)

The j=4 ratio d_4/K_4 is lambda; j=6 uses L_0 a_0=0 and all later rows
are zero. This hierarchy is DEFINED as an auxiliary operator model;
it is not the actual tube tower, whose additional terms are (2.1)--(2.7).

For the precise failure, integration by parts with
(e^(-6/t^2))'=12t^-3e^(-6/t^2) gives

    integral_0^t f_0^5 L_0 f_0/a_0^4
            =(1/3)t^-3 e^(-6/t^2)(1+O(t^2)),
    tau_0=lambda t^-3 e^(-1/t^2)(1+O(t^2)),
    lambda L_0 f_0/tau_0=4t^-3(1+O(t^2)).            (7.5)

The last quotient is unbounded despite all smooth extension and flatness
properties in (7.3). The integration-by-parts remainder is O(t^2)
relative to its boundary term because the differentiated prefactor has
two fewer singular powers after one more use of the exponential
derivative. No numerical computation is needed.

More generally division by a fixed flat function is not a map from the
Fréchet ideal of flat C-infinity germs to bounded continuous functions:
for tau=exp(-1/t^2), the flat germ exp(-1/(2t^2)) already has an unbounded
quotient. All ordinary finite C^r seminorms of these functions on a
compact interval are finite, while the quotient has infinite supremum.
A weighted domain requiring sup|F/tau|<infinity would be an additional
hypothesis. Neither accepted finite boundary order nor smoothness pays it.

This failure is deliberately narrower than the physical question.
The complex phase determinant in (3.6) can cancel an unbounded forcing
parallel to z_n; the real example (7.3) does exactly that. It refutes
the blanket flat/tau estimate, not an actual same-field angular estimate
or general endpoint uniqueness. The materially different finite-rank
method in Sections 4--5 uses the ORIGINAL two-phase space and complete
lower-state cancellation, and does not require the failed estimate.

The same failed bound can be embedded in the EXACT first two finite
tube rows, not only the defined nearest-neighbor hierarchy. This is an
auxiliary finite-jet operator check, still not a physical obstacle pair
or an outgoing-field construction. Set

    x=y=a=e=c=g=0,
    b=delta_0/2-1, f=delta_0/2+1,
    d_1-d_2=-(14/15)tau_0^2,
    z_2=f_0, z_4=a_0.                               (7.6)

Use tau=tau_0 in the exact operator. A straight curve can have a rotating
normal frame, so x=y=0 does not assert tau=0 in this check. In (6.1)--(6.6)
one now has J_2=2f_0, all S modes and Z_1,Z_2 zero, and

    F_4=12(d_1-d_2)f_0+(4/5)(f_0''+k^2f_0)
                                      +(56/5)tau_0^2 f_0
       =(4/5)L_0 f_0.                              (7.7)

Thus the FULL geometric first successor is exactly
(24/5)T_4^0 a_0=-(4/5)L_0 f_0, as required by (7.3).
The degree-three and degree-five sections are zero, the entire fourth
section is (6.2), and the sixth section is obtained from (2.2)--(2.6)
with its arbitrary H_6 harmonic retained. Its compatibility has just
been checked, so all finite PDE/wall rows through that section hold.
On t<0 the first nonzero section is a_0 H_4, with regular zero-arc
C=1,D=B=0,V=k^2 and L_4 a_0=0. Nevertheless F_4/(K_4tau_0) is the
unbounded quotient in (7.5). Smoothness and finite nonzero upper jets
therefore do not repair the estimate even at this exact finite tube
interface. The entire infinite actual tower and the complete original
scattering source are NOT supplied by (7.6); no conclusion about their
possible additional restrictions is drawn from this finite diagnostic.

## 8. A second own-fluid continuation test: the quotient and its exact cost

This test uses the full physical PDE instead of dividing a transport row.
At a point where the leading normal degree is TWO and its complex
amplitude A has Im(conjugate(A)A')!=0, choose a constant real phase so
its real amplitude is nonzero. In local fluid defining coordinates
y_1,y_2 for the two walls, the common actual real field u and imaginary
field v factor on each of their actual fluid sides as

    u=y_1 y_2 b_u, v=y_1 y_2 b_v, b_u!=0.            (8.1)

This is a legitimate smooth division on the union of the own fluids.
For example, on y_1>=0 first divide the zero trace on y_1=0 by y_1 using
the one-sided integral formula. For y_1>0, the second wall is in that
actual fluid and the quotient vanishes on y_2=0; its continuous boundary
limit has the same property. Divide by y_2 there by the ordinary integral
formula. The nonzero degree-two cross coefficient makes b_u a smooth
unit. Repeat in the other own fluid. The two quotients agree where the
fields agree in the exposed common quadrant, and their full edge jets
agree. No PDE or equality in material is assumed.

Thus R=b_v/b_u is smooth on those own-fluid neighborhoods, including
their boundary limits, and v=uR. The two actual Helmholtz equations give

    2 grad u dot grad R+u Delta R=0.                 (8.2)

On each wall off the edge, its nonzero real conormal source gives
partial_(nu_i)R=0; smoothness extends this to the edge. Therefore grad R
is R'T at the edge. Differentiate the first wall's Neumann relation in
the tangent direction nu_2, and the second one's in nu_1. Symmetry of
the second fundamental forms, and of the common Hessian of R, gives

    Hess R(nu_2,nu_1)=tau R',
    Hess R(nu_1,nu_2)=-tau R',
    2tau R'=0.                                      (8.3)

For example T dot partial_(nu_2)nu_1=nu_2 dot partial_T nu_1=-tau,
whereas T dot partial_(nu_1)nu_2=+tau, with the frame in Section 1.
At the edge R'=Im(conjugate(A)A')/(Re A)^2. It is nonzero and remains
so nearby. Equation (8.3) forces tau=0 on a whole neighborhood of that
point, so it cannot be a genuine zero-arc endpoint. This supplies an
independent actual own-fluid check of the n=2 part of Sections 4--5,
without C regularity and without any divided flat forcing.

For higher origins this argument has a concrete unpaid division. At
n=4 the leading real polynomial is a nonzero multiple of
H_4=4XY(X^2-Y^2), so there is an additional real nodal sheet inside the
common quadrant. The imaginary field is not known to vanish on that
sheet. The full zero-arc sixth section includes the arbitrary Z H_6;
at theta=pi/4, H_4=0 and H_6=-1. The determinant Im(conjugate(A)Z)
is retained in the actual source currents and is not set to zero by
the complete first successor. Divisibility of v by u across that extra
nodal sheet is therefore not supplied by the two original walls.
The step (8.1) with b_u a unit fails at that higher multiplicity.

This is a precise limitation of the quotient continuation method, not
a claim that an original pair realizing such a pole exists. The rank
method reaches n=4 despite that division problem. For n>=6, neither
this quotient method nor the finite lower-state rank condition yet
excludes two independent flat lower states feeding the two nonflat
endpoint data. An additional restriction on the ORIGINAL source or a
stronger complete-state estimate remains necessary for that class.

## 9. Exact norm cost of the remaining actual-source transfer

This section quantifies the missing estimate without asserting it.
Suppose the same-origin rank-two branch at n>=6 survives all the preceding
tests. Let E_0 be the invertible real matrix whose two columns are
(Re z_n(0),(Re z_n)'(0)) and (Im z_n(0),(Im z_n)'(0)). For either original
wall let J_i(t) be the (n/2-1)-by-2 real matrix with rows
(Re a_(i,j-1)(t),Im a_(i,j-1)(t)), j=2,4,...,n-2. These are finite
conormal-source jets with factorials included. On any component where
the rank-two condition has been proved, J_i(t) is injective.

Give R^2 and R^(n/2-1) their ordinary Euclidean norms, with the fixed
arclength and graph coordinates already specified. On the ACTUAL
two-dimensional source image range J_i(t), there is a unique endpoint
transfer map

    mathcal T_i(t):range J_i(t) -> R^2,
    mathcal T_i(t)[J_i(t)v]=E_0v, v in R^2.           (9.1)

This map is specific to the original field's two real phases, not an
operator asserted on arbitrary boundary data. Since all entries of
J_i are flat at 0, for every integer M>=0 there is a finite C_M with
||J_i(t)||<=C_M t^M near 0. The positive number sigma_min(E_0) then gives

    ||mathcal T_i(t)|| >= sigma_min(E_0)/||J_i(t)||
                                      >= c_M t^-M. (9.2)

The first inequality follows by evaluating the operator on J_i(t)v for
any unit v and using |E_0v|>=sigma_min(E_0), |J_i(t)v|<=||J_i(t)||.
Thus any surviving rank-two transfer is necessarily worse than every
fixed power in these finite-jet norms, along the relevant components.
Finite boundary order of the FULL field certifies finite origins; the
regular scalar row and the assumed two-dimensional leading image give
the nondegenerate E_0. Neither supplies a contradictory upper bound for
(9.1). The actual lower source alone tends to zero faster than every
power while the higher phase data remain nonflat.

A same-field upper bound ||mathcal T_i(t)||<=C t^-M0 for one finite M0,
if obtained from a genuinely additional complete own-fluid/source
argument, would exclude this branch by (9.2). Such a bound is not proved
here, not assumed, and is not a mandatory universal route to closure.
The exact-source restriction (4.1)/(3.9) is already valid at its stated
scope; a different direct original-source contradiction could replace
this possible quantitative arrow.

## 10. Status and precise remaining question

The first complete endpoint formula is (2.1)--(3.6), and the proposed
actual consumer is (4.1)--(5). The entire first nontrivial source is printed in
Section 6. Section 7 tests and refutes the blanket flat-forcing estimate
at its exact auxiliary scope. Section 8 tests an independent complete
own-fluid quotient method, including its source/nodal-sheet cost.

Accepted mathematical inputs: e134fee5ad2d6fa8 (actual common jets and
undivided leading row), 352e15c5acb74e86 (entire finite tower and flat
tau=>flat delta), 2c98210dc59fde04 (every actual phase has finite boundary
order and the fixed unit-plane phase space has real dimension two).
No external theorem or unaccepted finding is used as a fact. The
zero-arc second-order collection and endpoint argument are internal
steps of this whole proof. The concrete source and hypothesis audit is
Appendix A below and SOURCE_READINGS.md in this same round05 packet.
The complete original round02 bytes are preserved in source_snapshot/
ENDPOINT_STATEMENT.md and source_snapshot/ENDPOINT_TRANSFER.md. The
separate independent advice is copied in audit_snapshot/; it supplies
no mathematical premise. No computation was used in these derivations.

## Appendix A. Concrete dependency and elementary-input audit

This appendix adds no conclusion to the round02 theorem. It records the
exact accepted inputs and proves the elementary finite-dimensional steps
used in Sections 1--9. It is part of the submitted proof, not an external
carrying appendix. Paths here are relative to this round05 packet.

### A.1. Accepted inputs, conventions, and hypothesis checks

The declared predecessors are exactly e134fee5ad2d6fa8,
2c98210dc59fde04, and 352e15c5acb74e86. Their current native with-proof
responses are native/GET_<fact_id>.json; their complete decoded statements
and proofs and actual graph bytes are source_snapshot/<fact_id>_STATEMENT.md,
source_snapshot/<fact_id>_PROOF.md, and source_snapshot/<fact_id>_GRAPH.md.
These concrete copies are provenance evidence. The named accepted fact IDs,
with the exact applications below, are the mathematical dependencies.

Fact e134fee5ad2d6fa8 supplies equality of the full one-sided jets on the
exposed orthogonal curve, the least positive even origin on every open
arc, its undivided leading equation, and part (D): zero twist on an arc
forces zero cubic mismatch there. Its proof Section 1 supplies the actual
common-quadrant interpretation and Section 4 the zero-arc application.
Its coordinates (u,v) are (Y,X) here. Its twist is -tau and its cubic
mismatch is 6(b+f)=6delta: its first graph is u=f_1(t,v) and its second
is v=-f_2(t,u). For even n, Im(u+iv)^n=-(-1)^(n/2)H_n. Thus its
2tau_old a'+tau_old' a=(n+1)delta_old a/3 becomes exactly
tau A'+[tau'/2+(n+1)delta]A=0 in this proof. In particular its
zero-arc mismatch conclusion is delta=0 here, without a sign ambiguity.
The gauge h^(1/2) has constant normal term one and preserves the first
nonzero section. No whole-loop divided inverse from that fact is used.

Fact 2c98210dc59fde04 part 1 states that every nonzero constant real
phase projection of the prescribed actual field has a nonzero finite
full boundary derivative at every wall point, and the tangential
derivatives of its actual conormal span C over R. Its proof Sections 1--3
establish these assertions on the complete connected own fluid, using
the fixed plane to make its two real phases independent. Its part 4 and
proof Sections 7--8 supply the exposed common jets and full real forced
transport interpretation. We use finite full boundary order only for a
whole actual real phase: to obtain a finite origin and to retain the
later phase after a constant leading-phase cancellation. It is not a
finite-order claim for an individual lower coefficient. The norm
conclusion in Section 9 uses no upper estimate from that predecessor.

Fact 352e15c5acb74e86 uses exactly this frame, gauge, and factorial
convention. Its proof Section 2 gives the exact smooth gauged operator;
Sections 3--4 give the complete undivided raw row and both wall loads,
including the arbitrary next harmonic and its entire odd response;
Section 6 gives the all-degree undivided recurrence and its flatness
induction. Its statement part 2 gives flat tau implies flat delta.
The raw operator and polynomial identities in those proof sections
have smooth coefficients and divide only by the printed nonzero
integers. Therefore they apply at this flat endpoint as identities
of actual finite jets. Its finite-order indicial classification and
residue divisions are not used at this endpoint. Sections 1.1 and 6
of the present proof evaluate the required raw row explicitly, and
Section 2 fixes its top-harmonic representative and all lower loads.

Every physical hypothesis of these three inputs holds here: the same
fixed positive k and coefficient-one plane, both original nonempty
bounded obstacles, complete smooth one-sided walls, connected own
exteriors, their actual outgoing sound-soft fields with zero whole-wall
trace, equality of complete complex FF4 data, and the exposed smooth
closed orthogonal intersection. The additional material and boundary
connectedness assumed here also matches 352e15c5acb74e86. All equalities
of two fields used in Section 8 lie in the common exposed quadrant;
each PDE elsewhere is imposed only in its own fluid. This is exactly
the predecessor scope, with no extension into material or hidden fluid.

Accepted fact 13151e527ea18cb0 was retrieved for overlap checking. It
contains the zero-arc row, flat-point indicial and whole-loop conclusions,
but not the endpoint finite lower-state rank theorem proved here. It is
not a declared predecessor: the needed row is reconstructed in Section
1.1 from the declared raw-row input. The round04 manuscript and the
independent audit are not mathematical inputs. The appendix of published
PDE references already contained in e134fee5ad2d6fa8 remains part of that
accepted predecessor; no new external published theorem is invoked in
this submission. The structured external_refs list is consequently empty.

### A.2. Finite polynomial decomposition and compatibility

For degree r, use complex variables z=X+iY and zbar=X-iY only as linear
coordinates on the polynomial space. The monomials z^p zbar^(r-p),
0<=p<=r, form a basis. Factoring (zzbar)^min(p,r-p)=R2^min(p,r-p)
shows that each homogeneous polynomial is a unique sum of radial powers
times H_l,C_l, with l=r,r-2,...,0 or 1 and H_0 omitted. Uniqueness also
follows by the distinct Fourier frequencies after restriction to the
unit circle. Differentiation gives the Laplacian multiplier in (2.3),
whose denominator is positive because q>=0,l>=0. This proves existence
and uniqueness of the chosen finite inverse with no top harmonic.
The two ray values of C_r,H_r are (1,0) and
(cos(rpi/2),sin(rpi/2)); for odd r the second sine is 1 or -1,
and for positive even r it is zero. This is exactly the distinction
used in (2.5)--(2.7). Binomial substitution and angular integration
by parts prove those formulas without an additional theorem.

### A.3. The precise ODE facts, with a direct proof

For a finite real matrix B(t) continuous on a compact interval containing
t_*, there is a unique matrix Phi solving Phi'=B Phi, Phi(t_*)=Id, and
it is invertible at every point. To prove existence, iterate
Phi=Id+integral_(t_*)^t B(u)Phi(u)du. The r-th iterated integral has norm
at most (M|t-t_*|)^r/r!, where M is a bound for ||B||; its series and
the differentiated series converge uniformly. This proves the equation.
For uniqueness, if a solution difference has zero initial value, its
integral equation, iterated r times, bounds it by its compact supremum
times (M|t-t_*|)^r/r!, which tends to zero. Solve Psi'=-Psi B with
Psi(t_*)=Id by the same series; then (Psi Phi)'=0, so Psi Phi=Id.
Square finite matrices with a left inverse are invertible. Reality
follows from real coefficients and real initial data. Smooth B makes
Phi smooth by differentiating its equation. Applying this on overlapping
compact subintervals gives the claimed result on any connected open J;
no uniform endpoint bound is required.

In Section 3, B_N is smooth on each J because tau is nonzero there,
the geometric coefficients are smooth, and the finite derivative
elimination only differentiates and divides by tau within J. The above
proof applies separately to every finite N. The lower block is closed,
so its fixed real kernel vector propagates as a constant phase vector.
For the homogeneous scalar row T_j g=0 on J, direct differentiation
shows g(t)=g(t_*)exp(integral_(t_*)^t alpha_j). This formula includes
zero initial data and proves all nonvanishing assertions before logs
are taken in Section 4. It implies the integer-power identity (4.2)
by logarithmic differentiation and a constant nonzero real sign.

For Section 1, C(0)!=0 and continuity give a compact one-sided interval
ending at 0 with C nowhere zero. Divide (1.1) only by this C and write
its real companion system for (A,A'). Its coefficients extend smoothly
to 0, so the same series argument applies up to the endpoint. If two
real solutions have dependent endpoint data, a nontrivial constant real
combination has data (0,0) and hence vanishes throughout that regular
connected interval by uniqueness. Conversely, independent solutions
have independent endpoint data. Differentiating their Wronskian gives
(1.2); its integrating factor stays finite and nonzero up to 0. These
observations prove precisely the endpoint use of regular second-order
uniqueness. They make no assertion about a singular C endpoint.

### A.4. Smooth division, flatness, and the finite norm estimate

The smooth division used in Section 8 is the integral identity
u(y_1,y_2,t)=y_1 integral_0^1 partial_1 u(s y_1,y_2,t)ds when
u(0,y_2,t)=0. The segment stays in the first own-fluid coordinate
half-box. For y_1>0, equality in E makes the resulting quotient vanish
at y_2=0; continuity gives the same vanishing at y_1=0. Apply the
identical integral formula in y_2 with y_1 fixed. Each segment remains
in that same own-fluid half-box. Repeating in the other own fluid
gives matching full edge jets because the coefficients agree on the
open common quadrant. A nonzero degree-two cross coefficient makes
b_u nonzero after shrinking by continuity, so division by b_u is
legitimate there. Differentiation of the two actual PDEs gives (8.2),
and differentiating the wall relations gives (8.3); the symmetry used
is equality of second derivatives of these smooth local functions
and of the Hessian of a smooth wall defining function. These steps
require no PDE extension through the missing material quadrant.

A scalar coefficient smooth through 0 and zero on a negative interval
has all derivatives zero at 0. For each integer M>=1, Taylor's integral
formula bounds its absolute value for small positive t by
t^M sup_(0<=u<=epsilon)|f^(M)(u)|/M!. The bound for M=0 is continuity.
Finite derivatives, products with smooth geometric coefficients, and
finite sums preserve flatness. This pays flatness in the undivided
reconstruction and the uniform finite-matrix estimate in Section 9,
even over infinitely many components. If a smooth real g has least
nonzero Taylor term c t^r, c!=0, then g^p has least term c^p t^(rp)
for every positive integer p; hence a flat positive integer power
forces g flat. This is the precise endpoint inference in Section 4.
Finally, E_0 is invertible, so the minimum of |E_0v| over the compact
unit circle is a positive number. Injectivity of J_i(t) defines the
map (9.1) unambiguously, and its operator norm on that actual image
satisfies exactly (9.2). These are finite-dimensional facts, and yield
no physical upper bound on that map.

## intuition
Close every finite lower-state row into a real triangular system on each nonzero twist component, then cancel an entire rank-one lower phase by one constant real vector. Compare the two resulting leading homogeneous amplitudes by an integer-power identity; endpoint flatness or two endpoint zeros contradict independent regular zero-arc data. Convert the resulting rank necessity to both original conormal sources through the complete triangular finite-jet map.

exec
/bin/bash -lc "rg -n '\"(N|X|CB|SC|FF4|H_m|C_m)\"|normal section|harmonic-free' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof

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
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/d7d67e80115d22f9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: d7d67e80115d22f9
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual phase rank transfer at a genuine zero-twist endpoint

Author stage11r2b. Stage 20261014T075449Z, round05. PHAROS.
Whole native-review payload based on the complete frozen round02 object.
NECESSARY_CONSTRAINT / SCOPED_PHASE_RESTRICTION. Proof: PROOF.md.
Acceptance is determined only by the native terminal receipt and fact graph.
This endpoint statement is separate from accepted zero-arc fact 13151e527ea18cb0.

Fix arbitrary k>0 and d in S^2 and retain p(x)=exp(ik d dot x), with
coefficient one. For i=1,2 let D_i be nonempty bounded open obstacles
with path-connected materials, complete compact connected embedded
one-sided smooth walls Gamma_i, and connected own exteriors
G_i=R^3 minus closure(D_i). Their actual sound-soft fields U_i=p+s_i
are locally H^1 up to their walls, solve (Delta+k^2)U_i=0 throughout G_i,
vanish on the whole Gamma_i, and have outgoing scattered fields s_i.
Use the complete complex FF4 convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Suppose F_1=F_2. Let E be the unbounded component of G_1 intersect G_2.
Assume the original walls meet orthogonally along a smooth embedded
closed curve gamma contained in Gamma_1 intersect Gamma_2 intersect
boundary(E). Orient its arclength t by T=nu_1 cross nu_2, with nu_i the
normal from material into its own fluid. Put e_1=nu_2,e_2=nu_1 and

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

At a chosen point t=0 use the actual tube
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). Write the walls as

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+O(r^4),
    f_2=e r^2+f r^3+O(r^4),
    delta=b+f, C=-2ae-b-ax+ey+xy/2.

The coefficients include their Taylor factorials; every higher actual
wall coefficient is retained in the proof. Assume tau=0 on I=(-eta,0)
and tau!=0 at points arbitrarily close to 0 on the positive side. Thus
0 is a genuine endpoint. The positive side may have a single adjacent
nonzero interval, infinitely many components, isolated zeros or
accumulating zero sets. Assume C(0)!=0 and shrink I so C is nonzero
there. No assumption is made on C away from this neighborhood.

The actual common exposed jets are named in the positive real gauge
W=(1-xX-yY)^(1/2)U. Write W_j for its degree-j homogeneous normal
section. For positive even j let z_j be the coefficient of
H_j=Im(X+iY)^j in the TOP harmonic part of W_j. This is a fixed finite
linear functional of the actual normal jet; it is defined smoothly
across all twist zeros. Let n be the least degree nonzero as a complex
section on I. Then n is positive even, W_j=0 for j<n on I, and
W_n=A H_n with A=z_n. Lower sections may be nonzero on the positive
side despite being flat at 0.

**Proposed endpoint restriction.** If Re A and Im A are independent real
functions on I, then w(0)=Im(conjugate(A(0))A'(0)) is nonzero. There is
a neighborhood of 0 with the following property. For any connected
component J of {tau!=0} on the positive side which either has 0 as
its endpoint or has BOTH endpoints in that neighborhood, and every
t_* in J, the finite actual matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2)

has real rank TWO. Its rank is independent of the interior point t_*.

Equivalently, take either original conormal source q_i=partial_(nu_i)U_i
in its graph coordinate r and write

    a_(i,ell)(t)=partial_r^ell q_i(t,0)/ell!.

Then the finite matrix with rows
(Re a_(i,j-1)(t_*),Im a_(i,j-1)(t_*)), j=2,4,...,n-2, has rank two.
All lower forced responses are included in the equivalence; the change
from z_j to these source coefficients is a real lower triangular matrix
with nonzero diagonal, reconstructed from the entire PDE and both wall
substitutions. This is a necessary condition on the actual source, not
an extra physical observation or a source prescription.

Consequently n=2 or n=4 cannot have two independent leading real phases
at such a genuine endpoint. For those two origins, A has one constant
complex phase on the connected regular-C zero arc. The other actual
real phase has a finite later normal origin after that constant phase
is eliminated; it has NOT been excluded. Thus this conclusion is a
scoped phase restriction, not a pair-uniqueness theorem.

For n=6 the required source condition is explicitly

    Delta_i(t)=Im(conjugate(a_(i,1)(t))a_(i,3)(t)) != 0

on every component under consideration. With all the original source
terms retained, these determinants satisfy

    Delta_2=-Delta_1,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i.

They are nevertheless flat at 0. Their nonzero values away from 0 do
not contradict finite boundary order of the higher whole field.

The complete finite transport is specified in PROOF.md
Sections 2--3. Its undivided rows are

    K_j{tau z_j'+[tau'/2+(j+1)delta]z_j}+F_j=0,
    K_j=j(j+2)/(j+1),

where F_j is evaluated by the full polynomial source and both exact
binomial wall substitutions, with every lower coordinate and forced
section retained. On each nonzero component this gives a real triangular
finite system for the two actual phase columns. Its homogeneous part
has diagonal -tau'/(2tau)-(j+1)delta/tau; all off-diagonal coefficients
are explicitly generated by that finite procedure. Endpoint limits are
taken only after adding the complete forced and homogeneous responses.
The entire first nontrivial F_4 is printed in proof Section 6.

For any surviving same-origin rank-two branch at n>=6, a further precise
norm consequence holds. Let J_i(t) be the lower source matrix just
defined and let E_0 have columns (Re z_n(0),(Re z_n)'(0)) and
(Im z_n(0),(Im z_n)'(0)). On the actual two-dimensional source image,
define T_i(t)[J_i(t)v]=E_0v for v in R^2. With the ordinary Euclidean
norms on these fixed finite-jet spaces, for every integer M>=0 one has

    ||T_i(t)|| >= c_M t^-M

on the relevant components sufficiently close to 0, for some c_M>0.
This follows from flatness of all lower source entries and invertibility
of E_0. It is a necessary growth cost, not a physical upper bound.

The proof also supplies an independent full own-fluid quotient argument
for the degree-two case. It factors both physical real phases by the
two actual wall defining functions, retains their conormal sources,
and derives 2tau R'=0 from the actual Helmholtz equations and symmetry
of the mixed Hessian. At higher multiplicity extra real nodal sheets
prevent the required quotient from being a smooth unit; their source
response is not discarded.

The blanket assertion that flat lower forcing divided by flat tau is
bounded is false at the auxiliary finite-operator level. Proof Section 7
gives an exact smooth construction satisfying the full first two tube
rows with C=1 on the zero arc and C(0)=1 (hence C nonzero near 0)
and a nonflat upper section, but F_4/tau unbounded.
It is neither a physical counterpair nor a realization of the infinite
tower or of the original scattering source.

Only accepted e134fee5ad2d6fa8, 352e15c5acb74e86 and 2c98210dc59fde04
are proposed mathematical predecessors. The regular second-order
zero-arc row is reconstructed internally from the accepted full raw row;
round01 is not adopted as a fact. No division by a possibly vanishing
physical amplitude, analytic wall, equality in hidden fluid, material
PDE extension, nonresonance, convexity, or changed incident field occurs.
The C(0)=0 class, two independent flat lower states at n>=6, later
distinct physical origins, and general N/X/CB/SC remain unresolved.

## proof

exec
/bin/bash -lc "rg -n '"'^#|''^##|Do not cite|do not cite|withdrawn|Liu'"' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
1:# CURRENT independent ten-hour activation20261014T075449Z
8:# CURRENT Stage11 sole twelve-hour authorization —2026-10-13
17:# CURRENT Stage08 override and control — 2026-10-13 05:09UTC
26:# CURRENT Stage08 direct human quota continuation
28:# HUMAN OVERRIDE: original30minute deadline CANCELLED
40:# Stage07 19:08 method adjustment
48:# CURRENT STAGE07 — explicit hard-task authorization
57:## Historical guidance preserved below
59:# Current explicitly authorized STAGE06 — 20261012T143736Z
73:# Current explicitly authorized STAGE05 — 20261012T061036Z
77:## Stage05 initial actual control06:45UTC
80:## Stage05 content decision, actual07:42UTC
83:## Current final mathematical decision — 08:04UTC
99:# Current human-authorized STAGE04 — 20261011T164627Z
101:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
155:## Current19:18UTC control update (supersedes earlier live statuses above)
163:# Historical stage03 guidance (preserved verbatim below)
165:# Current authorized foundations continuation — 20261011T061631Z
171:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
185:## Actual interruption state
188:## Account choice resolved — same-stage recovery
191:## Source correction received in resumed main, 2026-10-11
194:## Response-commutator caution, 2026-10-11T06:53Z
197:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
201:## Operator status steering07:32UTC
204:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
209:## Stage04 live19:43 allocation

codex
The cited endpoint fact applies on the fixed interval where \(C\) stays nonzero, supporting \(n\ge6\) and \(w_0\ne0\). I’m now checking the finite row construction, including the cosine correction and its derivative terms.
exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/13151e527ea18cb0.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 13151e527ea18cb0
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Zero-twist arcs: complete successor, actual currents, and a two-phase indicial exclusion

Author: stage11r2b. Project cb-uniqueness-20261010t153933z.
Stage 20261014T075449Z, author round02 frozen candidate. Execution backend PHAROS.
Status **AUTHOR_UNVERIFIED**. No fact_submit is authorized in this round;
none has been made. This manuscript is a single proof candidate, not a
new accepted fact. General N/X/CB/SC remain independently OPEN.

## 1. Complete physical statement and notation

Fix arbitrary k>0 and d in S^2 before choosing the obstacles, and retain
only p(z)=exp(ik d dot z), with coefficient exactly one. For j=1,2 let D_j
be nonempty bounded open subsets of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundaries
Gamma_j and connected own exteriors G_j=R^3 minus closure(D_j).
Let U_j=p+s_j be their actual sound-soft fields, locally H^1 to their
walls, satisfying (Delta+k^2)U_j=0 in the WHOLE G_j, U_j=0 on the WHOLE
Gamma_j, with outgoing s_j. Set

    s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed orthogonal curve gamma. Take its arclength s, oriented by
T=gamma'=nu_1 cross nu_2, where nu_j points out of the corresponding
material and into its own fluid. Write e_1=nu_2, e_2=nu_1 and

    T'=x e_1+y e_2,
    e_1'=-xT+tau e_2,       e_2'=-yT-tau e_1.

The real smooth functions x,y are curvature components. In the actual tube

    Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s),

write the original wall graphs, with their Taylor factorials included, as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

Here d_1,d_2 are graph coefficients, distinct from the obstacles D_j.
All graph coefficients are real smooth functions of s. All higher wall
coefficients remain the actual ones. A prime means d/ds.

Choose a nonempty connected open arc I of gamma on which tau is
IDENTICALLY zero. No extension of this condition outside I is assumed.
Under F_1=F_2, fact e134fee5ad2d6fa8 forces

    delta=b+f=0 on I, hence f=-b.                         (1.1)

All formulas below concern this actual zero-twist arc and use (1.1).
Define the four real geometric coefficients

    K=x^2+y^2,
    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+x a'-y e',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                           +(x y''+y x'')/8+5x'y'/24.     (1.2)

The letters C,D,B,V in (1.2) are scalar functions, not a curve, obstacle,
or physical field space. For every positive even integer n define

    L_n A =
      C A''+[C'+(n+2)D]A'
       +[(n+1)(n+3)B+(n+1)D'/2+V]A.                     (1.3)

No coefficient in (1.2) divides by tau, C, D, or a field amplitude.

Here are the candidate conclusions.

(a) Suppose a real or complex actual phase combination u has all transverse
Taylor sections below n identically zero on an open subarc and has
nonzero section W_n=A(s)H_n there, in the real positive gauge

    h=1-xX-yY, W=h^(1/2)u, H_r=Im(X+iY)^r,
    C_r=Re(X+iY)^r, H_0=0, C_0=1.

Then n is positive even and its FIRST COMPLETE degree n+4 compatibility
is exactly L_n A=0. Its unscaled angular residual is

    n(n+4)/[(n+1)(n+3)] L_n A.                          (1.4)

The arbitrary harmonic amplitude Z(s)H_(n+2) at the next even degree
contributes zero to this row ONLY after including its whole degree n+3
wall response. The arbitrary degree n+4 harmonic also remains free in
this row. Neither function is set to zero in the actual tower.

(b) For the original-source assertions in this part, apply (a) to the
ORIGINAL COMPLEX common jet of U_1,U_2, and take its actual amplitudes
A and Z. Put w=Im(conjugate(A)A'). The undivided current law is

    (Cw)'+(n+2)D w=0.                                  (1.5)

On a connected subarc J where C is nowhere zero,

    C(s)w(s) exp((n+2) integral_(s_*)^s D/C)=constant.    (1.6)

This allows w to be nonzero. It is a restriction on the spatial phase
of the actual leading source, not a claim of constant phase.

Let q_j=partial_(nu_j)U_j on each original wall. In the two graph
coordinates r used above, the leading longitudinal current is

    Im(conjugate(q_j)partial_s q_j)
       =n^2 w r^(2n-2)+O(r^(2n-1)),                   (1.7)

for both j. More precisely, writing P=-(A''+(k^2+K/4)A)/[4(n+1)],
the leading potentially nonzero transverse current coefficients are

    Im(conjugate(q_1)partial_r q_1)
       =[2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)),
    Im(conjugate(q_2)partial_r q_2)
       =[-2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)).                          (1.8)

In particular Z disappears from (1.3), but does NOT disappear from the
actual conormal phase currents. No unknown current is discarded.

(c) On any J where C is nowhere zero, the two actual real phases have
the following exhaustive leading alternatives. Either their leading
coefficient image has real dimension two at one common n, in which case
w is nowhere zero for the complex leading A; or one constant phase
rotation gives distinct finite even section origins n<m, with real
nonzero leading sections A_n H_n and A_m H_m, respectively.
The functions A_n,A_m may have zeros; nonzero means nonzero as sections.

For the latter alternative put Q=A_n A_m and
W_nm=A_n A_m'-A_m A_n'. The FULL mixed-current relation is

    (C W_nm)' + (n+m+4)D W_nm/2
      =-(m-n)/2 [(D Q)'+2(n+m+4)B Q].                  (1.9)

The forcing on the right is retained. On a wall, replace A_n,A_m by
their corresponding constant real conormal multipliers; the same
relation holds for the resulting product and determinant.

If instead C=0 identically and D is nowhere zero on J, every first
coefficient has a one-dimensional real solution space and the actual
phases have two distinct origins after constant phase elimination.
Setting E_0=V-B-D'/2, their determinant has the more explicit form

    W_nm=(m-n)/D [E_0/((n+2)(m+2))-B]Q.                (1.10)

No assumption of common orders, common nonvanishing amplitudes, or an
order that stays constant across singular points is made.

(d) Here is an explicit original-pair exclusion. Suppose a subarc J of I
has C=D=0 identically, and at some s_0 in J there is a sign epsilon in
{1,-1} such that

    epsilon B(s_0)>=0,
    epsilon[15B(s_0)+V(s_0)]>0.                        (1.11)

Then F_1 cannot equal F_2. This is an actual condition on the unchanged
geometry and the originally fixed k. No geometric modification or
realization of prescribed coefficients is used.

More generally, the following FINITE POINT conditions suffice; C and D
need not vanish identically on a neighborhood. At a point s_0 in I assume

    C(s_0)=C'(s_0)=D(s_0)=0,
    c_*=C''(s_0)/2, d_*=D'(s_0),
    b_*=B(s_0), v_*=V(s_0).                           (1.12)

For positive even n and nonnegative integer m set

    I_n(m)=c_* m(m+1)+(n+2)d_* m
            +(n+1)(n+3)b_*+(n+1)d_*/2+v_*,
    R_*={(n,m): n>=2 even, m>=0 integer, I_n(m)=0}.    (1.13)

Equality F_1=F_2 necessarily implies that R_* contains at least TWO
DISTINCT pairs. The index n is the first normal degree with a nonflat
tangential coefficient at s_0; it need not be the first nonzero section
germ. The two phases can share n and have different m. Neither lower
flat section germs nor their forced successors are deleted.

Here is a finite geometric sufficient condition for exclusion. Put
e_*=15b_*+3d_*/2+v_*. Suppose one sign epsilon satisfies

    epsilon c_*>=0, epsilon d_*>=0, epsilon b_*>=0,
    epsilon e_*>=0,                                  (1.14)

and either epsilon e_*>0, or all of

    e_*=0,
    epsilon(2c_*+4d_*)>0,
    epsilon(20b_*+d_*)>0.                             (1.15)

Then R_* has at most one pair, so F_1 cannot equal F_2.
Condition (1.11) is included by c_*=d_*=0 and epsilon e_*>0.

There is also a useful straight-arc specialization not requiring
epsilon d_*>=0. If x=y=0 on I and C(s_0)=C'(s_0)=0, then
d_*=-2c_*, v_*=0. The sufficient test

    epsilon c_*>=0, epsilon(b_*-c_*)>0                (1.16)

also excludes equality for every actual positive even origin.

At such a straight-arc point with c_*!=0, equality also necessarily
requires b_*/c_* to be a rational number at most one whose reduced
numerator and denominator are both odd (the numerator may be negative).
This arithmetic concerns a double zero of C inside the zero-twist
class, not a finite-order zero of tau.

For the general coefficients in (1.12), equality forces c_*,d_*,b_*
to be linearly dependent over Q. Indeed the two distinct indicial
equations eliminate v_* and leave a nonzero rational linear relation.
No such rational dependence is assumed for an arbitrary original pair.

Finally, (1.12)--(1.16) and the two-index necessity remain valid if the
zero-arc hypothesis is replaced by tau being FLAT at s_0: every
s-derivative of tau vanishes there. In this extension delta is flat
by accepted 352e15c5acb74e86. Only the indicial assertions and their
exclusions are extended. The exact interval equation (1.3) and its
interval current laws are NOT asserted where tau is nonzero.

(e) The row is not an identity on the zero-twist class: its coefficient
of the independently occurring fifth-wall difference is
(n+1)(n+3)(d_1-d_2)A. Special geometries can make the row identically zero.
Section 10 gives a fully evaluated next independent whole row in a
precise such subclass and states why no universal finite independent
row exists for every smooth zero-arc geometry.

(f) Here is a separate WHOLE-LOOP specialization. Assume, in addition,
that tau=0 on the entire original closed curve, not merely I. All
coefficients in (1.2) are then periodic. If one sign epsilon satisfies

    epsilon C>0 everywhere on the loop,
    epsilon B<=0 everywhere,
    epsilon H<=0 everywhere, H=15B+V-D'/2,
    at least one of B,H,D' is not identically zero,   (1.17)

then F_1 cannot equal F_2. This additional conclusion is not used to
extend an arbitrary zero arc around the whole loop. Under the three
sign conditions, the exact remaining first-row borderline is
B=H=D'=0 identically. Then V=0, D is constant and every positive
even n has a one-dimensional real periodic constant kernel for L_n.
No exclusion of that borderline by this first-row test is claimed.

All these conclusions are finite one-sided jet assertions. They assert
neither convergence of an infinite tower nor a Helmholtz extension into
material, equality in hidden fluid, extra observed incidence, removal of
resonant kernels, or general N/X/CB/SC uniqueness.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof

exec
/bin/bash -lc "rg -n '"'^##|''^#|4'"\\.5|B_n|Q_0|R_n|Pi_|cosine|raw|δ|delta' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
10:## statement
11:# Finite-order twist-zero restriction and full first-successor residue exclusion
47:Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
69:    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
71:        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
72:        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
73:        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.
87:       ord_0(delta)=h-1.
89:   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
104:       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.
115:2. If tau is flat at s0, then delta must be flat there as well. This
136:   The successor assertion retains the entire smooth raw forcing and
139:       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.
141:   For h>1, existence of a smooth z ALSO requires that the complete raw
157:simultaneously zero residues, and simultaneously flat tau/delta are not
163:## proof
164:# Complete proof candidate for finite-order twist zeros
179:## 1. Actual jet entrance and a least section germ
223:    T_n A=tau A'+[tau'/2+(n+1)delta]A=0.              (1.1)
230:## 2. Exact gauged tube operator
284:## 3. All lower sections without division by the leading amplitude
305:and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
361:## 4. The complete smooth raw load and every resonant freedom
412:These follow by expanding products into sines and cosines and integrating.
414:which gives the two rho^2 rows from the listed cosine projections.
425:define the complete raw residual by
427:    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)
430:two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
439:raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
442:j(j+2)delta z, with the quadratic-wall products cancelling. Thus
444:    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)
453:## 5. Pointwise rational reduction on a punctured arc
456:proves nonvanishing there. Set ell=A'/A, u=delta/tau, ell0=-tau'/(2tau).
459:    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
461:        +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
463:    Sder=tau Vaux'+2delta Vaux.                       (5.1)
467:    F_n:=Rraw_n[A]/[n(n+4)A]
477:    2tau ell+tau'=-2M delta,
479:    u'=delta'/tau-delta tau'/tau^2.                   (5.3)
481:Substitution in (4.5) gives the following full coefficient identity:
500:Its delta terms are tau times the derivative of
501:(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], plus 2delta times the first
503:3tau(ay+ex)'/2+3delta(ay+ex)+tau(xx'-yy')+delta(x^2-y^2).
508:terms are 2(ag+ec) and (-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
512:    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
528:## 6. The entire tower and the flatness induction
532:outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
584:j(j+2)delta z_j, while the two quadratic-wall products cancel.
599:Suppose now tau has finite order h>=1 and delta has finite order
601:degree m, write tau=t^h b0 and delta=t^l d_l, with b0(0)d_l(0)!=0.
602:The product (j+1)delta z has first nonzero Taylor coefficient
610:in this case. If tau is flat and delta has finite order, both terms
611:containing tau have zero Taylor series and multiplication by delta
623:We have proved the necessary inequality ord_0(delta)>=h-1 whenever
624:ord_0(tau)=h is finite, and proved that delta is flat whenever tau
629:## 7. Legitimate reduction, exact order, and indicial arithmetic
633:give delta=t^(h-1)d0 with d0 smooth, possibly zero at zero for now.
681:this is impossible. Thus ord_0(delta)=h-1 exactly. Moreover (7.2)
694:In this notation (7.2) is precisely mu=delta/tau+lambda/(2t).
701:## 8. Full first successor, excess powers, and the necessary residue
709:    w'=2delta w/tau.                                (8.1)
716:Let A=c_n h_n, c_n!=0. Sections3--4 give the complete smooth raw
719:    T_(n+2)z=f_raw,
720:    f_raw=-Rraw_n[A]/K_(n+2).                        (8.2)
739:    f_raw^(r)(0)=0, 0<=r<h-1.                       (8.4)
743:f_raw/(tau h_(n+2))=t^(-h-beta) f_raw/(b0 g)
748:must vanish. These are retained conditions on the COMPLETE f_raw.
752:most1, tau''/tau at most2, and delta/tau has pole order1.
759:delta/tau^2 term has that order; w Vaux remains Laurent-smooth
792:adds chi H_(n+2), with its entire odd response (4.6). Its raw
794:its change is (chi/h_(n+2))', of zero residue. The added raw source
813:## 9. Two actual origins, including at a multiple zero
845:## 10. Explicit simple-zero specialization and precise boundary of scope
856:mu_old=(delta+(P/2)tau')/tau and M_old=int_0^t mu_old.
885:both residues zero, simultaneous flat tau/delta, nonorthogonal
888:## intuition

exec
/bin/bash -lc "sed -n '230,452p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

Set M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), and define smooth functions

    FH=A''-n^2 tau^2 A,
    FC=-n(2tau A'+tau' A),
    P=-[A''+(V0-n^2 tau^2)A]/(4M),
    Q=n(2tau A'+tau' A)/(4M),
    Bn=n[v+M ae]A.                                    (3.1)

The degree n+1 wall values determine the entire odd harmonic section:

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                (3.2)

Equation (2.4) and the two degree n+2 wall values then give

    W_(n+2)^0=r2(P H_n+Q C_n)+Bn C_(n+2),
    W_(n+2)=W_(n+2)^0+z(s)H_(n+2).                    (3.3)

Indeed the required two ray values are
A[-nb+nM ae] and sigma A[-nf-nM ae], whereas (3.3) gives Q+Bn
and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
(1.1); their difference gives Bn. The unknown z is retained as a
smooth function. No A^-1 or tau^-1 appears in (3.1)--(3.3).

For the degree n+3 particular column define

    Da=(Aa)'-M tau A e,    De=(Ae)'+M tau A a,
    Ua=(Aa)''-M^2 tau^2 Aa-M[2tau(Ae)'+tau' A e],
    Ue=(Ae)''-M^2 tau^2 Ae+M[2tau(Aa)'+tau' A a].       (3.4)

The complete source -L0 W_(n+1)-L1 W_n has the following four angular
coefficients, with radial powers restoring homogeneity as in (3.6):

    SplusC=n(Ua+V0 Aa)+y FH-x FC+xi2 A'+n tau xi1 A
                                           +(K y+eta2)A/4,
    SplusH=n(Ue+V0 Ae)-x FH-y FC-xi1 A'+n tau xi2 A
                                           -(K x+eta1)A/4,
    SminusC=-y FH-x FC-xi2 A'+n tau xi1 A-(K y+eta2)A/4,
    SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(K x+eta1)A/4.  (3.5)

The plus frequencies are n+1 and the minus frequencies are n-1.
For instance XH_n=(H_(n+1)+r2 H_(n-1))/2 and
YH_n=(r2 C_(n-1)-C_(n+1))/2; substituting these and the corresponding
C_n identities in (2.2) gives (3.5), including V0 a and V0 e.
A particular polynomial is

    P3=r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
         +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8M].   (3.6)

Set Ac=(n^2+3n-1)/3 and

    T1=n[(-c+M e b-Ac a^3)A-a P],
    T2w=n[(-g-M a f-Ac e^3)A-e P].                    (3.7)

These are the required ray values for the z=0 column, divided by
1 and sigma respectively. On wall1 the lower shifts are
nA c-n(n-1)(n-2)A a^3/6, -nM A e b+n^2 M A a^3/2, and n a P.
Their negative sum is T1. On wall2, after division by sigma, the
three shifts are nA g-n(n-1)(n-2)A e^3/6,
nM A a f+n^2 M A e^3/2, and n e P. They give T2w.
The entire z=0 odd column is consequently

    W_(n+3)^0=P3+[T1-P3(v1)]C_(n+3)
                          +[P3(v2)/sigma-T2w]H_(n+3). (3.8)

Define the two normal derivatives of this column by

    Z1=SplusH/2-SminusH/(2M)-(n+3)T2w,
    Z2=(n+3)T1-SplusC/2-SminusC/(2M).                  (3.9)

They equal partial_(w1)W_(n+3)^0(v1) and
partial_(w2)W_(n+3)^0(v2)/sigma. Differentiation of (3.6)--(3.8)
gives these factors: the plus radial/harmonic pair contributes a
factor 2(n+2), the minus pair a factor 4, and the sine ray signs are
sigma,-sigma,-sigma for n+1,n-1,n+3. Thus no endpoint term is omitted.

## 4. The complete smooth raw load and every resonant freedom

The degree n+4 lower wall difference, wall1 minus sigma wall2, is

    Sigma=n(d_1-d_2)A
       +n(n^2+5n-2)(a^2b-e^2f)A/2-nM(ec+ag)A
       +n^2 M(n-1)ae(a^2+e^2)A/6+nP(b-f)
       -M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2
       +aZ1-eZ2.                                    (4.1)

Here is an explicit accounting by lower section:

| Section | Contribution to the wall difference |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)(a^2b-e^2f)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M(a^2b-e^2f)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | nP(b-f)-M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2 |
| W_(n+3)^0 | aZ1-eZ2 |

Put r=n+4 and let P_r Q0 be integral_0^(pi/2) sin(r theta)
Q0(s,cos theta,sin theta) dtheta. Define

    VB=Bn''+[V0-(n+2)^2 tau^2]Bn,
    Zop=xUa-yUe+xi1 Da-xi2 De
                           +[(Kx+eta1)a-(Ky+eta2)e]A/4,
    G=xy FH+S A'+(2n+3)tau E0 A+Kxy A/4+T2 A/4
          +5xi1 xi2 A/12
          +(2n+3)(2tau A'+tau' A)(x^2-y^2)/2.          (4.2)

The complete source projection is

    P_r[-L0 W_(n+2)^0-L1 W_(n+1)-L2 W_n]
       =-r VB/[2(n+3)]+nr Zop/[2(n+3)]+nr G/(2N).      (4.3)

For an explicit check of (4.3), projections of H_n,H_(n+2),H_(n-2),
C_n vanish, and those of C_(n+2),C_(n-2) are r/[2(n+3)],r/[6M].
When n=2, H_0=0 and the C_0 projection is 1/3. The needed product
projections are

| Polynomial on the unit circle | P_r value |
| --- | --- |
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi1 r/[4(n+3)], -xi2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta1 r/[4(n+3)], -eta2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E0/(12N) |
| rho(D beta)H_n | -nr T2/(12N) |
| beta^2 H_n | -nr xi1 xi2/(6N) |

These follow by expanding products into sines and cosines and integrating.
For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta),
which gives the two rho^2 rows from the listed cosine projections.
Bilinear polarization gives the mixed rows. This accounts for each term
of L1 and L2. The radial P,Q terms under L0 retain angular frequency n
and have zero projection, including all their s derivatives.

For every homogeneous polynomial Q0 of degree r, integration by parts
in theta gives

    P_r Delta_perp Q0=r[Q0(v1)-sigma Q0(v2)].           (4.4)

The desired ray values are minus the two lower wall shifts. Accordingly
define the complete raw residual by

    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)

This is a smooth linear differential expression in A of order at most
two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
or tau. In particular they define the actual forcing at s0.

The full degree n+3 response to the retained zH_(n+2) is

    -(n+2)z[a C_(n+3)+e H_(n+3)].                    (4.6)

It is harmonic and supplies both necessary quadratic-wall shifts. Write
K_j=j(j+2)/(j+1). Its contribution together with zH_j, j=n+2, to the
raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
coefficient of -L0(zH_j) is j(2tau z'+tau'z), whose angular projection
multiplies it by (j+2)/(2(j+1)); the two complete wall shifts add
j(j+2)delta z, with the quadratic-wall products cancelling. Thus

    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)

This is the first complete forced row, including every source and wall
term. A new free function multiplying H_(n+4) also remains at degree
n+4 after (4.7) is satisfied; it has zero transverse Laplacian and both
ray values zero, so does not enter this row. The smooth unknown z was
never set to zero in the actual state. Taking z=0 in the named particular
column (3.3),(3.8) is only a coordinate choice restored by (4.6)--(4.7).


exec
/bin/bash -lc "rg -n '"'^##|kappa|unscaled|n'"\\(n\\+4\\)|raw|C A|C\\x27|conormal|mu_' ../fact_graph/facts/13151e527ea18cb0.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
10:## statement
19:## 1. Complete physical statement and notation
76:      C A''+[C'+(n+2)D]A'
91:is exactly L_n A=0. Its unscaled angular residual is
93:    n(n+4)/[(n+1)(n+3)] L_n A.                          (1.4)
130:actual conormal phase currents. No unknown current is discarded.
147:their corresponding constant real conormal multipliers; the same
174:    C(s_0)=C'(s_0)=D(s_0)=0,
175:    c_*=C''(s_0)/2, d_*=D'(s_0),
206:epsilon d_*>=0. If x=y=0 on I and C(s_0)=C'(s_0)=0, then
259:## proof
265:## 2. Actual own-fluid entrance and finite origins
270:The carrying finite operator and full raw row in accepted
315:## 3. Exact zero-twist operator and the first two corrections
378:## 4. Entire odd response and both fifth-order wall shifts
463:## 5. Projection of the complete PDE source, including n=2
513:Equations (5.1) and the actual ray values -S_1,-S_2 give raw residual
526:## 6. All-degree collection and the scalar pencil
561:                      -ax'+ey'+(xy)'/2 = C'+(n+2)D,
570:C'+D=-ax'+ey'+(xy)'/2 then gives its alternative form.
587:    L_n A=(C A')'+t[D A'+D'A/2]
600:## 7. Actual currents, free Z, and two different physical orders
607:Cw'+[C'+(n+2)D]w=0. It proves (1.5) everywhere, including zeros of C.
678:For the conormal amplitudes on either wall, the multipliers are
684:    kappa_(j,r)=(m-n)c_(j,n)c_(j,m)Q r^(n+m-3)
686:    kappa_(j,s)=c_(j,n)c_(j,m)W_nm r^(n+m-2)
705:## 8. Complete own-fluid consumer for the explicit local exclusion
735:### 8.1. Complete tower modulo flat coefficients
782:### 8.2. Indicial coefficient and the two actual indices
787:    C'+(n+2)D=[2c_*+(n+2)d_*]t+O(t^2).
813:### 8.3. Finite sign tests and the straight-arc arithmetic
830:    C=-2ae-b, D=-C', V=k^2 C.
832:At a point where C=C'=0 this gives d_*=-2c_* and v_*=0.
867:### 8.4. Extension to a flat twist point, without declaring it an arc
893:### 8.5. Whole-zero-loop energy consumer
906:Indeed the periodic boundary term from (C A')' is zero, while
942:D is constant, V=0 and L_n A=(C A')'+(n+2)D A'. The same energy identity
952:## 9. What the first row leaves free
990:## 10. Identically zero first rows: a next whole row and the exact limit
1070:## 11. Proof audit and status
1081:   collection from the complete raw scalar expression with n symbolic
1103:## intuition

exec
/bin/bash -lc "sed -n '528,598p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. The entire tower and the flatness induction

This section treats all normal degrees, not a truncation at the first
row. Let Q_a be the normal-degree-a term of the exact operator (2.1)
outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
Each Q_a is a finite smooth differential operator in s preserving
normal degree apart from its indicated increase a. The row for a
homogeneous section of degree r is

    Delta_perp W_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).    (6.1)

For r<2 the sum is empty. All derivatives in this row are of finite
order and all coefficients are smooth even when tau=0.

For clarity, choose a fixed polynomial right inverse of Delta_perp.
If F is homogeneous of degree r-2, let I_X mean integration in X with
zero constant term. Then

    P_r F=sum_(q>=0) (-1)^q I_X^(2q+2) partial_Y^(2q)F              (6.2)

is finite, homogeneous of degree r, and Delta_perp P_r F=F.
Indeed the X second derivatives give the sum with I_X^(2q), and
the Y second derivatives give the negative of its terms q>=1.
Only its q=0 term F remains. In particular the inverse acts by a
fixed finite linear map on polynomial coefficients and preserves
flatness of those coefficient functions at s0.

The lower wall shift at degree r is a finite polynomial expression
in lower section coefficients and actual wall Taylor coefficients.
It also preserves flatness of the lower sections. The harmonic
kernel of (6.1) is span{C_r,H_r}. When r is odd, the ray values of
these two harmonics are independent, so the two wall values uniquely
fix both coefficients. When r is positive even, the first wall fixes
the C_r coefficient and leaves a free real smooth coefficient z_r
multiplying H_r; the second wall gives a compatibility of lower
sections. We use this as a decomposition of an ACTUAL tower, so its
already occurring compatibilities are satisfied, not silently assumed
solvable for arbitrary lower data.

More precisely, for each positive even j, W_j has a particular part
determined by W_0,...,W_(j-1), plus z_j H_j. Its next odd section is
a lower-state part plus

    -j z_j[a C_(j+1)+e H_(j+1)].                     (6.3)

The reason is that (6.1) for W_(j+1) involves only sections through
j-1, so a change z_j H_j has a harmonic odd response; its two quadratic
wall shifts give exactly (6.3). Its contribution to the degree j+2
compatibility is

    K_j T_j z_j,   K_j=j(j+2)/(j+1).                 (6.4)

To verify the coefficient for arbitrary j, project against H_(j+2).
The C_j source coefficient of -L0(z_j H_j) is
j(2tau z_j'+tau' z_j), and its projection is multiplied by
(j+2)/(2(j+1)). The cubic wall shifts and (6.3) contribute
j(j+2)delta z_j, while the two quadratic-wall products cancel.
The sum is precisely (6.4). This is the calculation behind (4.6)--(4.7)
with arbitrary j, and entails no division by tau. Hence the actual row
has the triangular form

    K_j T_j z_j+F_j(W_0,...,W_(j-1))=0.              (6.5)

Here F_j is the complete linear lower-state load, obtained by (6.1),
(6.2), both wall substitutions, and the displayed angular projection.
It is a finite combination of derivatives of the lower coefficients
with smooth geometric multipliers. Therefore if all lower coefficients
are flat at s0, so is F_j. No source term has been dropped.

The initial sections W_0,W_1 are zero on the curve arc: both tangent-wall
values kill the degree-zero and degree-one harmonic polynomials.

codex
The row correction and adjoint determinant calculation check out so far. The forced pairing also retains the successor term and the boundary contribution on the zero-twist arc. Next I’m checking the source moments, parity cancellations, and radiation constants.
codex
The source moment and radiation Gram calculations are consistent so far, including both cross-wall terms and the \(R^{4n+12}\) determinant scale. I’m checking the appendix’s exact coefficient and successor contribution before compiling the report.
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

codex
The appendix’s exact determinant and successor formulas also check out. I’m writing the report with the scope preserved: these are adjoint limitations and necessary radiation restrictions; they do not exclude an obstacle pair.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e3f487ae0950e4e4ee81b34e34b2459c6fd0c43a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e3f487ae0950e4e4ee81b34e34b2459c6fd0c43a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e3f487ae0950e4e4ee81b34e34b2459c6fd0c43a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e3f487ae0950e4e4ee81b34e34b2459c6fd0c43a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T134822Z_8c0bd245a0cc/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
95,983
{
  "verification_report": {
    "summary": "The proof passes sequential verification through Sections 1–10 and Appendix A. All six cited fact-graph records were inspected at their invoked scopes; their hypotheses match, and no inherited unproven narrowing premise was found. The regular-C interval is fixed before the least degree and phase-independence hypothesis, so the cited endpoint conclusion supplies n >= 6 and w_0 != 0. The harmonic-free recursion, both wall substitutions, cosine-defect correction, and differential row normalization retain the complete lower loads. The formal adjoint and concomitant calculations establish the stated endpoint rank loss, while the regular forced identities retain the successor, lower-state integrals, and boundary data. The original moment expansions, curved-tube commutators, and distributional interface and cutoff terms have consistent signs and orders. The Herglotz projections and full radiation kernel yield the stated determinant lower bound; the parity cancellations give the matching upper bound and singular-value scales without deleting the successor. Compact support justifies the separate real-phase complementary and annular radiation cancellations. Appendix A correctly computes the complete leading profiles, exact determinant limit, stronger positive bound, and strictly convex successor contribution. No direct external-paper citation requires additional retrieval, and no hard-prohibition violation was identified. Acceptance is confined to the stated adjoint limitation and necessary actual-source restrictions; no pair exclusion or missing small-o upper bound is inferred.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
