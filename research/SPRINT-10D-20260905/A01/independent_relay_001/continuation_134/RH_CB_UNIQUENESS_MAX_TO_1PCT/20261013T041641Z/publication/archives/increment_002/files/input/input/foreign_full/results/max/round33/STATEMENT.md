# Complete original-plane modulation and source-cost theorem

Fix k>0 and d in S^2 before choosing the obstacles, and keep the incident
plane p(x)=exp(ik d.x) with coefficient exactly one. Let
L=Delta+k^2 and T=partial_d-ik. For j=1,2, let D_j be a nonempty bounded
open subset of R^3 with complete compact embedded one-sided C-infinity
boundary Gamma_j and connected own exterior G_j=R^3\closure(D_j).
No material or boundary connectedness is needed for the formulas below;
in their CB application both are retained, with the material path connected.
Let U_j=p+s_j solve LU_j=0 in G_j and U_j=0 on all Gamma_j, locally H^1
up to that wall. Assume s_j are outgoing, meaning
(partial_r-ik)s_j=o(r^-1) uniformly, and have the SAME complete complex
FF4 far field F:
s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded connected component of G_1 intersect G_2,
O_j=G_j\closure(E), and u_j=U_j|O_j. The common field on E is denoted U.
Let nu_j be the normal from material into fluid, q_j=partial_nu_j U_j,
delta_j=d.nu_j, d_T,j=d-delta_j nu_j and h_Gamma,j=div_Gamma_j nu_j.
All wall integrals use the complete original wall with its surface area.
All volume integrals use Euclidean measure. Set
v_j=T U_j=T s_j, t(omega)=d.omega, w(omega)=1-t(omega),
A(omega)=-ik w(omega)F(omega), gamma=k/(16pi^2),
E_D=gamma integral_S2 |A|^2, Fwd=2gamma k integral_S2 w|F|^2.
On any own exterior define the antilinear map Jz=p^2 conjugate(z),
a_j=Re(U_j/p), b_j=Im(U_j/p), e_j=JU_j-U_j=-2ip b_j,
and f_j=Le_j=4ik Jv_j. Restrictions to E are written without j.
Write B_R={|x|<R} and S_R=boundary B_R.

For any bounded nonempty open set O in R^3, let H_0^1(O) mean the
H^1-closure of C_c^infinity(O). Use the variational Dirichlet Laplacian
A_O with domain {z in H_0^1(O): Delta z in L^2(O) distributionally}.
It is the positive self-adjoint operator associated with integral|grad z|^2.
Put L_O=k^2-A_O, H_O=ker L_O, Pi=the orthogonal projection on its
ENTIRE eigenspace, Q=Id-Pi, g_O=dist(k^2,spec(A_O)\{k^2}), and
R_O=(L_O|H_O-perp)^(-1)Q. Inner products are
(z,y)_O=integral_O conjugate(z)y. Norms without region below are over O.
Let (e_l) be a complete orthonormal eigenbasis, A_O e_l=lambda_l e_l,
with every eigenvalue repeated according to multiplicity. The notation
grad_(d-perp)z=grad z-d partial_d z is the transverse gradient.

Under these definitions, the following is one integrated theorem.

1. Filled-domain entrance and the full modulation loss.
U_1=U_2 on E. Every O_j is bounded, its boundary is contained in
Gamma_1 union Gamma_2, and if O_j is nonempty then u_j is nonzero,
belongs to H_0^1(O_j), and L_Oj u_j=0. If D_1 differs from D_2, at least
one O_j is nonempty. Empty O_j is allowed; all its volume quantities
are zero and spectral assertions requiring nonzero u are not applied.

The variational operator on every bounded O has compact resolvent,
finite-dimensional H_O and g_O>0. No regularity or finite number of
components of boundary(O), global H^2 domain, simple first eigenvalue,
nonresonance, or uniform spectral gap is assumed. Multiplication by a
smooth function with bounded derivatives through order two on a
neighborhood of closure(O) preserves Dom(A_O).

For any nonzero u in H_O put N=||u||^2 and X=||partial_d u||^2.
Then ||grad u||^2=k^2 N, 0<=X<=k^2 N and Pi partial_d u=0.
For real a!=0, put m_a=exp(iak d.x), z_a=m_a u,
f_a=L_O z_a and h_a=Q z_a. The complete formulas are
f_a=m_a(2iak partial_d u-a^2 k^2 u), Pi f_a=0, h_a=R_O f_a,
(z_a,f_a)=-a^2 k^2 N, ||f_a||^2=4a^2 k^2 X+a^4 k^4 N,
||Qm_a u||^2>=a^2 k^2 N^2/(4X+a^2 k^2 N)>=a^2 N/(a^2+4),
||Pi m_a Pi||^2<=4/(a^2+4).
For a=0 the last bound is also valid. In particular
||Pi p Pi||<=2/sqrt(5), ||Pi J Pi||<=1/sqrt(2).
The norm of the antilinear operator is its supremum on the unit ball.
Ordinary conjugation preserves H_O and J is an antiunitary involution.
The p-product has the actual defect L_O(pu)=p(2ikTu-3k^2u).

2. All resonant and complementary source terms.
On each nonempty O_j omit j and put u=u_j, v=Tu, z_0=Ju,
f=L_O z_0, h=Qz_0 and e=z_0-u. Then
f=4ik Jv, Pi Jv=0, h=4ik R_O Jv, Pi v=-ik u,
||v||^2=X+k^2 N, ||f||^2=16k^2(X+k^2 N),
||h||^2>=k^2 N^2/(X+k^2 N)>=N/2,
||Pi z_0||^2<=NX/(X+k^2 N)<=N/2,
||grad h||^2-k^2||h||^2=4k^2 N.
The spectral expansions retain both signs of lambda_l-k^2:
h=4ik sum_(lambda_l!=k^2) (e_l,Jv)/(k^2-lambda_l) e_l,
||h||^2=16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)^2,
16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2 N,
and ||h||<=4k g_O^(-1)||v||.
The vector series converges in Dom(A_O)'s graph norm; the displayed
signed scalar series is absolutely convergent.
Moreover L_Oe=f, Qe=h,
||Pi e||>=(1-1/sqrt(2))||u||,
||e||^2>=(2-sqrt(2))N, and (e,f)=-4k^2 N.

Pointwise on every G_j,
|grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.
For N_j=||u_j||^2 and X_j=||partial_d u_j||^2 this gives
integral_Oj |grad b_j|^2=k^2 N_j,
integral_Oj |v_j|^2=X_j+k^2 N_j,
integral_Oj [2|grad b_j|^2-|v_j|^2]
 =k^2 N_j-X_j=||grad_(d-perp)u_j||^2.
The last quantity is strictly positive if O_j is nonempty.

3. Actual original sources and the complete weak conormal cost.
With Phi_k(x)=exp(ik|x|)/(4pi|x|), define
S_jq_j(x)=integral_Gamma_j Phi_k(x-y)q_j(y)dS_y for x in G_j.
Then
U_j=p-S_jq_j, v_j=-T S_jq_j,
f_j=-4ik p^2 conjugate(T S_jq_j),
N_j=integral_Oj |p-S_jq_j|^2,
X_j=integral_Oj |ikp-partial_d S_jq_j|^2.
Thus every coefficient (e_l,Jv_j) in part 2 is the volume pairing
(e_l,p^2 conjugate(-T S_jq_j)) of the fixed physical source.

For z in Dom(L_O) and eta in H^1(O) define the full weak conormal form
B_O(eta,z)=(eta,L_Oz)+integral_O grad(conjugate eta).grad z
                         -k^2 integral_O conjugate eta z.
It descends in its first argument to H^1(O)/H_0^1(O). On O=O_j,
B_O(v,h)=4ik integral_O p^2 conjugate(v)^2 and B_O(v,Pi z_0)=0.
On a smooth relatively open face of boundary(O) the conormal pairing
for z_0 has integrand (d.n)p^2 conjugate(partial_n u)^2,
where n is the outward filled-domain normal. The weak form specifies
the entire boundary cost without a global face decomposition.

Here L(Jv) denotes the distributional differential expression, without
assuming Jv has zero trace or belongs to Dom(L_O). On this actual field,
L(Jv)=4ik J(Tv), and the full Green difference is
(Jv,L_O z_0)-(L(Jv),z_0)
 =4ik[||v||^2+(u,Tv)]=0, since (u,Tv)=-||v||^2.
In particular the second forcing term cannot be omitted in this identity.

4. Full exterior cost and its finite-radius source work.
The fixed coefficient one implies
JU_j=p+p^2 conjugate(s_j), e_j=p^2 conjugate(s_j)-s_j.
Uniformly in omega, including the spatial derivatives used here,
e(r omega)=[exp(ikr(2t-1))conjugate F-exp(ikr)F]/(4pi r)+O(r^-2),
v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
(partial_r-ik)e=-2ik w exp(ikr(2t-1))conjugate F/(4pi r)+O(r^-2).
Define Q_j^e(R)=integral_(G_j intersect B_R)
                           (|grad e_j|^2-k^2|e_j|^2).
For R tending to infinity,
lim integral_SR |(partial_r-ik)e|^2=4E_D/k>0,
Q_j^e(R)=4 integral_(G_j intersect B_R)|grad b_j|^2
                         =2Fwd R+O(log R),
integral_(G_j intersect B_R)|v_j|^2=(E_D/k)R+O(log R),
integral_(G_j intersect B_R)|f_j|^2=16k E_D R+O(log R).
All constants here may depend on the fixed geometry, frequency and actual
field; no uniform smallness is asserted. In particular e is not outgoing,
and f is not in L^2(G_j).

For every large R the exact finite-radius equality is
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_SR conjugate(e)partial_r e-Q_j^e(R).
The limits and growth, with the full cross terms included, are
lim Re integral_SR conjugate(e)partial_r e=0,
lim Im integral_SR conjugate(e)partial_r e
 =2gamma integral_S2 t|F|^2=2 Im F(d)-Fwd/k,
Re integral_(G_j intersect B_R) conjugate(e_j)f_j
 =-2Fwd R+O(log R),
lim Im integral_(G_j intersect B_R) conjugate(e_j)f_j
 =2 Im F(d)-Fwd/k.
The signed optical flux has no asserted sign.

5. Both complete walls and the evaluated forward cross term.
On Gamma_j the entire traces are
v_j=delta_j q_j,
partial_nu_j v_j=d_T,j.grad_Gamma_j q_j
                  -h_Gamma,j delta_j q_j-ikq_j,
e_j=0, partial_nu_j e_j=p^2 conjugate(q_j)-q_j.
Define C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2 and
B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                  -e partial_r conjugate(v)].
For every sufficiently large R,
4ik integral_(G_j intersect B_R) p^2 conjugate(v_j)^2
 =B_R(v,e)-C_j^p-Fwd.
Writing z=p^2 conjugate(s) on E, the complete outer limits are
lim B_R(v,z)=0, lim B_R(v,s)=-Fwd, lim B_R(v,e)=Fwd.
Consequently
C_j^p=-4ik lim_R integral_(G_j intersect B_R) p^2 conjugate(v_j)^2.
This is a spherical improper limit, not an absolute volume norm.
The finite-radius wall term C_j^p+Fwd is included before taking limits.

6. Hidden fluid and compact relative source cancellation.
For R enclosing both obstacles, G_j intersect B_R is the disjoint union
of E intersect B_R and O_j up to a null set, and
integral_(G_j intersect B_R)|grad b_j|^2
 =integral_(E intersect B_R)|grad b|^2+k^2 N_j,
integral_(G_j intersect B_R)|v_j|^2
 =integral_(E intersect B_R)|v|^2+X_j+k^2 N_j,
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_(E intersect B_R) conjugate(e)f-4k^2 N_j.
Let H=(G_1 intersect G_2)\closure(E),
M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2. Then
N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
X_j=integral_Mj |partial_d U_j|^2+integral_H |partial_d U_j|^2.
All hidden components, even if infinitely many, use their OWN U_j.
No equality between U_1 and U_2 on H is assumed. In particular
C_1^p-C_2^p=-4ik[integral_O1 p^2 conjugate(v_1)^2
                              -integral_O2 p^2 conjugate(v_2)^2],
|C_1^p-C_2^p|<=4k[X_1+X_2+k^2(N_1+N_2)]<=8k^3(N_1+N_2).
The bracket has hidden contribution
integral_H p^2[conjugate(v_1)^2-conjugate(v_2)^2].

Extend U_j by zero in D_j to W_j. Define H_0=W_1-W_2,
mu=q_1 delta_Gamma1-q_2 delta_Gamma2, with delta_Gamma surface area
as a distribution. Then H_0 is compactly supported H^1,
LH_0=mu and TH_0=1_G1 v_1-1_G2 v_2 is compactly supported L^2.
For distributions Jmu=p^2 conjugate(mu). The complete transformed
source equation is L(JH_0)=Jmu+4ik J(TH_0).
For the Fourier convention hat z(xi)=integral exp(-i xi.x)z(x)dx,
the compact distributions have well-defined Fourier values. At k omega,
put xi=k(2d-omega). Their exact radiation-shell cancellation is
hat(Jmu)(k omega)=-4k^2 w conjugate(hat H_0(xi)),
4ik hat(JTH_0)(k omega)=+4k^2 w conjugate(hat H_0(xi)).
The bulk source is not discarded.

7. Exact common-exterior consumer and scope.
Define
S_j(R)=integral_(G_j intersect B_R)[2|grad b_j|^2-|v_j|^2],
S_E(R)=integral_(E intersect B_R)[2|grad b|^2-|v|^2].
The source/optical identities of fact edce6d1507222d53 give
integral_Gamma_j delta_j|q_j|^2=-Fwd,
Im F(d)=gamma||F||_2^2,
Fwd-E_D/k=gamma k integral_S2[1-t^2]|F|^2>0.
With every quantity evaluated on the same original pair,
S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
lim S_j(R)/R=lim S_E(R)/R=Fwd-E_D/k>0.
Thus the filled contribution is a finite nonnegative offset, strictly
positive whenever O_j is nonempty.

For the following conditional application ONLY, require all the exact
collar hypotheses in part 5 of fact edce6d1507222d53: its complete
cosine sheets, both admitted angles and actual sides, lower actual jet,
strict slope, full-circle common-fluid sector and absence of another
wall in that collar, together with its CB connectedness conditions.
Let C(s) and L_j(s) be exactly that fact's part 6 collar flux and COMPLETE
finite-deformation load, with its smooth multiplier extension; no part
of its wall or fluid integrals is deleted. This explicit reference
defines these two quantities and all their admissible choices.
The accepted equality C(s)+L_j(s)=-Fwd implies that the proposed lower
estimate L_j(s)>=-C(s)-E_D/k is equivalent to each of
Fwd<=E_D/k, lim_R S_E(R)/R<=0, and
lim_R Q_j^e(R)/(2R)
 <=(1/4)lim_R integral_SR |(partial_r-ik)e|^2.
The displayed estimates are conditional targets, NOT conclusions of
this theorem; under the hypothetical matching assumptions their two
sides instead have the strict values just proved.

This is a complete source-cost theorem for the stated modulation
mechanism. It does not assert A1, A2, source incompatibility, general
uniqueness, a uniform impossibility theorem for new actual-pair
estimates, or a reduction of general geometry to a cosine collar.
The exponential-multiplier moment method has prior literature
(Harrell--Stubbe 0903.0563v1); no novelty for that algebra is claimed.
No local polynomial transfer or actual-plane projection bound is included.
