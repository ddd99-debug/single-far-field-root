started_at_utc: 2026-10-12T20:44:26.025028+00:00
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
session id: 01a131dc-0c7f-7722-94c3-8133e66a2033
--------
user
Run_id: 20261012T204426Z_ceb5c09de675. Statement: # Complete original-plane modulation and source-cost theorem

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
. Proof:
# Proof of the complete original-plane source-cost theorem

The sole fact-graph predecessor is edce6d1507222d53. Its one-obstacle
source representation, smooth original-wall traces, force identity,
optical identity and strict derivative loss are used at their stated
scope. Its exact collar is used ONLY for the final conditional consumer.
No assertion of the polynomial local transfer theorem or the separate
actual-plane projection estimate is used.

In the numbered calculations below R, when used as an operator, means
R_O in the statement; a scalar R is a truncation radius. The symbol w_0
in Sections 3--4 denotes the statement's z_0=Ju and is not the angular
weight w=1-d.omega. The formulas in Sections 1--8 retain their original
numbering so that the full source calculation can be checked as one unit.

## 0. Standard inputs, exact domain, and continuation scope

The external functional-analytic input is John K. Hunter, Notes on
Partial Differential Equations, revision 18 June 2014, original author
URL https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorem 3.45, printed pp.73--74, proves compactness of the zero-extension
embedding W_0^(1,p)(O) into L^q(R^n) for bounded open O, 1<=p<n and
1<=q<np/(n-p). Here n=3,p=q=2.
Theorem 4.23 and its proof, printed pp.105--106, give the compact
resolvent of the variational Dirichlet realization on a bounded open
set. Section 4.10, Theorem 4.25 and proof, pp.108--109, give the complete
orthonormal spectral decomposition for a real symmetric uniformly
elliptic operator: finite eigenvalue multiplicities and eigenvalues
tending to infinity. We apply this only with identity principal
coefficients and zero lower terms. Complexification gives a Hermitian
operator. No strict first-eigenvalue inequality from the printed display
is used on a disconnected O.

Here is also the operator construction underlying this application.
The form b(z,y)=integral grad(conjugate z).grad y+integral conjugate z y
is the H_0^1 inner product. The Riesz representation theorem in this
Hilbert space gives for every f in L^2 a unique y with b(z,y)=(z,f)
for all z in H_0^1 and ||y||_H1<=||f||_L2. Its map Kf=y is compact
as a map to L^2 by Hunter 3.45, self-adjoint by the displayed form,
positive and injective. Injectivity follows because Kf=0 makes f
orthogonal to the dense set H_0^1 in L^2. Its range is dense because
K=K* and ker K=0. The compact self-adjoint spectral theorem, precisely
the step in Hunter 4.25, now gives a full orthonormal eigenbasis.
A_O=K^(-1)-Id on range K has the asserted variational domain:
the form equality is equivalent to -Delta y=f-y in distributions,
and conversely any H_0^1 function with L^2 distributional Laplacian
satisfies this equality by density of test functions.
Thus eigenvalues are nonnegative and tend to infinity, with finite
multiplicities. There can be no accumulation at the fixed k^2, so the
complement spectral distance is positive, whether or not k^2 is an
eigenvalue. These are exactly the standard hypotheses needed here.
No global H^2 assertion follows from this construction or is used.

Original-wall smoothness is supplied by the one-obstacle part of
edce6d1507222d53. Its proof Section 0 applies Hunter's boundary
regularity Theorems 4.30--4.31 only to smooth own-exterior truncations,
using cutoff functions vanishing near the outer sphere. That scope is
unchanged here: it is not applied to the rough filled set O_j.
The accepted compact-surface representation also proves interior
analyticity directly. On any closed ball separated from Gamma_j,
Phi_k(x-y) and its x derivatives have uniformly convergent local
analytic expansions. Integrating against the fixed smooth q_j preserves
them, so U_j is real analytic there. An analytic solution zero on an
open subset of a connected G_j is zero throughout it: the subset on
which all Taylor derivatives vanish is relatively closed and, by
convergent Taylor expansion, relatively open.

For completeness equality of the two fields on E does not need
material or boundary connectedness. Outside a common large sphere the
accepted source integrals give for their difference a convergent
expansion exp(ikr) sum_(n>=0) r^(-n-1)a_n(omega), with all fixed angular
derivatives. To check convergence, set tau=1/r and expand
sqrt(1-2tau omega.y+tau^2|y|^2) uniformly for y on the two fixed compact
walls; its difference from 1 divided by tau has a removable analytic
singularity. The leading coefficient is the difference of the two
FF4 far fields divided by 4pi, hence zero. Substitution in L=0 yields
2ik(n+1)a_(n+1)=[Delta_S2+n(n+1)]a_n.
Every coefficient is zero by induction. The difference therefore
vanishes outside a ball and, by analyticity and connectedness of E,
on all E. No regularity of boundary(E) was invoked.

For the filled entrance used below, a point away from Gamma_1 union
Gamma_2 has a small ball contained either in a material or in a single
component of common fluid. Membership in E and in O_j is constant
locally. This proves boundary(O_j) is contained in the union of the
original walls. Any part of boundary(O_j) inside G_j lies on
boundary(E) and on the other original wall. Equality of the fields in
E and continuity up to that wall give U_j=0 there. On its own wall it
already vanishes. The zero extension W_j through its own smooth
Dirichlet wall is locally Lipschitz: on each smooth wall chart the
one-sided derivative is bounded and the trace is zero, and a finite
cover of the compact wall yields the estimate on every fixed enclosing
ball. Hence |u_j(x)|<=C dist(x,boundary O_j).

Let chi_epsilon be a Lipschitz cutoff of that distance, zero at
distance <=epsilon, one at distance >=2epsilon, with gradient at most
C/epsilon. Its error multiplied by u_j tends to zero in H^1:
the extra gradient term is bounded by C on the shrinking strip and
the integral of |u_j|^2+|grad u_j|^2 there tends to zero. The strip's
volume tends to zero; it is bounded and shrinks inside O_j to the empty
set. Each cutoff product has compact support within O_j and is
approximated in H^1 by convolution with smooth kernels of smaller
support. Thus u_j is in H_0^1. Its PDE passes to the variational
equation by density. If O_j is nonempty and u_j=0, analyticity on the
connected G_j would imply U_j=0, contrary to p+s_j at infinity.
If both O_j are empty but D_1 differs from D_2, regular openness of a
smooth one-sided material supplies a point of some D_(3-j) outside
closure(D_j), then a ball in D_(3-j) intersect G_j. That ball is disjoint
from closure(E) and lies in O_j, a contradiction. This also verifies
the nonempty-domain clause without an assumption on the crossing set.

The detailed spectral, source, and far-field calculation now follows.

## 1. Original fields, complete filled domains, and conventions

Fix the original k>0, unit d in R^3 and coefficient-one plane

    p(x)=exp(ik d.x), L=Delta+k^2, T=partial_d-ik.

Let D_1,D_2 be the original nonempty bounded smooth one-sided obstacles,
with connected own exteriors G_j=R^3 minus closure(D_j). For the CB
application their materials and complete boundaries Gamma_j are also
connected. Put U_j=p+s_j, LU_j=0 in G_j, U_j=0 on all Gamma_j, and assume
the outgoing s_j have identical complete complex FF4 far field F:

    s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded component of G_1 intersect G_2. Accepted fact
edce6d1507222d53 supplies the complete own-wall source and Green
conventions and force/optical/derivative identities used below. Equality
U_1=U_2 on E in this scope follows from the direct argument in Section 0. No equality on a bounded common-fluid component is assumed.
The material-outward normals are nu_j, q_j=partial_nu_j U_j, and
delta_j=d.nu_j. All original-wall integrals below include every point,
including zeros of q_j. Define

    v_j=T U_j=T s_j,        gamma=k/(16pi^2),
    t(omega)=d.omega,       w(omega)=1-t(omega),
    A(omega)=-ik w(omega)F(omega),
    E_D=gamma integral_S2 |A|^2,
    Fwd=2 gamma k integral_S2 w |F|^2.

Here v_j is minus the field called v_D in the accepted fact; E_D is
unchanged. In particular its accepted complete-wall/source identities are

    integral_Gamma_j delta_j |q_j|^2 = -Fwd,
    Im F(d)=gamma ||F||^2,
    Fwd-E_D/k
       = k^2/(16pi^2) integral_S2 [1-t^2]|F|^2 > 0.       (1.1)

For each j put O_j=G_j minus closure(E). These bounded open filled sets
include all hidden fluid on that side. An empty O_j is allowed and all
its integrals are zero. If D_1 differs from D_2 at least one O_j is
nonempty: smooth one-sided obstacles are regular open sets, so distinct
ones have an open material piece in at least one other's own exterior.
For a nonempty O_j the restriction u_j=U_j|O_j is nonzero and
belongs to H_0^1(O_j), with L u_j=0. This interface is rederived here,
rather than imported as a verified statement from A29.

Indeed boundary(O_j) is contained in Gamma_1 union Gamma_2, so it has
volume zero. U_j vanishes at its own wall. At boundary(E) inside G_j it
equals the other field from E, and that other field has zero trace on its
original wall. Thus u_j is zero on the entire boundary of O_j. Smoothness
on compact subsets of the own exterior up to its smooth zero wall makes
the zero extension of U_j across that wall locally Lipschitz. Consequently

    |u_j(x)| <= C_j dist(x,boundary(O_j)).

Distance cutoffs removing an epsilon boundary strip converge to u_j in
H^1: the cutoff gradient is O(1/epsilon), canceled by this bound, and the
strip volume tends to zero. The cutoff functions can be approximated by
smooth compactly supported functions in O_j. This proves H_0^1 without
any Lipschitz or finite-component assertion about the filled boundary.
The PDE then gives the variational eigen-equation. Nonzero follows from
unique continuation in the connected own exterior and the nonzero plane
at infinity. No analytic collar or special crossing geometry is used.

Inner products are (f,g)=integral conjugate(f)g. On a bounded open O let
A_O be the positive variational Dirichlet Laplacian, L_O=k^2-A_O,
H_O=ker L_O, Pi its entire orthogonal projection, Q=1-Pi and

    R=(L_O|H_O-perp)^(-1) Q.

The embedding of H_0^1(O) into L^2 is compact by zero extension into a
fixed ball. Thus H_O has finite dimension and the complement inverse is
bounded. Its actual spectral distance
g_O=dist(k^2,spec(A_O) minus {k^2})>0 is retained; no smallness,
uniform spectral gap, or nonresonance is assumed. Every assertion involving
u,Pi,R below uses the full O and the entire multiplicity of k^2.

## 2. Product domains and a quantitative full-eigenspace loss

Write ell=d.x and m_a=exp(i a k ell), a real. A bounded smooth multiplier
with bounded first two derivatives preserves H_0^1(O). If z is in the
variational operator domain, Delta z is L^2, and the weak product formula
shows that the multiplied function is still in that domain. This avoids
assuming H^2 regularity at the filled boundary.

For a nonzero u in H_O, coordinate multiplication therefore gives

    L_O(ell u)=2 partial_d u,
    Pi partial_d u=0.                                    (2.1)

Pairing with EVERY eigenvector proves the second assertion. In particular
(u,partial_d u)=0, including its imaginary part. Set N=||u||^2 and
X=||partial_d u||^2. The eigen-equation gives

    0 <= X <= k^2 N,       ||grad u||^2=k^2 N.

For a nonzero a define z_a=m_a u, f_a=L_O z_a, h_a=Q z_a. Directly,

    f_a=m_a(2iak partial_d u-a^2 k^2 u),
    Pi f_a=0,             h_a=R f_a,
    (z_a,f_a)=-a^2 k^2 N,
    ||f_a||^2=4a^2 k^2 X+a^4 k^4 N.                     (2.2)

The cross terms vanish by (2.1), rather than by a real-eigenfunction
assumption. Since (z_a,f_a)=(h_a,f_a), Cauchy--Schwarz yields

    ||Q m_a u||^2 >= a^2 k^2 N^2/(4X+a^2 k^2 N)
                   >= a^2 N/(a^2+4),
    ||Pi m_a Pi||^2 <= 4/(a^2+4).                       (2.3)

Thus the original multiplication by p has compression norm at most
2/sqrt(5). This is an explicit bound, not an unnamed finite-dimensional
constant. Its source in terms of the actual v=T u is

    L_O(pu)=p(2ik v-3k^2 u).                            (2.4)

In particular multiplication by p does not preserve the PDE or the
coefficient-one incident term. The additional term in (2.4) cannot be
dropped. We use the following reflected modulation for the source test.

Let Jz=p^2 conjugate(z). It is an antiunitary involution of L^2, and
ordinary conjugation preserves H_O. Taking a=2 in (2.3) gives

    ||Pi J Pi|| <= 1/sqrt(2).                           (2.5)

There is also a direct strictness check: if u and Ju both solved L=0,
the product identity below would force T u=0. The zero extension of
p^-1 u is compactly supported H^1 with derivative zero in direction d;
its one-dimensional slices are constant and compactly supported, hence
zero. This check uses the zero Dirichlet trace, not derivative closure of
an incidence space. Estimate (2.5) is stronger than that strictness check.

## 3. The entire projected defect, resonant correction, and positive energy

For the nonempty filled domains, put u=U_j|O_j, v=v_j|O_j, and w_0=Ju.
The subscript distinguishes w_0 from the angular weight w.
Product differentiation gives exactly

    f=L_O w_0=4ik Jv,     Pi Jv=0,
    h=Q w_0=4ik R Jv,    Pi v=-ik u.                    (3.1)

To check the sign, partial_d conjugate(u)=conjugate(v)-ik conjugate(u).
The term 4ik times -ik cancels -4k^2 from Delta p^2, leaving (3.1).
The conjugation of the scalar 4ik is never suppressed in a pairing.

The complete source norms and energy are

    ||v||^2=X+k^2N,
    ||f||^2=16k^2(X+k^2N),
    ||h||^2 >= k^2N^2/(X+k^2N) >= N/2,
    ||Pi w_0||^2 <= NX/(X+k^2N) <= N/2,
    ||grad h||^2-k^2||h||^2=4k^2 N.                     (3.2)

Indeed (w_0,Jv)=(v,u)=ikN, so (w_0,f)=-4k^2N.
The eigenprojection is orthogonal for the Helmholtz form as well as in
L^2. This proves the last identity and the leakage bound by the same
Cauchy argument as in Section2.

For a complete orthonormal Dirichlet eigenbasis e_l, A_O e_l=lambda_l e_l,
these are the exact complement formulas

    h=4ik sum_(lambda_l != k^2)
             (e_l,Jv)/(k^2-lambda_l) e_l,
    ||h||^2=16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)^2,
    16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2N.          (3.3)

All lower and upper eigenvalues occur in the last SIGNED sum. The zero
projection is explicitly present in (3.1)-(3.2). The standard finite
bound ||h||<=4k g_O^(-1)||v|| is valid but has no asserted small constant.

The actual correction needed to compare to the original source is

    e=w_0-u,       L_O e=f,       Qe=h,
    ||Pi e|| >= (1-1/sqrt(2))||u||,
    ||e||^2 >= (2-sqrt(2))N,
    (e,f)=-4k^2N.                                       (3.4)

Thus returning the modulated field to u costs a nonzero resonant
correction as well as its entire complement. It is not a fixed point
of the compressed modulation.

There is a useful completely real expression for this same cost. Define

    U_j/p=a_j+i b_j,              a_j,b_j real,
    e_j=J U_j-U_j=-2ip b_j.                             (3.5)

On O_j both a_j and b_j have zero trace. For any region in G_j, pointwise,

    |grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.              (3.6)

On the filled domain, writing N_j=||u_j||^2 and
X_j=||partial_d u_j||^2, equations (3.2)-(3.4) give

    integral_Oj |grad b_j|^2=k^2N_j,
    integral_Oj |v_j|^2=X_j+k^2N_j,
    integral_Oj [2|grad b_j|^2-|v_j|^2]
           =k^2N_j-X_j=||grad_(d-perp)u_j||^2 >= 0.     (3.7)

For nonzero u_j the last quantity is strictly positive: otherwise the
zero extension has zero transverse gradient, is constant on almost every
transverse plane, and compact support forces it to be zero. One can also
check (3.7) in the gauge equation Delta(a+ib)+2ik partial_d(a+ib)=0:
testing its bilinear version by a+ib gives equal gradient energies for
a and b, while (2.1) gives their sum as 2k^2N_j. No choice of the plane's
phase or coefficient is being made in this calculation.

## 4. Original q source, weak conormal pairing, and the tempting cancellation

All the entries above have their actual source, without a new density.
With Phi(x)=exp(ik|x|)/(4pi|x|), L Phi=-delta_0, accepted
edce6d1507222d53 gives on each own exterior

    U_j=p-S_jq_j,
    S_jq_j(x)=integral_Gamma_j Phi(x-y)q_j(y)dS_y,
    v_j=-T S_jq_j,
    f_j=-4ik p^2 conjugate(T S_jq_j).                   (4.1)

Consequently (3.3) is a definite full-source quadratic in this particular
q_j. Its coefficient is (e_l,p^2 conjugate(-T S_jq_j)); no free source
or chosen resonant amplitude appears. These coefficients are L^2 volume
pairings of the actual smooth field, so no unsupported interchange at a
singular surface kernel is required. In addition

    N_j=integral_Oj |p-S_jq_j|^2,
    X_j=integral_Oj |ikp-partial_d S_jq_j|^2.             (4.2)

For z in Dom(L_O) and eta in H^1(O), define the full weak conormal form

    B_O(eta,z)=(eta,L_O z)
                +integral_O grad(conjugate(eta)).grad z
                -k^2 integral_O conjugate(eta)z.         (4.3)

It is the pairing with the whole boundary conormal, not only an exposed
wall patch. If L eta=0 and z has zero Dirichlet trace, the last two terms
sum to zero. Thus on each full filled domain

    B_O(v,h)=4ik integral_O p^2 conjugate(v)^2,
    B_O(v,Pi w_0)=0.                                   (4.4)

On any smooth boundary face the integrand for w_0 is
(d.n)p^2 conjugate(partial_n u)^2, with n the outward filled-domain
normal. Formula (4.3) defines the complete expression without asserting
that all filled-boundary intersections form smooth faces. Neither the
complex square in (4.4) nor its real or imaginary part is a norm.

A possible attempt to obtain a positive forcing pairing tests against
Jv instead. It must keep the equation of that test field:

    L(Jv)=4ik J(Tv).

The exact interior Green difference for w_0=Ju is

    (Jv,Lw_0)-(LJv,w_0)
      =4ik [ ||v||^2+(u,Tv) ]=0.                       (4.5)

For the last equality, integrate T by parts with u in H_0^1:
(u,Tv)=(-Tu,v)=-||v||^2. This cancels the putative positive term on the
SAME actual field. The weak boundary identity in (4.5) is the complete
translation balance, not a wall-free coercive source identity. This is
a direct logical test of the proposed operation; no physical counterpair
or auxiliary density is constructed.

## 5. The full exterior correction retains the unit plane and is not outgoing

The same correction (3.5) is defined throughout each G_j. Crucially,
because the ORIGINAL plane coefficient is exactly one,

    J U_j=p+p^2 conjugate(s_j),
    e_j=p^2 conjugate(s_j)-s_j,
    L e_j=f_j=4ik Jv_j.                                (5.1)

The plane cancels in e_j by this exact identity, not by a new incidence.
It has zero trace on the complete own wall, but its forcing is noncompact.
For r large both original exteriors have the same e,v,f. Uniformly in
omega, with first spatial derivatives included in the remainders,

    e(r omega)=[exp(ikr(2t-1))conjugate(F)
                         -exp(ikr)F]/(4pi r)+O(r^-2),
    v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
    (partial_r-ik)e
       =-2ik w exp(ikr(2t-1))conjugate(F)/(4pi r)
                                                    +O(r^-2). (5.2)

These differentiated expansions follow by differentiating the accepted
compact smooth-wall source integral (4.1). They imply the exact positive
Sommerfeld defect

    lim_(R->infty) integral_SR |(partial_r-ik)e|^2
                       =4 E_D/k > 0.                   (5.3)

It would therefore be incorrect to treat J U as p plus an outgoing field,
or to use an outgoing homogeneous Green identity for e.

We give all the exterior quadratic costs. For any enclosing R_0 and
R tending to infinity, ordinary spheres are centered at the original
origin used for F and p; B_R={x:|x|<R}, S_R=boundary(B_R). Put

    Q_j^e(R)=integral_(Gj intersect B_R)
                          (|grad e_j|^2-k^2|e_j|^2).

Then

    Q_j^e(R)=4 integral_(Gj intersect B_R)|grad b_j|^2
                       =2 Fwd R+O(log R),
    integral_(Gj intersect B_R)|v_j|^2
                       =(E_D/k)R+O(log R),
    integral_(Gj intersect B_R)|f_j|^2
                       =16k E_D R+O(log R).             (5.4)

These costs are not finite outgoing energies. For completeness, any smooth
angular amplitude c satisfies

    integral_S2 exp(2ikr(t-1))c(omega)domega=O(r^-1).     (5.5)

Average c over rotations about d and integrate once in t from -1 to 1;
the average is smooth up to both endpoints. This proves (5.5) with its
endpoint terms retained. With z=p^2 conjugate(s), the leading real
Helmholtz energy of z-s is

    4k^2 w [ |F|^2
                 +Re(exp(2ikr(t-1))conjugate(F)^2) ]
                                      /(16pi^2 r^2).

Its nonoscillatory sphere integral is 2 Fwd. The oscillatory part is
O(r^-1) after sphere integration, and all differentiated remainder terms
contribute O(r^-1) there as well. Radial integration proves (5.4).
The other two formulas follow directly from the A expansion and |f|=4k|v|.
The constant term and O(log R) are allowed to depend on the unchanged
original geometry and source; they are not claimed small.

The signed flux and the full source-work pairing also have definite values:

    lim_R Im integral_SR conjugate(e)partial_r e
          =2 gamma integral_S2 t|F|^2
          =2 Im F(d)-Fwd/k,
    lim_R Re integral_SR conjugate(e)partial_r e=0,
    Re integral_(Gj intersect B_R) conjugate(e_j)f_j
          =-2 Fwd R+O(log R),
    lim_R Im integral_(Gj intersect B_R) conjugate(e_j)f_j
          =2 Im F(d)-Fwd/k.                            (5.6)

To see every cross term, the leading sphere integrand, after pulling
surface area back to the unit sphere, is

    ik/(16pi^2) {2t|F|^2
              -(2t-1)exp(2ikR(t-1))conjugate(F)^2
              -exp(-2ikR(t-1))F^2}.

Both oscillatory integrals tend to zero by (5.5); the nonoscillatory term
gives the flux in (5.6). Green on the own exterior truncation, using
e_j=0 on its complete inner wall, gives

    (e_j,f_j)_(Gj intersect B_R)
       =integral_SR conjugate(e)partial_r e-Q_j^e(R).

This proves the source-work formulas, including the forward optical term.
The limiting flux in (5.6) has no asserted sign. In particular neither
this flux nor the bulk forcing can be replaced by the outgoing norm E_D.

## 6. Mixed Green: the forward term is paid before cancellation

At every point of the complete own wall,

    v_j=delta_j q_j,
    partial_nu_j v_j=d_T.grad_Gamma_j q_j
                         -h_Gamma_j delta_j q_j-ikq_j,
    e_j=0,       partial_nu_j e_j=p^2 conjugate(q_j)-q_j. (6.1)

Here d_T=d-delta_j nu_j and h_Gamma_j=div_Gamma_j nu_j.
The first two formulas are minus the accepted v_D traces. The last
formula has no derivative-of-p contribution because U_j vanishes there.
Define the complex original-source wall moment

    C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2.

For every sufficiently large R, Green gives, with the material-outward
wall normal and hence the negative inner fluid normal,

    4ik integral_(Gj intersect B_R) p^2 conjugate(v_j)^2
      = B_R(v,e)-C_j^p-Fwd,
    B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                    -e partial_r conjugate(v)]. (6.2)

The Fwd term in this equation is indispensable: the complete own-wall
pairing is C_j^p-integral delta_j|q_j|^2=C_j^p+Fwd.

Here is its exact outer-sphere evaluation. For z=p^2 conjugate(s),
B_R(v,z) has leading integrand

    2ik t exp(2ikR(t-1))conjugate(A)conjugate(F)/(16pi^2),

whose integral tends to zero by (5.5). The forward endpoint also has
A(d)=0. The outgoing-outgoing part is

    lim_R B_R(v,s)=2i gamma integral_S2 F conjugate(A)
                 =-Fwd.

Since e=z-s, one obtains

    lim_R B_R(v,e)=Fwd,
    C_j^p=-4ik lim_R integral_(Gj intersect B_R)
                                      p^2 conjugate(v_j)^2. (6.3)

The integral in (6.3) is the spherical improper limit furnished by (6.2),
not an absolutely convergent exterior volume norm. The two appearances
of Fwd cancel ONLY after the full source and outgoing cross term have
been evaluated. No new opposite sign remains from this pairing.

## 7. Both walls and every hidden-fluid contribution

Use R enclosing both original materials. Up to sets of volume zero,

    Gj intersect B_R=(E intersect B_R) disjoint union O_j.

All e_j,v_j,f_j agree on E. The filled-domain calculations thus give
the exact finite-radius decompositions

    integral_(Gj intersect B_R)|grad b_j|^2
        =integral_(E intersect B_R)|grad b|^2+k^2N_j,
    integral_(Gj intersect B_R)|v_j|^2
        =integral_(E intersect B_R)|v|^2+X_j+k^2N_j,
    integral_(Gj intersect B_R) conjugate(e_j)f_j
        =integral_(E intersect B_R) conjugate(e)f-4k^2N_j. (7.1)

In particular each source-work contribution from O_j is the real,
evaluated value -4k^2N_j. The corresponding full filled energy is
4k^2N_j. Subtracting the j=1 and j=2 formulas retains exactly those
finite offsets, while the exterior divergence is common.

For an explicit accounting of hidden fluid, let

    H=(G_1 intersect G_2) minus closure(E),
    M_1=D_2 intersect G_1,       M_2=D_1 intersect G_2.

Then, up to original-wall sets of zero volume,

    N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
    X_j=integral_Mj |partial_d U_j|^2
                                +integral_H |partial_d U_j|^2. (7.2)

The two terms over H use their respective OWN fields. Their differences
are never replaced by zero. This includes every bounded component,
even if there are infinitely many.

Subtracting (6.3) on the two complete original walls removes only the
common E integral and gives the finite, source-sensitive identity

    C_1^p-C_2^p=-4ik [ integral_O1 p^2 conjugate(v_1)^2
                           -integral_O2 p^2 conjugate(v_2)^2 ],
    |C_1^p-C_2^p| <=4k [X_1+X_2+k^2(N_1+N_2)]
                    <=8k^3(N_1+N_2).                  (7.3)

The first bracket equals the two material-piece integrals plus
integral_H p^2(conjugate(v_1)^2-conjugate(v_2)^2). This is its exact
hidden-fluid term. Estimate (7.3) is an actual full-source bound by
(4.1)-(4.2), not a freely prescribed wall moment. It has no opposite
phase-current sign and is not an estimate by a strict fraction of Fwd.

There is also a compact distributional check of every surface and bulk
source. Extend U_j by zero in D_j, calling the result W_j; put
H_0=W_1-W_2 and mu=q_1 delta_Gamma1-q_2 delta_Gamma2. Then H_0 is
compactly supported H^1, LH_0=mu, and T H_0 is the compact L^2 function

    1_G1 v_1-1_G2 v_2.

There is no derivative delta here, because W_j has zero trace at its
wall. Multiplication and conjugation give the complete equation

    L(JH_0)=Jmu+4ik J(T H_0).                           (7.4)

For distributions, Jmu means multiplication by p^2 after conjugation.
Writing hats for Fourier transform with exp(-i xi.x), evaluate (7.4)
on the radiation sphere k omega. Let xi=k(2d-omega). Then

    widehat(Jmu)(k omega)
       =conjugate((k^2-|xi|^2)widehat(H_0)(xi))
       =-4k^2 w conjugate(widehat(H_0)(xi)),
    4ik widehat(J T H_0)(k omega)
       =+4k^2 w conjugate(widehat(H_0)(xi)).              (7.5)

They cancel exactly. Thus transforming only the two wall densities and
discarding the bulk defect would create a spurious radiating source.
The compact calculation keeps the hidden field U_1-U_2 inside H_0 and
uses the actual source equation, not extra off-shell measurements.

## 8. Exact comparison with E_D/k and the remaining A2 inequality

The calculation has transferred the full spectral loss to the original
source and has evaluated its exterior cost. To identify precisely what
is and is not supplied, define on the unchanged fields

    S_j(R)=integral_(Gj intersect B_R)
                                  [2|grad b_j|^2-|v_j|^2],
    S_E(R)=integral_(E intersect B_R)
                                  [2|grad b|^2-|v|^2].

Equations (3.7),(5.4),(7.1) prove

    S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
    lim_R S_j(R)/R=lim_R S_E(R)/R=Fwd-E_D/k>0.           (8.1)

The complete bounded filled contribution is positive and finite. It
does not create an opposite sign; divided by R it tends to zero. Both
the Fwd growth coefficient and the E_D/k growth coefficient are carried
by the common unbounded exterior. Merely strengthening the compression
norm or the bounded-domain spectral gap does not change these identities.

For the A2 application, retain the exact accepted collar hypotheses and
the complete quantities C(s),L_j(s) in part6 of edce6d1507222d53. No such
collar is claimed for an arbitrary CB pair. That accepted identity is

    C(s)+L_j(s)=-Fwd.

Thus its proposed independent A2 lower bound

    L_j(s)>=-C(s)-E_D/k

is equivalent, on this same actual source, to Fwd<=E_D/k. The present
global multiplier realizes its exact unpaid comparison in either form

    lim_R S_E(R)/R <= 0,                                (8.2)

or, equivalently,

    lim_R Q_j^e(R)/(2R)
       <= (1/4) lim_R integral_SR |(partial_r-ik)e|^2.    (8.3)

The left side in (8.3) is Fwd and the right side is E_D/k, with EVERY
term evaluated in (5.3)-(5.6). An independent two-wall geometric proof
of (8.2) would be a contradiction to (1.1). None is supplied by the
bounded spectral loss: the exact filled term in (8.1) has the other
sign and only contributes a finite offset. The complete source moment
(7.3) is complex and bounded, not the signed exterior growth estimate
(8.2). Equation (4.5) shows why pairing the defect against its transformed
derivative cannot turn it into that estimate by discarding a bulk term.

This does not prove (8.2) impossible for a hypothetical distinct matching
pair. It identifies the additional physical comparison required for
this mechanism. No arbitrary outgoing test field is substituted for
the original source, and no statement about a uniform estimate on free
densities is used to reject an actual-pair estimate.


## 9. Detailed convergence, Green-domain, and scope checks

A smooth multiplier m with bounded derivatives through order two on
closure(O) takes C_c^infinity approximants to H_0^1 approximants, and
Delta(mz)=m Delta z+2grad m.grad z+(Delta m)z is L^2 for z in Dom(A_O).
This proves the product-domain claim for coordinate multiplication and
every m_a used in Section 2, without a boundary regularity theorem.
Pairing L_O((d.x)u)=2partial_d u with any y in H_O gives
(y,partial_d u)=(L_Oy,(d.x)u)/2=0.
The case a=0 of the compression bound is ||Pi||<=1.

The spectral coefficient of h is 4ik(e_l,Jv)/(k^2-lambda_l) away from
the full kernel. Since
sup_(lambda_l!=k^2) (1+lambda_l^2)/(k^2-lambda_l)^2 is finite, Parseval
gives convergence of this series in the graph norm of A_O. Moreover
sum |(e_l,Jv)|^2/|lambda_l-k^2|
 <=g_O^(-1)||Jv||^2<infinity.
The signed sum in (3.3) is therefore absolutely convergent, retaining
every lower eigenvalue, and gives the same Helmholtz energy by spectral
diagonalization. No sign has been attached to an individual denominator.

The correction estimates in (3.4) include the kernel. Since
||Pi Ju||<=||u||/sqrt(2), the triangle inequality gives
||Pi(Ju-u)||>=(1-1/sqrt(2))||u||.
Also ||Ju-u||^2=2N-2Re(u,Ju), while
|(u,Ju)|=|(u,Pi Ju)|<=N/sqrt(2). This proves the second bound.
The identity (u,f)=0 gives (Ju-u,f)=(Ju,f)=-4k^2 N.
Using the zero Dirichlet trace, its real part is minus the Helmholtz
energy of e. With e=-2ip b, the pointwise positive identity (3.6)
then proves all the filled b-integrals in (3.7).
If grad_(d-perp)u=0, zero extension of u, legitimate for H_0^1, has
zero transverse derivatives. Its Sobolev restrictions to almost every
transverse plane are constant, and compact support forces those
constants to be zero. Thus a nonzero u has a strictly positive last
quantity in (3.7).

For the weak conormal form, if eta belongs to H_0^1, the defining
distributional equation for z makes B_O(eta,z)=0. If instead L eta=0
weakly and z belongs to H_0^1, density gives
integral grad(conjugate eta).grad z-k^2 integral conjugate eta z=0.
The actual v is H^1(O), because the original field is smooth up to its
own wall in a bounded enclosing set. These observations prove (4.4)
from L_Oh=f and L_OPi w_0=0. They also justify the use of the full
H^1/H_0^1 conormal functional without assuming trace charts everywhere.

In (4.5) L(Jv) is the differential expression, not a declaration that
Jv lies in the Dirichlet operator domain. The actual U is smooth on
the closure of its filled region from its own fluid, so v,Tv and the
displayed source terms are L^2 there. Distributional integration by
parts using u in H_0^1 gives
(u,Tv)=(-partial_d u+ik u,v)=(-Tu,v)=-||v||^2.
Complex scalar conjugation in the first slot gives
(L(Jv),Ju)=-4ik(JTv,Ju)=-4ik(u,Tv), which proves the cancellation
with the sign printed in (4.5).

For the sphere averaging step (5.5), the rotation average about d of a
smooth function c on S^2 is a smooth function of t on [-1,1]. Near
each pole, Taylor expansion in two tangent coordinates followed by
circular averaging removes odd degrees and produces powers of
1-t^2; the same argument applied to derivatives gives endpoint
smoothness. Therefore integration by parts in
2pi integral_(-1)^1 exp(2ikr(t-1))bar c(t)dt bounds it by C/r,
including its endpoint terms. The actual F is smooth by its compact
source integral. Thus every stated oscillatory cross term has this
bound. Differentiating that same compact integral gives the uniform
O(r^-2) derivative remainders used in Sections 5--6. Sphere integration
of the energy remainder is O(1/r) and radial integration is O(log R),
while all flux remainders in Sections 5--6 tend to zero. This supplies
the finite-radius and full far-field justification for all those limits.

The hidden-domain decompositions in Section 7 are measure identities:
their omitted sets lie on Gamma_1 union Gamma_2, a volume-null set.
They use no finite-component decomposition and no equality of the fields
on H. Extending the zero-trace fields by zero creates no first-derivative
surface delta. Their difference vanishes on E and outside an enclosing
ball; hence H_0 is compactly supported H^1. The source equation follows
from the accepted distributional original-wall equation. Product
differentiation for a compact distribution z gives
L(Jz)=J(Lz)+4ik J(Tz).
Also hat(TH_0)(xi)=i(d.xi-k)hat H_0(xi) and
hat(Jz)(eta)=conjugate(hat z(2kd-eta)).
Since |k(2d-omega)|^2=k^2(5-4t), substitution gives both signs in
(7.5), with no off-shell physical measurement assumption.

Finally, all C(s),L_j(s) references in Section 8 mean the exact part 6
formulas of edce6d1507222d53 under every part 5 hypothesis. The sphere
origin used for this proof need not be the collar center: multiplying
F by the unit phase exp(ik omega.o) does not change E_D or Fwd.
The current proof does not use any collar for its parts 1--6 or for
the displayed identities for S_E. Only its conditional A2 translation
uses that additional geometry. Substituting the independently evaluated
limits (5.3) and (5.4) into (8.3) gives Fwd<=E_D/k exactly, and
(8.1) gives the equivalent nonpositive S_E growth target.
No such contrary estimate has been deduced from the spectral loss.

## 10. Prior method and non-conclusions

Harrell and Stubbe, Trace identities for commutators, with applications
to the distribution of eigenvalues, arXiv:0903.0563v1 (2009),
Theorems 2.1--2.2 with proofs, Section 3 Proposition 3.1 and formulas
(3.6)--(3.8), and the opening Section 6 unitary identities, record the
exponential-multiplier commutator/moment mechanism. Their operator G
is linear and domain-preserving, their H self-adjoint, and their P a
spectral projection. Here these correspond to m_a,A_O,Pi only after
the product-domain check. The antilinear J is introduced separately
using ordinary conjugation and the real Dirichlet operator.
The individual moments and compression bound have been derived in full
in Section 2; no abstract trace theorem is invoked as a proof premise.

Demirel and Harrell, On semiclassical and universal inequalities for
eigenvalues of quantum graphs, arXiv:0911.1896v1 (2009), Theorem 2.13
and the exponential step in the proof of Theorem 2.11, were a pointer
to that original method. No graph vertex, topology, or low-spectrum
ordering hypothesis is transferred to a filled domain.
These two citations acknowledge method overlap and do not furnish an
original scattering-source estimate.

The conclusion is exactly the complete modulation/source-cost statement.
All resonances, hidden fluid, original-wall source data and outgoing
cross terms remain. A1/A2, a weaker matching-pair contradiction, and
general CB/SC uniqueness remain unproved by this calculation.
It does not establish that an independent opposite geometric estimate
is impossible. The local polynomial transfer and the separate actual-plane
projection are outside this theorem and are not premises.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json.
codex
I’ll use the required sequential-verification, reference-checking, and report-synthesis skills to check the proof and its cited sources, then write the verdict JSON to the specified path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "rg --files .agents /home/ddd/src/Pharos/agents/skills/verify ../expert_guidance ../fact_graph/facts -g 'SKILL.md' -g 'GUIDANCE.md' -g 'edce6d1507222d53.md'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
../fact_graph/facts/edce6d1507222d53.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/edce6d1507222d53.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.

## intuition
The complete coefficient-one plane source makes equality of the translation and rotation radiation fields rigid: a real Killing flow crossing a physical wall would force the scattered wave to have constant modulus on an open fluid set. Full wall tangency then forces axial incidence and rotation invariance. The same original derivative traces have a quantitative mismatch on the exact accepted cosine collar; their full current matrix retains the source load and diagonal joint matching kernel.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "rg -n '\"(CB|SC|A1|A2|FF4)\"|CB connectedness|FF4' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "rg -n '"'^##|Do not cite|do not cite|withdraw|Liu|1610'"' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
20:## Historical guidance preserved below
40:## Stage05 initial actual control06:45UTC
43:## Stage05 content decision, actual07:42UTC
46:## Current final mathematical decision — 08:04UTC
64:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
118:## Current19:18UTC control update (supersedes earlier live statuses above)
134:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
148:## Actual interruption state
151:## Account choice resolved — same-stage recovery
154:## Source correction received in resumed main, 2026-10-11
157:## Response-commutator caution, 2026-10-11T06:53Z
160:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
164:## Operator status steering07:32UTC
167:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
172:## Stage04 live19:43 allocation

exec
/bin/bash -lc "sed -n '310,510p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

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

codex
The predecessor supports the one-obstacle identities at the scope used here. The filled-domain argument also justifies the zero trace without assuming the filled boundary is smooth. I’m checking the modulation formulas and Green identities next.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: John K Hunter Notes Partial Differential Equations Theorem 3.45 bounded open W01p compact embedding Lq ...
web search: 
web search: 'Theorem 3.45.'
web search: 
web search: 
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The modulation bounds and Green-identity signs check out through the exterior source-work calculation. Hunter’s cited results also match the stated hypotheses; the proof uses smooth-boundary regularity only on the original walls. I’m finishing the hidden-fluid, Fourier-cancellation, and conditional-collar checks.
web search: 
web search: Harrell Stubbe 0903.0563v1 Theorem 2.1 Theorem 2.2 Proposition 3.1 exponential multiplier unitary trace identities ...
web search: 
web search: 'Theorem 2.1'
web search: 
web search: 'unitary'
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
The remaining identities check out, including both terms in the Fourier cancellation and the hidden-fluid contributions. The cited papers support the method attribution, and the collar comparison stays within its explicit conditional scope. I found no errors or gaps and am writing the verification JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..76f6f0358224fd8bab80c9ff5f579dacf7cf8cfa
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..76f6f0358224fd8bab80c9ff5f579dacf7cf8cfa
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..76f6f0358224fd8bab80c9ff5f579dacf7cf8cfa
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..76f6f0358224fd8bab80c9ff5f579dacf7cf8cfa
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T204426Z_ceb5c09de675/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
127,208
{
  "verification_report": {
    "summary": "Verified Sections 0–10 sequentially against all seven parts of the statement. The filled-domain entrance establishes boundedness, H_0^1 membership and nontriviality without imposing smoothness on the filled boundary. The multiplier-domain argument, full-eigenspace compression bounds, resonant corrections, signed spectral expansions and convergence, and weak conormal identities are valid. The exterior calculations retain the cross terms and give the stated growth constants, flux limits and Green-identity signs. The hidden-fluid decompositions and Fourier cancellation retain both the surface and bulk sources. The statement of predecessor edce6d1507222d53 was checked: its one-obstacle assertions apply at the scope used, and its complete collar hypotheses are retained for the conditional consumer. External references were checked using arXiv theorem search followed by the original sources: [Hunter, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorems 3.45, 4.23, 4.25 and 4.30–4.31; [Harrell–Stubbe v1](https://arxiv.org/pdf/0903.0563v1), the cited commutator and exponential-multiplier identities; and [Demirel–Harrell v1](https://arxiv.org/pdf/0911.1896v1), the cited method attribution. Their hypotheses and roles match the proof. No critical errors, gaps, self-containment defects or hard-prohibition violations were found. The conditional comparison is an equivalence of proposed estimates, not a proof of A1, A2 or uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
