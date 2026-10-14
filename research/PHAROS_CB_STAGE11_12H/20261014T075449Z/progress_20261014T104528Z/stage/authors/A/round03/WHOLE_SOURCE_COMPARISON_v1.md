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
smooth even compact radial cutoff chi, equal to one near zero. Set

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
commuting conjugation through an outgoing map. Their auxiliary
responses are defined by the actual traces a_i,b_i separately, or by
the q_i and conjugate(q_i) columns of the complex-linear P_i. The
latter conjugate column is already the mathematical test used in (2.8)
below. It is not an extra measured incoming wave. Formula (2.5) has
the same distributional proof for each such phase: the compact h v
ensures the constructed correction is outgoing even when an individual
real phase derivative is not itself outgoing at infinity.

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
split. Set D[a]=V_1[a]-lambda V_2[a] on E. Then

 A_epsilon=-Im{ integral_E [D[a]C_b v-D[b]C_a v]
   +integral_O1[V_1[a]C_b v_1-V_1[b]C_a v_1]
   +lambda integral_O2[V_2[a]C_b v_2-V_2[b]C_a v_2] }.       (3.2)

For the trace, sum (3.2) over r with their actual v_(i,z_r).
At lambda=-1 the common-fluid expression contains V_1+V_2, not their
difference. The missing SUM column cannot be removed by original
far-field matching. Equation (2.6), with the corresponding source signs,
expresses every D[a] in terms of the differentiated weighted original
source and the entire eta correction. It does not set D[a] to zero.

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
