---
fact_id: 4cd51a75ed22d09d
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [edce6d1507222d53]
glossary_introduces: {}
external_refs: [{"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorem 3.45 and proof, printed pp.73--74: compact H_0^1 to L^2 embedding for arbitrary bounded open O in R^3. Sections 4.8--4.10, Theorems 4.23 and 4.25 and proofs, printed pp.105--109: variational compact self-adjoint resolvent and complete finite-multiplicity eigenbasis, with no simple first eigenvalue assumed. Boundary regularity 4.30--4.31 is inherited only at the smooth original-wall scope of predecessor edce6d1507222d53, never applied to the filled boundary.", "grounding": "Matlas query for bounded-open compact Dirichlet resolvent was run in B33; its 0801.4893 Theorem 3.1 hit includes an unneeded H^2 assertion and was not used. Original Hunter text and proofs were read directly in browser; main's exact source audit was also read.", "role": "direct standard input", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revised 18 June 2014"}, {"key": "HS2009", "authors": ["Evans M. Harrell II", "Joachim Stubbe"], "title": "Trace identities for commutators, with applications to the distribution of eigenvalues", "arxiv": "0903.0563", "year": 2009, "cited_for": "Prior exponential-multiplier method only: Theorems 2.1--2.2/proofs, Section 3 Proposition 3.1 and spectral moments (3.6)--(3.8), opening Section 6. No black-box trace theorem is used; all needed single-field moments are proved in this submission.", "grounding": "B32 exact Matlas search and original v1 read are recorded in its preserved SOURCE_SCOPE_LEDGER.md; B33 reread the indicated original text.", "role": "method provenance, not imported theorem", "version": "v1"}, {"key": "DH2009", "authors": ["Semra Demirel", "Evans M. Harrell II"], "title": "On semiclassical and universal inequalities for eigenvalues of quantum graphs", "arxiv": "0911.1896", "year": 2009, "cited_for": "Prior pointer only: Theorem 2.13 and the exponential-multiplier step in Theorem 2.11 proof through (2.24). No graph vertex or spectral-ordering hypotheses are imported.", "grounding": "B32 Matlas returned Theorem 2.13; exact v1 source and proof step reread in B33.", "role": "method pointer, not imported theorem", "version": "v1"}]
---

## statement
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

## proof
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

## intuition
A full Dirichlet eigenspace has a numerical plane-modulation loss, but applying that modulation to the unchanged physical field pays a nonzero resonant correction and a noncompact source. The exact exterior cost and all two-wall/hidden-fluid terms determine the S_E comparison; no contrary A2 estimate is asserted.
