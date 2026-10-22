---
fact_id: 184062570f94c998
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2, 9777c4cd61c4e2fd]
glossary_introduces: {}
external_refs: [{"key": "BM88", "authors": ["Edward Bierstone", "Pierre D. Milman"], "title": "Semianalytic and subanalytic sets", "arxiv": null, "year": 1988, "cited_for": "Proposition 2.10 and Corollary 2.11 (printed p. 14), Theorem 3.14 (printed p. 21); original definitions and proofs read", "grounding_scope": "Secondary search matches only; original BM88 proof is the carrying source", "grounding_search_matches": ["arXiv:2110.02397 Proposition 3.9", "arXiv:math/0608300 Theorem 3.1"], "paper_id": "DOI:10.1007/BF02699126", "source_url": "https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf"}]
---

## statement
# Actual interior nodal-flux classification

Fix k>0 and d in S^2 before choosing two nonempty bounded open sets
D_-,D_+ in R^3 with closure(D_-) compactly contained in D_+.
Their complete boundaries Gamma_± are smooth, embedded and one-sided;
each material, each complete boundary, and each own exterior
G_±=R^3 minus closure(D_±) is connected, with the materials path connected.
These are the original CB obstacles. Use only the incident plane
p(X)=exp(ik d.X), with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on the respective complete wall, and
have outgoing scattered fields. Assume equality of the full complex
far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Let Omega=D_+ minus closure(D_-), U=U_-[p], L=Delta+k^2, and
q=partial_nu- U on the complete inner wall Gamma_-.
The normals nu_± point out of the respective materials.
Accepted facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd give the actual
outgoing Green kernel G_out, L_X G_out(X,y)=-delta_y, and
P(X,y)=partial_nu_y G_out(X,y) for y in Gamma_-.
For every real h in L^2(Gamma_-) put, strictly away from that wall,

 v_h(X)=-integral_Gamma- h(y)q(y)P(X,y)dS_y.                 (1.1)

This is the accepted extension of the actual shape response; for smooth
h its complete inner trace is -hq. On each fixed compact interior set
and a neighborhood of it, Lv_h=0 and

 ||v_h||_C^j <= C_j ||h||_L2,  j=0,1,2,... .              (1.2)

Indeed the separated complete kernel and all its indicated derivatives
are smooth on that compact set times Gamma_-; differentiation of (1.1)
and Cauchy--Schwarz give (1.2). Neither these bounds nor the arguments
below are asserted uniformly when the compact set approaches Gamma_-.
The actual field U is real analytic on Omega (in fact on G_-), solves
LU=0, and is not identically zero on any nonempty open subset. The latter
follows from analytic continuation in connected G_- and
U(X)=exp(ik d.X)+O(|X|^-1) at infinity.

Let Z={X in Omega:U(X)=0}. Off Z write

 S=|U|^2, omega=U/|U|, J=Im(bar U grad U),
 W_h=Im(bar U grad v_h-v_h grad bar U),
 A_h=Re(v_h/U), B_h=Im(v_h/U), e=|J|^2/S.

Take an arbitrary real smooth 2pi-periodic function f. Expressions
f(theta), f'(theta), f''(theta) mean the well-defined functions of omega
obtained from any local argument theta. Define off Z

 V_(h,f)=f(theta)W_h+f'(theta)B_h J,
 ell_(h,f)=f''(theta)B_h e
              +f'(theta)(2A_h e+2J.grad B_h).             (1.3)

Values on Z may be set to zero. That convention does not affect volume
integrals or distributions, because Z has Lebesgue measure zero as
proved below.

Define R intrinsically as the set of points X of Z having a neighborhood
in which Z is an embedded real analytic hypersurface and grad U(X)!=0.
It is a relatively open subset of Z. No existence, connectedness, or
global orientability of R is asserted. On any of its oriented local
patches choose a unit normal n, let a=partial_n U, choose a local
argument theta_a of the nonzero complex function a, and put

 c_h=-Im(v_h bar a)
     =integral_Gamma- h(y)Im[q(y)P(X,y)bar a(X)]dS_y.       (1.4)

All surface integrals below use Euclidean area H^2.

The proposed actual-interior conclusion is the following.

**Interior distribution and cutoff limit.** The set E=Z minus R is
relatively closed in Omega, H^2(E)=0 locally, and H^2(Z cap K)<infinity
for every compact K contained in Omega. Moreover

 V_(h,f) belongs to L^infinity_loc(Omega),
 ell_(h,f) belongs to L^1_loc(Omega),
 div V_(h,f)=ell_(h,f) dX + mu_(h,f)                     (1.5)

as distributions on Omega, where the locally finite signed measure is

 dmu_(h,f)|R=[f(theta_a)-f(theta_a+pi)]c_h dH^2,
 mu_(h,f)(E)=0.                                          (1.6)

The displayed density is independent of the local orientation. The
measure is carried by R; its topological support can include points of
E that are limit points of R. In particular (1.6) asserts no mass on
any rank-deficient exceptional stratum, not that its closed support
must avoid every such point.

For each fixed compact K strictly inside Omega, there is an integrable
function G_K depending only on U, K and the chosen larger interior
neighborhood, such that, off Z in K,

 |V_(h,f)|<=C_(K,f)||h||,
 |ell_(h,f)|<=C_(K,f)||h|| G_K,
 ||mu_(h,f)||_(TV,K)<=C_(K,f)||h||.                       (1.7)

Here and throughout, ||h|| denotes its real L^2(Gamma_-) norm. No
phase-compatibility equation Ah=0 is used in (1.5)--(1.7).

Let chi be smooth on [0,infinity), zero on [0,1], one on [4,infinity),
with 0<=chi<=1; monotonicity is unnecessary. Set
chi_epsilon=chi(S/epsilon^2). Then the signed measures

 nu_(epsilon,h,f)=V_(h,f).grad chi_epsilon dX             (1.8)

have uniformly bounded total variation on every compact interior set
for ||h||<=1, and converge locally weakly as measures to mu_(h,f).
For each fixed smooth compactly supported psi, the convergence

 integral psi V_(h,f).grad chi_epsilon
       -> integral_R psi[f(theta_a)-f(theta_a+pi)]c_h dH^2 (1.9)

is uniform on the entire actual L^2 source unit ball. It holds along
the full epsilon limit, not merely a selected sequence of regular
levels. The same uniform weak convergence holds for each fixed
continuous compactly supported test.

**Individual components.** For any connected component C of Omega minus
Z, the same assertions hold with V and ell replaced by 1_C V and
1_C ell. At a local oriented sheet, let iota_C^+ and iota_C^- indicate
whether its respective positive and negative local sides belong to C.
Each indicator is locally constant along a sufficiently small connected
sheet patch. The corresponding measure is

 dmu_(C,h,f)|R=
    [iota_C^+ f(theta_a)-iota_C^- f(theta_a+pi)]c_h dH^2.   (1.10)

It charges no point of E. Thus

 div(1_C V)=1_C ell dX+mu_(C,h,f),
 integral_C psi V.grad chi_epsilon -> integral psi dmu_(C,h,f).
                                                               (1.11)

The bounds and convergence estimates below are independent of C. No
global finiteness of components, smooth component boundary or global
phase is assumed. If both local sides belong to the same C, both terms
in (1.10) remain; if only one belongs to C, its one-sided flux remains.


**Complete source kernels, retained rigid controls, and strict scope.**

For a fixed compactly supported smooth or continuous psi, the surviving
source functional is entirely explicit. Set

 K_(psi,f)(y)=integral_R psi(X)[f(theta_a(X))-f(theta_a(X)+pi)]
                         Im[q(y)P(X,y)bar a(X)]dH^2_X.    (8.3)

Only R in the support of psi contributes. It has finite area; the
integrand is bounded and orientation independent. Consequently Fubini
and Cauchy--Schwarz justify

 integral psi dmu_(h,f)=integral_Gamma- h(y)K_(psi,f)(y)dS_y,
 |integral psi dmu_(h,f)|<=C_(psi,f)||h||.                 (8.4)

The kernel is real and C^infinity in y on the complete Gamma_-: each
y derivative of qP is uniformly bounded on the separated compact
set times Gamma_-, and differentiation under the finite-area integral
is valid. No factor q is moved outside an imaginary part. For a
component replace the phase bracket in(8.3) by the bracket in(1.10).
It remains bounded and orientation independent; the same smooth-kernel
and source-ball statements follow. This also defines the functional
for every real L^2 source, not just smooth controls.

## 9. Parity, retained rigid controls, and exact non-conclusions

For the two-sided full-interior formula, a pi-periodic f makes(1.6)
zero for every actual source, before imposing any wall phase equation.
An antiperiodic f, f(theta+pi)=-f(theta), gives density2f(theta_a)c_h.
An arbitrary periodic f gives exactly its displayed difference; no
test class has been replaced. For a single component the pi-periodic
cancellation is available only when both adjacent sides belong to
that component. Its general formula remains(1.10).

The accepted actual rigid controls from ccec61f8b1a236b2 are

 v_b=ik(d.b)U-b.grad U, h_b=b.nu_-,
 v_K=-(KX).grad U, h_K=(KX).nu_-, K^T=-K, Kd=0.

At every regular interior sheet they have respectively
v_b=-(b.n)a and v_K=-((KX).n)a. Thus c_h=0 there; by the complete
classification above their entire interior singular measure vanishes.
This uses real physical displacements, not freely chosen traces.
It does not assert that these controls span a phase-compatible domain.

For comparison with the existing control problem, let
r=partial_nu+ U, A h=Im(bar r v_h|Gamma_+),
Hcal=ker A in real L^2, and
Hcal_0=closure_L2(Hcal cap C^infinity(Gamma_-;R)).
The present theorem is valid on all actual real L^2 sources and hence
on either of these spaces, but it proves neither that(8.3) annihilates
Hcal_0 nor that its value is nonzero for some admissible source.
It does not identify Hcal_0 with Hcal. The original outer primitive
divisor conditions of accepted9777c4cd61c4e2fd remain separate.

There is a precise simplification of the remaining INTERIOR condition.
For any one actual source h, the following are equivalent:

 (i) mu_(h,f)=0 on Omega for every smooth periodic f;
 (ii) mu_(h,cos)=mu_(h,sin)=0 on Omega;
 (iii) c_h(X)=-Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

The implication(i)->(ii) is immediate. For(ii)->(iii), the two
densities in(1.6) are2cos(theta_a)c_h and2sin(theta_a)c_h.
Their vanishing as measures forces c_h=0 almost everywhere on
each sheet patch, since cos^2(theta_a)+sin^2(theta_a)=1.
Continuity of the actual traces on that patch makes it zero at
every point: any nonzero value would persist on a patch of positive
surface area. Formula(1.6) proves(iii)->(i). No sign or positivity
argument is used. If R is empty, all three conditions are vacuous.

Accordingly, simultaneous vanishing of all these interior defects
for all h in Hcal_0 is equivalent to the still-unproved exact
source condition

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                         for every X in R.               (9.1)

The normal orientation changes the kernel's sign and not the
condition. Each point kernel is a smooth real L^2 source function
by compact interior separation. By the definition of Hcal_0 and
continuity of these point functionals, testing every smooth h in
ker A is equivalent to testing Hcal_0. This does not replace Hcal_0
by the full L^2 kernel Hcal. Equation(9.1) is an INTERIOR phase
condition; it is not the original outer real-divisor M_j condition.
The distribution identity proves neither(9.1) nor its failure.

All statements are local on arbitrary compact subsets of the ACTUAL
shell interior. They are not uniform at the physical walls and do not
justify taking psi=1 on the whole shell or reversing the wall-distance
and zero-cutoff limits. Critical inner-wall strata, higher outer
multiplicities and other wall degeneracies retain their existing
unpaid estimates. The regular and conditional simple-outer-wall
calculations of round14 are not enlarged by this interior theorem.

MAIN29's parameter-dependent measure cusp is not a premise, and no
exchange between differentiation in a field parameter and an
unregularized phase measure is asserted. The result is the complete
interior distribution identity and its source-functional defect. It
does not preserve an equal-data deformation, force any real outer
divisor moment, or exclude an isolated original equal-data pair.
General N, X, CB and SC uniqueness remain OPEN.

## proof
# Actual interior nodal flux: regular-sheet source measure and removable remaining strata

Worker max, controlled round15, stage20261011T061631Z.
AUTHOR DERIVATION v3 — UNVERIFIED; no fact_submit is authorized or called.
This is one complete intermediate candidate. Its internal analytic and
measure-theoretic steps are not separately promoted to facts.

## 1. Actual setting and statement

Fix k>0 and d in S^2 before choosing two nonempty bounded open sets
D_-,D_+ in R^3 with closure(D_-) compactly contained in D_+.
Their complete boundaries Gamma_± are smooth, embedded and one-sided;
each material, each complete boundary, and each own exterior
G_±=R^3 minus closure(D_±) is connected, with the materials path connected.
These are the original CB obstacles. Use only the incident plane
p(X)=exp(ik d.X), with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on the respective complete wall, and
have outgoing scattered fields. Assume equality of the full complex
far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Let Omega=D_+ minus closure(D_-), U=U_-[p], L=Delta+k^2, and
q=partial_nu- U on the complete inner wall Gamma_-.
The normals nu_± point out of the respective materials.
Accepted facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd give the actual
outgoing Green kernel G_out, L_X G_out(X,y)=-delta_y, and
P(X,y)=partial_nu_y G_out(X,y) for y in Gamma_-.
For every real h in L^2(Gamma_-) put, strictly away from that wall,

 v_h(X)=-integral_Gamma- h(y)q(y)P(X,y)dS_y.                 (1.1)

This is the accepted extension of the actual shape response; for smooth
h its complete inner trace is -hq. On each fixed compact interior set
and a neighborhood of it, Lv_h=0 and

 ||v_h||_C^j <= C_j ||h||_L2,  j=0,1,2,... .              (1.2)

Indeed the separated complete kernel and all its indicated derivatives
are smooth on that compact set times Gamma_-; differentiation of (1.1)
and Cauchy--Schwarz give (1.2). Neither these bounds nor the arguments
below are asserted uniformly when the compact set approaches Gamma_-.
The actual field U is real analytic on Omega (in fact on G_-), solves
LU=0, and is not identically zero on any nonempty open subset. The latter
follows from analytic continuation in connected G_- and
U(X)=exp(ik d.X)+O(|X|^-1) at infinity.

Let Z={X in Omega:U(X)=0}. Off Z write

 S=|U|^2, omega=U/|U|, J=Im(bar U grad U),
 W_h=Im(bar U grad v_h-v_h grad bar U),
 A_h=Re(v_h/U), B_h=Im(v_h/U), e=|J|^2/S.

Take an arbitrary real smooth 2pi-periodic function f. Expressions
f(theta), f'(theta), f''(theta) mean the well-defined functions of omega
obtained from any local argument theta. Define off Z

 V_(h,f)=f(theta)W_h+f'(theta)B_h J,
 ell_(h,f)=f''(theta)B_h e
              +f'(theta)(2A_h e+2J.grad B_h).             (1.3)

Values on Z may be set to zero. That convention does not affect volume
integrals or distributions, because Z has Lebesgue measure zero as
proved below.

Define R intrinsically as the set of points X of Z having a neighborhood
in which Z is an embedded real analytic hypersurface and grad U(X)!=0.
It is a relatively open subset of Z. No existence, connectedness, or
global orientability of R is asserted. On any of its oriented local
patches choose a unit normal n, let a=partial_n U, choose a local
argument theta_a of the nonzero complex function a, and put

 c_h=-Im(v_h bar a)
     =integral_Gamma- h(y)Im[q(y)P(X,y)bar a(X)]dS_y.       (1.4)

All surface integrals below use Euclidean area H^2.

The proposed actual-interior conclusion is the following.

**Interior distribution and cutoff limit.** The set E=Z minus R is
relatively closed in Omega, H^2(E)=0 locally, and H^2(Z cap K)<infinity
for every compact K contained in Omega. Moreover

 V_(h,f) belongs to L^infinity_loc(Omega),
 ell_(h,f) belongs to L^1_loc(Omega),
 div V_(h,f)=ell_(h,f) dX + mu_(h,f)                     (1.5)

as distributions on Omega, where the locally finite signed measure is

 dmu_(h,f)|R=[f(theta_a)-f(theta_a+pi)]c_h dH^2,
 mu_(h,f)(E)=0.                                          (1.6)

The displayed density is independent of the local orientation. The
measure is carried by R; its topological support can include points of
E that are limit points of R. In particular (1.6) asserts no mass on
any rank-deficient exceptional stratum, not that its closed support
must avoid every such point.

For each fixed compact K strictly inside Omega, there is an integrable
function G_K depending only on U, K and the chosen larger interior
neighborhood, such that, off Z in K,

 |V_(h,f)|<=C_(K,f)||h||,
 |ell_(h,f)|<=C_(K,f)||h|| G_K,
 ||mu_(h,f)||_(TV,K)<=C_(K,f)||h||.                       (1.7)

Here and throughout, ||h|| denotes its real L^2(Gamma_-) norm. No
phase-compatibility equation Ah=0 is used in (1.5)--(1.7).

Let chi be smooth on [0,infinity), zero on [0,1], one on [4,infinity),
with 0<=chi<=1; monotonicity is unnecessary. Set
chi_epsilon=chi(S/epsilon^2). Then the signed measures

 nu_(epsilon,h,f)=V_(h,f).grad chi_epsilon dX             (1.8)

have uniformly bounded total variation on every compact interior set
for ||h||<=1, and converge locally weakly as measures to mu_(h,f).
For each fixed smooth compactly supported psi, the convergence

 integral psi V_(h,f).grad chi_epsilon
       -> integral_R psi[f(theta_a)-f(theta_a+pi)]c_h dH^2 (1.9)

is uniform on the entire actual L^2 source unit ball. It holds along
the full epsilon limit, not merely a selected sequence of regular
levels. The same uniform weak convergence holds for each fixed
continuous compactly supported test.

**Individual components.** For any connected component C of Omega minus
Z, the same assertions hold with V and ell replaced by 1_C V and
1_C ell. At a local oriented sheet, let iota_C^+ and iota_C^- indicate
whether its respective positive and negative local sides belong to C.
Each indicator is locally constant along a sufficiently small connected
sheet patch. The corresponding measure is

 dmu_(C,h,f)|R=
    [iota_C^+ f(theta_a)-iota_C^- f(theta_a+pi)]c_h dH^2.   (1.10)

It charges no point of E. Thus

 div(1_C V)=1_C ell dX+mu_(C,h,f),
 integral_C psi V.grad chi_epsilon -> integral psi dmu_(C,h,f).
                                                               (1.11)

The bounds and convergence estimates below are independent of C. No
global finiteness of components, smooth component boundary or global
phase is assumed. If both local sides belong to the same C, both terms
in (1.10) remain; if only one belongs to C, its one-sided flux remains.

## 2. Precisely used external analytic geometry

The original source is Edward Bierstone and Pierre D. Milman,
*Semianalytic and subanalytic sets*, Publications mathematiques de
l'IHES67 (1988),5--42, DOI10.1007/BF02699126, original published PDF:
https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf .
It has no arXiv identifier. The original PDF and one text extraction
have been retained. The carrying statements and their proofs were read,
not inferred from a later paper or a theorem name.

The source's Definition2.1, printedp10, calls a set semianalytic when,
in a neighborhood of each ambient point, it is described by finitely
many Boolean combinations of equalities and strict inequalities of real
analytic functions. Definition3.1, p16, calls a set subanalytic when
locally it is a coordinate projection of a relatively compact
semianalytic set in a product with a real analytic manifold.
Definition3.2 calls a mapping subanalytic when its graph is subanalytic.
Thus a restriction of an analytic coordinate projection to any of the
relatively compact semianalytic sets used below has a semianalytic
graph and is a subanalytic map in exactly that sense.

We use two complete source statements, in the following notation.

(BM-S) Proposition2.10 and Corollary2.11, printedp14: a locally finite
family of semianalytic subsets of a real analytic manifold has a
compatible locally finite partition of the ambient manifold into
connected semianalytic real analytic submanifolds. Compatibility means
each specified set is a union of strata. If one distinct stratum meets
the closure of another, it lies in that closure and has strictly
smaller dimension. Proposition2.10 gives the finite local version by
completing any finite list of analytic defining functions to a
separating family; the corollary gives the locally finite version.
Their proof constructs the strata by Weierstrass preparation,
one-dimensional polynomial root/sign partitions, and induction;
the simple-root derivative in that proof proves analyticity of strata.

(BM-F) Theorem3.14, printedp21: if M,N are real analytic manifolds,
X is a relatively compact subset of M, and phi:X->N is a subanalytic
map, then the number of connected components of phi^{-1}(y) has a
finite bound on a neighborhood of each y in N. In particular a compact
set of target points has one finite bound by a finite open cover.
The theorem does not require phi to have full rank or its fibers to
be regular. Its original proof reduces to relatively compact
semianalytic graphs, uses the constant-rank pieces of Lemma3.4,
handles zero-dimensional fibers by Lemma3.7, and cuts higher-dimensional
fibers by critical points of the positive function in Lemma3.4(3).
The proofs of Lemmas3.4,3.6,3.7 and Theorem3.10 needed for that reading
were also read in the original pp16--19.

Matlas search independently located the exact fiber statement in
arXiv:2110.02397, Proposition3.9, and the stratification statement in
arXiv:math/0608300, Theorem3.1. These search matches ground the source
identification; they are not substituted for the original carrying
statements or credited as original-source proof reads. The original
BM paper's later uniformization theorem0.1 and proof5.1 were inspected,
but are NOT needed in this argument.

All applications below use finite-dimensional open subsets of Euclidean
space, analytic U on a neighborhood of a closed interior cube, analytic
derivatives of its two real components, and coordinate projections.
The sets are bounded inside that neighborhood. No analyticity of the
physical inner wall, source h, or periodic test f is required.

## 3. Actual zero geometry and local sheet area

Fix open cubes Q compactly contained in Q' compactly contained in Omega,
with U analytic on a neighborhood of closure(Q'). Such cubes form a
cover of every compact interior set. Apply (BM-S) to

 Z={Re U=Im U=0},
 Zcrit={Re U=Im U=0, grad Re U=grad Im U=0},

and restrict a compatible locally finite stratification to a compact
neighborhood of Q. Only finitely many strata meet that neighborhood.
The set Z contains no open ball, by nontriviality of U. Consequently
every stratum of Z has dimension at most2. Each stratum has zero
three-dimensional volume, as follows by its countable smooth graph
charts and ordinary change of variables. Thus Z has volume zero.

There is no two-dimensional stratum in Zcrit. Suppose one existed and
take an analytic hypersurface patch inside it. In analytic Fermi
coordinates (s,n) the Helmholtz equation is

 partial_n^2 U+H(s,n)partial_n U+Delta_(g(n))U+k^2U=0,     (3.1)

where all coefficients are analytic, H is real, and Delta_(g(n)) is
the tangential metric Laplacian. The Cauchy traces U(s,0) and
partial_n U(s,0) both vanish identically on the patch. Equation(3.1)
makes partial_n^2 U(s,0)=0. Differentiate(3.1) m times in n. Every
term other than partial_n^(m+2) U is a coefficient times a tangential
derivative of some lower normal jet, so induction kills that jet too.
All normal jets vanish as analytic functions of s. Their tangential
derivatives vanish as well, and the convergent Taylor series of U
is zero near any patch point. Analytic continuation contradicts the
actual unit-plane behavior. This proves dim Zcrit<=1.

Compatibility with Zcrit now shows that every two-dimensional stratum
of Z is disjoint from Zcrit. At any point of such a stratum, no distinct
stratum of Z can accumulate: the frontier condition would force that
other stratum to have dimension larger than2. Local finiteness then
gives a neighborhood where Z is just that analytic hypersurface. These
points all belong to R. Conversely the points of Z not covered by the
two-dimensional strata form a finite union, locally, of strata of
dimension at most1. It follows that E=Z minus R is contained in that
union and H^2(E)=0. R is relatively open in Z by its definition,
so E is relatively closed. This proves the required exceptional-set
size from actual analyticity and the PDE; it was not assumed.

Local finiteness of sheet area needs a further argument; dimension
alone is not being used as an area bound. Write u=Re U, w=Im U. For
g=u or w and i=1,2,3 let

 T_(g,i)={X in Q': U=0, partial_i g!=0,
                         3(partial_i g)^2>=|grad g|^2}.   (3.2)

These are relatively compact semianalytic sets in the analytic ambient
neighborhood. Each fiber of the projection pi_i deleting coordinate i
is discrete: g has nonzero derivative along that coordinate at every
point of the fiber. Each connected component of such a fiber is one
point. (BM-F), on the compact closure of pi_i(Q'), therefore bounds
its number of points by a finite N_(g,i).

Every point of R is in at least one T_(g,i), because at least one of
grad u,grad w is nonzero and one coordinate component has modulus at
least its length divided by sqrt(3). On R cap T_(g,i), grad g is normal
to the sheet; hence the tangential area Jacobian of pi_i is
|n_i|=|partial_i g|/|grad g|>=1/sqrt(3).

Cover this measurable sheet subset by countably many local projection
graph charts, and make them disjoint by assigning overlaps to the
first chart. Ordinary graph change of variables on the pieces gives

 integral_(R cap T_(g,i)) |n_i|dH^2
    =integral_(pi_i(Q')) #((R cap T_(g,i)) cap pi_i^-1(z)) dz
    <=N_(g,i) area(pi_i(Q')).                             (3.3)

Thus each sheet subset has finite area, and the six choices cover R.
Together with H^2(E)=0 this proves H^2(Z cap closure(Q))<infinity.
It also proves the local area statements on arbitrary compact sets by
a finite cube cover. The component count of the entire shell is never
used in this proof.

## 4. Integrability of the normalized phase through every stratum

Still work in a fixed interior cube Q' and write S=u^2+w^2. On S>0,
direct differentiation gives

 partial_i omega_1=-w(u partial_i w-w partial_i u)/S^(3/2),
 partial_i omega_2= u(u partial_i w-w partial_i u)/S^(3/2). (4.1)

Let N_(i,j)(X) be the respective analytic numerator in (4.1).
The two sets

 X_(i,j,+)={X in Q': S>0, N_(i,j)>0},
 X_(i,j,-)={X in Q': S>0, N_(i,j)<0}                     (4.2)

are relatively compact semianalytic sets. Applying (BM-F) to pi_i
gives bounds b_(i,j,+), b_(i,j,-) on the numbers of connected
components of every coordinate-line fiber, uniformly over the compact
closure of pi_i(Q'). Each fiber component in (4.2) is an open interval.
On it omega_j is smooth, bounded between -1 and1, and monotone with
the stated sign. Its integral of |partial_i omega_j| is at most2:
first integrate on compact subintervals and then take the increasing
limit. Points where the numerator is zero make no contribution.
Lines on which U vanishes on an interval are harmless because the
derivative density in this argument is set to zero on Z. Fubini gives

 integral_(Q' minus Z) |partial_i omega_j| dX
    <=2(b_(i,j,+)+b_(i,j,-)) area(pi_i(Q'))<infinity.       (4.3)

Let g_U=1+sum_(i,j)|partial_i omega_j| off Z, extended by1 on Z.
This expression is defined throughout Omega and is integrable on Q'.
Finite cube covers show that it is locally integrable on Omega.
It can serve as the G_K in(1.7) on a fixed compact set. This is an
integrability assertion for the
classical derivative on the complement, not an assertion that omega
is W^(1,1) across a real sheet. Its possible jump is retained below.

There is also a useful uniform bound for the amplitude cutoffs. Let

 Y_(i,+)={X in Q':partial_i S>0},
 Y_(i,-)={X in Q':partial_i S<0}.

(BM-F) uniformly bounds their coordinate-line components. S is
monotone on each such interval. The total variation of
chi(S/epsilon^2) on one interval is at most

 Var(chi)=integral_1^4 |chi'(t)|dt,

independently of epsilon. Where partial_i S=0 its derivative vanishes.
Integrating along the line and then transversely proves

 sup_(epsilon>0) integral_Q' |grad chi_epsilon|dX<=C_(Q',U,chi).
                                                               (4.4)

In (4.3) and (4.4) no sublevel-volume exponent, transverse-zero
assumption, smooth zero boundary or assertion about a generic source
has been inserted. The constants concern the one fixed analytic U.

## 5. Full source vector and the integrable divergence

Expansion using LU=Lv_h=0 gives div J=div W_h=0. Off Z one has

 W_h=S grad B_h+2A_h J,  grad theta=J/S.                  (5.1)

Product differentiation gives exactly div V_(h,f)=ell_(h,f) there.
Indeed div(fW)=f'J.W/S and div(f'B J)=f''B e+f'J.grad B;
inserting(5.1) yields(1.3). This repeats the carrying identity inside
the present proof; the unverified round14 text is not a premise.

The expression that controls all rank-deficient strata is

 B_h J=Im(v_h bar omega) Im(bar omega grad U),
 V_(h,f)=f(omega)W_h
       +f'(omega)Im(v_h bar omega)Im(bar omega grad U).   (5.2)

It follows that, even arbitrarily near Z,

 |V_(h,f)|<=C_f(|U||grad v_h|+|v_h||grad U|).             (5.3)

At a critical zero U=grad U=0 this vector tends to zero, but that
pointwise observation will not be used in place of an integrated
flux estimate.

Smooth functions f,f' on the unit circle have smooth extensions to
an annulus about it with first derivative bounds depending on the
C^2 norm of f. Differentiating(5.2) off Z and using the complete
C^2 bounds(1.2), as well as bounded derivatives of the fixed U,
therefore gives

 |grad V_(h,f)|<=C_(Q',f)||h||g_U,
 |ell_(h,f)|<=C_(Q',f)||h||g_U.                          (5.4)

This proves precisely the L^1 domination needed later, uniformly for
all actual real L^2 sources. In particular a raw estimate involving
|grad U|^2/|U| is not being integrated across real sheets.
Equations(5.3) and(4.4) also give

 sup_epsilon ||V_(h,f).grad chi_epsilon||_L1(Q')
       <=C_(Q',f,chi)||h||.                              (5.5)

The conditional rank-two chart in MAIN30 checks correctly: in its
coordinates U=u+iw, the annulus has volume O(epsilon^2), V is bounded,
and grad chi has size O(epsilon^-1), giving O(epsilon)||h|| flux.
The present proof does not infer coverage from that chart. Instead
(4.3)--(5.5) are valid at every actual interior zero, including
rank-one thin zeros and critical zeros.

## 6. The two-sided regular-sheet identity

On a compact patch of R choose signed Fermi distance n and surface
coordinates s, with n increasing along its chosen unit normal. The
Euclidean metric is dn^2+g_ab(s,n)ds^a ds^b. Put
H=partial_n log sqrt(det g_ab). Equation(3.1) at n=0 gives

 U(s,n)=n a(s)-(H(s,0)/2)n^2a(s)+O(n^3),
 v_h(s,n)=w_h(s)+n z_h(s)+O(||h|| n^2),  a!=0.           (6.1)

These are the actual fields on a separated patch. The remainders and
the derivatives used below are bounded uniformly on the source ball;
this patch has a fixed lower bound on |a|. Its n^2 coefficient divided
by a is real. Thus the two phase traces are theta_a and theta_a+pi,
with O(n^2) corrections, and direct multiplication gives

 J_tan=O(n^2), J_n=O(n^3), e=O(n^2),
 A_h,B_h=O(||h||/|n|),
 partial_n B_h=O(||h||/n^2),
 grad_s B_h=O(||h||/|n|), ell_(h,f)=O(||h|| |n|).          (6.2)

Here the tangential estimates are in equivalent smooth chart norms;
there are no normal-tangential metric terms in Fermi coordinates.
Moreover

 W_h|_(n=0)=c_h n_vector,
 (B_h J)_tan=O(||h|| |n|), (B_h J)_n=O(||h|| n^2),
 V_n|_(0+)=f(theta_a)c_h,
 V_n|_(0-)=f(theta_a+pi)c_h.                              (6.3)

Integrate div V=ell separately on n>delta and n<-delta against a
smooth test supported in the tube. The outward interface normals are
-n_vector and +n_vector respectively. Bounds(6.2)--(6.3) and ordinary
dominated convergence as delta decreases to zero give

 -integral V.grad psi
     =integral psi ell
       +integral_(n=0) psi [f(theta_a)-f(theta_a+pi)]c_h dH^2.
                                                               (6.4)

This proves the claimed sign as well as both traces. Reversing the
normal replaces a by -a, theta_a by theta_a+pi and c_h by -c_h;
the product in(6.4) is unchanged.

For a fixed component C, each sufficiently small half-tube is connected
and lies in one component of Omega minus Z. Repeat the two integrations
only on the included sides. The resulting jump is exactly(1.10).
It is also unchanged under reversal of the normal, which swaps the
two indicators. This proves the local componentwise formula without
requiring the two sides to be globally different components.

## 7. Integrated removal of all remaining actual strata

We give the cutoff argument explicitly. For a smooth test psi compactly
supported in Q, choose a compact neighborhood K_1 of its support inside
Q'. The set E cap K_1 is compact and H^2-null by Section3. For each
delta>0 small, its Hausdorff-null property and compactness provide a
finite cover by balls B(x_j,r_j), centered on E cap K_1, such that

 0<r_j<delta, sum_j r_j^2<delta,

and all doubled balls lie inside Q'. Choose smooth phi_j equal to1 on
the ball, supported in its double, between0 and1, with
|grad phi_j|<=C/r_j. Put

 eta_delta=1-product_j(1-phi_j).

Then eta_delta=1 in a neighborhood of E cap K_1, its support shrinks
to that set, and

 integral |grad eta_delta| <=C sum_j r_j^2<C delta,
 volume(supp eta_delta)<=C sum_j r_j^3<C delta^2.          (7.1)

The first estimate follows by differentiating the finite product and
using that the remaining factors have modulus at most1. This is the
actual W^(1,1) capacity estimate used here. No tubular-volume estimate
for an unproved stratification is hidden in it.

The test psi(1-eta_delta) is supported away from E. Its support has a
finite cover by zero-free patches and the regular-sheet tubes of
Section6. A smooth partition of unity and(6.4) give

 -integral V.grad[psi(1-eta_delta)]
  =integral psi(1-eta_delta)ell
   +integral_R psi(1-eta_delta)[f(theta_a)-f(theta_a+pi)]c_h dH^2.
                                                               (7.2)

On the left, the only new cutoff term is bounded in absolute value by

 ||psi||_infinity ||V||_infinity integral|grad eta_delta|
       <=C_(psi,f)||h|| delta ->0.                       (7.3)

The remaining volume terms converge by(5.4). The sheet term converges
by the finite area from(3.3), the bound |c_h|<=C||h|| and pointwise
eta_delta->0 off E. This proves(1.5)--(1.7).

The same argument with 1_C V and 1_C ell proves(1.10)--(1.11): the
vector is still bounded by(5.3), its off-sheet density is bounded by
(5.4), and its sheet density by2||f||_infinity |c_h|. All error bounds
are independent of C. Thus every actual rank-deficient interior
stratum is included. No distribution or measure concentrated on E
survives the integrated estimate(7.3).

## 8. Full epsilon limit and exact complete-source kernels

At a fixed positive epsilon, chi_epsilon vanishes in a neighborhood
of every point of Z. Direct integration of the classical divergence
off Z, or testing the now proved distribution identity, gives

 integral psi V.grad chi_epsilon
     =-integral chi_epsilon psi ell
      -integral chi_epsilon V.grad psi.                  (8.1)

For a component, 1_C chi_epsilon is smooth near the support of psi:
near Z it vanishes, and away from Z each point has a neighborhood in
one component. The identical formula holds with integrals over C.
This does not require a finite number of global components.

From(1.5) and(8.1), for a fixed smooth test psi and a slightly larger
compact K_2 strictly inside Omega,

 |integral psi V.grad chi_epsilon-integral psi dmu|
  <=C_(psi,f)||h|| integral_(K_2 cap {|U|<=2epsilon}) g_U dX. (8.2)

The right side tends to zero: g_U is integrable, Z has volume zero,
and the sublevel indicators converge almost everywhere to zero.
This proves uniform convergence on the actual source ball along the
full limit. The same bound holds for every component, uniformly in C.
It does not assert an algebraic convergence rate independent of the
given analytic field.

By(5.5) the measures on the left have uniformly bounded local total
variation. Approximate any continuous compactly supported test
uniformly by smooth tests supported in a fixed larger compact set.
The approximation errors are bounded by that variation bound and the
bound for mu, uniformly in h and C. Apply(8.2) to the smooth tests and
then send their uniform approximation error to zero. This proves the
claimed locally weak measure convergence, including its source-ball
uniformity for each fixed continuous test.

For a fixed compactly supported smooth or continuous psi, the surviving
source functional is entirely explicit. Set

 K_(psi,f)(y)=integral_R psi(X)[f(theta_a(X))-f(theta_a(X)+pi)]
                         Im[q(y)P(X,y)bar a(X)]dH^2_X.    (8.3)

Only R in the support of psi contributes. It has finite area; the
integrand is bounded and orientation independent. Consequently Fubini
and Cauchy--Schwarz justify

 integral psi dmu_(h,f)=integral_Gamma- h(y)K_(psi,f)(y)dS_y,
 |integral psi dmu_(h,f)|<=C_(psi,f)||h||.                 (8.4)

The kernel is real and C^infinity in y on the complete Gamma_-: each
y derivative of qP is uniformly bounded on the separated compact
set times Gamma_-, and differentiation under the finite-area integral
is valid. No factor q is moved outside an imaginary part. For a
component replace the phase bracket in(8.3) by the bracket in(1.10).
It remains bounded and orientation independent; the same smooth-kernel
and source-ball statements follow. This also defines the functional
for every real L^2 source, not just smooth controls.

## 9. Parity, retained rigid controls, and exact non-conclusions

For the two-sided full-interior formula, a pi-periodic f makes(1.6)
zero for every actual source, before imposing any wall phase equation.
An antiperiodic f, f(theta+pi)=-f(theta), gives density2f(theta_a)c_h.
An arbitrary periodic f gives exactly its displayed difference; no
test class has been replaced. For a single component the pi-periodic
cancellation is available only when both adjacent sides belong to
that component. Its general formula remains(1.10).

The accepted actual rigid controls from ccec61f8b1a236b2 are

 v_b=ik(d.b)U-b.grad U, h_b=b.nu_-,
 v_K=-(KX).grad U, h_K=(KX).nu_-, K^T=-K, Kd=0.

At every regular interior sheet they have respectively
v_b=-(b.n)a and v_K=-((KX).n)a. Thus c_h=0 there; by the complete
classification above their entire interior singular measure vanishes.
This uses real physical displacements, not freely chosen traces.
It does not assert that these controls span a phase-compatible domain.

For comparison with the existing control problem, let
r=partial_nu+ U, A h=Im(bar r v_h|Gamma_+),
Hcal=ker A in real L^2, and
Hcal_0=closure_L2(Hcal cap C^infinity(Gamma_-;R)).
The present theorem is valid on all actual real L^2 sources and hence
on either of these spaces, but it proves neither that(8.3) annihilates
Hcal_0 nor that its value is nonzero for some admissible source.
It does not identify Hcal_0 with Hcal. The original outer primitive
divisor conditions of accepted9777c4cd61c4e2fd remain separate.

There is a precise simplification of the remaining INTERIOR condition.
For any one actual source h, the following are equivalent:

 (i) mu_(h,f)=0 on Omega for every smooth periodic f;
 (ii) mu_(h,cos)=mu_(h,sin)=0 on Omega;
 (iii) c_h(X)=-Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

The implication(i)->(ii) is immediate. For(ii)->(iii), the two
densities in(1.6) are2cos(theta_a)c_h and2sin(theta_a)c_h.
Their vanishing as measures forces c_h=0 almost everywhere on
each sheet patch, since cos^2(theta_a)+sin^2(theta_a)=1.
Continuity of the actual traces on that patch makes it zero at
every point: any nonzero value would persist on a patch of positive
surface area. Formula(1.6) proves(iii)->(i). No sign or positivity
argument is used. If R is empty, all three conditions are vacuous.

Accordingly, simultaneous vanishing of all these interior defects
for all h in Hcal_0 is equivalent to the still-unproved exact
source condition

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                         for every X in R.               (9.1)

The normal orientation changes the kernel's sign and not the
condition. Each point kernel is a smooth real L^2 source function
by compact interior separation. By the definition of Hcal_0 and
continuity of these point functionals, testing every smooth h in
ker A is equivalent to testing Hcal_0. This does not replace Hcal_0
by the full L^2 kernel Hcal. Equation(9.1) is an INTERIOR phase
condition; it is not the original outer real-divisor M_j condition.
The distribution identity proves neither(9.1) nor its failure.

All statements are local on arbitrary compact subsets of the ACTUAL
shell interior. They are not uniform at the physical walls and do not
justify taking psi=1 on the whole shell or reversing the wall-distance
and zero-cutoff limits. Critical inner-wall strata, higher outer
multiplicities and other wall degeneracies retain their existing
unpaid estimates. The regular and conditional simple-outer-wall
calculations of round14 are not enlarged by this interior theorem.

MAIN29's parameter-dependent measure cusp is not a premise, and no
exchange between differentiation in a field parameter and an
unregularized phase measure is asserted. The result is the complete
interior distribution identity and its source-functional defect. It
does not preserve an equal-data deformation, force any real outer
divisor moment, or exclude an isolated original equal-data pair.
General N, X, CB and SC uniqueness remain OPEN.

## 10. Provenance and native status

The regular-sheet coefficient and both-sided parity were exposed by
round14, MAIN29 and operator1322; that overlap is counted once.
MAIN30's conditional transverse calculation was checked at its stated
scope. Neither exposed text is a fact-graph predecessor: its needed
calculation is supplied inside this candidate. The new part is the
full analytic-interior passage, with monotonic fiber bounds, local
sheet area, an explicit integrated exceptional-set cutoff, and the
uniform actual-source measure limit. All external hypotheses have
been checked in Sections2--4.

Fact-graph inputs: ccec61f8b1a236b2 and 9777c4cd61c4e2fd, only for
the actual source/analytic setting and rigid controls stated above.
Accepted0432438feecbf0d8 and e1a550f65eb9c368 are unchanged; neither
their energy estimates nor the unverified phase-measure variation is
used as a missing integrability premise. No native acceptance is
claimed for this candidate. Zero submission calls, zero helpers,
zero mathematical computations. Original reserve14:18:05.888300UTC
and absolute stop14:21:05.888300UTC remain binding.
