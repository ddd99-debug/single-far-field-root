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
