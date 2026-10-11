started_at_utc: 2026-10-11T16:59:27.557369+00:00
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
session id: 01a12be7-b874-7020-94bf-750f48ea0fd4
--------
user
Run_id: 20261011T165927Z_110af7f800d2. Statement: # Actual interior nodal-flux classification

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

. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json.
codex
I’ll use the three required verification skills in order to check the proof, its cited facts, and the external theorems, then write the verdict JSON to the specified path.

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
/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g glossary.json -g ccec61f8b1a236b2.md -g 9777c4cd61c4e2fd.md /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z /home/ddd/src/Pharos/.agents/skills' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/.agents/skills/initialize/SKILL.md
/home/ddd/src/Pharos/.agents/skills/operate/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/ccec61f8b1a236b2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/9777c4cd61c4e2fd.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/research_archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/research_archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/baseline/live-before/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/inputs/baseline/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/ccec61f8b1a236b2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/9777c4cd61c4e2fd.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9777c4cd61c4e2fd
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: [{"key": "MAL1966", "authors": ["Bernard Malgrange"], "title": "Ideals of Differentiable Functions", "year": 1966, "cited_for": "Chapter III section 2 definitions and section 3 Corollaries 3.6 (analytic and formal division), 3.7 (Weierstrass preparation), Theorem 3.9 (factoriality); carrying Theorem 3.1 and Lemma 3.10 proofs read. The exact statements and two-real-variable applicability checks are in PROOF section 0. Chapter VI Theorem 1.1-prime is not used.", "arxiv_search_status": "A complete-statement query returned formal-ring analogues, none used. This book has no arXiv identifier.", "local_pdf": "stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf", "publisher": "Oxford University Press for the Tata Institute of Fundamental Research", "series": "TIFR Studies in Mathematics 3", "url": "https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf"}, {"key": "HUNTER2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Chapter 2 Theorems 2.7, 2.9 and 2.10, printed pages 23-25, including the proofs: harmonic gradient and factorial derivative bounds and Taylor analyticity. Applied to the real and imaginary parts of exp(k t)P(x,y) in four real dimensions. The uniform-in-y estimates and fixed complex-neighborhood argument are given in PROOF section 2.", "arxiv_search_status": "No arXiv identifier is assigned to these author notes; the original author PDF was read.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author notes, revision 18 June 2014 as checked in round7"}]
---

## statement
# Actual-source analytic lifting and the radiation of its jet tests

AUTHOR CANDIDATE — UNVERIFIED. Worker max, controlled round8.
No fact_submit is authorized in this round. This is one proposed
intermediate proposition, not a proof of general N, X, CB or SC uniqueness.
The mathematical predecessor is fact ccec61f8b1a236b2. Historical C055
outer-wall analyticity is reconstructed in the accompanying proof.

Fix \(k>0\), \(d\in S^2\), and the coefficient-one incident plane
\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
\(D_-\Subset D_+\) be the original strictly nested CB pair: both are
nonempty bounded open subsets of \(\mathbb R^3\), their complete boundaries
\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
complete boundary and own exterior \(G_\pm=\mathbb R^3\setminus\overline
D_\pm\) is connected. Here \(D_-\Subset D_+\) means
\(\overline D_-\) is compactly contained in \(D_+\).
Let \(U_\pm=p+s_\pm\) be their sound-soft total fields, with outgoing
\(s_\pm\), and assume equality of the complete complex far fields in FF4:
\[
 s_\pm(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).
\]
Put \(U=U_-\), \(\Omega=D_+\setminus\overline D_-\), and \(L=\Delta+k^2\).
Then \(U=0\) on both original walls. The normals \(\nu_\pm\) point out of
their respective materials, and
\[
 q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U.
\]
Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
with \(L_zG(z,x)=-\delta_x\), and
\(P(x,y)=\partial_{\nu_y}G(x,y)\) for \(y\in\Gamma_-\).
For real \(h\in L^2(\Gamma_-)\) define, away from the inner wall,
\[
 v_h(x)=-\int_{\Gamma_-}h(y)q(y)P(x,y)\,dS_y,\qquad Vh=v_h|_{\Gamma_+}.
 \tag{1}
\]
For smooth \(h\), this is exactly the outgoing physical shape derivative
with complete inner boundary value \(-hq\). Define real-linear operators
\[
 Ah=\operatorname{Im}(\overline r\,Vh),\qquad
 B(h,g)=Vh+rg .
\]
All \(L^2\) pairings below use surface area, and complex target spaces
are regarded as real when a real adjoint or orthogonality is specified.

The proposition has the following conclusions.

**1. Analytic actual traces, without an analytic-boundary assumption.**
The entire original outer wall is real analytic. The functions
\(r\) and \(Vh\) are real analytic in its analytic charts, for every
real \(L^2\) source \(h\). At each outer point the real germ
\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
cover and fixed complex neighborhoods of the chart centers, independent
of \(h\), on which the holomorphic extensions of
\(\operatorname{Re}Vh\) and \(\operatorname{Im}Vh\) have norm at most
\(C\|h\|_{L^2}\). All constants and neighborhoods depend on the fixed
pair. The zero set of \(r\) has surface measure zero; no distribution
supported on that set is discarded.

**2. The complete closed smooth-lifting domain.**
There exists a bounded real-linear operator
\(\mathcal Q:L^2(\Gamma_-;\mathbb R)\to C^\infty(\Gamma_+;\mathbb R)\),
where boundedness means
\(\|\mathcal Qh\|_{C^j}\le C_j\|h\|_{L^2}\) for every integer \(j\ge0\),
such that
\[
 \begin{split}
 \mathcal M
 &:=
 \{h\in L^2(\Gamma_-;\mathbb R):
          Vh=rc\text{ for a real }c\in C^\infty(\Gamma_+)\}\\
 &=\ker(V-r\mathcal Q).
 \end{split}                                                    \tag{2}
\]
Consequently \(\mathcal M\) is closed in real \(L^2\).
For \(h\in\mathcal M\), \(c=\mathcal Qh\) is unique, is in fact real
analytic, and has bounded holomorphic extensions on fixed smaller
neighborhoods in the finite cover. Its matching outer speed is
\(g_h=-\mathcal Qh\). The map \(h\mapsto g_h\) on \(\mathcal M\) is
compact into every fixed \(C^j\) space.

The complete smooth shape-matching domain is precisely
\(\mathcal M\cap C^\infty(\Gamma_-;\mathbb R)\). The projection of the
full \(L^2\) kernel of \(B\) is instead exactly
\[
 \mathcal M_2=
 \left\{h\in\ker A:
 c_h=\frac{\operatorname{Re}(\overline r\,Vh)}{|r|^2}
            \text{ on }\{r\ne0\}\text{ belongs to }L^2(\Gamma_+)\right\}.
 \tag{3}
\]
The outer \(L^2\) speed, when it exists, is uniquely \(-c_h\) almost
everywhere. Only \(\mathcal M\subset\mathcal M_2\subset\ker A\) is
asserted for the actual pair. No equality of these three spaces or
closedness of \(\mathcal M_2\) is asserted. Nor does (2) claim closedness
of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.

**3. Complete finite-jet source tests.**
In any analytic chart at \(x\in\Gamma_+\), let
\(R_N=\mathbb R[X_1,X_2]/(\text{monomials of total degree}>N)\);
\(J_x^N\) is the Taylor polynomial with factorial denominators.
Let
\[
 M_{x,N}:R_N\longrightarrow R_N+iR_N,\qquad
 c\longmapsto (J_x^N r)c\pmod{\deg>N}.
 \tag{4}
\]
An actual \(h\in L^2_\mathbb R\) lies in \(\mathcal M\) if and only if
\[
 \ell(J_x^N Vh)=0                                                \tag{5}
\]
for every \(x,N\) and every real functional \(\ell\) annihilating
\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
suffices to use all \(N\) at the finitely many centers of the adapted
cover in part 2. For \(h\in\ker A\), testing all zero points of \(r\)
instead of all outer points also suffices.

Every equation in (5) is the exact complete-inner-source moment
\[
 \ell(J_x^N Vh)=-\int_{\Gamma_-}h(y)K_{x,N,\ell}(y)\,dS_y,\qquad
 K_{x,N,\ell}(y)=
       \ell\!\left(J_{x,z}^N[q(y)P(z,y)]\right).                  \tag{6}
\]
The kernel is real and smooth. In particular \(q(y)\) remains inside
the real functional. A real basis of each finite cokernel in the
finite-center formulation gives a countable collection \(\mathscr K\)
of these actual kernels, and
\[
 \mathcal M=(\overline{\operatorname{span}_{\mathbb R}\mathscr K}
                    ^{\,L^2})^\perp .                         \tag{7}
\]

**4. The exact primitive-divisor remainder.**
At any outer point, in the real analytic germ ring, write
\[
 r=\rho(a_0+ib_0),\qquad \gcd(a_0,b_0)=1,                       \tag{8}
\]
where \(\rho\) is the greatest common divisor of \(\operatorname{Re}r\)
and \(\operatorname{Im}r\), with every prime multiplicity retained.
It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
need not be the unit ideal. For every actual \(h\in\ker A\), there is
a unique real analytic germ \(t_h\) such that
\[
 Vh=(a_0+ib_0)t_h.                                              \tag{9}
\]
A real smooth matching speed exists near that point exactly when
\(\rho\) divides \(t_h\) in the analytic germ ring.

More explicitly choose real linear coordinates \((z,t)\) and write
\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
distinguished of degree \(m\) in \(t\). For \(m=0\) there is no
remainder. Otherwise analytic division gives
\[
 t_h=DQ_h+\sum_{j=0}^{m-1}R_{h,j}(z)t^j.                         \tag{10}
\]
The complete extra source conditions are \(R_{h,j}\equiv0\) as
analytic germs. Fixed nested contour division constructs real-linear
operators \(\mathscr L_j\) on the local analytic complex traces,
independent of \(h\), with
\[
 R_{h,j}(z)=-\int_{\Gamma_-}h(y)
       \mathscr L_j[q(y)P(\,\cdot\,,y)](z)\,dS_y,\quad h\in\ker A.
 \tag{11}
\]
Their kernels are smooth in \(y\), analytic in \(z\), and all their
Taylor moments are bounded source functionals. Thus finitely many
remainder functions can mean infinitely many scalar source equations.
No real zero curve, simple zero, normal crossing, or generic-position
assumption enters (8)–(11); isolated real zeros and singular strata
are included.

Here is the exact remaining quantifier for physical smooth controls.
Put \(\mathcal H=\ker A\) in real \(L^2\), and
\[
 \mathcal H_0=\overline{\mathcal H\cap C^\infty(\Gamma_-;\mathbb R)}
                    ^{\,L^2}.
 \tag{12}
\]
Then every smooth phase-compatible source lifts if and only if
every \(K\in\mathscr K\) belongs to \(\mathcal H_0^\perp\).
Every \(L^2\) phase-compatible source lifts if and only if
\[
 \mathscr K\subset\mathcal H^\perp
            =\overline{\operatorname{Ran}A^*}^{\,L^2}.          \tag{13}
\]
Neither inclusion is proved by this proposition. In particular no
density of the smooth kernel in the full \(L^2\) kernel is assumed.

**5. Global radiation identity and the support of the singular tests.**
Represent a real finite-jet functional at \(x\) by its unique complex
tangential point distribution \(\lambda\) on \(\Gamma_+\):
\(\ell(J_x^N w)=\operatorname{Re}\langle\overline\lambda,w\rangle\).
Finite sums at finitely many points are allowed. Pairings of complex
distributions here are complex-linear in the test function. Set
\[
 Z_\lambda(z)=\langle\overline{\lambda(x)},G(z,x)\rangle,\qquad
 K_\lambda(y)=\operatorname{Re}
                  (q(y)\partial_{\nu_-}Z_\lambda(y)).          \tag{14}
\]
Off the finite support, \(Z_\lambda\) is the actual outgoing Green
probe in the original inner exterior; no obstacle or incident data
is added. Equation (6) becomes
\(\operatorname{Re}\langle\overline\lambda,Vh\rangle
=-\int hK_\lambda\).

Let \(\Psi(\theta,x)\) be the FF4 far field of \(G(\,\cdot\,,x)\).
The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
\(G_-\times G_-\), including the diagonal, and
\[
 H(x,z)=\frac{k}{16\pi^2}\int_{S^2}
                    \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
 \tag{15}
\]
Writing \(\mathcal F_\lambda\) for the FF4 far field of \(Z_\lambda\),
\[
 \begin{split}
 \mathcal Q_{\rm rad}(\lambda)
 &:=\langle\overline{\lambda(x)}\otimes\lambda(z),H(x,z)\rangle\\
 &=\frac{k}{16\pi^2}\|\mathcal F_\lambda\|_{L^2(S^2)}^2\ge0,\\
 \mathcal F_\lambda(-d)&=0 .
 \end{split}                                                   \tag{16}
\]
For finite sums of tangential point distributions the inequality is
strict whenever \(\lambda\ne0\). More generally, (14)–(16) have a
distributional meaning for every
complex distribution \(\lambda\) on the outer wall, with the field
evaluated off its support. The equality is nonnegative in general,
and it is strictly positive whenever \(\lambda\ne0\) and
\(\operatorname{supp}\lambda\) is a proper closed subset of
\(\Gamma_+\). In particular every nonzero distribution supported on
\(\{r=0\}\) radiates, including curve-supported and singular-stratum
distributions. It need not belong to a finite-energy class.
Multiplication by \(r\) on such distributions is still interpreted
distributionally; support on \(\{r=0\}\) alone does not make
\(r\overline\lambda\) zero. No singular boundary self-product or
\(H^1\) energy of \(Z_\lambda\) is asserted.

**6. What the complete shell space can and cannot remove.**
Let
\[
 E_{\mathbb C}=\{e\in H_0^1(\Omega;\mathbb C):Le=0\}
 \]
be the entire shell eigenspace, and put
\(q_e=\partial_{\nu_-}e,\ r_e=\partial_{\nu_+}e\).
Every actual source, with no phase or division restriction, satisfies
\[
 \int_{\Gamma_+}(Vh)r_e=-\int_{\Gamma_-}hqq_e
                 \quad(e\in E_{\mathbb C}).                   \tag{17}
\]
If it lifts to \(g_h\), this is
\(\int g_hrr_e=\int hqq_e\). In particular the two physical modes
\(U,\overline U\) give the \(q^2,r^2\) and \(|q|^2,|r|^2\) identities.

For every \(e\in E_{\mathbb C}\), the Green potential with density
\(r_e\) is \(e\) in \(\Omega\) and zero in \(G_+\). Hence, for a
nonzero \(\lambda\) supported on a proper closed part of the outer wall,
\[
 \mathcal F_{\lambda+\overline{r_e}}=\mathcal F_\lambda,\qquad
 \mathcal Q_{\rm rad}(\lambda+\overline{r_e})
              =\mathcal Q_{\rm rad}(\lambda)>0.                \tag{18}
\]
Thus addition of any retained full-shell mode cannot remove the
radiation of a nonzero jet test or zero-stratum distribution.

All common translations and axial rotations from fact
ccec61f8b1a236b2 belong to \(\mathcal M\cap C^\infty\):
\[
 (h,g)=(b\cdot\nu_-,b\cdot\nu_+),\qquad
 (h,g)=((Kx)\cdot\nu_-,(Kx)\cdot\nu_+),\quad K^T=-K,\ Kd=0.
 \tag{19}
\]
They satisfy every source remainder moment. The forced physical
adjoint mode \(\lambda=ir\), represented by
\(e=-i\overline U\), is unchanged and remains nonradiating.
In particular every jet-test kernel from (5), or a finite sum of
such tests, obeys the necessary global identities
\[
 \int_{\Gamma_-}(b\cdot\nu_-)K_\lambda=0,\qquad
 \int_{\Gamma_-}((Kx)\cdot\nu_-)K_\lambda=0.                    \tag{20}
\]

Equations (11), (16)–(18) locate the physical remainder without
claiming that it vanishes. The complete Green identities (17) hold
for all sources before matching is imposed. Radiation positivity
does not show that \(K_\lambda\) annihilates the smooth phase kernel
in (12), and the full finite shell space cannot cancel its probe's
radiation. Even an affirmative answer to the missing inclusion in
(12) or (13) would establish lifting of tangent controls, not
exclusion of an isolated original equal-data pair. The separate full
adjoint radiation question of ccec61f8b1a236b2 and the global
fixed-plane uniqueness implication remain open.

## proof
# Proof candidate: actual-source lifting and radiating jet tests

UNVERIFIED author proof, max controlled round8. This accompanies
STATEMENT.md in the same directory. Its only mathematical fact-graph
predecessor is ccec61f8b1a236b2. No native verification or independent
review is claimed. All domains, normals, measures and FF4 normalizations
are those in the statement.

## 0. Exact dependencies and what has been replaced

Fact ccec61f8b1a236b2 supplies the outgoing Green representation (1),
smoothness of its separated kernel, the complete real and distributional
adjoints, exterior uniqueness and the actual shape interpretation,
the rigid matching directions, the finite shell space and its regularity.
Its full proof was read. We also use its proof's Green reciprocity and
the source asymptotic
\(\Psi(-d,x)=U(x)\), and recall their precise uses below.
Its bibliographic note corrects the CWGLS2012 trace passage to Appendix
A.3, pp.279–281; no mathematical assertion is changed.

The only newly imported standard algebra is from Bernard Malgrange,
Ideals of Differentiable Functions, TIFR Studies in Mathematics 3,
Oxford University Press, 1966, Chapter III §2 and §3:

* Write \(\mathcal O_n\) for real convergent power-series germs and
  \(\mathcal F_n=\mathbb R[[x_1,\ldots,x_n]]\).
* III Corollary 3.6: if \(a(0,t)\) has finite order \(m\), every analytic
  germ \(f\) has a unique decomposition \(f=aQ+R\), with \(Q\) analytic
  and \(R\) polynomial in \(t\) of degree less than \(m\), with analytic
  coefficients in the other variables. The same assertion holds for
  formal series.
* III Corollary 3.7 prepares \(a=uP\), with \(u\) an analytic unit
  and \(P\) monic distinguished of degree \(m\).
* III Theorem 3.9 states that \(\mathcal O_n\) and \(\mathcal F_n\)
  are unique factorization domains.

These statements apply to real-valued germs in two real analytic wall
coordinates. Regularity in \(t\) is obtained by choosing a real direction
where the first nonzero homogeneous Taylor polynomial does not vanish.
An analytic unit has nonzero value at the chart center. Distinguished
means all lower coefficients of the monic polynomial vanish at that
center. No algebraic closure of the real numbers is assumed.

The primary text was read at its definitions, III3.1's preparation proof,
III3.6–3.10 including the induction and prime-polynomial argument.
The original is
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf .
The stage-local PDF and its existing text extraction are in
literature/analytic_outer_wall/. The book has no arXiv identifier.
A targeted arXiv theorem search returned formal-ring analogues, not
these exact carrying results; none of those analogues is imported.

For the quantitative harmonic input we additionally read John K.
Hunter, Notes on Partial Differential Equations, revision 18 June
2014, Chapter 2 Theorems 2.7, 2.9–2.10 and their proofs, printed
pp.23–25, at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf .
For a harmonic \(H\) on a neighborhood of a closed ball \(B_R\)
in \(\mathbb R^n\), the used consequence is
\[
 |\partial^\alpha H(0)|
 \le (ne/R)^{|\alpha|}|\alpha|!\sup_{B_R}|H| .
\]
The source gives a slightly stronger constant. Section 2 supplies
the needed iteration and checks its uniformity for the kernel.

Historical C055 S/P at fixed source commit
35219379611d7b9d278a77239e939e99072511fc was read. Section 1 below
reconstructs its needed smooth-root argument and strict-N application;
historical approval is not used as a correctness premise.
The exposed MAIN_09, MAIN_11 and operator all-jet/primitive drafts
are the provenance of the question, not mathematical predecessors.

We do not use Malgrange VI1.1-prime, its all-points smooth-ideal
theorem, or a Fréchet open mapping theorem. We prove closedness only
for the domain of the actual uniformly analytic source map. We do not
claim the stronger arbitrary-smooth-dividend ideal theorem.

## 1. The original outer wall is analytic

We first prove the exact smooth-root assertion needed here. Suppose a
nonzero real analytic germ \(f\) vanishes on a smooth embedded
hypersurface \(M\) through the origin. Choose a direction transverse to
\(M\) on which the first nonzero homogeneous term of \(f\) is nonzero.
Both requirements exclude closed sets with empty interior among
directions, so such a choice exists. In linear coordinates
\((x,y)\in\mathbb R^{n-1}\times\mathbb R\), \(M\) is the graph
\(y=g(x)\), with \(g\) smooth, \(g(0)=0\), and \(f(0,y)\) has finite
order \(m\).

Complexify \(f\) on a small polydisc. Choose a circle \(|y|=b\)
containing no zero of \(f(0,\cdot)\) except its order-\(m\) zero at
the center and no zero on the circle. For small complex \(x\),
the argument principle gives exactly \(m\) zeros inside, with
multiplicity. The contour integrals
\[
 s_j(x)=\frac1{2\pi i}\int_{|\xi|=b}
              \xi^j\frac{\partial_\xi f(x,\xi)}{f(x,\xi)}\,d\xi,
       \qquad 1\le j\le m,
\]
are their holomorphic power sums. Newton's finite polynomial identities
give the monic polynomial \(P(x,y)\) with precisely those roots.
Its coefficients are holomorphic, and real on real \(x\), by conjugation
of the root multiset. Thus \(P\) is real analytic, \(P(0,y)=y^m\),
and \(P(x,g(x))=0\) after shrinking the real graph domain.

Here is the one-variable smooth-root step, including branch switching.
Let \(P(t,y)\) be monic with analytic coefficients, and \(b(t)\) a smooth
real root. Around any chosen \(t_0\), translate \(t_0\) to zero and
work over the field of convergent meromorphic germs in \(t\). Remove
repeated factors by the Euclidean greatest common divisor of \(P\)
and \(P_y\). The resulting square-free monic polynomial has the same
distinct roots and nonzero meromorphic discriminant. On a sufficiently
small punctured complex disc its coefficients have no poles and its
discriminant has no zeros. Its distinct roots therefore continue
holomorphically along paths there. Continuation around the puncture
permutes finitely many branches. A substitution \(t=z^N\), with \(N\)
a multiple of the permutation's order, makes each branch single-valued
on a punctured \(z\)-disc.

Each such branch remains a root of the original monic \(P\), so its
modulus is bounded by \(1+\max_j|P_j(t)|\), where \(P_j\) are the
lower coefficients. It extends holomorphically across \(z=0\):
Cauchy estimates on shrinking circles kill every negative Laurent
coefficient. On \(z>0\), the continuous root \(b(z^N)\) follows one
fixed branch, since the distinct branch index is locally constant.
Its smooth Taylor series has only powers divisible by \(N\).
The holomorphic branch has exactly that Taylor series, hence is a
convergent series in \(z^N\). This proves analytic equality on \(t\ge0\).
Repeating for \(P(-t,y)\) gives the negative side with the same Taylor
coefficients, because \(b\) is smooth at zero. Thus \(b\) is analytic
at the chosen point. This proof works at every point of its interval.

Write the formal Taylor series of the graph as
\(\sum_{j\ge0}g_j(x)\), where \(g_j\) is homogeneous of degree \(j\).
For every real vector \(v\), the function \(t\mapsto g(tv)\) is a
smooth root of \(P(tv,y)\), and the preceding step makes it analytic
at every point of its graph interval. In particular
\(\sum_jg_j(v)t^j\) converges near zero. On the complete cube
\([-1,1]^{n-1}\) the closed sets
\[
 E_N=\{v: |g_j(v)|\le N^{j+1}\ \hbox{for every }j\ge0\}
\]
cover the cube. The Baire nested-ball argument implies one \(E_N\)
contains a real cube \(v_0+[-b,b]^{n-1}\) of positive side.
For completeness, the Baire argument is obtained by assuming all
closed sets have empty interior, choosing successively a closed ball
disjoint from the next set and inside the previous ball, with radii
tending to zero, and using completeness to produce a point omitted
by every set.

A polynomial of degree at most \(j\), bounded by \(M\) on that
subcube, has a product-Chebyshev expansion after the change
\(v=v_0+bu\). Its coefficients have modulus at most
\(2^{n-1}M\), by the cosine Fourier coefficient integrals.
There are at most \((j+1)^{n-1}\) products. The recurrence
\(T_{\ell+1}=2uT_\ell-T_{\ell-1}\) bounds the sum of monomial
coefficient moduli of \(T_\ell\) by \(3^\ell\).
After the affine change of coordinates these bounds imply a bound
\(C^{j+1}M(j+1)^{n-1}\) for the coefficient sum, with fixed \(C\).
Apply this to each \(g_j\), with \(M=N^{j+1}\), and absorb the
polynomial factor into another exponential. The multivariable
Taylor series therefore converges on a fixed complex polydisc.
Call its analytic sum \(g_{\rm an}\).

On a small real ball, the restrictions of \(g\) and \(g_{\rm an}\)
to each line through the center are analytic throughout the line
segment and have the same Taylor series at the center. The
one-variable identity principle makes them equal on the segment.
Every point of the ball lies on such a segment. Thus \(g=g_{\rm an}\)
and the hypersurface is analytic, including critical zeros of \(f\).

Apply this to the actual pair. Fact ccec61f8b1a236b2 gives \(U=0\)
on \(\Gamma_+\). Positive separation puts a full neighborhood of this
wall inside \(G_-\), where \(U\) is analytic. Its real part is a nonzero
germ at every point of that connected exterior: otherwise analytic
continuation would make \(\operatorname{Re}U\) identically zero,
contradicting
\(\operatorname{Re}U(Rd)=\cos(kR)+O(R^{-1})\).
The smooth-root result makes all of \(\Gamma_+\) analytic. This
argument says nothing about analytic continuation through the inner
material or about arbitrary CB walls outside this strict-N hypothesis.

The normal of an analytic embedded hypersurface is analytic in its
oriented charts, so \(r\) is analytic. Moreover
\(a=\operatorname{Re}r\) has a nonzero germ at every outer point.
If it vanished on a wall patch, \(\operatorname{Re}U\) would have
both zero value and zero normal derivative there. Zero extension
through the patch and constant-coefficient elliptic regularity give
zero-Cauchy continuation, as proved in ccec61f8b1a236b2.
It again contradicts the cosine sequence at infinity.

This also proves the claimed measure-zero statement without a
generic-zero assumption. At any point choose a real direction and
an integer \(j\) for which \(\partial_t^j a\ne0\) there.
It stays nonzero on a smaller product box. Each line parallel to
that direction has at most \(j\) zeros of \(a\), by repeated Rolle's
theorem; for \(j=0\) it has none. Fubini gives measure zero in the box.
A finite subcover of the compact wall handles the whole zero set.
Since \(\{r=0\}\subset\{a=0\}\), it also has measure zero.

## 2. Uniform complex source neighborhoods

Individual analyticity of \(v_h\) is not enough for the estimates in
the statement. We give the uniform construction.
Take any outer point \(x_0\) and a real ball \(B(x_0,2R)\) whose
closure is a positive distance from \(\Gamma_-\).
The full kernel \(P(x,y)\) is smooth on
\(\overline{B(x_0,2R)}\times\Gamma_-\) and solves \(L_xP=0\).
All suprema of this kernel on the indicated compact set are finite,
uniformly in \(y\).

For each \(y\), \(e^{kt}P(x,y)\) is harmonic in four real variables
\((x,t)\). Its real and imaginary parts are uniformly bounded
on a fixed four-ball by a constant independent of \(y\).
Here is the quantitative harmonic argument. The mean-value
formula and the divergence theorem give
\[
 |\partial_i H(a)|\le n\,s^{-1}\sup_{B_s(a)}|H|
\]
for a harmonic function in dimension \(n\). Each derivative
is harmonic. For a multi-index of total order \(j\ge1\),
iterate this estimate through \(j\) concentric radii with
successive gaps \(R/j\). This gives
\[
 |\partial^\alpha H(0)|\le (nj/R)^j\sup_{B_R}|H|
       \le (ne/R)^j j!\sup_{B_R}|H| .
\]
The last inequality follows from
\(\log j!\ge\int_1^j\log t\,dt=j\log j-j+1\).
Use slightly smaller radii first if a closed-ball supremum
lies at an endpoint. The same bounds hold uniformly at
nearby real centers with, for example, \(R/2\) in place of \(R\).
They also follow from the exact Hunter theorem stated in Section 0.

At the center, the sum of absolute Taylor terms of degree \(j\)
at a complex displacement \(\zeta\) is at most
\[
 \sup_{B_R}|H|\,(ne|\zeta|_1/R)^j,
\]
by the multinomial identity
\(\sum_{|\alpha|=j}j!|\zeta^\alpha|/\alpha!=|\zeta|_1^j\).
Thus the power series converges and is uniformly bounded on
a fixed smaller complex polydisc. The same derivative estimates
at real centers bound the Taylor remainder by a geometric sequence,
so the series equals the original harmonic function on a smaller
real neighborhood. Take \(n=4\) and restrict the additional
coordinate to zero. This constructs the claimed holomorphic
extension of \(P(x,y)\) in a fixed complex \(x\)-neighborhood,
with a bound independent of \(y\).
Differentiation in smooth \(y\) charts preserves the harmonic
equation and supplies the same argument for every fixed
\(y\)-derivative.

The analytic parametrization of a small outer-wall chart has a
holomorphic extension whose image lies in that complex ball after
shrinking its parameter polydisc. This choice is made before \(h\)
is chosen. Since \(q(y)\) is smooth on the compact inner wall,
the real and imaginary parts of \(q(y)P(x,y)\), restricted to the
real chart, have holomorphic complexifications bounded uniformly
in \(y\). Cauchy–Schwarz in (1) now bounds both complexified
components of \(Vh\) by \(C\|h\|_{L^2}\) on that polydisc.
Integration and differentiation commute by the uniform bounds.
Choose finitely many smaller real charts covering \(\Gamma_+\).
This proves precisely the fixed-neighborhood analytic estimate in
part 1, not an estimate uniform over obstacle pairs.

## 3. A fixed contour quotient and the closed compatible domain

At a chosen center take real linear coordinates \((z,t)\) in which
the nonzero germ \(a=\operatorname{Re}r\) is regular in \(t\).
Preparation gives \(a=uP_0\), where \(u\) is an analytic unit and
\(P_0(z,t)\) is monic distinguished of degree \(m\).
All representatives are chosen on a polydisc contained in the
fixed source neighborhood of Section 2. Choose \(b>0\) inside its
\(t\)-radius and then shrink the \(z\)-disc so all roots of
\(P_0(z,\cdot)\) lie in \(|t|<b_0<b\).
There is \(\mu>0\) with
\[
 |P_0(z,\xi)|\ge\mu
       \quad (|z|\le\epsilon,\ |\xi|=b),
\]
and \(u^{-1}\) is bounded on the chosen closed polydisc.
These are fixed compact-set bounds, independent of \(h\).

Write \(c_h=\operatorname{Re}Vh\) in this paragraph only, and
\(F_h=c_h/u\). For \(|t|<b'<b\) set
\[
 \begin{split}
 Q_h(z,t)&=\frac1{2\pi i}\int_{|\xi|=b}
       \frac{F_h(z,\xi)}{P_0(z,\xi)(\xi-t)}\,d\xi,\\
 R_h(z,t)&=\frac1{2\pi i}\int_{|\xi|=b}
       \frac{F_h(z,\xi)[P_0(z,\xi)-P_0(z,t)]}
                     {P_0(z,\xi)(\xi-t)}\,d\xi .
 \end{split}                                                   \tag{21}
\]
Cauchy's formula gives \(F_h=P_0Q_h+R_h\).
The difference quotient in the second line is polynomial in \(t\)
of degree less than \(m\). Analytic division uniqueness identifies
these as the quotient and remainder. In particular they have real
coefficients on real parameters. For \(m=0\) use \(Q_h=c_h/a\)
and no remainder.

The first line has the explicit bound
\[
 |Q_h|\le\frac{b}{\mu(b-b')}\sup|F_h|
             \le C\|h\|_{L^2}.
 \tag{22}
\]
Shrinking both variables once more, Cauchy estimates give
\(|\partial^\alpha Q_h|\le C\alpha!\delta^{-|\alpha|}\|h\|_{L^2}\)
for a fixed \(\delta>0\). They prove every required \(C^j\) bound
and a fixed holomorphic radius.

Suppose now \(Vh=rc\) on a real neighborhood, with \(c\) real
smooth. Then \(F_h=P_0c\). Passing to Taylor series in (21)
and comparing with this formal quotient, uniqueness of formal
Weierstrass division forces the Taylor series of \(R_h\) to vanish.
Its analytic coefficients therefore vanish as germs and then on the
connected smaller polydisc. Hence \(c_h=aQ_h\).
On the dense real set \(a\ne0\), \(c=Q_h\), and continuity gives
equality everywhere. The imaginary equation follows as well.
This proves that every smooth actual quotient is analytic and
is recovered by the fixed contour, with the fixed estimates (22).

Choose such smaller charts as a finite cover and a fixed real
smooth partition \(\chi_i\) subordinate to them. Define on all
real \(L^2\) sources
\(\mathcal Qh=\sum_i\chi_iQ_{i,h}\).
It is real-linear, smooth, and bounded into every \(C^j\).
For a compatible source all local quotients equal the unique global
quotient, so \(\mathcal Qh=c\).
Conversely \(Vh-r\mathcal Qh=0\) itself gives a smooth real
quotient. This proves (2). The map \(V-r\mathcal Q\) is bounded
from \(L^2_\mathbb R\) to, for example, complex \(L^2\); its kernel
is closed. No open mapping theorem has been used.
On that kernel the local quotients have the holomorphic bounds
already proved. The estimates one order above \(j\) and the finite
chart Arzelà–Ascoli argument give compactness into \(C^j\).

The real speed is \(-c\), so the smooth physical statement follows
from the exact matching interpretation in ccec61f8b1a236b2.
For the \(L^2\) graph, multiplication by \(r\) is injective almost
everywhere because its zero set has measure zero. On \(\{r\ne0\}\)
the necessary phase condition and unique quotient are precisely
(3). If that quotient is \(L^2\), it solves \(B(h,-c_h)=0\)
almost everywhere; if a solution exists it must be that quotient.
This proves the exact formula for \(\mathcal M_2\).
An \(L^2\) quotient has not been subjected to the Taylor-series
argument for smooth quotients, and no extra regularity for it
is inferred.

## 4. Compatible finite jets and the exact source kernels

Necessity of (5) is the Taylor product rule. For sufficiency first fix
one center. Let \(e\) be the order of the nonzero real germ
\(a=\operatorname{Re}r\), with first homogeneous term \(a_e\).
The finite cokernel tests mean that for every \(N\) there is a real
polynomial quotient through order \(N\).
Multiplication by \(a_e\) is injective on each space of homogeneous
real polynomials: the polynomial ring is an integral domain.
The real equation at degree \(e\) uniquely determines the constant
quotient term whenever a truncated solution exists. After terms
through degree \(j-1\) have been determined, the equation at degree
\(e+j\) uniquely determines the degree-\(j\) term. Truncated
solutions at larger orders have those same lower terms.
This constructs one compatible real formal series \(C\), rather
than a collection of unrelated jet solutions.

For any fixed degree in the complex equation, choose a truncation
large enough both to enforce that equation and to fix every quotient
coefficient which enters it by the real-part recursion. Hence
\(T(Vh)=(Tr)C\) as complex formal series.
Use the fixed contour division of Section 3 on
\(\operatorname{Re}Vh/a\). Formal uniqueness makes its analytic
remainder zero. Its analytic quotient \(Q_h\) has Taylor series \(C\).
The analytic function \(\operatorname{Im}Vh-(\operatorname{Im}r)Q_h\)
has zero Taylor series and is therefore zero as a germ.
Analytic identity on the connected contour polydisc makes both
equations hold on that fixed smaller chart.

Doing this at the finite adapted chart centers covers the whole wall.
The local quotients agree on overlaps where \(r\ne0\), and then
everywhere by continuity. They give the smooth global quotient.
This proves the finite-center and all-points forms of (5).
If \(Ah=0\) is already imposed, the real analytic quotient on
\(\{r\ne0\}\) is explicit. The same argument at the remaining zero
points proves the zero-set-only formulation.
The single-center argument is legitimate because the dividend is
analytic; it is not a single-point substitute for a theorem about
arbitrary smooth dividends.

Each finite real jet functional is a finite real linear combination
of derivatives of the real and imaginary components of its argument.
The separated-kernel estimates justify moving those derivatives
under (1), and real \(h\) commutes with the real functional. This
gives exactly (6). No complex scalar \(q(y)\) is moved through
\(\ell\). The resulting kernel is real and smooth on the entire
inner wall, including every zero of \(q\).
Choosing a real basis in each finite-dimensional cokernel gives
countably many kernels for the finite cover. A vector is orthogonal
to their closed real span exactly when all the moments vanish,
which proves (7).

## 5. Primitive division and its actual-source remainders

The real analytic germ ring is a domain and is factorial by the
precisely stated Malgrange theorem. Let
\(a=\rho a_0,\ b=\rho b_0\) be the greatest-common-divisor
factorization in (8). If \(w=c+ie\) obeys the phase identity
\(ae-bc=0\), cancellation of nonzero \(\rho\) gives
\[
 a_0e=b_0c .
 \tag{23}
\]
Since \(\gcd(a_0,b_0)=1\), prime factorization in (23) makes \(a_0\)
divide \(c\). Here \(a_0\) is a nonzero germ since \(a\) is one.
Write \(c=a_0t\); cancellation gives \(e=b_0t\).
The germ \(t\) is real analytic and unique. This proves (9).
It uses divisibility of prime factors, not a Bézout representation
of 1 by \(a_0,b_0\). Their simultaneous zero may be singular.

If \(w=rc\) with \(c\) smooth, cancellation on the dense set
\(a_0+ib_0\ne0\) gives \(t=\rho c\) there and then everywhere.
The formal/analytic division argument of Section 3 makes the
smooth quotient analytic. Conversely analytic divisibility
\(t=\rho c\) gives \(w=rc\) and the real matching speed \(-c\).
Thus the exact local quotient module of phase-compatible analytic
traces by analytically matched traces is
\[
 \frac{(a_0+ib_0)\mathcal O_2}
      {\rho(a_0+ib_0)\mathcal O_2}
          \simeq \mathcal O_2/(\rho).                          \tag{24}
\]
All prime factors and their multiplicities remain in this quotient.
In particular a factor with only an isolated real zero is not a
unit merely because it has no real smooth zero arc.

Prepare \(\rho=uD\) after a real linear coordinate choice. Formula
(21), with divisor \(D\), gives (10), and its analytic uniqueness
proves that divisibility is exactly vanishing of all coefficients
\(R_{h,j}\) as analytic germs. Unit factors do not affect this
condition. Changing coordinates or changing a greatest common
divisor by a unit gives an isomorphic quotient (24), so no
particular choice deletes a stratum.

We next construct the operators in (11) rather than replacing
actual traces by arbitrary outer data. In a possibly different
real linear coordinate system, prepare the nonzero germ \(a_0\).
The fixed contour construction, applied to \(\operatorname{Re}w\),
defines a real-linear analytic quotient operator
\(\mathscr T(w)\) on every local analytic complex trace.
It need not divide that real component exactly for arbitrary \(w\).
For \(w=Vh\) and \(h\in\ker A\), (23) proves analytic divisibility,
so the contour remainder is zero as a germ and then on the
fixed polydisc. Therefore \(\mathscr T(Vh)=t_h\) there.
The Section 2 uniform bounds and (22) give a fixed bound
\(C\|h\|_{L^2}\), and the same bound for the integrand kernel
uniformly in \(y\).

Shrink to a polydisc on which \(\rho=uD\) and on which the
holomorphic extension of \(\mathscr T(w)\) is defined.
This is possible after either real linear change, by choosing
nested domains before the second contour. Apply the remainder
formula in (21) for \(D\) to \(\mathscr T(w)\), and extract its
coefficient of \(t^j\). Call the resulting real-linear operator
\(\mathscr L_j(w)(z)\). There are finitely many contours, all with
nonvanishing denominators and positive fixed distances to their
smaller evaluation domains. Thus these operators have uniform
holomorphic bounds on the chosen source family.

In this construction taking a real component means first taking
that component on the real chart and then its unique holomorphic
complexification; it is not the nonholomorphic operation
\(w(\zeta)\mapsto\operatorname{Re}w(\zeta)\).
The uniform bounds and the finite contour integrals permit Fubini
with the complete inner integral (1). They give (11) exactly,
with \(qP\) inside each real-linear operation.
Differentiating its remaining analytic \(z\) variable gives every
Taylor moment of the remainder. Vanishing of all these Taylor
coefficients is equivalent to vanishing as an analytic germ.
The inner kernels remain smooth since the original separated
kernel and each of its fixed \(y\)-derivatives satisfy the same
contour argument. This proves all the analytic and source claims
in part 4.

For clarity, the finite jets really do detect the quotient (24).
If an analytic phase-compatible germ failed divisibility but passed
every finite cokernel test, Section 4 would give an analytic quotient,
a contradiction. At a point with nonunit \(\rho\), this quotient of
test spaces is nontrivial even if both primitive components vanish:
let \(s\) be the order of \(a_0+ib_0\). Its degree-\(s\) jet is
nonzero whereas every multiple of \(r\) has order greater than \(s\).
A real functional of degree \(s\) can therefore vanish on multiples
of \(r\) and detect \(a_0+ib_0\). This is an algebraic identification
of a genuine divisor test, not a claim that this primitive trace is
an independently realizable physical source.

Finally, (7) gives the two different quantifiers in (12)–(13).
All smooth phase controls lift precisely when every \(K\in\mathscr K\)
annihilates \(\mathcal H\cap C^\infty\), equivalently its \(L^2\)
closure \(\mathcal H_0\). For all \(L^2\) phase controls the criterion
is \(K\perp\ker A\). The real Hilbert orthogonal-range theorem
proved in ccec61f8b1a236b2 identifies this with
\(K\in\overline{\operatorname{Ran}A^*}\).
There is no automatic passage between these quantifiers.
More concretely, if the orthogonal projection of any \(K\) onto
\(\mathcal H_0\) is nonzero, some smooth phase control has a
nonzero \(K\)-moment: otherwise continuity would make the whole
projection zero. This conditional test does not assert that such
a projection is nonzero for an actual matching pair.

## 6. The radiation carried by the point-jet tests

Every real continuous functional on complex finite jets has a unique
representation \(\operatorname{Re}\langle\overline\lambda,w\rangle\)
with a complex tangential point distribution \(\lambda\).
Indeed write the functional as \(T(\operatorname{Re}w)+
S(\operatorname{Im}w)\) with real jet functionals \(T,S\),
and set \(\lambda=T+iS\).
This also checks all conjugations in (14).
Applying (1) under this finite pairing gives
\[
 \operatorname{Re}\langle\overline\lambda,Vh\rangle
       =-\int_{\Gamma_-}h\,\operatorname{Re}
                            (q\,\partial_{\nu_-}Z_\lambda).
 \tag{25}
\]
In particular this is the full first distributional transpose
component of \(B\), with the sign already fixed in the accepted
fact. If the functional is one of (5), its second transpose
component \(\operatorname{Re}(r\overline\lambda)\) is zero.

We prove (15) with its constant. For distinct fluid points \(x,z\),
apply Green's formula to \(G(\,\cdot\,,x)\) and
\(\overline{G(\,\cdot\,,z)}\) on a large truncated inner exterior,
with little balls about both poles removed.
Both fields have zero inner trace. Equivalently retaining their
delta sources in the distributional formula, the volume pairing is
\[
 -G(z,x)+\overline{G(x,z)}=-2i\operatorname{Im}G(x,z),
\]
where Green reciprocity \(G(x,z)=G(z,x)\) is used.
At a large sphere the outgoing/incoming Wronskian tends to
\[
 -\frac{2ik}{16\pi^2}\int_{S^2}
             \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
\]
Each leading field coefficient is divided by \(4\pi\), which
accounts for \(16\pi^2\). Equating the two expressions gives (15).
The small spheres give exactly the displayed point-source terms;
there is no interior-frequency inverse.

Write \(G(x,z)=\Phi_k(x-z)+H_0(x,z)\).
On a compact fluid product, \(H_0\) is jointly smooth, including
the diagonal: it is the outgoing correction to the smooth
inner-wall datum \(-\Phi_k(y-z)\), whose pole stays a positive
distance from that wall; differentiate that datum and use the
fixed outgoing inverse and separated-set estimates from
ccec61f8b1a236b2. Also
\[
 \operatorname{Im}\Phi_k(x-z)
       =\frac{\sin(k|x-z|)}{4\pi|x-z|}
\]
is analytic at \(x=z\) by its power series in \(|x-z|^2\).
Thus \(H=\operatorname{Im}G\) is jointly smooth there.
The far-field kernel is jointly smooth in its bounded source
variable and angular variable, by the same outgoing representation.
Consequently (15) extends over the diagonal, together with all
derivatives.

Pairing the smooth identity (15) with
\(\overline\lambda\otimes\lambda\) proves the nonnegative equality
in (16). The same equality is meaningful for every distribution
on the compact wall; the tensor pairing is with a smooth kernel.
One can define its outgoing potential distributionally as the
free fundamental solution convolved with the ambient surface
distribution plus its smooth inner-Dirichlet correction.
Off the support its field and far field are the pairings in
(14) and (16). No boundary value of that singular field has
been multiplied by its source.

In fact strictness holds for every nonzero surface distribution
with support a proper closed subset \(S\) of \(\Gamma_+\).
We first pay the needed connectedness, using the original geometry.
The shell \(\Omega\) is connected. Given a point of it, take a path
in the connected open set \(G_-\) to a point outside a large ball.
Until its first exit from \(D_+\), the path is in \(\Omega\).
Immediately before that exit it enters a thin inner tubular collar
of \(\Gamma_+\). This collar lies in \(\Omega\) by the positive
gap and is connected because the complete outer boundary is connected.
Every shell point connects to this same collar, proving the claim.
Both \(\Omega\) and \(G_+\) are therefore path connected.
Since \(S\) is proper and closed, there is a source-free open patch
of \(\Gamma_+\), and a small ball across it joins these two domains
without meeting \(S\). Every remaining point of
\(\Gamma_+\setminus S\) lies in such a ball. Hence
\(G_-\setminus S\) is connected.

If the far field of \(Z_\lambda\) vanished, Rellich would make it
zero in \(G_+\), and elliptic regularity and analytic continuation
would make it zero throughout \(G_-\setminus S\). As a distribution
on \(G_-\) it would be supported on \(S\subset\Gamma_+\).
We show directly that such a distribution cannot have only a
surface single-layer source under \(L\).

In a small smooth Fermi chart \((y,t)\), the wall is \(t=0\) and
the scalar differential operator has the form
\[
 \partial_t^2+b(y,t)\partial_t+\Delta_{\Gamma_t}+k^2.
 \tag{26}
\]
Changing the density convention for distributions only changes
lower-order coefficients; the coefficient of \(\partial_t^2\)
stays 1 and the other second-order terms are tangential.
A distribution \(T\) supported on \(t=0\) is locally a finite sum
\[
 T=\sum_{j=0}^{m}T_j(y)\,\partial_t^j\delta(t) ,                 \tag{27}
\]
with tangential distribution coefficients \(T_j\).
To justify precisely the local form used here, take an order bound
\(m\) for \(T\) on a compact subchart and subtract from a test
function its Taylor polynomial in \(t\) of order \(m\), multiplied
by a fixed normal cutoff. The remainder has every normal derivative
through order \(m\) zero on the wall. Multiplying it by a cutoff
supported in \(|t|<\epsilon\) does not change its value under \(T\).
All derivatives through the total order \(m\) of that product
are \(O(\epsilon)\), by Taylor's remainder and the scaled cutoff.
The distributional order bound makes the value zero.
Thus \(T\) depends only on those normal Taylor coefficients,
which defines (27), with distributions in \(y\).
Its coefficients are unique by prescribing the individual normal
jets of test functions.

If \(T_m\ne0\) in a representation with maximal normal order,
(26) applied to (27) has coefficient \(T_m\) at
\(\partial_t^{m+2}\delta(t)\).
Multiplication by smooth coefficients can only lower a delta
derivative order; the first-order normal term has order at most
\(m+1\), and the tangential terms have order at most \(m\).
Consequently this top normal coefficient cannot cancel.
But the source
\(-\overline\lambda\,\delta_{\Gamma_+}\), expressed in these
coordinates, has normal order zero, even when its tangential
coefficient is an arbitrary distribution. Therefore the equation
\(LT=-\overline\lambda\,\delta_{\Gamma_+}\) forces \(T_m=0\).
Descending through the finite representation gives \(T=0\)
and then \(\lambda=0\). These local conclusions cover the compact
wall. The supposed zero far field of a nonzero \(\lambda\) is
impossible. This proves the strengthened strict positivity.

For a finite point jet there is also a useful principal-symbol
check of this conclusion. A nonzero point-supported potential
with highest polynomial \(Q(\xi)\) produces highest source
polynomial \(|\xi|^2Q(\xi)\). A tangential point source has
highest polynomial independent of the normal covariable.
The former has normal degree at least two and cannot equal the
latter. The normal-order proof above is its distributional
surface version and also covers zero curves and singular strata.
It does not apply to arbitrary ambient sources containing normal
derivatives of order two, which are not surface single layers.

Finally the complete Green reciprocity asymptotic in
ccec61f8b1a236b2 is
\(\Psi(-d,x)=U(x)\). Its proof expands a distant pole
\(\Phi_k(x+Rd)\) and applies the fixed outgoing inverse to
its boundary correction; it holds with every fixed derivative
on compact fluid source sets. Restricting to the analytic
outer wall and pairing any tangential distribution gives
\[
 \mathcal F_\lambda(-d)
       =\langle\overline\lambda,U|_{\Gamma_+}\rangle=0 .
\]
The entire trace is zero, so every tangential jet is zero.
This proves the angular zero and shows explicitly why it
coexists with the strictly positive full angular norm.

## 7. Full-shell comparison and retained physical directions

Every \(e\in E_{\mathbb C}\) is smooth up to both original
walls, including at any resonant multiplicity, by the regularity
already carried in ccec61f8b1a236b2. For smooth \(h\), apply
the bilinear Green formula to \(v_h\) and \(e\) on the whole
shell. Both solve \(L=0\), and \(e\) has zero value on both
walls. The shell normals are \(\nu_+\) and \(-\nu_-\), hence
\[
 0=\int_{\Gamma_+}(Vh)r_e
           -\int_{\Gamma_-}(-hq)q_e .
\]
This is (17), with its sign. Approximation of real \(L^2\)
sources by smooth sources extends the identity to (1):
the outer traces converge smoothly and the inner integral
converges by Cauchy–Schwarz. No \(H^1\) trace for a general
\(L^2\) source is used.

Extend \(e\) by zero from \(\Omega\) to \(G_+\).
It has zero Dirichlet trace on \(\Gamma_-\), belongs locally
to \(H^1\), vanishes near infinity, and
\[
 L(e\,1_\Omega)=-r_e\,\delta_{\Gamma_+}
       \quad\hbox{in }G_- .
\]
The negative sign is the exterior-minus-shell normal jump.
Outgoing uniqueness identifies it with
\(\int_{\Gamma_+}G(\,\cdot\,,x)r_e(x)\,dS_x\).
Thus its full far field is zero. This uses every
\(e\in E_{\mathbb C}\), not only the subspace satisfying
adjoint phase constraints.
Linearity of the distributional far-field map and (16)
give (18), including its strengthened proper-support scope.
All mixed radiation pairings with a shell density vanish,
so no choice of a full-shell correction can remove the
positive quadratic norm of a nonzero jet or zero-stratum probe.

For a lifted source, substitute \(Vh=-g_hr\) in (17).
Taking \(e=U\) and \(e=\overline U\) retains the two physical
identities stated. The latter is the forced mode already
present in the accepted proposition; it is not a new
positivity obstruction.

Fact ccec61f8b1a236b2 gives the exact common translations
and axial rotations (19), with their smooth matching speeds.
Part 2 therefore places them in \(\mathcal M\), and their
outer speeds are analytic by part 1. Every functional (5)
annihilates their outer traces \(-rg\). Equation (25) proves
both identities in (20). They apply to finite sums of
jet tests annihilating real multiplication by \(r\), not to
an arbitrary finite-jet functional.
The physical adjoint mode \(\lambda=ir\) is the density
of \(e=-i\overline U\), so it is retained in the same
nonradiating shell construction.

## 8. The precise physical gap after these calculations

The full inner-source condition has now been computed twice:
by finite real jet cokernels in (6), and by the actual
primitive-divisor contour remainders in (11). Their common
zero set is exactly the smooth lifting domain. This
establishes neither that those equations follow from
\(Ah=0\) for every smooth physical speed, nor that they
fail for any such speed in an actual matching pair.
The exact unproved inclusion is the one in (12), or
the stronger \(L^2\) version (13).

The three tested possible payments do not supply that
inclusion in the present proof.

First, (17) is an operator identity for every complete
source \(h\); it is available before divisibility is
imposed. After inserting local decompositions (10)
and a smooth partition, it gives finitely many
linear pairings of the remainders and the quotient
terms against the complete \(r_e\), with the retained
inner source on the right. It does not give the
vanishing of each remainder function. No independence
of the remainders from the actual source is assumed.

Second, even the whole finite shell space gives only
nonradiating densities. Equation (18) proves that it
cannot cancel the radiation carried by a nonzero
finite-jet test, including a genuine divisor test
from (24). This is a proved limitation of that proposed
correction, not a physical counterexample.

Third, radiation positivity yields the nonzero
quantity (16), not its required vanishing. Indeed
positivity alone does not even distinguish a divisor
test from a jet consequence of the phase equation:
both kinds of nonzero tangential point probes
radiate. One must still connect their complete
inner kernels to the actual phase-compatible source
space as in (12). No singular boundary self-energy
may be substituted for this missing connection.

For comparison, every nonzero common translation
already has positive derivative radiation despite
being in the smooth matching domain. Its far field
is \(ik((d-\theta)\cdot b)F(\theta)\), by the accepted
fact. The common \(F\) is not identically zero:
zero \(F\) would make the scattered field zero
outside, hence \(U=p\), which cannot vanish on a
nonempty boundary. A nonzero continuous \(F\) is
nonzero on an angular open set, on which the
nontrivial affine linear function
\((d-\theta)\cdot b\) cannot vanish identically.
Thus that derivative norm is strictly positive.
There is no valid zero-flux premise on all matching
controls.

These conclusions keep the actual fixed plane,
both complete original walls, full Green response,
all shell modes, all critical strata, and the
separate full distributional transpose. No new
physical illumination, obstacle, equal-data path,
or target counterpair has been constructed.
Even complete local lifting would leave the
full adjoint/global uniqueness implication open.

## intuition
Actual analytic source traces admit fixed contour division on a closed compatible domain. Primitive-divisor failures are exact inner-source moments. Their singular adjoint probes have a positive imaginary-Green radiation form whenever their support is a proper part of the original connected outer wall, which no full-shell nonradiating correction can remove. Automatic lifting of the actual phase kernel and original-pair uniqueness remain open.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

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
Existing max17 now owns ONE N16 call; existing max2_18 has ZERO calls. Both natively
assigned/started16:55:29UTC with absolute caps17/18 and hardtimeout5400s. No helpers.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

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

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "rg -n 'MAIN29|MAIN30|round14|operator1322|CB|SC|\"N\"|\"X\"' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/glossary.json: IO error for operation on /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '1,300p' ../fact_graph/facts/9777c4cd61c4e2fd.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9777c4cd61c4e2fd
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: [{"key": "MAL1966", "authors": ["Bernard Malgrange"], "title": "Ideals of Differentiable Functions", "year": 1966, "cited_for": "Chapter III section 2 definitions and section 3 Corollaries 3.6 (analytic and formal division), 3.7 (Weierstrass preparation), Theorem 3.9 (factoriality); carrying Theorem 3.1 and Lemma 3.10 proofs read. The exact statements and two-real-variable applicability checks are in PROOF section 0. Chapter VI Theorem 1.1-prime is not used.", "arxiv_search_status": "A complete-statement query returned formal-ring analogues, none used. This book has no arXiv identifier.", "local_pdf": "stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf", "publisher": "Oxford University Press for the Tata Institute of Fundamental Research", "series": "TIFR Studies in Mathematics 3", "url": "https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf"}, {"key": "HUNTER2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Chapter 2 Theorems 2.7, 2.9 and 2.10, printed pages 23-25, including the proofs: harmonic gradient and factorial derivative bounds and Taylor analyticity. Applied to the real and imaginary parts of exp(k t)P(x,y) in four real dimensions. The uniform-in-y estimates and fixed complex-neighborhood argument are given in PROOF section 2.", "arxiv_search_status": "No arXiv identifier is assigned to these author notes; the original author PDF was read.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author notes, revision 18 June 2014 as checked in round7"}]
---

## statement
# Actual-source analytic lifting and the radiation of its jet tests

AUTHOR CANDIDATE — UNVERIFIED. Worker max, controlled round8.
No fact_submit is authorized in this round. This is one proposed
intermediate proposition, not a proof of general N, X, CB or SC uniqueness.
The mathematical predecessor is fact ccec61f8b1a236b2. Historical C055
outer-wall analyticity is reconstructed in the accompanying proof.

Fix \(k>0\), \(d\in S^2\), and the coefficient-one incident plane
\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
\(D_-\Subset D_+\) be the original strictly nested CB pair: both are
nonempty bounded open subsets of \(\mathbb R^3\), their complete boundaries
\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
complete boundary and own exterior \(G_\pm=\mathbb R^3\setminus\overline
D_\pm\) is connected. Here \(D_-\Subset D_+\) means
\(\overline D_-\) is compactly contained in \(D_+\).
Let \(U_\pm=p+s_\pm\) be their sound-soft total fields, with outgoing
\(s_\pm\), and assume equality of the complete complex far fields in FF4:
\[
 s_\pm(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).
\]
Put \(U=U_-\), \(\Omega=D_+\setminus\overline D_-\), and \(L=\Delta+k^2\).
Then \(U=0\) on both original walls. The normals \(\nu_\pm\) point out of
their respective materials, and
\[
 q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U.
\]
Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
with \(L_zG(z,x)=-\delta_x\), and
\(P(x,y)=\partial_{\nu_y}G(x,y)\) for \(y\in\Gamma_-\).
For real \(h\in L^2(\Gamma_-)\) define, away from the inner wall,
\[
 v_h(x)=-\int_{\Gamma_-}h(y)q(y)P(x,y)\,dS_y,\qquad Vh=v_h|_{\Gamma_+}.
 \tag{1}
\]
For smooth \(h\), this is exactly the outgoing physical shape derivative
with complete inner boundary value \(-hq\). Define real-linear operators
\[
 Ah=\operatorname{Im}(\overline r\,Vh),\qquad
 B(h,g)=Vh+rg .
\]
All \(L^2\) pairings below use surface area, and complex target spaces
are regarded as real when a real adjoint or orthogonality is specified.

The proposition has the following conclusions.

**1. Analytic actual traces, without an analytic-boundary assumption.**
The entire original outer wall is real analytic. The functions
\(r\) and \(Vh\) are real analytic in its analytic charts, for every
real \(L^2\) source \(h\). At each outer point the real germ
\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
cover and fixed complex neighborhoods of the chart centers, independent
of \(h\), on which the holomorphic extensions of
\(\operatorname{Re}Vh\) and \(\operatorname{Im}Vh\) have norm at most
\(C\|h\|_{L^2}\). All constants and neighborhoods depend on the fixed
pair. The zero set of \(r\) has surface measure zero; no distribution
supported on that set is discarded.

**2. The complete closed smooth-lifting domain.**
There exists a bounded real-linear operator
\(\mathcal Q:L^2(\Gamma_-;\mathbb R)\to C^\infty(\Gamma_+;\mathbb R)\),
where boundedness means
\(\|\mathcal Qh\|_{C^j}\le C_j\|h\|_{L^2}\) for every integer \(j\ge0\),
such that
\[
 \begin{split}
 \mathcal M
 &:=
 \{h\in L^2(\Gamma_-;\mathbb R):
          Vh=rc\text{ for a real }c\in C^\infty(\Gamma_+)\}\\
 &=\ker(V-r\mathcal Q).
 \end{split}                                                    \tag{2}
\]
Consequently \(\mathcal M\) is closed in real \(L^2\).
For \(h\in\mathcal M\), \(c=\mathcal Qh\) is unique, is in fact real
analytic, and has bounded holomorphic extensions on fixed smaller
neighborhoods in the finite cover. Its matching outer speed is
\(g_h=-\mathcal Qh\). The map \(h\mapsto g_h\) on \(\mathcal M\) is
compact into every fixed \(C^j\) space.

The complete smooth shape-matching domain is precisely
\(\mathcal M\cap C^\infty(\Gamma_-;\mathbb R)\). The projection of the
full \(L^2\) kernel of \(B\) is instead exactly
\[
 \mathcal M_2=
 \left\{h\in\ker A:
 c_h=\frac{\operatorname{Re}(\overline r\,Vh)}{|r|^2}
            \text{ on }\{r\ne0\}\text{ belongs to }L^2(\Gamma_+)\right\}.
 \tag{3}
\]
The outer \(L^2\) speed, when it exists, is uniquely \(-c_h\) almost
everywhere. Only \(\mathcal M\subset\mathcal M_2\subset\ker A\) is
asserted for the actual pair. No equality of these three spaces or
closedness of \(\mathcal M_2\) is asserted. Nor does (2) claim closedness
of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.

**3. Complete finite-jet source tests.**
In any analytic chart at \(x\in\Gamma_+\), let
\(R_N=\mathbb R[X_1,X_2]/(\text{monomials of total degree}>N)\);
\(J_x^N\) is the Taylor polynomial with factorial denominators.
Let
\[
 M_{x,N}:R_N\longrightarrow R_N+iR_N,\qquad
 c\longmapsto (J_x^N r)c\pmod{\deg>N}.
 \tag{4}
\]
An actual \(h\in L^2_\mathbb R\) lies in \(\mathcal M\) if and only if
\[
 \ell(J_x^N Vh)=0                                                \tag{5}
\]
for every \(x,N\) and every real functional \(\ell\) annihilating
\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
suffices to use all \(N\) at the finitely many centers of the adapted
cover in part 2. For \(h\in\ker A\), testing all zero points of \(r\)
instead of all outer points also suffices.

Every equation in (5) is the exact complete-inner-source moment
\[
 \ell(J_x^N Vh)=-\int_{\Gamma_-}h(y)K_{x,N,\ell}(y)\,dS_y,\qquad
 K_{x,N,\ell}(y)=
       \ell\!\left(J_{x,z}^N[q(y)P(z,y)]\right).                  \tag{6}
\]
The kernel is real and smooth. In particular \(q(y)\) remains inside
the real functional. A real basis of each finite cokernel in the
finite-center formulation gives a countable collection \(\mathscr K\)
of these actual kernels, and
\[
 \mathcal M=(\overline{\operatorname{span}_{\mathbb R}\mathscr K}
                    ^{\,L^2})^\perp .                         \tag{7}
\]

**4. The exact primitive-divisor remainder.**
At any outer point, in the real analytic germ ring, write
\[
 r=\rho(a_0+ib_0),\qquad \gcd(a_0,b_0)=1,                       \tag{8}
\]
where \(\rho\) is the greatest common divisor of \(\operatorname{Re}r\)
and \(\operatorname{Im}r\), with every prime multiplicity retained.
It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
need not be the unit ideal. For every actual \(h\in\ker A\), there is
a unique real analytic germ \(t_h\) such that
\[
 Vh=(a_0+ib_0)t_h.                                              \tag{9}
\]
A real smooth matching speed exists near that point exactly when
\(\rho\) divides \(t_h\) in the analytic germ ring.

More explicitly choose real linear coordinates \((z,t)\) and write
\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
distinguished of degree \(m\) in \(t\). For \(m=0\) there is no
remainder. Otherwise analytic division gives
\[
 t_h=DQ_h+\sum_{j=0}^{m-1}R_{h,j}(z)t^j.                         \tag{10}
\]
The complete extra source conditions are \(R_{h,j}\equiv0\) as
analytic germs. Fixed nested contour division constructs real-linear
operators \(\mathscr L_j\) on the local analytic complex traces,
independent of \(h\), with
\[
 R_{h,j}(z)=-\int_{\Gamma_-}h(y)
       \mathscr L_j[q(y)P(\,\cdot\,,y)](z)\,dS_y,\quad h\in\ker A.
 \tag{11}
\]
Their kernels are smooth in \(y\), analytic in \(z\), and all their
Taylor moments are bounded source functionals. Thus finitely many
remainder functions can mean infinitely many scalar source equations.
No real zero curve, simple zero, normal crossing, or generic-position
assumption enters (8)–(11); isolated real zeros and singular strata
are included.

Here is the exact remaining quantifier for physical smooth controls.
Put \(\mathcal H=\ker A\) in real \(L^2\), and
\[
 \mathcal H_0=\overline{\mathcal H\cap C^\infty(\Gamma_-;\mathbb R)}
                    ^{\,L^2}.
 \tag{12}
\]
Then every smooth phase-compatible source lifts if and only if
every \(K\in\mathscr K\) belongs to \(\mathcal H_0^\perp\).
Every \(L^2\) phase-compatible source lifts if and only if
\[
 \mathscr K\subset\mathcal H^\perp
            =\overline{\operatorname{Ran}A^*}^{\,L^2}.          \tag{13}
\]
Neither inclusion is proved by this proposition. In particular no
density of the smooth kernel in the full \(L^2\) kernel is assumed.

**5. Global radiation identity and the support of the singular tests.**
Represent a real finite-jet functional at \(x\) by its unique complex
tangential point distribution \(\lambda\) on \(\Gamma_+\):
\(\ell(J_x^N w)=\operatorname{Re}\langle\overline\lambda,w\rangle\).
Finite sums at finitely many points are allowed. Pairings of complex
distributions here are complex-linear in the test function. Set
\[
 Z_\lambda(z)=\langle\overline{\lambda(x)},G(z,x)\rangle,\qquad
 K_\lambda(y)=\operatorname{Re}
                  (q(y)\partial_{\nu_-}Z_\lambda(y)).          \tag{14}
\]
Off the finite support, \(Z_\lambda\) is the actual outgoing Green
probe in the original inner exterior; no obstacle or incident data
is added. Equation (6) becomes
\(\operatorname{Re}\langle\overline\lambda,Vh\rangle
=-\int hK_\lambda\).

Let \(\Psi(\theta,x)\) be the FF4 far field of \(G(\,\cdot\,,x)\).
The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
\(G_-\times G_-\), including the diagonal, and
\[
 H(x,z)=\frac{k}{16\pi^2}\int_{S^2}
                    \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
 \tag{15}
\]
Writing \(\mathcal F_\lambda\) for the FF4 far field of \(Z_\lambda\),
\[
 \begin{split}
 \mathcal Q_{\rm rad}(\lambda)
 &:=\langle\overline{\lambda(x)}\otimes\lambda(z),H(x,z)\rangle\\
 &=\frac{k}{16\pi^2}\|\mathcal F_\lambda\|_{L^2(S^2)}^2\ge0,\\
 \mathcal F_\lambda(-d)&=0 .
 \end{split}                                                   \tag{16}
\]
For finite sums of tangential point distributions the inequality is
strict whenever \(\lambda\ne0\). More generally, (14)–(16) have a
distributional meaning for every
complex distribution \(\lambda\) on the outer wall, with the field
evaluated off its support. The equality is nonnegative in general,
and it is strictly positive whenever \(\lambda\ne0\) and
\(\operatorname{supp}\lambda\) is a proper closed subset of
\(\Gamma_+\). In particular every nonzero distribution supported on
\(\{r=0\}\) radiates, including curve-supported and singular-stratum
distributions. It need not belong to a finite-energy class.
Multiplication by \(r\) on such distributions is still interpreted
distributionally; support on \(\{r=0\}\) alone does not make
\(r\overline\lambda\) zero. No singular boundary self-product or
\(H^1\) energy of \(Z_\lambda\) is asserted.

**6. What the complete shell space can and cannot remove.**
Let
\[
 E_{\mathbb C}=\{e\in H_0^1(\Omega;\mathbb C):Le=0\}
 \]
be the entire shell eigenspace, and put
\(q_e=\partial_{\nu_-}e,\ r_e=\partial_{\nu_+}e\).
Every actual source, with no phase or division restriction, satisfies
\[
 \int_{\Gamma_+}(Vh)r_e=-\int_{\Gamma_-}hqq_e
                 \quad(e\in E_{\mathbb C}).                   \tag{17}
\]
If it lifts to \(g_h\), this is
\(\int g_hrr_e=\int hqq_e\). In particular the two physical modes
\(U,\overline U\) give the \(q^2,r^2\) and \(|q|^2,|r|^2\) identities.

For every \(e\in E_{\mathbb C}\), the Green potential with density
\(r_e\) is \(e\) in \(\Omega\) and zero in \(G_+\). Hence, for a
nonzero \(\lambda\) supported on a proper closed part of the outer wall,
\[
 \mathcal F_{\lambda+\overline{r_e}}=\mathcal F_\lambda,\qquad
 \mathcal Q_{\rm rad}(\lambda+\overline{r_e})
              =\mathcal Q_{\rm rad}(\lambda)>0.                \tag{18}
\]
Thus addition of any retained full-shell mode cannot remove the
radiation of a nonzero jet test or zero-stratum distribution.

All common translations and axial rotations from fact
ccec61f8b1a236b2 belong to \(\mathcal M\cap C^\infty\):
\[
 (h,g)=(b\cdot\nu_-,b\cdot\nu_+),\qquad
 (h,g)=((Kx)\cdot\nu_-,(Kx)\cdot\nu_+),\quad K^T=-K,\ Kd=0.
 \tag{19}
\]
They satisfy every source remainder moment. The forced physical
adjoint mode \(\lambda=ir\), represented by
\(e=-i\overline U\), is unchanged and remains nonradiating.
In particular every jet-test kernel from (5), or a finite sum of
such tests, obeys the necessary global identities
\[
 \int_{\Gamma_-}(b\cdot\nu_-)K_\lambda=0,\qquad
 \int_{\Gamma_-}((Kx)\cdot\nu_-)K_\lambda=0.                    \tag{20}
\]

Equations (11), (16)–(18) locate the physical remainder without
claiming that it vanishes. The complete Green identities (17) hold
for all sources before matching is imposed. Radiation positivity
does not show that \(K_\lambda\) annihilates the smooth phase kernel
in (12), and the full finite shell space cannot cancel its probe's
radiation. Even an affirmative answer to the missing inclusion in
(12) or (13) would establish lifting of tangent controls, not
exclusion of an isolated original equal-data pair. The separate full
adjoint radiation question of ccec61f8b1a236b2 and the global
fixed-plane uniqueness implication remain open.

exec
/bin/bash -lc "rg -n -i -C 5 'do not cite|bierstone|milman|numdam|1988' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc "rg -n '##|Green|analytic|away from|rigid|rotat|translat|smooth.*kernel' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
10:## statement
32:Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
52:## Proposition
58:   Consequently A has a smooth real kernel and extends compactly from
60:   away from Gamma_-, extends the cross-wall trace to real L2 h.
87:   smooth, separated Green kernel; Re and Im of distributions and
126:3. **A forced physical annihilator and the retained translations.** One has
141:   common translations, whose common far field changes by the factor
148:   Axial rotations are retained as well. For every real skew-symmetric
151:   field v_h=-(Kx) dot grad U. The common far field of the rotated
153:   of the two data. These rotations and translations are not asserted
169:   is a nonzero real analytic function on G_-. Therefore point evaluation
171:   exceptional set is contained in the proper real analytic zero set of J.
176:   of r(x)}, since common translations supply a nonzero such value.
212:   Green reciprocity. It is a single angular zero, not zero far field.
283:## Exact scope and the next question
303:## proof
307:Its standard analytic inputs, exact sources, and hypothesis checks are
315:## 0. Analytic inputs, sources, and limited proofs
332:### 0.1 Trace, lifting, weak Green formula, and compactness
411:### 0.2 Boundary regularity and distributional continuation
438:The cutoff commutators are supported away from the physical wall, where
466:For analyticity the exact imported statement is Hunter Theorem 2.10,
468:analytic. Its factorial derivative estimate and Taylor-remainder proof
472:treated separately. An analytic function vanishing on an open set is
475:wall patch imply local zero extension and then continuation: Green's
477:source. This argument requires no analytic wall.
479:### 0.3 Hilbert inversion and range closure: proofs of the limited inputs
481:The following arguments supply the functional-analytic steps instead of
520:### 0.4 Smooth range closure: the precise separation argument
558:### 0.5 Outgoing foundation and the exact shape-derivative convention
618:Finally, the integral Green potentials with L2 density have the claimed
628:shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
635:## 1. Outgoing foundation and the limited shape derivative
637:We record the needed fixed-domain argument, with the analytic inputs
694:outgoing spherical expansion. Its imaginary Green identity is
697:outside the sphere, and analytic continuation gives zero in the full
698:connected exterior. Interior analyticity can be reduced to that of
713:The same estimates give all fixed higher norms away from the source.
761:## 2. Green representation and the two adjoints
766:up to a wall away from its pole. Applying Green's identity with two
797:Green symmetry identifies the inner integral with partial_(nu_-)W_f.
798:This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
805:uses the integral for v_h away from Gamma_-; it makes no H^1 trace
843:## 3. Critical zeros and exact smooth matching
849:solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
850:and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
853:wall U is already an analytic fluid field on both sides, so the same
898:## 4. Complete-wall Green identities and common translations
907:it vanishes near infinity. The Green potential W_1 has exactly the same
914:Independently, Green's identity between v_h and conjugate(U) on the
926:v with outer trace f_0. Green's identity on the complete outer exterior,
935:by 4pi. The plane term is F_v(d), by the exterior Green representation
941:For a common translation by t b, the physical total field is exactly
955:For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
956:The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
957:the Laplacian is rotation invariant, its complete boundary value is zero,
968:translation -Ka. No claim that this group orbit is the entire kernel,
971:## 5. Boundary rank from the actual unit-plane source
998:Only one Green asymptotic is required. For y in any fixed bounded part
1007:The inverse and boundary estimates preserve that bound. Green symmetry
1019:The leading constant is nonzero. Each v_h is analytic in G_-, and so
1020:J is a nonzero real analytic function there. Its nonzero set is open
1034:For the full control space, at a regular outer point translations
1042:## 6. Radiation, unweighted cancellations, and the full shell sector
1071:Within the shell, W_f is homogeneous and has zero inner trace. Green's
1197:## 7. Collar reconstruction and its complete-wall limit
1223:actual smooth fields, uniform on compact subpatches. No analytic wall
1270:## 8. What transfers and what is still missing
1273:concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
1286:subset; a proper analytic zero set can contain a hypersurface. We have
1292:Green identities give (16), with no factor f, and the actual plane
1302:fibers, the shape derivative, or the common translations. General
1305:## intuition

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
/bin/bash -lc "sed -n '761,808p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

exec
/bin/bash -lc "sed -n '941,969p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

exec
/bin/bash -lc "rg -n '"'^## proof|## |Green|analytic|smooth'"' ../fact_graph/facts/9777c4cd61c4e2fd.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "MAL1966", "authors": ["Bernard Malgrange"], "title": "Ideals of Differentiable Functions", "year": 1966, "cited_for": "Chapter III section 2 definitions and section 3 Corollaries 3.6 (analytic and formal division), 3.7 (Weierstrass preparation), Theorem 3.9 (factoriality); carrying Theorem 3.1 and Lemma 3.10 proofs read. The exact statements and two-real-variable applicability checks are in PROOF section 0. Chapter VI Theorem 1.1-prime is not used.", "arxiv_search_status": "A complete-statement query returned formal-ring analogues, none used. This book has no arXiv identifier.", "local_pdf": "stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf", "publisher": "Oxford University Press for the Tata Institute of Fundamental Research", "series": "TIFR Studies in Mathematics 3", "url": "https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf"}, {"key": "HUNTER2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Chapter 2 Theorems 2.7, 2.9 and 2.10, printed pages 23-25, including the proofs: harmonic gradient and factorial derivative bounds and Taylor analyticity. Applied to the real and imaginary parts of exp(k t)P(x,y) in four real dimensions. The uniform-in-y estimates and fixed complex-neighborhood argument are given in PROOF section 2.", "arxiv_search_status": "No arXiv identifier is assigned to these author notes; the original author PDF was read.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author notes, revision 18 June 2014 as checked in round7"}]
10:## statement
11:# Actual-source analytic lifting and the radiation of its jet tests
17:outer-wall analyticity is reconstructed in the accompanying proof.
23:\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
38:Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
46:For smooth \(h\), this is exactly the outgoing physical shape derivative
57:**1. Analytic actual traces, without an analytic-boundary assumption.**
58:The entire original outer wall is real analytic. The functions
59:\(r\) and \(Vh\) are real analytic in its analytic charts, for every
61:\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
69:**2. The complete closed smooth-lifting domain.**
86:analytic, and has bounded holomorphic extensions on fixed smaller
91:The complete smooth shape-matching domain is precisely
105:of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.
108:In any analytic chart at \(x\in\Gamma_+\), let
122:\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
133:The kernel is real and smooth. In particular \(q(y)\) remains inside
143:At any outer point, in the real analytic germ ring, write
149:It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
151:a unique real analytic germ \(t_h\) such that
155:A real smooth matching speed exists near that point exactly when
156:\(\rho\) divides \(t_h\) in the analytic germ ring.
159:\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
161:remainder. Otherwise analytic division gives
166:analytic germs. Fixed nested contour division constructs real-linear
167:operators \(\mathscr L_j\) on the local analytic complex traces,
174:Their kernels are smooth in \(y\), analytic in \(z\), and all their
181:Here is the exact remaining quantifier for physical smooth controls.
188:Then every smooth phase-compatible source lifts if and only if
196:density of the smooth kernel in the full \(L^2\) kernel is assumed.
209:Off the finite support, \(Z_\lambda\) is the actual outgoing Green
216:The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
263:For every \(e\in E_{\mathbb C}\), the Green potential with density
292:claiming that it vanishes. The complete Green identities (17) hold
294:does not show that \(K_\lambda\) annihilates the smooth phase kernel
302:## proof
311:## 0. Exact dependencies and what has been replaced
313:Fact ccec61f8b1a236b2 supplies the outgoing Green representation (1),
314:smoothness of its separated kernel, the complete real and distributional
317:Its full proof was read. We also use its proof's Green reciprocity and
329:* III Corollary 3.6: if \(a(0,t)\) has finite order \(m\), every analytic
330:  germ \(f\) has a unique decomposition \(f=aQ+R\), with \(Q\) analytic
331:  and \(R\) polynomial in \(t\) of degree less than \(m\), with analytic
334:* III Corollary 3.7 prepares \(a=uP\), with \(u\) an analytic unit
339:These statements apply to real-valued germs in two real analytic wall
342:An analytic unit has nonzero value at the chart center. Distinguished
351:literature/analytic_outer_wall/. The book has no arXiv identifier.
370:reconstructs its needed smooth-root argument and strict-N application;
375:We do not use Malgrange VI1.1-prime, its all-points smooth-ideal
377:for the domain of the actual uniformly analytic source map. We do not
378:claim the stronger arbitrary-smooth-dividend ideal theorem.
380:## 1. The original outer wall is analytic
382:We first prove the exact smooth-root assertion needed here. Suppose a
383:nonzero real analytic germ \(f\) vanishes on a smooth embedded
389:\(y=g(x)\), with \(g\) smooth, \(g(0)=0\), and \(f(0,y)\) has finite
405:of the root multiset. Thus \(P\) is real analytic, \(P(0,y)=y^m\),
408:Here is the one-variable smooth-root step, including branch switching.
409:Let \(P(t,y)\) be monic with analytic coefficients, and \(b(t)\) a smooth
428:Its smooth Taylor series has only powers divisible by \(N\).
430:convergent series in \(z^N\). This proves analytic equality on \(t\ge0\).
432:coefficients, because \(b\) is smooth at zero. Thus \(b\) is analytic
438:smooth root of \(P(tv,y)\), and the preceding step makes it analytic
465:Call its analytic sum \(g_{\rm an}\).
468:to each line through the center are analytic throughout the line
472:and the hypersurface is analytic, including critical zeros of \(f\).
476:wall inside \(G_-\), where \(U\) is analytic. Its real part is a nonzero
477:germ at every point of that connected exterior: otherwise analytic
481:The smooth-root result makes all of \(\Gamma_+\) analytic. This
482:argument says nothing about analytic continuation through the inner
485:The normal of an analytic embedded hypersurface is analytic in its
486:oriented charts, so \(r\) is analytic. Moreover
503:## 2. Uniform complex source neighborhoods
505:Individual analyticity of \(v_h\) is not enough for the estimates in
509:The full kernel \(P(x,y)\) is smooth on
552:Differentiation in smooth \(y\) charts preserves the harmonic
556:The analytic parametrization of a small outer-wall chart has a
559:is chosen. Since \(q(y)\) is smooth on the compact inner wall,
566:This proves precisely the fixed-neighborhood analytic estimate in
569:## 3. A fixed contour quotient and the closed compatible domain
573:Preparation gives \(a=uP_0\), where \(u\) is an analytic unit and
617:smooth. Then \(F_h=P_0c\). Passing to Taylor series in (21)
620:Its analytic coefficients therefore vanish as germs and then on the
624:This proves that every smooth actual quotient is analytic and
628:smooth partition \(\chi_i\) subordinate to them. Define on all
631:It is real-linear, smooth, and bounded into every \(C^j\).
634:Conversely \(Vh-r\mathcal Qh=0\) itself gives a smooth real
642:The real speed is \(-c\), so the smooth physical statement follows
651:argument for smooth quotients, and no extra regularity for it
654:## 4. Compatible finite jets and the exact source kernels
676:\(\operatorname{Re}Vh/a\). Formal uniqueness makes its analytic
677:remainder zero. Its analytic quotient \(Q_h\) has Taylor series \(C\).
678:The analytic function \(\operatorname{Im}Vh-(\operatorname{Im}r)Q_h\)
685:everywhere by continuity. They give the smooth global quotient.
687:If \(Ah=0\) is already imposed, the real analytic quotient on
691:analytic; it is not a single-point substitute for a theorem about
692:arbitrary smooth dividends.
699:\(\ell\). The resulting kernel is real and smooth on the entire
706:## 5. Primitive division and its actual-source remainders
708:The real analytic germ ring is a domain and is factorial by the
720:The germ \(t\) is real analytic and unique. This proves (9).
724:If \(w=rc\) with \(c\) smooth, cancellation on the dense set
726:The formal/analytic division argument of Section 3 makes the
727:smooth quotient analytic. Conversely analytic divisibility
729:Thus the exact local quotient module of phase-compatible analytic
730:traces by analytically matched traces is
738:unit merely because it has no real smooth zero arc.
741:(21), with divisor \(D\), gives (10), and its analytic uniqueness
743:\(R_{h,j}\) as analytic germs. Unit factors do not affect this
752:defines a real-linear analytic quotient operator
753:\(\mathscr T(w)\) on every local analytic complex trace.
755:For \(w=Vh\) and \(h\in\ker A\), (23) proves analytic divisibility,
780:Differentiating its remaining analytic \(z\) variable gives every
782:coefficients is equivalent to vanishing as an analytic germ.
783:The inner kernels remain smooth since the original separated
785:contour argument. This proves all the analytic and source claims
789:If an analytic phase-compatible germ failed divisibility but passed
790:every finite cokernel test, Section 4 would give an analytic quotient,
801:All smooth phase controls lift precisely when every \(K\in\mathscr K\)
809:\(\mathcal H_0\) is nonzero, some smooth phase control has a
814:## 6. The radiation carried by the point-jet tests
836:apply Green's formula to \(G(\,\cdot\,,x)\) and
844:where Green reciprocity \(G(x,z)=G(z,x)\) is used.
856:On a compact fluid product, \(H_0\) is jointly smooth, including
857:the diagonal: it is the outgoing correction to the smooth
866:is analytic at \(x=z\) by its power series in \(|x-z|^2\).
867:Thus \(H=\operatorname{Im}G\) is jointly smooth there.
868:The far-field kernel is jointly smooth in its bounded source
873:Pairing the smooth identity (15) with
876:on the compact wall; the tensor pairing is with a smooth kernel.
879:distribution plus its smooth inner-Dirichlet correction.
902:zero in \(G_+\), and elliptic regularity and analytic continuation
908:In a small smooth Fermi chart \((y,t)\), the wall is \(t=0\) and
939:Multiplication by smooth coefficients can only lower a delta
964:Finally the complete Green reciprocity asymptotic in
969:on compact fluid source sets. Restricting to the analytic
979:## 7. Full-shell comparison and retained physical directions
981:Every \(e\in E_{\mathbb C}\) is smooth up to both original
983:already carried in ccec61f8b1a236b2. For smooth \(h\), apply
984:the bilinear Green formula to \(v_h\) and \(e\) on the whole
992:sources by smooth sources extends the identity to (1):
993:the outer traces converge smoothly and the inner integral
1023:and axial rotations (19), with their smooth matching speeds.
1025:outer speeds are analytic by part 1. Every functional (5)
1034:## 8. The precise physical gap after these calculations
1039:zero set is exactly the smooth lifting domain. This
1041:\(Ah=0\) for every smooth physical speed, nor that they
1052:and a smooth partition, it gives finitely many
1078:being in the smooth matching domain. Its far field
1092:both complete original walls, full Green response,
1100:## intuition
1101:Actual analytic source traces admit fixed contour division on a closed compatible domain. Primitive-divisor failures are exact inner-source moments. Their singular adjoint probes have a positive imaginary-Green radiation form whenever their support is a proper part of the original connected outer wall, which no full-shell nonradiating correction can remove. Automatic lifting of the actual phase kernel and original-pair uniqueness remain open.

exec
/bin/bash -lc "sed -n '466,478p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.


exec
/bin/bash -lc "sed -n '1,90p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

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
Existing max17 now owns ONE N16 call; existing max2_18 has ZERO calls. Both natively
assigned/started16:55:29UTC with absolute caps17/18 and hardtimeout5400s. No helpers.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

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

codex
The two cited facts support the Green-kernel source formula and the rigid controls used here. I’m now checking the analytic-geometry theorems that the proof uses to control phase derivatives near every interior zero.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Bierstone Milman Corollary 2.11 semianalytic locally finite stratification frontier condition Proposition 2.10 ...
web search: 
web search: 'Definition 2.1'
web search: 
web search: 
codex
The cited stratification and fiber-bound statements match the original Bierstone–Milman paper, and their hypotheses fit the sets used here. The coordinate-line estimates appear to control both the phase derivatives and the cutoff variation. I’m checking the sheet jump signs and the removal of the exceptional set next.

exec
/bin/bash -lc "sed -n '1,185p' ../fact_graph/facts/0432438feecbf0d8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 0432438feecbf0d8
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [9777c4cd61c4e2fd, ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual regular-divisor source layers and limitations of signed energy tests

Fix k>0 and d in S^2, before choosing obstacles, and use the single
incident plane p(x)=exp(ik d dot x) with coefficient one. Let D_- and
D_+ be nonempty bounded open subsets of R^3 with complete smooth
embedded one-sided boundaries Gamma_- and Gamma_+. Each material,
complete boundary and own exterior G_±=R^3 minus closure(D_±) is
connected, and closure(D_-) is compactly contained in D_+.
Let U_±=p+s_± be their sound-soft total fields, with outgoing s_± and
equal complete complex far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Put U=U_-, Omega=D_+ minus closure(D_-), and L=Delta+k^2.
The material-outward normals are nu_±, and q=partial_nu- U,
r=partial_nu+ U. In particular U=0 on both original walls.

Let G(z,x) be the outgoing Dirichlet Green function of G_-, normalized
by L_z G(z,x)=-delta_x, and set P(x,y)=partial_nu_y G(x,y) for
y in Gamma_-. For real h in L^2(Gamma_-), define away from Gamma_-

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=Vh=v_h|Gamma+,  Ah=Im(conjugate(r)w_h),  B(h,g)=w_h+rg.

For smooth real h, v_h is the actual outgoing shape derivative with
complete inner trace -hq. The separated integral, rather than an
unasserted H^1 inner trace, defines it for general L^2 h.
All L^2 spaces use surface area. Set
H=ker A in real L^2 and H0=closure_L2(H intersect C-infinity_R).
These spaces are not assumed equal. The analytic-source and control
properties used below are the precise conclusions of facts
9777c4cd61c4e2fd and ccec61f8b1a236b2.

Assume an actual outer-wall analytic chart x=x(s,t) has a neighborhood
of a compact rectangle on which

 r(s,t)=rho(s,t)r0(s,t),  rho(s,t)=e(s,t)t^m,

where m is an integer at least one, e is a nowhere-zero real analytic
function, and r0 is a nowhere-zero complex-valued real analytic
function. The curve t=0 is a regular real divisor of this actual r.
This is an additional local hypothesis, not an assertion about every
zero of r. Fixed smaller rectangles may be used below.
For h in H put c_h=w_h/r0; it is real analytic.
For epsilon>0 define on the complete outer wall

 f_epsilon=epsilon^2/(epsilon^2+|r|^2),
 g_epsilon=-Re(conjugate(r)w_h)/(epsilon^2+|r|^2),
 E_epsilon=B(h,g_epsilon)=f_epsilon w_h  (h in H).

Every g_epsilon is a real smooth outer velocity. No uniform bound on
its norm or deformation interval is assumed. Let D=partial_t,
g_ab=partial_a x dot partial_b x, g^{ab}=(g_ab)^(-1), and
J=sqrt(det g_ab), where a,b range over s,t. Let chi be a real smooth
cutoff supported in the chart, equal to one on a smaller rectangle
meeting t=0. Define

 N_epsilon(h)=integral chi^2 J |D^m E_epsilon|^2 dsdt,
 c_j(s)=D^j c_h(s,0)/j!,
 M_j(s,y)=D^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!,
 N_j(s,y)=D^j Im[q(y)P(x(s,t),y)/r0(s,t)]_(t=0)/j!.

Re and Im act on real chart variables before holomorphic
complexification; all reciprocal-unit derivatives are included.
The following is one local source-layer and energy-test proposition.

1. Exact source layers and both energy transpose terms.

For all h in H the entire phase equation gives

 integral_Gamma- h(y)Im[q(y)P(x(s,t),y)/r0(s,t)]dS_y=0,
 integral h N_j(s,.)=0,  c_j(s)=-integral h M_j(s,.).

Put delta=epsilon^(1/m), A_*(s)=|e(s,0)r0(s,0)|^2, and for
0<=ell<=m and A>0 set

 I_(m,ell)(A)=integral_R |partial_u^m[u^ell/(1+A u^(2m))]|^2 du.

This number is finite and positive. On the actual source subspace of
H where c_j vanishes identically on the chart for every j<ell,

 delta^(2m-2ell-1) N_epsilon(h)
  -> integral chi(s,0)^2 J(s,0)|r0(s,0)|^2 I_(m,ell)(A_*(s))
                    [integral_Gamma- h(y)M_ell(s,y)dS_y]^2 ds.

Convergence is uniform on its L^2 unit ball. If the first nonzero
coefficient of a fixed actual source has order ell<m and
chi(s,0)c_ell(s) is not identically zero, then for small epsilon
N_epsilon(h)>=C_h epsilon^((2ell-2m+1)/m) with C_h>0.
If all c_j for j<m vanish, then on each fixed smaller rectangle

 ||E_epsilon||_H^m <= C epsilon^(1/(2m))||h||_L2,

where H^m uses the induced metric, equivalently all coordinate
derivatives through order m. Consequently, for each fixed actual h,
an o(epsilon^(-1/(2m))) bound for ||D^m E_epsilon|| on every smaller
rectangle would force c_h to be divisible by rho in real analytic
functions. No such bound on all H or all smooth H is asserted.

The norm is the complete real quadratic source form

 N_epsilon(h)=integral_Gamma- integral_Gamma- h(y)h(z)
                                   M_epsilon(y,z)dS_y dS_z,
 P_epsilon,m(s,t;y)=sum_(j=0)^m binom(m,j)(D^j f_epsilon)
                                           D^(m-j)P(x(s,t),y),
 M_epsilon(y,z)=Re{q(y)conjugate(q(z)) integral chi^2 J
                 P_epsilon,m(s,t;y)conjugate(P_epsilon,m(s,t;z))dsdt}.

For a complex smooth multiplier lambda, or a tangential distribution,
define Z_lambda(z)=<conjugate(lambda(x)),G(z,x)> on the complete outer
wall, K_lambda=Re(q partial_nu- Z_lambda), and
C_lambda=Re(r conjugate(lambda)). Distribution pairings are complex
linear in the test function. Extend by zero the smooth multiplier

 lambda_epsilon=(-1)^m J^(-1)D^m[J chi^2 D^m E_epsilon].

Then

 N_epsilon=-integral_Gamma- h K_(lambda_epsilon)
                       +integral_Gamma+ g_epsilon C_(lambda_epsilon)
           =-integral_Gamma- h K_(f_epsilon lambda_epsilon).

Neither K_lambda=0 nor C_lambda=0 is assumed for this multiplier.

2. Complete signed energy identity.

Use shell-side Fermi coordinates
X(s,t,n)=x(s,t)+n nu_+(x(s,t)) for -a<n<=0, with a>0 smaller than the
wall gap and tubular radius. Now g_ab,g^{ab},J_n are the actual metric,
inverse metric and surface density at n=constant. Put
b_geom=partial_n log J_n and beta^b=J_n^(-1)partial_a(J_n g^{ab}), so

 L=partial_n^2+b_geom partial_n+g^{ab}partial_a partial_b
                                              +beta^b partial_b+k^2.

Extend f_epsilon constantly in n. Choose real smooth eta(n), gamma(n)
equal to one near zero and zero near -a, with gamma>=0, and set
alpha=eta chi, p_der=m-1, z=D^p_der(f_epsilon v_h), and
phi_epsilon=alpha z. Extend phi by zero outside this chart in the
complete Omega. Its exact forcing F_epsilon=L phi_epsilon is

 F_epsilon=alpha{D^p_der[(Delta f_epsilon)v_h
                         +2g^{ab}(f_epsilon)_a(v_h)_b]
                        +[L,D^p_der](f_epsilon v_h)}
          +2[alpha_n z_n+g^{ab}alpha_a z_b]+(Delta alpha)z,
 [L,D^p_der]u=-sum_(j=1)^p_der binom(p_der,j){
       (D^j b_geom)partial_n D^(p_der-j)u
      +(D^j g^{ab})partial_a partial_b D^(p_der-j)u
      +(D^j beta^b)partial_b D^(p_der-j)u}.

The empty sum is zero. Delta is the actual Euclidean Laplacian in
these coordinates. In particular Delta f=g^{ab}f_ab+beta^b f_b and
Delta alpha=alpha_nn+b_geom alpha_n+g^{ab}alpha_ab+beta^b alpha_b.
Every unit, denominator, cutoff and metric derivative is retained.
Equivalently,

 F_epsilon(X)=-integral_Gamma- h(y)q(y)
                    L_X{alpha D^p_der[f_epsilon P(X,y)]}dS_y.

Write zeta_h=partial_nu+ v_h=-integral_Gamma- hq partial_nu_x P.
At n=0, phi=chi D^p_der E_epsilon and
phi_n=chi D^p_der(f_epsilon zeta_h).
For the vector field gamma(n)nu_+, extended by zero, the full-shell
Rellich identity is

 integral_Gamma+ (|phi_n|^2-|grad_Gamma phi|^2+k^2|phi|^2)
                         =integral_Omega R_epsilon dV,
 R_epsilon=2gamma Re(F_epsilon conjugate(phi_n))
       +(gamma'-b_geom gamma)|phi_n|^2
       -[gamma partial_n g^{ab}+(gamma'+b_geom gamma)g^{ab}]
                                         Re(phi_a conjugate(phi_b))
       +(gamma'+b_geom gamma)k^2|phi|^2.

The inner flux is zero because the test vanishes near that wall.
The integration domain and inner source remain complete.

Set a_h(s,n)=eta(n)chi(s,0)v_h(X(s,0,n)) and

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

exec
/bin/bash -lc "sed -n '1,180p' ../fact_graph/facts/e1a550f65eb9c368.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e1a550f65eb9c368
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2, 9777c4cd61c4e2fd, 0432438feecbf0d8]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual critical imaginary source energy, signed current, and component phase necessity

Fix k>0 and d in S² before choosing the original strictly nested CB pair
D_- compactly contained in D_+. Each material, complete smooth embedded
one-sided boundary Gamma_±, and own exterior G_± is connected. Suppose
the outgoing sound-soft total fields for p(x)=exp(ik d.x), coefficient one,
have equal complete complex FF4 far fields. Let U=U_- and
Omega=D_+ minus closure(D_-). The accepted facts give LU=0,
L=Delta+k², on G_-, and U=0 on BOTH complete original walls.

The normals nu_± point out of their respective materials. Put
q=partial_nu- U, r=partial_nu+ U. Let G_out be the actual outgoing
inner-exterior Dirichlet Green function, L_x G_out(x,y)=-delta_y,
and P(x,y)=partial_nu_y G_out(x,y) for y in the complete Gamma_-.
For real h in L²(Gamma_-) set, away from that wall,

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=v_h|Gamma+, A h=Im(bar r w_h),
 Hcal=ker A, Hcal_0=closure_L²(Hcal intersect C-infinity_R).       (1.1)

For smooth h, v_h is the actual outgoing shape derivative with complete
inner trace -hq. We never identify Hcal_0 with Hcal. A general L² h
is used only in separated collars, where (1.1) is smooth and analytic.

Use an analytic chart x=x(s,t) of the ACTUAL outer wall. The inward
Fermi coordinates are

 X(s,t,n)=x(s,t)-n nu_+(x(s,t)), 0<=n<n_0.

Write the Euclidean metric as dn²+g_ab(s,t,n)dy^a dy^b, y=(s,t);
g^{ab} is its inverse and j=sqrt(det g_ab). Put
H_geom=partial_n log j. Subscript 0 on a geometric coefficient below
means its value at (s,0,0). The actual inward wall derivative is
a=partial_n U|n=0=-r. Assume on a neighborhood of a compact rectangle

 a(s,t)=e(s,t)t r_0(s,t),                                  (1.2)

where e is real analytic and nowhere zero and r_0 is complex valued,
real analytic and nowhere zero. This is a SIMPLE REGULAR DIVISOR
hypothesis on the actual field, not a description of every zero.
Let b_0=e r_0 and define, using the actual wall metric,

 gamma(s)=-(1/3) Im[(grad_Gamma b_0/b_0).grad_Gamma t]_(t=0)
         =-(1/3)(grad_Gamma arg r_0.grad_Gamma t)_(t=0).   (1.3)

The expression is independent of a local choice of argument. Work on
a fixed compact s interval I where |gamma|>=gamma_*>0. This is an
additional LOCAL assumption, not supplied by CB or by simple division.

Let psi(s,t,n) be a fixed real smooth cutoff with compact tangential
support in this rectangle, zero near n=n_0, and possibly nonzero at
the original wall. Extend it by zero off this outer collar. All patches
may be decreased once depending on the fixed field and geometry,
independently of h and of the regulator. Put psi_0(s)=psi(s,0,0).

For every h in Hcal, phase compatibility makes
w_h=r_0 c_h with c_h real analytic. Define the ACTUAL real moment

 c_0(s)=c_h(s,0)=-integral_Gamma- h(y)M_0(s,y)dS_y,
 M_0(s,y)=Re[q(y)P(x(s,0),y)/r_0(s,0)].                    (1.4)

The same full phase equation annihilates the imaginary kernel
N_0(s,y)=Im[qP/r_0](s,0,y); it does not annihilate M_0.

On the complete shell put S=|U|², J=Im(bar U grad U), and for tau>0,

 D_tau=S+tau²,
 F_tau=v_h bar U/D_tau=A_tau+iB_tau,
 R_tau=2tau²[grad bar U.grad(v_h/D_tau)-k²F_tau].          (1.5)

The localized imaginary energy, signed current, forcing pairing and
cutoff term are

 E_tau=integral psi² D_tau |grad B_tau|²,
 C_tau=2integral psi² B_tau J.grad A_tau,
 P_tau=integral psi² B_tau Im R_tau,
 L_tau=-2integral psi D_tau B_tau grad B_tau.grad psi.    (1.6)

Integrals in (1.6) use the actual volume and metric. Define

 G_0(s)=|e(s,0)r_0(s,0)|²,  C_0(s)=c_0(s)/e(s,0),
 K_*=(pi/2) integral_0^infinity u^7/(1+u^6)^(3/2)du
    =(pi/12) Beta(4/3,1/6),

 Q_psi(h)=K_* integral_I psi_0² j_0 g_0^{tt}
               G_0^(7/6) |gamma|^(-2/3) C_0² ds.        (1.7)

Here Beta(a,b) is defined by
integral_0^infinity z^(a-1)/(1+z)^(a+b)dz; no special-function theorem
is needed. The integral in K_* is finite and strictly positive.

The following proposition holds, with constants
depending on the fixed patch, cutoffs, field and geometry only.

* There is an exact analytic transverse factorization
  U=n b(s,t,n)(t-zeta(s,n)), with b nonzero,
  Re zeta=mu(s)n²+O(n³), Im zeta=-gamma(s)n²+O(n³), and

  mu=(Delta_Gamma t)/6+
                (grad_Gamma log|e r_0|.grad_Gamma t)/3 at t=0.       (1.8)

  All derivatives of the remainders used below are uniform on I.
  In particular U has no real zero for 0<n<n_0 in this patch.

* For B=Im(v_h/U), which is defined for n>0 in this patch, let

  E(n)=integral_I integral psi² j S
       [(partial_n B)²+g^{ss}(partial_s B)²
         +2g^{st}(partial_s B)(partial_t B)
         +g^{tt}(partial_t B)²]dt ds.

  Then, uniformly on the L² unit ball of Hcal,

  n² E(n) =
    integral_I [pi psi_0² j_0 g_0^{tt}|r_0(s,0)|²/(2|gamma|)]
                                                  c_0(s)²ds + O(n). (1.9)

* Uniformly on that same source ball, as tau decreases to zero,

  E_tau=tau^(-1/3) Q_psi(h)+O(tau^(-1/6))||h||²,
  C_tau=tau^(-1/3) Q_psi(h)+O(1+|log tau|)||h||²,
  L_tau=O(tau^(-1/6))||h||²,
  P_tau=O(tau^(-1/6))||h||².                              (1.10)

  These are SIGNED estimates for C_tau, L_tau and P_tau. In particular
  tau^(1/3)P_tau tends uniformly to zero; no assertion about the
  corresponding absolute forcing integral is inserted.

* If c_0 vanishes throughout a fixed neighborhood of the tangential
  support, E_tau<=C||h||² uniformly, and the local unregularized energy
  integral_0^{n_0}E(n)dn is finite. If Q_psi(h)>0, E_tau instead diverges
  with the positive coefficient in (1.10), and (1.9) gives infinite
  unregularized local energy. Every matched translation and axial
  rotation has c_0=0 on this SAME geometry and passes the boundedness
  test, with its actual normal trace retained.

* For smooth h in Hcal the exact full-shell identity is
  E_tau=L_tau+C_tau-P_tau, and E_tau=C_tau-P_tau for psi=1.
  The localized collar identity extends to all L² h in Hcal. The leading real
  source quadratic in (1.7) therefore occurs on BOTH sides. The
  calculation does not prove c_0=0 on Hcal_0, does not produce an
  actual nonzero c_0 there, and does not establish automatic lifting.

The first two bullets do not import a zero-free hypothesis into the
whole shell. The finite-tau identity covers all other wall regions,
interior zeros, multiple divisors, gamma=0 and singular strata.



## Complete source, boundary and global clauses

The FF4 convention used here is
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2), with the same complete
complex F on S². All source norms are real L²(Gamma_-) norms with surface
area; volume integrals use Euclidean volume in the indicated coordinates.
Every occurrence of O(||h||² times a regulator rate) is uniform on Hcal.
The slice O(n) in (1.9) is O(n)||h||². Regulators satisfy 0<tau<=1/2.
The full-shell formulas below require smooth h; the separated outer-collar
formulas and estimates apply to all h in Hcal in L².

The analytic factor in (1.8) also satisfies
b(s,t,0)=e(s,t)r_0(s,t) and b_n(s,t,0)=-(H_geom(s,t,0)/2)b(s,t,0).
Define x_c=Re zeta, eta=-Im zeta, T=t-x_c, and G_b=|b|². Thus
eta=gamma n²+O(n³), x_c=mu n²+O(n³), and |eta| is comparable to n².
For each h in Hcal there are real analytic C_h,H_h with

 v_h/b=C_h+i n H_h, C_h(s,t,0)=c_h(s,t)/e(s,t),
 z_h(s,t)=partial_n v_h(X(s,t,0))
          =-integral_Gamma- h(y)q(y)partial_n P(X(s,t,0),y)dS_y,
 H_h(s,t,0)=Im[z_h/(e r_0)],

web search: 
web search: 
codex
The sheet jump signs, exceptional-set cutoff, and component formulas check out. The final estimate also gives convergence for the full cutoff limit, uniformly over the source unit ball. I’m recording the report, including the stated limits on what this interior result proves.

web search: 
web search: Let M be a real analytic manifold and let {X_i} be a locally finite family of semianalytic subsets of M. There is a locally finite semianalytic stratification of M compatible with every X_i: a partition into connected semianalytic real analytic submanifolds, each X_i is a union of strata, and if a distinct stratum S meets the closure of T, then S is contained in the closure of T and dim S < dim T.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f821101940b8d74c22f2b3ae78bf6894cb97a393
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f821101940b8d74c22f2b3ae78bf6894cb97a393
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f821101940b8d74c22f2b3ae78bf6894cb97a393
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f821101940b8d74c22f2b3ae78bf6894cb97a393
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T165927Z_110af7f800d2/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
110,095
{
  "verification_report": {
    "summary": "The proof passes sequential verification. No critical errors, gaps, or applicable hard-prohibition violations were found. The cited facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd supply the actual Green representation, separated-kernel regularity, analytic setting, and rigid controls under the stated hypotheses. Their relevant statements contain no unproven residual-narrowing premise. The additional obstacle assumptions legitimately specialize a local argument that requires fewer hypotheses.\n\nExternal references were checked by arXiv theorem search first and then against the original publication. Definitions 2.1, 3.1 and 3.2, Proposition 2.10, Corollary 2.11, and Theorem 3.14 match the uses made here. The bounded semianalytic sets and coordinate projections satisfy the required ambient, graph, and relative-compactness hypotheses. See [Bierstone–Milman, Semianalytic and subanalytic sets (1988)](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).\n\nSections 3–4 correctly exclude two-dimensional critical-zero strata using the analytic Helmholtz Cauchy-jet argument. The frontier condition yields the asserted exceptional-set size. Discrete projection fibers and graph change of variables establish finite local nodal area. Uniform bounds on monotonic coordinate-line intervals establish integrability of the classical phase derivatives off Z and uniformly bounded cutoff variation, including nonmonotone chi.\n\nSections 5–7 correctly derive the divergence identity away from Z and its source-uniform domination. The regular-sheet expansion gives the stated normal traces, jump sign, and orientation independence. The explicit ball cutoffs have vanishing integrated gradient; boundedness of V therefore removes every possible residual distribution on E. Finite sheet area and integrable volume domination justify the remaining limits. The componentwise argument retains exactly the included sides and has bounds independent of the component.\n\nSections 8–10 establish the full epsilon limit uniformly over the real L2 source unit ball. The sublevel-set error tends to zero by integrability and the zero volume of Z; uniform variation bounds extend convergence to continuous compactly supported tests. Fubini and differentiation under the surface integral justify the smooth complete-source kernels. The parity formulas, rigid-control cancellation, cosine/sine equivalence, and Hcal_0 orthogonality reformulation follow. The proof preserves its stated interior-only scope and does not infer wall-limit estimates, automatic phase compatibility, or uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
