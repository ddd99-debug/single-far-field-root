# Complete source comparison at the original crossing geometry

Stage 20261014T075449Z, author A, controlled round03.
AUTHOR_UNVERIFIED. No fact_submit is authorized or made. This is one
whole attempted comparison, with two evaluated implementations and an
explicit remaining estimate. It does not exclude an original pair.

## 1. Original fields, sources, and domains

Fix k>0 and d in S^2 before choosing the two original CB obstacles.
The incident field is p(x)=exp(ik d.x), with coefficient exactly one.
Each D_i has its original complete smooth one-sided embedded boundary
Gamma_i, connected material and boundary, and connected own exterior
G_i=R^3 minus closure(D_i). Let U_i=p+s_i be the sound-soft fields,
with identical complete complex FF4 far fields F. Only the unbounded
component E of G_1 intersect G_2 is identified: U_1=U_2 there. The
material-to-fluid normal is nu_i and q_i=partial_nu_i U_i.

Put L=Delta+k^2, Phi_k(x)=exp(ik|x|)/(4pi|x|), and S f=Phi_k*f,
so L S=-Id. All source pairings without a bar below are complex
bilinear distributional dualities. The boundary inner product is
<g,h>_i=integral_Gamma_i conjugate(g)h. Let S_R be convolution with
Re Phi_k. By the one-obstacle source formulas in fact edce6d1507222d53,

 W_i=1_(G_i)U_i=p-S mu_i,  L W_i=mu_i,
 mu_i=q_i delta_(Gamma_i).                                  (1.1)

Here W_i is the zero extension, not a Helmholtz field in material.
Fact 4cd51a75ed22d09d, part 6, gives that W=W_1-W_2 is compactly
supported H^1, with L W=mu_-=mu_1-mu_2. Its formulation includes
all bounded common-fluid components. We use no special collar from
edce parts 5--6 and no nested hypothesis from another fact.

For domain accounting let

 O_i=G_i minus closure(E),
 H=(G_1 intersect G_2) minus closure(E),
 M_1=D_2 intersect G_1, M_2=D_1 intersect G_2.

Up to volume-null original walls, G_i=E disjoint union O_i and
O_i=M_i disjoint union H. The field on H is always the respective U_i.
The same convention applies to every auxiliary response below. The
operators are the full outgoing operators of G_i, even when their
input is supported in a small collar.

Use the exact exposed orthogonal closed-curve entrance of ca96da6a801f83a9.
Its arclength is s modulo L_c, curve gamma, tangent T, frame e_1=nu_2,
e_2=nu_1 and nowhere-zero twist tau, with

 T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

The two signed wall graphs are (X,Y)=(t,f_1(s,t)) and
(-f_2(s,t),t), with f_i=O(t^2). The material sides and the exposed
common quadrant remain the actual ones. Shrink a fixed tube so it has
only these two original sheets. On either sheet in this tube the trace
of BOTH W_i is zero: in the other material this follows from zero
extension; on its other half it follows by continuity from the actual
common quadrant. Thus

 W_1=W_2=0 on (Gamma_1 union Gamma_2) intersect tube.          (1.2)

This is a local trace assertion, not equality of fields on any hidden
common fluid and not material continuation.

For the geometric coefficients put a_g=[t^2]f_1, e_g=[t^2]f_2,
u=([t^3]f_1+[t^3]f_2)/tau, psi(s)=integral_0^s u,
w=exp(2psi), rho_j=w^j/tau, and

 h_j(s)=sqrt(|tau(0)|/|tau(s)|)exp(-(j+1)psi(s)).

The retained D0 entrance has psi(L_c)=0. In the unchanged source
interface file its geometric letters a,e mean a_g,e_g here; they are
not the ambient multipliers a,b below. Its period L means L_c here.

After one constant unit rotation, the actual real and imaginary phases
have distinct positive even origins n<m, leading amplitudes alpha h_n
and beta h_m, with alpha>0, beta real nonzero. Define

 a_i=Re(exp(-i phi)q_i), b_i=Im(exp(-i phi)q_i),
 sigma_j=(-1)^(j/2), lambda=-sigma_n sigma_m, omega=(1,lambda),
 N=n+m, Delta=m-n,
 sigma_R=a_1 delta_Gamma1-a_2 delta_Gamma2,
 sigma_I=b_1 delta_Gamma1-b_2 delta_Gamma2,
 nu_I=b_2 delta_Gamma2, sigma_I^lambda=sigma_I+(1-lambda)nu_I.

The same letters a,b without a subscript mean mathematical ambient
multipliers, not these conormals. Fix real smooth periodic A,B and a
smooth even nonnegative compact radial cutoff chi, equal to one near zero. Set

 a=chi(r/epsilon)A(s), b=chi(r/epsilon)B(s).

All formulas hold at each fixed positive epsilon. In the physical
consumer, A=c I_R, B=c J_nm, c=(h_n h_m |tau|)^(-1/2), with the entire
original primitive definitions in SOURCE_INTERFACE.md. That unchanged
file is included in this round's source index. Its old A07 rational
collapse remains unaccepted; no step below assumes it.

## 2. Exact full-response factorization on the actual source column

Fix any constant real vector z. Let

 T_z=partial_z-ik(d.z), v_(i,z)=T_z U_i,
 f_(i,z)=(z.nu_i)q_i.

The plane is annihilated, so v_(i,z) is outgoing and has FF4 column
ik[z.(theta-d)]F(theta). No additional illumination is used. Let P_i be
the full outgoing Poisson map on G_i, Lambda_i its material-normal
Dirichlet-to-Neumann map, and G_i^out the full Dirichlet Green kernel
normalized by L_x G_i^out(x,y)=-delta_y. For any real compact smooth h,

 Z_(i,z)[h]=-P_i(h f_(i,z)),
 Y_(i,z)[h]=Z_(i,z)[h]+h v_(i,z),
 L Y_(i,z)[h]=C_h v_(i,z), Y_(i,z)[h]|Gamma_i=0,
 C_h=2grad h.grad+Delta h,
 y_(i,z)[h]=partial_nu_i Y_(i,z)[h].                         (2.1)

The exact whole-wall flux is

 y_(i,z)[h]=h Lambda_i f_(i,z)-Lambda_i(h f_(i,z))
                              +(partial_nu_i h)f_(i,z).     (2.2)

Define its corrected source by

 eta_(i,z)[h]=y_(i,z)[h]+q_i partial_z h
                                  -2(partial_nu_i h)f_(i,z)
             =q_i z_T.grad_Gamma_i h-[Lambda_i,h]f_(i,z).  (2.3)

In particular eta depends only on h|Gamma_i. This cancellation pays,
rather than discards, the normal-extension terms. Lambda_i(h f) has a
full-wall response even where h=0. In the vector version for an
orthonormal basis z_1,z_2,z_3,

 eta_i[h]=q_i grad_Gamma_i h-[Lambda_i,h](nu_i q_i),          (2.4)

where the boundary operator acts on Cartesian components.

Write Z^0 for zero extension of Z through its own material. The entire
source identity, valid in distributions on R^3, is

 T_z S(h mu_i)=Z_(i,z)^0[h]
                       +S(eta_(i,z)[h] delta_Gamma_i).     (2.5)

Here is a direct verification including every surface term. Since
W_i has zero trace, T_z W_i=1_Gi v_(i,z). Differentiating this latter
piecewise field gives the surface term nu_i f_(i,z) delta_Gamma_i.
Consequently

 C_h(T_z W_i)=1_Gi C_h v_(i,z)
                    +2(partial_nu_i h)f_(i,z)delta_Gamma_i.

The zero trace of Y gives
L Y^0=1_Gi C_h v+y delta_Gamma_i. Subtract L(h T_zW_i), and use
h T_zmu_i=T_z(hmu_i)-(partial_z h)mu_i. The result is

 L Z^0=-T_z(hmu_i)+eta delta_Gamma_i.

Both sides of (2.5) are outgoing; applying the full-space outgoing
inverse -S, or comparing their equations and their entire homogeneous
outgoing difference, proves (2.5). No layer is inverted in a material.
The zero-extension identity is valid for a nonzero trace of Z: its
normal derivative distribution, including the dipole jump, is exactly
what the displayed equation records.

Subtracting i=2 from i=1 gives the complete relative-source relation

 T_z S(h mu_-)=Z_(1,z)^0[h]-Z_(2,z)^0[h]
                  +S(eta_(1,z)[h]delta_Gamma1
                             -eta_(2,z)[h]delta_Gamma2).   (2.6)

Using 1,-lambda instead gives the extra (1-lambda) wall-2 column in
BOTH Z and eta. Taking real or imaginary original phases does not mean
commuting conjugation through an outgoing map. The q_i column above
annihilates its incident plane. The conjugate source column has an
additional entire incident field; its derivative need not be outgoing.
Section 5 includes the resulting full normal-source correction before
using the real and imaginary columns. It is determined by the actual
p,F and own exterior, not an additional measured incoming wave.

For H_i=(Lambda_i+Lambda_i*)/2 the assigned scalar and its trace over
translations are

 A_epsilon=-2 sum_i omega_i Im<a f_(i,d),H_i(b f_(i,d))>_i,
 A_epsilon^tr=-2 sum_(i,r)omega_i Im<a f_(i,z_r),
                                      H_i(b f_(i,z_r))>_i.

They factor EXACTLY through the sources in (2.3):

 A_epsilon=sum_i omega_i Im integral_Gamma_i
       [a conjugate(f_(i,d))eta_(i,d)[b]
                            -b conjugate(f_(i,d))eta_(i,d)[a]],
 A_epsilon^tr=sum_i omega_i Im integral_Gamma_i
       [a conjugate(q_i)nu_i.eta_i[b]
                            -b conjugate(q_i)nu_i.eta_i[a]]. (2.7)

Indeed -2 Im<x,H_i y>=-Im(<x,Lambda_i y>-<y,Lambda_i x>).
Insert (2.2). The h Lambda_i f terms cancel in the skew; all remaining
normal- and tangential-multiplier terms in the scalar version are real
because conjugate(f)q=(z.nu)|q|^2. In the trace version the tangential
term vanishes pointwise, since nu.grad_Gamma h=0. This proves (2.7)
without any approximation to Lambda_i.

For completeness, let V_(i,z)[a]=P_i(a conjugate(f_(i,z))). Bilinear
outgoing Green, with inner fluid normal -nu_i, gives

 integral_Gamma_i a conjugate(f_(i,z))y_(i,z)[b]
                =-integral_Gi V_(i,z)[a] C_b v_(i,z).       (2.8)

The outer outgoing-outgoing term is zero. Thus (2.7) is precisely the
complete response of (2.3)/(T2) in A02, now factored through a specified
whole-wall source eta. It is not an equality of Green kernels.

## 3. The complete actual-source gluing defect

Suppress z in this section. For x in E, exact Green representation of
(2.1) gives

 Y_1[h](x)-Y_2[h](x)
 =-integral_E (G_1^out-G_2^out)(x,y) C_h v(y)dy
  -integral_O1 G_1^out(x,y) C_h v_1(y)dy
  +integral_O2 G_2^out(x,y) C_h v_2(y)dy.                   (3.1)

This identity applies only to this actual source. It asks for no
equality of G_1^out and G_2^out on arbitrary columns. It follows by
splitting each own-domain integral, not by moving a field through
material. Where O_i includes H, the integrand uses its own v_i.
If the chosen small tube misses H, its direct forcing integral is
zero there because of support; H still enters the FULL Green response.

The source form of the selected scalar has the corresponding exact
split. Set D[a]=V_1[a]+lambda V_2[a] on E. Then

 A_epsilon=-Im{ integral_E [D[a]C_b v-D[b]C_a v]
   +integral_O1[V_1[a]C_b v_1-V_1[b]C_a v_1]
   +lambda integral_O2[V_2[a]C_b v_2-V_2[b]C_a v_2] }.       (3.2)

For the trace, sum (3.2) over r with their actual v_(i,z_r).
At lambda=-1 this selected own-response expression contains V_1-V_2.
This is different from the original B source signs (1,-lambda), whose
imaginary source is then a SUM. Those two sign arrays must not be
identified. Since V_i[a]=-Z_i[a] for the conjugate-trace Poisson
column, its source factorization is the corrected version (5.0),(5.3),
with P_I replaced by P_sharp and source signs (1,lambda). The full
incident-column normal correction remains. It does not set D[a] to zero. The
extra sum column of the original B is retained separately in Section 5.

All cutoff derivatives are retained by the explicit formula below.
In the tube put H_t=1-xX-yY, D_s=partial_s-tau(-Y partial_X+X partial_Y),
b_t=D_s(xX+yY). For h=chi(r/epsilon)A(s),

 C_h v=2chi A' H_t^-2 D_s v
       +chi[A''H_t^-2+A' b_t/H_t^3]v
       +2A chi'/epsilon partial_r v
       +A[chi''/epsilon^2+(chi'/epsilon)
                            (1/r-(xX+yY)/(r H_t))]v.       (3.3)

The expression is smooth at r=0 because chi is constant there.
The first line is the longitudinal source and the second is the entire
annular source. For A=c I_R, with c'/c=(N+2)u/2,

 A'=c[I_R'+(N+2)u I_R/2],
 A''=c[I_R''+(N+2)u I_R'
                    +((N+2)u'/2+(N+2)^2 u^2/4)I_R],       (3.4)

and similarly for B=c J_nm. The exact original derivatives are
I_R'=rho_1 R and J_nm'=rho_2[(D9/2)Q5+12D1 Q7]. No lower source in
Q5,Q7 is omitted; SOURCE_INTERFACE gives their full prescriptions.

The kernels and maps in (2.1)--(3.2) are exact. Hence their low
frequencies, smooth global kernels, resonances of interior layer
representations, and whole-wall complementary responses are included
without a symbolic remainder convention. No term has been dropped
because its input cutoff vanishes on a complementary wall.

## 4. A direct check of the attempted source-nullity shortcut

One possible way to kill the last two terms of (3.1) would be to choose
an ambient extension of h that makes ALL three actual translation
forcings vanish in an original own-fluid sector adjacent to the curve.
The following finite-jet calculation shows the cost of that proposal.
It is an internal diagnosis, not a general refutation of a response bound.

Suppose C_h v_(i,z_r)=0 there for r=1,2,3, for one smooth real h. Write
h=h_0(s)+h_X(s)X+h_Y(s)Y+h_2(s,X,Y)+O(r^3), where h_2 is homogeneous
quadratic. The actual leading phase is alpha h_n(s) Im(X+iY)^n.
The leading vector V=(v_(i,z_1),v_(i,z_2),v_(i,z_3)), identified in
Euclidean coordinates, is

 V=alpha n h_n r^(n-1) E_n(theta)+O(r^n),
 E_n=e_1 sin((n-1)theta)+e_2 cos((n-1)theta).

The plane-annihilator's -ikd U term first occurs at degree n and does
not alter this leading expression. At degree n-2, C_h V is twice the
transverse Hessian of the nonzero harmonic polynomial applied to
(h_X,h_Y). Its determinant is negative and nonzero for r>0. Vanishing
on an open sector therefore gives h_X=h_Y=0 along the curve.

Let J E_n=-e_1 cos((n-1)theta)+e_2 sin((n-1)theta). Applying the
actual tube derivative to the leading vector gives

 D_s(h_n E_n)=h_n' E_n+n tau h_n J E_n
              -h_n T[x sin((n-1)theta)+y cos((n-1)theta)].

Thus the degree n-1 coefficient of C_h V contains the perpendicular
normal-plane term 2 alpha n^2 tau h_n h_0' r^(n-1) J E_n.
The h_0'' and amplitude terms are multiples of E_n; the curvature term
is in the T direction. None has a J E_n component under full-circle
angular projection. This projection is legitimate after the polynomial
identity on the open fluid sector has been obtained; it is NOT PDE
continuation into material.

The quadratic extension h_2 also cannot cancel this projection. For
even n>=4, its radial part gives a multiple of E_n and its harmonic
quadratic parts give angular frequency n-3, orthogonal to n-1.
For n=2 write h_2=A_2 X^2+B_2 XY+C_2 Y^2. Apart from the common
nonzero phase amplitude, its contribution on the vector (Y,X) is

 (2B_2 X+(2A_2+6C_2)Y,
                    (6A_2+2C_2)X+2B_2 Y).

Its angular pairing with (-X,Y) is zero. This checks the exceptional
lowest degree explicitly. All neglected metric and source terms raise
transverse degree, since h_X=h_Y=0. Consequently the J E_n projection
of the complete identity gives

                         tau h_0'=0.

As tau is nowhere zero, h_0 is constant. For either based assigned
trace c I_R or c J_nm, its value at the marked origin is zero; a constant
trace therefore means I_R=0 or J_nm=0 identically. There is no given
hypothesis asserting these vanishings. This calculation prevents a
source-free extension shortcut for the trace test. It does NOT prove
that a nonzero forcing has a nonzero paired response, or that Y_1-Y_2
cannot vanish on E by a complete nonradiating cancellation.

## 5. Full cross-wall B expressed through the actual Y and flux sources

This is the complete comparison, not only a resolvent identity. Define

 w_R=Re(exp(-i phi)(W_1-W_2)),
 H_lambda[h]=S(h sigma_I^lambda),
 u_i^I=Im(exp(-i phi)U_i).

The outgoing phase-column extension must be distinguished from the
derivative of u_i^I. Define, componentwise,

 f_(i,z)^I=(z.nu_i)b_i, v_(i,z)^I=P_i f_(i,z)^I,
 Z_(i,z)^I[h]=-P_i(h f_(i,z)^I),
 Y_(i,z)^I[h]=Z_(i,z)^I[h]+h v_(i,z)^I,
 eta_i^I[h]=b_i grad_Gamma_i h-[Lambda_i,h](nu_i b_i).

Thus these Y are full outgoing own-exterior responses, and
L Y_(i,z)^I=C_h v_(i,z)^I. They are complex-linear combinations of
the original q column and its conjugate-trace Poisson column: the
latter is precisely V_i[h]=P_i(h conjugate(f_i)) from (2.8).
It is not permissible to replace v_i^I by T u_i^I in this definition.

Here is the complete correction. Define the actual common entire fields

 P_sharp=conjugate(p)-i beta_k integral_S2
                           exp(-ik theta.x)conjugate(F(theta))dtheta,
 P_I=(exp(-i phi)p-exp(i phi)P_sharp)/(2i), beta_k=k/(8pi^2).

Section 7 derives S(b_i delta_Gamma_i)=P_I-W_i^I directly from the
physical source. Put

 E_(i,z)^I=T_z u_i^I-v_(i,z)^I
          =T_z P_I-P_i(T_z P_I|Gamma_i),
 r_(i,z)^I=partial_nu_i(T_z P_I)-Lambda_i(T_z P_I|Gamma_i),
 widehat_eta_i^I[h]=eta_i^I[h]+h r_i^I.                    (5.0)

E_i^I has zero Dirichlet trace but is generally not outgoing. The
compact product h E_i^I is outgoing in the trivial sense that it
vanishes outside a ball. Its normal derivative is h r_i^I, which
cannot be discarded. In particular the full corrected source uses
the complete fixed own map on the explicitly specified incident field

 T_z P_sharp=-2ik(d.z)conjugate(p)
       -beta_k k integral_S2 z.(theta+d)
                          exp(-ik theta.x)conjugate(F(theta))dtheta,
 T_z P_I=-(exp(i phi)/(2i))T_z P_sharp.

These are mathematical tests built from the original complete column.
No equality of their two scattering responses is presumed. The local
complete normal trace pays this correction without introducing an
unknown incident column. If H_i^curv=div_Gamma_i nu_i, define

 C_i rho=grad_Gamma_i rho-H_i^curv nu_i rho-ik d rho
                                           -Lambda_i(nu_i rho).

Differentiating the zero Dirichlet trace of u_i^I and using L u_i^I=0
on its own fluid gives
partial_nu_i(T u_i^I)=grad_Gamma_i b_i-H_i^curv nu_i b_i-ik d b_i.
It follows that r_i^I=C_i b_i and, with every term retained,

       widehat_eta_i^I[h]=C_i(h b_i).                      (5.0a)

In contrast C_i q_i=0 for the original complex physical column, so
C_i(h q_i)=eta_i[h] in (2.4). This distinction is necessary: replacing
b_i in the zero identity C_i q_i=0 would silently drop r_i^I.
In (5.0a) the unweighted h Lambda_i(nu_i b_i) terms cancel exactly;
the remaining map Lambda_i(h nu_i b_i) is the full weighted response.
Define the full zero-extended and corrected-source combinations

 Y_lambda^I[h]^0=Y_1^I[h]^0-lambda Y_2^I[h]^0,
 v_lambda^I=1_G1 v_1^I-lambda 1_G2 v_2^I,
 widehat_eta_lambda^I[h]=widehat_eta_1^I[h]delta_Gamma1
                         -lambda widehat_eta_2^I[h]delta_Gamma2.

Let the complex bilinear original source form be

 B_epsilon^+=<a sigma_R,S(b sigma_I^lambda)>
                               -<b sigma_R,S(a sigma_I^lambda)>.

The original real-kernel B_epsilon is Re B_epsilon^+. The full equality
is

 B_epsilon=Re { 2 integral_R3 w_R
       [grad a.Y_lambda^I[b]^0-grad b.Y_lambda^I[a]^0]
   +2 integral_R3 w_R
       [grad a.S widehat_eta_lambda^I[b]
                              -grad b.S widehat_eta_lambda^I[a]]
   -2 integral_R3 w_R (b grad a-a grad b).v_lambda^I
   +integral_R3 w_R
       [(Delta a+2ik d.grad a)H_lambda[b]
                   -(Delta b+2ik d.grad b)H_lambda[a]] }.   (5.1)

Every source, field, multiplier and domain in this formula is fixed by
the original pair and the selected tests. There is no unspecified
operator defect. In particular the entire boundary flux correction is
widehat_eta_i^I=b_i grad_Gamma h-[Lambda_i,h](nu_i b_i)+h r_i^I,
including the entire-source correction (5.0), and its layer potential
in the second line uses the WHOLE original wall, not only the input
support. Y_lambda^I is the actual full response of the two own domains.
The third and fourth lines are indispensable local/volume defects.

Here is a derivation that avoids products of colliding surface
 distributions. Since L w_R=sigma_R and w_R is compact H^1,

 <a sigma_R,H_lambda[b]>
 =-<a w_R,b sigma_I^lambda>
                         -integral_R3 H_lambda[b] C_a w_R.

The first term cancels with the swapped a,b term. Integration by parts
for the first-order commutator C_a gives, exactly,

 B_epsilon^+=integral_R3 w_R
                         [C_a H_lambda[b]-C_b H_lambda[a]]. (5.2)

All factors in the remaining volume integrals are locally H^1 or L^2;
only smooth multipliers are differentiated. The surface duality in the
canceling term uses the continuous trace of W_i. Thus no transversality
assumption is needed at other intersections of the complete walls.
To obtain the phase version of (2.5), apply its distributional proof
to W_i^I and T_z u_i^I. The resulting zero-trace correction is
Y_i^I+h E_i^I, with normal flux y_i^I+h r_i^I. The compact h E term
cancels from Z=Y-h v, while h r_i^I remains in the source. Therefore,
with the signs (1,-lambda), the exact formula is

 grad H_lambda[h]-ikd H_lambda[h]
     =Y_lambda^I[h]^0-h v_lambda^I
                                  +S widehat_eta_lambda^I[h]. (5.3)

Inserting (5.3) into (5.2) proves every term and sign of (5.1).

There is a direct Calderon check on the entire corrected source. For
any smooth scalar rho on the single original wall, put
Z_rho=-P_i(nu_i rho), componentwise. Distributionally,

 T S(rho delta_Gamma_i)=Z_rho^0+S(C_i rho delta_Gamma_i).    (5.3a)

Indeed the z component of T(rho delta_Gamma) is
[z_T.grad_Gamma rho-H^curv(z.nu)rho-ik(d.z)rho]delta_Gamma
+div(nu(z.nu)rho delta_Gamma). The zero-extended Z_rho component has
L Z_rho^0=-Lambda_i((z.nu)rho)delta_Gamma
-div(nu(z.nu)rho delta_Gamma). Subtracting the displayed surface
source and using L S=-Id proves (5.3a). This derivation uses neither
a boundary symbol nor any full Green-kernel equality. It shows that
the complete comparison is an exact source factorization; its
existence alone is not an additional physical constraint.

The SAME corrected operator gives a direct comparison with the selected
own-wall Hermitian trace. With the real phase densities a_i,b_i,

 A_epsilon^tr=2 Re sum_i omega_i integral_Gamma_i
     [a a_i nu_i.C_i(b b_i)-b a_i nu_i.C_i(a b_i)].         (5.3b)

To verify the normalization, H_i has a real symmetric kernel, so
A_epsilon^tr=-2 sum_i omega_i[<a a_i nu_i,H_i(b b_i nu_i)>
-<b a_i nu_i,H_i(a b_i nu_i)>], with real bilinear pairings.
In the displayed C_i expression its tangential-gradient term has zero
normal contraction. Its curvature and -ikd terms cancel in the a,b
skew because both multiply a b a_i b_i. The remaining Lambda_i terms
have exactly the real part and sign just displayed, proving (5.3b).
The h r_i^I term of (5.0) also cancels in THIS same-wall skew, again
by a b=b a. It does not cancel in the source potentials of (5.1), where
the two multiplier arguments are different. This is why the original
Hermitian test did not display that phase correction explicitly,
whereas a complete cross-wall source factorization must retain it.

Equations (5.1) and (5.3b) express both requested objects through the
same full C_i(h b_i) columns. They use different complete volume and
wall pairings of those columns. No equality or inequality between the
two pairings follows merely by naming their common column.

It also gives an exact nullity test for the proposed correction. On
this connected material, ker C_i=span_C{q_i} among smooth densities.
For if C_i rho=0, (5.3a) implies T_z S(rho delta_Gamma_i)=0 for all
three z in D_i. Hence grad(exp(-ik d.x)S rho)=0 throughout connected
D_i, so S rho=c p there for a single complex scalar c. The potential
S(rho-c q_i) is then zero in D_i, has continuous zero boundary trace,
and is outgoing and homogeneous in G_i. The full exterior uniqueness
from edce6d1507222d53 makes it zero in G_i too. Its distributional
equation now gives rho=c q_i. Conversely C_i q_i=0 was proved above.
This argument retains every possible interior layer kernel: it uses
the WHOLE material identity, not an inversion of its boundary trace.
Only the specified layer potential and the entire plane are evaluated
in D_i; no physical U_i is treated as a Helmholtz field through material.

For the actual physical column, therefore,

        eta_i[h]=0 on the COMPLETE wall implies h q_i=c q_i.

The nonzero set of q_i is dense. This follows, for example, from the
explicit ONE-OBSTACLE patch-source conclusion in part 4 of verified
ccec61f8b1a236b2: on every nonempty wall patch the actual q_i^2 row
has real rank two. No nested consequence of that fact is used.
Continuity gives h=c on the whole wall. When h is supported in the
shrinking tube and the complete wall has a nonempty open complement,
c=0. Thus deleting the entire eta correction is possible only for a
zero wall multiplier in this class. This is an actual-source nullity
result, not a lower bound for the cross-wall skew or for any radiation
norm. A nonzero eta may still have cancellations in (5.1).

There is also an exact domain version before moving derivatives. If
H_j^I[h]=S(h b_j delta_Gamma_j), the individual block is

 B_(ij)^+=-integral_Gi
                 [H_j^I[b] C_a u_i^R-H_j^I[a] C_b u_i^R],   (5.4)

where u_i^R=Re(exp(-i phi)U_i). To prove it, apply L to the compact
zero extension a W_i^R. The interior source term is
-integral_Gamma_j ab W_i^R b_j and cancels after swapping the weights.
Sum (5.4) with the original signs. The common E integrals cancel
because they contain the SAME global H_lambda and actual common u^R:

 B_epsilon^+=-integral_O1[H_lambda[b]C_a u_1^R
                                      -H_lambda[a]C_b u_1^R]
             +integral_O2[H_lambda[b]C_a u_2^R
                                      -H_lambda[a]C_b u_2^R]. (5.5)

Thus the cross-source skew is paid by the full filled-fluid source
work. The hidden contribution, if present, is the same expression on
H with u_1^R-u_2^R; it is not set to zero. Equations (5.1) and (5.5)
are two exact forms of the same complete comparison.

At lambda=-1 all H,Y,v,widehat_eta combinations in (5.1) are SUM combinations.
Specifically each equals its relative combination plus twice the wall-2
column. For H this is H_rel[h]+2 S(h nu_I). The whole extra source,
its outgoing response, boundary correction and h r_i^I term remain. This is not
the sign array (1,lambda) of the own-response scalar (2.7).

Evaluation of the apparent radiation/plane term is also exact. Taking
real parts in (5.3) gives

 Re(grad H-ikdH)=grad Re H+k d Im H.

Its additional k d Im H contribution in the first two response lines
of (5.1), together with the local v term, cancels the real part of
2ik(d.grad a)H in the last line. The retained result is (5.2) with
S replaced by S_R. Therefore this use of the three outgoing derivatives
does not leave a positive radiation term in the real cross-source
skew. No claim that the sum source is nonradiating was used in this
cancellation.

There is a closely related warning about the translation factorization.
For a real orthonormal basis, T_z^t=-partial_z-ik(d.z) is the BILINEAR
transpose, and sum_r T_(z_r)^t T_(z_r)=-L. Its Hermitian adjoint instead
satisfies T_z*=-T_z and

 sum_r T_(z_r)*T_(z_r)=-Delta+2ik partial_d+k^2.

The two expressions differ. Replacing the first by a positive Hermitian
square would change both the bulk source and the exact forward term.
Equations (5.1)--(5.3) make that defect visible on the actual fields.

## 6. Which coefficient is carried by this complete defect

The requested original source scalar has the fixed normalization

 B_epsilon/[epsilon^(N+2)log(epsilon_0/epsilon)]
 -> (C_nm sigma_n/pi) integral h_n h_m tau Omega ds,
 C_nm=alpha beta n m M_n M_m,
 M_j=integral_R chi(t)t^j dt, Omega=A B'-B A'.                (6.1)

This is the original cross-wall coefficient, not another coefficient
of the diagonal Hermitian operator. Its source moments can be checked
from the accepted conormal entrance:

 q_1[j]=H j h_j t^(j-1)(1+[x/2-(j+1)e_g]t)+O(t^(j+1)),
 q_2[j]=-H j sigma_j h_j t^(j-1)
                         (1+[y/2+(j+1)a_g]t)+O(t^(j+1)).

Here (j,H)=(n,alpha) for the actual real phase and (m,beta) for
the actual imaginary phase.

Including the full surface Jacobians, each cutoff source has moment
H j h_j M_j epsilon^(j+1)(c_ij+v_ij.grad), where the dipoles for the
combined sources are e_1+sigma_n e_2 and e_1-sigma_n e_2. They are
orthogonal, with first skew derivative 4 sigma_n tau. The mixed Hessian
of 1/(4pi|gamma(s)-gamma(s')|) supplies
Id/(4pi|s-s'|^3); its chord-normal term is only O(|s-s'|^-1).
The multiplier skew contributes (s'-s)Omega. Both signs of s'-s then
give (6.1). The scalar first moments, the smooth part of the Helmholtz
kernel and separated pieces contribute at the finite epsilon^(N+2)
scale. Near |s-s'|=O(epsilon), rescaling and the odd longitudinal skew
give that same finite order. In the intermediate region the next
moments have two additional epsilon powers; midpoint odd cancellation
bounds their integral by
O(epsilon^(N+4) integral_epsilon^h0 h^-3 dh)=O(epsilon^(N+2)).
These are finite Taylor estimates on the unchanged fields.

For clarity the complete block allocation is

 diagonal wall 1: (C_nm/(4pi)) integral W_nm Omega,
 signed diagonal wall 2: its negative,
 each signed cross block: (C_nm sigma_n/(2pi))
                                      integral h_n h_m tau Omega,
 W_nm=h_n h_m'-h_n' h_m=-Delta u h_n h_m.                   (6.2)

Thus BOTH cross blocks, and no signed diagonal logarithm, are carried
by the full response/flux/local defect in (5.1). For the relative and
extra sources separately their logarithmic coefficients are

 B_rel: C_nm/(4pi) integral h_n h_m Omega
               [-Delta u(1+sigma_n sigma_m)+2tau(sigma_n-sigma_m)],
 E_sum: C_nm/(4pi) integral h_n h_m Omega
                                      [-lambda Delta u+2sigma_m tau],
 B=B_rel+(1-lambda)E_sum.                                 (6.3)

When lambda=-1, the u terms cancel between B_rel and twice E_sum.
Keeping only the relative source would therefore give the wrong
coefficient even at the fixed logarithmic scale.

The unweighted Fourier sphere column of nu_I is
-[exp(-i phi)F(theta)-exp(i phi)conjugate(F(-theta))]/(2i).
The column of sigma_I is zero because it equals L of a compact real
relative field. Weighted columns are not assigned these unweighted
values. Equations (5.1)--(5.3) retain their actual outgoing responses.

For A=c I_R and B=c J_nm, the derivatives of c cancel in Omega and
periodic integration gives

 integral h_n h_m tau Omega=-2 sign(tau) p_nm,
 p_nm=integral_0^L_c I_R' J_nm,
 J_nm=(D9/2)J5+12D1 T7.                                  (6.4)

Consequently (5.1) is a complete source/response representation of the
same p_nm. It has not established a second sign or equality for it.
The source work on the right is evaluated at the logarithmic scale by
(6.1)--(6.4); its value is not zero just because it is a difference of
two complete own-fluid responses.

## 7. Different test: the complete physical relative and sum source rows

The next test uses the original full physical source as one slot, instead
of two auxiliary Dirichlet responses. It includes the original plane
and the common complex far field explicitly. It is therefore a different
actual-source pairing, not another local coefficient of (2.7).

Put gamma_k=k/(16pi^2), beta_k=2gamma_k, and define the entire Helmholtz
field

 P_sharp(x)=conjugate(p(x))
        -i beta_k integral_S2 exp(-ik theta.x)conjugate(F(theta))dtheta.
                                                                  (7.1)

The exact full source equations imply

 S mu_i=p-W_i,       S conjugate(mu_i)=P_sharp-conjugate(W_i).       (7.2)

To check the second identity without reversing the radiation condition,
write K=Im Phi_k. Direct spherical integration gives
K(x)=gamma_k integral_S2 exp(ik theta.x)dtheta. Since the actual source
has Fourier sphere column widehat(mu_i)(k theta)=-F(theta),

 K*conjugate(mu_i)=-gamma_k integral_S2
                               exp(-ik theta.x)conjugate(F(theta)).

Now S conjugate(mu_i)=conjugate(S mu_i)+2i K*conjugate(mu_i), proving
(7.1)--(7.2) with all outgoing compensation present.

Let rho be any of the actual weighted original columns used here:
h q_j delta_Gamma_j, h a_j delta_Gamma_j, h b_j delta_Gamma_j, or their
specified relative/sum combinations, with h supported in the fixed
exposed tube. Write F_rho(theta)=widehat(rho)(k theta), the outgoing FF4
column of S rho. By (1.2), (7.2), and symmetry of the full outgoing
single-layer kernel, for EACH i=1,2,

 <conjugate(mu_i),S rho>
     =<rho,P_sharp>
     =F_rho(d)-i beta_k integral_S2 F_rho conjugate(F),
 <mu_i,S rho>=<rho,p>=F_rho(-d).                            (7.3)

Thus the complete relative row is zero and the sum row is twice the
same printed physical source functional. No full Green kernel, all
incident directions, or equality of auxiliary response columns is
inferred from this one actual row. Both complete original mu_i appear
in its first slot, including their entire complementary walls.

The phase version exposes exactly what this does to the intended skew.
Let mu_i^R=a_i delta_Gamma_i and mu_i^I=b_i delta_Gamma_i, and define

 P_R=(exp(-i phi)p+exp(i phi)P_sharp)/2,
 P_I=(exp(-i phi)p-exp(i phi)P_sharp)/(2i).

These are specified ENTIRE complex Helmholtz fields, not additional
physical incident data. Their complete source formulas are

 S mu_i^R=P_R-W_i^R, S mu_i^I=P_I-W_i^I,
 S sigma_R=-w_R, S sigma_I=-w_I,
 S sigma_I^lambda=(1-lambda)P_I-(W_1^I-lambda W_2^I).        (7.4)

On the local wall tube all W_i traces in these equations vanish. For
any test h supported there, in particular h=ab, one therefore has

 <sigma_R,S(h sigma_I^lambda)>=0,
 <mu_1^R+mu_2^R,S(h sigma_I^lambda)>
                                      =2<h sigma_I^lambda,P_R>.   (7.5)

At lambda=-1, S sigma_I^lambda has the full 2P_I local source value.
It is not set to zero. Formula (7.5) is the paid action of the actual
sum source as well as the relative source.

Here is the evaluation of this attempted additional constraint. Set
h=ab and antisymmetrize the two weights. The relative row stays zero.
The ENTIRE plane-plus-radiation term in the sum row is
2<ab sigma_I^lambda,P_R>; it cancels exactly because ab=ba. In more
explicit operator terms, the relative row yields only

 B_epsilon^+=<sigma_R,
               ([a,S]b-[b,S]a)sigma_I^lambda>,
 [a,S]=-S C_a S.                                         (7.6)

The commutator identity follows by applying L to [a,S]:
L[a,S]=C_a S, then using the outgoing inverse -S. Equation (7.6)
is exactly (5.2), including its bulk defect. It gives no second sign,
zero, or bound for (5.1). The attempted unweighted physical sum row is
therefore dependent for this antisymmetric consumer. This is a proved
cancellation inside this author argument, not a claim that every
possible weighted actual-source pairing is dependent.

For an additional check, the compact cutoff source satisfies
L(h w_R)=h sigma_R+C_h w_R. Pairing this COMPLETE source with either
entire field P_R or P_I gives zero. Its surface contribution is canceled
by its bulk commutator contribution. Using only h sigma_R in that
entire-field pairing would delete precisely the source that appears in
(5.2) and would create a false new restriction.

## 8. Actual bounds tried, their normalization, and the remaining consumer

The identities above are evaluated at fixed geometry and frequency.
A basic full-resolvent continuity estimate can bound B, but it is not
strong enough at the requested scale. Here is its actual-source size,
without prescribing a free wall density. On a smooth wall chart the
leading cutoff density of phase j is

 chi(t/epsilon)t^(j-1) times a fixed smooth longitudinal amplitude,

with j positive even. Its H^(-1/2) norm is O(epsilon^j). To verify the
scale, put phi_j(t)=chi(t)t^(j-1); its Fourier transform is odd at zero,
with hat(phi_j)(z)=O(z). The squared norm in local coordinates is bounded
by a constant times

 epsilon^(2j) integral_R (epsilon^2+z^2)^(-1/2)
                                          |hat(phi_j)(z)|^2 dz,

after the transverse rescaling, with rapidly decreasing longitudinal
Fourier coefficients integrated as well. The integral is uniformly
bounded. The next even Taylor profile has norm
O(epsilon^(j+1) sqrt(log(1/epsilon))), so it does not change that bound.
Fixed smooth chart changes preserve the norm with constants independent
of epsilon. The adjoint of the trace map transfers this bound to
H^(-1)(R^3) for the actual surface measure.

For compact source supports in this fixed tube, the full free S_R maps
H^(-1) compact sources to H^1 on a fixed enclosing neighborhood with a
fixed bound. One direct local proof splits its kernel into the Newton
singularity and a smoother compactly truncated remainder. The Newton
high-frequency multiplier has order -2; the low-frequency contribution
on two fixed compact sets has a smooth kernel. The remainder begins
with O(|x-y|) at the diagonal and has two further orders of smoothing.
This proves the stated local mapping bound without a real-frequency
interior inverse or deletion of a low-frequency contribution. Applying
it to the two actual phases gives

                       |B_epsilon|<=C epsilon^(n+m).       (8.1)

The constant depends on the complete original fields, fixed geometry,
cutoff and A,B. This is an actual bound. Dividing it by the target
normalization epsilon^(N+2)log(epsilon_0/epsilon) loses two powers.
It neither determines nor bounds p_nm usefully against R_nm. Calling
(8.1) a logarithmic-scale control would be incorrect.

A second, sharper-looking attempt uses outgoing data of the actual
auxiliary responses. It also identifies precisely what is missing.
For the phase-j Poisson solution Z_(i,z)^j[h], its FF4 kernel as a
function of the boundary variable is smooth on the complete smooth
wall, for fixed geometry and frequency. This follows directly from
Green representation and the full smooth-wall outgoing problem: for
each theta its source is the smooth plane exp(-ik theta.y), and the
same boundary regularity applies to every theta derivative on the
compact sphere. More explicitly, reciprocity Lambda_i^t=Lambda_i and
the exterior representation P_i g=D_i g-S_i Lambda_i g give

 K_i^infty(theta,y)=partial_nu_i exp(-ik theta.y)
                              -Lambda_i(exp(-ik theta.y)|Gamma_i),
 F_(P_i g)(theta)=integral_Gamma_i K_i^infty(theta,y)g(y)dS_y.

These are definitions of the full mathematical response, not measured
additional incident columns or assertions of their equality.
There is no equality asserted between K_1^infty and K_2^infty.

Pairing this FULL kernel with the actual odd transverse source and its
next moment proves, uniformly with any fixed angular derivatives,

                 F_(Y_(i,z)^j[h])=F_(Z_(i,z)^j[h])
                                      =O(epsilon^(j+1)).    (8.2)

The equality holds since h v is compact. Every whole-exterior smooth
kernel and all low frequencies enter the coefficient of (8.2); none
has been omitted. The same estimate holds for each relative and sum
column, including lambda=-1. Hence products of the appropriate actual
phase-n and phase-m radiation norms are O(epsilon^(N+2)).

If one could independently bound the COMPLETE right side of (5.1) by
such products with a constant uniform as epsilon decreases, (6.1)
would force p_nm=0. This is a sufficient target estimate on these
specific actual source columns, not a demand for a uniform estimate on
arbitrary densities. It has NOT been proved. The exact identities
(2.7),(3.1),(5.1) provide no bound of the Hermitian near-field part by
(8.2), and (7.5) cancels its own physical source term in the requested
skew. We have not used freely assigned densities to declare the target
estimate false. The source route remains open.

At the primitive interface the only existing algebra is

 D9 C1+D1 C9=R_nm+p_nm,
 D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1), z_j=(j+4)^2.

The complete definitions of R_nm,C0,C1,C9,J5,T7 and all lower sources
are preserved in SOURCE_INTERFACE.md. Conditional on the still
unaccepted WHOLE A07 rational collapse, the two actual origins require
R_nm+p_nm=0 and D9 C0-8C9=0. The new factorization does not supply a
second condition on either side. Even a future proof p_nm=0 would first
give R_nm=0 in that conditional system, not by itself eliminate the
simultaneous all-zero branch.

If I_R=0, J_nm=0, or A,B are proportional, the exact skew B and the
selected antisymmetric response test vanish before any normalization.
The corresponding terms of (5.1) cancel exactly. All-zero C0=C1=C9 does
not itself imply any of these primitive vanishings, and is not excluded
in either case. No division by those quantities, conormals, incidence
factors, or source zeros has occurred.

The result of this round is the complete whole-source comparison
(2.3)--(2.7),(3.1)--(3.4),(5.1)--(5.5), together with the evaluated
alternative physical source rows (7.1)--(7.6). The selected route still
needs an independent logarithmic-scale bound or sign for the displayed
complete defect. The source-free-extension shortcut fails as in
Section 4; the unweighted physical sum-row shortcut cancels as in
Section 7. Neither calculation refutes the possibility of another
actual-source comparison. General P-zero exclusion and general
N/X/CB/SC uniqueness remain open.
