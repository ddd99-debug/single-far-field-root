# Original own-wall responses and the complete endpoint compensating matrix

Stage 20261014T075449Z, author stage11r2b, controlled round07, version v02.
Execution backend PHAROS. AUTHOR_UNVERIFIED; zero native submissions.
This is a whole evaluated source comparison and a limitation of the
specified method. It does not exclude the surviving endpoint or prove
general N, X, CB, or SC uniqueness.

## 1. Original problem and the exact endpoint under consideration

Fix k>0 and d in S2 before two original obstacles, and retain the
coefficient-one plane p(x)=exp(ik d.x). Each D_i is nonempty bounded open,
with path-connected material, connected compact embedded one-sided smooth
complete wall Gamma_i, and connected own exterior G_i=R3\closure(D_i).
The actual sound-soft fields U_i=p+s_i solve L U_i=0 in the WHOLE G_i,
have zero trace on ALL Gamma_i, and have outgoing s_i, where L=Delta+k^2.
The FF4 normalization is s_i(r omega)=exp(ikr)F_i(omega)/(4pi r)+O(r^-2).
Assume F_1=F_2. Equality of total fields is used only on the unbounded
common-fluid component E. Put H=(G_1 intersect G_2)\closure(E) and
M_1=D_2 intersect G_1, M_2=D_1 intersect G_2, up to boundary sets.
The material-outward normals are nu_i; q_i=partial_nu_i U_i is the
COMPLETE original source. No equality in H is assumed.

Assume the original walls meet orthogonally along a smooth exposed
closed curve gamma. Its arclength t has T=gamma'=nu_1 cross nu_2;
e_1=nu_2, e_2=nu_1 and

 T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

In the actual tube Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t), write
Gamma_1:(X,Y)=(r,f_1(t,r)), Gamma_2:(X,Y)=(-f_2(t,r),r), where
f_1=a r^2+b r^3+c_4 r^4+d_1 r^5+..., and
f_2=e r^2+f r^3+g_4 r^4+d_2 r^5+.... All higher ACTUAL coefficients
remain. Let delta=b+f, C=-2ae-b-ax+ey+xy/2. Assume tau=0 on
I=(-eta,0), nonzero-twist points approach 0 from the right, and C(0)!=0.
Accumulating components are allowed. No analytic wall is assumed.

Use W=sqrt(1-xX-yY)U in the common exposed jets. The least nonzero
complex normal section on I is W_n=A(t)H_n, H_j=Im(X+iY)^j,
C_j=Re(X+iY)^j. Assume Re A,Im A independent on I. Accepted
d7d67e80115d22f9 then gives n>=6 even and
w_0=Im(conjugate(A(0))A'(0))!=0. All lower normal sections have flat
longitudinal jets at 0, but are not set to zero to the right. Keep the
entire actual n+2 harmonic amplitude Z and the full finite-cosine
correction specified in PROOF Sections 2--3.

Set o=gamma(0), use Cartesian (xi_1,xi_2,z) along (e_1(0),e_2(0),T(0)),
and choose a smooth nonnegative radial cutoff chi, one for radius<=1
and zero for radius>=2. Let chi_R=chi(|x-o|/R). R is sufficiently small
that its support meets only the two stated local wall sheets and the
local positive common quadrant belongs to E.

The two FIXED real entire tests are

 psi_b(x)=integral_S2 g_b(theta) exp(ik theta.(x-o))dtheta,
 g_0=3 theta_1/(4pi i k), g_1=-15 theta_1 theta_z/(4pi k^2).

Thus psi_0=xi_1+O(|x-o|^3), psi_1=z xi_1+O(|x-o|^4). They are
mathematical tests, not measured additional illuminations. Write
g_R,b=chi_R psi_b, f_i,b=g_R,b|Gamma_i, h_b=L g_R,b.

## 2. The entire original own-response and plane matrix

Let K_i be the actual outgoing exterior Dirichlet map and Lambda_i its
material-normal DtN, at the original k, on the whole G_i. No layer
inverse is used. Set Z_i,b=K_i f_i,b and let B_i,b be its centered FF4
field. Set D_b=B_1,b-B_2,b, c=exp(ik d.o), gamma_k=k/(16pi^2), and
F=exp(ik omega.o)F_i(omega), the common centered physical far field.
The sphere inner product is <v,w>=integral conjugate(v)w. Wall
pairings labeled bilinear have no conjugation.

The FULL two-test source/response identity, with both obstacles
subtracted before estimates, is

 P_b:=integral_Gamma1 f_1,b q_1-integral_Gamma2 f_2,b q_2
     =sum_i epsilon_i integral_Gamma_i
                [f_i,b partial_nu_i p-p Lambda_i f_i,b]
     =c D_b(-d),
 conjugate(P_b)=conjugate(c)D_b(d)-2i gamma_k<F,D_b>,       (S1)

where epsilon_1=1, epsilon_2=-1. The real matrix of the two original
phases has rows (Re P_b,Im P_b); the second equation gives exactly the
conjugate row, with the entire common scattered column retained.

For b,c in {0,1} the full four-column response radiation matrix is
Q_(ib,jc)=gamma_k<B_i,b,B_j,c>. Its diagonal own-wall blocks are
integral f_i,b J_i f_i,c, where Lambda_i=H_i+iJ_i and H_i,J_i are real
symmetric. Its cross-wall blocks are included, not equated to either
own-wall block. The unchanged column K_i(p|Gamma_i)=-s_i has common
far field -F. Adjoining it gives the exact Gram matrix

 gamma_k [[||F||^2,-<F,B_j,c>],[-<B_i,b,F>,<B_i,b,B_j,c>]]. (S2)

Define B_i,b^all=FF4_o(K_i(psi_b|Gamma_i)) and
B_i,b^c=B_i,b^all-B_i,b. The COMPLETE complementary response matrix
has columns B_i,b^c, with every block equal to the corresponding
Gram product of B_i,b and B_i,b^all-B_i,b. For D_b^c=B_1,b^c-B_2,b^c,

 cD_b^c(-d)=-P_b,
 conjugate(c)D_b^c(d)-2i gamma_k<F,D_b^c>=-conjugate(P_b). (S3)

The full angular function D_b^c is not asserted to equal -D_b.

For each i the complete finite Taylor prescription (P8) below gives

 B_i,0=R^4 b_i,0+O_Cinfty(S2)(R^6),
 B_i,1=R^6 b_i,1+O_Cinfty(S2)(R^8),                     (S4)

and the entire even-power expansion through R^(n+4). Their complete
leading coefficients are evaluated in (P9)--(P9a), including the
geometric tangential-derivative corrections. Neither leading
coefficient is assumed nonzero. All mixed Gram and plane-column
entries follow by multiplying these actual expansions. In particular
the difference-first response Gram has entries O(R^8), O(R^10),
O(R^12) and determinant O(R^20). The p row in (S1) vanishes at all
lower powers and has precisely the first source coefficients in (S5),
not a stronger norm bound on the other angular directions.

## 3. Exact endpoint moments and the two channels requiring compensation

Define the positive numbers

 I_n=integral_R2 chi(sqrt(t^2+r^2))r^n dt dr,
 J_n=integral_R2 chi(sqrt(t^2+r^2))t^2 r^n dt dr.

The complete sources satisfy

 P_0=n I_n A(0)R^(n+2)+O(R^(n+4)),
 P_1=n J_n A'(0)R^(n+4)+O(R^(n+6)),
 det[(Re P_b,Im P_b)] =n^2 I_n J_n w_0 R^(2n+6)
                                      +O(R^(2n+8)).     (S5)

The even error powers follow from the centered radial cutoff and smooth
full wall parametrizations. No finite source is substituted for q_i.

Let U_i^0 denote only the mathematical zero extension into D_i,
w=U_1^0-U_2^0, S=q_1 delta_Gamma1-q_2 delta_Gamma2, and
S_R=chi_R S, S_R^c=(1-chi_R)S,
a_R=[L,chi_R]w. Thus Lw=S, w is compactly supported, and
L(chi_R w)=S_R+a_R. Hidden values of w are U_1-U_2.

For the following asymptotics only, rotate the REAL PHASE BASIS by the
constant phi=arg A(0), writing u_i^R=Re(exp(-i phi)U_i),
u_i^I=Im(exp(-i phi)U_i), with analogous w^a,S^a,q_i^a. This does not
change the physical p, q_i, or the incident column in (S1)--(S2).
Put a_*=|A(0)|, b_*=Im(exp(-i phi)A'(0))=w_0/a_*,
sigma=(-1)^(n/2), v=e_1(0)+sigma e_2(0),
c_0=(n+1)(sigma a(0)-e(0)). Then |v|^2=2 and T(0).v=0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), L Phi_k=-delta. The outgoing
potentials V_R^a=Phi_k*S_R^a have centered far fields F_R^a. They are
outgoing tests with real densities, NOT Re/Im of an outgoing field.
The complete leading profiles are

 F_R^R/R^(n+2) -> n a_* I_n[c_0-ik v.omega],
 F_R^I/R^(n+4) -> m_*-ik p_*.omega
                  -k^2 n b_* J_n(T(0).omega)(v.omega).   (S6)

The real m_* and p_* are the FULL coefficient extractions (P6),
including Z and its entire forced odd section. In particular the
successor contribution is exactly

 r_*[c_1-ik v_1.omega],
 r_*=(n+2)I_(n+2)Im(exp(-i phi)Z(0)),
 c_1=(n+3)(-sigma a(0)-e(0)), v_1=e_1(0)-sigma e_2(0).   (S7)

It does not alter the harmonic quadratic in (S6).
For G_R=(<F_R^a,F_R^b>) the positive determinant coefficient is

 det G_R/R^(4n+12) ->
 (4pi)^2 n^2 a_*^2 I_n^2 {
 (c_0^2+2k^2/3)[m_*^2+k^2|p_*|^2/3+2k^4 n^2 b_*^2 J_n^2/15]
                  -[c_0 m_*+(k^2/3)v.p_*]^2},            (S8)

which is at least
(32pi^2 k^4/15)n^4 I_n^2 J_n^2 w_0^2(c_0^2+2k^2/3)>0.
The complete S_R^c and complete a_R both have far fields -F_R^a.

## 4. Complete complex source work, not just its positive radiation part

For real phase indices a,b in {R,I}, put

 A_R,ab=<S_R^a,Phi_k*S_R^b>_bilinear=H_R,ab+i gamma_k G_R,ab,
 T_hid,ab=-<S^a,w^b>_bilinear
     =integral_R3 [grad w^a.grad w^b-k^2 w^a w^b],
 E_R,ab=integral_R3 |grad chi_R|^2 w^a w^b.             (S9)

H_R,T_hid,E_R are real symmetric, and E_R is positive semidefinite.
The exact ENTIRE work matrices of the two actual phase columns and
their complementary original-source columns, and separately their
complete annular columns, are respectively

 W_original=[[A_R,-A_R],[-A_R,T_hid+A_R]],
 W_annular =[[A_R,-A_R],[-A_R,E_R+A_R]].                 (S10)

Every block is a bilinear source/potential pairing. The reason is the
EXACT local trace w|_(Gamma1 union Gamma2)=0 in this exposed collar,
not a neglect of higher-order source terms. The global matrix T_hid
retains all hidden-fluid source work:

 T_hid,ab=integral_(Sigma1^H) q_1^a u_2^b
                     +integral_(Sigma2^H) q_2^a u_1^b,  (S11)

where Sigma_i^H is the part of Gamma_i inside the other own fluid
whose common-fluid side belongs to a bounded component H. This formula
is interpreted by the original smooth wall traces; no smooth boundary
of the union H is required. No U_1=U_2 in H is used.

These real parts have their own, stronger scales. Define compact real
measures on the tangent walls by

 <mu_tan0,phi>=n integral_R2 chi(sqrt(t^2+r^2))r^(n-1)
                [phi(r,0,t)+sigma phi(0,r,t)]dt dr,
 mu_tan1=t mu_tan0, N(x)=1/(4pi|x|),
 c_N0=<mu_tan0,N*mu_tan0> >0, c_N1=<mu_tan1,N*mu_tan1> >0.

Let eta(X,Y)=1_(Y>0)-1_(X>0), rho=sqrt(X^2+Y^2+t^2), and

 c_cut0=integral_R3 chi'(rho)^2 eta^2 H_n(X,Y)^2>0,
 c_cut1=integral_R3 chi'(rho)^2 t^2 eta^2 H_n(X,Y)^2>0.

Then

 H_R,RR=a_*^2 c_N0 R^(2n+1)+o(R^(2n+1)),
 H_R,II=b_*^2 c_N1 R^(2n+3)+o(R^(2n+3)),
 H_R,RI=o(R^(2n+2)),
 E_R,RR=a_*^2 c_cut0 R^(2n+1)+o(R^(2n+1)),
 E_R,II=b_*^2 c_cut1 R^(2n+3)+o(R^(2n+3)),
 E_R,RI=o(R^(2n+2)).                                   (S12)

Thus det H_R and det E_R have positive leading order R^(4n+4).
The full imaginary part of either (S10) is exactly
gamma_k [[G_R,-G_R],[-G_R,G_R]]. Its nonzero R^(4n+12) coefficient
coexists with complete near-field cancellation. Positivity of the
displayed real parts and radiation matrices supplies no opposite
smallness estimate; no positivity is claimed for a complex symmetric
work matrix itself.

## 5. A distinct constrained pairing of both original responses

Put v_i,b=Z_i,b-g_R,b on G_i and extend it by zero to Y_i,b. Its whole
own-wall trace is zero, so Y_i,b is locally H1 globally. Define
t_i,b=Lambda_i f_i,b-partial_nu_i g_R,b and
T_i,b=t_i,b delta_Gamma_i-1_Gi h_b. Then L Y_i,b=T_i,b.
For all four response columns the COMPLETE mixed work is

 C_(ib,jc)=integral_Gamma_j conjugate(Y_i,b)t_j,c
                       -integral_Gj conjugate(Y_i,b)h_c,
 C_(ib,jc)-conjugate(C_(jc,ib))
                         =2i gamma_k<B_i,b,B_j,c>.      (S13)

For i!=j its surface term is on Sigma_j=Gamma_j intersect G_i, and
its volume term is on E union H. The full splitting into E and H,
including both interfaces, is evaluated in PROOF Section 8. Each
bounded H piece contributes exactly zero to the skew after its own
source and interface work are combined. E contributes the displayed
radiation. No cross response or hidden value has been set to zero.

For the real-phase cross-layer calculations the full derived incident
correction is retained: p_sharp=conjugate(p)-2i gamma_k integral_S2
exp(-ik omega.(x-o))conjugate(F(omega))domega, and
p_R=(exp(-i phi)p+exp(i phi)p_sharp)/2,
p_I=(exp(-i phi)p-exp(i phi)p_sharp)/(2i).
Thus Phi_k*(q_i^a delta_Gamma_i)=p_a-u_i^{a,0}; these generally complex
p_a do not change or replace the original unit plane in (S1)--(S2).

Pairing either Y_i,b with each compact original phase w^a gives the
explicit two-wall rows (P15). After evaluating all cross-wall traces
using the original source representation and paying the whole hidden
terms, these reduce EXACTLY to

 integral_M1 U_1 h_b=P_1,b^- -P_2,b^+,
 integral_M2 U_2 h_b=P_2,b^- -P_1,b^+,                  (S14)

where P_i,b^+/- is integral chi_R psi_b q_i over r>0/r<0 in its own
wall chart. Their difference is P_b=integral w h_b. The complete
two-test moments on M_1 and M_2 have leading vectors respectively
+(n I_n A(0)R^(n+2), n J_n A'(0)R^(n+4))/2 and the negative thereof,
with errors one order higher. Each phase determinant has leading
(n^2 I_n J_n w_0/4)R^(2n+6). The successor and all half-wall
corrections stay in the exact (S14). This mixed test retains the
original nonzero determinant instead of making it small.

## 6. The first unpaid estimate and method judgment

Normalize e_A=(c_0-ik v.omega)/sqrt(4pi(c_0^2+2k^2/3)) and
e_Q=(T(0).omega)(v.omega)/sqrt(8pi/15). They are orthonormal in L2(S2).
Let C_R be the two-by-two matrix with rows the e_A,e_Q projections
of the COMPLETE complementary original-source far fields, and columns
the actual rotated phases R,I. Then

 det C_R/R^(2n+6) ->
 -k^2 n^2 w_0 I_n J_n
       sqrt(4pi(c_0^2+2k^2/3))sqrt(8pi/15) !=0.          (S15)

An INDEPENDENT source-sensitive estimate det C_R=o(R^(2n+6)), or an
incompatible strict coefficient bound, would exclude this endpoint.
The own-response p column, its conjugate identity, both mixed response
Green forms, and their positive source matrices above do not supply it:
their complete evaluated costs are (S1)--(S15), with exact compensation.
No general impossibility of a different source restriction is claimed.

The specified energy/reciprocity implementation is complete and dependent.
Repeating its point evaluation, positivity, or skew polarization has no
remaining unpaid algebraic term that could be called a new endpoint row.
The underlying endpoint and general N/X/CB/SC problems remain OPEN.
# Complete proof attempt for the B07 own-response comparison

AUTHOR_UNVERIFIED. This proof is one whole comparison with STATEMENT.md.
It uses accepted facts only at the scopes specified below. B06 and A04
were read as author advice; their used steps are reconstructed here.

## 1. Accepted entrance, local sides, and actual exterior maps

Accepted edce6d1507222d53 supplies single-obstacle Green conventions,
smooth own-wall regularity, and outgoing Dirichlet maps on the complete
original exterior. Its proof Sections 0 and 2 were read. Existence uses
exterior Dirichlet well-posedness, not a single-layer trace inverse.
Every interior resonance remains. The representation is D f-S Lambda f,
with material-outward normal, L Phi_k=-delta, and FF4 flux coefficient
gamma_k=k/(16pi^2). No strict-nesting theorem is imported.

Accepted 4cd51a75ed22d09d supplies the general compact-relative-field
accounting, also checked below. Accepted e134fee5ad2d6fa8 supplies actual
exposed jets; 2c98210dc59fde04 supplies smooth conormals and independent
real phases. Accepted 352e15c5acb74e86 supplies the undivided finite
tower and flat delta at a flat tau point. Accepted 13151e527ea18cb0
supplies the regular zero-arc row. Accepted d7d67e80115d22f9 applies
with all the stated endpoint hypotheses, giving n>=6, w_0!=0 and flat
lower sections. Distinct-origin and C(0)=0 cases are not included.

The local own-fluid sides are Y-f_1(t,X)>0 and X+f_2(t,Y)>0. Their
positive common quadrant lies in E. On Gamma_1, positive r lies in
G_2 and its G_1 side is in E; negative r lies in D_2. The corresponding
statement holds on Gamma_2. Consequently

              w=0 on both complete local wall sheets.       (P1)

On positive-r Gamma_1, U_2 is smooth in its own fluid across Gamma_1;
its trace from E equals the zero trace of U_1. On negative-r Gamma_1
the other zero extension is material zero. Continuity handles r=0.
This also proves partial_nu1 U_2=q_1 on the positive half of Gamma_1,
and the reversed identity on Gamma_2. These are exact traces, not just
Taylor-jet equalities, and do not fill the missing material quadrant.

The complete source representation is

 Phi_k*(q_i delta_Gamma_i)=p-U_i^0,
 Phi_k*S=-w,                 Lw=S.                         (P2)

The first equation gives p throughout the material D_i and p-U_i
throughout G_i, with continuous traces. It is the actual representation
in edce6d1507222d53, not a first-kind boundary equation. Equality on E
makes w compactly supported; in H it retains U_1-U_2. For each real
phase of the DIFFERENCE, compactness gives Phi_k*S^a=-w^a directly
by distributional integration by parts. This is not the assertion
that Re or Im of an outgoing physical solution is outgoing.

## 2. Entire finite reconstruction and the cosine correction

For completeness specify every finite source coefficient used below.
Put rho=xX+yY, h=1-rho, Jrot=-Y partial_X+X partial_Y,
D_t=partial_t-tau Jrot, beta=D_t rho, K=x^2+y^2. The accepted gauge is

 [Delta_perp+D_t(h^-2 D_t)+k^2+K/(4h^2)
                   +(D_t beta)/(2h^3)+5beta^2/(4h^4)]W=0.

Its degree-j part outside Delta_perp is

 Q_j=(j+1)rho^j(D_t^2+K/4)+j(j+1)rho^(j-1)beta D_t
       +j(j+1)rho^(j-1)(D_t beta)/4
       +5j(j-1)(j+1)rho^(j-2)beta^2/24+k^2 1_(j=0).

Zero-prefactor terms are omitted before negative powers are formed.
Set G_r=-sum_(j=0)^(r-2)Q_j W_(r-2-j). The complete wall shifts are

 B_i,r=sum_(ell<r) sum_(q=1)^ell
   [(partial_(w_i)^q W_ell)(v_i)/q!][u^(r-ell+q)]f_i(t,u)^q,
 v_1=(1,0), w_1=(0,1), v_2=(0,1), w_2=(-1,0).

Let P_r be the harmonic-free inverse of Delta_perp, multiplying
(X^2+Y^2)^q H_m or C_m by
(X^2+Y^2)/[4(q+1)(m+q+1)]. Applying Delta_perp verifies this formula,
including C_0=1. Set c_r=-B_1,r-(P_rG_r)(v_1). For odd r use

 W_r=P_rG_r+c_r C_r+
           [-B_2,r-(P_rG_r)(v_2)]H_r/sin(rpi/2).

For even r use W_r=P_rG_r+c_r C_r+z_r H_r and retain the full row

 integral_0^(pi/2)sin(rtheta)G_r(cos theta,sin theta)dtheta
                       +r[B_1,r-(-1)^(r/2)B_2,r]=0.       (P3)

All derivatives act before wall substitution. This is a finite
prescription through n+3, not an infinite-series convergence claim.
The original conormals are

 q_1=mu_1 W_Y(t,r,f_1),
 mu_1=h^-1/2 sqrt(1+f_1,r^2+h^-2[f_1,t+tau(r+f_1 f_1,r)]^2),
 q_2=mu_2 W_X(t,-f_2,r),
 mu_2=h^-1/2 sqrt(1+f_2,r^2+h^-2[f_2,t+tau(r+f_2 f_2,r)]^2). (P4)

Each multiplier is real positive and evaluated on its actual wall.
The full lower coordinates and every forced derivative remain.

To exhibit the finite-cosine issue explicitly, put j=n+2 and
T_n=tau partial_t+tau'/2+(n+1)delta. The averaged raw n column is

 W_n=A H_n, W_(n+1)=-nA(a C_(n+1)+e H_(n+1)),
 W_(n+2)=(X^2+Y^2)(P H_n+Q C_n)+B C_(n+2)+Z H_(n+2),
 P=-[A''+(k^2+K/4-n^2tau^2)A]/[4(n+1)],
 Q=n(2tau A'+tau'A)/[4(n+1)],
 B=n[(f-b)/2+(n+1)ae]A.

The first-wall convention differs by eta_n C_j, where
eta_n=-n T_n A/[2(n+1)]. Its complete next residual is

 D_j eta_n=-(j+2)/(2(j+1)){
 eta_n''+[k^2+K/4-j^2tau^2+j(j^2-1)(a^2+e^2)]eta_n}.

The angular projections of C_j,H_j at degree j+2 are respectively
(j+2)/(2(j+1)),0. The quadratic wall shifts supply the j(j^2-1)
coefficient. There is no degree-j+1 correction because the first normal
derivatives of C_j vanish on both leading rays. With F_n denoting the
entire lower first-row load, normalization retains D_j F_n/(2j).
Thus the correction and all its lower derivatives are included.

At 0 its full Taylor jet vanishes, since tau,delta and every lower
coordinate are flat. It is not set to zero as a function for t>0.
Endpoint coefficients therefore use the complete zero-arc expression

 W_(n+2)=(X^2+Y^2)P H_n+n[-b+(n+1)ae]A C_(n+2)+Z H_(n+2),

and the full odd rule (P3) at n+3. Higher finite derivatives of A
are determined at 0 by the regular zero-arc equation of
13151e527ea18cb0. This divides only by C(0), never by flat tau.

## 3. Complete source moments and radiation profiles

A subscript zero means evaluation at 0. Equations (P3)--(P4) give

 q_1=nA_0 r^(n-1)+nA_1 t r^(n-1)
          +n[x_0/2-(n+1)e_0]A_0 r^n+O((|t|+|r|)^(n+1)),
 q_2=-n sigma A_0 r^(n-1)-n sigma A_1 t r^(n-1)
          -n sigma[y_0/2+(n+1)a_0]A_0 r^n+O((|t|+|r|)^(n+1)).

The actual wall coordinates through degree two are

 Phi_1-o=(r+x_0t^2/2,a_0r^2+y_0t^2/2,t-x_0tr)+O(3),
 Phi_2-o=(-e_0r^2+x_0t^2/2,r+y_0t^2/2,t-y_0tr)+O(3).

The area factors are 1-x_0r+O(2), 1-y_0r+O(2). The first cutoff
corrections, with rho=sqrt(t^2+r^2), are
-x_0rt^2 chi'(rho/R)/(2Rrho) and -y_0rt^2 chi'(rho/R)/(2Rrho).
They are smooth since chi is constant near zero.

The spherical moments int theta_1^2=4pi/3 and
int theta_1^2 theta_z^2=4pi/15 give the stated real tests. Their needed
second-test wall restrictions are

 psi_1(Phi_1)=tr-x_0tr^2+x_0t^3/2+O(4),
 psi_1(Phi_2)=t(-e_0r^2+x_0t^2/2)+O(4).

For P_0 the first surviving term is nA_0 r^n on wall 1. For P_1 all
A_0 terms through the required degree are odd in t, including wall,
area and cutoff corrections; the only surviving term is
nA_1 t^2r^n on wall 1. This proves the leading terms in (S5).

For the error orders, set t=Rs,r=Ru in the EXACT integrals, retaining
the exact smooth q_i and wall area. Their supports lie in one fixed
disk. The divided map gamma_i=(Phi_i(Rs,Ru)-o)/R extends smoothly to
R=0; chi(|gamma_i|) is smooth there because chi is constant near zero.
Changing (s,u) to (-s,-u) extends each P_b as an even smooth function
of signed R. Thus only even Taylor powers occur. This proves the
stated even errors for the entire source, not just its leading jet.

For real source phases the centered far-field formula and Fubini give

 F_R^a(omega)=<S_R^a,exp(-ik omega.(x-o))>,
 <S_R^a,psi_b>=<g_b,F_R^a>_(S2).                         (P5)

Here conjugate(g_b(omega))=g_b(-omega). The exact full Gram kernel is
4pi sinc(k|x-y|), with both self-wall and both cross-wall terms.

The following finite extraction specifies m_*,p_* completely. Let
J_i be the exact wall area and put
D_i(R,s,u)=epsilon_i chi(|gamma_i|)q_i^I(Rs,Ru)J_i(Rs,Ru). Then

 m_*=sum_i integral [R^(n+2)]D_i(R,s,u)dsdu,
 p_*=sum_i integral [R^(n+1)]gamma_i(R,s,u)D_i(R,s,u)dsdu. (P6)

The actual recursion through n+3 in (P3)--(P4) computes every term.
For the rotated imaginary phase A_0=0, the leading signed densities
are n b_* t r^(n-1) and n sigma b_* t r^(n-1). Their mass and first
moment at the earlier possible powers vanish by separate t,r parity.
Every degree-(n+1) source term, including Z, has odd total degree;
the first area, cutoff and embedding corrections also have the
necessary odd parity. The first mass and dipole are therefore exactly
at the orders encoded in (P6). The leading quadratic moment is

 R^(-n-4)<S_R^I,(x-o) tensor (x-o)>
          -> n b_* J_n(T tensor v+v tensor T).             (P7)

The t^3r^(n-1) and tr^(n+1) terms integrate to zero. Third and higher
terms of the exponential have absolute contribution O(R^(n+5)),
uniformly on the sphere. This proves the second profile (S6).

For the real phase the mass at order R^(n+2) from source and area is
n a_* I_n[-x_0/2-(n+1)e_0+sigma(-y_0/2+(n+1)a_0)].
Integrating partial_t[t chi(sqrt(t^2+r^2))] against r^n gives
int r^n t^2chi'/sqrt(t^2+r^2)=-I_n. Hence the cutoff adds
n a_* I_n(x_0+sigma y_0)/2. The mass is n a_* I_n c_0; the dipole
is n a_* I_n v. This proves the ENTIRE first profile (S6).

At j=n+2 the actual successor column is
Z H_j-jZ(a C_(j+1)+e H_(j+1)). Repeating this explicit mass/dipole
calculation with (-1)^(j/2)=-sigma gives exactly (S7). Its Z'(0)
term t r^(j-1) has zero integral at the relevant order. Higher
derivatives enter later; all required terms remain in (P6).
The quadratic moment (P7) has no successor term.

The constant, linear and trace-free quadratic terms in (S6) are
orthogonal on the sphere. Their squared norms are 4pi,
4pi|p_*|^2/3, and 8pi/15 for (T.omega)(v.omega). The inner product
of the profiles is 4pi n a_* I_n[c_0m_*+(k^2/3)v.p_*].
These values prove (S8). Its constant-plus-linear Gram determinant
is nonnegative; its quadratic contribution is the displayed strictly
positive bound, since a_*^2 b_*^2=w_0^2. Uniform profile convergence
justifies taking the determinant limit.

## 4. Own reciprocity, incoming conjugation, and the unchanged plane

Bilinear Green on each whole exterior has zero outgoing-outgoing
outer flux. Hence int f Lambda_i h=int h Lambda_i f. Since
s_i=-K_i(p|Gamma_i), q_i=partial_nu_i p-Lambda_i p. The centered
representation of the test response is

 B_i,b(omega)=int_Gamma_i[
 f_i,b partial_nu_i exp(-ik omega.(y-o))
                  -exp(-ik omega.(y-o))Lambda_i f_i,b].

At -d this gives P_i,b=c B_i,b(-d). The inner normal is -nu_i, so
Green applied to conjugate(U_i) and Z_i,b gives wall term
int f_i,b conjugate(q_i), plane outer term -conjugate(c)B_i,b(d),
and scattered outer term 2i gamma_k<F,B_i,b>. Their sum is zero.
Subtracting the two complete obstacles proves (S1), including signs.

The real matrix is consequently

 Re P_b={cD_b(-d)+conjugate(c)D_b(d)-2i gamma_k<F,D_b>}/2,
 Im P_b={cD_b(-d)-conjugate(c)D_b(d)+2i gamma_k<F,D_b>}/(2i).

Its second input is exactly the conjugate of its first. Rotating the
phase basis multiplies P_b by exp(-i phi) and the conjugate identity
by exp(i phi); the physical p and the K_i p column are unchanged.

For later complex cross pairings, real-part extraction alone would be
INVALID because Z_i,b is complex. Here is the complete correction.
With centered F define the entire field

 p_sharp(x)=conjugate(p(x))-2i gamma_k int_S2
                  exp(-ik omega.(x-o))conjugate(F(omega))domega.
 p_R=(exp(-i phi)p+exp(i phi)p_sharp)/2,
 p_I=(exp(-i phi)p-exp(i phi)p_sharp)/(2i).                (P4a)

Using Phi_k-conjugate(Phi_k)=2i Im Phi_k and the original source
far field -F gives, on all physical space,

 Phi_k*(q_i^a delta_Gamma_i)=p_a-u_i^{a,0}, a=R,I.       (P4b)

These p_a generally are COMPLEX, even though q_i^a,u_i^a are real.
They are determined by the unchanged p and F, not additional data.
In its own exterior the left side is outgoing, has trace p_a, and
normal derivative partial_nu_i p_a-q_i^a. Thus
q_i^a=partial_nu_i p_a-Lambda_i(p_a|Gamma_i).
All mixed real-phase source identities below use this full (P4b).
Neither u_i^a nor its real incident trigonometric part is made outgoing.

For real boundary data, bilinear symmetry and incoming conjugation
give real symmetric H_i,J_i. Sesquilinear outgoing flux gives
int f J_i h=gamma_k<B_f,B_h>. This proves all diagonal blocks of
(S2); its off-diagonal blocks are the actual joint far-field products.
The common incident-response column is -F on both obstacles.

Compactness of w gives <S,psi_b>=<w,Lpsi_b>=0. Therefore the complete
complementary original moments equal -P_b. Applying the same own
maps to (1-chi_R)psi_b proves (S3). Only the two displayed functionals
of the complete angular response difference are zero; the full
response difference need not vanish.

## 5. Complete small-R response matrix

The reciprocal kernel is

 kappa_i(omega,y)=partial_nu_i exp(-ik omega.(y-o))
              -Lambda_i(exp(-ik omega.(.-o))|Gamma_i)(y).

It is smooth on S2 times Gamma_i by the accepted exterior map and
smooth-data regularity. Angular derivatives act on smooth prescribed
boundary data. It is mathematical geometry data, not an additional
measured scattering operator. Transpose symmetry gives
B_i,b=int chi_R psi_b kappa_i dS.

For m>=0 define the entire finite coefficient

 b_i,b^[m+2](omega)=int_R2 [R^m]{
 chi(|gamma_i(R,s,u)|)psi_b(Phi_i(Rs,Ru))
 kappa_i(omega,Phi_i(Rs,Ru))J_i(Rs,Ru)}dsdu.             (P8)

This explicit prescription includes every wall, test, cutoff and area
term. Taylor remainders on a fixed disk are uniform with all fixed
omega derivatives. The signed-R argument from Section 3 kills all
odd powers and gives the complete expansion through R^(n+4).

For b=0 the possible R^3 term is int u chi=0. Write
M_2=int chi(sqrt(s^2+u^2))u^2 dsdu; graph derivatives are at (0,0).
The first coefficients are explicitly

 b_1,0=M_2 kappa_1,r,
 b_2,0=M_2(-e_0+x_0/2)kappa_2(omega,o).                 (P9)

On wall 1 the coordinate, area and cutoff x_0 terms are
(x_0/2)M_2,-x_0M_2,(x_0/2)M_2, summing to zero. On wall 2 the
leading test is R^2(-e_0u^2+x_0s^2/2). For b=1 the degree-two
test on wall 1 is R^2su with zero mean, and every degree-three
term is odd. On wall 2 the first test term is degree three and
also has zero mean. Thus B_i,1 starts at R^6. Its full leading
coefficient can be evaluated too. Put
M_22=int chi(sqrt(s^2+u^2))s^2u^2 dsdu. Then

 b_1,1=M_22(kappa_1,tr+x_0 kappa_1,t),
 b_2,1=M_22[(-e_0+3x_0/2)kappa_2,t
                         +(-e_0'+x_0'/2)kappa_2(omega,o)]. (P9a)

All kernel derivatives are in the original graph coordinates.
To check the geometric terms, use Cartesian tangent coordinates
(u,z) on wall 1. Its Monge graph normal coordinate is
a_0u^2+y_0z^2/2+O(3), with no uz term because tau(0)=0.
The test there is psi_1=uz-k^2uz(u^2+z^2)/14+O(5).
Quadratic area and radial-cutoff corrections are even separately in
u,z, so their products with uz have zero integral. The only surviving
degree-four term is kappa_1,uz u^2z^2. Inverting the tube coordinates
gives t=z+x_0uz+O(3), r=u-x_0z^2/2+O(3), hence the first formula.

On wall 2 let v=xi_2 be the Cartesian tangent coordinate. Its normal
Monge graph has terms
xi_1=-e_0v^2+x_0z^2/2-e_0'v^2z+x_0'z^3/6
       +ell_30 v^3+ell_12 vz^2+O(4).
The two ell terms need not be evaluated because their products with
z have zero radial integrals. The stated terms follow by expanding
the original frame and using t=z+y_0vz+O(3), r=v-y_0z^2/2+O(3);
tau,tau' vanish at 0. The degree-four surviving integrands are
z^2(-e_0v^2+x_0z^2/2)kappa_2,t and
(-e_0'v^2z^2+x_0'z^4/6)kappa_2(omega,o).
The radial identity int z^4 chi=3M_22 proves the second formula.
Area, cutoff and the Helmholtz radial correction enter at higher
degree here. This proves the full leading coefficients in (S4);
no nonzero rank is assumed. Formula (P8) retains all higher terms.

Let mathcal B have the four leading columns b_i,b and s_0=4,s_1=6.
The full response Gram is
gamma_k diag(R^s_b)[mathcal B*mathcal B+O(R^2)]diag(R^s_b).
The difference-first Gram uses b_1,b-b_2,b, giving the orders in (S4).
All complementary blocks are exactly the products of B and B^all-B;
in particular the fixed all-wall column B^all is never dropped.

At omega=-d, kappa_i(-d,y)=q_i(y)/c. Hence (P8) reproduces all
vanishing lower powers and the first nonzero source coefficients (S5).
The conjugate plane functional of each coefficient is already fixed
by (S1). Ordinary Schwarz on the common F row gives O(R^4),O(R^6),
which supplies no sharper opposite estimate at n>=6. This statement
evaluates these actual coefficients; it does not replace them by
arbitrary densities.

## 6. Entire complementary original-source and annular work

For compact real sources in this calculation, Phi_k kernel symmetry
makes <A,Phi_k*B> bilinear symmetric. All pairings exist: smooth
surface densities have locally integrable layer traces, annular loads
are compact piecewise smooth volume data, and compact H1 fields
supply the equivalent weak pairings. The smooth imaginary kernel is

 Im Phi_k(x-y)=gamma_k int_S2 exp(ik omega.(x-y))domega.

Thus Im A_R=gamma_k G_R, retaining the entire four-wall kernel.

Equations (P1)--(P2) give, for both real phases,

 <S_R^a,Phi_k*S^b>=-<S_R^a,w^b>=0.                     (P10)

Therefore the full local/complementary cross blocks are -A_R.
The total-total work is T_hid=-<S,w>, real symmetric, so the complete
complementary self-work is T_hid+A_R. This proves W_original in (S10).
On the whole original walls, material-overlap and exposed-E portions
have zero w trace. All remaining traces are precisely those on
Sigma_i^H and give (S11), with the two actual hidden fields retained.
Integration by parts with compact w proves the energy expression for
T_hid without a sign assumption.

The product rule and compact distributional integration give

 Phi_k*(S_R+a_R)=-chi_R w.                              (P11)

Its pairing with S_R again vanishes by (P1); thus both mixed annular
blocks are -A_R. Its total-total work is the energy of chi_R w.
Test Lw^a=S^a against chi_R^2 w^b and interchange a,b. The surface
terms vanish by (P1). Average the two integration-by-parts formulas.
The cross derivatives cancel, yielding

 int[grad(chi_R w^a).grad(chi_R w^b)-k^2chi_R^2 w^a w^b]
                         =int |grad chi_R|^2 w^a w^b.

This proves W_annular in (S10) and its positive real E_R block.
Compactness in (P2) and (P11) proves that both complete complementary
source choices radiate with exactly -F_R^a, for every angular mode.

## 7. Positive near-field scales and the two specific radiation channels

Rescale x-o=R(X,Y,t). The leading signed measures of S_R^R and S_R^I
are a_*R^(n+1)mu_tan0 and b_*R^(n+2)mu_tan1, including surface area.
This follows from Section 3; the imaginary successor enters one
order later than mu_tan1. The scaled real kernel is
Re Phi_k(Rz)=R^-1 N(z)+O(R|z|).
Self-wall singularities are bounded uniformly by inverse distance
in two local difference variables; cross-wall singularities are
bounded by inverse distance in the three variables (t-s,r,u), using
transversality. Both are integrable on the compact four-variable
integration sets. Removing a small neighborhood of each diagonal
and then shrinking it with these uniform bounds proves convergence
of the rescaled energies.

The leading cross energy <mu_tan0,N*mu_tan1> is zero: reflection of both
t variables preserves mu_tan0 and the kernel and reverses mu_tan1.
Consequently the H_R assertions in (S12) follow. To prove the strict
constants, let u=N*nu for either nonzero displayed surface measure.
It has finite gradient energy and -Delta u=nu. Smooth regularization,
integration by parts, and convergence of the locally integrable
kernel give <nu,N*nu>=int|grad u|^2. If zero, u is constant, decay
at infinity makes it zero, and nu=-Delta u is zero. Each nu is
nonzero on an open part of a tangent wall away from their intersection.
Thus c_N0,c_N1>0. No machine computation or unproved sign is used.

On the two exclusive tangent quadrants the leading compact fields
are a_*R^n eta H_n and b_*R^(n+1)t eta H_n. The physical gauge tends
to one. Actual moving-wall indicators converge except on zero-volume
tangent boundaries; fixed Taylor bounds give volume dominated
convergence. As |grad chi_R|^2=R^-2 chi'(rho)^2, the stated E_R
limits follow. Its leading cross term is zero by t reflection.
Both c_cut0,c_cut1 are positive because chi' is nonzero on an open
subannulus and the displayed polynomials are nonzero there.
The determinant limits in (S12) now follow entry by entry.

For small R the full annular real work matrix is congruent, by
(x,y)->(x-y,y), to diag(H_R,E_R), both positive definite. Its
imaginary part remains the exactly compensated rank-two matrix.
The original-source real work matrix is similarly congruent to
diag(H_R,T_hid); the entire hidden matrix T_hid remains. Thus the stronger
near-field positivity and the nonzero radiation determinant coexist
in the actual evaluated matrices. Positivity is not an opposite bound.

The two channel functions e_A,e_Q are orthonormal. Projection of
(S6) gives

 <e_A,F_R^R>=n a_* I_n ||c_0-ik v.omega|| R^(n+2)+o(R^(n+2)),
 <e_Q,F_R^I>=-k^2 n b_* J_n ||(T.omega)(v.omega)|| R^(n+4)
                                                    +o(R^(n+4)),
 <e_Q,F_R^R>=o(R^(n+2)),  <e_A,F_R^I>=O(R^(n+4)).

The cross product in their determinant is lower order. Complementation
changes the signs of both columns, leaving the determinant unchanged.
This proves (S15), including its sign and coefficient. The whole
successor profile (S7) is constant plus linear and cannot change the
quadratic projection. It remains in the other channel.

## 8. Distinct mixed outgoing responses with complete interfaces

The response v_i,b=Z_i,b-g_R,b has zero trace on the whole own wall
and satisfies Lv_i,b=-h_b in G_i. Its mathematical zero extension is
globally locally H1 and obeys
L Y_i,b=t_i,b delta_Gamma_i-1_Gi h_b.
The source is compact. Pairing with conjugate(Y_j,c) gives C in
(S13); global Green on a large sphere gives its full skew with sign
2i gamma_k. This proves (S13) for all four columns simultaneously.

For explicit common-fluid accounting, Sigma_i=Gamma_i intersect
G_(3-i). The complete off-diagonal forms are

 C_(1b,2c)=int_Sigma2 conjugate(v_1,b)t_2,c
                        -int_(E union H)conjugate(v_1,b)h_c,
 conjugate(C_(2c,1b))=int_Sigma1 v_2,c conjugate(t_1,b)
                        -int_(E union H)v_2,c h_b.       (P12)

On each common-fluid piece the bulk Green integrand is
-conjugate(v_1,b)h_c+v_2,c h_b. Its inner-boundary contributions
are +v_2,c conjugate(t_1,b) on Sigma_1 and
-conjugate(v_1,b)t_2,c on Sigma_2, because the inner normals are
-nu_i. These cancel precisely the two surface terms in the skew of
(P12). Every bounded common-fluid piece has no outer flux; E has the
displayed radiation flux. No cross response is set to zero.

This accounting does not assume a smooth whole boundary for E or H.
Here is a direct way to exclude an unrecorded edge term. The current
J=conjugate(v_1,b)grad v_2,c-v_2,c grad conjugate(v_1,b) is bounded
on a compact common-fluid region. Since each v_i has zero own-wall
trace and bounded own-fluid gradient, |v_i|<=C dist(x,Gamma_i).
In the intersection of the two epsilon wall tubes, |J|<=C epsilon.
Choose a smooth cutoff which removes that intersection and has
gradient at most C/epsilon, supported where both distances are at
most 2epsilon. Its extra current integral is bounded by C times
the volume of these tubes, tending to zero. Their volume tends to
zero because each compact smooth wall has zero volume. Away from
this intersection each component boundary is a portion of ONE smooth
original wall; the ordinary local Green formula supplies exactly
the terms in (P12). The actual wall integrands converge by bounded
dominated convergence; on a common wall portion they vanish because
both v_i traces vanish. This proves the component formula even with
tangential or accumulating intersections elsewhere.

The same argument on a large truncation handles E and its outer
sphere. Component sums converge absolutely: the volume load is
compact and bounded, and the wall terms are bounded integrands on
the two compact smooth original walls. Every bounded H component
therefore contributes zero only after its full interface and source
work are added. No individual field value in H is set to zero.

## 9. Original-source evaluation of every mixed cross-wall trace

Fix b and abbreviate g=g_R,b,h=h_b,t_i=t_i,b,Z_i=Z_i,b. Compact
bilinear testing <S,Y_i>=<w,T_i> gives the two separate rows

 int_Sigma2 q_2(Z_1-g)
   =int_Sigma1 U_2 t_1+int_M1 U_1 h
                              +int_H(U_1-U_2)h,
 int_Sigma1 q_1(Z_2-g)
   =int_Sigma2 U_1 t_2+int_M2 U_2 h
                              -int_H(U_1-U_2)h.          (P13)

Each real phase has exactly the same identity, obtained by testing
its own compact w^a, not by declaring it outgoing. These equations
display all hidden terms with their actual signs. For the small
support under consideration the H volume terms vanish because
supp h lies in the local three-fluid chart. The full-wall terms
involving Lambda_i f_i still include every hidden interface.

The cross trace can be evaluated exactly. Representation of Z_1,
zero in D_1, kernel symmetry, and the entire original source give

 int_Sigma2 q_2 Z_1
 =int_Gamma1[f_1 partial_nu1(Phi_k*(q_2 delta_Gamma2))
                  -(Lambda_1 f_1)(Phi_k*(q_2 delta_Gamma2))]
 =P_1-int_Sigma1 f_1 partial_nu1 U_2
                                  +int_Sigma1 U_2 Lambda_1 f_1. (P14)

For the first equality insert D_1f_1-S_1 Lambda_1 f_1 and interchange
the integrals. In the double-layer term f_1 is supported only in the
transverse collar. Its inverse-square kernel is integrable in the
three transverse difference variables across the two walls; the
intersection curve has zero surface measure. Outside that collar
f_1=0; any common-wall patches there cause no derivative-trace term.
Single layers have continuous traces. Thus no jump factor or common
patch term is missing. The second equality uses (P2) throughout the
whole original wall. The p term is exactly P_1 by own reciprocity.

For real phases use (P4b) in THIS calculation and use p_a in the
intermediate plane work. Its own reciprocity gives
int f_i q_i^a=int[f_i partial_nu_i p_a-p_a Lambda_i f_i].
Therefore (P14) holds for each q_i^a,u_i^a,P_i^a with the FULL
incoming correction retained. Taking Re of q_i Z_1 would not prove
this, and is not used.

On the local positive half of Gamma_1, partial_nu1 U_2=q_1.
On the entire exposed portion of Sigma_1 the trace U_2=0. Hence

 int_Sigma2 q_2 Z_1
       =P_1^-+int_(Sigma1^H) U_2 Lambda_1 f_1,
 int_Sigma1 q_1 Z_2
       =P_2^-+int_(Sigma2^H) U_1 Lambda_2 f_2.            (P15)

These are full cross-wall q traces expressed through the actual
fields and sources, including the complete nonlocal hidden response.
Each phase identity has the same evaluated right side. None of the
hidden integrals has been presumed zero.

Also int_Sigma2 q_2 g=P_2^+ and int_Sigma1 q_1 g=P_1^+.
The terms U_j partial_nu_i g vanish by exact local zero trace (P1).
Substituting (P15) in (P13) cancels the ENTIRE hidden Lambda term
on the two sides of its own equation and gives exactly (S14).
This is a completed evaluation, not an unnamed error estimate.

As a sign check before restricting supp h away from H, substitution
of (P14) in (P13) gives the Green integral of U_2 over E union H,
plus int_M1 U_1h plus int_H(U_1-U_2)h. Its U_2 contribution over H
cancels only after the ACTUAL difference is added, yielding
int_G1 U_1h=P_1. The reversed row yields int_G2 U_2h=P_2.
No hidden equality was used in this cancellation.

The leading terms of Section 3 are even in r, so

 P_1,0^+=P_1,0^-=n I_n A_0 R^(n+2)/2+O(R^(n+3)),
 P_2,0^+/-=O(R^(n+3)),
 P_1,1^+=P_1,1^-=n J_n A_1 R^(n+4)/2+O(R^(n+5)),
 P_2,1^+/-=O(R^(n+5)).

Together with (S14) these give both sector vectors and their nonzero
phase determinants. The half-wall odd-r corrections are not zero
in general; they remain inside the exact P_i,b^+/- and include the
actual successor and all forced wall terms.

## 10. Precise failure of the proposed upper-bound implementations

The first implementation used the full own-response two-test
matrix, including the unchanged common K_i p column. Its complete
bilinear and conjugated rows are (S1), and its all-wall complementary
response is (S3). Its high-order source coefficients are exactly
(S5); its complete angular Gram scales are (S4). Thus the incident
column has reproduced the endpoint determinant and its conjugate.
It supplies no independent smallness of its compensating channels.

The distinct implementation paired the TWO outgoing test responses
on their whole common-fluid regions. The full source-work skew is
(S13); its E and H pieces are (P12). Pairing with the ORIGINAL
sources and evaluating the cross traces via (P14)--(P15) cancels
every complete hidden conormal term and leaves precisely (S14).
This retains the endpoint determinant with coefficient one quarter
in each sector. The real-phase correction (P4a)--(P4b) is essential
to this conclusion.

A further source-sensitive positivity attempt keeps the entire
complex local/complementary work instead of discarding its real
part. It is exactly (S10). The real near-field matrices have positive
determinant scale R^(4n+4), while the radiative determinant has
positive scale R^(4n+12). The same complete compensating source
pays both. The annular real matrix is explicitly congruent to two
positive diagonal blocks, so this positivity creates no incompatible
sign. This is a logical audit of matrices calculated on the fixed
original phases, not a physical counterpair construction. It does
not refute every possible actual source-sensitive bound.

The two specific full compensating channel projections are (S15).
The first unpaid implication is an independently derived
det C_R=o(R^(2n+6)), or a strict incompatible coefficient bound,
for this COMPLETE source matrix. Neither discarding the hidden
Lambda term, replacing the conjugate phase by an outgoing real
field, nor replacing the angular response by one point value can
supply it. Those replacements fail at the exact equations printed
above.

All claims remain within this one AUTHOR_UNVERIFIED object. No
native submission, extra measurement, changed wall, analytic wall
assumption, removed resonance, or physical material continuation
has occurred. General N/X/CB/SC and the surviving endpoint remain
OPEN. A separate new source/geometry restriction is required to
continue toward their exclusion.
