started_at_utc: 2026-10-21T23:11:43.796466+00:00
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
session id: 01a160bc-229f-71b0-8011-48e274c4d118
--------
user
Run_id: 20261021T231143Z_662ab3ec6ea8. Statement: # Strong-analytic oblate neighborhoods with singleton full CB fibers

execution_backend: PHAROS. Worker stage11a, continuation round27.
Status: AUTHOR_UNVERIFIED. This is one complete author theorem and proof.
No native verification is authorized or performed in this assignment.

The complete forward statement F and complete conditional consumer
statement C follow as internal supporting statements. Their entire proofs
are included in P.md. The final theorem below supplies all of C's F1–F5
internally from F; it has no independent continuation or competitor
premise. No unverified global-memory entry is a predecessor.

Each marked source has local notation and equation numbering. In F,
u_D denotes the scattered field; in C, s_D denotes the scattered field
and u_D denotes the material-zero extension of the total field. In the
final theorem we use s_D for the scattered field and u_D for that zero
extension. These conventions describe identical physical fields after
this explicit translation; no amplitude or norm is renormalized.
F's E is C's A0, with the same disk K, map X and whole material D_g.
C's M_res, C_B and M_J remain distinct. Radial polynomials, physical
annuli and analytic quotient letters are local to their marked blocks.

All original source text, including its historical author-status and
scope clauses, is retained byte for byte. A sentence that a full-fiber
application is future work describes that source module in isolation.
The final theorem and final integration below are the new combined
claim. The sole native predecessor used at conclusion scope is
f0504a2b98a31670, parts 2 and 4, with its hypotheses paid internally.
Accepted 536348d713ad1b11 supplies method provenance, not an oblate
conclusion. Exact historical C142/C140/C139 inputs and their actual
source/review bindings are retained in P.md and SOURCE_SCOPE.md.


<!-- BEGIN COMPLETE_FORWARD_STATEMENT -->
# Actual all-mode oblate continuation and physical-face stability

execution_backend: PHAROS. Worker stage11a, continuation round26.
Status: AUTHOR_UNVERIFIED complete proof attempt. No fact_submit is
authorized or performed. This statement is not a new accepted fact.

Fix k>0, a real unit vector d, c in R^3, a>0, and s>0. The only incident
field is p(x)=exp(ik d·x), with coefficient exactly one. Put

    eta=d·omega, omega_perp=omega-eta d,
    X(xi,omega)=c+a[sqrt(1+xi^2) omega_perp+xi eta d],
    K={c+y:y·d=0, |y|<=a}.

For real xi>0 and omega in S^2 this map is a real analytic diffeomorphism
onto R^3\K. Write xi(x),omega(x) for its inverse. Extend xi by zero on K.
The reference obstacle is E=K union {x outside K:0<xi(x)<s}; its semiaxes
are a sqrt(1+s^2), a sqrt(1+s^2), as, and its short axis is parallel to d.

Let Q={omega in C^3:omega·omega=1}, with bilinear dot product, and let
Q_S={omega in Q:|Im omega|<S}. Complex vector norms are Hermitian.
Its closure in Q is compact. A perturbation g is holomorphic on a
neighborhood of this closure, real on S^2, with norm
||g||_S=sup_(Q_S)|g|. Define the whole material

    D_g=K union {x outside K:0<xi(x)<s+g(omega(x))}.

A legal CB obstacle here means a nonempty bounded open material with
path-connected material, a connected complete compact embedded
one-sided C-infinity boundary, and connected own exterior. For such a
body D let U_D=p+u_D be its actual whole-exterior sound-soft total field,
with outgoing u_D and FF4 normalization

    u_D(r theta)=exp(ikr)F_D(theta;d,k)/(4 pi r)+O(r^-2).

All modes and all complex far-field values are retained.

## Forward theorem

There are finite S,C>0 and epsilon>0, depending only on the fixed
k,d,c,a,s, and a connected conjugation-invariant open set
mathcal D in C^3 containing all of R^3\K, such that every allowed g
with ||g||_S<epsilon has the following properties.

1. D_g is a legal CB obstacle. Its entire boundary is
   {X(s+g(omega),omega):omega in S^2}. It is the image of E under a
   global C-infinity diffeomorphism equal to the identity near K and
   outside a fixed compact set. In particular the displayed disk is
   inside the open material, not a separately appended boundary.

2. The actual U_(D_g) has a single-valued holomorphic continuation H_g
   to mathcal D, solving sum_j partial_(z_j)^2 H_g+k^2 H_g=0 there.
   It agrees with the actual field on EVERY real point of its own
   exterior, and

       sup_(mathcal D)|H_g-H_0| <= C ||g||_S.                 (S1)

   Here H_0 is constructed by the same full outgoing inverse with
   g=0. On R^3\K it is the actual reference continuation supplied by
   C142, by equality on the exterior and analytic continuation.
   C142 is not assumed to supply the perturbed continuation.

   Thus, for every fixed compact T subset R^3\K, a tau_T>0 chosen
   independently of g gives T_(tau_T)(T) subset mathcal D and the
   same bound there. All fixed derivatives have bounds
   C_(T,r)||g||_S on a smaller tube. T may be the whole compact set
   {|x-c|<=R, dist(x,K)>=rho}, for preassigned finite R and rho>0,
   or any larger compact required by a later consumer. There is no
   restriction to a boundary collar or to an exterior compact.

3. More precisely, put b=s+2, h=1/4, and

       Omega={xi:-h<Re xi<b+2, |Im xi|<h}.

   There is a jointly holomorphic separated-coordinate field
   mathcal H_g on Omega x Q_1, with

       sup_(Omega x Q_1)|mathcal H_g-mathcal H_0|
                                  <= C_sep ||g||_S,          (S2)

   whose real positive-xi restriction agrees with H_g(X(xi,omega))
   wherever 0<xi<b+2. It is given by the normally convergent full
   outgoing expansion

       mathcal H_g(xi,omega)
         =exp(ik d·c)exp(ika xi eta)
             +sum_(n>=0, |m|<=n) A_(g,n,m) r_(n,m)(xi;b)
                                                     Psi_(n,m)(omega).

   Psi_(n,m) is an orthonormal full-sphere eigenbasis of
   -Delta_S+(ka)^2(1-eta^2), simultaneously diagonalizing longitude
   rotations; r_(n,m) is its ACTUAL outgoing radial solution normalized
   at xi=b. The coefficients are obtained from the complete physical
   total-field inverse and its original p load. All fixed derivatives
   converge normally on smaller product charts, including through
   xi=0. No m=0 assumption is imposed on g or this field.

4. Fix any closed interior annulus

       P={c+y:y·d=0, r_-<=|y|<=r_+},  0<r_-<r_+<a.

   There are a common complex neighborhood mathcal F_P of a fixed
   real cylinder {y+t d:y in P, |t|<=delta_P}, with delta_P>0, and
   two holomorphic fields H_g^+,H_g^- on mathcal F_P. All choices are
   independent of g. On positive real heights H_g^+ agrees with H_g;
   on negative real heights H_g^- agrees with H_g. They give the
   two PHYSICAL one-sided traces of the continuation fixed by the
   actual exterior:

       H_g^+(y)=lim_(delta down to 0)H_g(y+delta d),
       H_g^-(y)=lim_(delta down to 0)H_g(y-delta d).           (S3)

   Each limit is uniform on P. After fixed shrinkage of the
   neighborhood, for either sign and every fixed derivative order r,

       ||H_g^sign-H_0^sign||_(C^r on the closed cylinder)
                                         <= C_(P,r)||g||_S,
       sup_(mathcal F_P)|H_g^sign-H_0^sign|
                                         <= C_P||g||_S.     (S4)

   In particular, the bound for the physical heights +delta and
   -delta has NO negative power of delta and is uniform for
   0<delta<=delta_P. Its difference from the corresponding face
   difference is bounded by C_(P,1) delta ||g||_S.
   The separate absolute height-to-trace errors are at most M_P delta,
   with M_P fixed before g.

   The two charts cover opposite sheets of the disk. This assertion
   does not identify H_g^+ and H_g^- across P or extend H_g as a
   single ambient field across a nonzero jump.

## Original-reference jump consequence, with its input paid internally

For each fixed parameter set above, there is a fixed annulus P_* as in
part 4 and j_*>0 for which

    |H_0^+(y)-H_0^-(y)|>=j_*  (y in P_*).                    (S5)

The proof of this reference statement is included, using the full odd
original-plane load and actual outgoing flux. It is the mechanism
identified in stage11r2b round26, GMf955d04191cbe097; that unverified
packet is not a predecessor. No estimate from it is assumed.

With C_* the value constant from (S4) on this fixed annulus, decrease
epsilon to epsilon_J<=min(epsilon,j_*/(8(C_*+1))). Then every such g
has face jump at least 3j_*/4. There is a fixed delta_J>0 such that

    |H_g(y+delta d)-H_g(y-delta d)|>=j_*/2
                 (y in P_*, 0<delta<=delta_J).               (S6)

Consequently no ambient H^1 function on a neighborhood of K agrees
with this continuation off K. Any H^1 filling on
P_* x (-delta,delta) with these physical end values has energy at least
|P_*| j_*^2/(8 delta). This concerns attempted fillings, not an
unproved assertion about edge-energy blowup of H_g.

All thresholds, domains and annuli are chosen before g and before any
arbitrary competitor. There is no uniformity as k,a,s degenerate.
This is a forward and face-stability theorem in a fixed strong analytic
topology. It does not assert stability for all C^1-small analytic walls,
arbitrary-incidence geometry, a new full-CB-fiber theorem, or the
project's general CB uniqueness target.
<!-- END COMPLETE_FORWARD_STATEMENT -->

<!-- BEGIN COMPLETE_CONSUMER_STATEMENT -->
# A positive-capacity-core consumer for every fixed axial oblate reference

Worker stage11r2b, continuation round27. execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED. No fact_submit is authorized or made.

This is one conditional full-fiber theorem. The only new external input
left to the independent forward task is the precise list F1–F5 in the
final statement below. No geometry or unknown-competitor estimate is
included in that list. The author has not identified another independent
gap; a later whole independent read and authorized native gate remain necessary.

The complete statements of the uniform inverse and actual reference jump
are included first. Their proofs are included in P.md, internally to this
one candidate. They are not cited as accepted GM predecessors.
All symbols, equation numbers, and pre-gate/scope wording inside each
marked module are local to that module. In the integration, the inverse
constant called M in Z is M_res; the angular majorant called M in O is
M_J. The actual H1 upper bound is C_B=M_res ||ell_p||. These three
constants are never identified.

Module Z is byte-exact. Module O differs from its original only by the
two punctuation corrections recorded in EDITORIAL.diff. Neither original
packet is changed. The historical no-perturbed-family clauses describe
each module's own scope; the final conditional consumer below is the
new combined claim. Exact ellipsoid uniqueness remains C142 credit.

<!-- BEGIN MODULE_Z_STATEMENT -->
# Uniform outgoing inverses near a zero-volume core, and an original-source consumer

Worker stage11r2b, continuation round25. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. One integrated author theorem and proof;
no fact_submit is authorized or made. This is not the general CB theorem.

## Fixed spaces, geometry, and physical normalization

Fix k>0 and radii 0<r<L. Write D_t={x in R^3:|x|<t},
S_L=partial D_L, and N_epsilon(K)={x:dist(x,K)<epsilon}.
Let K be a nonempty compact subset of D_r such that |K|=0 in
three-dimensional Lebesgue measure and G_K=R^3\K is connected.
No assumption on the Newtonian capacity or regularity of K is made.
The empty K case has no nonempty confined obstacles and is vacuous.

An admissible obstacle B is a nonempty bounded open set with complete
compact embedded one-sided C-infinity boundary and connected complete
exterior G_B=R^3\closure(B). Its material or boundary may have more
than one component. A legal CB obstacle additionally has path-connected
material and connected complete boundary. The inverse assertion below
holds on the larger admissible class.

All spaces are complex. Put

    H=H^1(D_L),
    ||v||_H^2=integral_D_L (|v|^2+|grad v|^2),
    V_B={v in H:v=0 almost everywhere on B},

where closure(B) is contained in D_r. The space V_B has the norm
inherited from H. It is exactly the isometric material-zero extension
of H^1(D_L\closure(B)) with zero trace on the ENTIRE inner wall;
the outer-sphere trace is free. V_B' denotes the continuous anti-dual,
with norm sup_{v in V_B, ||v||_H=1}|ell(v)|. Let gamma be the trace on S_L.

Let T_k:H^(1/2)(S_L)->H^(-1/2)(S_L) be the full exterior outgoing
Dirichlet-to-Neumann operator. With an orthonormal basis of spherical
harmonics e_lm in L^2(S_L), l>=0 and -l<=m<=l, its multipliers are

    t_l=k h_l^(1)'(kL)/h_l^(1)(kL),

where h_l^(1) is the spherical outgoing Hankel function. No degree,
multiplicity, resonance, or kernel is removed. The sphere normal is
the increasing radial direction. Pairings are linear in the first
entry and conjugate-linear in the second. Set

    a(u,v)=integral_D_L (grad u dot grad conjugate(v)-k^2 u conjugate(v))
           -<T_k gamma u,gamma v>,
    (A_B u)(v)=a(u,v),   u,v in V_B.

For the physical statements, fix one real unit direction d and retain
the coefficient-one plane p(x)=exp(ik d dot x). For each admissible B,
U_B=p+s_B is its actual sound-soft total field on ALL of G_B, with
zero whole-wall trace and outgoing scattered field s_B. Use complete
complex FF4 data:

    s_B(t theta)=exp(ikt) F_B(theta;d,k)/(4pi t)+O(t^-2).

Denote the material-zero extension of U_B by u_B, locally in H^1(R^3).
Define the single fixed ambient load

    ell_p(v)=<partial_r p-T_k gamma p,gamma v>,   v in H.

For an obstacle normal nu_B pointing out of the material into its
own fluid, the complete physical source is

    T_B=(Delta+k^2)u_B=(partial_nu_B U_B) dS_partial B.

Here H^(-1)(R^3) means the anti-dual of H^1(R^3), and distributions
use the same conjugate-test convention. This convention fixes the
positive sign of the displayed source.

## The uniform theorem

There are epsilon_0>0 and M<infinity, depending only on k,K,r,L,
with closure(N_epsilon_0(K)) contained in D_r, such that for EVERY
admissible B with closure(B) contained in N_epsilon_0(K),

    A_B:V_B -> V_B' is an isomorphism,
    ||A_B^(-1)||_{V_B' -> V_B} <= M.                         (U)

Equivalently, ||v||_H<=M ||a(v,.)||_{V_B'} for all v in V_B, and
every anti-dual load has a solution. The constants do not require B
to contain K, a two-sided Hausdorff limit, monotonicity, any prescribed
topology, uniform curvature/charts, or capacity tending to zero.
They are independent of d and of any reference obstacle or matching data.

The ACTUAL physical fields solve

    A_B u_B=ell_p|V_B,
    ||u_B||_{H^1(D_L)} <= M ||ell_p||_{H'}.                 (P)

Choose any fixed real chi in C_c^infinity(D_L) equal to one near
closure(N_epsilon_0(K)), and let C_chi be the norm of multiplication
by chi from H^1(R^3) to H^1(D_L). Then the entire original source obeys

    ||T_B||_{H^(-1)(R^3)}
       <= (1+k^2) C_chi M ||ell_p||_{H'}.                 (S)

This is an independent upper budget for each whole original-p source.
It is neither a smallness estimate nor a statement that the fields or
sources converge to one fixed capacitary-screen response. In particular,
no strong H^1 or strong H^(-1) convergence is claimed for arbitrary
confined sequences.

## Conditional known-reference consumer

Fix an actual legal CB reference A with K compactly contained in A
and closure(A) contained in D_L. Its field U_A and its data F_A use
exactly the same k,d,p and FF4 convention. Independently supply a
single-valued function H_A in H^1_loc(G_K) satisfying

    (Delta+k^2)H_A=0 on G_K,
    H_A=U_A on G_A.                                      (C1)

The equation is distributional; it makes H_A real analytic off K.
Assume, independently of unknown obstacles, that

    there is no h in H^1(D_L) with h=H_A a.e. on D_L\K.   (C2)

This is failure of ambient finite local energy through K, not failure
of square integrability of the incident plane at spatial infinity.

Then there is epsilon_A>0, chosen from the fixed data and supplied
reference information BEFORE B, such that every original legal CB B
with closure(B) contained in N_epsilon_A(K) satisfies

    F_B(.;d,k) != F_A(.;d,k).                             (C)

One may take epsilon_A<=epsilon_0 with
closure(N_epsilon_A(K)) contained in A. There is no B-dependent
response budget, chosen limiting screen, or matching-data assumption
in the forward estimate (U).

The following weaker, precisely specified continuation premise also
suffices in place of (C1)-(C2). There are a fixed open neighborhood
O of K with closure(O) contained in D_L, a connected open set
Omega contained in D_L\K with O\K contained in Omega, and a nonempty
open seed Q contained in Omega lying in a fixed outer collar outside
closure(A) and closure(N_epsilon_0(K)). A single-valued H_A in
H^1_loc(Omega) solves Helmholtz on ALL of Omega, agrees with U_A on Q,
and has no extension in H^1(O) agreeing on O\K. All these objects and
identities are supplied independently of B. No field is assumed on
unidentified or deleted fluid merely by naming a continuation domain.

## Credit and remaining application input

C043 phase032 already proves its complete positive-capacity,
zero-volume decreasing-family scattering limit, original shell mass,
binary mask, strong gradients, and both distinct nonzero H^(-1)
sources. Those results retain their original credit and scope. The
present proposed extension is the uniform inverse under one-sided
confinement with no limiting-space identification, and its consumer (C).

C142 Lemma 5.1 supplies an actual original-p continuation off the
ellipsoid's focal disk; the inspected original source does not supply
(C2). Exact ellipsoid uniqueness is already a separate historical
result. No new unconditional ellipsoid-perturbation family or general
CB uniqueness is asserted here. The prolate focal segment remains a
consistency check already covered by the earlier small-capacity consumer.
<!-- END MODULE_Z_STATEMENT -->

<!-- BEGIN MODULE_O_STATEMENT -->
# Actual axial oblate fields have a nonzero focal-disk value jump

Worker stage11r2b, continuation round26. execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED. This is one complete author theorem, with no
fact_submit and no new accepted fact. The exact C142 continuation and its
fixed-obstacle estimates are reused at their original reviewed scope.

## Fixed physical field and coordinates

Fix the original \(k>0\), \(d\in\mathbb S^2\), and the coefficient-one
incident field \(p(x)=e^{ikd\cdot x}\) before choosing a reference.
For arbitrary \(c\in\mathbb R^3\), focal radius \(a>0\), and shape
parameter \(s>0\), put \(y=x-c\), \(y_\parallel=y\cdot d\), and

\[
 A=\left\{x:
 \frac{|y-y_\parallel d|^2}{a^2(1+s^2)}
 +\frac{y_\parallel^2}{a^2s^2}<1\right\},\qquad
 K=\{c+y:y\cdot d=0,\ |y|\le a\}.                     \tag{1}
\]

Thus \(A\) is any genuine oblate spheroid whose symmetry axis is
parallel to \(d\). Write \(K^\circ=\{c+y:y\cdot d=0,\ |y|<a\}\)
for the relative interior of its focal disk. Let \(U_A=p+s_A\) be its actual sound-soft total
field, with outgoing scattered field \(s_A\), and let \(H_A\) be its
C142 single-valued real analytic Helmholtz continuation to
\(\mathbb R^3\setminus K\). C142 identifies this continuation with
the actual original-plane field on the complete exterior of \(A\).

Choose any orthonormal \(e_1,e_2,d\), and write \(q=ka\), \(t=qs>0\).
The real oblate coordinates, with ordinary sphere charts at the axes,
are

\[
 X(\xi,\eta,\phi)=c+a\left[
 \sqrt{1+\xi^2}\sqrt{1-\eta^2}
 (e_1\cos\phi+e_2\sin\phi)+\xi\eta d\right],
 \quad \xi>0,\quad -1\le\eta\le1.                       \tag{2}
\]

The reference wall is \(\xi=s\). Define the complete real orthonormal
basis \(S_n\), \(n=0,1,\ldots\), in \(L^2((-1,1),d\eta)\) by the
smooth axisymmetric realization of

\[
 -((1-\eta^2)S_n')'+q^2(1-\eta^2)S_n=\Lambda_n S_n,
 \quad \int_{-1}^1 S_nS_m=\delta_{nm},                  \tag{3}
\]

with eigenvalues in increasing order. The sign of each \(S_n\) is
arbitrary; every expression below is invariant under that sign choice.
Let \(O_n\) be the outgoing solution of

\[
 ((1+\xi^2)O_n')'+[q^2(1+\xi^2)-\Lambda_n]O_n=0,
 \quad O_n(\xi)=\frac{e^{iq\xi}}{\xi}(1+O(\xi^{-1}))
 \quad(\xi\longrightarrow+\infty),                    \tag{4}
\]

where the asymptotic also includes
\(O_n'=e^{iq\xi}(iq/\xi+O(\xi^{-2}))\). These big-O constants
may depend on the fixed mode; no uniform mode estimate is asserted by
this asymptotic definition. Set

\[
 b_n=\int_{-1}^1 e^{it\eta}S_n(\eta)\,d\eta,
 \qquad r_n(\xi)=O_n(\xi)/O_n(s).                      \tag{5}
\]

## Complete face formula and quantitative certificate

The eigenfunctions have exact parity
\(S_n(-\eta)=(-1)^nS_n(\eta)\). Each \(O_n\) continues analytically
through \(\xi=0\) as a solution of the regular equation (4), and

\[
 (1+\xi^2)\operatorname{Im}(\overline{O_n}O_n')=q
 \quad(\xi\ge0).                                      \tag{6}
\]

In particular \(O_n(0)\), \(O_n'(0)\), and \(O_n(s)\) are all nonzero.
The complete actual field is

\[
 H_A(X(\xi,\eta,\phi))
 =e^{ikd\cdot c}\left[e^{iq\xi\eta}
              -\sum_{n=0}^{\infty} b_nr_n(\xi)S_n(\eta)\right].
                                                               \tag{7}
\]

The sum in (7) and every fixed derivative converge normally on a
complex neighborhood of \([0,s]\) in the \(\xi\)-plane times every
compact subset of the complex \(\eta\)-plane. This is convergence in
the separated coordinates; it does not assert an ambient continuation
through the physical focal rim.

For a disk point
\(y_\eta=c+a\sqrt{1-\eta^2}(e_1\cos\phi+e_2\sin\phi)\),
\(0<\eta<1\), the two one-sided physical traces from the \(+d\) and
\(-d\) sides exist and their difference is

\[
 J(\eta):=H_A^+(y_\eta)-H_A^-(y_\eta)
  =-2e^{ikd\cdot c}\sum_{n\ \mathrm{odd}}
                  b_n r_n(0)S_n(\eta).                \tag{8}
\]

This formula extends to an entire odd function of \(\eta\), and

\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =B(t):=1-\frac{\sin(2t)}{2t}>0,
 \qquad
 \int_{-1}^1|J|^2
 =4\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2>0.              \tag{9}
\]

These identities retain all modes. Individual coefficients may vanish.
No prescribed first mode, generic-frequency assumption, or finite-mode
approximation is used.

Here is a fixed-data lower bound. The proof gives finite constants
\(C_I,B_I,C_R,H_R,C_S\ge1\), depending only on \(q,s\), such that

\[
 |b_n|\le C_I B_I^n/n!,\quad
 |r_n(0)|\le C_R(n+1)H_R^n,\quad
 \sup_{|\eta|\le2}|S_n(\eta)|\le C_S(n+1)6^n.          \tag{10}
\]

Choose an integer \(N\ge1\) satisfying

\[
 C_I^2e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}
 \le B(t)/2.                                          \tag{11}
\]

Such an \(N\) exists. Define the strictly positive finite-mode flux
bound and the resulting whole-jump mass bound by

\[
 \beta_N=\min_{\substack{1\le n\le N\\n\ \mathrm{odd}}}
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2},\qquad
 L_* =\beta_N B(t)>0.                                 \tag{12}
\]

Then \(\int_0^1|J|^2\ge L_*\). For an explicit analytic majorant put

\[
 T=6B_IH_R,\qquad
 M=\max\{1,2C_IC_RC_S(T^2+3T+1)e^T\},
 \quad \epsilon=\min\{1/4,L_*/(8M^2)\},
 \quad \gamma=\sqrt{L_*/2},\qquad
 h=\min\{\epsilon/2,\gamma/(2M)\}.                    \tag{13}
\]

There is \(\eta_0\in[\epsilon,1-\epsilon]\) such that
\(|J(\eta)|\ge j_*:=\gamma/2>0\) on
\([\eta_0-h,\eta_0+h]\). Consequently the open annulus

\[
 P=\{y_\eta:\eta_0-h<\eta<\eta_0+h,\ 0\le\phi<2\pi\}
 \Subset K^\circ                                      \tag{14}
\]

satisfies

\[
 |P|=4\pi a^2\eta_0h>0,\qquad
 \int_P|H_A^+-H_A^-|^2dS\ge |P|j_*^2.                 \tag{15}
\]

Here \(P\Subset K^\circ\) uses the topology of the disk plane.
The annulus stays away from the focal rim and the center.

Two concrete quantitative consequences are included. First, any pair
of continuous traces \(h_+,h_-\) on \(\overline P\) satisfying
\(\|h_\pm-H_A^\pm\|_\infty\le j_*/4\) has jump at least
\(j_*/2\) everywhere on \(P\). This is a conditional trace stability
statement, not the production of traces for perturbed obstacles.
Second, for all sufficiently small \(\delta>0\), any
\(v\in H^1(P\times(-\delta,\delta))\) with top and bottom traces
\(H_A(y+\delta d)\) and \(H_A(y-\delta d)\) obeys

\[
 \int_{P\times(-\delta,\delta)}|\partial_d v|^2
 \ge \frac{|P|j_*^2}{8\delta}.                        \tag{16}
\]

The product in (16) is the physical normal cylinder. This is a bound
on an attempted filling across the disk, not an assertion of a
nonintegrable edge energy of \(H_A\) on its deleted-disk domain.

## Main nonextension conclusion and exact scope

For every parameter choice in (1), \(H_A\) has no ambient \(H^1\)
extension across \(K\): if \(V\subset\mathbb R^3\) is any bounded
open neighborhood of \(K\), there is no
\(v\in H^1(V;\mathbb C)\) that equals \(H_A\) almost everywhere
on \(V\setminus K\). In particular there is no ambient
\(H^1_{\rm loc}(\mathbb R^3)\) extension of this continuation.

There are no exceptional allowed \(k,a,s,c\). The excluded limits
\(k=0\), \(a=0\), or \(s=0\) are not covered by a uniform positive
constant. No conclusion about arbitrary incidence or a perturbed
oblate family is asserted. Exact oblate uniqueness remains C142's
historical theorem. The new author claim is the independently needed
actual-field jump and ambient nonextension certificate, with (15)–(16).
<!-- END MODULE_O_STATEMENT -->

# Final integrated statement: the complete conditional consumer

Fix k>0 and d in the real unit sphere before all geometry, and retain
p(x)=exp(ik d·x) with coefficient exactly one. A legal CB obstacle is a
nonempty bounded path-connected open material in R3, with a complete
compact connected one-sided embedded smooth boundary and connected own
exterior. Smooth means C-infinity. For any such C, let U_C=p+s_C be its
actual sound-soft total field on all G_C=R3\closure(C), with outgoing
s_C. The complete complex FF4 convention is

    s_C(r theta)=exp(ikr) F_C(theta;d,k)/(4pi r)+O(r^-2).

Let u_C denote its material-zero extension, in H1_loc(R3).
All H1 norms below include the function and its three weak first
derivatives on the entire indicated ball.

Fix arbitrary c in R3, a>0 and s>0. Put eta=d·omega and
omega_perp=omega-eta d. Define

    X(xi,omega)=c+a[sqrt(1+xi²) omega_perp+xi eta d], xi>0,
    K={c+y: y·d=0, |y|<=a},
    A0=K union {X(xi,omega):0<xi<s, omega in S²}.

The square root is positive on the real axis. Off K, xi(x)>0 and
omega(x) are the unique real inverse coordinates. Extend xi by zero on
K. For b>0 set

    N_b=K union {0<xi<b},       K_b=closure(N_b).

Thus N_b is the open oblate ellipsoid with transverse semiaxis
a sqrt(1+b²) and axial semiaxis ab. The notation K_b always means the
whole closed ellipsoid, not only its wall or a neighborhood chosen later.

For S>0 define the complex quadric and its bounded angular neighborhood by

    Q={omega in C3:omega·omega=1},
    Q_S={omega in Q:|Im omega|<S},       ||g||_S=sup_Q_S |g|.

The dot is bilinear; the norm is Hermitian. Closure is in Q.
Let g be holomorphic on a neighborhood of closure(Q_S), real on S².
The complete known material is

    D_g=K union {x outside K:0<xi(x)<s+g(omega(x))}.       (C.1)

All constants in what follows are chosen before g and before a competitor.

First fix the radial upper level and two physical ball radii

    ell=s+2+1/a,
    r=|c|+a sqrt(1+ell²)+2,       L=r+3.

Use the complete internal module Z on the disk K and the balls B_r(0),
B_L(0). Choose its epsilon_0>0, M_res<infinity and fixed original-plane
load ell_p, and put

    C_B=M_res ||ell_p||_(H1(B_L)').

The uniform estimate concerns every individually smooth admissible B
with closure(B) contained in N_epsilon_0(K). It requires neither
containment of K nor any convergence, capacity or topology hypothesis.

Next use complete internal module O for A0. Choose its physical open
annulus P compactly contained in the relative interior of K, and j_*>0,
so the actual reference face jump has modulus at least j_* on closure(P).
Let H0 be the exact C142 actual continuation of U_A0 off K.
Choose one positive delta, and then one positive b_c, satisfying

    0<delta<min(1, |P|j_*²/[16(1+C_B²)]),
    sup_(y in closure(P)) |H0(y±delta d)-H0^±(y)| <= j_*/8,
    0<b_c<min(1,s/4,epsilon_0/(4a),delta/(4a)).          (C.2)

Both signs in the reference estimate are required. Such choices exist
by O's actual physical face charts. In particular
|P|j_*²/(8delta)>C_B². No later perturbation is used in choosing delta.

Now fix the compact real shell, observation sheets and exterior seed

    Acal=X([b_c/4,ell]×S²),
    Sigma_±={y±delta d:y in closure(P)},
    Q_ext=X((s+1,s+3/2)×S²).                            (C.3)

Write T_tau(Acal)={z in C3:dist(z,Acal)<tau}, with complex Euclidean
distance to this real compact set. The proof constructs tau_geom>0
from the fixed geometry, such that H0 has one holomorphic Helmholtz
realization on T_(2tau_geom)(Acal), with nonsingular reference inverse
coordinates there. Both sheets lie in the interior of Acal. The set

    Omega_c=X((b_c,ell)×S²)                             (C.4)

is a single connected real open region, disjoint from K_b_c, containing
neighborhoods of both sheets and Q_ext. Explicit paths are proved below.

Here is the entire independent ACTUAL forward/continuation interface.

**F1 — fixed parameters and all shapes.** After (C.2)–(C.3), supply finite
S>0, a fixed 0<tau<=tau_geom, a positive epsilon_F, and a finite
nondecreasing function m:[0,epsilon_F)->[0,infinity), with m(0)=0 and
m(e)->0 as e decreases to zero. These objects may depend on k,d,c,a,s,
the fixed delta/core/shell, S and tau as appropriate, but never on g or
any competitor. The remaining conditions hold for EVERY g in the stated
strong Q_S class with e=||g||_S<min(epsilon_F,s/4,1/4).

**F2 — one whole continuation.** Supply a single-valued holomorphic
function H_g on ALL T_tau(Acal), not a collection of unrelated germs.

**F3 — actual homogeneous equation.** On that whole complex domain,

    (partial_z1²+partial_z2²+partial_z3²+k²)H_g=0.

**F4 — physical identification on the fixed seed.** For every real
x in Q_ext, H_g(x)=U_(D_g)(x), for the complete body (C.1), the original
coefficient-one p, and its actual outgoing solution. The seed lies in
the true exterior by the size condition in F1.

**F5 — quantitative whole-tube control.**

    sup_(T_tau(Acal)) |H_g-H0| <= m(e).                 (C.5)

This is a field estimate at a fixed positive distance from K.
No value, trace, energy or uniform limit of H_g at xi=0 is requested.
A bound C_F e with a fixed finite C_F depending on the frozen
core/height/tube is a sufficient instance. All active angular orders of
the actual perturbed response are included. F1–F5 contain no unknown B,
matched-data assumption, competitor wall, norm or confinement premise.

**Conditional full-fiber theorem.** For every fixed k,d,c,a,s and every
interface F1–F5 with the preceding order of choices, there exists
epsilon>0, depending only on these fixed data and the supplied interface,
such that every allowed g with ||g||_S<epsilon defines a legal CB body
D_g and has

    {B: B is any original legal CB obstacle and
         F_B(theta;d,k)=F_(D_g)(theta;d,k) for every theta in S²}
                              ={D_g}.                 (C.6)

There is no extra assumption on B's topology, smooth-chart constants,
size, location, analyticity, closeness, response, capacity, spectrum,
focal containment or radial shape.

The only native fact invoked is f0504a2b98a31670, parts 2 and 4.
Its C142 C0–C4 inputs and the entire global ambient C1-map hypotheses
are paid in P.md before applying it. Its conclusion retains the
complete known-side filled region, including hidden common fluid.
The new argument then forces any distinct competitor into K_b_c and
contradicts its ACTUAL H1 budget by the fixed-height slice energy.

The two original modules remain unverified internal proofs in this
candidate. No new accepted fact or unconditional perturbed-oblate
theorem is claimed. Supplying F1–F5, a whole independent read, and an
authorized whole gate are separate future actions. No general CB
uniqueness, nonaxial known reference or all-C1-small analytic class is
asserted.
<!-- END COMPLETE_CONSUMER_STATEMENT -->

<!-- BEGIN FINAL_UNCONDITIONAL_THEOREM -->
# Final theorem: unconditional strong-analytic oblate full-fiber uniqueness

Fix any k>0 and d in the real unit sphere S² before choosing obstacles.
The only incident field is p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB obstacle is a nonempty bounded path-connected open set
D in R³ whose entire boundary is compact, connected, embedded,
one-sided and C-infinity, and whose complete own exterior
G_D=R³\closure(D) is connected. Handles are allowed in this class.
Let U_D=p+s_D be its actual sound-soft total field on all G_D:
(Delta+k²)U_D=0, U_D=0 on the entire boundary, and s_D is outgoing.
The complete complex far field is normalized by

    s_D(r theta)=exp(ikr) F_D(theta;d,k)/(4pi r)+O(r^-2).

For every fixed c in R³ and a,s>0, define the oblate coordinates and disk

    eta=d·omega,        omega_perp=omega-eta d,
    X(xi,omega)=c+a[sqrt(1+xi²) omega_perp+xi eta d],
    K={c+y:y·d=0, |y|<=a}.

For real xi>0 and omega in S², X is the real analytic coordinate
diffeomorphism onto R³\K. Write xi(x),omega(x) for its inverse and
extend xi by zero on K. The reference material is

    A0=K union {x outside K:0<xi(x)<s}.

Its semiaxes are a sqrt(1+s²), a sqrt(1+s²), as; its short symmetry
axis is parallel to the already fixed d. For a finite S>0 put

    Q={omega in C³:omega·omega=1},
    Q_S={omega in Q:|Im omega|<S},
    ||g||_S=sup_(omega in Q_S)|g(omega)|.

The dot in Q is bilinear, complex norms are Hermitian, and closure
of Q_S is taken in Q. There exist a finite S>0 and epsilon>0,
depending only on the fixed k,d,c,a,s and chosen before g and B,
such that the following holds for EVERY g holomorphic on a neighborhood
of closure(Q_S), real on S², with ||g||_S<epsilon.

The whole material

    D_g=K union {x outside K:0<xi(x)<s+g(omega(x))}

is a legal CB obstacle, with entire boundary
{X(s+g(omega),omega):omega in S²}. It is the image of A0 under a
global smooth ambient diffeomorphism equal to the identity near K
and outside a fixed compact set. Its complete far-field fiber among
ALL original legal CB obstacles is exactly

    {B: B is legal CB and F_B(theta;d,k)=F_D_g(theta;d,k)
                          for every theta in S²}={D_g}.

No analyticity, closeness, response bound, capacity, spectrum, size,
location, topology beyond the original CB conditions, focal containment
or radial representation is imposed on B. All angular modes and full
complex FF4 data are retained. The reference/source budget, observation
annulus, positive height, thinner confocal core, physical continuation
domain and sufficiently small common tube are fixed before g and B.
The finite angular width S may be chosen from the reference alone;
epsilon is decreased only after all consumer constants are fixed.

This is a neighborhood in the specified strong analytic norm around
each fixed axial oblate reference. No arbitrary prescribed angular
or physical tube width, uniformity in degenerating parameters, all
C1-small analytic class, nonaxial reference, or general CB uniqueness
is asserted. The original exact-ellipsoid and prior sphere/prolate
results retain their established scopes and credit. The displayed
unconditional theorem is AUTHOR_UNVERIFIED until a permitted whole gate.
<!-- END FINAL_UNCONDITIONAL_THEOREM -->
. Proof:
# Complete proof of the strong-analytic oblate full-fiber theorem

execution_backend: PHAROS. Worker stage11a, continuation round27.
AUTHOR_UNVERIFIED. No fact_submit is authorized or made.

This manuscript contains the entire forward proof F and the entire
consumer proof C, including all of its uniform inverse/source module Z,
actual reference-jump module O, and all-competitor localization. They
are internal arguments of this one proof, not external unverified
predecessors. The final integration supplies every independent F1–F5
input of C and proves the final theorem in S.md.

The historical carrying source blocks are included first to keep their
definitions and proofs before their uses. They retain their exact
original bytes, symbols, equation numbering, and old scope. Their old
control instructions and statuses are archival text, not instructions
for this round. Only their mathematical content at the explicitly
identified scope is used. SOURCE_SCOPE.md records the original actual
review identities separately from this new unverified result.

All notation inside a marked block is local to that block. In particular
the symbol u_D means scattered field in F and material-zero total-field
extension in C. The final integration calls the former s_D and the
latter u_D. F's E and C's A0 are the same whole reference obstacle.
The two copies of the reference jump proof use different orthonormal
angular normalizations; their fields are identified physically, not by
equating individual modal coefficients. No duplicate proof is deleted
or coefficient normalization altered. The integration uses C's annulus
and C's j_* consistently. F supplies the actual global continuation.

Only native fact f0504a2b98a31670 parts 2/4 is invoked as a conclusion
in the new argument. The reference's exact C0–C4 and the global ambient
C1 entry are established within C before that invocation. Fact
536348d713ad1b11 is acknowledged in F as prior prolate method; F
reconstructs every estimate needed here. Its prolate theorem is not
an additional premise of the oblate conclusion. All historical credit
and all source/review identities are preserved in the accompanying
source copies. CHANGE_REUSE_MAP.md and BYTE_BINDINGS.json give exact
source ranges and destination line/byte offsets.


<!-- BEGIN NATIVE_F0504_EXACT_STATEMENT -->
# One reference, its actual response neighborhoods, and full FF4 fibers

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is one complete conditional theorem proposed
for a later whole review. The internal n19 response/continuity and b8
C142 arguments are fully reproduced and are not native predecessors.
The direct accepted inputs, at the scopes specified in the proof, are
4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, and
788781237016f43a. No fact_submit is authorized in this round.

## Fixed physical definitions

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacle.
Keep the incident field \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. For \(r>0,c\in\mathbb R^3\), write
\(B_r(c)=\{x:|x-c|<r\}\), \(B_r=B_r(0)\),
\(C\triangle A=(C\setminus A)\cup(A\setminus C)\), and \(|H|\) for
three-dimensional Lebesgue measure. The notation \(K_*\Subset V\)
means that \(K_*\) is a compact subset of the open set \(V\).

An admissible obstacle \(C\) is a nonempty bounded open subset of
\(\mathbb R^3\) with complete compact embedded one-sided
\(C^\infty\) boundary and connected complete exterior
\(G_C=\mathbb R^3\setminus\overline C\). One-sided means that the
material and exterior occupy opposite sides of a smooth graph in
each wall chart. A legal CB obstacle is admissible and additionally
has path-connected material and connected complete boundary.
No genus restriction is imposed.

For every admissible \(C\), \(U_C=p+s_C\) denotes the actual
sound-soft total field on all of \(G_C\):
\[
 (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,\qquad
 (\partial_r-ik)s_C(r\omega)=o(r^{-1})
\]
uniformly for \(\omega\in\mathbb S^2\). The fields are locally \(H^1\)
up to their own smooth walls. The complete complex FF4 data use
\[
 s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
\]
Let \(u_C\in H^1_{\rm loc}(\mathbb R^3;\mathbb C)\) be extension of
\(U_C\) by zero in the material \(C\). This extension is not asserted
to solve the homogeneous equation through the wall. Every \(H^1(B_L)\)
norm below includes the whole function and all three weak first
derivatives on the entire ball, including both materials.
For bounded open \(O\), \(H^1_0(O)\) is the \(H^1\)-closure of
\(C_c^\infty(O)\).

For legal \(D\), define
\[
 \mathcal F_{k,d}(D)=
 \{B:\ B\text{ is any legal CB obstacle and }
       F_B(\omega;d,k)=F_D(\omega;d,k)\ \forall\omega\in\mathbb S^2\}.
\]
For such a matched pair, \(E(D,B)\) is the unbounded component of
\(G_D\cap G_B\), and
\[
 O_D=G_D\setminus\overline{E(D,B)}.
\]
This is the complete known-side filled open region, including every
hidden common-fluid component. No initial enclosing ball, response
norm, distance, size, curvature, topology, or nesting constraint is
imposed on a fiber member \(B\).

Fix a smooth admissible reference \(A_0\), an enclosing radius \(R>0\)
with \(\overline{A_0}\subset B_R\), and write
\[
 G_0=G_{A_0},\quad U_0=U_{A_0},\quad u_0=u_{A_0},\quad
 Z_0=\{x\in G_0:U_0(x)=0\},\quad \mathcal O_0=G_0\setminus Z_0.
\]
The following condition is imposed only in the theorem parts that
explicitly name it:
\[
 \text{every complete connected component of }\mathcal O_0
       \text{ is unbounded}.                              \tag{W}
\]
It is independent of admissibility and is not inferred merely from
connectedness of \(G_0\). No simplicity or regular-gradient condition
on \(Z_0\) is imposed. In particular part 0 below assumes neither
(W) nor any other condition on the reference nonzero set.

For \(R<S<L\), let \(\mathfrak D_S\) be the smooth ambient
diffeomorphisms \(\Phi:\mathbb R^3\to\mathbb R^3\) equal to the
identity outside \(B_S\), and set
\[
 t(\Phi)=\sup_{\mathbb R^3}|\Phi(x)-x|
          +\sup_{\mathbb R^3}\|D\Phi(x)-I\|_{\rm op}.
\]
Only this \(C^1\) size will be bounded. Each map is smooth to keep
its image in the original smooth class; there is no uniform bound
on any derivative of order at least two.

For compact \(K_*\subset\mathbb R^3\), fix
\[
 \operatorname{cap}_N(K_*)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K_*}}
       \int_{\mathbb R^3}|\nabla\eta|^2 .
\]
For bounded smooth \(C\), \(\lambda_2(C)\) is the second real
Dirichlet eigenvalue on \(H^1_0(C;\mathbb R)\), counted with
multiplicity.

A smooth embedded wall has a real analytic hypersurface germ at
\(x_0\) if some ambient neighborhood \(V\) admits a real analytic
real-valued \(f\) with \(df(x_0)\ne0\) and
\(\partial D\cap V=\{x\in V:f(x)=0\}\), after shrinking \(V\).
The additional known-wall condition is
\[
 \exists x_0\in\partial D:\quad
 \partial D\text{ has no real analytic embedded hypersurface germ
 at }x_0.                                                \tag{NA}
\]
It is a condition on the actual known \(D\), not on a
parametrization, \(A_0\), or the unknown \(B\). It does not require
the chosen point to be a regular zero of a physical field.

## Exact optional C142 reference input

For this input \(K=A_0\) is required to be legal CB. The following
entire C0–C4 block is unchanged from the original reviewed
TRANSFERABLE_CRITERION.md §1, fixed commit
f4788f132341cad3e94de5e98ab789add29b72bb, SHA-256
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7,
paper_id local-C142, theorem_id T_reference_criterion.

All notation inside this block is local to it and the reproduced
b8 proof. In particular its holomorphic \(W\) is not condition (W),
its holomorphic phase \(\Phi\) is not an ambient diffeomorphism,
its \(B\) is a growth constant rather than a competitor, and its
\(S,A,Z\) are not a support radius, reference material, or physical
zero set. Its section references mean the original criterion,
preserved in sources/C142/TRANSFERABLE_CRITERION.md.

<!-- BEGIN VERBATIM C142 C0-C4 -->
Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.
<!-- END VERBATIM C142 C0-C4 -->

The external analytic statements used with this input are precisely
the following reviewed C142 §2 statements. If \(\mathcal C\) is a
closed connected pure one-dimensional complex analytic subset of
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)
coordinate is bounded over every bounded \(\mu\)-disk, and
\[
 |\operatorname{Im}(q_*(\mu-1)z)|\le L_*(1+|\mu|),\qquad
 q_*>0,\quad r_*\ge4,\quad L_*\ge q_*r_*,
\]
then a point of \(\mathcal C\) with real \(z>1\) forces \(z\)
to be constant on \(\mathcal C\). No proper projection, finite
global sheet count, radial graph, removable cut endpoint, or trace
on the cut is assumed. The accompanying local analytic-set statement
is that a proper common holomorphic zero set in a complex surface
has a closed pure curve part, finitely many local parametrized
branches, and closed analytic connected curve components.
These are two-complex-dimensional surface statements.

The complete source identifiers and their actual same-line
specialization are stated in PROOF Part C §1. The carrying source
identities are C140_PROOF.md Lemmas 5.1–5.2 at commit
c7189317c2cfe897a3077d80c41489dd2d02114f and C139_PROOF.md §2.2
at commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
The reviewed historical input is retained explicitly; it is not a
native acceptance of the new C142 weak-reference bridge.
C0–C4 are not certified here for any new geometry.

For the C142 conclusion below, let
\(Z_K=\{x\in G_K:U_K(x)=0\}\), \(O_K=G_K\setminus Z_K\).
A complete-component fragment means a union \(M\) of complete
connected components of \(O_K\) and a function
\(w\in H^1(\mathbb R^3;\mathbb C)\) of compact essential support,
vanishing almost everywhere in \(K\), with
\[
 w=\mathbf1_MU_K,\qquad
 \nabla w=\mathbf1_M\nabla U_K
       \quad\text{almost everywhere on the entire }G_K.    \tag{CF}
\]
Here \(\mathcal H^2\) below denotes two-dimensional Hausdorff measure.

## Exact optional sphere input

Fix \(a>0\), \(c\in\mathbb R^3\), and
\(\overline{B_a(c)}\subset B_R\). Put \(A=ka\),
\(t(x)=k|x-c|\), and \(\mu(x)=(x-c)\cdot d/|x-c|\).
Let \(j_\ell,y_\ell\) be spherical Bessel functions,
\(h_\ell^{(1)}=j_\ell+i y_\ell\), and \(P_\ell\) the Legendre
polynomial with \(P_\ell(1)=1\). Define the full series
\[
 W_A(t,\mu)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
 \left[j_\ell(t)-
       \frac{j_\ell(A)}{h_\ell^{(1)}(A)}h_\ell^{(1)}(t)\right]
 P_\ell(\mu).
\]

**P1.** For every \(A>0\), this has the C139 holomorphic realization
on \(\mathbb C^*\times\mathbb C\), where
\(\mathbb C^*=\mathbb C\setminus\{0\}\). The full series and every
finite derivative converge on compact punctured real sets.
\(\widetilde U_0(x)=e^{ikd\cdot c}W_A(t(x),\mu(x))\) is real
analytic on \(\mathbb R^3\setminus\{c\}\), solves Helmholtz there,
is invariant under rotations about \(c+\mathbb R d\), and agrees
with the actual ball field on \(G_0\). It is
\(p+O(|x-c|^{-1})\) uniformly in real directions at infinity.
The full reflected holomorphic function is
\(W_A^\sharp(t,\mu)=\overline{W_A(\overline t,\overline\mu)}\).

**P2.** For every \(A>0\), any nonconstant holomorphic disk germ
\(\gamma:(\Delta,0)\to\mathbb C^*\times\mathbb C\) with
\[
 W_A\circ\gamma=W_A^\sharp\circ\gamma=0,\qquad
 t(\gamma(0))=b\in(0,\infty)
\]
satisfies \(b=A\). The disk \(\Delta\) is a neighborhood of zero
in \(\mathbb C\); ramified germs are allowed. There is no upper
bound on \(b\), center-location hypothesis, or competitor-wall
hypothesis.


These are the same complete P1/P2 hypotheses of accepted
788781237016f43a, part 3, from the C139 source at commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df. The sphere application
consumes that accepted conclusion directly. It does not construct a
new series or derive P1/P2 from arbitrary admissibility.

## The integrated conditional theorem

**0. Pure forward geometric continuity, with no (W) hypothesis.**
For every fixed admissible \(A_0,k,d\) and every fixed
\(0<R<S<L<\infty\) with \(\overline{A_0}\subset B_R\), for every
\(\eta_H,\eta_V>0\) there exists
\[
 \delta=\delta(A_0,k,d,R,S,L,\eta_H,\eta_V)>0
\]
such that every \(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta\)
has \(D=\Phi(A_0)\) admissible, \(\overline D\subset B_R\), and
\[
 \|u_D-u_0\|_{H^1(B_L)}<\eta_H,\qquad
 |D\triangle A_0|<\eta_V.                                 \tag{F0}
\]
The two fields are the actual same-\(p\), material-zero extensions.
This part assumes no matching obstacle, no wall nonanalyticity,
no capacity condition, and no reference nonzero-set hypothesis.
It asserts qualitative Eulerian \(H^1\) continuity, without an
Eulerian linear rate or composition-operator norm convergence.
If \(A_0\) is legal CB then every such image is legal CB and has
the reference's ambient diffeomorphism type.

**1. Response and material-volume criterion under independent (W).**
For every fixed admissible \(A_0,k,d,R\) satisfying (W), and every
fixed \(L>R\), there exist
\(\varepsilon_H,\varepsilon_V>0\), depending only on
\(A_0,k,d,R,L\), such that every legal CB \(D\) with
\[
 \overline D\subset B_R,\qquad
 \|u_D-u_0\|_{H^1(B_L)}<\varepsilon_H,\qquad
 |D\triangle A_0|<\varepsilon_V                            \tag{R1}
\]
satisfies, for every \(B\in\mathcal F_{k,d}(D)\),
\[
 O_D=\varnothing,\qquad
 B\ne D\ \Longrightarrow\ \overline B\Subset D.             \tag{R2}
\]
The prescribed input ball \(B_L\) need not initially enclose the
competitor or the eventual confinement ball. The thresholds are
chosen before \(D\) and \(B\). The full hidden fluid is included
before the emptiness assertion.

**2. Two separate neighborhood realizations.**
If \(A_0\) is legal CB and satisfies (W), then for every
\(R<S<L\) as above there exists
\(\delta_*=\delta_*(A_0,k,d,R,S,L)>0\) such that all
\(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta_*\) have legal
\(D=\Phi(A_0)\) satisfying (R1), hence (R2) for every matching
legal \(B\). This follows by part 0 with the two tolerances from
part 1. The known \(D\) retains the reference topology; \(B\) has
no corresponding topological restriction.

Separately, for every admissible \(A_0,k,d,R\) satisfying (W),
part 1 (T1) of accepted 788781237016f43a supplies
\(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every legal
\(D\) with
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                  <\varepsilon_{\rm out}                  \tag{C2}
\]
satisfies (R2) for every \(B\in\mathcal F_{k,d}(D)\).
The capacity is that of the closed symmetric difference. This
alternative imposes no ambient-map representation of \(D\).
No assertion that ordinary \(C^1\) smallness implies (C2) is made,
and (C2) is not a premise of the forward or response proof.

**3. The inherited NA-point exit at the same thresholds.**
In any of the response neighborhood (R1), its \(C^1\) realization,
or the separate capacity neighborhood (C2), every actual known \(D\)
satisfying (NA) has
\[
                 \mathcal F_{k,d}(D)=\{D\}.               \tag{U3}
\]
No threshold is further decreased for this condition and no
\(\lambda_2\) or unknown-inner response bound is required.
Indeed the first assertion of conclusion 1 of accepted
9777c4cd61c4e2fd applies to the original strict pair with
inner \(B\), outer \(D\), and makes the entire outer wall analytic,
including critical zeros. Without (NA), the conclusions of
parts 1–2 leave the possibility of a strict smaller \(B\);
they do not claim such a competitor exists.

**4. Complete C142 reference-input application.**
For every fixed legal CB reference \(K\) satisfying exactly all
C0–C4 and the declared reviewed analytic input, its actual
\(Z_K\) has a countable cover by \(C^1\) images of compact real
intervals, \(\mathcal H^2(Z_K)=0\), and \(O_K\) is polygonally
path connected and contains the exterior of a sufficiently large
ball. Every fragment (CF) is zero. In particular \(K\) satisfies
(W).

Consequently, for every enclosing \(R\), every \(L>R\), and every
\(S\in(R,L)\), parts 1–3 apply with \(A_0=K\). There are fixed
positive \(\varepsilon_H,\varepsilon_V,\delta_*\), and the separate
accepted \(\varepsilon_{\rm out}\), with their displayed
dependencies, giving (R2) in the response, \(C^1\), and capacity
neighborhoods, and (U3) for the members \(D\) satisfying (NA).
There is no assertion of local finiteness or simple zeros, and no
new certificate for a reference outside C0–C4.

**5. Exact fixed-sphere application.**
For every fixed \(k,a>0,d,c,R\) with
\(\overline{B_a(c)}\subset B_R\), under precisely P1/P2, accepted
788781237016f43a part 3 supplies (W) for \(A_0=B_a(c)\).
Thus for every \(L>R\) and \(S\in(R,L)\) the response and \(C^1\)
conclusions of parts 1–3 hold, together with the separate accepted
capacity conclusion. Each threshold depends on this fixed sphere
and the stated radii. In each neighborhood (NA) belongs to the
actual known \(D\), even though its reference sphere is analytic.
No uniform radius in \(k,a\) is asserted. C139's exact-ball
all-frequency theorem keeps its existing attribution.

**6. Independent spectral alternative, only at its accepted capacity scope.**
For any admissible \(A_0,k,d,R\) satisfying (W) and
\(\lambda_2(A_0)>k^2\), part 2 (T2) of accepted
788781237016f43a supplies a possibly smaller
\(\varepsilon_{\rm full}(A_0,k,d,R)>0\) such that
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                   <\varepsilon_{\rm full}
 \quad\Longrightarrow\quad \mathcal F_{k,d}(D)=\{D\}
\]
for every legal CB \(D\), without (NA).
This applies in particular to a C142 or spherical reference meeting
that independent spectral hypothesis. No extension of this spectral
alternative to the new response or ordinary \(C^1\) neighborhoods
is claimed here.

All assertions keep the original fixed unit plane and complete
complex FF4 data. No general analytic-known-wall closure,
arbitrary-reference (W), density/genericity, new physical family,
or all-CB/SC uniqueness is concluded. C043's mass/mask/component
mechanisms and C137's single-body weak-form method retain their
historical credit; C029 already contains a particular \(C^3\)
near-\(B_{4/k}\) class against arbitrary competitors.
<!-- END NATIVE_F0504_EXACT_STATEMENT -->

<!-- BEGIN C048_COMPLETE_APPENDIX_F -->
# Appendix F: actual outgoing foundation (complete frozen text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.

<!-- END C048_COMPLETE_APPENDIX_F -->

<!-- BEGIN C137_COMPLETE_SOURCE_STATEMENT -->
# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.
<!-- END C137_COMPLETE_SOURCE_STATEMENT -->

<!-- BEGIN C137_COMPLETE_LEMMA2 -->
# Lemma 2. The complete outgoing sphere operator and the fixed exterior inverse

## statement

The full Lambda_out in STATEMENT.md is bounded H1/2(S_R)->H-1/2(S_R), with norm at most 1+1/R+k. Its real quadratic form is nonpositive and its imaginary quadratic form is positive on every nonzero trace. The reference exterior operator mathcal B_0 is invertible, with finite M_ext, for every k>0. The exterior scattering solution and the usual outgoing uniqueness/Rellich statements in this proof use all angular modes.

## proof

We supply the spherical identities rather than importing a Fredholm assertion from an abstract. For integer l>=0 the outgoing radial solution is

    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(j=0)^l
                  [(l+j)!/(j!(l-j)!)](i/(2z))^j.        (2.1)

Direct substitution checks h''+2h'/z+[1-l(l+1)/z^2]h=0 and its outgoing leading coefficient. For real z>0 set w=z h_l(z) and S=|w|^2. The finite formula makes S a polynomial in z^-1 of degree at most 2l, constant coefficient one, with odd powers absent: its two conjugate factors are A(i/z) and A(-i/z) for a real polynomial A. The equation w''+[1-l(l+1)/z^2]w=0 gives

    S'''+4[1-l(l+1)/z^2]S'+4l(l+1)S/z^3=0.

Comparing coefficients in S=sum_(j=0)^l c_lj z^-2j yields

    c_l,0=1,
    c_l,j+1=(2j+1)(l-j)(l+j+1)c_lj/[2(j+1)],
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.            (2.2)

Thus |h_l(z)|^2=z^-2 sum c_lj z^-2j, with no positive real zero. The same radial ODE gives (z^2 Im(conjugate(h_l)h_l'))'=0; (2.1) at infinity sets its constant to one. Logarithmically differentiating the positive sum in (2.2) gives

    Re[h_l'(z)/h_l(z)]
      =-1/z-(1/z)(sum j c_lj z^-2j)/(sum c_lj z^-2j).

Therefore the full outgoing eigenvalues mu_l satisfy

    -(l+1)/R<=Re mu_l<=-1/R,
    0<Im mu_l=k/[(kR)^2|h_l(kR)|^2]<=k,
    |mu_l|<=(l+1)/R+k.                                (2.3)

These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.

The harmonics form a complete orthonormal basis: restrictions of homogeneous harmonic polynomials give the eigenvalue l(l+1) of -Delta_S2; successive subtraction of |x|^2 times lower-degree polynomials decomposes every polynomial into such pieces. Polynomials restricted to the compact sphere are dense in continuous functions and hence L2, giving completeness. Orthogonal normalization on S_R yields exactly the spectral Sobolev norms in STATEMENT.md. Since

    ((l+1)/R+k)/sqrt(1+l(l+1)/R^2)<=1+1/R+k,

(2.3) proves the asserted boundedness. The corresponding forms converge by the H1/2/H-1/2 pairing. Every term of the imaginary form is nonnegative and its coefficient is strictly positive, so a zero imaginary form forces every trace coefficient to be zero; no uniform lower bound in l is asserted or needed.

The operator is genuinely the full outgoing DtN. For a trace g on S_R its radial extension is

    sum_(l,m) g_lm h_l(kr)/h_l(kR) Y_lm(R omega), r>=R. (2.4)

This is a full series, not a finite harmonic ansatz. To check convergence and its trace class, the recurrence in (2.2) gives, for l>=1,

    c_l,j-1/c_lj=2j/[(2j-1)(l+j)(l-j+1)]
                           <=2/[l(l-j+1)].

Consequently the positive sum in (2.2) lies between c_ll z^-2l and c_ll z^-2l exp(2z^2/l). For r in any fixed [R,R1],

    |h_l(kr)/h_l(kR)| <= (R/r)^(l+1) exp((kR1)^2/l),
    |partial_r h_l(kr)| <=[(l+1)/r+k]|h_l(kr)|.        (2.5)

Integrating these bounds in r shows that the H1 norm of the l-th extension on [R,R1] is bounded by a fixed multiple of (1+l) times |g_lm|^2 in squared norm. This follows explicitly from integral_R^R1 (R/r)^(2l+2)dr<=R/(2l+1); angular and radial derivatives contribute at most a constant times (l+1)^2. Thus (2.4) converges in H1 on a finite annulus for g in H1/2, and smoothly away from S_R by the geometric factor. Its conormal is Lambda_out g in H-1/2, by the same bounds and (2.3).

For clarity, outgoingness is not inferred from pointwise-in-l asymptotics alone. At any sphere r=R1>R the smoothly convergent series supplies smooth Cauchy data. The outgoing Green layer on that sphere with those data has, in each harmonic, the exterior radial coefficient in (2.4), by the radial Green identity and its nonzero Wronskian. Orthogonality and the convergence just proved identify it with (2.4) outside R1. The compact-sphere layer kernel has the differentiated Sommerfeld expansion obtained directly from exp(ik|x-y|)/(4pi|x-y|). It is outgoing with its complete far field. This also proves the familiar representation and radiation facts without deleting a tail.

Here is a concrete finiteness check for the exterior trace norm C_S. Let r_-max=max_(x in closure D_-^0)|x-c|<R and choose eta_R=(R-r_-max)/2. The collar R-eta_R<r<R lies in O_0. For each smooth radial harmonic coefficient v_lm(r), put w_l=sqrt(1+l(l+1)/R^2). The one-dimensional endpoint inequality and Young's inequality give

    w_l |v_lm(R)|^2
       <=(1+2/eta_R) integral_(R-eta_R)^R
                              (|v_lm'|^2+w_l^2|v_lm|^2)dr.

The volume factor r^2/R^2 in this collar is bounded below by ((R-eta_R)/R)^2, and the angular energy is l(l+1)/R^2 times the radial squared coefficient. Summing gives

    C_S <= [R/(R-eta_R)] sqrt(1+2/eta_R)<infinity.       (2.6)

Density extends the inequality to H1. Thus all trace and load constants have a specified fixed-geometric source.

On V the form a_0+(k^2+1)(.,.)L2 has real part at least ||w||H1^2 by (2.3), and is bounded by (2.6). The coercive-form argument in Lemma 1 gives its inverse. The mass form is compact V->V', because the H1-to-L2 inclusion proved in Lemma 1 is compact. Factor the resulting operator as B_coercive(I-K), with K compact on V. Here is the finite-dimensional Fredholm reduction in full. Compactness gives a finite-rank operator K_N with ||K-K_N||<1: project the image of the unit ball onto the span of a finite sufficiently fine net. Then

    I-K=[I-(K-K_N)] [I-(I-(K-K_N))^-1 K_N].

The first factor is invertible by its norm-convergent Neumann series. Write L=(I-(K-K_N))^-1 K_N, of finite rank, and W=range L. Relative to V=W direct-sum W-perp the second factor has block form

    [ I_W-L|W   -L|Wperp ; 0   I_Wperp ].

Its kernel and cokernel are those of the square finite-dimensional block I_W-L|W, so have equal finite dimension. It is onto if it is one-to-one, and in that case the block formula gives a bounded inverse. This proves precisely the Fredholm alternative needed here, without presuming a scattering inverse.

To prove injectivity, suppose a_0(w,v)=0 for every v. The imaginary part with v=w and (2.3) give Tr_R w=0 in its entirety. The weak equation in the collar, tested against arbitrary local traces, then gives partial_R w=Lambda_out Tr_Rw=0. Extend w by zero across S_R. Green's formula shows this is a weak homogeneous Helmholtz solution on an open neighborhood of S_R, with neither value nor derivative jump. Interior regularity makes it smooth. For a Helmholtz solution u, exp(ks)u(x) is harmonic in four variables; the mean-value derivative estimates give real analyticity. Hence a solution zero on a nonempty open set vanishes on each connected domain where it solves the equation. O_0 is connected, so w=0. The Fredholm alternative and the bounded inverse theorem yield the claimed finite M_ext.

The same imaginary-flux argument proves uniqueness of an outgoing zero-Dirichlet field in the connected exterior of any fixed smooth obstacle contained in a sphere: the inner whole-wall boundary contribution is zero and the outer form has (2.3). Entire outgoing homogeneous solutions are likewise zero by integration over the whole ball. Finally an outgoing field with zero complete far field has all its outgoing harmonic coefficients zero, since each h_l has the nonzero far-field leading coefficient (-i)^(l+1)/k. It is zero outside a sphere, then on the connected fluid region by analyticity. This is the Rellich implication used below. All coefficient and continuation assertions concern the actual domains of definition. QED.
<!-- END C137_COMPLETE_LEMMA2 -->

<!-- BEGIN C137_ORIGINAL_TOTAL_FIELD_LOAD -->
# Lemma 6. Independent original-plane response and the strict paid certificate

## statement

The actual sound-soft field obeys (P) independently of a same-data assertion. For delta<=delta_*, equations (S) and (P) give epsilon_src(F)A_*(F)<=1/2. Under this strict inequality no full source g_e^F can equal the original p on D_+^F, and the two actual full complex far fields differ.

## proof

Because a global diffeomorphism F fixes S_R pointwise, it maps B_R(c) onto itself: the compact image of its closed ball is the bounded side of the same separating sphere. Thus it maps O_0 exactly to the actual truncated fluid O_F=B_R(c) minus closure D_-^F. It is identity on a whole sphere collar, so the outer measure, normal and full outgoing DtN do not change.

The actual TOTAL field satisfies partial_R U-Lambda_out U=(partial_R-Lambda_out)p on S_R. This follows from applying Lambda_out to its outgoing part U-p, not to its total field as though that were outgoing. Pulling the actual weak equation back to O_0 therefore gives

    a_F(w,v)=F_p(v),
    a_F(w,v)=integral_O0 [T_F grad w dot grad conjugate(v)-k^2 Jw conjugate(v)]
                                   -<Lambda_out Tr_Rw,Tr_Rv>,
    F_p(v)=<(partial_R-Lambda_out)p,Tr_Rv>.             (6.1)

We use mathcal B_F for this weak operator and T_F for the tensor. By (4.3) and |J-1|<=5delta,

    ||mathcal B_F-mathcal B_0||V->V'
                         <=(26+5k^2)delta=C_ext delta. (6.2)

The operator bound follows by applying Cauchy–Schwarz separately to the gradient and mass products and the full H1 norms; the stated sum is a safe upper bound.

The prescribed plane has |p|=1, |partial_Rp|<=k, and |grad_tangent p|<=k on S_R. The chosen surface spectral norms have H1 norm squared equal to integral(|p|^2+|grad_tangent p|^2), H1/2<=H1, and H-1/2<=L2. Lemma 2 and the trace bound give

    ||F_p||V'<=C_S[||partial_Rp||H-1/2+C_Lambda||p||H1/2]
               <=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)]=L_p. (6.3)

This is the full original-plane load, not additional measured data. It keeps its actual phase, amplitude and every harmonic. No unknown actual response norm is present in L_p.

Let theta=M_ext C_ext delta<1. Factoring mathcal B_F through mathcal B_0 and summing the norm-convergent Neumann series gives

    ||mathcal B_F^-1||V'->V<=M_ext/(1-theta).

This proves (P) from (6.1)–(6.3). It also constructs the physical solution if existence was not presumed: push the weak solution to O_F and attach, outside S_R, p plus the outgoing extension (2.4) of its trace minus p. Equation (6.1) matches the conormal, so the joined field solves Helmholtz weakly, has zero whole inner trace, and is p plus an outgoing field. Local regularity makes it the ordinary smooth fluid solution. The exterior uniqueness in Lemma 2 identifies it with U_-^F[p]. For D_+^F, existence instead follows by applying the general smooth-obstacle argument of Lemma 2 directly on B_R(c) minus closure D_+^F: the coercive shift, compact mass term and homogeneous injectivity give its own fixed-domain inverse. This uses smoothness and connectedness of that own exterior, not the inner-obstacle Neumann threshold. No outer-obstacle inverse norm or response bound is inherited from M_ext, and none is needed here. Both existence arguments are independent of any comparison between the two far fields.
<!-- END C137_ORIGINAL_TOTAL_FIELD_LOAD -->

<!-- BEGIN C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION -->
### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

<!-- END C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION -->

<!-- BEGIN C140_COMPLETE_COMPACT_CUT_LAWS -->
## 5. Every finite and infinite curve end is paid

### Lemma 5.1 — compact maximum comparison with the segment retained

Let C be a closed connected pure one-dimensional analytic subset of
C_eta x Omega_xi. Suppose |xi| is bounded on C over each bounded eta disk.
For a bounded base disk D, let K be the closure in C^2 of C over closure(D).
Then K is compact. Every point of K not in C has xi in [-1,1].

Suppose F is holomorphic on a neighborhood of the actual portion of C
under consideration, extends continuously to K, and |F|<=b0 on both the
base-circle portion and every added segment end. Then |F|<=b0 on C over D.

**Proof.** Local boundedness of xi gives compactness. Closedness inside
C x Omega shows that only the deleted segment can contain an added radial
point. If |F(p)|>b0, choose b'>b0 with 0<b'<|F(p)|. Let M_K bound
|eta|^2+|xi|^2 on K. Choose epsilon>0 with
epsilon M_K<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+epsilon(|eta|^2+|xi|^2),  log 0=-infinity,

attains a finite maximum away from zeros of F, added ends and the base circle.
On a nonconstant local parametrized analytic branch through that point,
log|F| is harmonic, while the other term has Laplacian
4epsilon(|eta'|^2+|xi'|^2). This is nonnegative and is not identically zero
on any branch disk. An interior maximum would make the pullback constant,
a contradiction. A ramified parametrization may have derivative zero at its
center, but not identically on a neighborhood. Vertical branches are covered
by the xi' term. ∎

The local branch facts used here are the precise elementary analytic-set
construction reconstructed in C139_PROOF.md §2.2: near each point a proper
analytic set in a complex surface has finitely many nonconstant local
parametrizations of each one-dimensional component, obtained from
Weierstrass root polynomials, finite local monodromy and removable bounded
roots after a power substitution. The one-dimensional part is closed and
pure, and its connected components are closed analytic subsets. No finite
global sheet count or proper projection is asserted. See DEPENDENCIES.md
for the complete imported statement and fixed local binding.

### Lemma 5.2 — constant radial coordinate for curves through xi>1

Suppose the C of Lemma 5.1 satisfies, for q>0 and L>=qr with r>=4,

    |Im(q(eta-1)xi)|<=L(1+|eta|).                         (5.1)

If C contains a point with real xi=b>1, then xi is constant on C.

**Proof: global radial bound with nonzero endpoint costs.**
For R>1 put L_R=L(R+2), g=q(eta-1)xi and, over |eta-1|<=R,

    F_R=tanh(pi g/(8L_R))/(eta-1),
    F_R(1,xi)=pi q xi/(8L_R).                            (5.2)

On the curve, (5.1) implies |Im g|<=L_R. The tanh argument has imaginary
part at most pi/8, so no pole occurs near this compact curve portion and
|tanh|<=1 there: use
|tanh(x+iy)|^2=(sinh^2x+sin^2y)/(sinh^2x+cos^2y).
The apparent singularity at eta=1 is removable, since F_R is xi times an
analytic function of g. On the base circle, |F_R|<=1/R.

At every added end xi is in [-1,1]. Thus
|pi g/(8L_R)|<=pi q R/(8L_R)<=pi/32<1/2.
The elementary estimate |tanh w|<=2|w| for |w|<=1/2 gives

    |F_R|<=pi q/(4L_R)<=1/R                             (5.3)

there, also at eta=1. For completeness the elementary estimate follows
from |sinh w|<=sinh|w| and
|cosh w|>=1-(cosh|w|-1)=2-cosh|w|:
sinh s/(2-cosh s)<=2s for 0<=s<=1/2. One may bound
sinh s/s<=sinh(1/2)/(1/2)<11/10 and 2-cosh s>4/5 to obtain it.
The segment's nonzero xi is retained in (5.3); neither xi nor the field
has been assigned zero.

F_R is continuous on the compact K from Lemma 5.1: its poles avoid the
actual curve by (5.1) and avoid the added segment ends by the displayed
small-modulus bound. The lemma now gives |F_R|<=1/R over the whole disk.
At a fixed curve point let R tend to infinity. The tanh Taylor expansion
at zero, including the removable eta=1 value, yields

    |xi|<=8L/(pi q)=:R_bar.                              (5.4)

This rules out every infinite radial end without assuming a proper
projection or an algebraic curve.

**Proof: floor envelope and all remaining finite ends.**
Define on the entire eta plane

    u(eta)=log max(1,sup{|xi|:(eta,xi) in C}),             (5.5)

where an empty fiber contributes 1. It is finite, nonnegative and bounded
above by log R_bar. Whenever the supremum exceeds 1, a maximizing sequence
has an attained limit inside Omega: its modulus excludes the deleted segment.
For eta_j tending to eta, a positive limsup of u similarly has a limiting
actual fiber point. If the limsup is 0, nonnegativity suffices.
Therefore u is upper semicontinuous, including at empty fibers.

Let h be harmonic on a neighborhood of a closed disk, with u<=h on its
circle. Since u>=0, the harmonic minimum principle gives h>=0 in the disk.
Choose a holomorphic H with Re H=h. Apply Lemma 5.1 to

    F=xi exp(-H(eta)).

On the base circle |F|<=1. At an added segment end,
|F|<=exp(-h)<=1 because |xi|<=1. Consequently all actual fiber values
satisfy |xi|<=exp(h), and the floor 1 does too. Thus u<=h throughout.
For h harmonic in the disk and continuous on its closure, replace h by
h(center+s(eta-center)) plus the uniform boundary error, 0<s<1, and let
s increase to 1. These functions extend past the original disk and converge
uniformly to h. This proves full harmonic comparison, hence subharmonicity
of the finite upper-semicontinuous u.

A bounded-above subharmonic function on C is constant. The precise
one-variable fact is recalled in C139_PROOF.md §2.5: any positive mass of
its nonnegative distributional Laplacian would force logarithmic growth
of circle means by the Jensen/Riesz formula; zero mass leaves a harmonic
function bounded above, hence constant. Here the constant is positive
because the given fiber has b>1.

Take an attained fiber maximum xi_* with |xi_*|=exp(u)>1. The holomorphic
coordinate xi has this global maximum modulus on C. The maximum modulus
principle makes xi=xi_* on every local branch through a point with that
value. By the finite local branch description the locus {xi=xi_*} is
relatively open, and it is closed. Connectedness makes it all of C.
The original point forces xi_*=b. ∎

<!-- END C140_COMPLETE_COMPACT_CUT_LAWS -->

<!-- BEGIN C142_EXACT_REFERENCE_STATEMENT -->
# C142 — exact T_ell statement and hypotheses

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Complete author candidate, independently
unaccepted. The ten-hour upgrade and current user instructions supersede
historical scheduling text in the original input; the mathematical target
and every hypothesis remain unchanged.

In the stipulated sound-soft scattering problem, fix any real k>0, real
unit direction d, center c in R3, real orthonormal principal axes e1,e2,e3,
and positive semiaxes a1>=a2>=a3>0. Let

    E={x: sum_i [((x-c).e_i)^2/a_i^2] <1}.

For the SAME coefficient-one incident plane p(x)=exp(ik d.x), equality
F_D(.;d,k)=F_E(.;d,k) of the COMPLETE COMPLEX far fields implies D=E.
D is any nonempty bounded path-connected open material whose complete
boundary is compact, embedded, one-sided C-infinity and connected, and
whose own exterior R3closure(D) is connected. No relative position,
nesting, focal-disk inclusion, competitor symmetry, analyticity, convexity,
star shape, smallness, handle restriction, spectral simplicity, low-frequency
condition or incidence-direction exception is added. All multiplicities
and every real k>0, including interior resonances, are retained.

The reference includes strict triaxial, oblate, prolate and spherical cases.
Sphere and prolate are the accurate prior C139/C141 scopes; only strict
triaxial and oblate are new reference coverage in this candidate. This
does not assert uniqueness for two arbitrary nonellipsoidal CB obstacles.
<!-- END C142_EXACT_REFERENCE_STATEMENT -->

<!-- BEGIN C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT -->
# C142 — arbitrary ellipsoid reference, complete author candidate

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Author research, not independent acceptance.
The unchanged target is T_ell in STATEMENT.md. The webpage MATH_NOTE is a
candidate independently checked below, not a premise. PROOF.md is the one
main manuscript; the review snapshot and blueprint.md are byte-identical
delivery copies. No numerical scattering or finite-mode surrogate is used.

## 1. Actual coordinates and the complete differential identity

Work in the given orthonormal principal frame, without rotating the incident
direction relative to the ellipsoid. For a1>a3 put

    f=(a1^2-a3^2)^(1/2), alpha=(a1^2-a2^2)/f^2,
    q=kf, z0=a1/f>1, Omega=C\[-1,1],
    Q={omega in C^3: omega.omega=1},
    D_alpha(z)=diag(z,sqrt(z^2-alpha),sqrt(z^2-1)),
    X(z,omega)=c+f D_alpha(z)omega.

All square roots have quotient by z tending to 1 at infinity. For alpha=0
the middle entry is exactly z. Initially 0<=alpha<1; alpha=1 and the sphere
will be treated in their precise historical scope. Complex dots are bilinear;
norms of complex vectors are Hermitian.

For 0<a<=1 the infinity-normalized root on C\[-sqrt(a),sqrt(a)] exists
by the Joukowski map. On Omega its difference from z has modulus less
than sqrt(a), since sqrt(z^2-a)-z=-a/(z+sqrt(z^2-a)). In particular

    ||D_alpha(z)-zI||<=1.                              (1.1)

For real z>1, X is a real analytic diffeomorphism onto R^3\Sigma, where

    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1}, y=x-c.

Write tau=(0,-alpha,-1) for the coordinate shifts, distinct from the
physical positive semiaxes. Then sum y_i^2/[f^2(z^2+tau_i)] is strictly
decreasing in z>1. At infinity it is zero. At 1 its
limit is infinite if y3!=0, and greater than 1 exactly at the points of
the plane outside the displayed closed disk. There is therefore exactly
one solution of the level equation with right-hand side 1 at some z>1
for every y outside Sigma. The derivative there is negative. The implicit
function theorem and omega_i=y_i/[f sqrt(z^2+tau_i)] give the inverse and
its analyticity. Extending z by 1 on Sigma is continuous: any bounded
sequence has bounded z, and a subsequential limit greater than 1 would
give a level equation at a point in Sigma, which is impossible. The wall
of E is z=z0 and is a positive distance from Sigma.

### Lemma 1.1. Metric identity, including every first-order term

Set u=z^2, s_i=u+tau_i, D=s1 s2 s3, h=sum omega_i^2/s_i, and
L_ij=omega_i partial_j-omega_j partial_i. On real u>1 the exact identity is

    f^2 D h (Delta_x+k^2)
      =4D partial_uu+2D' partial_u+q^2 u^2-u A+B,       (1.2)
    A=-Delta_S2+q^2(1+alpha-alpha omega2^2-omega3^2),
    B=-L_12^2-alpha L_13^2+q^2 alpha omega1^2.           (1.3)

Proof. A tangent vector v at omega satisfies omega.v=0. Direct
differentiation of X gives g_uu=f^2 h/4, g_u,v=0, and
g(v,w)=f^2 sum s_i v_i w_i. On the tangent plane the determinant of
diag(s_i) is omega.cof(diag(s_i))omega=Dh, so the volume density is
f^3 sqrt(D)h/2 relative to du dOmega. Its radial divergence gives exactly
(4D partial_uu+2D' partial_u)/(f^2 Dh).

The inverse angular tensor multiplied by Dh is

    K=sum_{i<j} s_k (omega_i e_j-omega_j e_i)
                         tensor (omega_i e_j-omega_j e_i),
    {i,j,k}={1,2,3}.

To check it, on the tangent plane the cofactor of the restricted matrix S
is (tr(S|T))I_T-S|T. Its quadratic form is
(sum s_i-omega.S omega)|v|^2-v.Sv, which expands into
sum s_k(omega_i v_j-omega_j v_i)^2. This is precisely K. In the
Laplace divergence expression the factor h cancels against the volume
density and sqrt(D) is angularly constant. Since each rotation L_ij is
divergence-free for dOmega, the full angular operator is sum s_k L_ij^2.
In ambient derivatives, explicitly,

    L_ij^2=omega_i^2 partial_jj+omega_j^2 partial_ii
            -2omega_i omega_j partial_ij
            -omega_i partial_i-omega_j partial_j.

Thus no first-order drift has been suppressed. The angular sum equals
u Delta_S2-L_12^2-alpha L_13^2. Finally

    Dh=u^2+u(alpha omega2^2+omega3^2-1-alpha)
                      +alpha omega1^2.

Multiplying k^2 by f^2 Dh and collecting proves (1.2). As an independent
first-order check, the right-hand side with k=0 annihilates each physical
coordinate sqrt(s_i)omega_i: its coefficient is
-D/s_i^(3/2)+D'/sqrt(s_i)-(s_j+s_k)sqrt(s_i)=0.
The identity is first a real-coordinate identity. Holomorphic coefficient
continuation does not authorize division at a complex Jacobian zero. QED.

### Lemma 1.2. Full commutator and quadratic forms

On C-infinity(S^2), [A,B]=0 and 0<=B<=A as quadratic forms.

Proof. Write V=sum tau_i omega_i^2, s=sum tau_i and
T=sum tau_j tau_k omega_i^2. Then A=-Delta+q^2(V-s),
B=sum tau_k L_ij^2+q^2 T. The Casimir Delta commutes with each rotation
and hence its square. For each pair, L_ij T=-tau_k L_ij V, and consequently
L_ij^2 T=-tau_k L_ij^2 V. For every smooth F,

    [L_ij^2,F]=(L_ij^2 F)+2(L_ij F)L_ij.

It follows, retaining both displayed terms, that
[Delta,T]+sum tau_k[L_ij^2,V]=0. Substitution gives [A,B]=0.
The skew symmetry of each real rotation follows by its measure-preserving
flow. Integration by parts therefore gives

    <BY,Y>=||L_12 Y||^2+alpha||L_13 Y||^2
                       +q^2 alpha||omega1 Y||^2>=0,
    <(A-B)Y,Y>=(1-alpha)||L_13 Y||^2+||L_23 Y||^2
           +q^2 integral[1-(1-alpha)omega3^2]|Y|^2>=0. (1.4)

These assertions include alpha=0 directly. No limiting spectrum is used. QED.

## 2. The entire joint spectrum, with multiplicities

Put H=A-q^2 alpha=-Delta+V0, where
V0=q^2[omega1^2+(1-alpha)omega2^2] and 0<=V0<=q^2.
The closed H1 form defines a selfadjoint operator with compact resolvent:
in the complete spherical harmonic decomposition, the H1 unit ball has
L2 tail bounded by 1/[1+L(L+1)] above degree L, and finite heads are
compact. A bounded real potential preserves the form construction and
compact embedding. Elliptic regularity makes its eigenfunctions smooth.

For each eigenvalue of A, Lemma 1.2 maps its finite-dimensional smooth
eigenspace into itself by B. The restriction of B is real symmetric.
Diagonalize it there, simultaneously with antipodal parity, which commutes
with both A and B. This produces a complete real orthonormal joint basis
Y_j, with

    AY_j=lambda_jY_j, BY_j=beta_jY_j,
    0<=beta_j<=lambda_j.                               (2.1)

This argument does not require B to have compact resolvent. Order the
A spectrum with multiplicity, labeling positions n^2+1 through (n+1)^2
by (n,rho), 1<=rho<=2n+1. Min-max on the full sphere gives

    n(n+1)+q^2 alpha<=lambda_(n,rho)
                       <=n(n+1)+q^2(alpha+1).         (2.2)

Overlapping low clusters and every eigenspace multiplicity remain present.
No m-sector, simple spectrum or preferred direction of d has been assumed.

### Lemma 2.1. Compressed full-degree tails and parity

Let Pi_l denote the entire degree-l spherical harmonic projection, d_l=l(l+1),
nu_j=lambda_j-q^2 alpha, and N=max(2,ceil(q^2)+2). For every joint
eigenfunction indexed by (n,rho),

    ||Pi_(<=n-2r)Y_j|| <= (q^2/n)^r/r!,
       n>=N, 1<=r<=floor(n/2),                         (2.3)
    ||Pi_(>=p+2r)Y_j||
       <=(q^2/2)^r/[r!(p+1)...(p+r)]
       <=(q^2/2)^r/(r!)^2,
       p>=max(n,N), r>=0.                              (2.4)

For n>=N, Y_j has parity (-1)^n. These are full-degree block estimates,
not estimates on a fixed azimuthal order.

Proof. Multiplication by a quadratic polynomial on the sphere has only
degree differences 0,+2,-2. For completeness, a harmonic homogeneous
polynomial H_l times omega_i omega_j decomposes into harmonic homogeneous
degrees l+2,l,l-2 by successively subtracting multiples of |omega|^2;
parity excludes the other degrees. Thus V0 has this bandwidth and operator
norm at most q^2, even though it mixes the components within degree l.

For a low cutoff a, the compressed H is at most d_a+q^2. Project
(H-nu_j)Y_j=0 and invert the low compression whenever its gap is positive.
The cross block sees only the part of Y_j of degrees <=a+2, giving
E_a<=q^2 E_(a+2)/(nu_j-d_a-q^2), E_a=||Pi_(<=a)Y_j||.
For a=n-2r the denominator is at least
2r(2n-2r+1)-q^2>=nr. Iterating from E_n<=1 gives (2.3).
For a high cutoff a, its compressed H is at least d_a and similarly
F_a<=q^2 F_(a-2)/(d_a-nu_j). At a=p+2r, r>=1, the denominator is at
least 2r(2p+2r+1)-q^2>=2r(p+r). This proves (2.4), including its empty
product at r=0. The resolvents are bounded inverses of the corresponding
compressed closed forms, not a finite truncation of the eigen-equation.

For n>=N the diagonal operator d_l-nu_j on all l!=n has inverse norm
at most 1/n: below n the gap is >=2n and above n it is >=2n+2-q^2>=n.
Consequently ||Pi_(l!=n)Y_j||<=q^2/n<1. Its degree-n projection is nonzero.
The previously chosen parity eigenvector must therefore have parity (-1)^n.
This uses no simplicity of its A or joint eigenspace. QED.

### Lemma 2.2. Entire angular continuation and joint growth

Every Y_(n,rho) has a single-valued holomorphic extension to Q. With

    M=2(1+||omega||), C_S=6(N+2), a_S=N+2+2q,

one has

    |Y_(n,rho)(omega)|<=C_S(n+1)M^n exp(a_S M).         (2.5)

All fixed derivatives of each angular expansion converge normally on
compact subsets of Q.

Proof. For any real orthonormal spherical harmonic basis H_lm, the
polynomial addition identity continued in its two independent sphere
arguments gives

    sum_m |H_lm(omega)|^2
                  =(2l+1)P_l(||omega||^2)/(4pi).

One can continue first in one variable from the totally real sphere and
then in the other; Q is connected. The elementary generating function
gives P_l(t)=pi^(-1) integral_0^pi(t+sqrt(t^2-1)cos v)^l dv for t>=1.
Thus P_l(t)<=(2t)^l. Since ||omega||>=1, Cauchy-Schwarz within the entire
degree block gives

    |(Pi_lY_j)(omega)|<=||Pi_lY_j|| sqrt(l+1) M^l.      (2.6)

For n>=N the head through n is at most (n+1)M^n. Its remaining degrees
have the single parity n, and (2.4) bounds their sum by

    sqrt(n+1)M^n sum_(r>=1) sqrt(2r+1)
                       (q^2 M^2/2)^r/(r!)^2
       <=sqrt(n+1)M^n exp(2qM).

Here sqrt(2r+1)<=2^r and sum x^r/(r!)^2<=exp(2sqrt(x)); the latter
follows by comparing with the even terms of exp(2sqrt(x)), since
(2r)!/(r!)^2<=4^r. For n<N retain the head through N+1 and use (2.4)
on both tails starting at N,N+1. Their sum is bounded by
3(N+2)M^(N+1)exp(2qM), absorbed by the displayed constants. The same
bounds prove normal convergence on every angular compact. Derivatives
follow by Cauchy estimates on slightly enlarged Q charts. Their real L2
sum is the original Y_j. No angular square-root or longitude branch was
introduced. QED.

### Lemma 2.3. Factorial coefficients for the one actual incident plane

Put v0=D_alpha(z0)d, t0=q|v0|, B0=exp(t0+q^2), and

    a_j=integral_S2 exp(iq v0.omega)Y_j(omega)dOmega.

Then for every n and 1<=rho<=2n+1,

    |a_(n,rho)|<=C_I B0^n/n!,                         (2.7)
    C_I=sqrt(4pi)e^t0[1+e^t0 max(1,t0)]+sqrt(4pi)N!.

Proof. The complete degree-l projection b_l of the same plane has norm
at most sqrt(4pi)e^t0 t0^l/l!. Subtract its Taylor polynomial of degree
l-1, whose degree-l projection is zero, and bound the remainder on the
real sphere to prove this estimate. There is no multiplicity factor:
this is the norm of the entire degree-l projection, not a scalar bound
summed over individual m. For n>=N, (2.3) and parity bound the low-degree
part of a_j, after the common prefactor, by

    sum_(r=0)^floor(n/2) (q^2/n)^r t0^(n-2r)/[r!(n-2r)!]
      =[s^n]exp(t0 s+q^2 s^2/n)
      <=n^(-n)exp((t0+q^2)n)<=B0^n/n!.

For l>n use ||Pi_lY_j||<=1 and
sum_(l>n)t0^l/l!<=e^t0 t0^(n+1)/(n+1)!
<=e^t0 max(1,t0)B0^n/n!. For n<N the L2 norm of the plane gives
|a_j|<=sqrt(4pi), covered by the last term of C_I. All sums converge
absolutely. No incident coefficient is presumed nonzero or divided by. QED.

## 3. Actual radial modes and the fixed physical inverse

Write P(z)=(z^2-alpha)(z^2-1), S(z)=sqrt(z^2-alpha)sqrt(z^2-1).
Thus S^2=P, S is nonzero and single-valued on Omega, and S>0 on z>1.
Changing u=z^2 in (1.2) gives exactly

    P r''+(P'/2)r'+(q^2z^4-lambda_j z^2+beta_j)r=0.   (3.1)

Indeed 4D partial_uu becomes (D/z^2)partial_zz-(D/z^3)partial_z,
and 2D'partial_u contributes (D'/z)partial_z; since D=z^2P,
the combined first derivative is P'/2. All finite singularities lie in
[-1,1]. In particular alpha=0 gives P=z^2(z^2-1), with no singularity
on Omega or the real interval z>1.

### Fixed forward foundation used in this section

The complete used statement from C048_P.md, Appendix F, is: for a fixed
bounded smooth sound-soft obstacle with connected exterior, real k>0 and
an enclosing sphere, the exact outgoing DtN T_k:H^(1/2)->H^(-1/2) is
bounded; on H1 functions with zero whole inner trace, the form

    a_k(u,v)=integral(grad u.grad conjugate(v)-k^2u conjugate(v))
                         -<T_k gamma_R u,gamma_R v>

is an isomorphism onto the dual. It yields the unique outgoing Dirichlet
solution, smooth one-sided traces for smooth data, O(1/r) decay and the
full complex far-field Rellich implication. There is no interior-frequency
exclusion and no assertion of a uniform inverse over changing obstacles.
The complete source proof was read: its Wronskian, coercive reference form,
compact perturbation, positive outgoing flux and continuation establish
this statement independently of all the new continuation estimates.
Source identifier C048, Appendix F, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; exact path and hash in
DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).

### Lemma 3.1. Real outgoing existence, flux and physical single-mode identity

For every j there is a unique outgoing solution normalized by

    R_j^+(z)=e^(iqz)z^(-1)(1+O_j(z^(-1))),
    (R_j^+)'=e^(iqz)(iq/z+O_j(z^(-2)))                (3.2)

on the real positive half-line. Its conserved flux is

    S(z) Im(conjugate(R_j^+)(R_j^+)')=q.              (3.3)

Hence R_j^+(z0)!=0 and r_j=R_j^+/R_j^+(z0) is well defined. The real
field u_j(X(z,omega))=r_j(z)Y_j(omega), z>=z0, is exactly the outgoing
Dirichlet solution for whole-wall datum Y_j on Gamma=partial E.

Proof. On z>1 set v=P^(1/4)R. Direct differentiation, including the
first derivative removal, gives

    v''+(q^2+V_j)v=0,
    V_j=(q^2z^4-lambda_jz^2+beta_j)/P-q^2
                     -P''/(4P)+3(P')^2/(16P^2).      (3.4)

For each fixed j, this real smooth potential is O_j(z^(-2)). The Volterra
equation

    v(z)=e^(iqz)-q^(-1) integral_z^infinity
                       sin(q(t-z))V_j(t)v(t)dt       (3.5)

has a convergent successive-substitution series. Its term of order h is
bounded by [q^(-1) integral_z^infinity |V_j|]^h/h! on every sufficiently
far real half-line. Thus v=e^(iqz)+O_j(1/z); differentiating the integral
gives v'=iqe^(iqz)+O_j(1/z). The integral equation differentiated twice
gives (3.4); its derivative sign is consistent with (D^2+q^2) of the
integral kernel being V_jv. Real ODE continuation reaches every z>1.
As P^(1/4)=z(1+O(z^(-2))), this gives (3.2). Uniqueness with the two
outgoing asymptotics follows from the same Volterra equation, or the
constant Wronskian and its zero asymptotic. Equation (3.1), in the form
(S R')'+(q^2z^4-lambda_jz^2+beta_j)R/S=0, makes the flux constant.
Its limit from (3.2) is q, proving (3.3) and nonvanishing.

The coordinate identity and smooth Y_j show that u_j solves Helmholtz
and has datum Y_j. If rphys=|x-c| and theta=(x-c)/rphys, direct expansion
of the inverse coordinate equation, uniformly for theta in S2, gives
z=rphys/f+O(rphys^(-1)), omega=theta+O(rphys^(-2)),
partial_rphys z=1/f+O(rphys^(-2)), partial_rphys omega=O(rphys^(-3)).
Using (3.2) and the fixed smooth Y_j gives the Sommerfeld condition and
O(1/rphys) decay. Fixed exterior Dirichlet uniqueness identifies the
solution. This is only fixed-j existence; no joint estimate was inferred
from the O_j constants. QED.

### Lemma 3.2. Independent source bounds and normalized radial initial trace

Use the full fixed smooth-obstacle foundation stated above Lemma 3.1.

Choose delta=1/2, z1=z0+delta and Rphys=f(z1+1). On the fixed shell
X_R=B_Rphys(c)\closure(E), let C_a>=1 bound the form on H1 x H1 and
beta>0 be its inf-sup constant on the zero-inner-trace subspace. These
constants exist independently of any analytic continuation by that theorem.
Set sigma_j=sqrt(1+lambda_j), and

    C_E^2=f^3 z1^2 S(z1) delta/[3(z0^2-1)]
                          +f S(z1)/delta
                          +f z1^2 delta/[3S(z0)],
    C_*=C_a(1+C_a/beta) C_E^2/f.

Then

    S(z0)|r_j'(z0)|<=C_* sigma_j^2,                   (3.6)
    ||t_j||H^(-1/2)(Gamma)+||Y_j||H^(1/2)(Gamma)
                         <=C_src sigma_j,             (3.7)
    t_j=partial_nu u_j,

where nu points from E into its exterior, and C_src depends only on the
fixed physical shell and k. In the trace norm, Y_j denotes its pullback to
Gamma by X(z0,omega).

Proof. The metric calculation also gives the exact real volume and energy

    dx=f^3 z^2 S(z)h dz dOmega,
    integral|grad G|^2 dx
      =f integral [S|G_z|^2
              +S^(-1)sum_(i<j)(z^2+tau_k)|L_ij G|^2] dz dOmega. (3.8)

Let chi(z)=1-(z-z0)/delta on [z0,z1], zero above z1, and G_j=chi Y_j.
Since h<=1/(z0^2-1) in this collar, z^2+tau_k<=z1^2,
sum||L_ijY_j||^2=||grad_S2Y_j||^2<=lambda_j, and ||Y_j||2=1,
(3.8) proves ||G_j||H1<=C_E sigma_j. The piecewise linear lift is H1
and vanishes near the outer sphere. Writing u_j=G_j+w_j in the fixed
variational problem gives ||u_j||H1<=(1+C_a/beta)C_E sigma_j.

The exact area and normal scale satisfy dS/h_z=f S(z0)dOmega. Green
pairing against G_j, with the inner normal of X_R equal to -nu, gives

    a_k(u_j,G_j)=-f S(z0)r_j'(z0).

The form bound proves (3.6). For arbitrary psi in H^(1/2)(Gamma), choose
a fixed bounded trace extension E_Gamma psi in H1(X_R) with inner trace
psi and outer trace zero. Fixed smooth charts, half-space trace extension
and a partition of unity give its norm bound C_ext||psi||H^(1/2).
The weak normal identity
<t_j,psi>=-a_k(u_j,E_Gamma psi) gives
||t_j||H^(-1/2)<=C_a C_ext(1+C_a/beta)C_E sigma_j.
The trace of G_j bounds ||Y_j||H^(1/2) by C_trace C_E sigma_j.
Their sum supplies the explicit permissible C_src. Thus both physical
layer sources, not just a Dirichlet datum, have independently paid norms.
QED.

## 4. Both actual Green layers on one common complex infinity disk

The following derivation independently checks MATH_NOTE (14)-(15) and the
new COORDINATOR_GREEN_KERNEL_001.md, including its signs and explicit disk.
Neither note is an accepted premise.

### Lemma 4.1. Exact two-layer identity

With Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), nu directed out of E, and the
actual traces of Lemma 3.2,

    u_j(x)=integral_Gamma Y_j(y) partial_nu_y Phi_k(x-y)dS_y
                                      -<t_j,Phi_k(x-.)>_Γ. (4.1)

The pairing here is the complex-bilinear distribution/test pairing. The
norm estimates in section 3 use conventional sesquilinear duality; passing
to the bilinear test convention here leaves their norm bounds unchanged
and makes holomorphy in the kernel parameter explicit.

Proof. Apply Green's second identity in B_R\closure(E), punctured at x,
using (Delta+k^2)Phi=-delta_x. Equivalently,
-u_j(x)=integral_boundary(u_j partial_n Phi-Phi partial_n u_j).
The domain normal on Gamma is -nu, giving the signs in (4.1). On the outer
sphere the leading outgoing terms cancel: both fields are O(R^(-1)) and
their radial derivative minus ik times the field is O(R^(-2)), so the
integral is O(R^(-1)) and tends to zero. This proves the formula first
with the smooth traces already available for each j and then also as the
weak Sobolev pairing. Both layers remain present. QED.

### Lemma 4.2. Explicit analytic distance branch and uniform kernel bounds

Let w0=1/[16(1+z0)], v=(y-c)/f, and, for real omega in S2, set

    s(w,omega)=(omega1,sqrt(1-alpha w^2)omega2,
                               sqrt(1-w^2)omega3),
    H(w,omega,y)^2=s.s-2w s.v+w^2 v.v,
    H(0,omega,y)=1, Psi=f(H-1)/w.

The roots in s are their power-series branches at zero. Uniformly for
omega in the real sphere, y in Gamma and |w|<=w0, these functions are
holomorphic in w, including at zero, and

    |H|>=1/sqrt(2), |H+1|>=1,
    Psi(0)=-omega.(y-c), |Psi|<=6a1.                  (4.2)

The exact normalized kernels, with z=1/w, are

    K_S:=z e^(-iqz)Phi_k(X(z,omega)-y)
                   =exp(ikPsi)/(4pi f H),             (4.3)
    K_D:=z e^(-iqz)partial_nu_y Phi_k(X(z,omega)-y)
       =exp(ikPsi)/(4pi f H) [ik-w/(fH)]
                             [-(s-wv).nu_y/H].        (4.4)

They extend holomorphically, as H^(1/2)(Gamma)-valued functions, to a
neighborhood of the closed disk |w|<=w0. Their norms there are bounded
uniformly in the real omega. In particular a fixed finite constant

    C_ker=sup_(|w|<=w0,omega in S2)
                   (||K_S||H^(1/2)+||K_D||H^(-1/2))  (4.5)

is paid by the displayed elementary kernels and fixed smooth Gamma chart
norms; it is not a continued-field norm.

Proof. On |w|<=w0, ||s||<=2 and s.s=1-w^2(alpha omega2^2+omega3^2).
Since |v|<=z0,

    |H^2-1|<=|w|^2(1+z0^2)+4|w|z0
                              <1/256+1/4<1/2.

The square-root series centered at 1 therefore defines H with Re H>0,
and supplies the two lower bounds. In fact the same inequality with
|w|<=5w0/4 has upper bound 25/4096+5/16<1/2. Thus there is a strict,
common margin past the closed disk. The numerator H-1 vanishes at zero;
division by w is removable. Rationalizing it gives

    |Psi|<=f[|w|+4z0+|w|z0^2]<=6fz0=6a1,

also on a slightly larger disk. Differentiation at zero gives its stated
value. For positive real w small, rho=fH/w is precisely the positive
Euclidean distance |X(1/w,omega)-y|. This fixes the outgoing complex
bilinear distance branch, with rho=fz+Psi. It is not a Hermitian norm at
complex z. Formula (4.3) follows exactly.

Differentiating the squared distance in the source variable gives
partial_nu_y rho=-(s-wv).nu_y/H. Since
partial_rho Phi=(ik-1/rho)Phi, (4.4) follows with its negative sign.
For the source bounds note also the nonsingular identities

    partial_y_l H=-w(s_l-wv_l)/(fH),
    partial_y_l Psi=-(s_l-wv_l)/H.

All further fixed source derivatives are rational expressions with powers
of H in their denominators and bounded s,v,w in their numerators, with
only fixed powers of f^(-1). Differentiating nu adds only the fixed smooth
normal derivatives of Gamma. For example |K_S|<=sqrt(2)e^(6ka1)/(4pi f).
These formulas give uniform bounds on K_S,K_D and every fixed source-chart
derivative, using only f,z0,k and the finitely many chart and normal bounds.
In particular uniform C1 bounds give uniform H1 and hence H^(1/2) bounds
on the fixed compact surface. Cauchy's formula in w on the larger disk,
valid also for these chart derivatives, proves Banach-valued holomorphy.
The continuous inclusion into H^(-1/2) gives the second norm in (4.5).
This proves all its finiteness and uniformity claims from explicit kernels.
QED.

### Lemma 4.3. Common-radius actual radial amplitude and outgoing monodromy

Set R_*=1/w0=16(1+z0). For every j the actual normalized radial solution
has a single-valued holomorphic continuation on Omega, and

    g_j(w):=z e^(-iqz)r_j(z)

is holomorphic on a common neighborhood of |w|<=w0, including w=0, with

    |g_j(w)|<=C_G sigma_j, |w|<=w0,
    C_G=sqrt(4pi) C_ker C_src.                         (4.6)

Proof. Choose a real point omega_j maximizing |Y_j|. Its L2 normalization
implies |Y_j(omega_j)|>=1/sqrt(4pi). On the positive real tail, (4.1),
after multiplication by z e^(-iqz), says exactly

    g_j(w)=[integral_Gamma Y_j K_D(w,omega_j,.)dS
                          -<t_j,K_S(w,omega_j,.)>]/Y_j(omega_j). (4.7)

Both physical source norms were bounded in (3.7) before any continuation.
The right side of (4.7) is holomorphic on the common disk by Lemma 4.2,
and its norm is bounded by (4.6). It agrees with the actual radial solution
on a real open interval, so is its holomorphic germ near infinity. The
choice omega_j is a test evaluation of a mathematical Dirichlet mode,
not an additional physical illumination or a change to the prescribed
incident plane. No small angular value is divided by.

Equation (3.1) has holomorphic nonsingular coefficients on Omega. Its
solution and derivative continue along every compact path by successive
linear ODE disks, with uniqueness giving homotopy invariance. A large
circle enclosing [-1,1] fixes the outgoing germ and derivative because
(4.7) is already single-valued on that entire outer annulus. The Joukowski
map identifies Omega with the exterior of the unit disk, so this circle
generates its fundamental group. Every loop fixes this particular germ.
The monodromy principle therefore gives the asserted single-valued r_j.
This does not assert trivial monodromy of arbitrary solutions, or any
removability at individual radial endpoints. QED.

### Lemma 4.4. Joint compact propagation and fixed derivative bounds

On any radial compact K contained in Omega there are finite D_K,H_K>=1
such that, for all 1<=rho<=2n+1,

    |r_(n,rho)(z)|<=D_K(n+1)H_K^n, z in K.             (4.8)

Every fixed radial derivative has the analogous bound on K, with its
explicit Cauchy factor on a chosen larger compact.

Proof. Use the scaled state (r_j,S r_j'/sigma_j), whose derivative matrix
is exactly

    [0, sigma_j/S;
       (lambda_j z^2-beta_j-q^2z^4)/(sigma_j S), 0].

On paths of length <=ell in |z|<=rho0, |S|>=delta0>0, its induced l1 norm
is <=b_path sigma_j, where
b_path=(1+rho0^2+q^2rho0^4)/delta0. This uses 0<=beta_j<=lambda_j,
and sigma_j>=1. Its initial norm is <=1+C_*sigma_j by (3.6). Gronwall
along the path gives (1+C_*sigma_j)exp(b_path ell sigma_j).
From (2.2), sigma_j<=n+gamma, gamma=2+sqrt(2)q, valid for 0<=alpha<=1.
Take D_K=(1+C_*gamma)exp(b_path ell gamma), H_K=exp(b_path ell).
A finite collection of paths and endpoint disks covers K; maximize the
resulting constants. All paths stay in Omega and so have positive delta0.
Cauchy estimates on the slightly enlarged endpoint disks prove the fixed
derivative bounds. No formal radial asymptotic controls this joint limit.
QED.

## 5. Complete actual field, every fixed derivative tail and both phases

Define on Omega x Q, before making any line restriction,

    S_out(z,omega)=sum_(n>=0) sum_(rho=1)^(2n+1)
                                a_(n,rho) r_(n,rho)(z)Y_(n,rho)(omega),
    Phi(z,omega)=q d.D_alpha(z)omega,
    W(z,omega)=exp(iPhi(z,omega))-S_out(z,omega),
    F^sharp(z,omega)=overline(F(bar z,bar omega)),
    A_out=e^(-iqz)S_out.                               (5.1)

### Lemma 5.1. Full normal convergence and physical identification

W and W^sharp are holomorphic and single-valued on Omega x Q. Their
series have all fixed mixed derivatives normally convergent. On a radial
compact with constants D_K,H_K from (4.8), and angular compact with
M>=sup 2(1+||omega||), put X_K=B0 H_K M. The entire tail starting at n=J
obeys

    Tail_J<=2 C_I D_K C_S exp(a_S M+8X_K)(8X_K)^J/J!.  (5.2)

For a fixed mixed multi-index m=(m_z,m_1,m_2) in product charts, the same
tail on smaller polydisks is bounded by the right side on the enlarged
compact multiplied by m! epsilon^(-m). A finite chart cover proves the
corresponding bound on any specified compact, including all real axes.

The function

    U_tilde_E(x)=exp(ikd.c)W(z(x),omega(x))             (5.3)

is real analytic and Helmholtz on R3\Sigma and equals the actual total
field of E for the original coefficient-one exp(ikd.x) in its exterior.

Proof. The complete degree-n sum has modulus at most
2 C_I D_K C_S e^(a_S M)(n+1)^3 X_K^n/n!, including every one of its
2n+1 indices. Since (n+1)^3<=8^n,
sum_(n>=J)(8X_K)^n/n!<=e^(8X_K)(8X_K)^J/J!, proving (5.2).
Cauchy's formula in enlarged product charts gives the derivative claim.
Each separated term satisfies the real Helmholtz equation (1.2); the
normally convergent second derivatives pass it to the full sum.
At z=z0 the L2 expansion of the actual boundary plane gives
sum a_jY_j=exp(iq v0.omega). Normal convergence upgrades equality to every
point of S2. Thus W has zero trace on the whole reference wall.

By (4.6), sigma_j<=gamma(n+1), the amplitude z e^(-iqz)S_out also
converges normally including w=0, on |w|<=w0 and every angular compact,
with the bound obtained from (5.2) by D_K=C_G gamma and H_K=1.
Cauchy estimates in w and angular charts imply, uniformly for real omega,
S_out=O(1/z), (partial_z-iq)S_out=O(1/z^2), and angular derivatives
of the amplitude are bounded. The coordinate asymptotics in Lemma 3.1
give the physical Sommerfeld condition. The real analytic inverse X
establishes regularity on all R3\Sigma. Fixed exterior uniqueness
identifies (5.3) with the actual field. The prefactor restores exactly
the original plane, its phase, direction, frequency and unit coefficient.
The reflected series has the same normal convergence by conjugation.
QED.

### Lemma 5.2. Linear angular growth and the two retained phase corrections

For |z|>=R_* and every omega in Q,

    max(|A_out|,|A_out^sharp|)
              <=C_A exp(B_A(1+||omega||))/|z|,         (5.4)
    C_A=max(1,2 C_I C_G gamma C_S),
    B_A=2(a_S+8B0).

At every common zero W=W^sharp=0, put mu=d.omega and

    g=Phi-qz=qz(mu-1)
       +q d2[sqrt(z^2-alpha)-z]omega2
       +q d3[sqrt(z^2-1)-z]omega3.                    (5.5)

Then exactly

    exp(ig)=A_out, exp(-ig)=A_out^sharp.               (5.6)

Consequently |z| is bounded over each bounded angular subset of the
common zero set, and a fixed L0>0 satisfies

    |Im(qz(mu-1))|<=L0(1+||omega||).                  (5.7)

Proof. Sum the three bounds (2.5),(2.7),(4.6) including the complete
multiplicities, as in (5.2). This gives (5.4). Conjugation preserves
Omega,Q and both norms, so the bound for A_out^sharp is identical.
Because D_alpha^sharp=D_alpha and q,d are real, Phi^sharp=Phi; (5.6)
follows from the two zero equations and the full-field definition (5.1).
Taking the larger of their moduli yields

    |z| exp(|Im g|)<=C_A exp(B_A(1+||omega||))         (5.8)

when |z|>=R_*. Dropping the exponential proves local radial boundedness;
smaller z are already bounded. The sum of the two corrections in (5.5)
is bounded in modulus by q||omega||, using the operator norm in (1.1)
and Cauchy-Schwarz, not by declaring either correction zero. Taking
logarithms in (5.8), and increasing a fixed constant, gives (5.7).
For |z|<R_* bound |qz(mu-1)| directly by qR_*(1+||omega||).
For example L0=qR_*+log C_A+B_A+q is a valid fixed choice.
At alpha=0 the middle correction is exactly zero by its definition;
the last correction is still retained. For 0<alpha<1 both are retained.
QED.

## 6. The compact-cut curve theorem and the two same-line restrictions

### Lemma 6.1. Exact compact-segment curve law

Let C be a closed connected pure one-dimensional analytic subset of
C_mu x (C_z\[-1,1]). Assume that |z| is bounded on C over every bounded
mu disk, and that q>0, r0>=4 and L>=qr0 satisfy

    |Im(q(mu-1)z)|<=L(1+|mu|) on C.                   (6.1)

If C contains a point with real z>1, then z is constant on C. No proper
projection, finite global sheet number, radial graph, endpoint removability
or field trace on the segment is assumed.

This is exactly C140_PROOF.md Lemma 5.2, with its Lemma 5.1. The complete
carrying proof was read, not just its verdict. Source identifier C140,
Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f;
full path and hash in DEPENDENCIES.md; paper_id/arXiv_id not applicable.
We reconstruct its proof to expose every cut-end hypothesis here.

Proof. Over a bounded closed base disk, the closure K of the relevant
curve portion in C2 is compact, by local radial boundedness. Every added
point has z in [-1,1], since C is closed in C x Omega. If F is holomorphic
near the actual curve and continuous on K, bounds |F|<=b on the base
circle and all added segment ends imply the same bound inside. Indeed an
alleged larger value would force an interior maximum of
log|F|+epsilon(|mu|^2+|z|^2), for sufficiently small positive epsilon.
On any nonconstant local analytic branch its Laplacian is
4epsilon(|mu'|^2+|z'|^2), not identically zero. The subharmonic maximum
principle forbids that maximum. This covers vertical and ramified branches.

The local branch fact used here is C139_PROOF.md section 2.2 in its exact
scope: a proper common holomorphic zero set in a complex surface has a
closed pure one-dimensional part, with finitely many parametrized analytic
branches at each point; its connected components are closed analytic.
The construction chooses a transverse variable, fixes the root count by
a contour, obtains its monic root polynomial from contour power sums,
removes repeated factors over meromorphic germs, and makes the finite
local monodromy single-valued by a power substitution. Bounded roots then
remove at the origin. Restricting other equations retains whole branches
or only isolated points. This is local finiteness, not a global covering
assumption. Its exact source identifier is C139, section 2.2, commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path and hash are in
DEPENDENCIES.md, paper_id/arXiv_id not applicable.

For R>1 put L_R=L(R+2) and consider over |mu-1|<=R

    F_R=tanh(pi q(mu-1)z/(8L_R))/(mu-1),
    F_R(1,z)=pi qz/(8L_R).

The argument has imaginary part at most pi/8 on the curve, so there is
no tanh pole and |tanh|<=1 there. This follows from
|tanh(x+iy)|^2=(sinh^2 x+sin^2 y)/(sinh^2 x+cos^2 y).
On the base circle |F_R|<=1/R. At every added segment end |z|<=1 and
the argument has modulus <=pi qR/(8L_R)<=pi/32<1/2. Using
|tanh w|<=2|w| for |w|<=1/2, obtained from the sinh and cosh series,
gives the retained nonzero-end cost

    |F_R|<=pi q/(4L_R)<=1/R.                           (6.2)

The quotient at mu=1 is removable. Poles avoid both the actual curve and
the added ends, so F_R is continuous on K. Compact comparison applies.
Letting R tend to infinity at any fixed curve point gives
|z|<=8L/(pi q) globally on C.

Now set u(mu)=log max(1,sup{|z|:(mu,z) in C}), with empty fibers
contributing 1. This is finite, nonnegative and bounded above. Whenever
its supremum is positive it is attained outside the segment; the same
compactness for a converging sequence of base points proves upper
semicontinuity, including at empty fibers. If a harmonic h majorizes u
on a disk circle, then h>=0 inside. With H holomorphic and Re H=h,
compare F=z exp(-H(mu)) on the compact curve over the disk. Its modulus
is at most 1 on the base circle and on every added end, because |z|<=1
and h>=0 there. Compact comparison gives u<=h throughout, including the
floor 1. For harmonic h continuous only up to the circle, inward dilation
plus its uniform boundary error supplies the same comparison in the limit.
Thus u is subharmonic on the whole plane. A bounded-above subharmonic
function there is constant: any positive Laplacian mass forces logarithmic
growth of circle means, and zero mass leaves a bounded-above harmonic
function. The constant is positive because a given fiber has real z>1.

An attained fiber maximum is therefore a global maximum of |z| on C at
an actual point of Omega. The maximum modulus principle makes z equal to
that value on every local branch through it. By finite local branches,
the locus of this value is open in C as well as closed. Connectedness
extends it to all C. This proves the lemma with every finite and infinite
radial end paid, and without assigning any field value on the cut. QED.

### Lemma 6.2. Same-line common germs through a real radius are constant-radius

Fix real omega0!=+d,-d. Let u,v be a real orthonormal tangent basis to S2
there, ell_+=u+iv, ell_-=u-iv. The two complex lines through omega0 are
contained in Q and have affine parameterizations

    omega_±(mu)=omega0+ell_±(mu-d.omega0)/(d.ell_±).     (6.3)

Every nonconstant holomorphic common-zero curve germ of
W(z,omega_±(mu)), W^sharp(z,omega_±(mu)) through real z>1 has constant z.

Proof. The identities omega0.ell=ell.ell=0 put each complete line in Q.
Because d is real, d.ell_±=0 would give both d.u=d.v=0, hence
d=±omega0, excluded. Thus (6.3) is legitimate. Its norm is bounded by
A_line+B_line|mu|. Equations (5.7)-(5.8) pay both local radial boundedness
and (6.1), with one finite line-specific L, enlarged to at least 4q.
Uniformity as omega0 tends to ±d is not claimed or needed.

The same-line common zero set is proper: at mu=d.omega0 and real
z tending to infinity, |exp(iPhi)|=1 while S_out=O(1/z). It has no
two-dimensional component. The pure curve part and a closed connected
analytic component carrying the given germ exist by the local branch
construction in Lemma 6.1. Apply its compact-cut theorem to that component.
Both functions were defined on the entire product in (5.1) before being
restricted to this same line. Reflecting a restricted function would in
general switch to the conjugate line, and is not what is done here. QED.

## 7. Only the infinity-accessible fluid and its actual wall

Write G_D=R3\closure(D) and

    O_infinity=the unbounded component of G_D\Sigma,
    M=partial D.

It is the unique unbounded component, since the complement of a sufficiently
large ball is contained in G_D\Sigma and is connected. Define A_acc to be
the points x in M\Sigma for which a sufficiently small one-sided wall
chart has its whole connected exterior half-neighborhood in O_infinity.
No assertion that removing Sigma leaves G_D connected is made.

### Lemma 7.1. Nonempty relatively clopen accessible wall

A_acc is nonempty, relatively open and relatively closed in M\Sigma.
It is also open in M. If A_acc is proved contained in partial E, then
A_acc=M.

Proof. For openness, a smaller chart around any neighboring wall point
has its connected exterior half contained in the same original exterior
half-neighborhood. For relative closedness, let x_l in A_acc tend to
x in M\Sigma. Choose one wall chart at x avoiding Sigma. Its exterior
half-neighborhood is connected and lies in G_D\Sigma. For sufficiently
large l it intersects the exterior collar of x_l, hence O_infinity.
It is therefore wholly in that component, showing x in A_acc.
Since M\Sigma is open in M, A_acc is open in M as well.

For nonemptiness, Sigma lies in the plane (x-c).e3=0. The nonempty open
material D has a point off this plane. Choose v=e3 or -e3 so that some
point has positive v.(x-c). The maximum h of that linear function on
the compact closure(D) is positive and attained at a wall point x_*.
For every t>0, x_*+tv has height greater than h, hence lies outside
closure(D), and its height stays positive so it avoids Sigma. This ray
connects to infinity. Its initial portion belongs to the local exterior
half-neighborhood at x_*; that connected neighborhood consequently lies
in O_infinity. Thus x_* is accessible.

The final assertion is deliberately conditional on actual containment:
partial E is compact and has positive distance from Sigma. If
A_acc subset partial E, its closure in M cannot meet Sigma. Relative
closedness then makes A_acc closed in all M. It is a nonempty open and
closed subset of the stipulated connected full boundary M, so A_acc=M.
The containment will be proved below, before this last inference is used.
QED.

### Lemma 7.2. Actual comparison and dense accessible regular points

Equality of the stipulated complete complex far fields gives

    U_D=U_tilde_E on O_infinity.                       (7.1)

At each x in A_acc the actual exterior traces give

    U_tilde_E(x)=0, grad U_tilde_E(x)=q_D(x)nu_D(x),
    q_D=partial_nu_D U_D.                             (7.2)

Points in A_acc with q_D!=0 and omega(x)!=±d are relatively open dense
in A_acc. These assertions make no comparison in any hidden component
of G_D\Sigma.

Proof. Outside a large ball, the outgoing difference of scattered fields
has zero full far field, hence is zero by the precise Rellich implication
of Appendix F. Both total fields solve Helmholtz on O_infinity, and
unique continuation from that far open region proves (7.1). A wall chart
in the definition of A_acc avoids Sigma; U_tilde_E is analytic through
it and equals the actual smooth exterior field on its exterior side.
Taking traces and first derivatives gives (7.2), with zero tangential
derivatives from the Dirichlet condition.

The actual q_D cannot vanish on any nonempty open wall patch. If it did,
extend U_D by zero through that patch. Both interface terms in the
distributional Helmholtz equation vanish because both Cauchy traces
vanish. Interior elliptic regularity and the harmonic lift e^(kt)U_D(x)
make the extension real analytic. Vanishing on the material side forces
vanishing in a ball, then in connected G_D, contradicting the original
plane plus O(1/r). Thus {q_D!=0} is open dense on M, also in its open
subset A_acc. This is the exact local physical argument reconstructed
in C139_PROOF.md sections 3-4; it uses the actual field, including at
potential focal wall points, not an assumed value of its continuation.

Off Sigma, the inverse coordinate diffeomorphism makes omega=±d two
embedded one-dimensional coordinate curves. Their union is closed
locally off Sigma and cannot contain a two-dimensional wall patch.
Its complement is therefore relatively open dense in A_acc. Intersect
the two open dense conditions. QED.

### Lemma 7.3. The whole local complex wall, and both ruling directions

At every regular point from Lemma 7.2, a sufficiently small actual wall
patch has constant z=b>1 and W(b,omega)=0 on the entire real S2.

Proof. In real product coordinates, the differential of W at the point
is a nonzero complex scalar times a nonzero real conormal by (7.2) and
the invertible real Jacobian of X. A constant phase rotation makes
F=Re(e^(-i theta)W) have nonzero real gradient. Its real analytic zero
surface contains the smooth actual wall. Both are two-dimensional;
their implicit graphs over the common tangent plane agree locally.
The wall is consequently real analytic in this neighborhood, without a
global analyticity assumption on D.

Complexify this real graph in both of its parameters. It gives a smooth
complex two-dimensional hypersurface H in Omega x Q. On its real part
W=W^sharp=0. Fixing one real parameter and then the other, the holomorphic
identity theorem proves both vanish on H. Since dW!=0, the complex
implicit function theorem makes H exactly the local hypersurface {W=0}.
The complex coordinate Jacobian is invertible on this sufficiently small
neighborhood of the real point; no assertion about it everywhere in Q
is used.

The vectors ell_+,ell_- in (6.3) span the complex angular tangent plane.
Suppose W_z=0. Then at least one of these vectors has nonzero angular
derivative of W, because dW!=0. On Omega x that line, W=0 is locally a
curve mu=psi(z) with z nonconstant. It lies in H and hence also satisfies
W^sharp=0. Lemma 6.2 makes its z constant, a contradiction. Thus W_z!=0.
Now each of the two line restrictions yields a regular curve z=psi_±(mu).
Each is a common-zero curve, and each has constant z by Lemma 6.2.
Differentiating gives d_omega W(ell_+)=d_omega W(ell_-)=0, hence
d_omega W=0. These arguments apply at every point of a small connected
regular accessible wall patch. On its real tangents dW=W_z dz=0, so
dz=0 there and z is a constant b>1 throughout the patch.

The angular projection of this patch is an open real sphere patch,
because X is a diffeomorphism and z is constant. The real analytic
function W(b,.) vanishes on that open set and hence on connected S2.
Equivalently its holomorphic extension vanishes on connected Q by
real-form uniqueness. Only at this point has a whole confocal zero wall
been obtained. No projection of the unknown nonconfocal wall condition
onto individual modes was made. QED.

## 8. Current-coordinate full confocal exclusion, then whole material

### Lemma 8.1. No second whole confocal zero wall for the actual plane

For the full W of (5.1), two identities W(a,.)=W(b,.)=0 on S2 with
1<a<b are impossible.

Proof. On the closed shell set rho_j(z)=integral_S2 W(z,omega)Y_j dOmega.
Smoothness, (1.2), selfadjointness of A,B and (2.1) give exactly

    (S rho_j')'+(q^2z^4-lambda_jz^2+beta_j)rho_j/S=0,
    rho_j(a)=rho_j(b)=0.

Integrate against conjugate(rho_j), retaining both zero endpoints:

    integral_a^b S|rho_j'|^2
      +integral_a^b (lambda_j z^2-beta_j)|rho_j|^2/S
                =q^2 integral_a^b z^4|rho_j|^2/S.      (8.1)

Since 0<=beta_j<=lambda_j,
lambda_j z^2-beta_j>=lambda_j(a^2-1). Every coefficient with
lambda_j>q^2b^4/(a^2-1) is identically zero. Compact resolvent leaves
only finitely many indices below this threshold, with all multiplicities.
The complete basis therefore gives an exact finite representation of W
on the open shell, first in L2 and then pointwise by smoothness. This is
exact elimination after two whole zero walls, not an approximation to
the original single-wall field.

Continue the finitely many remaining rho_j by their nonsingular real
ODE to every z>1. With v_j=P^(1/4)rho_j, equation (3.4) holds. Its
potential is real and integrable on each [z1,infinity), z1>1. The energy
E_j=|v_j'|^2+q^2|v_j|^2 satisfies
|E_j'|<=|V_j|E_j/q. Gronwall bounds v_j and hence rho_j=O(1/z).
The finite sum is a smooth Helmholtz field off Sigma and is O(1/rphys)
uniformly in physical direction. No radial phase assumption is needed
for these finitely many solutions.

On z>a the original W has whole zero inner trace, the same coefficient-one
plane at infinity and an outgoing scattered part. Thus (5.3) is the
actual total field of the smaller confocal obstacle E_a by fixed forward
uniqueness. Sigma is strictly inside E_a. Both this field and the finite
continued sum solve Helmholtz on its connected actual exterior; their
equality on the open shell continues to infinity. One is p+O(1/rphys),
with |p|=1, and the other is O(1/rphys), a contradiction. This proves
the current-coordinate exclusion without importing C136 or widening the
axial statement C048(A). QED.

### Proposition 8.2. Accessible wall containment precedes whole-boundary closure

Under the equal-far-field hypothesis, D=E for 0<=alpha<1.

Proof. Every regular accessible point of Lemma 7.2 gives a whole confocal
zero trace at its radius b by Lemma 7.3. The original whole trace z=z0
already vanishes. Lemma 8.1 forces b=z0. The regular points are dense
in A_acc, and X has continuous inverse there, so

    A_acc subset partial E.                           (8.2)

Now, and only now, the positive distance between partial E and Sigma,
the relative closedness in Lemma 7.1 and the original boundary
connectedness give A_acc=M. Thus the whole boundary M is contained in
partial E. There was no need to compare fields inside a hidden fluid
component, or to assume that deleting the disk preserves connectedness.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface has an invertible tangent derivative, since both
tangent spaces have dimension two. The inverse function theorem makes
its image open, and compactness makes it closed. It is nonempty, hence
M=partial E. An invertible affine map from a sphere shows that the
complement has exactly the bounded component E and the unbounded outside.
D is disjoint from its own boundary; its intersection with either
component is both open and closed. Boundedness excludes the outside and
nonemptiness forces the inside. Therefore D=E. This last material argument
is precisely the local full-boundary closure of C139 section 6, with
the new accessible-wall step paid before it. QED.

## 9. Endpoints and the exact historical scope

### 9.1 The oblate endpoint is already included directly

For a1=a2>a3, alpha=0. The actual formulas are

    D_0(z)=diag(z,z,sqrt(z^2-1)),
    A=-Delta+q^2(1-omega3^2), B=-L_12^2,
    P=z^2(z^2-1), Sigma={y3=0,y1^2+y2^2<=f^2}.

Every computation and estimate in sections 1-8 applies with these values.
The repeated radial zero at 0 lies in the deleted cut. B need not have
compact resolvent or simple spectrum; the finite A-eigenspace construction
retains its full multiplicities. The real metric on z>=z0>1 is uniformly
nondegenerate on the fixed collar, the Green kernels have the same disk,
and the accessible wall proof uses the circular focal disk exactly as it
uses an elliptical one. No passage to alpha=0 by continuity is invoked.

<!-- END C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT -->

<!-- BEGIN COMPLETE_FORWARD_PROOF -->
# Complete author proof of the actual oblate forward theorem

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Round26, stage11a.
No fact_submit, independent verdict, or new accepted fact is claimed.
All new estimates are internal steps of this one complete result.

The accepted native fact 536348d713ad1b11 contains the earlier prolate
full-field method, including its weighted angular and full-real-inverse
proofs. Its conclusion remains prolate. Below the reusable angular
argument is reproduced for the bounded potential Q(1-eta²); the oblate
weak form, radial propagation through zero, and physical sheet/domain
arguments are derived explicitly. No oblate conclusion is obtained by
substituting a sign into the statement of that fact.

The exact C137 packet002 Lemma2 and first part of Lemma6 supply the
original full outgoing foundation used also in that accepted proof.
Section3 below states and reconstructs it in the present realization.
C142's existing actual ellipsoid field receives its original credit.
We construct the reference by our own inverse as well, so no unverified
reference or sibling estimate is a carrying premise.

Use area d omega of mass 4pi on S², inner products linear first, and
anti-duals of conjugate-linear continuous functionals. A rigid choice
of frame puts e3=d and retains the phase exp(ik d·c). Set

    q=ka, Q=q², P(xi)=1+xi², eta=omega3,
    L_j=(e_j cross omega)·grad_S, Z=L_3=partial_phi.

The L_j are global polynomial tangent fields on the complex quadric.
The letter P for the polynomial P(xi) is distinguished by its argument
from a physical disk annulus P in the statement.

## 0. Exact geometry, smoothness, and the real weak form

For real x outside K, write v=x-c, z=v·d, v_perp=v-zd, and R²=v·v.
Define

    Delta=(R²-a²)²+4a²z²,
    u=(R²-a²+sqrt(Delta))/(2a²),
    xi=sqrt(u),
    omega_perp=v_perp/[a sqrt(1+u)], eta=z/(a xi).       (0.1)

Delta>0 outside the focal rim and u>0 precisely on R³\K. The positive
roots in (0.1) therefore define a real analytic inverse on R³\K.
Indeed u is the unique positive root of

    a²u²+(a²-R²)u-z²=0,

equivalently |v_perp|²/[a²(1+u)]+z²/(a²u)=1. This identity proves
omega·omega=1 and X(xi,omega)=x, including the axes. The inverse is
global without a longitude angle. Continuity of xi extended by zero
on K follows directly from this formula. E is exactly the open ellipsoid
|v_perp|²/[a²(1+s²)]+z²/(a²s²)<1.

For xi>0 the squared metric factors in coordinates (xi,eta,phi) are

    a²(xi²+eta²)/P, a²(xi²+eta²)/(1-eta²),
    a²P(1-eta²).

The volume factor is a³(xi²+eta²). The angular identity is

    (xi²+eta²)/[P(1-eta²)]=1/(1-eta²)-1/P.

Consequently the exact physical weak energy on a confocal shell is

 a integral [ P u_xi conjugate(v_xi)
       +sum_j L_j u conjugate(L_j v)
       -P^(-1) Zu conjugate(Zv)
       -Q(xi²+eta²)u conjugate(v)] dxi d omega,        (0.2)

and the outer normal-area pairing on xi=b is

    (partial_nu u)dS=a P(b)u_xi d omega.              (0.3)

These follow by differentiation of X and extend across the axes in
smooth sphere charts. On every fixed xi interval bounded below by a
positive number the energy metric is uniformly elliptic: in particular
||grad_Su||²-P^(-1)|Zu|² >= (1-P^(-1))||grad_Su||²,
and 1-P^(-1)=xi²/P>0. None of these real ellipticity bounds is used at
xi=0. The extension there will use a regular radial ODE and separate
physical charts.

The formulas agree with the primary coordinate check DLMF30.14,
equations30.14.1,3–7. Our angular parameter in DLMF30.2 is gamma²=-q²
and its eigenvalue is our lambda. The metric and operator needed here
have been derived rather than imported as asymptotic estimates.

## 1. The fixed angular spaces and a two-sided factorial matrix bound

Let Y_(ell,m), ell>=|m|, be the area-orthonormal complex spherical harmonics,
with -Delta_S Y_(ell,m)=ell(ell+1)Y_(ell,m) and ZY_(ell,m)=imY_(ell,m).
For each m, the closed span of these harmonics is invariant under

    A_q=-Delta_S+Q(1-eta²).

Its diagonal unperturbed operator has compact resolvent. Adding the bounded nonnegative
self-adjoint multiplication Q(1-eta²) preserves self-adjointness and compact
resolvent, for example by the resolvent identity at a sufficiently negative
real point. The min-max principle applied on this fixed m space gives an
orthonormal eigenbasis Psi_(n,m), n>=|m|, with

    n(n+1)<=lambda_(n,m)<=n(n+1)+Q.                    (1.1)

Choose this basis also to diagonalize the commuting reflection eta->-eta
on each finite-dimensional eigenspace; in the m=0 sector choose it real.
No prescribed degree-parity sign or simplicity is assumed.
All m spaces together give the full L² sphere basis. There is no global
simple-spectrum assumption, and every cross-m degeneracy is retained.
The parameter q and these eigenvectors remain real-parameter objects
throughout; they are not reselected at complex shape parameters.

Write C^(m)_(ell,n)=<Psi_(n,m),Y_(ell,m)>. These matrices are unitary on
their respective sequence spaces. Multiplication by eta sends degree ell
only to ell-1 and ell+1, preserving m: the product is a degree ell+1
polynomial, and orthogonality against lower harmonics eliminates degrees
below ell-1. Its parity eliminates degree ell. Consequently V=Q(1-eta²) has bandwidth two, is nonnegative,
and has norm <=Q, independently of m. Both tail recurrences below
apply to this V, including its diagonal part.

Here is a uniform estimate which controls ROWS as well as columns. Choose
an integer R>=2 with R²>=2Q. For a unit Psi_(n,m) put

    T_r^+=||Proj_(ell>=n+r) Psi_(n,m)||_2,
    T_r^-=||Proj_(ell<=n-r) Psi_(n,m)||_2.

A projection outside ell>=|m| is empty and has norm zero. The compression
of A_q to ell>=n+r is bounded below by (n+r)(n+r+1). The compression to
ell<=n-r is bounded above by (n-r)(n-r+1)+Q. Projecting the eigen-equation
and using its bandwidth, for r>=R one obtains, whenever the lower
projection is nonempty,

    T_r^+ <= 2Q r^-2 T_(r-2)^+,
    T_r^- <= 2Q r^-2 T_(r-2)^-.                       (1.2)

Indeed both separating spectral distances are at least r(r+1)-Q>=r²/2.
The off-block multiplication has norm at most Q and only reaches the
corresponding larger tail with threshold r-2. The inverse on each
compressed tail therefore exists at the actual lambda_(n,m). These are
compression resolvents, not deletion of a tail of the equation.

For r=R+2j and r=R+1+2j, iterate (1.2) for j steps and use
(R+2h)²>=(2h)². Define an envelope on nonnegative integers by

    f_r=1                         (0<=r<R),
    f_r=(Q/2)^j/(j!)²,
        j=floor((r-R)/2)          (r>=R).

Then, for every n,ell,m in their full index ranges,

    |C^(m)_(ell,n)| <= f_(|ell-n|).                   (1.3)

The bound also covers r=R,R+1 since f_r=1 there. For every finite real t
and real s,

    K_(t,s)=f_0+2 sum_(r>=1) exp(|t|r)(1+r)^|s| f_r
            <infinity.                              (1.4)

Convergence follows by the ratio test on each of the two factorial-square
tails, with the finite head included. Since
(1+ell)/(1+n) and its reciprocal are <=1+|ell-n|, every row sum AND every
column sum of the absolute weighted matrix

    exp(t ell)(1+ell)^s C^(m)_(ell,n)
                    exp(-t n)(1+n)^(-s)

is bounded by K_(t,s). Cauchy-Schwarz with these row/column sums proves
the Schur bound on l². The same argument applies to the adjoint matrix,
with ell and n interchanged. Thus the change of basis and its inverse are
bounded, uniformly in m, for every same exponential weight t and every
same polynomial Sobolev weight s. The orthogonal sum over m has the same
bound. In particular this covers s=-1,-1/2,0,1/2,1 and both signs of t.
It does not use fixed-m asymptotics or unnormalized special functions.

We use the notation H^s_(t,q) for the coefficient norm

    ||v||_(H^s_(t,q))²=
       sum_(n>=0, |m|<=n) exp(2tn)(1+n)^(2s)|v_(n,m)|². (1.5)

The analogous spherical norm replaces n,Psi by ell,Y. Equation (1.4)
identifies these two spaces with bounded maps in both directions.

## 2. Quantitative analytic multipliers and rotations

We give the analytic estimates used later instead of assuming that an
unspecified analytic class is an algebra. Let h be holomorphic near
closure(Q_sigma), with M=sup_(Q_sigma)|h|. If sinh T<sigma and T>0, then
its degree ell spherical projection h_ell satisfies

    ||h_ell||_2 <= sqrt(4 pi(2ell+1)) M exp(-T ell).    (2.1)

For a real rotation A, the map z -> h(A R_3(z)omega), for real omega,
is holomorphic and bounded by M on |Im z|<=T. Here R_3 is rotation about
e_3 and |Im R_3(z)omega|<=sinh T. Projecting onto Y_(ell,-ell), the
real rotation identity extends by the one-variable identity theorem to
the strip. At z=iT it yields

    |<h(A·),Y_(ell,-ell)>|<=sqrt(4 pi) M exp(-T ell).

Average its square in A with normalized Haar measure. The result is
||h_ell||²/(2ell+1). For completeness, the finite-dimensional reason is
that the rotation representation on degree ell harmonics is irreducible:
the self-adjoint generators J_j=-iL_j have weights m=-ell,...,ell of
multiplicity one and raising/lowering squared factors
(ell-m)(ell+m+1), (ell+m)(ell-m+1). These follow by differentiating the
rotation commutators and sum J_j²=ell(ell+1). The nonzero adjacent factors
force any nonzero invariant subspace to contain every weight. The Haar
average of a conjugated rank-one projection therefore is scalar, and its
trace gives scalar 1/(2ell+1). This proves (2.1).

On the real sphere evaluation on degree h harmonics has norm
sqrt((2h+1)/(4 pi)): the sum of squared absolute values of an orthonormal
basis is rotation invariant, and its integral is 2h+1. Therefore

    ||h_h||_infinity <= (2h+1) M exp(-T h).             (2.2)

If a_h is any degree h harmonic, multiplication by it connects only
degrees j,ell with |j-ell|<=h. The upper bound j<=h+ell follows from
harmonic decomposition of a polynomial product. For j<ell-h, pair the
product against a degree j harmonic and move conjugate(a_h) to that
harmonic; its degree is at most h+j<ell, giving zero by orthogonality.
Each block of multiplication has L² norm <=||a_h||_infinity. Block Schur
sums, with at most 2h+1 nonzero degree blocks in each row and column, give

    ||exp(tN)(1+N)^s M_(a_h) exp(-tN)(1+N)^(-s)||
       <=(2h+1) exp(|t|h)(1+h)^|s| ||a_h||_infinity.   (2.3)

Here N denotes spherical degree and the norm is L² to L². Summing (2.3)
with (2.2), for T>|t|, gives the explicit finite majorant

    M sum_(h>=0) (2h+1)²(1+h)^|s| exp(-(T-|t|)h).     (2.4)

The spherical series for h converges uniformly, so the limit is its actual
pointwise multiplier. Thus (2.4) is a bound for the complete infinite
operator. Conjugating by the two changes of basis of section 1 proves
the same-weight multiplier bound in H^s_(t,q). No output radius is lost.

Each L_j preserves spherical degree and has norm <=ell+1 on that degree.
Together with section 1 this proves, for either sign of t,

    ||L_j v||_(H^0_(t,q)) <= C_t ||v||_(H^1_(t,q)).    (2.5)

These bounds apply to tensor coefficients by treating their finitely many
scalar components. If sigma_1<sigma_2, Cauchy's estimate along the complex
flows exp(z L_j) gives

    sup_(Q_sigma1)|L_j g| <= C_(sigma1,sigma2)||g||_sigma2. (2.6)

To justify its domain uniformly, closure(Q_sigma1) is compact, the flows
preserve omega·omega=1, and a sufficiently small complex disk of flow
times sends that compact set into Q_sigma2. Its radius depends only on
the two fixed widths. The same observation bounds any fixed number of
angular derivatives when required for real smoothness.

We also need complex angular growth for each mode. Every omega in Q_sigma
is a real rotation of cosh r e_3+i sinh r e_1 with 0<=r<asinh sigma,
because its real and imaginary parts are orthogonal and their squared
lengths differ by one. This point is obtained from e_3 by an imaginary
rotation of length r. On degree ell the norm of that rotation is <=e^(r ell),
since its self-adjoint infinitesimal generator has spectrum -ell,...,ell.
The polynomial continuation of a spherical harmonic hence obeys

    |Y_(ell,m)(omega)|
       <=sqrt((2ell+1)/(4 pi)) exp(r ell).             (2.7)

Use (1.3) and sum over ell. Factoring out sqrt(n+1)exp(r n) leaves a
convergent sum bounded by a constant times
sum_r f_r (1+r)^(1/2) exp(r asinh sigma). Consequently

    sup_(Q_sigma)|Psi_(n,m)|
       <=C_sigma sqrt(n+1) exp((asinh sigma)n).        (2.8)

The same harmonic expansion converges normally on every compact part of
the complex quadric, so Psi_(n,m) is single-valued there. Cauchy estimates
give derivative convergence in its charts. In particular it is smooth on
the complete real sphere, including the rotation axes. No polar division
or removal of poles occurs anywhere in this construction.


## 3. The complete fixed outgoing inverse and all separated modes

Fix b=s+2 and I=(s,b). Let V be the zero-inner-trace space with norm

    ||u||_V²=sum_(n,m) integral_I
                  (|u'_(n,m)|²+(n+1)²|u_(n,m)|²) dxi. (3.1)

It equals physical H¹ on this fixed shell with equivalent norms.
Indeed (0.2) has a uniformly positive metric here, and
< A_q u,u >=||grad_Su||²+Q||(1-eta²)^(1/2)u||².
Together with (1.1) this identifies the degree norm. The endpoint trace
estimate, with N=n+1, is

    N|u_(n,m)(b)|²<=C_I integral_I(|u'|²+N²|u|²).     (3.2)

Integrate the fundamental theorem over the last interval of length
min((b-s)/2,1/N), and use 2N|u u'|<=N²|u|²+|u'|².
This proves (3.2) with a uniform N constant. A right inverse at b is

    Eh=rho(xi) sum h_(n,m)e^(-N(b-xi))Psi_(n,m),

where rho is one near b and zero near s. Integration of the exponential
gives ||Eh||_V²<=C sum N|h_(n,m)|². There is the same outward lift at b
on a fixed collar. Section1 identifies these trace norms with the full
physical H^(1/2) and, by duality, H^(-1/2). All these constructions
commute with inserting an exponential angular weight.

Here is the fixed outgoing foundation in the exact scope used. For any
fixed smooth obstacle with connected exterior and any enclosing sphere
of radius R, the form integral(grad u·grad conjugate(v)-k²u conjugate(v))
minus the COMPLETE outgoing sphere DtN pairing is an isomorphism from
zero-whole-inner-trace H¹ onto its anti-dual. It constructs the actual
outgoing solution for every k>0, with no excluded interior frequency.
This is C137 packet002 Lemma2, explicitly present in the accepted proof
of native fact536348d713ad1b11; the complete needed mechanism follows.

For spherical degree ell the outgoing function is

 h_ell(z)=(-i)^(ell+1)e^(iz)/z
      sum_(j=0)^ell [(ell+j)!/(j!(ell-j)!)](i/(2z))^j.

Its positive square is

 |h_ell(z)|²=z^-2 sum_(j=0)^ell c_(ell,j)z^(-2j),
 c_(ell,j)=(2j)!(ell+j)!/[2^(2j)(j!)²(ell-j)!]>0

for real z>0. Substitution in the radial equation checks the finite
formula. Differentiating |z h_ell|² gives
S'''+4[1-ell(ell+1)/z²]S'+4ell(ell+1)S/z³=0;
coefficient comparison gives precisely the displayed c_(ell,j), with
c_(ell,0)=1. The outgoing Wronskian is z² Im(conjugate(h_ell)h'_ell)=1.
Thus the exact sphere multipliers mu_ell=k h'_ell(kR)/h_ell(kR) obey

    -(ell+1)/R<=Re mu_ell<=-1/R,
    0<Im mu_ell<=k, |mu_ell|<=(ell+1)/R+k.            (3.3)

Their full form is bounded H^(1/2)->H^(-1/2); its imaginary quadratic
form is strictly positive on every nonzero trace. For a trace f, the
full exterior series has radial factors h_ell(kr)/h_ell(kR).
The coefficient ratios
c_(ell,j-1)/c_(ell,j)<=2/[ell(ell-j+1)] imply, on each fixed
R<=r<=R1 and ell>=1,

 |h_ell(kr)/h_ell(kR)|<=(R/r)^(ell+1)e^((kR1)²/ell),
 |partial_r h_ell(kr)|<=[(ell+1)/r+k]|h_ell(kr)|.

Integration gives the complete H¹ extension bound from H^(1/2);
its conormal is the full multiplier in (3.3). On any larger sphere
this series is smooth. The outgoing Green layer of those Cauchy data
has the same harmonic coefficients by the radial Green identity;
therefore it equals the complete extension. Its compact-surface kernel
gives the Sommerfeld and full far-field expansions. This establishes
whole-series radiation without interchanging an uncontrolled modal
limit with infinity.

Adding (k²+1) times the volume L² pairing to the bounded form makes its
real part coercive by (3.3). The H¹->L² embedding on the fixed smooth
bounded region is compact: finite boundary charts give an H¹ extension
to boxes and Fourier tail truncation gives compactness. Thus subtracting
the mass is a compact perturbation of an isomorphism of index zero.
For specificity, approximating the compact operator by finite-rank K_N
with ||K-K_N||<1 factors I-K into an invertible Neumann factor and
I-L with finite-rank L. Relative to range(L) and its orthogonal
complement the latter is an upper triangular matrix with one square
finite-dimensional block and an identity block. Its injectivity is
equivalent to surjectivity and a bounded inverse.

A kernel vector has zero sphere trace by the strictly positive
imaginary form in (3.3), and zero conormal by the weak equation.
Zero extension across the sphere is a homogeneous weak Helmholtz field.
Interior regularity and analyticity make it zero on the connected
truncated exterior. Analyticity follows, for example, by observing that
e^(kt)u(x) is harmonic in four variables. This proves injectivity and
the finite inverse. The same argument proves outgoing uniqueness for
every real D_g below. Nonzero inner Dirichlet data are handled by an
H¹ lift, and the exterior solution is attached by the full sphere
operator. This proves the stated foundation with its own fixed-domain
constants, not a numerical constant transported from another geometry.

Apply it to the fixed ellipsoid xi=b. Its full outgoing Poisson
operator is denoted P_b. Define D_b h=partial_xi P_b h at b in the weak
sense. Green's formula, (0.3), and the outward lift give

    ||D_b h||_(H^(-1/2)_q)<=C_b||h||_(H^(1/2)_q).     (3.4)

Pair its conormal with a collar lift of the test trace and bound the
volume energy by the two H¹ norms. Thus (3.4) is obtained from real
physical estimates before any inward continuation.

For h=Psi_(n,m), project the actual Poisson solution at each xi onto
that angular mode. Its projection r solves

    (P r')'+[Q P-lambda_(n,m)+m²/P]r=0, r(b)=1.       (3.5)

This sign follows from (0.2): its modal angular term is
lambda-Q-m²/P, so its total zeroth-order weak coefficient is
lambda-QP-m²/P. At large xi,
|X-c|=a xi+O(xi^-1) and its unit direction is omega+O(xi^-2), with
differentiated uniform expansions. The actual complete spherical
radiation expansion gives r=O(xi^-1), (partial_xi-iq)r=O(xi^-2).
Consequently r Psi_(n,m) is an outgoing Euclidean solution with the
same boundary trace. Fixed exterior uniqueness identifies it with
P_b Psi_(n,m). This holds for every signed m and every multiplicity.

Write this actual normalized solution as r_(n,m)(xi;b) and
mu_(n,m)=r'_(n,m)(b;b). From (3.4) on a single mode,

    D_b Psi_(n,m)=mu_(n,m)Psi_(n,m),
    |mu_(n,m)|<=C_b(n+1).                            (3.6)

There is no division by an assumed complex zero-free radial function.
Normalization at b is supplied by the boundary problem itself.
For every h in H^(1/2)_q, continuity of P_b and full basis convergence
give

    P_b h=sum_(n,m)h_(n,m)r_(n,m)(xi;b)Psi_(n,m)       (3.7)

in H¹ on every fixed finite real exterior shell. Its conormal is the
complete diagonal D_b, including both infinite degree tails.

## 4. Confocal realization and the exact positive-weight inverse

On V let B_0 be (0.2) minus a P(b)<D_b u_b,v_b>. Dividing by a gives

 sum_(n,m) { integral_I[P u' conjugate(v')
          +(lambda_(n,m)-QP-m²/P)u conjugate(v)] dxi
                  -P(b)mu_(n,m)u(b)conjugate(v(b)) }. (4.1)

It is bounded V->V' by (3.2),(3.4). The WHOLE operator, including the
outer conormal-area term, is diagonal. The physical unit-normal DtN
alone is not being called diagonal.

To prove onto, choose an enclosing sphere outside xi=b. For F in V',
apply F to the restriction of a test function on the larger
zero-inner-trace H¹ space. This defines a bounded functional there.
Solve by section3. Outside b the result is homogeneous and outgoing,
so is P_b of its trace. Restrict the result to I. Extend any test in V
past b by its trace lift and use Green's identity to cancel the exterior
volume term with (0.3). This gives B_0 u=F and a finite bound
||u||_V<=M_0||F||_(V'). Conversely a kernel vector glued to its outgoing
P_b extension solves the zero-forcing larger problem and vanishes.
Thus B_0 is an isomorphism with ||B_0^-1||<=M_0.
No sign for Re D_b and no interior nonresonance premise was used.

Let W_t multiply the (n,m) coefficient by e^(tn), also on anti-dual
coefficients. For finite real t set

    V_t={u:W_tu in V}, Y_t={F:W_tF in V'},
    ||u||_(V_t)=||W_tu||_V, ||F||_(Y_t)=||W_tF||_(V').

For positive t these are genuine subspaces of V and V'. Y_t is NOT
the ordinary anti-dual of V_t, which would have the opposite weight.
For negative t use completions of finite arrays where needed.
Equation (4.1) commutes with W_t on finite arrays. Each mode and its
orthogonal complement are invariant under B_0 and its inverse by
uniqueness. Orthogonal summation of their inverse estimates and
density give

    ||B_0^-1||_(Y_t->V_t)<=M_0                       (4.2)

for every finite t>=0. This is a weighted realization of one fixed real
inverse. It does not require inversion of a large complex deformation.

## 5. Complete oblate pullback and the negative-weight dual estimate

Choose a fixed smooth cutoff chi on (0,infinity), zero near zero,
one near s, and zero on a neighborhood of b and above. Its support
can be contained in (s/2,b). For the fixed radial coordinate v put

    T_g(v,omega)=v+chi(v)g(omega), J_g=1+chi'(v)g,
    h_j=chi L_jg, h_Z=chi Zg.

If g is real and small in C¹, J_g>0 and T_g>0. The map
Phi_g(X(v,omega))=X(T_g(v,omega),omega) is a global real diffeomorphism
off K: each ray maps increasingly onto itself and the inverse is smooth
in sphere charts. It equals the identity on an open confocal ellipsoid
about K, so extends smoothly through K by the identity. It is identity
outside a compact set, sends E onto precisely D_g, and transports the
whole boundary and both material and exterior connectedness. This proves
all CB legality assertions. The cutoff and Cauchy bound (2.6) also give
||Phi_g-Id||_(C¹)<=C_S||g||_S with fixed constants.

The chain rule is
u_xi=w_v/J_g, L_ju=L_jw-h_jw_v/J_g, Zu=Zw-h_Zw_v/J_g,
and dxi=J_g dv. Substitution in (0.2) gives the complete pulled form

 a integral [ P(T_g)/J_g w_v conjugate(z_v)
  +J_g sum_j(L_jw-h_jw_v/J_g)
                         (conjugate(L_jz)-h_j conjugate(z_v)/J_g)
  -J_g/P(T_g)(Zw-h_Zw_v/J_g)
                         (conjugate(Zz)-h_Z conjugate(z_v)/J_g)
  -Q(T_g²+eta²)J_g w conjugate(z)] dv d omega.        (5.1)

The outer term is unchanged, because the map is the identity on its
whole collar. For complex g, (5.1) means holomorphic coefficient
extension: h_j,h_Z,J_g,P(T_g) in its second factors are NOT conjugated.
This is the inverse-transpose complexified geometric formula.

The complete scalar coefficient list is

 w_v conjugate(z_v):
       P(T_g)/J_g+sum_j h_j²/J_g-h_Z²/[J_g P(T_g)];
 L_jw conjugate(L_jz): J_g;
 Zw conjugate(Zz): -J_g/P(T_g);
 L_jw conjugate(z_v), w_v conjugate(L_jz): -h_j;
 Zw conjugate(z_v), w_v conjugate(Zz): +h_Z/P(T_g);
 w conjugate(z): -Q(T_g²+eta²)J_g.                  (5.2)

The physical volume a³(T_g²+eta²)J_g has canceled the Laplacian
denominator. In (5.2) the ONLY denominators are J_g and 1+T_g².
In particular the complex equation T_g²+eta²=0 introduces no inverse
coefficient in the weak operator. This is essential for a wide angular
analytic input; small real C¹ control alone would not suffice.

Fix finite t>=0 provisionally, put sigma_1=sinh(t+2), and S=sigma_1+1.
Cauchy (2.6) bounds h_j on Q_sigma1 by C||g||_S uniformly in v.
Choose epsilon_0>0 so that ||g||_S<epsilon_0 gives
|J_g-1|<1/2 and |T_g-v|<min(s/4,1/4) on I x Q_sigma1.
Since v is real and |Im T_g|<1/4, Re(1+T_g²)>15/16.
All inverse coefficients are bounded. The differences of every
coefficient in (5.2) from its g=0 value have sup norm <=C_(t,S)||g||_S
on Q_sigma1, uniformly in v. This follows by the reciprocal-difference
identity, the displayed linear and quadratic h terms, and
|eta|²<=1+sigma_1². Choose epsilon_0<=1 to absorb quadratic g terms.
The term eta²(J_g-1) is included.

The analytic multiplier bound (2.4), with T=t+1, and the two basis
changes (1.4) give, for each coefficient difference c,

    sup_v||W_(+/-t) M_c W_(+/-t)^-1||_(L²->L²)
                                     <=C_(t,S)||g||_S. (5.3)

For D equal to partial_v, any L_j, Z, or the identity, (2.5) gives

    ||W_(+/-t)D W_(+/-t)^-1||_(V->L²)<=C_t.          (5.4)

If D* is the unweighted anti-dual adjoint, exact pairing on finite
arrays gives

    W_t D* W_t^-1=(W_-t D W_-t^-1)*.                 (5.5)

Thus the negative-weight estimate in (5.4), not an unproved dual
positive-weight assertion, bounds (5.5) from L² to V'. Each term
of B_g-B_0 is D* M_c E. Multiplying these three bounded conjugations,
then summing the finite coefficient list, proves

    ||W_t(B_g-B_0)W_t^-1||_(V->V')
                                    <=A_(t,S)||g||_S. (5.6)

The factorial envelope (1.4) and multiplier sum (2.4) pay all
infinite sums. These are same-weight estimates; iterations will not
spend angular width. Every constant is known from fixed geometry,
the real inverse, and a convergent scalar majorant.

## 6. The original load, the complete inverse, and actual-field identity

On xi=b put

    p_b=exp(ik d·c)exp(iq b eta), p'_b=iq eta p_b,
    F_p(v)=a P(b)<p'_b-D_b p_b,v_b>.                  (6.1)

This is the TOTAL-field transparent load, because only U-p is outgoing.
The pullback is identity near b, so this load is independent of g.
No new illumination, angular incident derivative, or free source is
introduced. The translation phase and coefficient one are preserved.

For every finite t, p_b and p'_b are bounded and holomorphic on every
finite Q_sigma. Choose T>t+1 in (2.1), sum its entire exponential
tail with the trace polynomial factors, and use (1.4). This gives
p_b in H^(1/2)_(t,q), p'_b in H^(-1/2)_(t,q). By (3.6), D_b maps
the first to the second. The weighted trace (3.2) therefore gives

    ||F_p||_(Y_t)<=L_t<infinity.                     (6.2)

This bound is for the specified original load before solving, not for
an unknown solution trace.

If M_0 A_(t,S)||g||_S<1/2, the norm-convergent Neumann series on the
SINGLE space V_t gives

    w_g=B_g^-1 F_p, ||B_g^-1||_(Y_t->V_t)<=2M_0,
    ||w_g-w_0||_(V_t)<=2M_0² A_(t,S)L_t||g||_S.      (6.3)

For real g, w_g lies in V. Push it through Phi_g into the actual
truncated fluid, and attach outside b the field
p+P_b(w_g(b)-p_b). Values match, and (5.1),(6.1) match conormals.
Green's formula gives a homogeneous Helmholtz field with zero entire
inner trace and outgoing scattered part. Interior and smooth-boundary
regularity give the usual physical solution. The uniqueness proved
in section3 identifies it with U_(D_g) on its COMPLETE own exterior.

Set A_g=w_g(b)-p_b and h_g=A_g-A_0. They are full angular arrays, and

    ||A_g||_(H^(1/2)_(t,q))<=C_t,
    ||h_g||_(H^(1/2)_(t,q))<=C_h||g||_S.             (6.4)

Here C_t is uniform for the chosen small ball. In coefficients the
second bound means sum_(n,m)(n+1)e^(2tn)|h_(g,n,m)|²<=C_h²||g||_S².
Thus the field has been identified physically, with its full original
load, before defining any continuation inside the obstacle.

## 7. All-m radial propagation through zero and normal convergence

Now choose the finite t used in sections5–6. Let h=1/4 and
Omega={-h<Re xi<b+2, |Im xi|<h}. On its closure put

    delta=min|1+xi²|>0, Pmax=max|1+xi²|,
    ell_Omega=max|xi-b|.

In fact Re(1+xi²)>=15/16. The radial equation (3.5) has holomorphic
nonsingular coefficients on a neighborhood of this closure. Its actual
initial data (1,mu_(n,m)) at b define a single-valued holomorphic
solution there by ordinary linear ODE uniqueness; the rectangle is
simply connected. In particular zero is an ordinary point of this
equation, for EVERY azimuthal order.

For N=n+1 the state y=(r,P r'/N) satisfies exactly

 y'=[ 0                         N/P
      (lambda_(n,m)-m²/P-QP)/N     0 ] y.             (7.1)

Using |m|<=n and (1.1), the induced l¹ matrix norm is at most B N,
where B=2+2/delta+Q(1+Pmax) is a safe fixed bound. The initial state
has norm at most 1+P(b)C_b by (3.6). Gronwall on the straight segment
from b gives

    sup_(Omega)|r_(n,m)|<=C_rad exp(L_rad n),
    L_rad=B ell_Omega,
    C_rad=(1+P(b)C_b)exp(L_rad).                     (7.2)

The full term -m²/P in (7.1) is retained. No fixed-m asymptotic
or sign argument near the disk is substituted for this uniform bound.

Combine (7.2) with (2.8) on Q_1. Put L_out=L_rad+asinh(1) and choose

    t=L_out+2, sigma_1=sinh(t+2), S=sigma_1+1.        (7.3)

All are finite and fixed before g. For any A in H^(1/2)_(t,q),

 sup_(Omega x Q_1)|sum A_(n,m)r_(n,m)Psi_(n,m)|
   <=C ||A||_(H^(1/2)_(t,q))
                  [sum_(n>=0)(2n+1)e^(-2(t-L_out)n)]^(1/2). (7.4)

This is Cauchy-Schwarz after dividing each term by
sqrt(n+1)e^(tn). The complete multiplicity 2n+1 is present.
The same estimate with n>=N gives a tail tending to zero uniformly.
It proves normal absolute convergence, joint holomorphy, and all fixed
mixed derivative convergence by Cauchy estimates on smaller product
charts. This includes xi=0 and negative xi in Omega.

Define

 mathcal H_g(xi,omega)=exp(ik d·c)exp(iq xi eta)
                     +sum A_(g,n,m)r_(n,m)(xi;b)Psi_(n,m)(omega). (7.5)

Equations (6.4),(7.4) prove (S2), a uniform absolute bound as well,
and the analogous derivative bounds on smaller products. For real
b<xi<b+1 its scattered series agrees with the actual P_b A_g by
(3.7). H¹ agreement implies pointwise agreement since both sides
are continuous. Each summand solves physical Helmholtz on xi>0 by
(0.2),(3.5); normal derivative convergence passes the equation to the
sum, including the physical axes.

For real g reduce epsilon so s/2<s+g<b. The set

    {X(xi,omega):s+g(omega)<xi<b+2}

is connected: move outward at fixed omega to any fixed leaf between
sup(s+g) and b+2, then along that connected leaf. Analytic unique
continuation from b<xi<b+1 identifies (7.5) with the actual U_(D_g)
on this ENTIRE real fluid set. No inward continuation was used to
construct the physical inverse. In particular its limit on xi=s+g
is the actual zero whole-wall trace.

## 8. One common physical complex domain covering all real points off K

This section supplies a single-valued physical domain, not merely
separated-coordinate notation. For a complex point z in C³ set
v=z-c, Z=v·d, V=v-Zd, R2=v·v, and define

    D(z)=(R2-a²)²+4a² Z²,
    u(z)=(R2-a²+sqrt(D(z)))/(2a²),
    xi(z)=sqrt(u(z)),
    omega(z)=V/[a sqrt(1+u(z))]+[Z/(a xi(z))]d.       (8.1)

Start where Re D>0 and Re u>0, using the principal square roots.
Also require xi in Omega and omega in Q_1. These conditions define
an open branch domain D_br. The identity
a²u²+(a²-R2)u-Z²=0 proves omega·omega=1 there.
Since Re u>0, sqrt(1+u) is unambiguous; alternatively it is the
positive continuation of sqrt(P(xi)). Formula (8.1) has no polar
angle or division by a transverse radius. Every real point with
0<xi<b+2 belongs to this domain.

On D_br the function H_in,g=mathcal H_g(xi(z),omega(z)) is
single-valued holomorphic with the uniform difference bound (7.4).
On the component containing the real shell it solves complex
Helmholtz: the holomorphic differential expression vanishes on the
real open shell and hence identically by the several-variable
identity theorem (apply the one-variable identity theorem successively
in local real boxes). The same reasoning applies to any restriction
below. The real shell is connected, so is contained in one component.

To attach a common complex exterior, set

    R0=a sqrt(1+(b+1/2)²),
    ell=[a(b+2)-R0]/10>0.

Positivity follows from b=s+2>2. Every point of the real sphere
|x-c|=R0 has b+1/2<=xi<=sqrt(1+(b+1/2)²)<b+1.
Thus this whole sphere and a fixed collar are within the already
identified exterior and the convergent continuation.

On the larger real collar
R0+ell/2<=|x-c|<=R0+4ell, the coordinates still satisfy 0<xi<b+2.
Its compactness gives theta>0 so that its complex tube of width
2theta lies in D_br, has coordinates in smaller product subsets,
and theta<ell/2. Shrink theta if necessary for the same coordinate
and derivative controls on the sphere |x-c|=R0 and a collar of it.
All choices involve only the fixed data.

Let D_in be the connected component, containing the indicated real
points, of

    D_br intersect {|Re(z-c)|<R0+3ell, |Im z|<theta}.

It contains every real x outside K with |x-c|<R0+3ell. To see that
these real points are connected, write the radial upper bound as
xi<sqrt(((R0+3ell)/a)²-1+eta²), whose minimum is positive.
Each point can move on its confocal ray to a common sufficiently
small positive xi leaf, and that leaf is connected. D_in is
conjugation invariant because its defining conditions are and the
component contains a real set.

Let

    D_out={z:|Re(z-c)|>R0+ell, |Im z|<theta}.

For y on the sphere S_R0 and z=x+i v in D_out,

    Re((z-y)·(z-y))=|x-y|²-|v|²>ell²-theta²>0.

The principal outgoing kernel
Phi_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/(4pi sqrt((z-y)·(z-y)))
is therefore holomorphic there. Use the actual scattered Cauchy
data f_g=H_in,g-p and t_g=partial_nu(H_in,g-p) on S_R0 and define

 H_out,g(z)=p(z)+integral_(S_R0)
             [f_g(y)partial_(nu_y)Phi_k(z-y)-Phi_k(z-y)t_g(y)]dS_y. (8.2)

The sign uses the normal directed out of the ball. On the real
exterior it is exactly the actual outgoing representation, by section3
and Green's identity. Both data and their differences are bounded in
C^0 by C and C||g||_S respectively, from (7.4) and Cauchy estimates
on the fixed sphere collar. Thus (8.2) is a complete physical
representation, not an independently prescribed layer density.

The kernel and its indicated y derivative are uniformly bounded
throughout D_out. Indeed the squared root has modulus bounded away
from zero by ell²-theta²; as |x| grows its modulus grows proportionally
to |x-y|. Moreover |Im sqrt((x-y+i v)²)|<=|v|<=theta:
squaring the usual formula for the imaginary part reduces this to
((x-y)·v)²<=|x-y|²|v|². Hence its exponential is bounded by e^(k theta).
The differentiated kernel contains only fixed k, reciprocal powers
of this root, and bounded ratios of |z-y| to the root. This proves

    sup_(D_out)|H_out,g-H_out,0|<=C_out||g||_S.       (8.3)

Differentiation on compact subsets or under the compact-surface
integral proves holomorphy and the complex Helmholtz equation.

The intersection D_in intersect D_out is EXACTLY the tube-shaped set
R0+ell<|Re(z-c)|<R0+3ell, |Im z|<theta: the whole of this set
was placed in D_br by the compact collar choice and is connected,
so it lies in the chosen D_in component. This intersection is
connected and contains the real full collar. On that collar (7.5)
and (8.2) equal the same actual field. The holomorphic identity
theorem gives equality throughout the intersection.

We may therefore glue them on

    mathcal D=D_in union D_out.                     (8.4)

It is a fixed connected conjugation-invariant open set, and contains
ALL real R³\K. Formula (8.4) and the two proven sup bounds give (S1).
The gluing has been checked on the entire overlap, so no unexplained
monodromy or incompatible continuation branch is being suppressed.
On every real exterior point the glued field is the actual U_(D_g).

Every compact T subset R³\K has a positive tube radius inside this
open set by compactness; Cauchy estimates on a smaller tube give
the stated derivative bounds. This holds even when T includes the
whole material-interior region outside a prescribed neighborhood
of K. The real field is single-valued on all R³\K; no statement about
a single physical value on K has been made.

For g=0 our field is the unique actual reference field outside E.
C142 Lemma5.1 supplies a real analytic single-valued continuation
on the same connected R³\K; analytic unique continuation therefore
identifies it with H_0 there. At its oblate endpoint, C142 uses
z_old=sqrt(1+xi²), alpha=0 and
A=-Delta+q²(1-eta²), B=-L_12². Changing variable in its radial equation
gives exactly (3.5). Thus geometry, normalization, and every active
mode agree. The old exact-ellipsoid uniqueness result is not being
reproved or claimed as new.

## 9. Explicit physical face charts and uniform height estimates

Fix 0<r_-<r_+<a and its physical annulus P. Write a nearby complex
point as c+v+z d, where v·d=0, and set

    A=a²-v·v-z²,
    D=A²+4a² z²,
    B=sqrt(A+sqrt(D)),
    xi_+=sqrt(2)z/B, xi_-=-sqrt(2)z/B,
    eta_+=B/(a sqrt(2)), eta_-=-B/(a sqrt(2)),
    omega_perp=v/[a sqrt(1+xi_+²)],
    omega_+=omega_perp+eta_+d, omega_-=omega_perp+eta_-d. (9.1)

On the real annulus at z=0, A=a²-|v|²>0,
B=sqrt(2(a²-|v|²))>0. Compactness gives a complex neighborhood
mathcal F of a fixed real cylinder with y in P and |z|<=2delta_P
where all roots in (9.1) have their positive branches, the two maps
are holomorphic, and their images lie in smaller subsets of
Omega x Q_1. Take the annulus slightly enlarged first, still away
from center and rim, so subsequent Cauchy estimates have a fixed
buffer. This choice and delta_P are made independently of g.

The algebraic identity
(-A+sqrt(D))(A+sqrt(D))=4a²z² shows xi_+²=u and
omega_perp·omega_perp+eta_+²=1. Also a xi_+eta_+=z.
Thus X(xi_sign,omega_sign)=c+v+z d on both charts. These are
explicit nonsingular inverse charts even at z=0. For real z>0,
xi_+>0 and eta_+>0, so the plus chart equals the physical inverse
(8.1). For real z<0, xi_->0 and eta_-<0, so the minus chart equals
that physical inverse. The same is true when v varies over the
whole annulus; this is not a limit confined to a coordinate ray.

Define H_g^sign=mathcal H_g(xi_sign,omega_sign) on mathcal F.
They are holomorphic and agree with H_g on their respective open
real half-cylinders. The identity theorem also gives the Helmholtz
equation on each whole chart. On z=0 their coordinates are

    (0, v/a +sqrt(1-|v|²/a²)d) for the upper face,
    (0, v/a -sqrt(1-|v|²/a²)d) for the lower face.     (9.2)

This proves (S3) as the actual PHYSICAL one-sided limits of the
continuation fixed by the exterior.

The maps in (9.1) are fixed independently of g. Pulling back (7.4)
gives sup_mathcalF |H_g^sign-H_0^sign|<=C_P||g||_S.
On a slightly smaller fixed neighborhood, Cauchy's formula gives
all C^r estimates in (S4). In particular with a fixed C_(P,1),

 |[(H_g-H_0)(y+delta d)]-[(H_g^+-H_0^+)(y)]|
                    <=C_(P,1)delta||g||_S,
 |[(H_g-H_0)(y-delta d)]-[(H_g^--H_0^-)(y)]|
                    <=C_(P,1)delta||g||_S.          (9.3)

These hold uniformly for y in P and 0<delta<=delta_P. Applying
the same derivative estimate to the uniformly bounded absolute
field, or adding the fixed reference derivative bound, gives
|H_g(y±delta d)-H_g^±(y)|<=M_P delta with M_P fixed before g.

There is NO division by physical height in these bounds. The disk
rim, where A can vanish, is excluded from the fixed annulus; this
is why the chart constants remain finite down to delta=0. Their
possible deterioration as r_+ approaches a is not a hidden
delta-dependence.

The involution (xi,omega_perp,eta)->(-xi,omega_perp,-eta) leaves
X unchanged. At a disk point it exchanges the two lifts in (9.2).
The separated field need not be invariant under it. Continuing the
plus chart to negative physical heights gives its continuation
through the disk on that sheet, not generally the original lower
physical branch. We never glue these two charts together as one
field across P when their values differ.

## 10. Paying the fixed reference jump and retaining it for all perturbations

This section reproduces only the reference mechanism needed for the
jump consequence, with credit to stage11r2b round26. Its unverified
bounds and its separate zero-volume-core source theorem are not
premises. Our already proved all-mode normal convergence replaces
any additional assumption about reference tails.

For each n,m, the real radial equation (3.5) has real coefficients.
Thus its flux

    J_(n,m)=P(xi) Im(conjugate(r_(n,m))r'_(n,m))

is constant for real xi, including through zero. It is strictly
positive. To see this without an assumed special-function
normalization, integrate the actual separated exterior solution
from xi=b to a large sphere. Its imaginary flux at b is
a P(b) Im(mu_(n,m)), since ||Psi||_2=1. It equals the sphere
outgoing imaginary form, a sum of the strictly positive weights
in (3.3) times squared sphere trace coefficients. The trace is
nonzero: if it were zero then its outgoing conormal would also be
zero, and uniqueness would contradict boundary Psi at b.
Therefore J_(n,m)>0. It follows that r_(n,m)(0;b) and
r_(n,m)(s;b) are nonzero, as is r'_(n,m)(0;b).
No excluded frequency or selected nonzero low mode is involved.

At g=0, the normal series converges on xi=s and equals the actual
zero boundary value there. If p_(s,n,m) are the complete coefficients
of exp(ik d·c)exp(iq s eta), then

    A_(0,n,m) r_(n,m)(s;b)=-p_(s,n,m).               (10.1)

This follows by integrating the uniformly convergent series against
each basis mode. For m!=0 the right side is zero, so the corresponding
A_(0,n,m) is zero. This is a symmetry statement for the reference
only; the perturbed series throughout sections5–9 retains all m.

In the m=0 angular sector, reflection R:eta->-eta commutes with the
real self-adjoint A_q. Choose its orthonormal eigenbasis real and
simultaneously diagonalizing R, with signs e_n in {+1,-1}.
This is possible on every finite-dimensional eigenspace, and the
whole spectrum is retained. Its odd eigenvectors span the full
odd subspace. No need to assume an ordering parity for low modes
or simplicity across different m.

The odd component of the original wall load is
exp(ik d·c)i sin(qs eta). Parseval gives the EXACT positive mass

    sum_(e_n=-1)|p_(s,n,0)|²
       =2pi[1-sin(2qs)/(2qs)]>0.                   (10.2)

The bracket is positive because qs>0 and sin(qs eta) is not
identically zero on (-1,1). All coefficients, including any
individual zeros, remain in (10.2).

Set J(omega)=mathcal H_0(0,omega)-mathcal H_0(0,R omega).
The plane term cancels. By (10.1) and the already proved normal
convergence,

    J(omega)=-2 sum_(e_n=-1)
       p_(s,n,0)[r_(n,0)(0;b)/r_(n,0)(s;b)]Psi_(n,0)(omega). (10.3)

This is the full odd reference jump. Its coefficients equal those
of the normally convergent original sum at zero, so the potentially
small denominators in the alternate expression (10.3) introduce no
unproved summability assertion. Parseval, (10.2), and the nonzero
radial factors show ||J||_L²(S²)>0. Thus cancellation of the whole
jump is impossible. J is axisymmetric, continuous and odd in eta.
There is an eta_0 strictly between zero and one with
gamma=|J(eta_0)|>0. Its smooth derivative is bounded by some fixed
M on [eta_0/2,(1+eta_0)/2], as follows from the product-chart
Cauchy estimates at xi=0.

Choose

    h_*=min(eta_0/2,(1-eta_0)/2,gamma/[2(M+1)])>0,
    j_*=gamma/2,
    r_-=a sqrt(1-(eta_0+h_*)²),
    r_+=a sqrt(1-(eta_0-h_*)²).

If necessary decrease h_* strictly so 0<r_-<r_+<a.
The mean-value bound gives |J|>=j_* on this whole eta interval,
hence on its complete physical annulus P_*. All its quantities
are fixed reference data, obtained before g or any competitor.
This proves (S5) internally. No unverified reference estimate has
entered the theorem, and no exact-oblate uniqueness is being
counted as a new result.

Apply section9 to this fixed annulus and let C_* be its value
difference constant. With
epsilon_J<=min(epsilon,j_*/[8(C_*+1)]), the two face errors total
at most j_*/4. The perturbed face jump is at least 3j_*/4.
Let M_0^face be a fixed bound for each reference normal derivative
on the two closed half-cylinders. Choose, before g,

    delta_J=min(delta_P,j_*/[8(M_0^face+1)]).

The reference jump at opposite heights differs from its face
jump by at most 2M_0^face delta<=j_*/4. The two perturbed height
errors are at most 2C_*||g||_S<=j_*/4 uniformly down to zero.
This proves (S6) with j_*/2, in the order
reference and annulus -> constants -> epsilon_J,delta_J -> g,delta.

If an ambient H¹ function near K agreed with H_g off K, its almost
everywhere normal slices through P_* would be one-dimensional H¹
functions, hence have equal continuous one-sided values. Their
agreement with the two smooth half-chart fields would force the
two traces equal almost everywhere, contradicting the positive
jump on the whole annulus. Slicing follows by smooth approximation
in the fixed Lipschitz annular cylinder and Fubini for the function
and its weak normal derivative. For an H¹ filling with the end
values in (S6), the one-dimensional inequality gives

 |v(y,delta)-v(y,-delta)|²
      <=2delta integral_(-delta)^delta|partial_d v(y,t)|²dt.

Integrating over the annulus yields |P_*|j_*²/(8delta).
This is an obstruction to an ambient filling; no claim about
divergence of H_g's own deleted-rim energy is needed.

## 11. Complete order of choices and downstream scope

Choose b=s+2 and the cutoff; build the fixed real inverse, Poisson
operator, C_b and M_0. Then choose the radial rectangle and its
finite loss L_rad, t=L_rad+asinh(1)+2, and the finite strong
analytic width S in (7.3). The coefficient constants A_(t,S),
load constant L_t, and trace constants are now fixed independently
of g. Choose epsilon>0 less than all of:

* the Cauchy-to-real-C¹ bound required for the global Phi_g;
* the two coefficient bounds in section5, and 1;
* 1/[2M_0(A_(t,S)+1)];
* s/2 and a number ensuring s+g<b.

Use strict smaller thresholds if an equality could occur. These
are finitely many positive numbers. The separated estimates then
hold simultaneously. Choose R0,ell,theta and mathcal D from the
fixed geometry and product domain. For any prescribed annulus
choose its fixed face chart and height. These operations can be
performed before g; no norm of an unknown continuation appears
in any smallness requirement. Section10 chooses the fixed
reference annulus and further positive epsilon_J,delta_J before
any perturbation. Equivalently all constructions can be listed
and their finite minimum taken at the end.

The original g=0 field can be constructed at any chosen finite
weight using the same diagonal B_0 and original plane load.
Uniqueness in V identifies these constructions. Thus the
reference used to select the annulus does not depend on a
circular choice of an unknown perturbed trace or neighborhood.

The conclusion supplies a whole actual forward continuation,
uniform all-mode stability on one connected physical complex
domain, and both physical disk faces with uniform height control.
The positive disk capacity is neither assumed small nor removed.
No competitor enters the construction or thresholds.

A perturbed-oblate full-fiber consumer is still separate: it must
combine an accepted whole-confined-body/source theorem with the
needed known-wall/common-zero and accessible-wall reduction for
arbitrary original legal CB competitors. GM030158f23ed65c17 is
AUTHOR_UNVERIFIED and unused here. The reference C142 and native
f0504a2b98a31670 do not automatically furnish that new integrated
consumer. No new full-fiber or general CB conclusion is asserted.
The entire present result remains an author proof attempt until
a separately authorized whole verification.

<!-- END COMPLETE_FORWARD_PROOF -->

<!-- BEGIN COMPLETE_CONSUMER_PROOF -->
# Complete proof of the conditional positive-capacity-core consumer

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
The two complete earlier proofs below are internal sections of this one
proof, with local symbols and equation labels. They are reproduced in
full, including their actual source conventions and scope boundaries.
No GM proof_attempt is an accepted predecessor. The new integration
follows both modules and derives every additional geometry/competitor
step. Native predecessor: f0504a2b98a31670, parts 2 and 4 only.

<!-- BEGIN MODULE_Z_PROOF -->
# Complete author proof: confined zero-volume cores and original sources

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
This proof keeps all new steps inside one object. No unverified sibling
lemma is used as a predecessor, and no native acceptance is claimed.

The notation and quantifiers are exactly those of S.md. The C043
phase032 foundation and its compactness proof are the methodological
baseline. The changed limiting argument is proved below rather than
attributed to its Mosco theorem. Precise historical access and reading
scope appear in SOURCE_SCOPE.md.

## 1. Fixed Sobolev space and whole-wall zero extension

For an individually smooth one-sided B, an H^1 function on its exterior
has zero inner trace if and only if its extension by zero to B belongs
to H^1 across the wall. In a flattened wall chart this is the
one-dimensional H^1 slice statement: the two traces of an ambient H^1
function agree; conversely, piecewise H^1 functions with equal traces
have distributional first derivatives equal to their piecewise first
derivatives, because the interface term is their trace difference.
Integration against smooth tests, a finite partition of unity, and
the individual smooth change of coordinates give the assertion on
the whole compact wall. Thus its zero extension has gradient zero
inside B, exterior gradient outside, and the norm specified in S.md
is exactly the physical exterior H^1 norm. This is not an extension
operator for arbitrary, nonzero-trace exterior functions.

V_B is closed in H: strong H convergence implies L^2 convergence on B,
so the condition of vanishing there passes to the limit. All outer
traces are now taken from the SINGLE ball D_L. Its trace bound and
compact embedding H^1(D_L)->L^2(D_L) have constants independent of B.
One can obtain these fixed-ball statements by a finite flattening and
reflection construction at S_L, followed by the one-dimensional trace
inequality and Fourier truncation on a fixed cube. For compactness,
the squared L^2 tail above Fourier frequency N is at most N^-2 times
the squared H^1 bound. No boundary chart for a varying B occurs in
this compactness argument.

We will also use the corresponding outer zero-extension statement:
if v in H^1(D_L) has gamma v=0, extension by zero outside D_L belongs
to H^1(R^3), and its weak gradient is the zero extension of grad v.
The same trace/gluing proof at the fixed sphere establishes it.

## 2. Full outgoing sphere operator, with every harmonic degree

This subsection gives the exact fixed-frequency foundation, including
its compact remainder, rather than an estimate for a truncated problem.
Let e_lm(L omega)=Y_lm(omega)/L, where Y_lm is orthonormal for ordinary
area on S^2. Equivalent sphere Sobolev norms are

    ||phi||_{H^s(S_L)}^2
       =sum_lm (1+l(l+1)/L^2)^s |phi_lm|^2.

The outgoing solution of the radial equation in degree l is

    h_l(z)=exp(iz) sum_{j=0}^l
       i^(j-l-1) (l+j)!/[2^j j!(l-j)!] z^(-j-1).          (2.1)

Substitution into h''+2h'/z+[1-l(l+1)/z^2]h=0 gives this finite
recursion, with leading outgoing coefficient (-i)^(l+1).
For positive real z, writing h_l=j_l+i y_l, the radial equation
gives (z^2(j_l y_l'-j_l' y_l))'=0. The leading real sine and cosine
coefficients of (2.1) at infinity fix its value to one. Hence

    j_l y_l'-j_l' y_l=1/z^2,
    h_l(z)!=0,
    Im(k h_l'(kL)/h_l(kL))=1/[k L^2 |h_l(kL)|^2]>0.       (2.2)

All low degrees are included in this strict positivity statement.

To check the high-degree operator bound and compactness, reverse the
finite polynomial (2.1). For l>=1,

    h_l(z)=-i(2l-1)!! z^(-l-1) exp(iz) b_l(z),
    b_l(z)=sum_{m=0}^l (-iz)^m/m!
             product_{h=0}^{m-1} 2(l-h)/(2l-h).           (2.3)

The products are in [0,1]. Their distance from one is at most
m(m-1)/(2l), since each factor is 1-h/(2l-h), and the sum of these
h/(2l-h) is at most m(m-1)/(2l). For m>l the missing coefficient
is bounded by m^2/l. Summing m^2 Z^m/m! gives, uniformly on |z|<=Z,

    b_l(z)=exp(-iz)+O_Z(1/l).

Cauchy estimates on the disk of radius Z+1 give the same bound for
each fixed derivative on |z|<=Z. In particular, for high l,
b_l is nonzero there and b_l'/b_l=-i+O_Z(1/l). Therefore

    t_l=-(l+1)/L+k(i+b_l'(kL)/b_l(kL)),
    t_l+(l+1)/L=O_{k,L}(1/l).                            (2.4)

Together with the finite nonzero low denominators, this proves that
T_k is bounded H^(1/2)->H^(-1/2). Define the static operator T_0 by
the multiplier -(l+1)/L. Then R_k=T_k-T_0 is compact between these
trace spaces: truncation through degree N is finite rank, and (2.4)
bounds the norm of its omitted tail by C/(N+1)^2.

For clarity, the exact outgoing realization of boundary trace phi is

    E_k phi(t omega)=sum_lm phi_lm h_l(kt)/h_l(kL)
                                      Y_lm(omega)/L,   t>L.   (2.5)

On any fixed annulus, (2.3) bounds the high-degree ratios by
C(L/t)^(l+1), and their first radial derivatives by that expression
times C(l+1). Integrating the squared radial/tangential terms up to
the sphere gives a bound by C sum_lm(l+1)|phi_lm|^2; low degrees are
finite in number. Consequently the partial sums converge in H^1 on
bounded exterior annuli up to S_L, with trace phi and conormal T_k phi.
Away from the sphere the same estimates give every fixed derivative.
They represent the outgoing solution; alternatively Green representation
on a slightly larger sphere gives its usual outgoing asymptotic.

These formulas also prove the only Rellich implication used below.
An outgoing homogeneous solution outside a sphere has an expansion
s(t omega)=sum_lm a_lm h_l(kt)Y_lm(omega). In FF4 normalization its
coefficient of Y_lm in F is exactly
4pi(-i)^(l+1)a_lm/k. In (2.5), a_lm=phi_lm/[L h_l(kL)].
Zero complete far field forces EVERY coefficient to vanish, hence
the field vanishes outside the sphere. Analytic unique continuation
then propagates equality wherever the relevant common domain is
connected. No finite collection of moments is substituted for FF4.

## 3. A fixed coercive form and the complete compact remainder

Define on the full H, before choosing any B,

    a_0(u,v)=integral_D_L grad u dot grad conjugate(v)
                    -<T_0 gamma u,gamma v>,
    c(u,v)=-k^2 integral_D_L u conjugate(v)
                    -<R_k gamma u,gamma v>.

Then a=a_0+c, and

    a_0(v,v)=||grad v||_2^2
                 +sum_lm (l+1)/L |(gamma v)_lm|^2.       (3.1)

This positive Hermitian form is equivalent to the H norm. For the
lower bound, a contrary sequence with H norm one and a_0 energy
tending to zero has a strongly L^2 convergent subsequence and weakly
H^1 convergent limit. Its gradient is zero, so it is constant on the
ball. Its trace is zero, because (3.1) controls the L^2 sphere trace
and the trace map is weakly continuous. The constant is zero. Strong
L^2 convergence and the vanishing gradients contradict H norm one.
The upper bound is the fixed trace theorem. Thus, for fixed c_0>0,

    a_0(v,v)>=c_0 ||v||_H^2.                             (3.2)

The operator C:H->H' associated with c is compact: its volume part
factors through the compact embedding into L^2, and its boundary
part is gamma' R_k gamma with R_k compact by (2.4).

One obtains the full fixed Gårding estimate

    Re a(v,v)>= (c_0/2)||v||_H^2-C_G||v||_{L^2(D_L)}^2,  v in H. (3.3)

Here is a justification that its constants are independent of V_B.
For each eta>0, compactness of C implies
|c(v,v)|<=eta||v||_H^2+C_eta||v||_2^2. If this failed, homogeneous
normalization would give H-unit vectors with L^2 norms tending to
zero and |c(v,v)|>eta. Their weak H limit is zero, so compactness
gives Cv->0 in H', a contradiction. Take eta=c_0/2 in (3.2).
This proves (3.3) on the ambient ball itself. Every V_B inherits it.

Restriction of a_0 to any closed V_B is coercive. Its Riesz operator
is an isomorphism; composition of A_B with its inverse is identity
plus compact on V_B. Such an operator is Fredholm of index zero:
finite-rank approximation of the compact operator gives index zero,
and the usual approximate-null-vector compactness argument gives
closed range and a finite-dimensional kernel and cokernel. Thus
injectivity of A_B will also give surjectivity onto its ENTIRE anti-dual.

## 4. Individual injectivity and the exact original-p load

Suppose v in V_B and a(v,w)=0 for every w in V_B. Taking w=v and
using (2.2) yields

    0=-Im a(v,v)=sum_lm Im t_l |(gamma v)_lm|^2.

All summands are nonnegative, and every coefficient Im t_l is strictly
positive. Hence gamma v=0. Extend v by zero outside D_L, calling the
result v^0. Section 1 makes it an ambient H^1 function. For any
psi in C_c^infinity(G_B), its restriction to D_L is in V_B.
The variational equation and T_k gamma v=0 give

    integral_R3 (grad v^0 dot grad conjugate(psi)
                             -k^2 v^0 conjugate(psi))=0.

This also treats tests crossing S_L: it proves the zero exterior
extension glues with the correct conormal, rather than inferring
a Cauchy condition from zero trace alone. Thus v^0 solves Helmholtz
on connected G_B and vanishes on the open region outside D_L.

The constant-coefficient unique continuation used here has a direct
analytic basis. If (Delta+k^2)w=0 distributionally, exp(kt)w(x)
is weakly harmonic in one more real variable. Interior harmonic
regularity and mean-value derivative estimates make it real analytic.
Its restriction w is real analytic, and the identity theorem along
overlapping balls propagates a zero open set throughout a connected
domain. Apply this to v^0. It is zero on G_B and already zero inside
B. The smooth wall has measure zero, so v=0 in H. Section 3 now
proves that A_B is an isomorphism, including at every interior resonance.

For the actual total field, whole-wall zero trace removes the inner
boundary term when testing against V_B. On S_L its scattered part
satisfies partial_r(U_B-p)=T_k(gamma U_B-gamma p). Green's formula
therefore gives exactly

    a(u_B,v)=<partial_r p-T_k gamma p,gamma v>=ell_p(v),
                                                        v in V_B. (4.1)

Conversely, the solution of (4.1) has the homogeneous interior-fluid
equation and whole inner zero trace. Formula (2.5) applied to its
outer trace minus gamma p glues its scattered part to an outgoing
exterior solution with the same conormal; the load in (4.1) is exactly
what pays this gluing. Individual uniqueness identifies it as U_B.
Thus no auxiliary incident field or arbitrary source density enters.

## 5. Uniformity under one-sided confinement: the new step

Assume (U) is false. By individual invertibility, there are positive
epsilon_j tending to zero and admissible B_j with
closure(B_j) contained in N_epsilon_j(K), and w_j in V_B_j such that

    ||w_j||_H=1,
    rho_j:=||a(w_j,.)||_{V_B_j'} ->0.                     (5.1)

For example, choose inverse norms tending to infinity in each of
the neighborhoods with epsilon<=1/j and normalize the corresponding
solutions. We may assume all obstacles lie in D_r. A subsequence has

    w_j weakly ->w in H,
    w_j strongly ->w in L^2(D_L).                        (5.2)

We do NOT put w in a capacitary Dirichlet space at K.

Self-testing (5.1) gives |a(w_j,w_j)|<=rho_j. Its imaginary part
is precisely the full outgoing quadratic form:

    0<=sum_lm Im t_l |(gamma w_j)_lm|^2<=rho_j.           (5.3)

For each FIXED l,m, weak trace convergence in H^(1/2) gives convergence
of that coefficient to (gamma w)_lm. Its strictly positive weight
in (5.3) forces the limit coefficient to vanish. Every coefficient
of gamma w is therefore zero. This argument does not claim a
uniform positive lower bound for Im t_l over high degrees, and it
does not exchange an uncontrolled infinite sum with a limit.

Let w^0 be the zero extension of w outside D_L. It belongs to
H^1(R^3) by gamma w=0. Fix any psi in C_c^infinity(R^3\K).
Its compact support has positive distance from K. Therefore
v=psi|D_L belongs to V_B_j for all sufficiently large j, regardless
of whether B_j contains K or of how B_j meets other confined sets.
The fixed norm ||v||_H and (5.1) give a(w_j,v)->0; weak continuity
in the first entry gives a(w,v)=0. Because gamma w=0,

    integral_R3 (grad w^0 dot grad conjugate(psi)
                             -k^2 w^0 conjugate(psi))=0. (5.4)

Equation (5.4) includes sphere-crossing tests, so the complete outer
conormal gluing is paid. It says that w^0 solves Helmholtz on all
of G_K. That fixed domain is connected, and w^0 is zero on its
open exterior portion. The analytic continuation argument in
Section 4 gives w^0=0 on G_K. Finally |K|=0 implies w^0=0 almost
everywhere on R^3, so w=0 as an H^1 vector.

By (5.2), ||w_j||_2->0. Apply the full, fixed Gårding estimate (3.3)
and the self-test bound in (5.1):

    c_0/2 <= Re a(w_j,w_j)+C_G||w_j||_2^2 ->0,

a contradiction. Equivalently, the compact remainder c(w_j,w_j)
vanishes and would force a_0(w_j,w_j)->0. This is the step that
rules out concentration of gradient energy after the weak limit
has vanished. Vanishing outside K or small volume alone would not
pay it.

The negation argument proves there is ONE epsilon_0 and ONE M
working for EVERY confined admissible B. Shrink epsilon_0 if
needed to keep its closed neighborhood inside D_r. Inverse norms
and all intermediate constants use only k,K,r,L. No reference A,
direction d, matching data, limiting space, or unknown response
appears in this choice. This proves (U).

## 6. Actual response and the full original normal-source budget

The fixed smooth plane and fixed sphere trace theorem make ell_p
an element of H'. Restriction to V_B cannot increase its anti-dual
norm. Applying (U) to the ACTUAL equation (4.1) proves (P) with
its original, unnormalized amplitude.

To check the source and its sign, take a smooth compactly supported
test phi. Integrate on G_B, where its outward normal at the inner
wall is -nu_B. Green's formula and U_B=0 on the whole wall give

    <(Delta+k^2)u_B,phi>
       = integral_partial B (partial_nu_B U_B) conjugate(phi) dS. (6.1)

The zero extension solves Helmholtz away from that wall, so this
is the ENTIRE supported distribution. It is not only an exposed
patch or one component of the wall. No normalization changes it.

Since chi equals one on a neighborhood of every such wall, for an
arbitrary phi in H^1(R^3) the source is paired by

    <T_B,phi>=-integral_D_L grad u_B dot grad conjugate(chi phi)
                         +k^2 integral_D_L u_B conjugate(chi phi).

Cauchy-Schwarz and the multiplier norm give

    |<T_B,phi>| <= (1+k^2) C_chi ||u_B||_H ||phi||_{H^1(R^3)}.

Combining with (P) proves (S). In particular all source bounds
are obtained before selecting any hypothetical matching B.

For a confined sequence with epsilon_j->0, any weak H^1 subsequential
limit of its actual u_B_j solves Helmholtz off K, because every fixed
compact interior test there is eventually admissible in (4.1).
The corresponding weak H^(-1) source cluster is supported on K:
tests a positive distance from K eventually miss every complete
wall. Nothing here makes that source zero, identifies a capacity
trace on K, or proves strong gradient or source convergence.

## 7. Complete consumer for an independently known reference continuation

Assume (C1)-(C2) and suppose no positive epsilon_A gives (C).
Choose epsilon_j->0, eventually below epsilon_0 and below half
dist(K,R^3\A), and legal CB B_j with closure(B_j) contained in
N_epsilon_j(K) and F_B_j=F_A. All these are the actual fields for
the SAME coefficient-one p. Then closure(B_j) is compactly contained
in A. The uniform estimate gives an H^1(D_L)-bounded sequence
u_j=u_B_j, so after extraction u_j weakly converges to some u in H
and strongly in L^2(D_L).

For any phi in C_c^infinity(D_L\K), the test belongs to V_B_j
eventually, and its sphere trace is zero. Equation (4.1) gives

    integral_D_L (grad u dot grad conjugate(phi)
                                 -k^2 u conjugate(phi))=0. (7.1)

Thus u solves Helmholtz on the WHOLE D_L\K. Every compact region
there is genuinely fluid for B_j at sufficiently large j. Equation
(7.1) therefore retains all limiting regions; it does not compare
the two fields in an inaccessible finite-j common-fluid component.

The far-field equality, the outgoing nature of s_B_j-s_A, and
Section 2 give U_B_j=U_A outside a sufficiently large sphere.
Since G_A is connected and contained in G_B_j, unique continuation
gives this equality on all of G_A. In particular it holds on a
FIXED open collar inside S_L. Its weak limit there is U_A, so
u=U_A on that collar.

Glue u in D_L to U_A outside D_L. The two functions coincide
in a collar, so the glued function v is in H^1_loc(R^3) and solves
Helmholtz on all of G_K by (7.1) and the actual exterior equation.
It equals H_A on a nonempty exterior open set by (C1). Both are
single-valued Helmholtz solutions on connected G_K. Therefore

    v=H_A on G_K.                                       (7.2)

But u=v|D_L is an H^1(D_L) extension of H_A across K, contradicting
(C2). This establishes the positive epsilon_A in (C), independent
of the unknown B. Shrinking it gives the stated containment in A.

The whole original source accounting is consistent with this
argument. The fixed cutoff formula in Section 6 gives weak
H^(-1)(R^3) convergence T_B_j ->(Delta+k^2)v, with support of that
limit contained in K. The reference source remains
T_A=(partial_nu_A U_A)dS_partial A. For every finite j,

    T_B_j-T_A=(Delta+k^2)(u_B_j-u_A).

No wall source is removed. If one uses the shell notation, nesting
and the full G_A comparison give exactly
u_B_j-u_A=1_(A\closure(B_j))u_B_j. These are the old full-shell
identities, not a new mass/mask or strong two-source result. The
contradiction here is the nonexistent ambient H^1 extension (7.2),
not an unsupported assertion that the limiting source on K vanishes.

For the weaker fixed-domain version stated in S.md, the same
bounded sequence and (7.1) apply. On the fixed outer seed Q it
equals U_A by the far-field comparison. Thus u-H_A solves Helmholtz
on connected Omega and vanishes on Q; it vanishes on all Omega.
Since O\K is contained in Omega, u|O supplies the forbidden H^1(O)
extension. This proves that variant without assigning H_A anywhere
outside its independently supplied domain.

## 8. What the independent continuation premise must actually supply

Only H^1_loc regularity OFF K and a distributional homogeneous
equation on the complete specified continuation domain are needed;
elliptic regularity then supplies analyticity and unique continuation.
Equality on a nonempty fixed open physical seed is sufficient when
the domain is connected. A local wall germ or an exterior-only
function, without extension to the punctured neighborhood where
nonextendibility is asserted, is insufficient. Monodromy or omitted
fluid cannot be hidden in the phrase "continuation".

Condition (C2) is a separate assertion about this known reference
field. It could be certified, for example, by divergent local
H^1 energy off K. It could also follow from a nonzero jump of two
well-defined one-sided traces across a smooth open patch of K:
an ambient H^1 function has a single trace there by Section 1.
The latter obstruction need not be described as divergent energy
on the punctured domain. Neither certificate is supplied for a
new physical reference family in this round.

The uniform bound is compatible with the previously identified
failure of one-sided confinement to select V_K. Small balls near
one point of a positive-capacity disk and whole-disk approximations
need not have the same response; a common finite bound does not
claim they do. Similarly, W for the exterior of a smooth reference
is not W for a screen exterior. Neither W occurs in the present proof.

The connectedness of R^3\K is used exactly in (5.4) to reach all
of that fixed domain from the exterior zero set. Zero volume is
used only after that propagation to kill the ambient weak vector.
The compact Gårding remainder then excludes concentrated energy.
These are separate steps; none is replaced by small capacity.

C142's precise relevant original theorem is Lemma 5.1, equations
(5.2)-(5.3): its full normally convergent W on
(C\[-1,1]) times Q, Q={omega in C^3:omega dot omega=1}, gives the
actual original-p field on R^3\Sigma through its real coordinate
inverse. For a1>a3 and 0<=alpha<1,

    f=sqrt(a1^2-a3^2), alpha=(a1^2-a2^2)/f^2,
    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1},
    y_i=(x-c) dot e_i.

This is a compact zero-volume focal disk with connected complement;
the alpha=0 case is the circular oblate disk. The original domain
record explicitly assigns no value on Sigma and does not assert
that it is the smallest singular set. Lemma 5.1 and the inspected
original review do not establish failure of ambient H^1 extension.
Their off-disk normal convergence is only on compact subsets away
from the cut, which supplies no such boundary conclusion. Thus they
provide (C1) for those exact references, but not the further input
(C2) needed for THIS consumer. Exact C142 reference uniqueness is
already proved by its separate rigidity/whole-wall mechanism and
is not reproved or advertised as a consequence here.

The new uniform estimate removes the independent possible blow-up
of arbitrary confined inner responses. It supplies a complete
conditional core consumer with a fixed known-reference hypothesis.
It does not yet supply a new unconditional strong-analytic perturbed
oblate/triaxial family, select a limiting screen field, or settle
general CB. The prolate focal segment is already handled by the
earlier absolute-small-capacity route. R019's actual disconnected
material examples remain intact: this argument neither removes
their remote original sources nor asserts exclusion without the
fixed confinement and independent nonextension premises.
<!-- END MODULE_Z_PROOF -->

<!-- BEGIN MODULE_O_PROOF -->
# Complete author proof: the original-plane oblate focal-disk jump

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
All new steps below belong to this one proof; no unverified partial
result or previous worker packet is adopted as a predecessor.

## 0. Exact historical input and what is newly proved

The reference and its field are exactly those in S.md, with \(k,d\)
fixed first. We use the following portions of the reviewed original
C142, fixed commit f4788f132341cad3e94de5e98ab789add29b72bb,
paper_id local-C142, PROOF.md sections 1–5 and 9.1:

* At the oblate endpoint \(\alpha=0\), its physical coordinates are
  \(x=c+a\operatorname{diag}(z,z,\sqrt{z^2-1})\omega\), \(z>1\),
  \(\omega\in\mathbb S^2\). They cover \(\mathbb R^3\setminus K\).
  Its commuting angular operators are
  \(A=-\Delta_{\mathbb S^2}+q^2(1-\omega_3^2)\) and
  \(B=-L_{12}^2\), on the entire sphere space, including all
  multiplicities and both physical axes.
* For joint eigenvalues \(\lambda,\beta\), the outgoing solution
  \(R^+(z)\sim e^{iqz}/z\), with its differentiated asymptotic,
  solves
  \[
   z^2(z^2-1)R''+(2z^3-z)R'
       +(q^2z^4-\lambda z^2+\beta)R=0.                 \tag{17}
  \]
  Its flux is
  \(z\sqrt{z^2-1}\operatorname{Im}(\overline R R')=q\).
  Normalization by \(R^+(z_0)\) is legitimate on every real \(z_0>1\).
* For \(r=R^+/R^+(z_0)\), Lemma 3.2 gives a finite fixed-domain
  constant \(C_*\ge1\), independent of the angular mode, such that
  \[
   z_0\sqrt{z_0^2-1}|r_z(z_0)|\le C_*(1+\lambda).     \tag{18}
  \]
  It is paid by the actual exterior Dirichlet inverse, a fixed collar
  lift, the exact normal/area pairing, and the full physical trace
  norms. It is not defined by an unknown continued-field norm.
  Applying this same estimate in the dimensionless physical variable
  \((x-c)/a\) lets \(C_*\) be chosen as a function of \(q,s\) alone:
  the reference semiaxes become \(\sqrt{1+s^2},\sqrt{1+s^2},s\) and
  the wave number in those coordinates is \(q\). This is a rescaling
  of the same boundary-value problem, not new illumination data.
* Lemma 5.1 identifies the complete normally convergent series
  \(e^{ikd\cdot c}[e^{iqd\cdot D_0(z)\omega}
       -\sum_j a_jr_j(z)Y_j(\omega)]\), where
  \(a_j=\int_{\mathbb S^2}e^{iqd\cdot D_0(z_0)\omega}Y_j\),
  with the actual coefficient-one total field on the full exterior
  and its single-valued continuation off \(K\). Its continuation is
  a real physical field, not a selected single separated solution.

These are historical analytic inputs, not a new C142 uniqueness claim.
The actual original review is correct with no errors or gaps, run
20261015T174455Z_bf98fee39a42. SOURCE_SCOPE.md gives the original
paths, hashes, actual reading ranges, and source/review distinction.

The fixed-domain foundation behind (18) is C048 Appendix F, fixed
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, paper_id local-C048.
Its complete used statement is: for a fixed bounded smooth obstacle
with connected exterior and an enclosing sphere, the Helmholtz
variational form with exact outgoing spherical Dirichlet-to-Neumann
map is an isomorphism on the space with zero whole inner trace, for
every real \(k>0\). It yields the unique outgoing Dirichlet solution,
the usual local Sobolev bounds, smooth traces for smooth data, and
the full-far-field Rellich implication. The original Appendix F was
read, including the coercive comparison, compact perturbation, and
strict positive outgoing flux. It supplies neither a disk jump nor
an oblate nonextension statement.

The new transition is to the regular radial coordinate
\(\xi=\sqrt{z^2-1}\) and the two physical disk faces. Compact
convergence away from C142's cut does not give convergence at those
faces. Sections 3–5 below pay that transition and prove nonvanishing
for the entire fixed-parameter family.

## 1. The actual axial sector, without deleting any active mode

Take \(e_3=d\). This chooses the orientation of the already prescribed
symmetry axis; it does not change the incident wave. Put
\(z_0=\sqrt{1+s^2}\), \(z=\sqrt{1+\xi^2}\), and
\(\eta=\omega_3\). The C142 plane is exactly
\[
 e^{ikd\cdot c}e^{iq\xi\eta}.                          \tag{19}
\]
In particular its whole-wall angular loading is \(e^{it\eta}\).

The circle of rotations around \(d\) commutes with the angular
operator. The \(B=0\) subspace consists precisely of the functions
independent of longitude. On it, under the isometry
\(S(\eta)\mapsto Y(\omega)=S(\omega_3)/\sqrt{2\pi}\), the
operator \(A\) is exactly (3). The projection of the plane onto every
nonzero longitude order is zero, by integration in \(\phi\). Thus
its C142 expansion has all and only the \(B=0\) coefficients; no
physical active azimuthal mode has been truncated. A basis change
inside a repeated full-sphere joint eigenspace leaves the projection
sum unchanged. In this sector
\[
 Y_n=S_n/\sqrt{2\pi},\quad \lambda_n=\Lambda_n,
 \quad \beta_n^{\rm joint}=0,\quad
 a_n^{\rm C142}=\sqrt{2\pi}\,b_n.                     \tag{20}
\]
The symbol \(\beta_n^{\rm joint}\) in (20) is unrelated to the
positive bound \(\beta_N\) of S.md.

Changing variables in (17), with joint value zero, gives (4).
Indeed
\[
 r_z=(z/\xi)r_\xi,\qquad
 r_{zz}=(z^2/\xi^2)r_{\xi\xi}-r_\xi/\xi^3.
\]
After dividing (17) by \(z^2\), the second-derivative term is
\((z^2-1)r_{zz}\), and the first-derivative term is
\((2z-z^{-1})r_z\). Their sum is
\((1+\xi^2)r_{\xi\xi}+2\xi r_\xi\). This proves the stated
regular radial equation, including its sign and constant shift.

Equivalently, the metric of (2) gives, for axisymmetric fields,
\[
 a^2(\xi^2+\eta^2)(\Delta+k^2)
 =\partial_\xi((1+\xi^2)\partial_\xi)
  +\partial_\eta((1-\eta^2)\partial_\eta)
  +q^2(\xi^2+\eta^2).                                 \tag{21}
\]
The difference between \(q^2\xi^2\) and \(q^2(1+\xi^2)\) in the
radial equation is accounted for by the \(q^2(1-\eta^2)\) convention
in (3). No prolate equation or sign of the spheroidal parameter has
been transferred without this check.

## 2. Real parity and the full plane's factorial loading

Here are the spectral details and estimates used at the disk. They
also make the normalization in (20) explicit.

On the axisymmetric sphere subspace, the nonnegative form of (3) is
the Legendre form plus a bounded real multiplication operator
\(V(\eta)=q^2(1-\eta^2)\), with \(0\le V\le q^2\). The normalized
Legendre polynomials
\(L_\ell=\sqrt{(2\ell+1)/2}\,P_\ell\) give a complete orthonormal
basis with unperturbed eigenvalues \(\ell(\ell+1)\). Their
completeness follows from polynomial density and Gram–Schmidt, or
from the restricted spherical-harmonic construction in C142.
The corresponding form unit ball has squared \(L^2\) tail at most
\([L(L+1)]^{-1}\) times its energy above degree \(L\). Finite-head
compactness and the bounded potential give a compact resolvent.
The real selfadjoint spectral construction gives a complete real
basis; min–max gives
\[
 n(n+1)\le\Lambda_n\le n(n+1)+q^2.                    \tag{22}
\]
Eigenfunctions are smooth invariant functions on the whole sphere,
by fixed-chart elliptic regularity. In the variable \(\eta\) they
and their derivatives extend to \(\eta=\pm1\): in a polar chart a
smooth rotation-invariant function is a smooth function of the
squared transverse radius, which is a smooth local coordinate
equivalent to \(1\mp\eta\).

If two such eigenfunctions have the same eigenvalue, their weighted
Wronskian \((1-\eta^2)(S T'-S'T)\) is constant. It tends to zero at
an endpoint by this smoothness, so the constant is zero. At any
interior point where one solution is nonzero, the other is a scalar
multiple, and ODE uniqueness extends this dependence. Thus every
axisymmetric eigenvalue is simple, even when other longitude orders
share a full-sphere eigenvalue.

Reflection \(\eta\mapsto-\eta\) commutes with (3), so simplicity
makes its action on each real eigenline either (+1) or (-1).
Consider the bounded perturbation \(u(1-\eta^2)\), \(0\le u\le q^2\).
The min–max eigenvalues are Lipschitz in \(u\), and simple eigenlines
are locally continuous: a small circle around an isolated eigenvalue
defines its projection by the resolvent integral, and the resolvent
varies continuously by its Neumann series under a small bounded
perturbation. This rank-one projection provides a continuous local
unit eigenvector. Its reflection sign is continuous and takes only
the two values \(\pm1\), hence is constant. At \(u=0\) it is the
Legendre sign \((-1)^n\). The sign is therefore \((-1)^n\) for all
real \(q\), proving the exact parity used below, including low modes.

For explicit bounds put
\[
 N_0=\max\{2,\lceil q^2\rceil+2\},\qquad
 B_I=e^{t+q^2},\qquad
 C_I=\sqrt2e^t[1+e^t\max(1,t)]+\sqrt2 N_0!.           \tag{23}
\]
We verify the first estimate in (10), using the same compressed
spectral method as C142 Lemmas 2.1–2.3. Multiplication by \(V\) has
Legendre degree bandwidth two: multiply by \(\eta\) twice using the
three-term recurrence. Its operator norm is at most \(q^2\).
Let \(E_j=\|\Pi_{\le j}S_n\|_2\). The compression of the angular
operator to degrees at most \(j\) has spectrum at most
\(j(j+1)+q^2\). Projecting the eigen-equation and inverting that
finite compression, when its gap is positive, gives
\[
 E_j\le \frac{q^2 E_{j+2}}
                   {\Lambda_n-j(j+1)-q^2}.
\]
For \(n\ge N_0\), \(j=n-2r\ge0\), the denominator is at least
\(2r(2n-2r+1)-q^2\ge nr\). Iterating yields
\[
 E_{n-2r}\le (q^2/n)^r/r!,\qquad
 0\le r\le\lfloor n/2\rfloor.                        \tag{24}
\]

The coefficient of \(e^{it\eta}\) in degree \(\ell\) has modulus
at most \(\sqrt2e^t t^\ell/\ell!\): subtract its Taylor polynomial
of degree \(\ell-1\), orthogonal to \(L_\ell\), and bound the
remainder in \(L^2(-1,1)\). Exact parity removes the other degrees
from \(S_n\). By (24) the contribution through degree \(n\), divided
by \(\sqrt2e^t\), is bounded by
\[
 \sum_{r=0}^{\lfloor n/2\rfloor}
 \frac{(q^2/n)^r t^{n-2r}}{r!(n-2r)!}
 =[v^n]\exp(tv+q^2v^2/n)
 \le n^{-n}e^{(t+q^2)n}\le B_I^n/n!.                 \tag{25}
\]
The coefficient bound follows by evaluating the nonnegative
generating series at \(v=n\). The degrees above \(n\), using each
coefficient of the unit vector \(S_n\) bounded by one, contribute at
most
\(\sqrt2e^{2t}t^{n+1}/(n+1)!\), which is bounded by
\(\sqrt2e^{2t}\max(1,t)B_I^n/n!\), since \(t\le B_I\).
For \(n<N_0\), use \(|b_n|\le\sqrt2\) and \(n!\le N_0!\).
Equations (23)–(25) prove the claimed bound at every mode.

For later holomorphy we also spell out the complementary angular
bound. The compression to degrees at least \(j\) has spectrum at
least \(j(j+1)\). With
\(F_j=\|\Pi_{\ge j}S_n\|_2\), the same projection argument gives
\[
 F_{p+2r}\le\frac{(q^2/2)^r}
                  {r!(p+1)\cdots(p+r)}
 \le\frac{(q^2/2)^r}{(r!)^2},
 \quad p\ge\max(n,N_0),\ r\ge0.                      \tag{26}
\]
In fact the successive denominator is at least
\(2r(2p+2r+1)-q^2\ge2r(p+r)\), by (22).

For \(|\eta|\le R\), the Legendre recurrence, starting with \(1,\eta\),
gives \(|P_\ell(\eta)|\le[2(1+R)]^\ell\). To check the induction,
put \(M_R=2(1+R)\); the recurrence coefficients are at most \(2R\)
and (1), and \(2R/M_R+1/M_R^2\le1\). Thus
\(|L_\ell(\eta)|\le\sqrt{\ell+1}M_R^\ell\).
For \(n\ge N_0\), the head through \(n\) is bounded, by
Cauchy–Schwarz, by \((n+1)M_R^n\). Equations (26) and parity bound
the remaining sum by
\[
 \sqrt{n+1}M_R^n
 \sum_{r\ge1}\sqrt{2r+1}
      \frac{(q^2M_R^2/2)^r}{(r!)^2}
 \le\sqrt{n+1}M_R^n e^{2qM_R}.                        \tag{27}
\]
Here \(\sqrt{2r+1}\le2^r\) for \(r\ge1\), and
\(\sum x^r/(r!)^2\le e^{2\sqrt x}\), by the elementary comparison
\((2r)!/(r!)^2\le4^r\). For \(n<N_0\), choose \(p=N_0\) or \(N_0+1\)
of the same parity as \(n\), retain the head through \(p\), and use
(26) on that tail. These estimates prove normal convergence of the
Legendre expansion on every complex compact, so each \(S_n\) is
entire. At \(R=2\) the explicit choice
\[
 C_S=2(N_0+2)6^{N_0+1}e^{12q}                         \tag{28}
\]
gives the third estimate of (10). Cauchy's formula on larger disks
gives all fixed angular derivatives. These are full tails, not
large-mode formal asymptotics.

## 3. Outgoing radial flux through the disk parameter

Set \(O_n(\xi)=R_n^+(\sqrt{1+\xi^2})\) initially for real \(\xi>0\).
C142's normalization at infinity gives exactly (4), since
\(\sqrt{1+\xi^2}=\xi+O(\xi^{-1})\) and its derivative tends to one.
The regular equation (4), whose finite complex singularities are
only \(\xi=\pm i\), extends this solution and its derivative
analytically to a neighborhood of the whole interval \([0,s]\).
This is ordinary ODE continuation of the actual outgoing solution.
It does not assume that the physical field is already regular on
the disk.

Since the coefficients of (4) are real on the real line,
\[
 \frac{d}{d\xi}\left[(1+\xi^2)
       \operatorname{Im}(\overline{O_n}O_n')\right]=0.
\]
The outgoing asymptotic makes the limit at infinity equal to \(q\).
Continuity at zero proves (6). It also follows by changing variables
in C142's original flux, because
\(z\xi R_z=z^2O_\xi=(1+\xi^2)O_\xi\).
If either \(O_n(0)\) or \(O_n'(0)\) were zero, (6) at zero would
give \(q=0\). If \(O_n(s)=0\), its value at \(s\) would give the
same contradiction. All three values are therefore nonzero for
every mode and every allowed fixed parameter. In particular
\[
 |r_n(0)|^2\ge
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2}>0.                 \tag{29}
\]
This conclusion does not require a nonzero incident coefficient,
nonresonance of an interior problem, or a large-order estimate.

Joint convergence still requires a bound uniform in \(n\); fixed-mode
ODE regularity alone is insufficient. Write
\(\sigma_n=\sqrt{1+\Lambda_n}\le n+1+q\) and
\(P_\xi=1+\xi^2\). The state
\[
 Z_n=(r_n,P_\xi r_n'/\sigma_n)
\]
satisfies the exact first-order system
\[
 Z_n'=\begin{pmatrix}
     0&\sigma_n/P_\xi\\
     (\Lambda_n-q^2P_\xi)/\sigma_n&0
    \end{pmatrix}Z_n.                                \tag{30}
\]
There is no lost derivative of \(P_\xi\); it is incorporated in the
second component. Under the change of variables, (18) becomes
\[
 (1+s^2)|r_n'(s)|\le C_*\sigma_n^2,
 \quad \|Z_n(s)\|_1\le(1+C_*)(1+q)(n+1).             \tag{31}
\]

For an explicit common neighborhood use the closed rectangle
\[
 \mathcal R=\{\xi:-1/4\le\Re\xi\le s+1/4,
                         |\Im\xi|\le1/4\}.
\]
On it \(|P_\xi|\ge9/16\), \(|P_\xi|\le P_*=1+(s+1)^2\).
The matrix in (30) has induced \(\ell^1\) norm at most
\(C\sigma_n\), where \(C=2+q^2P_*\). The straight path from \(s\)
to each point of \(\mathcal R\) has length at most \(s+1\) and stays
in the rectangle. Complex ODE existence on a slightly larger
rectangle and Gronwall along this path give
\[
 |r_n(\xi)|\le C_R(n+1)H_R^n\quad(\xi\in\mathcal R),
 \quad H_R=e^{C(s+1)},
 \quad C_R=(1+C_*)(1+q)e^{C(s+1)(1+q)}.                \tag{32}
\]
Cauchy estimates on any smaller rectangle give every fixed radial
derivative. The constants use fixed actual boundary data estimates
before continuation; they are independent of \(n\).

## 4. All-mode identification and the two physical faces

Insert (20) into the actual C142 expansion. Its two factors of
\(\sqrt{2\pi}\) cancel, giving exactly (7), with the original phase
\(e^{ikd\cdot c}\). This identifies the whole sum with the same
physical continuation on \(\xi>0\); there is no choice of a new
incident field or a free source density.

On \(\mathcal R\) times any fixed complex angular disk, (23),
(27), and (32) bound the \(n\)-th scattered summand by
\(C(n+1)^2D^n/n!\), for finite fixed \(C,D\). This series converges.
Enlarge the angular disk and use a smaller radial rectangle to
apply Cauchy's derivative estimates. Every fixed mixed derivative
then converges normally, including at \(\xi=0\). Therefore
\[
 W(0,\eta)=1-\sum_{n\ge0}b_nr_n(0)S_n(\eta)           \tag{33}
\]
is an entire function of \(\eta\), and the convergence also holds
uniformly with all real derivatives on \([-1,1]\).

Fix a physical disk point with radius \(\rho\) satisfying
\(0<\rho<a\). Put \(\eta_+=\sqrt{1-\rho^2/a^2}\).
At that point the upper physical face has coordinates
\((\xi,\eta)\to(0,\eta_+)\), whereas the lower face has
\((\xi,\eta)\to(0,-\eta_+)\), always with physical \(\xi>0\).
They are not the same angular sheet.

This limiting assertion also gives actual smooth one-sided traces,
not just a limit along coordinate curves. Near \((0,\eta_+)\)
allow signed \(\xi\). In the meridian plane,
\[
 \rho=a\sqrt{1+\xi^2}\sqrt{1-\eta^2},\quad z=a\xi\eta.
\]
At \(\xi=0\), the Jacobian in \((\xi,\eta)\) has determinant
\(a^2\eta^2/\sqrt{1-\eta^2}\ne0\) for \(0<|\eta|<1\).
The azimuthal direction is nonzero because \(\rho>0\).
The inverse-function theorem gives physical analytic charts across
each face separately; (33) and normal convergence give analytic
extensions from the respective half-neighborhoods. A finite cover
of any compact annulus inside the disk gives uniform convergence to
these one-sided traces. No invertibility at the rim \(\eta=0\) or
at the longitude pole \(|\eta|=1\) is invoked.

Subtracting the two limits of (33), and using the exact parity in
section 2, gives (8). The plane contributes (1-1=0), and the even
terms cancel exactly. In particular the value jump, not merely a
normal-derivative jump, is the quantity being measured.

## 5. A guaranteed nonzero active coefficient for every parameter

The numbers \(b_n\) are real for even \(n\) and purely imaginary for
odd \(n\), directly by integrating the cosine and sine parts against
their respective parity. Completeness of the odd eigenfunctions is
completeness of the odd reflection subspace; hence
\[
 i\sin(t\eta)=\sum_{n\ \mathrm{odd}}b_nS_n(\eta)
 \quad\hbox{in }L^2(-1,1).
\]
Parseval and elementary integration give
\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =\int_{-1}^1\sin^2(t\eta)d\eta
 =1-\sin(2t)/(2t)=B(t)>0.                             \tag{34}
\]
The positivity follows because \(t>0\) and the continuous function
\(\sin(t\eta)\) is not identically zero on any neighborhood of zero.
Thus at least one actual odd coefficient is nonzero for every fixed
parameter. This conclusion includes all possible zeros of individual
modal loadings; it does not presume a particular first mode survives.

Normal convergence and (23), (32) imply
\(\sum |b_nr_n(0)|^2<\infty\). Orthonormality applied to the full
series (8) therefore gives
\[
 \int_{-1}^1|J|^2=4\sum_{n\ \mathrm{odd}}|b_n r_n(0)|^2.
                                                               \tag{35}
\]
At least one summand is strictly positive by (29) and (34), and
different modes cannot cancel this norm. The entire odd function
\(J\) is nonzero. This rules out total cancellation on the disk
without exchanging an incomplete series with a trace or discarding
its high modes.

For the more explicit certificate (11), the tail estimate
\[
 \sum_{n>N}|b_n|^2
 \le C_I^2\left(\sum_{n>N}B_I^n/n!\right)^2
 \le C_I^2 e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}       \tag{36}
\]
follows by factoring the first power from the exponential tail.
The right side tends to zero, so \(N\ge1\) as specified exists.
Equations (34), (36) give
\(\sum_{n\le N,\ n\text{ odd}}|b_n|^2\ge B(t)/2\).
In particular a nonzero odd coefficient occurs among this finite
set, with no frequency exclusion. Each of its radial weights has
the positive lower bound in (29). By oddness of \(J\), (35) now gives
\[
 \int_0^1|J|^2
 =2\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2
 \ge\beta_N B(t)=L_*.                                \tag{37}
\]
The finite set is used only to lower-bound the exact nonnegative
Parseval sum. The field and its trace still contain every mode.

## 6. A fixed physical patch, a stable jump, and ambient H1 obstruction

Equations (23), (28), (32) give, on \(|\eta|\le2\),
\[
 |J(\eta)|\le 2C_IC_RC_S
       \sum_{n\ge0}(n+1)^2T^n/n!
 =2C_IC_RC_S(T^2+3T+1)e^T\le M.                       \tag{38}
\]
Cauchy's formula on the unit circle about any \(\eta\in[0,1]\),
contained in \(|\zeta|\le2\), also gives \(|J'(\eta)|\le M\).
Consequently the mass lost by deleting the two endpoint intervals
of length \(\epsilon\) is at most \(2\epsilon M^2\le L_*/4\).
By (37), the remaining interval has squared norm at least
\(3L_*/4\). Its length is at most one, so its maximum is at least
\(\sqrt{3L_*/4}\), and in particular is at least
\(\gamma=\sqrt{L_*/2}\). Choose a maximum point \(\eta_0\) there.
For \(|\eta-\eta_0|\le h\), the derivative bound and (13) give
\[
 |J(\eta)|\ge |J(\eta_0)|-Mh\ge\gamma/2=j_*.
\]
The interval stays in \([\epsilon/2,1-\epsilon/2]\), hence away
from the rim and center. In the physical disk,
\(\rho=a\sqrt{1-\eta^2}\) gives
\(\rho|d\rho|=a^2\eta d\eta\). Thus the complete annulus \(P\)
has area
\[
 2\pi a^2\int_{\eta_0-h}^{\eta_0+h}\eta d\eta
       =4\pi a^2\eta_0h,
\]
which proves (15). The translation phase has modulus one and is
retained throughout; it cannot remove this jump.

The trace-stability assertion is the triangle inequality:
\[
 |h_+-h_-|\ge|H_A^+-H_A^-|
                -|h_+-H_A^+|-|h_--H_A^-|\ge j_*/2.
\]
It assumes the two actual limiting traces have been supplied on the
same physical patch. It does not claim they follow from closeness
of obstacle walls alone.

For the filling estimate, the two analytic face charts from section 4
give uniform convergence
\(H_A(y\pm\delta d)\to H_A^\pm(y)\) for
\(y\in\overline P\). Choose \(\delta_0>0\) so both errors are at
most \(j_*/4\) for \(0<\delta<\delta_0\). The two height values then
differ by at least \(j_*/2\). For an \(H^1\) filling on the normal
cylinder, Fubini's Sobolev slicing property and the one-dimensional
fundamental theorem for almost every normal segment give
\[
 |v(y,\delta)-v(y,-\delta)|^2
 \le 2\delta\int_{-\delta}^{\delta}|\partial_dv(y,z)|^2dz.
\]
Integrating over \(P\) proves (16). Slicing follows, for example,
by approximating in \(H^1\) by smooth functions on this Lipschitz
annular cylinder and applying Fubini to the function and its normal
weak derivative. This bound concerns the attempted filling. No
claim about the actual edge-energy integral has been used.

Finally let \(V\) be a bounded open neighborhood of \(K\), and
suppose \(v\in H^1(V)\) equals \(H_A\) almost everywhere off \(K\).
The compact set \(\overline P\) is contained in \(V\), so some
normal cylinder about it lies in \(V\). On each of its open upper
and lower halves, \(v\) equals the respective smooth physical
branch from section 4. For almost every \(y\in P\), its normal
slice is a one-dimensional \(H^1\) function and therefore has a
continuous representative through zero. Equality almost everywhere
to the two smooth half-slices forces their one-sided limits to
equal that same representative's value. Hence
\(H_A^+(y)=H_A^-(y)\) for almost every \(y\in P\), contradicting
the pointwise bound \(|H_A^+-H_A^-|\ge j_*>0\).
This proves the asserted ambient nonextension.

## 7. Parameter and downstream boundaries

Every positive parameter is retained: \(q=ka>0\), \(t=qs>0\),
and arbitrary translation \(c\). Interior resonances do not affect
the outgoing flux or the fixed exterior inverse. No odd loading
may be assumed nonzero individually; (34)–(36) pay the existential
nonzero coefficient for every parameter. The constants are fixed
reference constants, not uniform as \(q\) or \(s\) degenerates.
At \(s=0\), the odd plane loading becomes zero; that zero-thickness
object is not an allowed obstacle here. At \(a=0\) the coordinate
family degenerates, and \(k=0\) is outside the original problem.

This proof assigns no ambient value on the rim. The analytic odd
jump has \(J(0)=0\) in the angular parameter, which is consistent
with the need to stay away from that rim when making physical face
charts. The nonextension is already forced on the fixed interior
annulus and needs no edge blow-up assertion. The longitude singularity
at the disk center is likewise avoided, without restricting any
allowed reference parameter.

The unverified zero-volume uniform-source theorem of the preceding
round is not used anywhere above. If that independent consumer is
later accepted at its stated scope, this theorem supplies its missing
actual reference non-\(H^1\) input for each exact axial oblate
spheroid. Exact ellipsoid uniqueness was already proved in C142;
that consequence would not be new exact-oblate uniqueness.

A new perturbed-oblate uniqueness family still requires production
of the actual same-\(p\) continuation on the requisite whole domain,
control of its two traces by a margin such as \(j_*/4\), the required
outer-wall/competitor access argument, and a complete permitted gate
for the combined theorem. Ordinary exterior convergence, coordinate
cut notation, or finite \(C^1\) wall closeness does not supply any
of those missing assertions. No arbitrary-incidence statement,
general CB theorem, or new physical counterexample is claimed.
<!-- END MODULE_O_PROOF -->

# Integration: fixed-height exit and all-competitor localization

All statements in this section are internal to the single conditional
theorem. Z and O refer to the complete proofs just reproduced, not to
unverified GM facts. Native fact f0504a2b98a31670 is cited only at its
accepted statement scope. Historical C142 inputs are specified below,
with exact original review and source identities in SOURCE_SCOPE.md.

## I. Physical oblate coordinates and the order of fixed choices

Use the final statement's k,d,c,a,s. Set q=ka and theta0=kd·c.
For y=x-c write v=(y·d)/a and R=(y·y)/a². For real x outside K put

    D=(R-1)²+4v²,
    t=(R-1+sqrt(D))/2,
    xi=sqrt(t),
    omega=y_perp/[a sqrt(1+xi²)]+v d/xi.               (I.1)

The roots in this real formula are positive. Indeed t is the unique
positive solution of

    |y_perp|²/[a²(1+t)]+v²/t=1.                       (I.2)

For v!=0 the left side decreases strictly from infinity to zero.
For v=0 outside K, |y_perp|>a and t=|y_perp|²/a²-1>0.
Multiplication by t(1+t) yields t²+(1-R)t-v²=0, giving (I.1).
The inverse angular vector has norm one by (I.2), and substitution
recovers X exactly. The derivative in t of (I.2) is strictly negative,
so the inverse is real analytic, including on the axis. Conversely
X has this inverse on (0,infinity)×S² and is a real analytic
diffeomorphism. In particular dxi never vanishes off K.

At a physical point X(xi,omega), eta=d·omega, algebra gives

    R=1+xi²-eta²,  v=xi eta,  D=(xi²+eta²)².           (I.3)

As xi decreases to zero these points approach K. Formula (I.1)
extends xi continuously by zero on K; the expression for t is
continuous and vanishes at every point of K. Thus xi has a maximum
on the closure of every bounded obstacle, including ones meeting K.

The complete closed sublevel K_b is exactly the closed ellipsoid in
the statement. For every point in it,

    dist(x,K)<=a b+a(sqrt(1+b²)-1)<=3ab/2   (0<b<=1), (I.4)
    |x-c|<=a sqrt(1+b²),      |(x-c)·d|<=ab.

For (I.4), project first to the disk plane and then radially onto the
closed radius-a disk. The two displacement lengths are bounded by
ab and a(sqrt(1+b²)-1); sqrt(1+b²)-1<=b²/2<=b/2.
This also covers interior points, by their smaller xi values.

The disk K has zero three-dimensional volume. Its complement is
connected because it is the image of the connected product
(0,infinity)×S² under X. These pay the two DIFFERENT hypotheses of Z.
Choose ell,r,L as in S.md and then use the whole proof Z to obtain
epsilon_0 and M_res, shrinking epsilon_0 if necessary as Z allows.
Its full original-plane equation gives the uniform bound

    ||u_B||_H1(B_L)<=C_B=M_res ||ell_p||                (I.5)

for every admissible B confined in N_epsilon_0(K). This estimate is
fixed before B, before a matched-data condition, and before any
choice of the smaller confocal core. The full source bound of Z is

    ||(Delta+k²)u_B||_H^-1(R3)
        <=(1+k²)C_chi C_B,                             (I.6)

with precisely the whole-wall positive source
(partial_nu_B U_B)dS. We do not replace (I.5) by (I.6) in the
slice argument, nor require this finite bound to tend to zero.

The complete O proof supplies P,j_*, and the actual two physical
face charts for H0. Call its angular majorant M_J. Pick delta as
in (C.2); the two face errors are at most j_*/8. Then pick b_c as
in that equation. By (I.4),

    K_b_c subset N_epsilon_0(K),      a b_c<delta/4.    (I.7)

The reference cylinder closure(P)+[-delta,delta]d is inside B_r:
its distance to c is at most a+1, whereas the chosen r has a
strict margin beyond |c|+a+1. This fixes the domain in which the
later H1 contradiction will be measured.

For x=y±delta d on either observation sheet, y in closure(P),

    xi(x)>=delta/a>4b_c,
    xi(x)²<=R(x)<=1+delta²/a²,
    xi(x)<=1+delta/a<1+1/a<ell-1/2.                    (I.8)

The middle inequality follows from R=1+xi²-eta²>=xi².
Both compact sheets therefore lie strictly inside
X((b_c,ell)×S²) and inside
X((b_c/2,ell-1/2)×S²). In particular they have neighborhoods
there; there is no trace on a boundary of the continuation region.

Here are exact path statements for the disk and this core. For any
two points X(xi_1,omega_1), X(xi_2,omega_2) with b_c<xi_i<ell,
choose h with max(xi_1,xi_2)<h<ell. Move radially at fixed omega_i
to h, then along any sphere path on the entire level xi=h, then
radially back. All segments stay in Omega_c, and hence outside
K_b_c. The same construction connects each sheet to Q_ext.
One can choose h also greater than s+3/2 when needed. Thus Omega_c
is connected and reaches an actual exterior seed around the rim
of the disk. This proves precisely the required connectivity;
we make no assertion about an arbitrary N_epsilon(K) or about
G_B with K deleted. After B is proved contained in K_b_c,
all these paths and neighborhoods are actual own fluid for B.

## II. The exact reference C142 inputs, with oblate signs and branches

This section pays C0–C4 for A0 before using the native reference
reduction. Write z_s=sqrt(1+s²), Omega=C\[-1,1]. In C142's
principal frame (e1,e2,d), the oblate endpoint has alpha=0, f=a,

    X_C(z,omega)=c+a(z omega_perp+sqrt(z²-1) eta d),
    Phi(z,omega)=q sqrt(z²-1) eta.                     (II.1)

The square root is the single-valued branch on Omega with quotient
by z tending to one at infinity. It is positive for real z>1
and is fixed by coefficient conjugation. The variables relate
by z=sqrt(1+xi²) for real xi>0. Their complex branch points differ:
the C142 radial cut is [-1,1] in z, while the regular xi equation
has singularities ±i. No prolate sqrt(xi²-1) is used.

The exact reviewed C142 result used here is PROOF.md §§1–6 and
Lemma 8.1, with the direct alpha=0 endpoint in §9.1, at commit
f4788f132341cad3e94de5e98ab789add29b72bb; proof SHA-256
f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
Its actual original run 20261015T174455Z_bf98fee39a42 returned
correct with no critical errors and no gaps. This is historical
credit, not a verdict on this new integration.

Here is its complete used continuation/growth assertion. There is
a real complete joint orthonormal basis Y_j of the WHOLE sphere
for A=-Delta_S²+q²(1-eta²), B=-L_12², with joint eigenvalues
0<=beta_j<=lambda_j. At every index the actual outgoing radial
mode r_j=R_j^+/R_j^+(z_s) is nonzero in its normalization, and

    z²(z²-1)r_j''+(2z³-z)r_j'
          +(q²z⁴-lambda_j z²+beta_j)r_j=0.             (II.2)

The actual wall-plane coefficients are
a_j=integral_S² exp(iqs eta)Y_j dOmega. The full sums

    S0(z,omega)=sum_j a_j r_j(z)Y_j(omega),
    W(z,omega)=exp(iPhi(z,omega))-S0(z,omega)            (II.3)

and every fixed derivative converge normally on compact subsets of
Omega×Q, with all multiplicities retained. They are single-valued.
The physical field e^(i theta0)W(z(x),omega(x)) is Helmholtz on
ALL R3\K and equals U_A0 on its complete exterior.

With F^sharp(z,omega)=overline(F(bar z,bar omega)), the two amplitudes
defined BEFORE any restriction satisfy

    max(|e^(-iqz)S0|,|e^(iqz)S0^sharp|)
         <=C_A exp(B_A(1+||omega||))/|z|,
         |z|>=R_*, omega in Q.                        (II.4)

C142 pays these constants from actual fixed exterior data and full
modal estimates, not from an unknown norm of a continued field.
Its choices, in its locally defined notation, are
R_*=16(1+z_s), gamma=2+sqrt(2)q,
C_A=max(1,2 C_I C_G gamma C_S), B_A=2(a_S+8B0),
B0=exp(qs+q²), N=max(2,ceil(q²)+2),
C_S=6(N+2), a_S=N+2+2q, and
C_I=sqrt(4pi)e^(qs)[1+e^(qs)max(1,qs)]+sqrt(4pi)N!.
The constant C_G=sqrt(4pi)C_ker C_src is paid there by the actual
two Green layers with the fixed physical trace and conormal norms
and explicit kernel disk |1/z|<=1/[16(1+z_s)].
The preceding full reference module O uses that same fixed inverse
only for the initial derivative estimate, and proves its disk
limit separately. This new packet does not derive any perturbed
forward inverse or replace stage11a26's task.

For the exact C0 criterion set sigma=1, b0=z_s, Sigma=K.
Formula (I.1) together with z=sqrt(1+xi²) proves the required real
diffeomorphism and nonsingular Jacobian for all z>1, including the
axes. K is planar, compactly inside A0, at positive distance from
its wall. The reference ellipsoid has connected material, boundary
and own exterior and is legal CB. This pays C0.

Equation (II.3), its actual identification, homogeneous equation,
full derivative convergence and whole z_s-layer zero trace pay C1.
They specify the field throughout R3\K, not a formal separated germ.

For C2 use q>0, v=d, theta0=kd·c and exactly (II.1).
Both phases are retained: Phi^sharp=Phi and

    Phi-qz(d·omega)=q(sqrt(z²-1)-z)eta,
    |Phi-qz(d·omega)|<=q||omega||.                    (II.5)

The last inequality follows from the infinity-normalized root identity
sqrt(z²-1)-z=-1/[z+sqrt(z²-1)], whose modulus is less than one
on Omega (the exterior-disk Joukowski parametrization).
Thus C_Phi=q is valid; it is not zero in the oblate case.
Equation (II.4) pays C2a with C=C_A,B=B_A,Z=R_* on ALL Q.

For C3 choose real omega0!=±d and a real orthonormal tangent pair
u1,u2. The complete two rulings are

    e_±=u1±i u2,
    omega_±(mu)=omega0+e_±(mu-d·omega0)/(d·e_±).        (II.6)

Because omega0·e_±=e_±·e_±=0, both full lines lie in Q.
If d·e_±=0, reality gives d·u1=d·u2=0, forcing omega0=±d.
Their denominators are consequently nonzero, and
||omega_±(mu)||<=1+sqrt(2)(|mu|+|d·omega0|)/|d·e_±|.
The Jacobian near every real point was paid above. Both complete
functions W and W^sharp are restricted to the SAME line. This
pays C3 without inferring reflected data from a different incidence.

For C4 the exact C142 Lemma 8.1 applies at alpha=0. We reproduce
its whole-layer mechanism to fix its range. If W(u,.)=W(v,.)=0
on S² for 1<u<v, the complete joint coefficients rho_j of W obey

    (T rho_j')'+(q²z⁴-lambda_j z²+beta_j)rho_j/T=0,
    T=z sqrt(z²-1),   rho_j(u)=rho_j(v)=0.

Multiplication by conjugate(rho_j) and integration give

    integral_u^v T|rho_j'|²
      +integral_u^v (lambda_j z²-beta_j)|rho_j|²/T
       =q² integral_u^v z⁴|rho_j|²/T.                 (II.7)

Since 0<=beta_j<=lambda_j, every mode with
lambda_j>q²v⁴/(u²-1) vanishes exactly. Compact resolvent leaves
finitely many modes, with every multiplicity included. Their
nonsingular real ODEs continue to z>1. With
V_j=(z²(z²-1))^(1/4)rho_j, the equation is
V_j''+(q²+potential_j)V_j=0, where potential_j is real and
O_j(z^-2). The energy |V_j'|²+q²|V_j|² has derivative bounded
in modulus by |potential_j| times that energy divided by q.
Gronwall bounds it at infinity, hence rho_j=O_j(1/z).
The resulting FINITE exact sum is a smooth Helmholtz field off K
and O(1/|x|). It equals the full actual continuation on the open
shell. Unique continuation in the connected exterior of the
smaller whole confocal ellipsoid carries this equality to infinity,
where the actual field is p+O(1/|x|), |p|=1: a contradiction.
Thus a second whole layer cannot vanish. This is exactly the
current-coordinate C142 certificate, not an extension of C048's
prolate-only whole-layer statement. It gives C4 on either side
of z_s, since the z_s-layer already vanishes.

The remaining reviewed analytic input in f0504 part 4 is also
available at exactly its stated scope: a closed connected pure
analytic curve in C_mu×(C_z\[-1,1]), radially bounded over bounded
mu disks and satisfying
|Im(q_*(mu-1)z)|<=L_*(1+|mu|), q_*>0, r_*>=4,
L_*>=q_*r_*, has constant z if it contains a point with real z>1.
Its accompanying local-branch statement includes the closed pure
curve part, all ramified branches and closed connected curve
components. This is C142 Lemma 6.1's full reconstruction of C140
Lemmas 5.1–5.2 and C139 §2.2. Its compact-cut maximum comparison
retains nonzero costs at all added segment ends; it assumes no
global proper projection or finite sheet count. The exact original
carrying proof and original review were read.

All C0–C4 and declared analytic inputs of native fact
f0504a2b98a31670 part 4 have now been certified. That accepted
part gives that the actual exterior nonzero set
G_A0\{U_A0=0} is polygonally path connected and contains a full
far exterior. In particular every complete component is unbounded.
This is exactly condition (W) needed by its part 2. Bare
ellipsoid identifiability was not substituted for (W).

## III. One reference physical complex tube, including both axes

Work on the fixed compact Acal of (C.3). On its real points,
the discriminant D of (I.1) is strictly positive and the positive
root t is strictly positive. Compactness gives positive minima.
The polynomials R,v,D are now evaluated using the complex bilinear
dot. By uniform continuity, choose tau_geom>0 so that on a
neighborhood of closure(T_(2tau_geom)(Acal)) the principal square
root of D is defined by Re D>0, t has positive real part, xi=sqrt(t)
has positive real part, and sqrt(1+xi²) is the branch positive on
the real shell. Decrease this width to make z=sqrt(1+xi²) have
Re z>1 throughout. All operations in (I.1) are holomorphic there
and commute with conjugation. The angular inverse lies in Q by
the same algebra as (I.2); the real inverse identities extend
holomorphically.

Define H0 there by the actual C142 composition (II.3). It is
holomorphic. Its holomorphic Helmholtz expression vanishes on the
real open shell, so successive one-variable identity theorems
give zero on a complex neighborhood; then identity on the connected
tube gives zero throughout. The tube is connected because it is
the union of intersecting balls centered along the connected shell
Acal. This supplies the reference realization requested in C.3.

For every holomorphic physical field F on one of these conjugation-
invariant domains define F^sharp(zeta)=overline(F(bar(zeta))),
where zeta is the physical point in C3. This is holomorphic on the
same domain. This physical reflection agrees with coefficient
reflection after composition with the inverse coordinates, which
commute with conjugation. It is distinct from an extra incident field.

Now fix the S,tau of F1. Set
b_-=b_c/2, b_+=ell-1/2, I=[b_-,b_+] and
K_w=X(I×S²). Let R_h={xi in C:dist(xi,I)<h}.
Choose h,tau_ang>0 so small that

    closure(R_4h) is in Re xi>0 and |Im xi|<1/2,
    4h<b_-/4, 4tau_ang<min(S,b_-/4),
    a[(M_r+1)4h sqrt(1+32tau_ang²)
       +sqrt(1+b_+²)(4tau_ang+8tau_ang²)]<tau/2.       (III.1)

Here M_r is a fixed bound on the derivative of sqrt(1+xi²)
on a preliminary closed convex neighborhood of I avoiding ±i.
All these choices exist by decreasing h,tau_ang. For j=2,3,4 let

    U_j=R_(jh)×Q_(j tau_ang),       Omega_j=X(U_j).     (III.2)

For omega=u+iv in Q_4tau_ang, u·v=0, |u|²=1+|v|².
With e=u/|u|, one has
||omega||<=sqrt(1+32tau_ang²),
||omega-e||<=4tau_ang+8tau_ang².
Comparison to X(xi_r,e), xi_r in I with |xi-xi_r|<=4h,
then gives exactly the upper displacement in (III.1).
Thus closure(Omega_4) is compactly contained in T_tau(Acal).

We verify that these are physical biholomorphic domains, not only
parametrized images. On U_4, using eta=d·omega,

    Re(xi²+eta²)
       >=(b_--4h)²-(4h)²-(4tau_ang)²>0.

Equations (I.3) hold algebraically. The physical principal root
sqrt(D) equals xi²+eta², because this root has positive real part.
Formula (I.1) therefore yields t=xi² and then the same xi, as
Re xi>0. Its angular formula recovers exactly omega. Hence X
has a holomorphic inverse and full rank on U_4, including the two
real axes. Its derivative obstruction xi²+eta²=0 is excluded
explicitly. Consequently Omega_j are open, conjugation invariant,

    K_w subset Omega_2,
    closure(Omega_2) compactly inside Omega_3,
    closure(Omega_3) compactly inside Omega_4.          (III.3)

The sets Q_t are connected: for u+iv as above the path
lambda ->sqrt(1+lambda²|v|²)e+i lambda v joins it to e in Q_t,
and S² is connected. All products are bounded. Their definition
uses the SAME supplied H_g on the one tube, by restriction; no
new germ or new inner depth is requested.

## IV. The reference quotient: meridional carriers and axial fibers

Axial symmetry of the reference and the ORIGINAL plane puts the
full reference field in the B=0 sector. The detailed proof and
normalizations are internal module O, §1. In C142 variables this
means

    W(z,omega)=w(z,eta),    eta=d·omega,                (IV.1)

where w is single-valued holomorphic on Omega×C; normal convergence
follows either from O's entire angular bounds on each compact
and C142's radial compact bounds, or directly by restriction of
the full field to the fixed ruling

    omega(mu)=e1-i mu e2+mu d.                         (IV.2)

It lies in Q, satisfies d·omega(mu)=mu, and is exactly (II.6)
with omega0=e1, u1=e2, u2=d and the plus sign. The B=0 expansion
is a sum of entire functions of eta, so (IV.1) holds on all Q.
The reflected field likewise equals w^sharp(z,eta).
In particular restricting W^sharp to (IV.2) is the SAME meridional
w^sharp; one is not reflecting the line in place of the full field.

Every nonconstant common curve germ of w,w^sharp through any
(z,eta) with real z>1 has constant z. To see the exact premises,
(II.4) on (IV.2) gives the two amplitudes and local radial
boundedness, and (II.5) retains the oblate phase correction.
At common zeros,

    exp(i(Phi-qz))=e^(-iqz)S0,
    exp(-i(Phi-qz))=e^(iqz)S0^sharp.

The larger modulus, followed by logarithms and the bound (II.5),
gives |Im(qz(mu-1))|<=L_line(1+|mu|) with finite fixed L_line,
including bounded z by direct estimation. The common set is
proper, since at mu=0 and large positive real z the incident
value has modulus one and S0=O(1/z).
The local analytic branch statement produces a closed connected
pure curve carrier for any common curve germ. The compact-cut
law in II makes z constant on that carrier. This argument is the
exact same-line C142 Lemma 6.2, with no reality condition on mu.

Since w(z_s,eta)=0 on the real interval and is entire in eta, it
vanishes identically there. Define the holomorphic quotients on
Omega×C, removing the apparent wall pole,

    r0(z,eta)=w(z,eta)/(z-z_s),
    r0^sharp(z,eta)=w^sharp(z,eta)/(z-z_s).             (IV.3)

The radial integral of the derivative defines them jointly across
z=z_s. Moreover r0(z_s,.) is not identically zero. Otherwise the
reference field and its full gradient would vanish on its entire
wall: the angular derivatives of the zero wall trace vanish, and
the radial derivative would vanish as well. The real coordinate
map has full rank, so both physical Cauchy traces would be zero.
Extending the actual field by zero through a small wall patch
would produce a distributional Helmholtz solution (both interface
terms vanish). Its harmonic lift exp(kt)U(x) in one extra real
variable is weakly harmonic, hence real analytic; zero on the
material side would continue to the whole connected own exterior.
This contradicts U=p+O(1/|x|), |p|=1.
This proves generic wall multiplicity one while permitting arbitrary
individual higher-multiplicity or critical angular zeros.

At every (b,eta_*) with real b>1 the common-zero germ of
r0,r0^sharp is empty or zero dimensional. A nonisolated common
zero would contain a nonconstant local analytic curve branch,
also common to w,w^sharp. The previous carrier argument forces
z=b constant. If b!=z_s its nonconstant angular projection makes
w(b,.) identically zero, contrary to C4. If b=z_s it instead
makes r0(z_s,.) identically zero, contrary to the Cauchy argument.
This handles singular and ramified branches as well as smooth ones.

On Omega_4 let h0=H0∘X and define the actual reference quotients

    P0=H0/(xi-s),       Q0=H0^sharp/(xi-s).

They extend holomorphically across the known wall. On product
coordinates their relation to (IV.3) is

    P0∘X=e^(i theta0) [(xi+s)/(z+z_s)] r0(z,eta),
    Q0∘X=e^(-i theta0)[(xi+s)/(z+z_s)] r0^sharp(z,eta),
    z=sqrt(1+xi²).                                   (IV.4)

The multiplier is a holomorphic unit near the whole real shell.
The derivative dz/dxi=xi/z is nonzero there. Thus at a real
common zero the meridional common-zero germ is isolated also in
(xi,eta). Locally the full common-zero set is contained in one
fiber of (xi,omega)->(xi,d·omega). In the frame e1,e2,d that fiber is

    xi=b, omega3=eta_*, omega1²+omega2²=1-eta_*².      (IV.5)

It has complex dimension one. At eta_*=±1 it is the union of
the two lines omega1+i omega2=0 and omega1-i omega2=0; their
intersection and projection criticality are retained. At other
values it is a complex curve. Biholomorphy from III therefore gives

    dim_C({P0=Q0=0},x)<=1 for EVERY x in K_w.           (IV.6)

This is the required three-variable assertion. It follows from
the exact oblate full field and its wall quotient, not from the
bare exact-ellipsoid uniqueness conclusion and not from a claim
that all reference zeros are regular.

## V. Fixed proper projections and stability for the full complex pair

We give the local dimension argument for changing functions, rather
than interpreting a fixed-map semicontinuity theorem as a theorem
about arbitrary shape parameters.

The exact complex-analysis inputs are the following. In a complex
space whose global holomorphic functions separate points, every
compact analytic subset is finite. A proper holomorphic map with
finite fibers has source dimension at most target dimension.
These are Jean-Pierre Demailly, Complex Analytic and Differential
Geometry, version 2012-06-21, Chapter II Theorem 5.9 and Lemma 8.1(a),
printed pp.104,116; the side-boundary method is in the full proof of
Proposition 8.2, pp.116–117. Here the fibers lie in an open ball in C²,
whose two coordinate functions separate points, and “finite map”
means precisely proper with finite fibers. All source spaces are
analytic subsets of finite-dimensional complex manifolds.
The exact statements, definitions and these proofs were read from
the fixed primary text; no infinite-dimensional parameter theorem
or smooth-transversality assumption is being invoked.

At x in K_w with (P0,Q0)(x) nonzero, choose a small ball with compact
closure in Omega_2 on which the norm of the pair has a positive
minimum. Small uniform pair perturbations are zero-free there.

At a common zero x, (IV.6) gives finitely many local positive-dimensional
irreducible components, each a complex curve. Choose a complex
linear coordinate w, centered at x, which is not identically zero
on any of these finitely many germs. Forbidden linear forms constitute
a finite union of proper linear subspaces, so such a coordinate
exists. Complete it to coordinates (w,zeta), zeta in C².
The intersection of the reference analytic set with w=0 is isolated
at x. Choose a sufficiently small closed fiber ball Bbar_beta in
that plane containing no other zero. Its boundary has a positive
joint margin. Continuity then gives alpha>0 such that

    closure(Delta_alpha)×closure(B_beta) compactly inside Omega_2,
    m_x=min_(closure(Delta_alpha)×partial B_beta)
                       (|P0|²+|Q0|²)^(1/2)>0.        (V.1)

A zero-dimensional reference germ has the same construction.
No differential of the pair is required to be nonzero.

For any holomorphic P,Q on Omega_2 with
sup_Omega_2(|P-P0|+|Q-Q0|)<m_x/2, the common zero set misses the
entire side boundary in (V.1). Its projection from
Delta_alpha×B_beta to Delta_alpha is proper: the preimage of a
compact base set is closed in its product with the closed fiber
ball and cannot meet the fiber boundary. Each fiber is consequently
a compact analytic subset of the open ball B_beta. The stated
compact-analytic-set result makes it finite. The finite-map dimension
bound gives complex dimension at most one. Equivalently a hypothetical
component of dimension at least two has, on its regular maximum-rank
stratum, positive-dimensional fibers over a one-dimensional base,
contradicting finiteness. This argument includes all singular points
and all components.

Take smaller neighborhoods compactly inside these products or
zero-free balls. A finite collection covers the compact K_w.
The minimum of their positive margins gives eta_*>0, and their
union gives an open V, K_w subset V compactly inside Omega_2, such that

    sup_Omega_2(|P-P0|+|Q-Q0|)<eta_*
       implies dim_C({P=Q=0},z)<=1 for every z in V.   (V.2)

Every chart, projection, side boundary, and positive tolerance has
now been fixed from the reference and the supplied positive tube
width, before g,H_g or B.

## VI. The actual moving-wall division and both conjugate equations

Let e=||g||_S. Initially require

    e<min(epsilon_F,s/4,1/4,h/2).                     (VI.1)

The known material (C.1) is legal. Its wall is the embedded smooth
graph of S² under the real diffeomorphism X. Since s+g>=3s/4>0,
the complete material includes N_(s/2), so it is open at K.
Decreasing xi at fixed omega reaches this connected open ellipsoid,
proving material path connectedness. The full wall is connected,
and increasing xi reaches one outer level from every exterior
point, proving its complete exterior connected. These facts
also identify the entire boundary, with the stipulated one-sided
property. In particular K_b_c is compactly inside D_g.

For the wall identity we must use the actual field, not merely the
formal graph equation. The real region

    E_g={X(xi,omega):s+g(omega)<xi<ell, omega in S²}

is connected: increase xi to a fixed level above s+1/4, connect on
that sphere, then decrease. It lies in the true G_D_g and in the
supplied tube, and contains Q_ext. F3 and F4 give H_g=U_D_g on
E_g by unique continuation. Smooth actual Dirichlet traces and
holomorphic continuity to the wall give

    H_g(X(s+g(omega),omega))=0 for all real omega.     (VI.2)

Write h_g=H_g∘X on U_4. Since e<h/2, the complex graph s+g
lies in R_h. The function h_g(s+g(omega),omega) is holomorphic
on Q_(4tau_ang). A holomorphic function vanishing on the real
sphere vanishes on that connected quadric neighborhood: in local
charts omega=(u1,u2,sqrt(1-u1²-u2²)) after a real rotation,
apply the one-variable identity theorem in u1 and then u2, and
then continue over the connected Q_(4tau_ang). The same argument
on Q_S gives g^sharp=g. Therefore (VI.2) holds for every complex
omega in Q_(4tau_ang), for h_g and h_g^sharp.

Define the actual known-wall factor in the physical coordinates by

    f_g(z)=xi(z)-s-g(omega(z)).                        (VI.3)

It is holomorphic on Omega_4 and fixed by sharp. On U_2 set

    P_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g
          (s+g(omega)+u[xi-s-g(omega)],omega)du,
    Q_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g^sharp
          (s+g(omega)+u[xi-s-g(omega)],omega)du.        (VI.4)

The radial stadium R_2h is convex and contains both endpoints
of each segment. Holomorphic parameter integration therefore
defines holomorphic quotients, and the fundamental theorem of
calculus and the exact complex wall identity give

    H_g=f_g P_g,      H_g^sharp=f_g Q_g on Omega_2.    (VI.5)

Thus division is paid jointly THROUGH the known wall, even at its
critical field zeros. No positive lower bound on |f_g| or on the
known conormal is used.

Put d_H=sup_T_tau(Acal)|H_g-H0|<=m(e), and let

    M2=sup_(closure(R_3h)×closure(Q_2tau_ang))
                                  |partial_xi² h0|<infinity.

For every xi in R_2h the radial disk of radius h is contained in
R_3h. The same full-tube error and Cauchy's estimate give
|partial_xi(h_g-h0)|<=d_H/h on R_2h×Q_2tau_ang.
In the baseline integral with g=0, the reference arguments in
(VI.4) differ by (1-u)g(omega). Their joining segment remains in
R_2h. Integrating its derivative bound gives

    sup_Omega_2 |P_g-P0| <=d_H/h+(M2/2)e,
    sup_Omega_2 |Q_g-Q0| <=d_H/h+(M2/2)e.               (VI.6)

Conjugation invariance makes the reflected bound identical. The
integral formula is proved here directly; it is not a black-box
division assertion for an unspecified parameter topology.

If

    e<eta_*/[4(1+M2)],       m(e)<h eta_*/8,            (VI.7)

the sum of the bounds in (VI.6) is less than eta_*. By (V.2),

    dim_C({P_g=Q_g=0},z)<=1 for every z in V.           (VI.8)

This is the entire perturbed off-core common-zero estimate,
including the axial and critical strata identified in IV.

## VII. Full ambient C1 realization and the native all-competitor entry

Choose a fixed real smooth chi with compact support in
(s/2,s+1/2), values in [0,1], equal to one near s. For real
xi>0, omega in S² set

    t_g(xi,omega)=xi+chi(xi)g(omega),
    Psi_g(X(xi,omega))=X(t_g(xi,omega),omega).          (VII.1)

Set Psi_g to the identity near K. The definitions agree, because
chi vanishes on a full neighborhood of the lower radial end.
If e<[2(1+||chi'||_infinity)]^-1, then partial_xi t_g>1/2.
At each fixed angle t_g is a smooth increasing diffeomorphism of
(0,infinity) onto itself, equal to the identity near both ends;
its inverse is smooth in the angle by that strict derivative.
Formula (I.1) consequently makes Psi_g a global smooth ambient
diffeomorphism, identity off the fixed compact support shell.
No coordinate singularity at K is differentiated.

Since chi(s)=1, monotonicity sends (0,s) exactly onto
(0,s+g(omega)); it fixes K. Thus

    Psi_g(A0)=D_g                                    (VII.2)

for the entire material, not only the boundary.

For every fixed S>0, finitely many sphere charts with complex
polydisk closures in Q_S give by Cauchy's estimate a fixed
C'_S bounding the first real angular chart derivatives of g
by C'_S e. Each g is smooth, with no uniform higher derivative
bound needed. On the support shell enlarge the xi interval to
[s/4,s+1] and require e<min(s/4,1/4). In each of a fixed finite
atlas write Y=X^-1 and F_g(xi,u)=(xi+chi(xi)g(u),u).
Let M_X,M_Y>=1 bound DX,D²X and DY on these fixed enlarged
chart domains, including all chart metric constants. Then

    |F_g-id|<=e,
    ||DF_g-I||<=(||chi'||+||chi|| C'_S)e,
    D Psi_g-I
       =[DX(F_g)-DX]DY+DX(F_g)(DF_g-I)DY.             (VII.3)

Integration of D²X along the radial segment bounds the first
difference by M_X e, and |Psi_g-id|<=M_X e.
Taking the finite maximum and using identity outside the support
gives the FULL ambient norm bound

    sup_R3 |Psi_g-id|+sup_R3 ||D Psi_g-I||<=C_map e,
    C_map=M_X[1+M_Y(1+||chi'||+||chi|| C'_S)].          (VII.4)

All these constants are fixed before g. The support and
closure(D_g) lie inside B_r(0), by the explicit level ell and
r choices in S.md. Take the three distinct origin-centered radii
for the native theorem to be R_native=r, S_native=r+1,
L_native=L=r+3. Psi_g is the identity outside B_(r+1).

Section II established the EXACT condition (W) for A0 using
native f0504a2b98a31670 part 4 only after all C0–C4 inputs.
Its accepted part 2, with these radii, now supplies a fixed
delta_amb>0 such that

    sup|Psi-id|+sup||D Psi-I||<delta_amb

for a smooth map identity outside B_(r+1) gives, for every legal
matching B of D=Psi(A0),

    O_D=empty,
    B!=D implies closure(B) compactly contained in D. (VII.5)

Here E(D,B) is the unbounded component of G_D intersection G_B,
and O_D=G_D\closure(E(D,B)) is the COMPLETE known-side filled
open region, including all hidden common-fluid components.
That accepted theorem has no initial B size, norm, topology,
analytical regularity, focal-containment or nesting premise.
Its part 0 pays the actual zero-extension H1 and material-volume
continuity used in part 2. We do not infer a small closed-defect
capacity from the C1 bound.

Imposing e<delta_amb/[2(1+C_map)] pays the native hypothesis
by (VII.4). We have now earned strict nesting for every distinct
matching B without presuming any unknown response bound.

## VIII. Every distinct matching competitor is forced into the fixed core

Suppose B is a legal competitor with the same full FF4 data as D_g,
and B!=D_g. Section VII gives closure(B) compactly inside D_g.
The outgoing difference has zero full far field, so Z §2's
complete harmonic Rellich implication gives equality outside a
large sphere. Since G_D_g is connected and contained in G_B,
unique continuation gives

    U_B=U_D_g on ALL G_D_g.                           (VIII.1)

Only this paid actual domain is compared at this stage.

Let b_B=max_closure(B) xi, using the continuous extension of xi.
Since D_g has xi<s+g off K, compact strict nesting gives
b_B<s+e<ell-1/2. Also b_B>0 because a nonempty open material
cannot be contained in the zero-volume K.

If b_B>b_c, let x_* be a maximizing point. It lies off K.
It lies on partial B: if it were interior material, increasing
the nonsingular xi coordinate a little would contradict the
maximum. The entire open confocal shell

    S_B={x:b_B<xi(x)<ell}                             (VIII.2)

is actual own fluid for B, lies in the supplied real tube and
is connected by the explicit paths of I. It contains Q_ext,
because b_B<s+1/4. On that seed, F4 and (VIII.1) identify
H_g with U_B. Both solve Helmholtz on all S_B, so they agree
there by unique continuation.

Write x_*=X(b_B,omega_*). Its increasing radial path
X(b_B+t,omega_*), t>0, stays outside the WHOLE closure(B)
by maximality. Its initial part is in S_B and it reaches
the actual known exterior. Choose a sufficiently small actual
one-sided wall box at x_*, with compact closure in

    D_g intersection V intersection {b_c/2<xi<ell-1/2}.

Its exterior half-box is connected. The initial radial path
lies in it for small positive t and intersects S_B in an open
set. Unique continuation from that intersection gives H_g=U_B
throughout that actual fluid half-box. On its open wall patch M,

    H_g=0,       grad H_g=q_B nu_B,
    q_B=partial_nu_B U_B,                             (VIII.3)

with the original unnormalized field and material-to-fluid normal.

The actual q_B cannot vanish on all M. Otherwise the same
zero-extension Cauchy argument proved in IV, now for the actual
connected own exterior G_B, would give U_B=0 everywhere there,
contrary to its coefficient-one incident plane at infinity.
Choose y in M with q_B(y)!=0. Pick a constant unit phase alpha
so Re(alpha q_B(y))!=0. The real analytic function
Re(alpha H_g) has nonzero gradient there and a real analytic
zero surface. The smooth wall contained in that surface has
the same tangent dimension and projects diffeomorphically to
the common tangent plane; uniqueness of the implicit graph
makes them equal locally. This DERIVES a real analytic actual
wall patch. No analyticity hypothesis on B was used.

The holomorphic function

    A_h=(alpha H_g+bar(alpha) H_g^sharp)/2

has nonzero differential at y and is fixed by sharp. Its
complex zero graph is a smooth complex hypersurface of
dimension two. Its real graph is the wall just obtained.
Restrict H_g and H_g^sharp to this graph. They vanish for both
real graph parameters, so two successive identity theorems
make them vanish on the whole complex hypersurface germ.
Both equations, and both wall parameters, have been retained.

Because y is strictly inside D_g and off K, f_g(y)<0 in
(VI.3). It is a holomorphic unit on a small neighborhood.
Equation (VI.5) therefore puts this complex hypersurface in
{P_g=Q_g=0}, contradicting (VI.8) at y in V.

This rules out b_B>b_c. Hence every such distinct matching
competitor would have

    closure(B) subset K_b_c.                         (VIII.4)

The maximum was taken over the ENTIRE compact obstacle.
No radial representation of B, second whole confocal wall,
regularity of every zero, removal of hidden material, or
containment of the focal disk has been assumed. Its small
wall box and nonzero-conormal point may depend on B; no
constant or threshold in the proof depends on those choices.

## IX. Fixed-height energy excludes the whole core-contained competitor

By (VIII.4) and (I.7), the uniform inverse applies to this actual
B and gives (I.5). The fixed domain Omega_c of (C.4) lies wholly
in its actual G_B. It is connected and contains Q_ext and
neighborhoods of both observation sheets, by the explicit
radial/sphere paths in I. On Q_ext, (VIII.1) and F4 give equality.
Unique continuation of the SAME H_g and actual U_B on Omega_c gives

    U_B(y±delta d)=H_g(y±delta d) for y in closure(P), (IX.1)

including neighborhood traces. This argument does not claim
G_B\K is connected and does not assign values in a hidden
component by analytic continuation without a path.

If also m(e)<j_*/8, reference face approximation (C.2) and F5
give, for every y in P,

    |H_g(y+delta d)-H_g(y-delta d)|
      >= |H0^+(y)-H0^-(y)|
         -|H0(y+delta d)-H0^+(y)|
         -|H0(y-delta d)-H0^-(y)|
         -|H_g(y+delta d)-H0(y+delta d)|
         -|H_g(y-delta d)-H0(y-delta d)|
      >= j_*/2.                                     (IX.2)

There are four separate errors, each at most j_*/8.
The finite height delta was fixed before core, tube and g.

The actual material-zero extension u_B is in H1 on the ENTIRE
normal cylinder C=P+(-delta,delta)d by Z §1. It fills any
material pieces by zero and retains the actual field on every
fluid piece. No homogeneous equation through a material wall
is asserted. Its upper and lower traces equal (IX.1), since
the sheets have neighborhoods in actual fluid. For almost every
y in P its normal slice is a one-dimensional H1 function and

    |u_B(y+delta d)-u_B(y-delta d)|²
         <=2delta integral_(-delta)^delta
                             |partial_d u_B(y+td)|²dt.

This is the one-dimensional fundamental theorem and
Cauchy–Schwarz; Sobolev slicing follows by H1 approximation
on this fixed Lipschitz annular cylinder and Fubini.
Integrating and using (IX.2), the inclusion C subset B_L,
and (I.5) gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_C |partial_d u_B|²
          >= |P|j_*²/(8delta)
          > C_B².                                   (IX.3)

Thus no distinct core-contained matching B exists.
Together with VIII and the native reduction this proves (C.6).

The entire source accounting is preserved. For each such
hypothetical strict pair,

    T_B=(Delta+k²)u_B=(partial_nu_B U_B)dS_partial B,
    T_D=(Delta+k²)u_D=(partial_nu_D U_D)dS_partial D,
    T_B-T_D=(Delta+k²)(u_B-u_D).

Equality on G_D and the zero materials give
u_B-u_D=1_(D_g\closure(B))U_B almost everywhere on R3.
This retains the WHOLE shell and all original source walls.
Estimate (I.6) is still valid for the entire T_B, but the
contradiction uses the actual H1 budget, not a source norm
substituted for a slice energy. No limiting screen, vanishing
source on K or Mosco convergence has been selected.

## X. Final thresholds, quantifiers and precise remaining input

Here is the complete admissible order, including every shrinking step.

1. Fix k,d,c,a,s, then ell,r,L, the disk K and the original plane.
   Use the internal Z proof to choose epsilon_0,M_res and C_B.
2. Use the internal O proof to choose P,j_*,M_J. Choose one
   reference approximation height delta as (C.2), with
   |P|j_*²/(8delta)>C_B².
3. Choose b_c satisfying (C.2), and fix Acal, Omega_c,
   Sigma_±, Q_ext, I,K_w. Establish their exact containment and
   paths as I. Choose tau_geom by III. All of these precede g.
4. Obtain S,tau,epsilon_F,m and the actual field supply F1–F5
   from the independent forward task. A smaller positive tau
   may be obtained by restriction; all errors concern the same
   actual H_g. There is no requirement to shrink b_c or delta
   after this supply.
5. For that fixed tau and S choose h,tau_ang and Omega_2,3,4
   by III. Fix the baseline zero-set products, V,eta_* in V
   and M2 in VI. Certify C0–C4/W as II; choose chi,C_map and
   delta_amb for the actual global ambient map as VII.

Let

    epsilon_geom=min(s/4,1/4,h/2,
                         [2(1+||chi'||)]^-1),
    epsilon_pair=eta_*/[4(1+M2)],
    epsilon_map=delta_amb/[2(1+C_map)],
    theta_H=min(j_*/8,h eta_*/8).

Because m(e)->0, choose epsilon_error>0 with
m(e)<theta_H for every 0<=e<epsilon_error.
Finally choose any positive

    epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                        epsilon_map,epsilon_error). (X.1)

All inequalities in VI–IX are then strict as needed for all
||g||_S<epsilon. The only dependence on the forward quantitative
constant is through this last size choice. For m(e)=C_F e one
may take epsilon_error<=theta_H/[2(1+C_F)].
No radius, height, core or complex domain is chosen from B.
Constants may deteriorate at a fixed small positive core or
height; the proof never sends delta to zero after selecting g.

This completes the author proof of the conditional consumer
for EVERY fixed genuine axial oblate reference. The only
independent mathematical interface remaining in this result is
F1–F5 for the actual perturbed original-plane field. The off-core
quotient, both conjugate equations, finite projection stability,
critical and axial fibers, actual accessible nonzero conormal
patch, all-competitor reduction and positive-capacity exit have
all been supplied internally or through the exact accepted
native theorem with its hypotheses paid.

This last completeness assessment is author judgment, not a
verifier verdict. The modules and this integration are still
unverified; no native fact has been written. The exact C142
ellipsoid theorem, C048 fixed-domain foundation and C043phase032
mass/mask/two-source result keep their original scopes. The
accepted prolate theorem 536348d713ad1b11 supplies architectural
comparison only; its small-capacity exit is not used. General
CB uniqueness and nonaxial known-reference perturbations remain
outside this conditional theorem.
<!-- END COMPLETE_CONSUMER_PROOF -->

<!-- BEGIN FINAL_UNCONDITIONAL_INTEGRATION -->
# Final integration: supplying F1–F5 and proving the unconditional theorem

F and C below mean the complete internal statement/proof blocks above.
Neither name is a citation to an unverified external lemma. Their proofs
are part of this manuscript. We now check their common physical object,
all quantifiers, the complex-domain restriction and the final conclusion.

## A. One fixed experiment and one whole material

Fix the k,d,c,a,s of the final theorem. Both blocks use
p(x)=exp(ik d·x), with coefficient one, the same physical map X,
the same closed radius-a disk K in the plane perpendicular to d,
and the same whole graph material D_g. Their real inverse formulas
are identical: C's dimensionless discriminant is a^(-4) times
F's discriminant, and both select the unique positive xi off K.
In particular the set denoted E in F equals A0 in C, including
the open neighborhood of the disk within its material. No boundary-only
identification is being used.

F writes U_D=p+u_D with u_D outgoing. C writes U_D=p+s_D and reserves
u_D for the material-zero extension of U_D. These are notation changes
only; physical U_D and FF4 in the two blocks are exactly the same.
Every comparison in the integration concerns U_D. Every filling or
budget norm concerns C's ambient u_D. The plane is never normalized
by a continued-field norm, a flux, a source or a modal coefficient.

The two constructions of the reference also coincide. F §§3–8
construct its field from the full original-plane load and identify
it with the actual reference field on all G_A0. C's reference H0 is
the exact C142 physical continuation on all R³\K. Both solve the
real Helmholtz equation on that entire domain. It is connected,
as shown independently by the real coordinate diffeomorphism.
Their equality on G_A0 therefore gives equality everywhere on R³\K.
This identifies the reference value without any angular basis choice.
In particular F's reference face limits on a fixed interior annulus
are C's physical face limits. F's area-orthonormal sphere basis and
O's L²(-1,1)-orthonormal basis need not be identified coefficientwise;
O explicitly accounts for the factor sqrt(2pi) in its own proof.

## B. Fixed budget, reference height and then the thinner core

Follow C's order, without a perturbation or a competitor present.
Put ell=s+2+1/a, r=|c|+a sqrt(1+ell²)+2 and L=r+3.
The disk K has zero three-dimensional volume and connected complement.
The complete internal Z proof gives epsilon_0>0 and a finite M_res
for every individually smooth admissible B confined in
N_epsilon_0(K), including its entire anti-dual inverse. With its
fixed total-field load ell_p, put C_B=M_res||ell_p||_(H¹(B_L)').
This is an independently established bound for the actual whole
material-zero total field whenever that confinement is later proved.
No matching assumption occurs in selecting epsilon_0 or C_B.

Use the complete internal O proof to fix its annulus P and j_*>0.
We use these same P and j_* at every subsequent consumer step.
O gives uniform physical reference limits on closure(P), on both
sides of the disk. Select one delta>0 with

    delta<min(1, |P|j_*²/[16(1+C_B²)]),
    sup_(y in closure(P)) |H0(y±delta d)-H0^±(y)|<=j_*/8

for both signs. These conditions are simultaneous because the
reference limits are uniform and the first upper bound is positive.
In particular |P|j_*²/(8delta)>C_B². Select next

    0<b_c<min(1,s/4,epsilon_0/(4a),delta/(4a)).

Set Acal=X([b_c/4,ell]×S²),
Sigma_±=closure(P)±delta d, Q_ext=X((s+1,s+3/2)×S²), and
Omega_c=X((b_c,ell)×S²), exactly as in C. No later step changes
delta, b_c or these sets. C I proves all inclusions, including
K_b_c subset N_epsilon_0(K), both observation sheets strictly
inside Omega_c, the whole normal cylinder inside B_r, and fixed
radial/sphere paths in Omega_c joining both sheet neighborhoods
to the actual seed. All this geometry precedes any B.

The full C III reference construction gives tau_geom>0 and its
single holomorphic realization of H0 on T_(2tau_geom)(Acal).
Its real inverse coordinates are nonsingular, including at both
axes. This is the reference tube used in the remaining argument.

## C. The global forward field supplies the entire tube interface

Apply the complete construction F at this fixed reference. It gives
a finite angular width S, a positive forward radius epsilon_fwd,
a finite C_F and a connected conjugation-invariant open physical
domain mathcal D in C³ containing ALL R³\K. For every allowed
g with ||g||_S<epsilon_fwd, its actual field has one holomorphic
Helmholtz continuation H_g on mathcal D, with

    sup_mathcalD |H_g-H_0^F|<=C_F||g||_S.             (J.1)

The choices in F depend only on k,d,c,a,s. We may either perform
them now or keep the same choices made earlier from that reference.
They do not depend on the height/core or create a reverse dependency.
The full all-m inverse, original load and negative-weight test-slot
estimates are supplied in F §§1–6. Normal convergence in F §7 and
the entire-overlap outgoing Green gluing in F §8 pay this particular
global physical domain and (J.1).

The distinction between those last two steps is necessary here.
F's finite separated rectangle only has upper edge b+2=s+4.
C's ell=s+2+1/a can exceed that edge. We do not place Acal in
the rectangle or enlarge it by assertion. Acal is a compact subset
of R³\K, so it lies in the GLOBAL mathcal D already constructed
by F §8. The exterior part of that domain is obtained from the
actual full Cauchy data on a fixed physical sphere. Thus it covers
the entire Acal for every allowed a, including the stated large ell.

Let d_A be the smaller of 1 and the distance from Acal to the
closed complement of mathcal D; if that complement is empty set
d_A=1. Compactness and openness give d_A>0. Choose, for example,

    tau=(1/8)min(1,tau_geom,d_A)>0.                    (J.2)

Then the closure of T_(4tau)(Acal) is compactly inside both
mathcal D and T_(2tau_geom)(Acal). This is a sufficiently small
tube chosen AFTER the entire shell is fixed, not an assertion
about an arbitrarily prescribed tube width. All its choices
are independent of g and B. Both domains and the tube are
invariant under physical conjugation.

The C142 reference on this tube and H_0^F agree on its real
shell interior by A. The tube is connected: Acal is connected,
and its union of complex balls of any fixed positive radius
is connected. Local identity in real boxes followed by the
holomorphic identity theorem consequently gives equality on
ALL T_tau(Acal), indeed on the larger common buffer tube.
Thus the baseline in (J.1) restricted here is exactly C's H0.

Take epsilon_F=min(epsilon_fwd,1) and m(e)=C_F e on
[0,epsilon_F). This is finite, nondecreasing, m(0)=0 and
m(e) tends to zero with e. The five consumer conditions hold:

1. F1: S,tau,epsilon_F,m are fixed before every g and B; real
   holomorphy and ||g||_S are exactly the same input class.
2. F2: use the restriction of the ONE global H_g to the entire
   tube T_tau(Acal). There is no separate choice of local germs.
3. F3: the complex Helmholtz equation is retained on that whole
   tube under restriction, with the same fixed k.
4. F4: when e<1/4, every point of Q_ext has xi>s+g(omega),
   and is in the actual G_D_g. F already identifies H_g with
   the actual U_D_g at every real exterior point, so gives
   the entire fixed seed identity with coefficient one.
5. F5: restriction of (J.1), with the baseline just identified,
   gives exactly sup_T_tau(Acal)|H_g-H0|<=m(e).

Sharp conjugation in C is therefore defined on the same physical
domain, and both its equations inherit the same error bound.
C's smaller biholomorphic products Omega_2,Omega_3,Omega_4
are chosen inside this tube by its explicit III.1 estimates.
Every Cauchy derivative and division constant may depend on
this fixed tau. No uniformity as tau tends to zero is needed.

The stronger physical-face estimates of F §§9–10 remain fully
proved in the retained text, but the consumer uses only the
fixed positive-height values just supplied. It never identifies
the two physical faces or assumes one ambient H_g through K.
The reference jump and height were selected from C's complete O
proof before the core, not from an unknown perturbed field.

## D. One final positive threshold and all original competitors

With S and tau fixed, run the remaining constant choices in C
III–VII. These fix h,tau_ang, the entire reference common-zero
products and joint margin eta_*, M2, chi,C_map and delta_amb.
C II proves the exact C142 C0–C4 inputs and applies accepted
fact_id f0504a2b98a31670 part 4 to obtain (W). C VII constructs
the full smooth ambient map, its whole-material identity and
ambient C1 norm, and uses accepted part 2 at its exact radii
r<r+1<L. All of this precedes selection of g or B.

Use C X's strictly positive epsilon_geom, epsilon_pair and
epsilon_map and put

    theta_H=min(j_*/8,h eta_*/8),
    epsilon_error=theta_H/[2(1+C_F)].

Choose any

    0<epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                  epsilon_map,epsilon_error). (J.3)

For e<epsilon, m(e)=C_Fe<theta_H. Hence all geometric,
quotient, ambient-map and observation errors in the complete C
proof hold simultaneously. All quantities in (J.3) depend only
on the original fixed reference parameters and our fixed choices.
If epsilon_fwd was originally larger than the optional reference
jump threshold in F, that optional threshold may also be included
in this finite minimum; it does not change any consumer parameter.

Fix any such g. F or C VI/VII gives legality of the whole D_g.
Let B be ANY original legal CB body with its full complex FF4 data.
If B differs from D_g, C VII first gives the complete hidden-fluid
conclusion and strict closure(B) compactly inside D_g, via the
native fact just cited. This is the only native reduction; no
unknown response or confinement has been presumed.

C IV–VI proves the full three-complex-variable quotient dimension
bound, with both axial lines, singular zeros, both reflections,
generic known-wall division and fixed proper projection margins
retained. C VIII then takes the maximum of xi over the ENTIRE
closure(B). If that maximum exceeded b_c, its actual upper shell
and increasing radial path give a true exterior wall half-box.
The actual nonzero conormal yields a two-parameter analytic wall
and a common complex hypersurface, contradicting that dimension
bound. This is the complete internal argument C VIII, not an
extra confinement premise. Consequently closure(B) subset K_b_c.

Only now does the independently fixed Z budget apply to B.
C I/IX gives one connected actual-fluid region Omega_c joining
the outer equality seed to both observation-sheet neighborhoods.
Unique continuation of the same actual U_B identifies its two
values with H_g. The four separately controlled errors from the
reference jump leave modulus at least j_*/2 between them.
The material-zero u_B lies in H1 on the whole observation cylinder,
including every material and fluid piece. C IX's slice estimate
therefore gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_(P+(-delta,delta)d)|partial_d u_B|²
          >= |P|j_*²/(8delta) > C_B².

The complete Z proof, O proof and C localization/slicing proof
above justify every part of this chain. No source is deleted,
no homogeneous equation is imposed through B, and no screen
limit or capacity-small hypothesis is inserted. Thus B=D_g.
The body D_g is itself a member of its fiber, so that fiber is
exactly {D_g}. This proves the final theorem of S.md as one
unconditional author proof for every fixed axial oblate reference.

There remains no independent F1–F5 premise in this final theorem.
This is the author's completeness conclusion, not a native
correctness verdict. No gate or new fact is claimed in this round.
<!-- END FINAL_UNCONDITIONAL_INTEGRATION -->

# Exact source-only appendix for the single complete theorem

The preceding entire author proof is unchanged byte for byte. This appendix supplies complete original historical source documents and actual review records already used at the scopes stated in that proof. It makes no mathematical amendment and introduces no new native predecessor. Historical author statuses, instructions and unused conclusions remain archival source text; they do not govern this round or enlarge the new theorem. Only f0504a2b98a31670 parts 2 and 4 are used as accepted native conclusions. The full F1043/C1935 proofs, including Z/O, remain inside the unchanged author prefix.

All original source copies, requests, bindings and review cards are preserved under author_original/. The exact source access and byte ledger is SOURCE_ACCESS_AND_REQUEST_IDENTITY.json. Independent reviews are advice, not native acceptance.

## Exact archived source: SOURCE_SCOPE.md

Bytes: 15273; SHA256: f7ee15ec31ed3986d0265b01c711bb1fcc337cdd0a01be271335360893ea2901.

<!-- BEGIN EXACT SOURCE SOURCE_SCOPE.md -->
# Source scope, exact bindings and personal reading

execution_backend: PHAROS. Worker stage11a, continuation round27.
New result: AUTHOR_UNVERIFIED. No fact_submit or fact-graph write.
The final theorem has no independent continuation hypothesis, but this
author's completeness assessment is not a correctness verdict.

## Assignment, recall and the single-object boundary

Read TASK.md first, the full fixed PROBLEM.md, current
expert_guidance/GUIDANCE.md including its current 3C+3U allocation and
do-not-cite section, and both launch START_HERE documents. The current
assignment is one complete oblate integration, with no gate or automatic
next route. Old operational clauses embedded in sources are history.
Own recent local notes/events were consulted; no sibling private memory
was accessed. Query-memory and direct-proving skills were read and used.

Indexed gm_search/fact_search preceded proof work. Relevant recalled
objects were the complete actual forward, complete conditional consumer,
source/jump precedents and accepted native reference reduction. Broad
irrelevant fact-search output was screened, not counted as a full proof
reading. No new literature route or mathematical computation was needed.
The designated primary complex-analysis passages were read directly.

## The entire two unverified author inputs

F is the entire packet at
workers/stage11a/results/launch-20261021/N_OBLATE_ACTUAL_FORWARD/,
GM c8afab7059f0d46d. C is the entire packet at
workers/stage11r2b/results/launch-20261021/N_OBLATE_POSITIVE_CAPACITY_CONSUMER/,
GM 260f8d5dae37b449. The TASK explicitly designates these public sources.
They are preserved without edits under sources/forward_original and
sources/consumer_original, including all their source and receipt files.

| Source | Entire S SHA-256 | Entire P SHA-256 |
| --- | --- | --- |
| F | 40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600 | 8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe |
| C | cfc921ae76324b8d9d6f3d2cae7f1e5c4a2b55636a66bff8a85696dbf0482e4f | 06f998d104c1c95e845b38fba2af23fa89db3408d73c6f0c221e0df9e0115499 |

Personal reading this round: all F S161/P1043; all C S551/P1935,
including the complete Z S159/P452, O S208/P549, final consumer S152
and integration P918; complete F/C RESULT, SOURCE_SCOPE, SELF_AUDIT,
C CHANGE_REUSE_MAP, and both internal Z/O original source maps.
Long combined displays that truncated were followed by smaller reads
of the missing named documents. No truncated mathematical source was
used as a substitute for the whole carrying text.

Both native gm_get responses were fetched again and saved in
sources/native. Complete claim/evidence/kind and all five principal
document bodies were compared against the supplied native payloads.
Both entries remain unverified proof_attempts with null fact_id.
These complete native comparisons are identity checks; they neither
verify the claims nor imply a new independent read of administrative
receipts. The full F/C proofs are internal here, never predecessors.

The complete Z blocks are byte-exact. O in C has exactly the two
previously documented punctuation corrections, with original O files
preserved in modules/O_original and corrected O in modules/O. This
integration introduces no further source change, omission or normalization.
All entire-block line/byte ranges are in CHANGE_REUSE_MAP.md and
BYTE_BINDINGS.json. The final original-copy comparison checks every
file in both copied input packets against its designated original.

## Native accepted input, at its actual scope

Direct native fact_get retrieved f0504a2b98a31670. Its entire current
405-line statement was read, including physical definitions, original
C0–C4, analytic carrier input, W, all ambient-map conditions and parts
0–6. The exact current statement is saved and also included in P.md.
Its original AUTHOR_UNVERIFIED header is frozen author text, not the
current graph status. This round did not reread its entire accepted
proof. C's prior full native readback is preserved unchanged.

Only parts 2 and 4 are used as native conclusions. C II pays all the
exact C0–C4 for the oblate reference before part4 yields W. C VII pays
the full ambient smooth map, C1 bound, identity outside the fixed ball,
whole-material image and three radii before part2 gives the complete
hidden-fluid/strict-nesting reduction. No capacity conclusion is used.

Accepted 536348d713ad1b11 is prolate method provenance, acknowledged in
F and the source archives. All required weighted angular and inverse
arguments are reconstructed in F; its prolate theorem is not invoked
to deduce any oblate geometry or full-fiber assertion. Neither it nor
the accepted sphere result c9b870abbc056ca4 is widened by citation.

## Historical carrying proofs and actual original reviews

The read-only original repository is this project's
materials/rethlas-history-20261021/repository.git. The common original
path prefix is

    research/SPRINT-10D-20260905/A01/independent_relay_001/

Exact paths, commits, file byte lengths and SHA-256 measurements for
each checked object are in SOURCE_BINDINGS.json. The checks read only
the explicitly named Git blobs in that project mirror, not another
project or a broad repository tree. They are local identity checks,
not fresh remote authentication. Original copies and all preexisting
review/request/return binding files are retained unchanged.

**C142.** Commit f4788f132341cad3e94de5e98ab789add29b72bb;
suffix continuation_142/activations/20261015T170717Z/publication/archives/.
The candidate source is candidate_001/files/math/PROOF.md, SHA
f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
The actual review is accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json,
SHA caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421;
its run is 20261015T174455Z_bf98fee39a42, correct/zero errors/zero gaps
for exact T_ell. The actual ACCEPTANCE separately binds S/P/response.

This round personally read its complete mathematical statement lines
1–28, P1–1019 (every carrying section through the direct oblate endpoint),
the entire DOMAIN_AND_VISIBLE_WALL, actual response and acceptance,
and the relevant dependency declarations. P1–1018 and the mathematical
statement are included internally with exact bytes. No new reading
of its later sphere reconstruction or appended historical task is claimed.

Used content: actual oblate geometry and full differential identity;
complete spectrum and original-plane loading; actual outgoing radial
normalization and fixed-domain initial derivative; both complete Green
layers and single-valued mode continuation; all derivative tails and
whole-field physical identity; full-Q two-phase growth with its nonzero
oblate phase correction; compact-cut law and same-line carriers;
actual wall Cauchy argument; full current-coordinate layer energy;
direct alpha=0 endpoint. Exact ellipsoid uniqueness remains old credit.
It is not by itself a claim about perturbed common-zero sets.

The original C0–C4 is preserved as
extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md,
same commit, SHA 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
This round read and checked the entire identical block in native f0504.
Its separate original criterion review identity remains
20261015T183053Z_461eca6eceb8, as recorded in the accepted native source
and C. That separate review was not freshly reread here; the current
criterion conclusion is consumed through accepted native f0504.

**C137 packet002.** Commit 99e34bc1c748dda09f0130ed9220dc87be4813da;
suffix continuation_137/activations/20261015T031630Z/publication/archives/
final_001/files/math/. Personally read its complete S171, P70–155
(complete Lemma2), P306–341 (original total-field load), complete actual
review and FINAL_PACKET_BINDING. The complete S and those carrying P
blocks are internal in this manuscript. S/P hashes are
62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4 and
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38.
The actual review_002/ACTUAL_RESPONSE.json hash is
f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121;
original run 20261015T040241Z_62bfffa4d9dc was correct/zero/zero.
Its earlier packet001 rejection is not confused with this actual result.
Only the complete outgoing foundation and exact original load are used;
no source-annihilator or triple-resonant-family conclusion is imported.

**C048.** Commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848;
suffix continuation_048/phase038/native_phase_038/P.md, SHA
869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.
Complete Appendix F, P3–43, was personally read and is reproduced.
The original service_1/results/20260917T190308Z_c30c32f81f82/
verification.json and foundation_audit.md were read completely.
The actual correct/zero/zero review is for its original A–C; the
present use is the fixed smooth-obstacle inverse/whole radiation
foundation only. Its prolate full-layer exclusion is not used as
an oblate result. Its unused old amplitude pointer is not a premise.

**C140/C139.** C140 candidate commit
c7189317c2cfe897a3077d80c41489dd2d02114f; suffix
continuation_140/activations/20261015T110126Z/publication/archives/
candidate_001/files/math/PROOF.md, SHA
9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.
The complete carrying Lemmas5.1–5.2, P465–591, were personally read
and reproduced, as was their complete reconstruction in C142.
The actual original review was read; run20261015T114133Z_bedc304362fe
is correct/zero/zero for exact prolate T_pro, final commit
fd8d23eb97c6070b1a60b23fe233238d9f388389, response SHA
99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06.
All supplied request/response/final bindings match their fixed Git blobs.
No whole C140 source reread or prolate-geometry transfer is claimed.

C139 at commit6a5d2a2dc566e78aaf92dfedae0cbd329ba58848 has suffix
continuation_139/activations/20261015T091130Z/publication/archives/
final_001/files/math/PROOF.md, SHA
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
Its complete §2.2 local curve construction P88–95 and complete actual
original response were personally read; the source block is internal.
Only this local analytic-set input and the explicitly reconstructed
physical wall reasoning are relevant. Its exact-ball theorem retains
credit; no fresh whole-sphere-proof reading is claimed.

**C043/C029.** C043 phase032's full original source and actual-review
archive is retained unchanged from C. Its complete Z-method source
map was read, with precise old decreasing-family, retained-space,
mass/mask/strong-gradient/two-distinct-source scope. This round did not
freshly reread every original C043 proof/review. Its results are not
premises in the new internally proved one-sided-confinement Z argument.
C029's earlier particular C3 neighborhood of B_(4/k) against arbitrary
competitors remains acknowledged; it is not claimed as this increment.

## Primary finite-dimensional complex analysis

Jean-Pierre Demailly, Complex Analytic and Differential Geometry,
version2012-06-21; primary URL
https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf.
This round directly read the fixed project text lines5555–5618 and
6222–6292, including II-5.7–5.9 and proofs, II-8.1–8.2 and full proofs,
printed pp.104,116–117. PDF SHA is
d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1;
text SHA is b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35.

C V states the complete used compact-analytic-subset and finite-map
dimension assertions and pays their hypotheses on finite-dimensional
analytic subsets of coordinate balls. Its side-boundary proof works
for changing pairs, without an infinite-dimensional parameter theorem.
C VI proves the integral division formula directly. No other paper,
new fixed-m asymptotic or Mosco result is imported. DLMF references
in the unchanged F/O proofs remain their original normalization checks;
no new web search or fresh online-reading credit is claimed here.

## Independent review, exact versions and limits

Read completely and preserve unchanged under sources/reviews:

* N_ZERO_VOLUME_AND_OBLATE_JUMP_WHOLE_REVIEW.md: complete original Z/O
  readings and exact byte ledger, ADVICE_ONLY; its two punctuation
  findings are exactly the preexisting C editorial fixes.
* N_OBLATE_FORWARD_WHOLE_INDEPENDENT_REVIEW.md: complete F S/P and
  actual-source reading, ADVICE_ONLY, no carrying gap found.
* N_OBLATE_CONSUMER_WHOLE_INDEPENDENT_REVIEW.md: complete new C
  integration with exact whole Z/O reuse and F interface, ADVICE_ONLY,
  no carrying gap found. This new card was read after it appeared.
* N_POSITIVE_CAPACITY_FIXED_HEIGHT_ARCHITECTURE.md: main's ordering
  advice; the mathematics is paid internally, not taken as a fact.

While this packet was being assembled, the consumer review card acquired its
completed final-integration appendix. The earlier copied version was
preserved as versions/N_OBLATE_CONSUMER_BEFORE_FINAL_APPENDIX.md, and
the exact update is versions/CONSUMER_REVIEW_UPDATE.diff. The entire
added appendix and its changed source-reading qualification were read.
It covers the exact current S821/P5206, all15 blocks, the complete
233-line final integration and its change/reuse map. Its S/P hashes
match BYTE_BINDINGS.json. It explicitly distinguishes reused exact
whole-proof reading credit from newly read text. The later author
RESULT/SOURCE_SCOPE/SELF_AUDIT, native publication/readback and round
report were not part of that completed reviewer reading.

The final interface finding remains ADVICE_ONLY and was independently
checked by this author. No mathematical repair was requested. Both
input packets and the current final S/P therefore remain exact; no
pre-fix mathematical version or new correction diff is needed. Original
O pre-fix bytes/diff remain untouched. Main retains the gate decision.

## Administrative identity and operations

assemble.pl and check_sources.pl are document-only copying, extraction,
byte-offset and SHA-256 checks; they perform no mathematical computation.
The original-source checks, whole native evidence comparisons, source
module extraction, current TASK equality and final block offsets all
pass in SOURCE_BINDINGS.json: 181 checks, zero failures. One transient
public-review identity check caught the simultaneous completion of the
review appendix; the pre-update card and exact diff are preserved as
specified above, and the refreshed final card passes. No mathematical
proof byte changed. These checks are not mathematical verification.

One full native proof_attempt publishes the final S/P and all principal
author documentation, followed by exact native readback. No partial
module is submitted, and no fact_submit is made. The only new writes
are own output/local memory, authorized native GM publication and the
mandatory project-level worker report. No new actor, model/account,
Goal, root/truth record, private sibling memory, other project/C158 or
outward publication is involved. The assigned natural boundary is
the completed author object and report, not general-CB acceptance.

<!-- END EXACT SOURCE SOURCE_SCOPE.md -->

## Exact archived source: sources/consumer_original/sources/C048/P.md

Bytes: 29812; SHA256: 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C048/P.md -->
# Full carrying proof for the exact selected statement

# Appendix F: actual outgoing foundation (complete frozen text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




# Complete independent argument for the confocal design

## 1. Geometry and the exact fixed-frequency operator

We use the symbols and fixed original k,d,c of the final statement. Write q=kc>0 and P(xi)=xi^2-1. The map

 X(xi,omega)=(c sqrt(P) omega_1,c sqrt(P) omega_2,c xi omega_3)

is a smooth diffeomorphism from (1,infinity) times S^2 onto R^3 minus the focal segment. Its inverse is the displayed distance formula in the statement. Indeed squaring the two focal distances gives the usual sums and differences 2c xi and 2c eta, and the defining ellipsoid identity gives |omega|=1. Conversely substitution recovers both distances. This also proves one-to-one coverage. All formulas are smooth off the focal segment: the distances to the two foci are smooth away from them, xi>1, and division by sqrt(P) is harmless. This product description includes BOTH physical axes through ordinary sphere charts; the longitude chart alone is not the definition at a pole.

Away from the poles, in (xi,eta,phi) with omega=(sqrt(1-eta^2)cos(phi),sqrt(1-eta^2)sin(phi),eta), direct differentiation of X gives the diagonal metric

 h_xi^2=c^2(xi^2-eta^2)/P,
 h_eta^2=c^2(xi^2-eta^2)/(1-eta^2),
 h_phi^2=c^2 P(1-eta^2),
 dx=c^3(xi^2-eta^2)d xi d eta d phi.

The orthogonal-coordinate divergence formula follows by the change of variables in integral grad u dot grad test. Multiplying (Delta+k^2)u by c^2(xi^2-eta^2) gives

 [partial_xi(P partial_xi)+Delta_(S^2)+(1/P)partial_phi^2+q^2 xi^2-q^2 eta^2]u=0.       (1)

Here the coefficient splitting is the EXACT identity

 (xi^2-eta^2)/(P(1-eta^2))=1/P+1/(1-eta^2).

The operator in (1) is smooth on each (1,infinity) times S^2: partial_phi is the smooth infinitesimal axial rotation field, including its zeros at the poles. Thus the calculation on the dense longitude chart extends across both axes by continuity for smooth functions, and distributionally by the product-coordinate change of variables. No singular axis boundary condition has been omitted.

## 2. Complete angular eigenbasis, including every azimuthal mode

On L2(S^2) define the nonnegative form

 b(Y,Z)=integral_(S^2)(grad Y dot grad conjugate(Z)+q^2 eta^2 Y conjugate(Z)), domain H1(S^2).

It defines A_q=-Delta_(S^2)+q^2 eta^2. Here are the compactness and spectral details needed below. The usual harmonic homogeneous polynomials restricted to the sphere give an orthonormal basis with eigenvalues l(l+1). Completeness follows because every polynomial restricts to a sum of spherical harmonics (successively subtract multiples of |x|^2 to remove its Laplacian), while polynomials are dense in continuous functions on the sphere and hence in L2. Polynomial density can be obtained by extending a continuous sphere function to a cube and using the multivariable Bernstein polynomial approximation. The squared L2 tail above angular order N of an H1-bounded set is at most [N(N+1)]^-1 times its gradient energy. Finite head compactness therefore proves H1(S^2)->L2(S^2) compact. The integration-by-parts identity for the harmonic polynomials extends by density to H1.

The form b+the L2 inner product is coercive and bounded on H1. Its Riesz solution operator from L2 to H1, followed by the compact inclusion into L2, is compact, positive, selfadjoint and injective with dense range. The compact selfadjoint spectral construction is obtained by successively maximizing its quadratic form on orthogonal complements; a remaining nonzero operator would have a positive maximum and another eigenvector, while compactness forces the eigenvalues to tend to zero. This yields a complete orthonormal eigenbasis of A_q, with real eigenvalues Lambda_j>=0, finite multiplicity and only finitely many Lambda_j below any fixed bound. Each eigenfunction is smooth. For this last assertion, in a smooth sphere chart the equation is uniformly elliptic with smooth coefficients. Tangential difference quotients of a localized weak equation give H2, and successive differentiated equations give H^(r+2) from H^r; finite charts and Sobolev embedding give smoothness. This is the same fixed-chart elliptic estimate mechanism proved for the actual physical fields in the appended foundation, with no varying geometry estimate.

A_q commutes with the unitary axial rotation group. Each of its finite-dimensional eigenspaces is therefore a unitary representation of the circle. A commuting family of unitary finite matrices has a simultaneous orthonormal diagonalization; each resulting continuous character of the circle is exp(i m phi) for an integer m. Consequently the basis can be chosen so that

 A_q Y_j=Lambda_j Y_j, partial_phi^2 Y_j=-m_j^2 Y_j, m_j in Z.                (2)

This includes both signs of m and every multiplicity. Completeness is in the WHOLE sphere space, not just in the zonal subspace. Individual Y_j and all their angular derivatives are bounded on the compact sphere, including its poles.

There is also a nonzero smooth REAL ZONAL eigenfunction Y_0. To obtain one without assuming a special-function expansion, restrict b to the nonzero closed zonal subspace. The same compact selfadjoint construction supplies a real eigenfunction there. The circle average of any test function is zonal, and both b and the L2 pairing against a zonal function equal their pairings against that average. The restricted weak eigen-equation therefore holds against all tests. The same elliptic regularity proves smoothness on the whole sphere. Its eigenvalue will be denoted Lambda_0; no positivity or simplicity of this angular eigenvalue is needed.

Normalization check against the retrieved primary formulas: DLMF 30.13.E9 and Dunster arXiv:1601.00699, equation(1.20), write their angular equation using lambda_D+q^2(1-eta^2). Our eigenvalue is Lambda=lambda_D+q^2, NOT lambda_D. All estimates below use our nonnegative Lambda. These references check the formulas; their special-function asymptotic theorems are not proof premises here.

## 3. Whole-shell energy eliminates the full high tail exactly

Suppose a smooth Helmholtz field U on a neighborhood of the closed shell a<=xi<=b has zero trace on xi=a,b. Smooth up-to-boundary traces from either side suffice. Pull it back by X and define its COMPLETE angular coefficients

 r_j(xi)=integral_(S^2) U(X(xi,omega)) conjugate(Y_j(omega)) d omega.

They are smooth in xi, including one-sided derivatives at the endpoints. Testing (1) against Y_j and using (2) yields

 (P r_j')'+[q^2 xi^2-Lambda_j-m_j^2/P]r_j=0,
 r_j(a)=r_j(b)=0.                                                       (3)

Integration of (3) times conjugate(r_j), with its exact zero endpoint values, gives

 integral_a^b P|r_j'|^2 + integral_a^b(Lambda_j+m_j^2/P)|r_j|^2
       =q^2 integral_a^b xi^2|r_j|^2 <=q^2 b^2 integral_a^b |r_j|^2.       (4)

Every coefficient with Lambda_j>q^2 b^2 is therefore identically zero. Since there are only finitely many remaining indices, completeness of the full angular basis gives the EXACT finite identity U=sum_j r_j Y_j on the shell. Equality first holds in L2 on each sphere; both sides are smooth, so it is pointwise and hence an identity on the open shell. There is no cutoff error, finite-data approximation, omitted azimuthal mode or inference from a small numerical residual.

## 4. The finite field continues on the ACTUAL exterior and decays

For each remaining index, equation(3) has smooth real coefficients and P>0 on (1,infinity). Initial data at any interior point continue uniquely over every compact subinterval of that interval; the first-order linear system estimate precludes finite-interval blowup. Thus r_j extends to all xi>1. The resulting finite V=sum r_j(xi)Y_j(omega) is a smooth Helmholtz field on the complement of the focal segment, by (1) and the smooth product coordinates. No continuation through the focal segment is asserted or needed.

For completeness ALL solutions of each fixed radial equation have the decay needed here, irrespective of incoming/outgoing phase. Put v=sqrt(P)r_j. Removing the first derivative gives

 v''+[q^2+W_j(xi)]v=0,
 W_j=(q^2-Lambda_j)/P+(1-m_j^2)/P^2.                                  (5)

For example, if B=2xi/P, then B'/2+B^2/4=-1/P^2, which verifies the last sign and the m term directly. W_j is real and integrable on every [xi_0,infinity), xi_0>1. For complex v the positive energy E=|v'|^2+q^2|v|^2 obeys

 |E'|=| -2 W_j Re(v conjugate(v')) | <= (|W_j|/q)E.

Integrating this scalar inequality gives a finite bound on E. Hence r_j=O(1/xi). Since only finitely many j remain and |x|^2=c^2(xi^2-1+eta^2), V=O(1/|x|) uniformly in physical direction at infinity. This proof is at the original fixed q, not a large-frequency approximation or an exchange of a mode cutoff with infinity.

Now take the ACTUAL U_a for D_a in statement(A), and suppose it has zero WHOLE trace on partial E_b. The free shell E_b minus closure(E_a) contains no C, so section3 applies; the actual zero trace at partial E_a and fixed boundary regularity are supplied by the physical Dirichlet problem. The focal segment is strictly inside E_a. Therefore V is defined on the entire connected G_a=R^3 minus closure(D_a). U_a-V solves Helmholtz there and is zero on the open shell. Unique continuation gives U_a=V throughout G_a. For clarity, the constant-coefficient continuation fact follows by lifting w(x) to exp(ks)w(x), which is harmonic in four real variables; harmonic mean-value derivative estimates imply local analyticity, and overlapping balls propagate zero on a connected domain.

The actual field also obeys U_a=p+s_a with s_a outgoing and s_a=O(1/|x|) uniformly at infinity, by the full outgoing foundation appended below. Since |p|=1, this contradicts V=O(1/|x|). C has not been deleted: it is still part of G_a's excluded boundary, and the continuation took place only in this actual connected exterior, never inside C or in an inaccessible cavity. No normal-derivative source was set equal to zero from a moment identity.

If D_a,D_b had equal full complex far fields, the difference of their scattered fields would be outgoing with zero far field in G_b. The Rellich expansion and connected-exterior continuation in the complete foundation make the fields equal in G_b. Since closure(C) is separated from E_b, U_a is smooth through partial E_b. U_b has zero whole exterior trace there, so equality implies U_a=0 on all of that surface. The preceding contradiction proves the far-field assertion. Smoothness also implies that its L2 residual cannot be zero. This proves(A), with the same coefficient-one p throughout.

## 5. An exact excited cavity with a WHOLE internal zero wall

Choose any a>1 and the real smooth zonal eigenfunction Y_0 from section2. Let R be the real solution on xi>1 of

 (P R')'+[q^2 xi^2-Lambda_0]R=0, R(a)=0, R'(a)=1.                       (6)

Its nontriviality is fixed by these exact initial data. Every zero in xi>1 is simple, because value and first derivative both zero would force the linear ODE solution to vanish identically. There are infinitely many zeros tending to infinity, as the following elementary oscillation argument shows. For v=sqrt(P)R, equation(5) has Q=q^2+W>=q^2/2 for all sufficiently large xi. Set q_0=q/sqrt(2). The vector (v,v'/q_0) is never zero, so it has a continuous lifted polar angle with v=rho sin(theta), v'=q_0 rho cos(theta). Differentiating these two identities and using v''=-Qv gives

 theta'=q_0 cos^2(theta)+(Q/q_0)sin^2(theta)>=q_0.

Thus theta crosses all sufficiently large multiples of pi, yielding infinitely many simple zeros. At a, R'(a)=1 gives a right interval with R positive and no zeros; zeros have no finite accumulation by uniqueness and continuity of R'. Accordingly the first zero b>a and the next h>b exist and satisfy 1<a<b<h exactly. No decimal root or precision assumption is needed.

The field v_0(X(xi,omega))=R(xi)Y_0(omega) is smooth and nonzero in the bounded connected cavity Omega=E_h minus closure(E_a), including the axes, and has zero whole traces at xi=a,b,h. It lies in H_0^1(Omega) and solves -Delta v_0=k^2 v_0. Therefore it is in the COMPLETE Dirichlet eigenspace E and in Z. The compactness/spectral argument for this bounded smooth domain is the usual form construction spelled out here: extend H_0^1 functions by zero into a containing cube; Fourier tail bounds make the inclusion in L2 compact, and the shifted gradient form is coercive. Its compact positive selfadjoint inverse has a complete eigenbasis with finite multiplicities, by the maximizing argument from section2. Hence the complete E and its trace kernel Z are well defined and finite dimensional even if other modes share k^2.

Since R changes sign across its simple zero b and Y_0 is a real nonzero function somewhere, v_0 changes sign on two open subsets of the connected cavity. A lowest Dirichlet eigenfunction has no such sign change. Here is the needed positivity argument, rather than an assumed spectral simplicity. A real Rayleigh minimizer may be replaced by its absolute value preserving the norm and energy. The nonnegative minimizer obeys -Delta w=lambda_1 w and is smooth; lambda_1>0 follows from the cube Poincare inequality. On any interior ball the Laplace Green representation expresses w as the nonnegative harmonic extension of its boundary values plus the positive Green potential of lambda_1 w. If w has an interior zero, both nonnegative terms there vanish, so w vanishes on that ball; unique continuation makes it zero everywhere, a contradiction. Thus |w| is strictly positive inside. Every real lowest eigenfunction has constant sign. The sign-changing v_0 therefore cannot have eigenvalue lambda_1. This proves the excited assertion in(B). It asserts neither a physical incident wave for v_0 nor excitation of this auxiliary cavity field by p.

## 6. Actual analytic apertured obstacles for this excited design

Let Delta=ell-h and g(xi)=(xi-h)(ell-xi). The inequality defining C_epsilon is supported strictly in h<xi<ell, where the focal segment is absent. On this region g(1-eta) is a real analytic physical function. At its positive level epsilon^2, g>=epsilon^2/2; thus the level is separated from both xi=h and xi=ell, so there are no boundary pieces on these end surfaces. Its only possible angular critical points are the poles eta=+1,-1. The north pole has value zero and is excluded. At the south pole the radial derivative is 2g'(xi), which vanishes only at xi=(h+ell)/2; its value is Delta^2/2, larger than epsilon^2 under the stated bound. At all other points the angular gradient is nonzero. Thus the positive level is regular everywhere, including both axes in physical coordinates. It is compact and its defining gradient does not vanish. The implicit function theorem proves a smooth real analytic two-sided hypersurface bounding the strictly positive side, hence a bounded one-sided analytic obstacle.

Its interior is connected: at fixed xi rotate toward eta=-1, increasing 1-eta and remaining in the strict superlevel. The allowed xi at eta=-1 are exactly the one interval 2g(xi)>epsilon^2, so the south-axis path connects these points. Its complement admits a free aperture around the north axis eta=1. More explicitly, a point with h<xi<ell outside closure(C_epsilon) can be moved at fixed xi toward eta=1, monotonically decreasing g(1-eta), and then moved along the north axis to arbitrarily large xi. A point outside E_a with xi<h can first move on its constant-xi ellipsoid toward the north axis, without encountering either E_a or C_epsilon, and then move outward there. Points with xi>ell are already in the obstacle-free outer region. Boundary-level cases are not exterior points; the same paths for every actual exterior point have strict margin from the obstacle. This proves connectedness of the open exterior of E_a union C_epsilon. The identical argument with b in place of a proves it for E_b union C_epsilon. Standard sphere charts cover the axis endpoints of these paths. No limiting disconnected region has been used as an original exterior.

The components are separated, and closure(E_b) lies strictly inside E_h. Both unions are therefore bounded one-sided analytic original obstacles. For xi<ell the coordinate norm identity gives |x|<c ell, proving fixed bounded support. Their volume difference is precisely E_b minus closure(E_a), since the same C_epsilon is disjoint from both. Its volume is positive: |E_t|=(4pi/3)c^3 t(t^2-1), strictly increasing for t>1. The complete actual scattering solutions for each positive epsilon exist and are outgoing by the appended foundation, with exactly the prescribed p. Apply(A) to this C_epsilon to obtain the strict positive residual and unequal full data at every positive aperture. This proves(C). No conclusion about epsilon->0 amplitudes, resonance detuning or a uniform residual lower bound is extracted from this argument.

## 7. Dependency, literature and reproduction boundary

All new spectral, geometric, oscillation, continuation and radial-decay arguments are supplied in sections1--6. The complete fixed-obstacle outgoing foundation F is included byte-exact before this argument. Only its actual existence/uniqueness, fixed-boundary regularity, O(1/r) outgoing behavior and full Rellich implication are used. Its parameter-analyticity clauses are unused. The alternative forward-reference to an amplitude identity is unnecessary: F includes its full Wronskian proof. No assertion is imported from a historical correct verdict or a missing parent.

Primary formula records: NIST Digital Library of Mathematical Functions, chapter30, sections30.13(i)--(v), equations30.13.E6,E9,E10 (https://dlmf.nist.gov/30.13); paper_id DLMF30.13, theorem_id not applicable, arXiv not applicable. The specific checked formulas are exactly the metric/Laplacian/separated equations displayed in sections1--2, with Lambda=lambda_D+q^2. T. M. Dunster, Asymptotics of Prolate Spheroidal Wave Functions, paper_id arXiv:1601.00699v3, equations(1.1),(1.20),(2.1), theorem_id not applicable, was downloaded and its local definitions and first-derivative-removal computation read. Its gamma->infinity, bounded-m asymptotic theorems are NOT used for our fixed-q/all-m argument. Equation(2.1), after the eigenvalue shift, matches(5). Our integrable-potential energy proof establishes the needed statement for ALL radial solutions independently, without its Floquet/Bessel-series or other uninspected parent results.

Reproduction is analytic: check the coordinate differentiation and eigenvalue shift; reconstruct the compact angular spectral basis; integrate every radial equation with BOTH exact wall values; apply the finite radial energy estimate on the actual connected exterior; construct the consecutive zeros by the displayed Prüfer equation; and check the explicit positive-level gradient and exterior paths. There is no numerical certificate, chosen finite cutoff, claimed interval computation or package dependency. build.py materializes the exact statement/proof/request using UTF-8 write_bytes and copies only F from the frozen source. Checksums locate the artifacts but are not mathematical premises.

First unsupported extension: nonconfocal whole-wall conditions do not give the separate endpoint equations r_j(b)=0 for a single common b. Thus(4), and the finite angular conclusion, cannot simply be applied to arbitrary original pairs. A nonzero element of the constructed Z is an auxiliary cavity eigenfield, not an ACTUAL forced-plane amplitude. The actual endpoint has been excluded for this confocal design only. No terminal original success follows.


# Main selected theorem

## statement

# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope: this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

## proof

Part(A) is established in sections1--4, part(B) in section5 and part(C) in section6, using the complete included foundation F. Section7 records exact dependencies and limitations. No other assertion is included.

<!-- END EXACT SOURCE sources/consumer_original/sources/C048/P.md -->

## Exact archived source: sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json

Bytes: 1186; SHA256: 3b4a7a09b0c0957c264e354af20a16bbf4cde68524aa7ded4dbd1efd3f881e1e.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json -->
{
  "verification_report": {
    "summary": "PROVED for the exact selected statement (A)-(C). Sequential verification of Appendix F and sections 1-7 found no critical mathematical errors or proof gaps. The full angular basis and two whole-wall conditions yield an exact finite expansion; radial decay and continuation in the actual connected exterior then contradict the prescribed plane wave. Consecutive simple radial zeros construct a sign-changing member of the full cavity eigenspace, and the analytic aperture obstacles satisfy the required geometry for every allowed positive epsilon. Primary formula checks confirm Lambda=lambda_D+q^2 and equation (5): [DLMF 30.13](https://dlmf.nist.gov/30.13), [Dunster, equations (1.1), (1.20), (2.1)](https://arxiv.org/pdf/1601.00699v3). The DLMF angular pointer should read E10 rather than E9, and the unused amplitude-identity pointer is stale; neither affects a mathematical inference. This verdict establishes only the stated confocal nonattainment result, not general uniqueness, a uniform residual bound, or a resonant-limit claim.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
<!-- END EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json -->

## Exact archived source: sources/consumer_original/sources/C048/ORIGINAL_FOUNDATION_AUDIT.md

Bytes: 7983; SHA256: e765f73b8beaa5bbb92facf48f68fec5a25208b5d9fd3950abff17b993b47cf4.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_FOUNDATION_AUDIT.md -->
# Independent Appendix F audit

Run: `20260917T190308Z_c30c32f81f82`

RH_MODE: `AUDIT_RH`

Allowed history: supplied statement, supplied proof, repository contract, and verification skill. No historical correctness result was used. This note audits Appendix F only and does not promote a project claim or issue the root verification verdict.

## Hypotheses and scope

The applications have a fixed bounded one-sided smooth obstacle, connected full exterior, an enclosing sphere separated from the obstacle, real frequency k > 0, and the specified incident plane wave. The empty obstacle is included. Complex frequencies are considered only in a sufficiently small neighborhood of k for analytic dependence. Smoothness constants are for this fixed geometry.

## Checks in textual order

1. **Trace, extension, compactness.** A finite cover of smooth boundary charts and reflection produces an H1 extension to a larger cube. Fourier truncation gives compactness in L2. The same construction on the sphere gives its trace Sobolev spaces. No uniformity over changing obstacles is needed.

2. **Reference-form coercivity.** If the asserted lower bound failed, an H1-normalized sequence with vanishing gradients and outer traces would have a strongly L2-convergent subsequence. Its gradient-zero limit is constant on connected X; the convergence is then strong H1, so its outer trace is zero and its constant is zero, contradicting normalization. Connectedness of X follows from connectedness of the full exterior and the obstacle-free spherical collar. For a fully explicit path argument one may take a finite polygonal exterior path and replace its finitely many excursions beyond the sphere by collar arcs. The upper bound is the ordinary trace inequality. The argument also applies when D is empty.

3. **Hankel polynomial.** The supplied formula is the outgoing spherical Hankel function. Its leading coefficient is (-i)^(l+1). On putting j = l-m, the coefficient relative to the highest inverse power is

   `(-i)^m/m! * product_{h=0}^{m-1} 2(l-h)/(2l-h)`,

   which verifies the stated B_l factorization, including l = 0. Each product factor is `1-h/(2l-h)` and lies in [0,1]. For m <= l its distance from one is at most the sum of `h/l`, namely `m(m-1)/(2l)`. The missing tail m > l is bounded by `m^2/l`. Summability of `m^2 M^m/m!` proves the asserted uniform O(1/l) bound. Cauchy's formula on a larger disk proves every fixed derivative bound, and division by the nonvanishing limit exp(-iz) proves `B_l'/B_l = -i + O(1/l)`.

4. **Wronskian and denominators.** For l = 0, j_0 = sin(z)/z and y_0 = -cos(z)/z give W = 1/z^2. The recurrence `h_{l+1} = (l/z)h_l - h_l'`, directly verified from the finite polynomial, preserves this Wronskian: on vectors (f,f') the raising operation has matrix

   `[[l/z, -1], [1-l(l+2)/z^2, (l+2)/z]]`,

   whose determinant is one. Therefore j_l and y_l cannot vanish simultaneously at positive real z. Finitely many low denominators remain nonzero near k, and the B_l estimate treats all sufficiently high denominators uniformly. There is no zero-frequency issue because this neighborhood can avoid zero.

5. **DtN, analyticity, and compact perturbation.** Logarithmic differentiation gives exactly

   `T_lambda,l = -(l+1)/R + lambda*(i + B_l'/B_l)`.

   The remainder is O(1/l), uniformly on a complex neighborhood of k. In the H^(1/2) to H^(-1/2) norm, the diagonal tail is O((l+1)^(-2)). Thus the difference from the static reference operator is compact and is a locally uniform limit of finite-dimensional holomorphic operators. The full DtN has order one and is bounded in the stated spaces. The volume perturbation is compact by the already established L2 compactness; the boundary perturbation is compact by composition with the trace maps. The resulting operator is I plus a compact operator, of Fredholm index zero. The proof's compactness/Fredholm argument is sufficient for this standard Hilbert-space fact.

6. **Real-frequency injectivity.** The Wronskian yields

   `Im(T_k,l) = k*Im(h_l'/h_l) = 1/(k R^2 |h_l(kR)|^2) > 0`.

   The imaginary part of the homogeneous variational equation therefore forces every outer trace coefficient to vanish. The outgoing extension matches the variational normal derivative and is a weak Helmholtz solution across the artificial sphere. It is zero outside the sphere; interior elliptic regularity and unique continuation then give zero throughout the connected exterior. There is no hidden interior Dirichlet-eigenvalue exclusion.

7. **Outgoing extension and trace matching.** The supplied B_l bound also justifies the harmonic extension used in the preceding step. On each fixed collar outside R, the high-mode ratio is bounded by `C (R/r)^(l+1)`, while its radial derivative is bounded by an additional factor O(l+1). Radial integration gives an H1 bound controlled by `sum (l+1)|f_lm|^2`, which is the H^(1/2) trace norm. This gives the asserted trace and normal derivative without imposing extra smoothness on the original trace.

8. **Existence and analytic dependence.** Index zero and injectivity give invertibility at real k. The ordinary local Neumann-series argument gives an analytic inverse nearby. The incident-wave boundary forcing has the stated sign: `partial_r U - T U = partial_r p - T p`. The variational solution has zero whole inner trace and its difference from p satisfies the exact outgoing relation. The fixed smooth Dirichlet boundary estimates described in the proof give all local Sobolev regularity and, with the H1 Cauchy integral or parameter-difference equations, analytic dependence in those norms.

9. **Far field and Rellich.** The inverse Hankel factors decay factorially in l. For clarity, the uniform large-r asymptotic does not require exchanging an uncontrolled mode limit with infinity: the sum of absolute coefficients of the finite radial polynomial at r_0 > R is bounded by `(2l-1)!!/(k r_0)^l * exp(k r_0)`. After multiplying by the inverse boundary factor, the bound is a constant times `(R/r_0)^l` times the trace coefficient. This is summable with every fixed angular derivative. Every inverse-power remainder admits the same bound after pulling out its required power of 1/r. Hence the outgoing field is uniformly O(1/r), has the claimed smooth far field, and its far-field map is analytic in each C^m norm. Zero complete far field forces every harmonic coefficient to vanish, followed by unique continuation in the connected domain.

10. **Unique continuation formula.** If `(Delta_x + k^2)w = 0`, then `exp(k s)w(x)` is harmonic in four real variables. Harmonic analyticity applies to real and imaginary parts, and overlapping interior balls propagate zero on a connected domain. The sign in this lift is correct.

## Findings

No mathematical critical error or substantive gap was found in Appendix F under the hypotheses used by the selected theorem, including its unused local parameter-analyticity clauses.

The reference to an alternative positive-amplitude identity in “section 5” is a stale internal cross-reference in the assembled text: the displayed section 5 concerns the cavity. This does not leave the denominator claim unsupported, because the same paragraph supplies the independent Wronskian route and section 7 explicitly disclaims reliance on that alternative. It is an editorial observation, not a mathematical rejection finding.

First unsupported implication in the audited foundation: none identified. This conclusion has no scope beyond Appendix F and does not assert a global original uniqueness theorem.

## Reproduction

Recompute the finite-polynomial factorization and recurrence, apply the one-line Wronskian determinant calculation, use the weighted diagonal Sobolev norms for DtN compactness, and reconstruct the variational imaginary-part argument and outgoing series estimates above. This audit uses exact analytic calculations, no numerical certificate, installed package, or external theorem retrieval.

<!-- END EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_FOUNDATION_AUDIT.md -->

## Exact archived source: sources/forward_original/sources/C137/STATEMENT_PACKET_002.md

Bytes: 10617; SHA256: 62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4.

<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/STATEMENT_PACKET_002.md -->
# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.

<!-- END EXACT SOURCE sources/forward_original/sources/C137/STATEMENT_PACKET_002.md -->

## Exact archived source: sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md

Bytes: 57762; SHA256: 143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38.

<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md -->
# C137 proof: a complete source budget and an actual resonant nonconfocal calibration

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong for an omitted special-reference parameter normalization; REPAIR_002.md records the countercheck and repair. No subtheorem acceptance is inherited from that return. The original task is preserved without alteration in ORIGINAL_TASK.md. STATEMENT.md gives the complete mathematical claim and its constants; the proof below supplies their dependencies. C136 packet001's reference algebra is reused and reconstructed here. Its later sections 8A–8D and both coordinator notes are research inputs, not accepted premises.

All spaces and forms are complex. Norms, material normals and all fixed constants are exactly those specified in STATEMENT.md. In particular H2 uses the full Frobenius Hessian norm. A surface anti-dual pairing is linear in the first argument and conjugate-linear in the second. No fields or eigenfunctions are divided by their possibly vanishing values.

# Lemma 1. Bounded-domain foundations with fixed constants

## statement

On a bounded C-infinity domain O with finitely many compact smooth boundary components, weak zero-Dirichlet solutions of -Delta u=f with f in L2 belong to H2. Smooth homogeneous Helmholtz solutions with zero whole-boundary trace are smooth up to the entire boundary. The Dirichlet Laplacian has a complete L2-orthonormal eigenbasis with positive eigenvalues of finite multiplicity tending to infinity. On Omega_0 the constants C_ell,C_tr,C_R in STATEMENT.md have their asserted meanings. None of these statements excludes resonance.

## proof

Here are the analytic ingredients in the exact scopes used. A smooth boundary admits finitely many graph charts with smooth flattening maps of bounded derivatives on smaller compact charts. Reflection in the flattened coordinate and a partition of unity give a bounded H1 extension to a containing cube. Zero extension suffices for H1_0. On a half-space, Fourier transform in the tangential variables and

    (1+|xi|^2)^(1/2)|v(xi,0)|^2
      <= integral_0^infty [|partial_n v|^2+(1+|xi|^2)|v|^2] dx_n

for compactly supported v prove the H1 to H1/2 trace estimate; the displayed inequality follows by integrating the derivative of |v|^2 and applying 2ab<=a^2+b^2. Charts give the whole-boundary trace. Applying the same argument to first derivatives gives H2 to H1/2 normal trace. Smooth functions with zero boundary trace are dense in H2 intersect H1_0: in flattened charts the odd extension of a zero-trace H2 function is H2, because its tangential first traces are zero and its normal first trace matches; symmetric smoothing preserves zero trace. Patch with boundary-adapted cutoffs and interior smoothing.

For completeness, the weak Dirichlet H2 upgrade is not assumed as a consequence of a spectral inverse. In an interior chart test the weak divergence equation with -D_-h(chi^2 D_h u). In a flattened boundary chart use the same test only in tangential directions, which preserves zero trace. The transformed symmetric matrix a is uniformly positive and Lipschitz on the chart. Discrete integration by parts and

    D_h(a grad u)=a(.+h) grad D_hu+(D_h a)grad u

bound the principal term below by alpha||chi grad D_hu||2^2. Derivatives of chi, the bounded D_h a, and the L2 forcing contribute at most

    C(||f||2+||u||H1)(||chi grad D_hu||2+||u||H1).

For the forcing term use ||D_-h v||2<=||partial_tangent v||2; thus it requires no derivative of f. Young's inequality gives a bound independent of h. The elementary difference-quotient criterion follows by weak compactness and testing D_hu against smooth functions: a uniform L2 bound for D_h g yields the corresponding distributional derivative in L2. Hence all tangential second derivatives and all mixed tangential/normal derivatives are L2. In the flattened strong equation the coefficient of partial_nn u is bounded below by alpha>0; solving for that derivative gives the last second derivative in L2. Interior charts use all directions directly. A finite cover proves the claimed H2 upgrade. Repeating tangential differences on differentiated equations and recovering higher normal derivatives from the equation proves the higher-order upgrades. Iteration for -Delta u=k^2u, with smooth coefficients and boundary, gives C-infinity regularity by Sobolev embedding. This is a local regularity argument, not inversion at k^2.

The compact inclusion H1(O)->L2(O) follows from the bounded extension to a cube: the squared Fourier L2 mass above frequency N is bounded by N^-2 times the H1 norm squared, and every fixed set of Fourier coefficients has a convergent subsequence. A diagonal subsequence proves compactness. Poincare on H1_0 follows from zero extension into a cube and its one-dimensional Dirichlet inequality. The positive coercive form integral(grad u grad conjugate(v)+u conjugate(v)) on H1_0 therefore gives a unique solution for each L2 forcing by the Hilbert-space coercive-form theorem. Its L2 inverse T=(-Delta+1)^-1 is compact, positive, self-adjoint and injective, and has dense range. The compact self-adjoint spectral theorem applies: maximizing the Rayleigh quotient on successive orthogonal complements produces orthogonal eigenvectors; compactness makes every nonzero spectral value an eigenvalue of finite multiplicity, forces these values to tend to zero, and shows that the remaining orthogonal complement is the kernel. Since the kernel here is zero, these vectors form a complete basis. Thus A_0 has the asserted discrete positive spectrum. The local H2 upgrade identifies its domain with H2 intersect H1_0.

The coercive-form fact used here has a short Hilbert-space proof. Use the Riesz representation to write the bounded form as (Au,v). If Re(Au,u)>=alpha||u||^2, then ||Au||>=alpha||u||, so A is one-to-one with closed range. Its adjoint obeys the same real coercivity inequality; thus ker A*=0 and range A is dense, hence the whole space. The inverse norm is at most alpha^-1. This also applies to the complex exterior forms below.

We now pay the H2 and L2 normal-trace constants explicitly on the FIXED reference shell. Choose N as in STATEMENT.md. For smooth zero-trace u, integration by parts in the vector field

    (Delta u)grad conjugate(u)-(D2u)grad conjugate(u)

and taking real parts gives

    ||Delta u||2^2-||D2u||2^2
       =integral_boundaryOmega0 H |partial_n u|^2.       (1.1)

Indeed grad u=n partial_n u on the boundary and Delta u-partial_nn u=H partial_n u there. This formula uses the shell outward normal, including its sign on the inner wall. The divergence theorem applied to N|grad u|^2 gives

    ||grad u||L2(boundary)^2
       <=d_N||grad u||2^2+2n||grad u||2||D2u||2.         (1.2)

Combining (1.1)–(1.2), using |H|<=h and absorbing half the Hessian term, gives

    ||D2u||2^2<=2||Delta u||2^2+Cg||grad u||2^2,
    Cg=2h d_N+4h^2n^2.

Also ||grad u||2^2=Re integral(-Delta u)conjugate(u)<= (||Delta u||2^2+||u||2^2)/2. Consequently

    ||u||H2^2 <=[(5+Cg)/2]||Delta u||2^2
                              +[(3+Cg)/2]||u||2^2,
    ||u||H2<=C_ell(||A_0u||2+||u||2),
    ||partial_n u||L2(boundary)<=C_tr||u||H2.            (1.3)

The last line follows from (1.2) and 2ab<=a^2+b^2; the stated C_tr=sqrt(d_N+2n) is a safe upper bound. Density extends these inequalities to H2 intersect H1_0.

Discreteness and divergence of the eigenvalues imply g0=dist(k^2,spec(A_0) minus {k^2})>0. Define R_0 spectrally by dividing every coefficient outside the whole E_0 by lambda_j-k^2 and setting every coefficient in E_0 to zero. Then

    ||R_0 f||2<=g0^-1||f||2,
    ||A_0R_0 f||2<=[1+k^2/g0]||f||2.

Equation (1.3) proves ||R_0 f||H2<=C_R||f||2 with the constant in the statement. This proves all assertions and retains every reference multiplicity. Only the fixed reference gap occurs. The same compactness argument restricted to a closed, symmetry-invariant Dirichlet subspace will be used later; no differentiable spectral branch is required. QED.

# Lemma 2. The complete outgoing sphere operator and the fixed exterior inverse

## statement

The full Lambda_out in STATEMENT.md is bounded H1/2(S_R)->H-1/2(S_R), with norm at most 1+1/R+k. Its real quadratic form is nonpositive and its imaginary quadratic form is positive on every nonzero trace. The reference exterior operator mathcal B_0 is invertible, with finite M_ext, for every k>0. The exterior scattering solution and the usual outgoing uniqueness/Rellich statements in this proof use all angular modes.

## proof

We supply the spherical identities rather than importing a Fredholm assertion from an abstract. For integer l>=0 the outgoing radial solution is

    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(j=0)^l
                  [(l+j)!/(j!(l-j)!)](i/(2z))^j.        (2.1)

Direct substitution checks h''+2h'/z+[1-l(l+1)/z^2]h=0 and its outgoing leading coefficient. For real z>0 set w=z h_l(z) and S=|w|^2. The finite formula makes S a polynomial in z^-1 of degree at most 2l, constant coefficient one, with odd powers absent: its two conjugate factors are A(i/z) and A(-i/z) for a real polynomial A. The equation w''+[1-l(l+1)/z^2]w=0 gives

    S'''+4[1-l(l+1)/z^2]S'+4l(l+1)S/z^3=0.

Comparing coefficients in S=sum_(j=0)^l c_lj z^-2j yields

    c_l,0=1,
    c_l,j+1=(2j+1)(l-j)(l+j+1)c_lj/[2(j+1)],
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.            (2.2)

Thus |h_l(z)|^2=z^-2 sum c_lj z^-2j, with no positive real zero. The same radial ODE gives (z^2 Im(conjugate(h_l)h_l'))'=0; (2.1) at infinity sets its constant to one. Logarithmically differentiating the positive sum in (2.2) gives

    Re[h_l'(z)/h_l(z)]
      =-1/z-(1/z)(sum j c_lj z^-2j)/(sum c_lj z^-2j).

Therefore the full outgoing eigenvalues mu_l satisfy

    -(l+1)/R<=Re mu_l<=-1/R,
    0<Im mu_l=k/[(kR)^2|h_l(kR)|^2]<=k,
    |mu_l|<=(l+1)/R+k.                                (2.3)

These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.

The harmonics form a complete orthonormal basis: restrictions of homogeneous harmonic polynomials give the eigenvalue l(l+1) of -Delta_S2; successive subtraction of |x|^2 times lower-degree polynomials decomposes every polynomial into such pieces. Polynomials restricted to the compact sphere are dense in continuous functions and hence L2, giving completeness. Orthogonal normalization on S_R yields exactly the spectral Sobolev norms in STATEMENT.md. Since

    ((l+1)/R+k)/sqrt(1+l(l+1)/R^2)<=1+1/R+k,

(2.3) proves the asserted boundedness. The corresponding forms converge by the H1/2/H-1/2 pairing. Every term of the imaginary form is nonnegative and its coefficient is strictly positive, so a zero imaginary form forces every trace coefficient to be zero; no uniform lower bound in l is asserted or needed.

The operator is genuinely the full outgoing DtN. For a trace g on S_R its radial extension is

    sum_(l,m) g_lm h_l(kr)/h_l(kR) Y_lm(R omega), r>=R. (2.4)

This is a full series, not a finite harmonic ansatz. To check convergence and its trace class, the recurrence in (2.2) gives, for l>=1,

    c_l,j-1/c_lj=2j/[(2j-1)(l+j)(l-j+1)]
                           <=2/[l(l-j+1)].

Consequently the positive sum in (2.2) lies between c_ll z^-2l and c_ll z^-2l exp(2z^2/l). For r in any fixed [R,R1],

    |h_l(kr)/h_l(kR)| <= (R/r)^(l+1) exp((kR1)^2/l),
    |partial_r h_l(kr)| <=[(l+1)/r+k]|h_l(kr)|.        (2.5)

Integrating these bounds in r shows that the H1 norm of the l-th extension on [R,R1] is bounded by a fixed multiple of (1+l) times |g_lm|^2 in squared norm. This follows explicitly from integral_R^R1 (R/r)^(2l+2)dr<=R/(2l+1); angular and radial derivatives contribute at most a constant times (l+1)^2. Thus (2.4) converges in H1 on a finite annulus for g in H1/2, and smoothly away from S_R by the geometric factor. Its conormal is Lambda_out g in H-1/2, by the same bounds and (2.3).

For clarity, outgoingness is not inferred from pointwise-in-l asymptotics alone. At any sphere r=R1>R the smoothly convergent series supplies smooth Cauchy data. The outgoing Green layer on that sphere with those data has, in each harmonic, the exterior radial coefficient in (2.4), by the radial Green identity and its nonzero Wronskian. Orthogonality and the convergence just proved identify it with (2.4) outside R1. The compact-sphere layer kernel has the differentiated Sommerfeld expansion obtained directly from exp(ik|x-y|)/(4pi|x-y|). It is outgoing with its complete far field. This also proves the familiar representation and radiation facts without deleting a tail.

Here is a concrete finiteness check for the exterior trace norm C_S. Let r_-max=max_(x in closure D_-^0)|x-c|<R and choose eta_R=(R-r_-max)/2. The collar R-eta_R<r<R lies in O_0. For each smooth radial harmonic coefficient v_lm(r), put w_l=sqrt(1+l(l+1)/R^2). The one-dimensional endpoint inequality and Young's inequality give

    w_l |v_lm(R)|^2
       <=(1+2/eta_R) integral_(R-eta_R)^R
                              (|v_lm'|^2+w_l^2|v_lm|^2)dr.

The volume factor r^2/R^2 in this collar is bounded below by ((R-eta_R)/R)^2, and the angular energy is l(l+1)/R^2 times the radial squared coefficient. Summing gives

    C_S <= [R/(R-eta_R)] sqrt(1+2/eta_R)<infinity.       (2.6)

Density extends the inequality to H1. Thus all trace and load constants have a specified fixed-geometric source.

On V the form a_0+(k^2+1)(.,.)L2 has real part at least ||w||H1^2 by (2.3), and is bounded by (2.6). The coercive-form argument in Lemma 1 gives its inverse. The mass form is compact V->V', because the H1-to-L2 inclusion proved in Lemma 1 is compact. Factor the resulting operator as B_coercive(I-K), with K compact on V. Here is the finite-dimensional Fredholm reduction in full. Compactness gives a finite-rank operator K_N with ||K-K_N||<1: project the image of the unit ball onto the span of a finite sufficiently fine net. Then

    I-K=[I-(K-K_N)] [I-(I-(K-K_N))^-1 K_N].

The first factor is invertible by its norm-convergent Neumann series. Write L=(I-(K-K_N))^-1 K_N, of finite rank, and W=range L. Relative to V=W direct-sum W-perp the second factor has block form

    [ I_W-L|W   -L|Wperp ; 0   I_Wperp ].

Its kernel and cokernel are those of the square finite-dimensional block I_W-L|W, so have equal finite dimension. It is onto if it is one-to-one, and in that case the block formula gives a bounded inverse. This proves precisely the Fredholm alternative needed here, without presuming a scattering inverse.

To prove injectivity, suppose a_0(w,v)=0 for every v. The imaginary part with v=w and (2.3) give Tr_R w=0 in its entirety. The weak equation in the collar, tested against arbitrary local traces, then gives partial_R w=Lambda_out Tr_Rw=0. Extend w by zero across S_R. Green's formula shows this is a weak homogeneous Helmholtz solution on an open neighborhood of S_R, with neither value nor derivative jump. Interior regularity makes it smooth. For a Helmholtz solution u, exp(ks)u(x) is harmonic in four variables; the mean-value derivative estimates give real analyticity. Hence a solution zero on a nonempty open set vanishes on each connected domain where it solves the equation. O_0 is connected, so w=0. The Fredholm alternative and the bounded inverse theorem yield the claimed finite M_ext.

The same imaginary-flux argument proves uniqueness of an outgoing zero-Dirichlet field in the connected exterior of any fixed smooth obstacle contained in a sphere: the inner whole-wall boundary contribution is zero and the outer form has (2.3). Entire outgoing homogeneous solutions are likewise zero by integration over the whole ball. Finally an outgoing field with zero complete far field has all its outgoing harmonic coefficients zero, since each h_l has the nonzero far-field leading coefficient (-i)^(l+1)/k. It is zero outside a sphere, then on the connected fluid region by analyticity. This is the Rellich implication used below. All coefficient and continuation assertions concern the actual domains of definition. QED.

# Lemma 3. The reference whole-kernel annihilator, reconstructed

## statement

For the complete reference eigenspace E_0 and operators K_0,P_0,Q_0, one has K_0E_0 subset E_0, K_0G_0z=G_0(K_0z) throughout D_+^0, Q_0G_0z=0 for every z in E_0, and Q_0p=gamma p. The inner and outer sources in this assertion belong to the same z. No simplicity, injectivity of a layer map, or nonradiating-mode exclusion is assumed.

## proof

This is precisely the needed C136 packet001 reference assertion, with its full confocal assumptions. We give the short reconstruction so that the new packet does not depend on an old verdict. Write C=|y|^2I-y tensor y+diag(alpha_i), so K_0=div(C grad) with first-order term -2y dot grad. Rotations and constant derivatives commute with Delta, hence [K_0,Delta+k^2]=0. For rho_s=sum y_i^2/(s+alpha_i)-1 put lambda_s=|y|^2-s and B_s=sI+diag(alpha_i)-y tensor y. Direct differentiation gives

    B_s grad rho_s=-2rho_s y,
    (K_0-lambda_s Delta)rho_s=-6rho_s,
    (K_0-lambda_s(Delta+k^2))(rho_s f)
       =rho_s[(K_0-lambda_s(Delta+k^2))f-4y dot grad f-6f]. (3.1)

The reference eigenfunctions are smooth by Lemma 1. A smooth zero-trace function is rho_s times a smooth function in a collar: integrate its normal-coordinate derivative to divide by a defining function with nonvanishing gradient. Apply (3.1) to z on each wall. Since (Delta+k^2)z=0, K_0z has zero traces on both walls and remains a Helmholtz solution. Thus K_0 preserves the entire E_0.

For any smooth shell HELMHOLTZ solution z with zero whole-boundary trace, its zero extension satisfies distributionally

    (Delta+k^2)z^0=q_z delta_Gamma-0-r_z delta_Gamma+0,
    z=S_+r_z-S_-q_z on Omega_0,
    0=S_+r_z-S_-q_z off closure Omega_0.                (3.2)

The first formula follows by integration by parts with shell outward normals -nu_- and nu_+. The hypothesis (Delta+k^2)z=0 is essential: for a general smooth zero-trace z, its right side also contains 1_Omega0(Delta+k^2)z. Every use of (3.2) in this proof is for z in E_0, K_0z in E_0, or an actual e in E_F, so that volume term is indeed zero. Since (Delta+k^2)Phi_k=-delta, the difference between z^0 and the displayed layer difference is globally homogeneous and outgoing, and hence zero by Lemma 2. Smooth whole-wall densities give continuous single layers: in local surface coordinates the 1/|x-y| singularity is integrable with uniformly vanishing integral over a shrinking patch; away from that patch the kernel is smooth. Thus all traces used here are genuine full traces. These are mathematical zero extensions and source potentials, not physical continuation through a material.

Let z in E_0. On D_+^0 the function K_0(S_+r_z)-S_+r_(K_0z) is a homogeneous Helmholtz solution. On the exterior of closure D_-^0 form K_0(S_-q_z)-S_-q_(K_0z). Equations (3.2) for z and K_0z show that these functions agree on the entire shell. Their domains cover R3, so they glue to an entire homogeneous solution. The exterior expression is outgoing. Indeed a layer outside a containing sphere has, with arbitrary fixed derivatives, an expansion e^(ikr)/r times a smooth angular expansion in inverse powers of r, obtained by Taylor expansion of its exact compact-source kernel. Rotations differentiate only angles; constant derivatives have form omega_i partial_r+r^-1(grad_S)_i and preserve the outgoing expansion. Every finite word in these operations does so, and therefore K_0 does. Entire outgoing uniqueness now proves

    K_0G_0z=G_0(K_0z) on all D_+^0.                   (3.3)

Both correlated sources in (3.2) were needed in this gluing argument. No free-density equivariance on an actual deformed wall is being asserted.

The whole E_0 is finite-dimensional by Lemma 1. Cayley–Hamilton for its actual full K_0 matrix yields P_0(K_0)z=0. Iterating (3.3) gives P_0(K_0)G_0z=0. To compute the action on the prescribed plane, for any polynomial R(y) direct differentiation yields

    p^-1 K_0(pR)=K_0R+2ik(Cd) dot grad R
                            +[-k^2 d dot Cd-2ik y dot d]R.

Only multiplication by -k^2[|y|^2-(d dot y)^2] raises polynomial degree by two. Hence p^-1K_0^j p has degree 2j and top homogeneous part (-k^2)^j[|y|^2-(d dot y)^2]^j. Monicity of P_0 implies the same top part with j=m for p^-1P_0(K_0)p. Since partial_v p=0, 2m transverse derivatives remove every lower-degree term and evaluate the top part on the unit v perpendicular to d. Thus

    Q_0p=(2m)!(-k^2)^m p=gamma p,
    Q_0G_0z=0.                                        (3.4)

The assertion includes m=0. Gamma is nonzero, and the actual complex phase p(x0) is retained in ell_0. Expanding Q_0 at x0 produces fixed coefficients c_beta, |beta|<=4m, so

    Psi(z)=sum_(|beta|<=4m) [c_beta/(gamma p(x0))]
                                     partial_x^beta Phi_k(x0-z). (3.5)

No coefficient or multiplicity is discarded. This completes the reference reconstruction. QED.

# Lemma 4. Actual pullback, fixed reduced inverse, and explicit coefficient bounds

## statement

For every actual e in E_F with u=e composed with F, the formulas for A_F,d_A(F) and the fixed decomposition in STATEMENT.md hold. If delta<=1/2 then d_A(F)<=128delta, ||T_F-I||infty,op<=26delta and ||J-1||infty<=5delta. If 128C_ell delta<=1/2, then ||u||H2<=C_reg||u||2. No assertion of self-adjointness for A_F in ordinary L2, or equality of actual and reference kernel dimensions, is made.

## proof

The actual walls are smooth because F is a smooth diffeomorphism. Lemma 1, applied at this fixed actual geometry for regularity only, makes e smooth up to both walls. Thus u belongs to H2 intersect H1_0 on Omega_0. Changing variables in the weak energy equation, or using the chain rule and Piola divergence identity, yields

    grad_x e(Fy)=DF(y)^-T grad_y u,
    A_Fu=-J^-1 div(J DF^-1DF^-T grad u)=k^2u.           (4.1)

The transformed self-adjoint measure would be Jdy; it is not the ordinary L2 measure used for Pi_0 and R_0. Only A_0 is used spectrally.

Let D=I+E with ||E||op<=delta<=1/2. Every singular value is in [1-delta,1+delta], ||D^-1||<=2, and J>0, so 1/8<=J<=27/8. The endpoint determinant bounds give

    |J-1|<=max((1+delta)^3-1,1-(1-delta)^3)
                         <=(19/4)delta<=5delta.

Also ||D^-1-I||<=2delta, and hence ||B_F-I||op<=6delta. Since the C4 norm bounds each derivative partial_i D by delta,

    partial_i D^-1=-D^-1(partial_i D)D^-1,
    ||partial_i B_F||op<=16delta,
    partial_i log J=tr(D^-1 partial_i D),
    |grad log J|<=6sqrt(3)delta.

The vector b in the statement is div B_F+B_F grad log J. Summing its three derivative-row vectors gives |div B_F|<=48delta; ||B_F||op<=4. Therefore

    ||B_F-I||F+|b| <=[48+30sqrt(3)]delta<128delta.       (4.2)

Expanding A_F shows

    (A_0-A_F)u=(B_F-I):D2u+b dot grad u.

Pointwise matrix Cauchy–Schwarz, followed by the H2 norm, proves the claimed operator bound d_A. Finally

    ||T_F-I||op<=J||B_F-I||op+|J-1|
                   <=[(27/8)6+5]delta<26delta.          (4.3)

Set f=(A_0-A_F)u=(A_0-k^2)u. For every z in the FULL E_0, ordinary self-adjointness of A_0 gives (f,z)=(u,(A_0-k^2)z)=0. The fixed spectral expansion from Lemma 1 therefore gives exactly

    u=Pi_0u+R_0(A_0-A_F)u.                            (4.4)

This is valid for each actual u regardless of how any eigenvalue or multiplicity moved. Apply (1.3) to A_0u=k^2u+(A_0-A_F)u. Absorbing C_ell d_A||u||H2 when C_ell d_A<=1/2 gives

    ||u||H2<=2C_ell(1+k^2)||u||2=C_reg||u||2.           (4.5)

Only coefficients through the second spatial derivative of F enter this estimate; the stipulated C4 bound is a sufficient common norm for this and the later construction. QED.

# Lemma 5. Both full source errors, including true normals, area and trace orders

## statement

For each same actual e and u as above, the complete source identity and (S) in STATEMENT.md hold. The displayed epsilon_src(F) is a direct kernel/coefficient bound and is at most C_src delta when delta<=delta_geom and the regularity absorption holds.

## proof

On either reference wall u has zero trace. Its tangential gradient trace vanishes, so grad u=nu_0 partial_nu0 u there, in H1/2 trace sense. The outward material unit normal and physical surface measure transform by

    nu_F(Fy)=D^-T nu_0/|D^-T nu_0|,
    dS_F=J|D^-T nu_0|dS_0,
    (partial_nuF e)(Fy)=|D^-T nu_0| partial_nu0 u.

Consequently, on BOTH walls of the SAME e,

    (partial_nuF e)(Fy)dS_F
       =J|D^-T nu_0|^2 partial_nu0 u dS_0.             (5.1)

It is essential that the unit-normal factor and the area factor both occur. At the outer wall the product is a_F=nu_+^0 dot T_F nu_+^0. Equations (4.3) and the preceding singular-value bounds give

    |a_F-1|<=26delta, |a_F|<=J||B_F||op<=27/2<14.      (5.2)

The formula in the statement for G_F follows by changing variables in the FULL outer single layer; for u=e composed with F it is exactly g_e^F on B. At the inner wall the same formula holds with the inner material normal and inner source q_e, not a separately prescribed density. The shell representation (3.2), now on the actual domain, continues to couple them with signs q_e delta_- -r_e delta_+.

The reference G_0 is a well-defined map on ALL H2 intersect H1_0, not merely E_0. Insert (4.4) into it, and use Lemma 3 on Pi_0u to obtain the exact identity

    ell_0(g_e^F)
      =ell_0((G_F-G_0)u)+ell_0(G_0R_0(A_0-A_F)u).      (5.3)

The two displayed terms are retained in full. The first is the entire kernel/normal/area change; the second is the entire residual of the reference equation. No claim K_0(E_F) subset E_F, no compression of an actual K, and no deletion of a double-layer defect is involved. The exact single-layer representation computes the whole new error by another route.

Let r_test=dist(x0,Gamma_+^0). On T_test one has |z-x0|>=r_test-delta_geom>=r_test/2>0. This compact tube is separated from the only singularity of every term in (3.5). Thus M0,M1 are finite maxima of fixed, explicitly differentiated kernels of orders at most 4m and 4m+1. Differentiation under the layer integral is justified by this separation and the L2 normal trace on the compact wall. In particular it does not require differentiating a normal density 4m times.

Cauchy–Schwarz on the full wall and the fixed trace estimate in (1.3) give

    |ell_0((G_F-G_0)u)|
       <=C_tr||Psi(F.)a_F-Psi||L2(Gamma+0)||u||H2,
    |ell_0(G_0R_0(A_0-A_F)u)|
       <=C_tr||Psi||L2(Gamma+0) C_R d_A(F)||u||H2.      (5.4)

The normal trace used in each line is H1/2, included continuously in L2; for the second line R_0 maps L2 into H2. These are precisely the trace orders being used. Equations (4.5) and (5.4) prove the formula for epsilon_src(F) and the first inequality (S).

For its fixed linear upper bound, each segment y+s(Fy-y), 0<=s<=1, lies in T_test whenever delta<=delta_geom. Hence

    |Psi(Fy)a_F(y)-Psi(y)|
      <=|a_F| |Psi(Fy)-Psi(y)|+|a_F-1||Psi(y)|
      <=[14M1+26M0]delta.

Also ||Psi||L2(Gamma+0)<=sqrt(S0)M0 and d_A<=128delta. Combining these inequalities with (5.4) proves exactly C_src in STATEMENT.md. All constants depend on the fixed complete reference data, the separated kernel and the chosen norm. The assertion applies to every actual eigenfunction, including a nonradiating one; it has not replaced its full shell norm by a far-field norm. QED.

# Lemma 6. Independent original-plane response and the strict paid certificate

## statement

The actual sound-soft field obeys (P) independently of a same-data assertion. For delta<=delta_*, equations (S) and (P) give epsilon_src(F)A_*(F)<=1/2. Under this strict inequality no full source g_e^F can equal the original p on D_+^F, and the two actual full complex far fields differ.

## proof

Because a global diffeomorphism F fixes S_R pointwise, it maps B_R(c) onto itself: the compact image of its closed ball is the bounded side of the same separating sphere. Thus it maps O_0 exactly to the actual truncated fluid O_F=B_R(c) minus closure D_-^F. It is identity on a whole sphere collar, so the outer measure, normal and full outgoing DtN do not change.

The actual TOTAL field satisfies partial_R U-Lambda_out U=(partial_R-Lambda_out)p on S_R. This follows from applying Lambda_out to its outgoing part U-p, not to its total field as though that were outgoing. Pulling the actual weak equation back to O_0 therefore gives

    a_F(w,v)=F_p(v),
    a_F(w,v)=integral_O0 [T_F grad w dot grad conjugate(v)-k^2 Jw conjugate(v)]
                                   -<Lambda_out Tr_Rw,Tr_Rv>,
    F_p(v)=<(partial_R-Lambda_out)p,Tr_Rv>.             (6.1)

We use mathcal B_F for this weak operator and T_F for the tensor. By (4.3) and |J-1|<=5delta,

    ||mathcal B_F-mathcal B_0||V->V'
                         <=(26+5k^2)delta=C_ext delta. (6.2)

The operator bound follows by applying Cauchy–Schwarz separately to the gradient and mass products and the full H1 norms; the stated sum is a safe upper bound.

The prescribed plane has |p|=1, |partial_Rp|<=k, and |grad_tangent p|<=k on S_R. The chosen surface spectral norms have H1 norm squared equal to integral(|p|^2+|grad_tangent p|^2), H1/2<=H1, and H-1/2<=L2. Lemma 2 and the trace bound give

    ||F_p||V'<=C_S[||partial_Rp||H-1/2+C_Lambda||p||H1/2]
               <=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)]=L_p. (6.3)

This is the full original-plane load, not additional measured data. It keeps its actual phase, amplitude and every harmonic. No unknown actual response norm is present in L_p.

Let theta=M_ext C_ext delta<1. Factoring mathcal B_F through mathcal B_0 and summing the norm-convergent Neumann series gives

    ||mathcal B_F^-1||V'->V<=M_ext/(1-theta).

This proves (P) from (6.1)–(6.3). It also constructs the physical solution if existence was not presumed: push the weak solution to O_F and attach, outside S_R, p plus the outgoing extension (2.4) of its trace minus p. Equation (6.1) matches the conormal, so the joined field solves Helmholtz weakly, has zero whole inner trace, and is p plus an outgoing field. Local regularity makes it the ordinary smooth fluid solution. The exterior uniqueness in Lemma 2 identifies it with U_-^F[p]. For D_+^F, existence instead follows by applying the general smooth-obstacle argument of Lemma 2 directly on B_R(c) minus closure D_+^F: the coercive shift, compact mass term and homogeneous injectivity give its own fixed-domain inverse. This uses smoothness and connectedness of that own exterior, not the inner-obstacle Neumann threshold. No outer-obstacle inverse norm or response bound is inherited from M_ext, and none is needed here. Both existence arguments are independent of any comparison between the two far fields.

We spell out the full physical/source chain with its signs. For a smooth nested pair, equal complete far fields imply equality of the two total fields in G_+^F: their outgoing difference has zero far field, so Lemma 2 gives zero outside a sphere and continuation gives zero throughout that connected exterior. The smaller-obstacle field is smooth across Gamma_+^F within its own fluid. Hence e=U_-^F[p]|Omega_F has zero trace on Gamma_+^F as well as Gamma_-^F, and is in the entire E_F. Its inner normal q_e is the actual inner-obstacle normal.

Extend U_-^F by zero into its material. Integration by parts gives (Delta+k^2)U^0=q_e delta_Gamma-F. Thus U^0-p+S_-^F q_e is globally homogeneous and outgoing and is zero by Lemma 2. Consequently

    U_-^F=p-S_-^F q_e in G_-^F,
    S_-^F q_e=p in D_-^F.                             (6.4)

Applying (3.2) on the actual shell to this same e shows S_+^F r_e=S_-^F q_e in D_-^F. The single layer S_+^F r_e and p are both homogeneous Helmholtz solutions on the connected D_+^F. They agree on its open subset D_-^F and hence throughout D_+^F. Therefore equal actual far fields imply g_e^F=p with the actual shell field e; no equality was asserted on an unrelated bounded common-exterior component.

Conversely, suppose any e in E_F has g_e^F=p on D_+^F. The full shell identity then makes p-S_-^Fq_e equal e on Omega_F, with zero inner trace. On the whole G_-^F it is p plus an outgoing homogeneous field, so uniqueness identifies it with U_-^F[p]. This is why (P) applies to a hypothetical matching source even when e was originally described as a shell vector. Its zero outer trace also makes the restriction to G_+^F the outer-obstacle solution. This retains the complete shell, both correlated conormals and all outgoing components.

In either direction a matching source would give

    1=|ell_0(p)|=|ell_0(g_e^F)|
      <=epsilon_src(F)||e composed with F||L2(Omega_0)
      <=epsilon_src(F)A_*(F).                         (6.5)

All four entries in the definition of delta_* are strictly positive and finite: delta_geom is positive by separation, C_ell is explicit and positive, C_ext>0, M_ext is a positive finite inverse norm, and C_hat,L_hat are finite and at least one. For delta<=delta_* we have C_ell d_A<=1/2, theta<=1/2, and

    epsilon_src(F)A_*(F)
       <=C_src delta [2M_ext L_p]
       <=(C_src L_p)/(2C_hat L_hat)<=1/2<1.            (6.6)

This contradicts (6.5). There is no circular definition of a desired separation in delta_*. The number is a proved positive symbolic threshold, not a numerical lower bound for a measured far-field difference. QED.

# Lemma 7. An exact nonconfocal, at-least-threefold resonant family in the paid range

## statement

The concentric reference with the explicit choice c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2, s_+=4rho^2, the cutoffs, eigenvalue calibration a(t), maps F_t and t_*>0 defined in STATEMENT.md have all the asserted geometric, spectral and quantitative properties. In particular the SAME actual nonconfocal shells have dim_C E_Ft>=3 and epsilon_src(F_t)A_*(F_t)<=1/4 for every 0<|t|<=t_*.

## proof

Let R_j be coordinate reflection j, acting on functions by composition. On the unit annulus A={1<|x|<2}, the commuting reflections are unitary involutions for both the L2 inner product and the Dirichlet energy. The orthogonal projection onto functions odd in coordinate i and even in the other two is

    P_i=2^-3(I-R_i) product_(j!=i)(I+R_j).             (7.1)

Its range X_i in H1_0(A) is closed and nonzero, as is seen from x_i times a nonzero smooth radial bump supported in the annulus. The ranges for different i are L2 orthogonal. The first Rayleigh infimum mu on X_1 is positive by Poincare and finite by this test. A normalized minimizing sequence is H1_0 bounded, has a weak H1_0 subsequence and a strongly convergent L2 subsequence by Lemma 1, and its nonzero limit lies in X_1. Weak lower semicontinuity yields a minimizer. Taking real and imaginary variations gives its restricted weak eigen-equation. Because (7.1) is self-adjoint for both forms,

    integral grad u grad conjugate(v)=integral grad u grad conjugate(P_i v),
    integral u conjugate(v)=integral u conjugate(P_i v)

for u in X_i. The restricted equation therefore holds against EVERY v in H1_0(A). Thus the minimizer is an actual full-domain weak eigenfunction, smooth by Lemma 1. Coordinate permutations carry the three spaces and their energies onto one another, so their minimum eigenvalues are equal. Their nonzero minimizers are independent. Scaling A by rho=sqrt(mu)/k gives the actual reference Omega_0={rho<|x|<2rho}, with first parity eigenvalue k^2 and dim_C E_0>=3. Other eigenfunctions of E_0 are not excluded or replaced by these three witnesses.

At this point fix the special reference parameters c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2 and s_+=4rho^2. They give exactly these two balls and satisfy s_-+alpha_i=rho^2>0. This is an explicit choice of the parameters defining K_0, in addition to choosing the geometry. The general confocal parameters of Lemma 3 remain unrestricted as stated there.

We can identify this particular reference kernel COMPLETELY, rather than just exhibit three modes. In dimensionless radii 1<r<2, expand in the complete spherical harmonics established in Lemma 2 and write v_lm(r)=r u_lm(r). Parseval and integration by parts give the orthogonal direct sum of radial forms

    integral_1^2 [|v'|^2+l(l+1)|v|^2/r^2]dr,
    ||u||L2(A)^2=sum_(l,m) integral_1^2 |v_lm|^2dr,
    v_lm(1)=v_lm(2)=0.                               (7.1a)

Finite angular sums are dense in the form domain by these nonnegative energy sums. Each radial operator T_l=-d^2/dr^2+l(l+1)/r^2 has the complete compact-resolvent Dirichlet spectrum from Lemma 1's one-dimensional argument. Taking their direct sum gives the full annular spectrum: projecting any eigenfunction onto a harmonic yields the radial equation, and conversely every radial eigenfunction times its harmonic is a full annular eigenfunction. Denote these radial eigenvalues by nu_l,n. The complete sine basis for the interval Dirichlet operator and min–max imply

    n^2pi^2+l(l+1)/4<=nu_l,n<=n^2pi^2+l(l+1).         (7.1b)

For fixed l the radial ground eigenvalue is simple: the Wronskian of two solutions at the same eigenvalue is constant and zero at the left Dirichlet endpoint, and ODE uniqueness with the left initial derivative makes the solutions proportional. There is no l=0 component in X_1. For l>=1 the radial form is at least the l=1 form; its ground state times omega_1 lies in X_1. Hence mu=nu_1,1 and pi^2+1/2<=mu<=pi^2+2. For l>=2, comparison of forms on the same interval yields

    nu_l,1>=mu+[l(l+1)-2]/4>=mu+1.

For l=0,nu_0,1=pi^2 is at least 1/2 below mu; every radial level n>=2 is at least 4pi^2, hence at least 3pi^2-2>1/2 above mu. These comparisons cover EVERY angular degree and radial index. The only full eigenfunctions at mu are consequently the three l=1 harmonics times the simple first radial eigenfunction. After scaling, the entire E_0 has exactly dimension three. With the explicit zero alpha_i above, K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2 acts as -2I there, and

    P_0(z)=(z+2)^3, Q_0=partial_v^6(K_0+2)^3,
    gamma=-720k^6, g0>=1/(2rho^2),
    C_R<=C_ell[1+2rho^2(1+k^2)].                      (7.1c)

One may conservatively use the last displayed upper bound as C_R and recompute the source budget and thresholds. This strengthens the definition and finiteness of the fixed reference constants; it introduces no moving spectral denominator. The subsequent actual kernels are still treated in full, with only a lower bound of three on their dimension.

The same choice fixes every source-test constant: since x0=0 and p(0)=1, ell_0(h)=-[partial_v^6(K_0+2)^3h](0)/(720k^6) and Psi(z)=-[partial_v^6(K_0+2)^3Phi_k(.-z)](0)/(720k^6). Take M0,M1 from this Psi on the fixed separated T_test, then use those values in epsilon_src,C_src,C_hat,delta_* and t_* exactly as in the statement. Q_0 has order at most 12 and the kernel estimates use at most 13 derivatives; their finiteness follows from the same positive separation. All geometric, Dirichlet spectral and exterior constants have their original fixed-domain definitions. Nothing here identifies the kernel constants for a different, unspecified common shift of the alpha_i.

The smooth step H in the statement is constant on each side of [0,1], with all matching derivatives. The two cutoffs have the precise properties

    support tau subset [3rho/4,5rho/4],
    tau=1 on [7rho/8,9rho/8],
    psi=1 on [3rho/4,9rho/4],
    psi=0 for r<=rho/2 and r>=3rho.

Endpoint vanishing to all orders makes V_0,W,Z smooth on all R3, with V_0=0 near zero. Their C4 norms are finite, and psi=1 on support V_0 implies Z=V_0. The fixed cubic polynomial f on the sphere has minimum -4/15 (at equal squared coordinates) and maximum 2/5 (on coordinate axes). It is invariant under every signed coordinate permutation and is nonconstant. Consequently V_0(gx)=gV_0(x) for each such orthogonal g.

For eta=L_1|t|<=1/4, the map H_t=id+tV_0 is a global diffeomorphism. Its displacement has Lipschitz constant at most eta<1, and for each y the equation x=y-tV_0(x) has a unique solution by the contraction theorem on R3. Its inverse is smooth by the inverse function theorem, and its determinant is positive because I+s tDV_0 is invertible for every 0<=s<=1. It fixes the outer sphere r=2rho and sends the inner sphere to r=rho+t f(omega). It commutes with the whole signed-permutation group, so composition by H_t bijects each reference parity space with the corresponding actual parity space on Omega_t=H_t(Omega_0).

The Jacobian of H_t is between (1-eta)^3 and (1+eta)^3, and the singular values of DH_t^-T are between (1+eta)^-1 and (1-eta)^-1. For every nonzero u in the entire reference parity space, its actual Rayleigh quotient therefore lies between

    [(1-eta)^3/(1+eta)^5] R_0(u)
             and [(1+eta)^3/(1-eta)^5] R_0(u).          (7.2)

This includes the weighted L2 denominator as well as the energy numerator. Taking the infimum over the bijected parity spaces yields the exact two-sided lambda_1(t)/k^2 inequality in STATEMENT.md. No eigenfunction is selected by analytic perturbation, and no moving spectral gap is introduced.

For a(t)=sqrt(lambda_1(t))/k, taking logarithms in (7.2) and using log(1+eta)<=eta and -log(1-eta)<=eta/(1-eta), with eta<=1/4, gives

    -9eta/2<=log a(t)<=5eta.

In particular a(t)<4, a(t)>0, |a(t)-1|<=20eta, and |a(t)^2-1|<=100eta. For the upper difference use e^s-1<=s e^s and e^(5/4)<4; for the lower use 1-e^-s<=s. These are fixed quantitative bounds, not an unquantified continuity assertion.

The same reflection projections as (7.1) apply to Omega_t because its full domain is group-invariant. Compactness gives a lowest minimizer in each of its three parity spaces; the projection argument promotes each to a full eigenfunction. Coordinate permutations give their common eigenvalue lambda_1(t), and parity gives their mutual L2 orthogonality. On a(t)Omega_t the three fields z(x/a(t)) are full eigenfunctions with eigenvalue lambda_1(t)/a(t)^2=k^2. Thus the physical fixed k has complex multiplicity at least three. Accidental extra degeneracies only increase the full kernel, which remains included in the source estimate.

Now consider the single map F_t in the statement. On a whole neighborhood of closure Omega_0 one has psi=1, so F_t=a(t)H_t. Near closure B_(rho/4) and near S_(4rho) it is identity. The quantitative bounds just proved give

    ||F_t-id||C4
      <=|a(t)-1|||W||C4+a(t)|t|||Z||C4
      <=[20L_1||W||C4+4||Z||C4]|t|<=C_F|t|.           (7.3)

Since t_*<=delta_*/(2C_F), every 0<|t|<=t_* has ||F_t-id||C4<=delta_*/2<=1/4. The same global contraction and derivative-path argument proves F_t is an orientation-preserving C-infinity diffeomorphism. Its spatial smoothness uses only that a(t) is a finite scalar for this fixed t; no differentiability in t is required. Equation (7.3) also proves a(t)->1 and F_t->id quantitatively as t->0.

Because F_t=a(t)H_t on the whole reference shell, its image is exactly the triple-resonant shell a(t)Omega_t. Its two material solids are precisely the radial solids in STATEMENT.md: a smooth global diffeomorphism sends the inner and outer spherical boundaries to the displayed star-shaped boundaries and sends their bounded sides to their bounded sides. Positivity and strict nesting follow explicitly from |t|<=rho/4 and -4/15<=f<=2/5. Such radial solids are nonempty, path-connected, have complete embedded connected C-infinity one-sided boundaries and connected exteriors. Their full shell is connected and retained.

If the inner wall at t!=0 were an ellipsoid, its invariance under every signed coordinate permutation would force its unique center (equivalently its centroid) to be zero. Write its positive-definite quadratic matrix as A. The sign reflections force the off-diagonal entries of A to be zero; permutations force its diagonal entries equal. Thus it would be a sphere. Its actual radius a(t)[rho+t f(omega)] is nonconstant, a contradiction. It is not an ellipsoid in any translated or rotated frame. In particular this pair is genuinely nonconfocal; multiplying by a(t) cannot remove the nonconstant radial part.

Finally, for these SAME domains Lemmas 4–6 apply with delta<=delta_*/2, giving

    epsilon_src(F_t)A_*(F_t)
       <=2C_src M_ext L_p(delta_*/2)<=1/4<1.           (7.4)

The interval (0,t_*] is nonempty because rho,L_1,C_F and every constant in delta_* are finite and positive where required. This proves payment on actual nonzero parameters at at least triple resonance. The calibration defines a geometry family; it does not change k,d,p for a given physical comparison or match any two scattering data by parameter adjustment. QED.

# Main scoped certificate theorem

## statement

<!-- BEGIN COMPLETE MATHEMATICAL STATEMENT -->
# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.

<!-- END COMPLETE MATHEMATICAL STATEMENT -->

## proof

Lemma 1 proves the fixed regularity, trace and full-spectrum constants. Lemma 2 proves the full outgoing operator, reference exterior inverse and continuation/Rellich facts. Lemma 3 constructs the reference annihilator from the whole kernel and computes its nonzero action on the original plane. Lemmas 4–5 give the exact double error and its explicit fixed coefficient/kernel budget. Lemma 6 supplies the independent nonhomogeneous actual-plane response, physical bridge and paid delta_*; Lemma 7 pays it on the specified nonconfocal at-least-threefold resonant family with an explicit t_*>0. Every denominator is a fixed, proved finite reference constant or the already bounded Neumann margin. This proves the stated local theorem.

## Scope limitation and exactly one first open arrow

The first open general arrow is: for an arbitrary original admissible strictly nested pair outside this paid neighborhood, prove that no e in its entire Dirichlet shell kernel has S_+partial_nu+e=p throughout D_+. No claimed path transports the present local certificate to that arbitrary geometry. General N/CB remain open. This is distinct from the evidence gate: the present complete local candidate still requires an independently bound actual verification return.

## Reproduction

Use the definitions in STATEMENT.md. Recompute (1.1)–(1.3) by integration by parts; (2.1)–(2.3) by the radial ODE and coefficient recurrence; (3.1) by the defining quadrics; (4.2)–(4.3) from DF and its first derivatives; (5.1) from the normal and area transformations; (5.3) from the fixed spectral expansion; (6.1) from the full total-field boundary equation; and (7.2) from the complete weighted Rayleigh quotient. No floating-point scattering, optimization, scan, hidden finite-mode truncation, external model agreement or formal axiom is a premise. No computational theorem certificate is claimed; the displayed all-parameter derivations are the mathematical evidence.

<!-- END EXACT SOURCE sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md -->

## Exact archived source: sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json

Bytes: 2042; SHA256: f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121.

<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json -->
{"verification_report":{"summary":"The repaired C137 packet002 proof is correct for the complete statement supplied in this run. All seven lemmas and the main theorem were checked in textual order, with independent cross-checks and no acceptance inherited from an earlier packet. Lemma 1 establishes the stated regularity, full Dirichlet spectrum, trace constants and fixed reduced-inverse bound. Lemma 2 retains every outgoing harmonic and correctly proves the DtN bounds, whole-series outgoingness, exterior invertibility and uniqueness. The cited spherical Hankel identities and their real-positive-argument specialization match [DLMF §10.49](https://dlmf.nist.gov/10.49) and [DLMF §10.50](https://dlmf.nist.gov/10.50), checked after the required arXiv-first search. Lemma 3 correctly reconstructs the confocal boundary algebra, correlated-source gluing and whole-kernel annihilator, including ell_0(p)=1. Lemmas 4–5 correctly use the ordinary reference L2 projection, both transformed normal/area factors and both source-error terms; the constants 128, 26 and 14 and the resulting epsilon_src bound are valid. Lemma 6 uses the full nonhomogeneous total-field load to obtain (P) independently of equal data, proves the physical/source implications with consistent signs, and obtains epsilon_src A_*<=1/2. Lemma 7 explicitly fixes alpha_i=0; its complete angular/radial comparison proves reference multiplicity exactly three and g0>=1/(2rho^2). The parity minimizers, calibrated scaling, cutoff diffeomorphisms, nonellipsoid argument and all stated parameter bounds are valid, giving actual multiplicity at least three and epsilon_src(F_t)A_*(F_t)<=1/4 for every stipulated nonzero t. All required constants are fixed and finite, and both thresholds are positive. No critical error or gap was found. The verdict covers the stated quantitative neighborhood and family; it does not extend to arbitrary nested geometries or constitute a numerical or Lean certificate.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
<!-- END EXACT SOURCE sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json -->

## Exact archived source: sources/forward_original/sources/C137/FINAL_PACKET_BINDING.json

Bytes: 875; SHA256: f907e717ca4b7a4051d874c2aacc3ca8bc5f087e7e054f62ebd1f1dea84879d1.

<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/FINAL_PACKET_BINDING.json -->
{
  "at": "2026-10-15T04:08:37.912918+00:00",
  "files": [
    {
      "file": "STATEMENT_PACKET_002.md",
      "original_sha256": "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4",
      "current_sha256": "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4",
      "unchanged": true
    },
    {
      "file": "PROOF_PACKET_002.md",
      "original_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38",
      "current_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES_PACKET_002.md",
      "original_sha256": "6916a8250edb5eae750db415598632d9221f6a576310c4c15ce26d30530302c5",
      "current_sha256": "6916a8250edb5eae750db415598632d9221f6a576310c4c15ce26d30530302c5",
      "unchanged": true
    }
  ]
}

<!-- END EXACT SOURCE sources/forward_original/sources/C137/FINAL_PACKET_BINDING.json -->

## Exact archived source: sources/consumer_original/sources/C139/STATEMENT.md

Bytes: 2043; SHA256: 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C139/STATEMENT.md -->
# C139 — exact B_all review statement

Status: complete author candidate, not independently verified for these quantifiers. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY with the supplied fixed sources.

For every real k>0, every d in S², every real a>0, every c in R³, and every nonempty bounded open material D in the stipulated CB class, assume that D is path-connected, its full boundary is compact, embedded, one-sided C∞ and connected, and its own exterior G_D=R³\closure(D) is connected. For both D and the ball B_a(c), consider ordinary three-dimensional sound-soft scattering of the same coefficient-one incident plane wave p(x)=exp(ik d·x). The total field U=p+s solves (Δ+k²)U=0 in its own exterior, has zero Dirichlet trace on the full obstacle boundary, and s satisfies the outgoing Sommerfeld radiation condition. Write F for its complete complex far-field pattern on S² at this one fixed frequency and direction.

Then

    F_D(θ;d,k)=F_{B_a(c)}(θ;d,k) for every θ in S²
        implies D=B_a(c).                                      (B_all)

There is no assumption on the relative positions of D and B_a(c), and no assumption on whether c lies in D, G_D or ∂D. In particular D need not be spherical, analytic, convex, star-shaped, close to a ball, nonresonant or subject to a simple-spectrum or low-frequency condition. All original physical conditions of the stated CB obstacle class are retained.

This is uniqueness against every stated CB competitor when the reference obstacle is a ball. It does not claim general uniqueness for two arbitrary nonspherical obstacles, a general N/X/CB terminal result, stability, phaseless or partial-aperture uniqueness, formalization, or external novelty.

The complete fixed input data/c139.md is reproduced verbatim in the final statement section of PROOF.md. Its historical operational provisions are subordinate to the current sole-author dispatch; they are not additional mathematical hypotheses. C138's old accepted statement and metadata are unchanged.

<!-- END EXACT SOURCE sources/consumer_original/sources/C139/STATEMENT.md -->

## Exact archived source: sources/consumer_original/sources/C139/PROOF.md

Bytes: 37249; SHA256: 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C139/PROOF.md -->
# C139 — B_all: full physical closure and explicit predecessor interface

Complete author candidate for a new independent review. No C139 correct return exists at this freeze. The mathematical proof below uses the exact full-mode sphere field and the audited intermediate C138 positive-radius law; it does not apply the narrower final theorem T_sph as a black box. The full original C138 and C059 texts accompany this proof in the review packet with byte bindings.

## 1. Field, notation and exact imported statements

Let k>0, d∈S², a>0 and c∈R³. Put A=ka, r=|x-c|, t=kr, μ=(x-c)·d/r and z=tμ. Let j_l,y_l be the spherical Bessel functions with j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t and the usual recurrence v_{l+1}=(2l+1)v_l/t-v_{l-1}; let h_l=j_l+i y_l and let P_l be the Legendre polynomial normalized by P_l(1)=1. Define

    a_l(A)=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B_A(t,z)=sum_{l=0}^∞ a_l(A) Q_l(i/t)P_l(z/t),
    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    W_A(t,μ)=V_A(t,tμ).                                      (1)

All sums retain every nonnegative angular degree. The Wronskian j_l y_l'−j_l' y_l=t^{-2} implies h_l(A)≠0 for every real A>0. On real t>0 the same function is

    W_A(t,μ)=sum_{l=0}^∞ (2l+1)i^l
        [j_l(t)−j_l(A)h_l(t)/h_l(A)]P_l(μ).                  (2)

The mathematical continuation of the ball's total field is

    Ũ_B(x)=exp(ik d·c) W_A(k|x-c|,(x-c)·d/|x-c|), x≠c.     (3)

The constant factor in (3) restores exactly p(x)=exp(ik d·x), with coefficient one. It does not change the incident data.

**P1 (complete response and continuation).** For every A>0, (1) is holomorphic on C*×C, (2) converges with every finite derivative on compact punctured real sets, and (3) is a real analytic solution of (Δ+k²)Ũ_B=0 on R³\{c}. Its restriction to r>a is the actual total field of the sound-soft ball. It is invariant under rotations about c+R d and equals p+O(1/r) in the real far region. In particular it is not identically zero. Define

    W_A^sharp(t,μ)=overline(W_A(overline(t),overline(μ))).      (4)

This is holomorphic on C*×C and equals the complex conjugate of W_A at real arguments.

P1's exact source is C138_PROOF_PACKET_002.md §§1–2, together with C059_P.md/C059_P_BODY.md §§1–2 and §6 for the real smooth convergence, outgoing condition and physical identification. These are all supplied in full. Their fixed commits, full paths and hashes are in DEPENDENCIES.md and SOURCE_CHECK_001.json. This is a scoped mathematical dependency, not an inference from their acceptance labels.

**P2 (positive-radius common-germ classification).** Fix any A>0. If a nonconstant holomorphic curve germ γ:(Δ,0)→C*×C satisfies W_A∘γ=W_A^sharp∘γ=0 and its t-coordinate at 0 is a positive real number b, then b=A. There is no upper bound assumed on b. There is no hypothesis concerning an obstacle, its position, its center, a proper coordinate projection, global sheet number, a single-valued radial graph, or removability at t=0.

P2 is precisely the intermediate conclusion of C138_PROOF_PACKET_002.md §§3–9, reconstructed below to check the claimed range. C138's separate physical §§10–11 and its final strictly nested T_sph are not imported for C139's physical comparison.

## 2. Reconstruction and scope audit of P1/P2

### 2.1 Full-mode estimates and the two phases

The elementary radial formulas used in the supplied proofs are

    j_l(t)=t^l/(2l+1)!! sum_{m≥0}
       (-1)^m t^{2m}/[2^m m! product_{r=1}^m(2l+2r+1)],
    h_l(t)=(-i)^{l+1}exp(it)Q_l(i/t)/t.                       (5)

The first follows by the radial ODE and the second by the recurrence and the l=0,1 initial values. Rodrigues' formula and integration by parts give exp(itμ)=Σ(2l+1)i^l j_l(t)P_l(μ), yielding (2). The finite expression for h_l gives the positive identity

    |h_l(A)|²=sum_{m=0}^l
      (2m)!(l+m)!/[4^m(m!)²(l-m)!] A^{-2m-2}.                (6)

For example, writing |A h_l(A)|²=Σb_m A^{-2m} in the differentiated radial ODE gives b_0=1 and b_m=(2m−1)[l(l+1)−m(m−1)]b_{m-1}/(2m), which proves (6). Its last term and the absolute series for j_l imply

    |a_l(A)|≤A exp(A²/6)(A²)^l/(l!)².                       (7)

For T=|t|>0 and M=2|z/t|+1, the Legendre recurrence gives |P_l(z/t)|≤M^l. The finite polynomial satisfies |Q_l(i/t)|≤(1+l/T)^l≤2^l[1+(l/T)^l] for l≥1. Using Σx^l/(l!)²≤exp(2√x) and Σx^l l^l/(l!)²≤exp(ex), including l=0, gives

    |B_A(t,z)|≤K_A(T,M),
    K_A(T,M)=A exp(A²/6)
       [exp(2√2 A√M)+exp(2e A² M/T)].                       (8)

These majorants sum uniformly on compact subsets of C*×C, so the series is holomorphic with all local holomorphic derivatives. The real composition in (3) is analytic even on the rotation axis away from c, since r is real analytic there. The separated summands satisfy Helmholtz, and compact derivative convergence passes the equation to the sum.

For physical identification, C059's full outgoing estimate uses (5): on r≥a, the term m=l−p in Q_l(i/(kr)) relative to its top absolute term at kr=A is bounded by (2A)^p/p!. Combined with (7) or the sharper double-factorial estimate, this gives a summable factorial majorant for r times every scattered mode, with any fixed derivatives gaining only polynomial factors in l. The series obeys radiation and cancels the whole trace at r=a. Exterior Dirichlet uniqueness identifies it with the ball field. On real t→∞, |μ|≤1, (8) also gives the uniform scattered bound O(1/t). Thus P1 retains the full outgoing response, including the infinite tail.

Define B_A^sharp by conjugating coefficients and replacing i/t with −i/t; the corresponding V_A^sharp is exp(−iz)−i exp(−it)B_A^sharp(t,z)/t. At a common zero of W_A and W_A^sharp, with g=(μ−1)t, their two equations give exactly

    exp(ig)=−i B_A(t,tμ)/t,
    exp(−ig)= i B_A^sharp(t,tμ)/t.                            (9)

Neither equation divides by an angular coefficient or by a derivative. Since each exponential is nonzero, both B factors are nonzero at that point. Taking the larger modulus in (9) gives

    T exp(|Im((μ−1)t)|)≤K_A(T,2|μ|+1).                       (10)

For |μ|≤R, this yields |t|≤H_A(R), where

    H_A(R)=max{1,A exp(A²/6)[exp(2√2 A√(2R+1))
                                  +exp(2e A²(2R+1))]}.

Indeed use T≥1 in (10), and otherwise T<1. Taking logarithms when T≥1, and using |(μ−1)t|≤1+|μ| when T<1, also gives

    |Im((μ−1)t)|≤L(1+|μ|),
    L=1+|log(2A)|+A²/6+4A+4e A².                            (11)

These bounds apply to every complex common zero, with no lower bound on |t|.

### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

### 2.3 Compact comparison including arbitrary center ends

For any bounded μ-disk Ω, take

    K=closure in C² of { (μ,t)∈C : μ∈closure(Ω) }.

The local bound H_A makes K compact. Every point of K with t≠0 belongs to C by its relative closedness in M; only t=0 points can have been added. Suppose F is holomorphic on a neighborhood of the indicated nonzero portion of C, continuous on K, zero at all its added t=0 points, and |F|≤b_0 on C over ∂Ω. Then |F|≤b_0 over Ω.

To prove this, if |F(p)|>b_0 choose b'>b_0 with 0<b'<|F(p)|. Let N bound |μ|²+|t|² on K and choose ε>0 with εN<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+ε(|μ|²+|t|²), with log 0=−∞,

attains a finite maximum on K. It cannot attain it at a zero of F, a center end or over ∂Ω. Hence a maximum occurs at a nonzero point of C over Ω. On a nonconstant local branch through that point, log|F| is harmonic nearby and the squared-norm term has Laplacian 4ε times the sum of the squared coordinate derivatives. The pullback is subharmonic and has a local maximum, so would be constant. Its Laplacian is not identically zero on a neighborhood, since the branch is nonconstant. This contradiction proves the comparison. A ramified branch may have zero derivative at its origin; nonconstancy still makes the squared derivative nonzero somewhere arbitrarily nearby, which is all that the argument requires.

No sequence escapes to |t|=∞ over this disk. All t→0 limits are included, with no asserted continuation of W_A through them. This is the precise compactness used below.

### 2.4 Uniform radius bound

On |μ−1|≤R set L_R=L(R+2), g=(μ−1)t and

    F_R(μ,t)=tanh(πg/(8L_R))/(μ−1),
    F_R(1,t)=πt/(8L_R).                                     (12)

Equation (11) implies |Im g|≤L_R. The tanh argument has imaginary part at most π/8, so it has no pole on a neighborhood of this curve set and its modulus is at most 1, by

    |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y).

The apparent singularity at μ=1 is removable. In fact F_R=t ψ_R(g) with ψ_R holomorphic near 0. Thus F_R tends to zero at every added center point, including μ=1. On the base circle |F_R|≤1/R. The preceding comparison yields this bound throughout C over the disk. Fix a point of C and let R→∞. Using tanh w=w+O(w³) if μ≠1, or the displayed value in (12) if μ=1, gives

    |t|≤8L/π everywhere on C.                               (13)

This is a uniform bound without a proper projection or a global finite covering.

### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.

### 2.6 The positive constant equals A

For a common germ starting at t=b>0, the preceding argument makes t≡b on its carrying curve. The germ is nonconstant, hence its μ-coordinate is nonconstant; its image contains an open subset of C. The entire function W_A(b,μ) vanishes on that subset, so is identically zero.

For every fixed real s>0, (5) and the singular Frobenius series give

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=−(2l−1)!! s^{−l−1}[1+O_s(1/l)].                   (14)

To retain the whole tail for the second assertion, its exact relative series is Σ_{m≥0}(−1)^m(s²/4)^m/[m!(1/2−l)_m]. For 1≤m≤floor(l/2), the absolute denominator product is at least (l/2)^m, so the sum after 1 is O_s(1/l); for larger m every half-integer factor has modulus at least 1/2, and the tail is bounded by Σ_{m>floor(l/2)}(s²/2)^m/m!=o_s(1/l). The analogous estimate for j_l follows immediately from (5).

For fixed A,b>0 and all sufficiently large l, the ratios are nonzero and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^{2l+1}[1+O_{A,b}(1/l)].                        (15)

If b≠A, its modulus tends to zero or infinity. Therefore the lth Legendre coefficient

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)−j_l(A)/h_l(A)]             (16)

cannot vanish for all sufficiently large l. Uniform convergence on μ∈[−1,1] and Legendre orthogonality contradict W_A(b,·)≡0. At b=A all coefficients vanish by (2). Thus b=A, proving P2 for the entire range b>0. Neither b<A nor c∈D occurs anywhere in this reconstruction. In the old C138 proof those assumptions enter only its separate physical use and final contradiction.

## 3. Punctured exterior comparison in every center position

Let D satisfy the complete conditions in the final statement, and assume its full complex far field equals that of B_a(c) for the same p. Denote its actual exterior total field by U_D=p+s_D, defined on G_D=R³\closure(D).

A connected open subset O of R³ is polygonally path-connected: the points reachable from a fixed point by finite polygonal paths form a nonempty relatively open and relatively closed subset of O. Moreover O\{c} is path-connected whenever nonempty. If c∉O there is nothing to remove. Otherwise choose a finite polygonal path between two points different from c, and a small closed ball centered at c contained in O and excluding the endpoints. Replace the path from its first entry into that ball to its last exit by a path on its sphere, which is path-connected. The resulting path avoids c; outside this replaced interval the path is outside the ball. Tangencies can be left unchanged. This proves the assertion with no simple-connectivity hypothesis.

Outside a sufficiently large ball containing both closed obstacles, s_D−s_B is outgoing with zero far field. Rellich's conclusion gives s_D=s_B there. In this setting the conclusion can be read directly from the outgoing spherical-harmonic expansion: the far-field coefficients determine every outgoing radial coefficient; all of them vanish. Thus U_D=Ũ_B on that exterior open set.

Both U_D and Ũ_B solve the same Helmholtz equation on

    O_D=G_D\{c}.

This is connected by the preceding argument and is nonempty since it contains the far region. Their difference is real analytic on O_D, so unique continuation gives

    U_D=Ũ_B on all of O_D.                                 (17)

If c∈D, O_D=G_D. If c∈G_D, the comparison is made only on G_D\{c}; no removability at c is used. If c∈∂D, c is already excluded from the open exterior, so (17) is again legitimate. All comparisons use U_D only where its actual physical solution is defined. The value of the mathematical continuation Ũ_B inside the ball, wherever outside c, is permitted by P1 and makes no assertion about a physical field inside either material.

Write M=∂D and let ν be the unit normal from D into its exterior. Smooth-boundary regularity makes U_D smooth up to the exterior side of M; set

    q_D=∂_ν U_D on M.

For each x∈M\{c}, choose a sufficiently small neighborhood avoiding c in which the one-sided embedded wall separates material and exterior. Equation (17) holds on its fluid side. Taking the smooth exterior limits of the field and its first derivatives, and using the analyticity of Ũ_B across this local wall, yields

    Ũ_B(x)=0,    ∇Ũ_B(x)=q_D(x)ν(x).                       (18)

The second identity includes the zero tangential derivatives of the Dirichlet trace. It does not assume that the two obstacles share a local fluid collar or that x lies outside the reference ball.

## 4. Actual Neumann regular points are dense on the entire wall

The continuous function q_D cannot vanish identically on any nonempty relatively open patch of M. Suppose it did. Choose a small coordinate ball meeting only that smooth wall patch, in which the two sides are material and exterior. Extend the actual U_D from the exterior side by zero to the material side, calling the resulting locally integrable function w. For every compactly supported smooth test function φ in this ball, Green's formula computes the distribution (Δ+k²)w. Its possible interface terms are U_D times a normal derivative of φ and φ times the normal derivative of U_D. Both vanish since U_D=0 and q_D=0 on this patch. Hence (Δ+k²)w=0 distributionally in the whole ball.

Interior elliptic regularity makes w smooth. The function w(x)exp(ks) is harmonic in the extra real variable s together with x, and hence real analytic; thus w is real analytic. It vanishes on the nonempty open material side, so it vanishes throughout a smaller connected ball. Consequently U_D vanishes on a nonempty open subset of its connected exterior G_D; analyticity and continuation imply U_D≡0 on G_D. But in the far region U_D=p+s_D with |p|=1 and s_D=O(1/|x|), which precludes this. The contradiction proves the density assertion.

This proof used the actual physical U_D, not a potentially singular value of Ũ_B. It applies unchanged to a patch containing c if c∈M. Define L_d=c+R d. A two-dimensional embedded smooth surface has no nonempty relatively open patch contained in a line; its coordinate parametrization has rank two. Thus M∩L_d is closed with empty relative interior. Both {q_D≠0} and M\L_d are relatively open dense sets, so

    P={x∈M:q_D(x)≠0 and x∉L_d}                              (19)

is relatively open and dense in all of M. In particular P is nonempty, every point of P differs from c, and no claim is made that q_D is nonzero everywhere.

## 5. Every point of P supplies the precise common germ

Fix x_0∈P. Shrink its wall neighborhood so that it avoids the axis and c and has q_D≠0. Let X(x)=d×(x-c), the infinitesimal rotation about L_d. Axisymmetry of Ũ_B and (18) imply on this neighborhood

    0=XŨ_B=q_D X·ν,
    hence X·ν=0.                                           (20)

Thus X is a nonzero smooth tangent field on this wall neighborhood. Its local intrinsic integral curves agree with ambient rotations by ODE uniqueness, for the short times for which they remain in the neighborhood. Global rotational symmetry of D is unnecessary.

Use dimensionless cylindrical coordinates (ρ,z,φ) centered at c, with axial coordinate z=k(x-c)·d and ρ=k times the distance from L_d. At x_0, ρ>0. The ambient rotation field is the nonzero φ-direction. Since it lies in the tangent plane of M, φ restricted to M has nonzero differential. Therefore a local level set φ=φ_0 cuts M transversely in a regular smooth meridian arc through x_0. This step uses neither a spherical parametrization of M nor a radius graph.

On that half-plane define u(ρ,z)=exp(−ik d·c)Ũ_B(x). It is complex real analytic, and u=W_A(t,μ), where t=√(ρ²+z²)>0 and μ=z/t. Equation (18) and (20) show that at x_0 its meridian gradient equals a nonzero complex scalar α times a nonzero real meridian normal vector: explicitly the dimensionless gradient has scalar exp(−ik d·c)q_D/k. Choose a constant phase θ with exp(−iθ)α positive real. Then

    f(ρ,z)=Re(exp(−iθ)u(ρ,z))

is real analytic and has nonzero gradient at x_0. The real analytic implicit function theorem makes {f=0} a regular analytic curve near x_0. The smooth meridian wall arc is contained in this curve, because u=0 on the wall. Both are regular one-dimensional curves. Project onto a coordinate having nonzero derivative along their common tangent at x_0; both curves are locally graphs over intervals in that coordinate, and the uniqueness in the implicit function theorem forces the smooth graph to equal the analytic graph on a smaller interval. Thus this actual wall arc is a relatively open analytic subarc. No claim about global analyticity of M has been made.

Parametrize it real analytically by s near 0, with nonzero velocity and x(0)=x_0. The coordinate map

    (ρ,z)↦(t,μ)=(√(ρ²+z²),z/√(ρ²+z²))

has Jacobian ρ/t²≠0. Its image along the arc is therefore a nonconstant real analytic curve (t(s),μ(s)); it extends holomorphically to a small complex s-disk, with t remaining nonzero. For real s, both W_A and W_A^sharp vanish along it, by u=0 and the real-conjugation property (4). The one-variable identity theorem gives both vanishing identities on the complex disk. This is exactly the nonconstant common germ in P2, with

    t(0)=k|x_0-c|>0.

No assumption that μ is a parameter, t is a single-valued function of μ, or a radial zero is simple enters this construction. Apply P2 to obtain

    |x_0-c|=a for every x_0∈P.                              (21)

## 6. Dense wall conclusion, full sphere, and full material

The distance function is continuous and P is dense in M. Equation (21) therefore implies

    M⊂S_a(c)={x:|x-c|=a}.                                  (22)

If c were on M, take a sequence from P approaching c. Equation (21) would give a=0, contrary to a>0. This excludes the center-on-wall case as a consequence, without ever taking a trace of Ũ_B at c.

The nonempty full boundary M is a compact embedded smooth two-manifold without boundary. Differentiating (22) gives T_xM⊂T_xS_a(c). Both tangent spaces have dimension two, so the derivative of the inclusion M→S_a(c) is an isomorphism at every point. The inverse function theorem makes its image open in the sphere; compactness makes the image closed. It is nonempty, and S_a(c) is connected, hence

    ∂D=M=S_a(c).                                           (23)

Finally D is open and disjoint from its boundary. The two connected components of R³\S_a(c) are B_a(c) and {x:|x-c|>a}. On each component, D has no relative boundary, so its intersection with that component is both open and closed and is therefore either empty or the entire component. Boundedness excludes the unbounded component; nonemptiness forces the bounded component to be included. Thus D=B_a(c). In particular equality also forces c∈D after the conclusion, rather than assuming it beforehand.

## 7. Dependencies, limitations and reproduction

The only nonlocal carrying mathematics is the exact supplied C138 §§1–9 and the stated C059 response material; the preceding reconstruction exposes the entire interface and its range. Basic holomorphic and subharmonic theory, smooth implicit functions, distributional Green identities, constant-coefficient elliptic regularity and outgoing spherical-harmonic uniqueness are used in the precise forms spelled out here and in DEPENDENCIES.md. No external research-paper theorem or novelty assertion is an omitted premise.

The author audit found no first unsupported mathematical implication in this connected proof. That is an author finding, not an independent verdict. The first open validation arrow at freeze is: this exact full B_all packet, together with its carrying predecessor texts, receives the coordinator-dispatched independent native review. No verified blueprint, general N/X/CB conclusion, center removability assertion, numerical certificate or formal proof is claimed.

To reproduce, compare source bytes to SOURCE_CHECK_001.json; read §§1–2 against complete C138 §§1–9 and C059 §§1–2,6; then check §§3–6 for the arbitrary-position physical closure. The coordinator must provide the full predecessor texts inline in the independent review request. File hashes identify the object under review and are not mathematical evidence by themselves.

# theorem B_all

## statement

For every k>0, d∈S², a>0 and c∈R³, and every nonempty bounded path-connected open material D whose full boundary is compact, embedded, one-sided C∞ and connected and whose own exterior R³\closure(D) is connected, consider ordinary three-dimensional sound-soft scattering with the same coefficient-one incident plane p(x)=exp(ik d·x). Equality of the complete complex far-field patterns of D and B_a(c) on S² at this one k and d implies D=B_a(c). No relative-position or center-location assumption is imposed; all original physical conditions of the stipulated CB class remain in force. The competitor is an arbitrary member of that class, not an a priori ball. No general N/X/CB assertion is made.

The original complete fixed input is included verbatim below for exact task binding; operational historical text is not executed by this author proof.

````text
# C139 — 球对任意合法 CB 竞争障碍的单入射可识别性

状态 PREPARED。固定任务发布不启动本机。用户把启动语派发给本地执行端后，授权执行一次 C139；不恢复 C138 或 Pharos，不自动开启 C140。

## 1. 唯一目标与范围

一般 CB 唯一性仍是终极目标。本轮只补足和核验 C138 已有机制可能支持的更广范围：

    对任意 k>0、d∈S²、a>0、c∈R³，及任意合法光滑 CB 障碍 D，
    F_D(·;d,k)=F_{B_a(c)}(·;d,k)  =>  D=B_a(c)。        (B_all)

D 非空有界、材料路径连通；完整边界紧致、嵌入、单侧 C∞ 且连通；自身外域 G_D=R³\closure(D) 连通。保留原仓库其余物理条件。入射始终是系数一的 p(x)=exp(ik d·x)，只用这一频率、这一方向的完整复远场。

不假设 c∈D；允许 c 在材料内、流体内或原边界上。不假设 D 与球嵌套、相交、分离或接触中的任何一种关系；不假设 D 球形、解析、凸、星形、近球、无共振或简单谱。只要求竞争者属于上述原 CB 类。

成功得到的是“其中一件原障碍为球时，对全部 CB 竞争者的唯一性”，不是两件任意非球形障碍的一般 CB 唯一性。不得用“球类可识别”模糊成竞争者也预先被假设为球。

## 2. 固定前件与准确接受状态

仓库：ddd99-debug/single-far-field-root。
C138 数学固定提交：da9c4f9a6f8d3da072ef7416aa756a0926451809。
前缀 R138：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

读取 R138/PROOF_PACKET_002.md、DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json、review_002/ACTUAL_RESPONSE.json；请求/返回/文件绑定从同目录及父级 MANIFEST.json 恢复。实际接受范围仍是旧 T_sph（c∈D 且 closure(D) 严格在球内），不得先修改旧接受记录以包含 B_all。

本轮承重前件是完整证明中 §§1–9 已经给出的球场去中心延拓与共同零曲线半径律，不是旧 T_sph 最后一句结论。须核实这些中间结论本身只要求初始实半径 b>0，并不使用 b<A 或 c∈D。§§10–11 的物理入口需要按本轮新几何重新证明。

新非作者验证工作区必须实际获得所用 C138 正文和依赖，登记 SHA-256、原 commit/path 和本地路径。不要重复 C138 第二审查中“历史文件不在工作区却声称认证历史哈希”的潜在歧义。C059 的历史元数据不与数学复核混算；如直接继承其公式，按 C138 的来源绑定取得原文；若将公式自含重建，明确记录。

CANDIDATE.md 是网页側提出的待核候选证明及来源表，不是新接受事实。发现缺口就修正或保留准确断点，不以任务要求为理由采信结论。C138 末尾复制的旧四小时启动文字仅是历史任务绑定，不作为本轮指令执行。

## 3. 要完成的证明链

按候选稿完整核实以下四步，可以选更短的正确实现：

1. 同远场 => U_D=U_B~ 在 G_D\{c}。先证明三维连通开集去一个点仍路径连通；区分实际场 U_D 与球场的数学延拓 U_B~。不要求球心奇点可去，不穿过 D 延拓 U_D。
2. 对每个离轴、非中心且实际 q_D≠0 的壁点，从球场局部旋转不变性得到旋转场切于壁面；经正规子午弧、实解析隐函数和复化，产生 W_A、W_A^sharp 的非恒定共同零曲线 germ。
3. C138 的正实半径律使上述每个点满足 |x-c|=a。通过正规点稠密和连续性推广到整张边界，特别处理 c∈∂D 与 q_D 的临界零点。
4. 从 ∂D⊂S_a(c) 推出 ∂D=S_a(c)，再由非空、有界、单侧完整边界得到 D=B_a(c)。不能从“存在一个球面壁片”直接跳到整壁相等。

本轮不要求先全局证明 D 轴对称；局部旋转切向已够用。不得在球心不属于材料时直接沿用旧“G_D 内处处是球场定义域”说法。不能将非恒定参数误当作 μ 必须是参数、t 必须是 μ 的单值函数。

## 4. 独立核验重点

冻结一份完整新陈述、连贯证明与依赖后，通过现有真实 Rethlas 原生独立上下文提交完整对象。仅一个提交在途。审查至少重建：

- 去点外域连通及唯一延拓的精确域；c 在三种位置时均合法；
- 球场相等给出的外侧迹和法向是否足够，是否偷用了材料内物理延拓；
- q_D 非零点稠密的局部零延拓证明；离轴正规点仍稠密；
- 局部旋转流/横截子午弧/解析零弧/全纯 germ 的每一接口；
- C138 §§3–9 的正半径律无嵌套前提，保留中心端点、无限全局分支及完整模态；
- 稠密点结论到整壁，以及开闭性到整个球和整个材料的末步。

可复用未变的前件，不为每个小引理安排两份整包冷审；但不能只让审查者看旧 correct 标签。记录作者稿接触情况，不称操作系统级盲审。若发现 C138 承重引理中的疑点，冻结最小问题与证据，C139 记 CHECKPOINT；没有授权撤销或改写旧事实图。

有完整修订可针对真实问题再提交；拒绝、修复前版本和最终绑定均保留。correct 只对应实际冻结版本，未返回记 pending/interrupted；不把无回执当数学错误。RETHLAS_VERIFIED、Lean、人工终审及 root 最终裁决分开记录。

## 5. 角色、时限与本机工具

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖分工读取。一个主作者及一个独立原生验证者为主，最多三个同时活动模型角色，包含协调器、helper、verifier 和 Horizon。最多一个原生验证请求在途。不启动 Pharos。

这是短程范围闭合，不另开非球形场探索。上限90分钟，从首次本地处理本启动授权（含准备、阅读和上传）起登记唯一T0，T_stop=T0+5400秒。约30–35分钟汇总准确证明接口，成熟整稿即送审；不等待统一时点。约60分钟优先冻结修订和交付，到点停止全部模型研究与审查。完成可提前收束，不以时间、额度或fact_id数量为目标。

先核对 C139 和本机活动状态：同轮 active 沿用已有T0，已结束不重启，有后继不回退，其他任务冲突先报告。使用现有已授权账号/后端，不购额、不自动溢出付费API、不升级重装。

本机已有 Archon Horizon。若非形式证明已完成且语义冻结，可以在现有权限允许和剩余时限内调用；本轮不把库开发或完整复分析形式化设为门槛。形式化去点连通等辅助引理不等于整个球可识别性已形式化。保存构建/公理审计，不使用 sorry/admit 或目标等价黑箱；权限不允许就记录，不绕过。

## 6. 定向历史比较与完成后的决策

在不拖延数学闭合的前提下做一次有界的原始文献/旧库对照（建议不超过15分钟，计入本轮时限）。比较准确量词：单个固定实频率与方向、完整复远场、三维声软、参考障碍为球但竞争者任意CB。球半径恢复、竞争者先验为球、共振区小频率、多次照射、仅模数据的特殊结果不能自动视为同一命题。取得原始定理全文才声称覆盖；访问不到则标未核实，不从未搜到推断世界首次。不把文献新颖性作为数学正确性的前提。

若 B_all 完成，在 NEXT_DECISION.md 只做后续评估：哪些步骤特属于球（单点外的全局延拓、轴对称、两相位增长律、正半径分类），哪个非球形子类可能有一个可明确检查的替代接口。最多选一个有依据的下一命题，并列首个未证箭头；没有依据则写明，不编造“直接推广”。本轮不启动这些推导、不自动C140。

用户后续贴回新结果时，网页协调者默认读取评估并给下一轮任务，无需用户重复“制定下一轮”；这不是无限本地续跑、恢复旧Goal或跨轮额度授权。

## 7. 交付、上传和停止

成果先保存为一个完整可复核对象：STATEMENT.md、PROOF.md、DEPENDENCIES.md、REVIEW_REQUEST/RESPONSE与绑定、RESULT.md、SCOPE_DELTA.md、NEXT_DECISION.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd。旧C138正文只按固定链接复用；给验证者的本地副本登记来源。SCOPE_DELTA逐项对照去掉的两项几何前提及仍保留的CB条件。

沿 Rethlas continuation_138 接续到 continuation_139 的新activation，写独立 author/* 分支。成熟数学交付与终场均增量上传私有 GitHub，固定 commit/path 并逐路径回读，生成全对象索引及 SHA-256。回复必须给完整证明、范围、真实验证与回读链接，不仅本机路径。不把归档成功当数学验收。网页任务单独 root/* 分支，不改旧归档、main、C064、原分叉、canonical/control、PR91。

启动时准备不依赖剩余额度的保存/停止/最小归档流程。到点、用户停止或更早真实硬限额时，停止本轮所有模型活动与待返请求；记录取消可见性。旧Goal只读确认paused，旧定时任务暂停或不存在均不重建。停止与上传独立处理，失败单独记录。截止后只允许非模型工具处理已有字节，不继续模型写总结，不自动C140。

本轮最高完成标准：完整 B_all 新范围证明获得准确绑定的独立原生 correct，并已固定归档。若只有范围草图、条件性推论或证据未返，准确CHECKPOINT，不扩大旧C138接受范围。

````

## proof

Assume the far fields are equal. Section 3 compares the actual competitor field with the ball's mathematical continuation precisely on the connected punctured own exterior. Section 4 supplies a dense set of actual nonzero-Neumann off-axis wall points. At every such point Section 5 supplies the nonconstant common holomorphic germ, and the fully scoped positive-radius law of Sections 1–2 forces its radius to be a. Section 6 extends that conclusion to the entire boundary and then to the entire material, obtaining D=B_a(c). All k,d,a,c,D above were arbitrary. This completes the author candidate for B_all, pending the independent review of the exact frozen packet.

<!-- END EXACT SOURCE sources/consumer_original/sources/C139/PROOF.md -->

## Exact archived source: sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json

Bytes: 2647; SHA256: 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json -->
{"verification_report":{"summary":"The supplied proof establishes B_all for every stated k, d, a, c and admissible smooth CB competitor D, without a relative-position or center-location assumption. The sequential review found no critical errors or gaps. The full-mode sphere construction preserves the coefficient-one incident plane, converges with the required derivatives on punctured compact sets, satisfies radiation outside the ball, and gives the claimed holomorphic continuation. The finite Hankel formula and positive sum-of-squares identity also agree with [NIST DLMF §10.49](https://dlmf.nist.gov/10.49).\n\nThe carrying C138 §§1–9 were rebuilt independently of their historical verdict. The two-phase estimates, closed pure analytic curve, compact maximum argument including all added t=0 limits, tanh radius bound, upper-semicontinuous fiber envelope, harmonic comparison and subharmonic Liouville argument are valid. The attained-maximum argument propagates constant t through every local branch of the connected curve. The all-degree Bessel asymptotics and Legendre orthogonality then force b=A for every positive starting radius b; neither b<A nor c∈D is needed.\n\nFor the new physical closure, G_D with c removed remains connected, so equal far fields give equality with the sphere continuation throughout that precise domain in all three center cases. Exterior traces yield the correct normal-gradient identity. Zero extension of the actual competitor field proves that nonzero Neumann points are dense, including near a possible center-on-boundary point. Every off-axis such point supplies a transverse meridian arc, whose local analyticity and complexification produce exactly the common germ required above. Density gives the whole boundary inside S_a(c); the inverse function theorem and compactness give equality with the sphere, and boundedness and nonemptiness identify the whole material as B_a(c). The unused material-path and boundary-connectedness assumptions are redundant in this chain.\n\nAll supplied carrying predecessor files are locally present, and their measured byte counts and SHA-256 values match the declared bindings; no fresh remote authentication is claimed. The reviewed local PROOF.md has SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. No external research-paper theorem is a premise requiring arXiv theorem retrieval. This verdict covers exactly B_all and its carrying proof, without changing C138's historical acceptance or asserting general two-obstacle uniqueness, novelty or formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
<!-- END EXACT SOURCE sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json -->

## Exact archived source: sources/consumer_original/sources/C140/candidate_001/STATEMENT.md

Bytes: 2443; SHA256: bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/STATEMENT.md -->
# C140 precise candidate statement and scope

RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY.
Status: complete author candidate, awaiting coordinator-owned independent review.

For every k>0, d in S^2, c in R^3 and a_parallel>a_perp>0, let

    E={x: ((x-c).d)^2/a_parallel^2
       + (|x-c|^2-((x-c).d)^2)/a_perp^2 <1}.

Consider the ordinary three-dimensional sound-soft exterior scattering fields
for the same coefficient-one plane p(x)=exp(ik d.x). If D is a nonempty bounded
path-connected open material whose full boundary is compact, embedded,
one-sided C-infinity and connected, and whose own exterior is connected, then

    F_D(.;d,k)=F_E(.;d,k) implies D=E.                     T_pro

The complete complex far field is retained. D has no relative-position,
focal-containment, rotational-symmetry, analyticity, star-shapedness, convexity,
near-reference, nonresonance or simple-spectrum assumption. All k>0 and all
stated semiaxes are included. No additional incidence is introduced.

The author candidate contains these carrying intermediate conclusions:

1. For f=sqrt(a_parallel^2-a_perp^2), q=kf and x0=a_parallel/f, the actual
   complete field continues real analytically to R^3\Sigma, with
   Sigma={c+s d:|s|<=f}. Its separated full sum is jointly holomorphic on
   (C\[-1,1]) x C, with every fixed mixed derivative normally convergent.
   PROOF.md (4.3) supplies its explicit factorial tails.
2. On that common complex domain the exact outgoing amplitude and its sharp
   companion satisfy (4.4). Thus their common zeros obey (4.6),(4.7).
3. Every nonconstant common holomorphic germ through real xi=b>1 has b=x0.
   This includes nonproper projections, infinitely many global sheets,
   ramified local branches, and all ends over the removed segment.
4. The actual arbitrary CB wall yields those germs densely; the own-exterior
   comparison uses G_D\Sigma without assuming Sigma⊂D.

These are author claims to be independently checked, not previously accepted
facts. T_pro is the object proposed for review; this packet is not merely an
intermediate-theorem submission. No independent acceptance is claimed, and no
claim concerning arbitrary pairs of nonprolate obstacles is made.

The exact complete original input data/c140.md is reproduced in the final
theorem statement of PROOF.md, after all auxiliary proofs. Its operational
historical text does not override the user's immutable finite run boundaries.


<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/STATEMENT.md -->

## Exact archived source: sources/consumer_original/sources/C140/candidate_001/PROOF.md

Bytes: 43322; SHA256: 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/PROOF.md -->
# C140 — full axial prolate response and compact-segment common-curve rigidity

Complete author candidate for independent review; no independent verdict.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Fixed parameters: k>0, f>0, x0>1, q=k f. Here x0 is the task's xi0.

## 1. Angular basis and quantitative tails

Write P(z)=z^2-1, d_l=l(l+1), and L_l(t)=sqrt((2l+1)/2) P_l(t), where
P_l(1)=1. The regular zonal-sphere realization of
A=-((1-t^2)v')'+q^2t^2v on L2(-1,1) has real orthonormal eigenfunctions S_n
and ordered eigenvalues

    d_n <= lambda_n <= d_n+q^2.                            (1.1)

This follows from the restricted compact-form construction in C048_P.md §2:
the Legendre basis diagonalizes the unperturbed form, its form-domain
inclusion in L2 is compact, and the bounded nonnegative potential preserves
this construction. Min-max gives (1.1). The exact imported statements and
bindings are in DEPENDENCIES.md. No special-function asymptotic is a premise.

Let V be multiplication by t^2, with norm <=1. Its real symmetric matrix V_ml
in the L_l basis is zero unless m-l is 0 or ±2. Define

    c_nl=<S_n,L_l>,          N=max(2,ceil(q^2)+2).

### Lemma 1.1 — high and low degree leakage

For n>=N and 1<=j<=floor(n/2),

    ||Proj_{l<=n-2j}S_n||_2 <= (q^2/n)^j/j!.              (1.2)

For every integer p>=max(n,N) and j>=0,

    ||Proj_{l>=p+2j}S_n||_2
       <= (q^2/2)^j/[j!(p+1)...(p+j)]
       <= (q^2/2)^j/(j!)^2.                              (1.3)

Empty products are 1.

**Proof.** The compression of A to degrees <=m is bounded above by d_m+q^2.
Projecting the exact eigen-equation, and using bandwidth two, gives

    E_m <= q^2/[lambda_n-d_m-q^2] E_{m+2},

whenever the denominator is positive. At m=n-2j>=0 it is at least

    2j(2n-2j+1)-q^2 >= n j,

since j<=n/2 and n>=N. Iterate from E_n<=1. For the high projection, the
compressed form is bounded below by d_m, so its positive resolvent gives

    F_m <= q^2/[d_m-lambda_n] F_{m-2}.

At m=p+2j, j>=1, its denominator is at least
2j(2p+2j+1)-q^2 >=2j(p+j). Iterating from F_p<=1 proves (1.3).
These are bounded resolvents of compressed forms; no nonzero tail has been
discarded. ∎

### Lemma 1.2 — entire angular continuation, parity and global growth

Each S_n extends to an entire function. Its eigenspace is one dimensional,
S_n(-z)=epsilon_n S_n(z) with epsilon_n in {1,-1}, and S_n(±1)!=0.
For n>=N, epsilon_n=(-1)^n. Put

    M=1+2|z|,   C_S=4(N+2),   a=N+1+2q.

For all n>=0 and z in C,

    |S_n(z)| <= C_S(n+1) M^n exp(a M).                    (1.4)

**Proof.** The Legendre recurrence gives |P_l(z)|<=M^l, so
|L_l(z)|<=sqrt(l+1)M^l. For fixed n, apply (1.3) to both chains starting at
p and p+1, p>=max(n,N). Their factorial-square tails make
sum_l c_nl L_l normally convergent on every disk. Its real L2 sum is S_n.
Termwise derivatives give the entire equation

    (P S_n')'+(q^2 z^2-lambda_n)S_n=0.                    (1.5)

Two entire solutions of (1.5) have constant P times their Wronskian;
evaluation at 1 makes that constant zero. This proves simplicity.
Reflection therefore multiplies S_n by a sign. An analytic solution
vanishing at 1 has every Taylor coefficient zero: the coefficient solving
for its (j+1)st Taylor coefficient has nonzero factor 2(j+1)^2. The analogous
coefficient at -1 is nonzero as well. Thus neither endpoint value vanishes.

For n>=N, restricting (L-lambda_n)S_n=-q^2 V S_n to l!=n gives
||Proj_{l!=n}S_n||_2<=q^2/n<1. Indeed below n the spectral gap is at least
2n, and above n at least 2n+2-q^2>=n. Hence c_nn!=0, forcing parity (-1)^n.

For n>=N, Cauchy-Schwarz bounds the head l<=n by (n+1)M^n. The remaining
parity chain is bounded, using (1.3), by

    sqrt(n+1)M^n sum_{j>=1} sqrt(2j+1)(q^2M^2/2)^j/(j!)^2
       <= sqrt(n+1)M^n exp(2qM),

because sqrt(2j+1)<=2^j and sum x^j/(j!)^2<=exp(2sqrt(x)).
For n<N, keep the head l<=N+1 and use the two chains starting at N,N+1.
Their head and tails are bounded by
3(N+2)M^(N+1)exp(2qM). Since M^(N+1)<=exp((N+1)M), the displayed C_S,a
work for every n. ∎

### Lemma 1.3 — factorial decay of the actual plane coefficients

Let t0=q x0 and define

    I_n(xi)=integral_{-1}^1 exp(iq xi t)S_n(t)dt,
    B=exp(t0+q^2),
    C_I=2exp(t0^2/6)[1+exp(t0)max(1,t0)]+sqrt(2)N!.

Then, for every n>=0,

    |I_n(x0)| <= C_I B^n/n!.                              (1.6)

No I_n is assumed nonzero or used as a denominator.

**Proof.** Rodrigues integration by parts gives the plane's complete
Legendre coefficients b_l(t)=sqrt(2(2l+1))i^l j_l(t). Substitution into
the spherical Bessel equation gives

    j_l(t)=t^l/(2l+1)!! sum_{r>=0}
       (-1)^r t^(2r)/[2^r r! product_{h=1}^r(2l+2h+1)].

Thus, for the fixed positive t0,

    |b_l(t0)|<=2exp(t0^2/6)t0^l/l!,                       (1.7)

using sqrt(2(2l+1))/(2l+1)!!<=2/l!. For n>=N, parity and (1.2) bound
the head of sum_l c_nl b_l(t0), after the factor 2exp(t0^2/6), by

    sum_{j=0}^{floor(n/2)}
             (q^2/n)^j t0^(n-2j)/[j!(n-2j)!]
       =[z^n]exp(t0z+q^2z^2/n)
       <=n^(-n)exp((t0+q^2)n) <=B^n/n!.

The positive-coefficient bound is evaluation at z=n. The rest is bounded by

    sum_{l>n} t0^l/l! <=exp(t0)t0^(n+1)/(n+1)!
                     <=exp(t0)max(1,t0)B^n/n!,

using |c_nl|<=1. For n<N, |I_n(x0)|<=sqrt(2) by Cauchy-Schwarz; the last
term in C_I covers those indices. All scalar products converge absolutely. ∎

The entire integral I_n(xi) also satisfies exactly

    (P I_n')'+(q^2xi^2-lambda_n)I_n=0.                    (1.8)

This follows by two integrations by parts; the endpoint terms vanish because
1-t^2 vanishes and S_n is regular. Equivalently, applying the two separated
operators to exp(iqxi t) gives opposite terms. The angular convention is
+q^2t^2 throughout, without an unannounced eigenvalue shift.

## 2. Outgoing radial construction and combined monodromy

Set Omega=C\[-1,1]. This complex radial domain differs from the physical
focal segment. Its fundamental loop surrounds both regular singularities.

### Lemma 2.1 — a convergent outgoing construction at infinity

For every n a nonzero radial solution R_n^+ satisfies

    R_n^+(xi)=exp(iqxi)/xi [1+O_n(1/xi)]

on the positive real axis, with differentiated asymptotics.
The amplitude xi exp(-iqxi)R_n^+(xi) is holomorphic for |xi|>sqrt(8),
including infinity. This assertion comes from a convergent series.

**Proof.** The exact spherical outgoing functions are

    h_l(w)=(-i)^(l+1)exp(iw)Q_l(i/w)/w,
    Q_l(v)=sum_{m=0}^l (l+m)!v^m/[2^m m!(l-m)!].

They follow by substitution in the spherical radial equation and its l=0,1
initial values. Define

    H_n(xi)=sum_{l>=0} c_nl sqrt(2(2l+1))i^l h_l(qxi).    (2.1)

For fixed r>sqrt(8) and |xi|>=r, positivity of the absolute coefficients,
followed by comparison with the top coefficient of Q_l, gives

    |Q_l(i/(qxi))|<=exp(2qr)(2l-1)!!/(qr)^l
                  <=exp(2qr)2^l l!/(qr)^l.              (2.2)

Indeed the term m=l-p divided by the top term at |xi|=r is at most
(2qr)^p/p!. Include l=0 with (-1)!!=1. For a high-degree chain l=p+2j,
(1.3) gives |c_nl|<=(q^2/2)^j/(j!)^2. Its contribution to
xi exp(-iqxi)H_n is bounded by a fixed-n constant times

    (p+2j+1)^(p+1)(8/r^2)^j.

Here (p+2j)!/(j!)^2 <=(p+2j)^p 4^j, with the j=0 term treated separately.
This series converges; fixed derivatives cost only further polynomial
factors on smaller exterior domains. In w=1/xi it is a normally convergent
sum of polynomials on |w|<=1/r, so the amplitude is holomorphic at w=0.

It remains to check the differential equation. With
J_l=sqrt(2(2l+1))i^l h_l(qxi), the spherical degree derivative recurrence
v_l'=q[l v_{l-1}-(l+1)v_{l+1}]/(2l+1), applied twice, gives

    J_l''=-q^2 sum_m V_ml J_m,
    (P J_l')'+q^2xi^2 J_l=d_l J_l-J_l''.

Only degrees l-2,l,l+2 occur. The negative-degree coefficients vanish at
l=0,1. The i^l factors supply the off-diagonal signs; the normalization is
the same as that of multiplication by t^2 on L_l. Since

    d_m c_nm+q^2 sum_l V_ml c_nl=lambda_n c_nm,

termwise summation proves the radial equation for H_n. The proved derivative
convergence justifies all reindexings. Its amplitude at infinity is

    -i/q sum_l c_nl sqrt(2(2l+1))=-2i S_n(1)/q !=0.

Divide by this constant to define R_n^+. ∎

### Lemma 2.2 — single-valued continuation to Omega

Every solution of the nth radial equation continues single-valuedly to
Omega. Neither individual endpoint is asserted removable.

**Proof.** The entire S=S_n solves the same radial equation. Away from its
zeros, reduction of order gives the second solution

    S(xi) integral dxi/[P(xi)S(xi)^2].                   (2.3)

At a zero z!=±1, ODE uniqueness gives S'(z)!=0. Write
S=a t+b t^2+..., t=xi-z. The equation gives 2b/a=-P'(z)/P(z);
hence 1/(PS^2) has a double pole but zero residue. Its primitive is
single-valued meromorphic there and multiplication by S removes the pole.
At the endpoints the residues are exactly

    1/[2S(1)^2],              -1/[2S(-1)^2],             (2.4)

whose sum is zero by parity. Any loop in Omega winds equally around the two
endpoints. The finitely many zeros of S enclosed by a compact loop have
zero residue. All periods of the integrand therefore vanish, after its zeros
are punctured temporarily; their apparent singularities in (2.3) remove.
This and S span all local solutions. The ODE has no other finite singularity.
Individual endpoint loops are not loops in Omega, and may have logarithmic
monodromy. ∎

On the positive real interval the flux is

    P Im(conjugate(R_n^+)(R_n^+)')=q.                    (2.5)

Differentiation proves constancy and Lemma 2.1 fixes the value. Therefore
R_n^+(x0)!=0. Put r_n=R_n^+/R_n^+(x0). Flux is not being misused as a
uniform denominator bound: that bound is supplied by the next argument.

## 3. Fixed physical boundary and scaled radial propagation

Write the physical prolate map as

    X(xi,omega)=c+f(sqrt(P(xi))omega_perp+xi omega_3 d).

It is smooth for xi>1 in sphere charts including the poles.
Let E={xi<x0}, h=1/2, x1=x0+h, R=f(x1+1), and
X_R=B_R(c)\closure(E). Let T_k be the exact outgoing spherical DtN on
S_R(c), and define on H1(X_R)

    a_k(u,v)=integral_XR(grad u.grad conjugate(v)-k^2u conjugate(v))
                      -<T_k gamma_R u,gamma_R v>.

Let V_0 have zero inner trace. Choose C_a>=1 with
|a_k(u,v)|<=C_a||u||H1||v||H1 on H1(X_R), and put

    beta=inf_{0!=u in V_0} sup_{0!=v in V_0}
                |a_k(u,v)|/(||u||H1||v||H1)>0.           (3.1)

These are independent fixed-domain forward constants. C048_P.md Appendix F
proves their finiteness and positivity: its explicit outgoing multipliers
bound T_k; a coercive zero-frequency form plus a compact perturbation gives
Fredholm index zero; the positive imaginary flux and connected-exterior
continuation give zero kernel. Thus its inverse V_0*->V_0 is bounded.
No all-mode continuation norm or uniformity over different geometries is
assumed in (3.1).

For an explicit lift use chi(xi)=1-(xi-x0)/h on [x0,x1], zero above x1,
and G_n(X(xi,omega))=chi(xi)S_n(omega_3). Define

    C_E^2=f^3 x1^2 h/3+f(x1^2-1)/h+f h/3,
    C_*=C_a(1+C_a/beta)C_E^2/f,
    sigma_n=sqrt(1+lambda_n),       gamma=q+2.

The prolate volume and gradient factors give

    ||G_n||H1(X_R)^2<=2pi C_E^2 sigma_n^2.               (3.2)

The three terms are bounded by 2pi times f^3x1^2 integral chi^2,
f(x1^2-1) integral |chi'|^2, and f lambda_n integral chi^2.
Here integral chi^2=h/3, integral |chi'|^2=1/h.
The piecewise linear lift is H1, sufficient for this argument.

### Lemma 3.1 — actual initial derivative bound

For every n,

    P(x0)|r_n'(x0)|<=C_*sigma_n^2.                       (3.3)

**Proof.** For fixed n, u_n=r_n(xi)S_n(eta) is smooth on the exterior of E,
solves Helmholtz, has inner datum S_n, and is outgoing by Lemma 2.1.
The real-coordinate relation xi=|x-c|/f+O(|x|^(-1)) and its derivatives
give the physical Sommerfeld condition. Thus u_n is the actual outgoing
Dirichlet solution by uniqueness. In X_R, u_n=G_n+w_n, w_n in V_0, with
a_k(w_n,v)=-a_k(G_n,v). Consequently

    ||u_n||H1<=(1+C_a/beta)||G_n||H1.

Green's identity against G_n gives exactly

    a_k(u_n,G_n)=-2pi f P(x0)r_n'(x0).

The minus sign comes from the outward normal of X_R on its inner wall;
dS/h_xi=fP(x0)d omega and integral S_n^2 d omega=2pi.
Combine this identity with (3.2). ∎

### Lemma 3.2 — compact exponential propagation and exterior amplitude

For paths in Omega starting at x0, of lengths at most ell, lying in
|xi|<=rho, |P(xi)|>=delta>0, put b_path=1+delta^(-1)+q^2rho^2.
At their endpoints,

    |r_n|<=(1+C_*sigma_n)exp(b_path ell sigma_n).         (3.4)

Finite path families plus small endpoint disks cover any radial compact
set. Cauchy estimates on slightly enlarged compact sets give each fixed
derivative with its factorial/disk-radius factor.

For the global exterior set define

    r=max(4,x0+1),     ell=r-x0+2pi r,
    b=1+P(x0)^(-1)+q^2r^2,
    H=exp(b ell),
    C_R=r exp(qr)(1+C_*gamma)exp(b ell gamma).

For every n and |xi|>=r,

    |xi exp(-iqxi)r_n(xi)|<=C_R(n+1)H^n.                 (3.5)

**Proof.** The state (r_n,P r_n'/sigma_n) has derivative matrix

              [ 0                     sigma_n/P ]
              [ (lambda_n-q^2xi^2)/sigma_n      0 ].

Its induced l1 norm is at most b_path sigma_n. Its initial l1 norm is
at most 1+C_*sigma_n by (3.3). Gronwall along arc length proves (3.4).
Use 1<=sigma_n<=n+gamma and
1+C_*sigma_n<=(1+C_*gamma)(n+1).

To reach |xi|=r, travel from x0 to r on the positive real axis and then
around the circle. The length is at most ell, |xi|<=r, and
|P|>=P(x0). Lemma 2.2 ensures consistent continuation around the whole circle.
Multiplying (3.4) by |xi exp(-iqxi)|<=r exp(qr) gives (3.5) there.
By Lemma 2.1 this amplitude is holomorphic at infinity. The maximum principle
in 1/xi extends the same bound throughout |xi|>=r. ∎

## 4. The full actual field and explicit summable tails

Define on Omega x C

    S_out(xi,eta)=sum_{n>=0} I_n(x0)r_n(xi)S_n(eta),
    W(xi,eta)=exp(iqxi eta)-S_out(xi,eta).                 (4.1)

### Lemma 4.1 — full normal convergence and physical identification

The sum (4.1) is holomorphic on Omega x C, with every fixed mixed derivative
normally convergent on compact sets. In physical space,

    U_tilde_E(x)=exp(ik d.c)W(xi(x),eta(x))                (4.2)

is real analytic and solves Helmholtz on R3\Sigma, where
Sigma={c+s d:|s|<=f}. It restricts to the actual total field outside E, for
exactly the prescribed coefficient-one incident plane.

**Proof, including the quantitative tail.** For a radial compact K choose
finitely many paths and slightly enlarged endpoint disks as in (3.4). Put

    H_K=exp(b_path ell),
    D_K=(1+C_*gamma)exp(b_path ell gamma).

For an angular compact with |eta|<=Y set M_Y=1+2Y and X_K=B H_K M_Y.
Lemmas 1.2, 1.3, 3.2 bound the nth summand by

    C_I D_K C_S exp(a M_Y)(n+1)^2 X_K^n/n!.

Since (n+1)^2<=4^n for every n>=0, the tail from n=m is at most

    C_I D_K C_S exp(a M_Y+4X_K)(4X_K)^m/m!.               (4.3)

For derivative orders alpha,beta, use the bound on the enlarged product
compact and multiply by
alpha! beta! epsilon_xi^(-alpha) epsilon_eta^(-beta), where the fixed
polydisk radii stay inside that enlarged set. This proves all the stated
derivative convergence with an actual summable tail, rather than an
undefined norm of the desired sum. Termwise second derivatives pass the
separated Helmholtz equation to the sum.

At xi=x0 completeness gives sum I_n(x0)S_n=exp(iq x0 eta) in L2(-1,1).
Normal convergence makes it a pointwise identity there, and the entire
angular identity theorem extends it to all complex eta. Thus W has the
whole zero reference-wall trace.

The coordinate functions
xi=(|x-c-fd|+|x-c+fd|)/(2f) and eta=(x-c).d/(f xi)
are real analytic off Sigma, including the exterior parts of the rotation
axis. Formula (4.2) is therefore analytic there. The coordinate PDE holds
off the axis and extends across it by analyticity. No vanishing polar
coordinate is divided out in this argument.

Radiation is also verified for the full sum. By (3.5), the amplitude
xi exp(-iqxi)S_out has a normally convergent series, including at infinity,
on |xi|>=r and bounded eta; angular derivatives do too. Cauchy estimates
in 1/xi show that it is bounded and its xi derivative is O(xi^(-2)) in the
real far region. Hence S_out=O(1/xi) and
(partial_xi-iq)S_out=O(xi^(-2)), uniformly for real |eta|<=1.
For s=|x-c| and fixed physical direction,
xi=s/f+O(s^(-1)), partial_s xi=1/f+O(s^(-2)), and
partial_s eta=O(s^(-3)), uniformly in direction. The angular derivative
bound gives (partial_s-ik)S_out=O(s^(-2)).
Thus -exp(ikd.c)S_out is outgoing. Exterior Dirichlet uniqueness identifies
(4.2) as the actual total field. Its fixed phase restores exp(ikd.x)
exactly, without altering amplitude, direction or frequency. ∎

### Lemma 4.2 — global correlated-phase estimate

On the conjugation-invariant domain Omega x C define

    W^sharp(xi,eta)=overline(W(conjugate(xi),conjugate(eta))),
    A_out=exp(-iqxi)S_out.

These are holomorphic coefficient reflections, not antiholomorphic
conjugations at complex arguments. Let

    C_A=max(1,C_I C_R C_S),    b_A=a+4BH,
    L=max(1,qr,log(C_A)+2b_A).

For |xi|>=r and all eta,

    max(|A_out|,|A_out^sharp|)
             <=C_A exp(b_A(1+2|eta|))/|xi|.              (4.4)

At every common zero of W and W^sharp,

    exp(iqxi(eta-1))=A_out,
    exp(-iqxi(eta-1))=A_out^sharp,                        (4.5)
    |Im(qxi(eta-1))|<=L(1+|eta|).                        (4.6)

For every Y>=0, such zeros with |eta|<=Y satisfy

    |xi|<=max(r,C_A exp(b_A(1+2Y))).                      (4.7)

**Proof.** Sum (3.5), (1.4) and (1.6), using (n+1)^2<=4^n, to get (4.4).
Reflection has the identical bound and the incoming radial phase.
The two exact zero equations give (4.5), so their larger modulus is
exp(|Im(qxi(eta-1))|). For |xi|>=r this gives

    |xi| exp(|Im(qxi(eta-1))|)
                  <=C_A exp(b_A(1+2|eta|)).              (4.8)

Dropping the exponential proves (4.7). Taking logarithms and using r>=4
gives (4.6) in that region. When |xi|<r, the elementary estimate
|Im(qxi(eta-1))|<=qr(1+|eta|) gives (4.6) directly.
There is no field bound or assigned field value at a slit end in this step. ∎

## 5. Every finite and infinite curve end is paid

### Lemma 5.1 — compact maximum comparison with the segment retained

Let C be a closed connected pure one-dimensional analytic subset of
C_eta x Omega_xi. Suppose |xi| is bounded on C over each bounded eta disk.
For a bounded base disk D, let K be the closure in C^2 of C over closure(D).
Then K is compact. Every point of K not in C has xi in [-1,1].

Suppose F is holomorphic on a neighborhood of the actual portion of C
under consideration, extends continuously to K, and |F|<=b0 on both the
base-circle portion and every added segment end. Then |F|<=b0 on C over D.

**Proof.** Local boundedness of xi gives compactness. Closedness inside
C x Omega shows that only the deleted segment can contain an added radial
point. If |F(p)|>b0, choose b'>b0 with 0<b'<|F(p)|. Let M_K bound
|eta|^2+|xi|^2 on K. Choose epsilon>0 with
epsilon M_K<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+epsilon(|eta|^2+|xi|^2),  log 0=-infinity,

attains a finite maximum away from zeros of F, added ends and the base circle.
On a nonconstant local parametrized analytic branch through that point,
log|F| is harmonic, while the other term has Laplacian
4epsilon(|eta'|^2+|xi'|^2). This is nonnegative and is not identically zero
on any branch disk. An interior maximum would make the pullback constant,
a contradiction. A ramified parametrization may have derivative zero at its
center, but not identically on a neighborhood. Vertical branches are covered
by the xi' term. ∎

The local branch facts used here are the precise elementary analytic-set
construction reconstructed in C139_PROOF.md §2.2: near each point a proper
analytic set in a complex surface has finitely many nonconstant local
parametrizations of each one-dimensional component, obtained from
Weierstrass root polynomials, finite local monodromy and removable bounded
roots after a power substitution. The one-dimensional part is closed and
pure, and its connected components are closed analytic subsets. No finite
global sheet count or proper projection is asserted. See DEPENDENCIES.md
for the complete imported statement and fixed local binding.

### Lemma 5.2 — constant radial coordinate for curves through xi>1

Suppose the C of Lemma 5.1 satisfies, for q>0 and L>=qr with r>=4,

    |Im(q(eta-1)xi)|<=L(1+|eta|).                         (5.1)

If C contains a point with real xi=b>1, then xi is constant on C.

**Proof: global radial bound with nonzero endpoint costs.**
For R>1 put L_R=L(R+2), g=q(eta-1)xi and, over |eta-1|<=R,

    F_R=tanh(pi g/(8L_R))/(eta-1),
    F_R(1,xi)=pi q xi/(8L_R).                            (5.2)

On the curve, (5.1) implies |Im g|<=L_R. The tanh argument has imaginary
part at most pi/8, so no pole occurs near this compact curve portion and
|tanh|<=1 there: use
|tanh(x+iy)|^2=(sinh^2x+sin^2y)/(sinh^2x+cos^2y).
The apparent singularity at eta=1 is removable, since F_R is xi times an
analytic function of g. On the base circle, |F_R|<=1/R.

At every added end xi is in [-1,1]. Thus
|pi g/(8L_R)|<=pi q R/(8L_R)<=pi/32<1/2.
The elementary estimate |tanh w|<=2|w| for |w|<=1/2 gives

    |F_R|<=pi q/(4L_R)<=1/R                             (5.3)

there, also at eta=1. For completeness the elementary estimate follows
from |sinh w|<=sinh|w| and
|cosh w|>=1-(cosh|w|-1)=2-cosh|w|:
sinh s/(2-cosh s)<=2s for 0<=s<=1/2. One may bound
sinh s/s<=sinh(1/2)/(1/2)<11/10 and 2-cosh s>4/5 to obtain it.
The segment's nonzero xi is retained in (5.3); neither xi nor the field
has been assigned zero.

F_R is continuous on the compact K from Lemma 5.1: its poles avoid the
actual curve by (5.1) and avoid the added segment ends by the displayed
small-modulus bound. The lemma now gives |F_R|<=1/R over the whole disk.
At a fixed curve point let R tend to infinity. The tanh Taylor expansion
at zero, including the removable eta=1 value, yields

    |xi|<=8L/(pi q)=:R_bar.                              (5.4)

This rules out every infinite radial end without assuming a proper
projection or an algebraic curve.

**Proof: floor envelope and all remaining finite ends.**
Define on the entire eta plane

    u(eta)=log max(1,sup{|xi|:(eta,xi) in C}),             (5.5)

where an empty fiber contributes 1. It is finite, nonnegative and bounded
above by log R_bar. Whenever the supremum exceeds 1, a maximizing sequence
has an attained limit inside Omega: its modulus excludes the deleted segment.
For eta_j tending to eta, a positive limsup of u similarly has a limiting
actual fiber point. If the limsup is 0, nonnegativity suffices.
Therefore u is upper semicontinuous, including at empty fibers.

Let h be harmonic on a neighborhood of a closed disk, with u<=h on its
circle. Since u>=0, the harmonic minimum principle gives h>=0 in the disk.
Choose a holomorphic H with Re H=h. Apply Lemma 5.1 to

    F=xi exp(-H(eta)).

On the base circle |F|<=1. At an added segment end,
|F|<=exp(-h)<=1 because |xi|<=1. Consequently all actual fiber values
satisfy |xi|<=exp(h), and the floor 1 does too. Thus u<=h throughout.
For h harmonic in the disk and continuous on its closure, replace h by
h(center+s(eta-center)) plus the uniform boundary error, 0<s<1, and let
s increase to 1. These functions extend past the original disk and converge
uniformly to h. This proves full harmonic comparison, hence subharmonicity
of the finite upper-semicontinuous u.

A bounded-above subharmonic function on C is constant. The precise
one-variable fact is recalled in C139_PROOF.md §2.5: any positive mass of
its nonnegative distributional Laplacian would force logarithmic growth
of circle means by the Jensen/Riesz formula; zero mass leaves a harmonic
function bounded above, hence constant. Here the constant is positive
because the given fiber has b>1.

Take an attained fiber maximum xi_* with |xi_*|=exp(u)>1. The holomorphic
coordinate xi has this global maximum modulus on C. The maximum modulus
principle makes xi=xi_* on every local branch through a point with that
value. By the finite local branch description the locus {xi=xi_*} is
relatively open, and it is closed. Connectedness makes it all of C.
The original point forces xi_*=b. ∎

### Lemma 5.3 — positive-real common germs of the actual field

For the complete W in (4.1), any nonconstant holomorphic curve germ gamma
satisfying W∘gamma=W^sharp∘gamma=0 and xi(gamma(0))=b>1 has b=x0.

**Proof.** The common zero set is a proper analytic subset of Omega x C:
for example W(xi,0)=1+O(1/xi) on the large positive real axis, so W is not
identically zero. Its pure one-dimensional part and a closed connected
analytic component C carry the germ, by the local analytic-set statement
in Lemma 5.1. Equations (4.6),(4.7) supply exactly the hypotheses of
Lemma 5.2, including local radial boundedness and a single finite L.
It follows that xi=b on C. Since the original germ is nonconstant, its
eta coordinate is nonconstant; its open image and the entire identity
theorem give W(b,eta)=0 for all eta.

If b!=x0, the same full field is smooth outside the smaller of the two
confocal spheroids, has its whole inner-wall zero trace, is the prescribed
plane plus a complete outgoing field, and also vanishes on the whole larger
confocal surface. Lemma 4.1 and exterior uniqueness identify it as the
actual field of the smaller spheroid. This contradicts precisely C048
statement (A) with empty common outside obstacle: at the same k and axial
coefficient-one plane, the actual field of E_a, 1<a<b, cannot vanish on all
of partial E_b. Translation to center c multiplies by exp(ikd.c), a fixed
nonzero phase, and does not change the physical incident data.
Thus b=x0. No old C048 finite-mode elimination was used before the second
whole confocal wall had actually been proved. ∎

## 6. Arbitrary smooth CB competitors

### Lemma 6.1 — punctured own-exterior comparison without focal containment

Let O be connected and open in R3 and Sigma a closed line segment.
Then O\Sigma is path connected when nonempty.

**Proof.** First connect two points by a finite polygonal path in O.
A compact path is covered by finitely many convex balls with closures in O;
subdivide it and choose intermediate points in successive open overlaps,
outside Sigma. Within each ball connect its two chosen points by two
segments through a further point of that ball. For a fixed endpoint not
in Sigma, points whose joining segment meets Sigma lie in the affine
span of that endpoint and Sigma, of dimension at most two. The two bad
affine subspaces cannot cover a three-dimensional ball. Choose the further
point outside them. Both connecting segments stay in the ball and avoid
Sigma. Concatenation proves the assertion. It uses neither simple
connectivity nor containment of Sigma in O. ∎

Assume now F_D=F_E for the same fixed plane. Far-region Rellich equality
and Lemma 4.1 give U_D=U_tilde_E there. Both solve Helmholtz on
G_D\Sigma, which is connected by Lemma 6.1. Analytic continuation gives

    U_D=U_tilde_E on G_D\Sigma.                           (6.1)

Let M=partial D and q_D=partial_nu U_D, with nu pointing into the actual
exterior. At every point of M\Sigma, taking the actual exterior traces in
a small one-sided wall neighborhood gives

    U_tilde_E=0,          grad U_tilde_E=q_D nu.          (6.2)

This comparison uses U_D only on its own physical exterior. There is no
relative-position condition between D and E, and no assumption Sigma⊂D.

### Lemma 6.2 — dense regular meridian germs

The set of off-axis points in M where q_D!=0 is open dense in M.
At each such point the actual wall supplies a nonconstant holomorphic
common-zero germ of W,W^sharp through a real xi>1.

**Proof.** The detailed zero-extension and local-meridian construction in
C139_PROOF.md §§4–5 applies in the following exact form. If q_D vanished
on an open wall patch, extend U_D by zero across that patch. Both interface
terms in its distributional Helmholtz equation vanish because both Cauchy
traces are zero. Interior elliptic regularity and the harmonic lift
exp(ks)U_D(x) make the extension real analytic; zero on one open side
forces zero in a ball and then throughout the connected G_D.
This contradicts U_D=p+O(1/|x|) with |p|=1. Hence q_D has no open zero
patch. A two-dimensional smooth embedded wall has no open patch in the
axis c+R d. These two open dense conditions give the asserted dense set.

At such a point, the nonzero rotational vector X=d cross (x-c) satisfies
X U_tilde_E=0 by (4.2). Equation (6.2) implies X.nu=0, so X is tangent to
the actual wall locally. ODE uniqueness for its local flow makes a meridian
half-plane transverse to the wall and supplies a regular smooth meridian arc.

The meridian field is complex real analytic and has gradient equal to the
nonzero scalar exp(-ikd.c)q_D times a real meridian normal (with the harmless
coordinate scale accounted for). Rotate by a constant phase so that the real
part has nonzero gradient. Its regular zero curve is analytic by the analytic
implicit function theorem. The smooth wall arc contained in that curve is
a relatively open analytic subarc: project to a coordinate with nonzero
tangent derivative and use uniqueness of the local implicit graph.

Off the axis, the map
rho=f sqrt((xi^2-1)(1-eta^2)), z=f xi eta
has Jacobian

    f^2(xi^2-eta^2)/[sqrt(xi^2-1)sqrt(1-eta^2)]>0.

Thus the analytic meridian arc becomes a nonconstant analytic (xi,eta) arc,
with real xi>1. Complexify its parameter in a small disk. Both W and W^sharp
vanish on its real subarc, so the holomorphic identity theorem gives their
vanishing on the complex disk. No radial graph, proper projection, simple
radial zero or global analyticity of D was assumed. ∎

Lemma 5.3 now gives xi=x0 at every point of this dense wall set.
The coordinate xi(x), defined by the continuous focal-distance formula
even on Sigma, is continuous everywhere. Hence M is contained in
{xi=x0}=partial E. Points of M on Sigma are excluded by this same limit,
since xi=1 on Sigma and x0>1.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface is a local diffeomorphism: its tangent spaces have the
same dimension and its derivative is injective. Its image is nonempty,
open and closed, and so M=partial E. The complement of an ellipsoid surface
has exactly its bounded inside and unbounded outside components, as follows
also by an invertible affine map from the sphere. On each component D has
no relative boundary, so it contains that whole component or none of it.
Boundedness excludes the outside and nonemptiness forces the inside.
Therefore D=E. Every stipulated CB hypothesis is preserved; some of its
connectedness assumptions are stronger than this argument needs.

## 7. Proof status and reproduction boundary

The preceding lemmas are a complete author derivation, subject to independent
review. No verification response has been fabricated. The proof uses all
modes and the actual same-plane correlations, not free scattering coefficients.
Its only inherited research claim used to classify the final constant is
C048(A), with the exact request/return binding stated in DEPENDENCIES.md.
The C139 material supplies explicit local analytic-set and physical-wall
arguments, not a claimed spheroidal theorem.

Reproduce by checking the banded projection gaps, the factorial plane bound,
the h_l derivative recurrence and normal sum at infinity, the two endpoint
residues, the fixed-boundary Green pairing, the scaled propagation, and the
tail (4.3). Then check (4.8), both nonzero-end estimates in §5, and the
arbitrary-position physical comparison in §6. No numerical scattering,
optimization, parameter search, interval exhaustion or formal proof is used.

The exact final theorem and complete original input follow at the end of the
frozen manuscript. All auxiliary proofs precede the final target statement.
# theorem T_pro — exact final target

## statement

The complete original input follows verbatim. Its unique mathematical target
is T_pro in §1, with every stated quantifier and CB hypothesis retained.
Its historical operational text is reproduced for exact binding and is not
executed in place of the user's finite C140 run instructions.

````text
# C140：轴向长旋转椭球的全实际场与共同零壁刚性

状态 PREPARED。网页发布仅准备任务，不启动本机。用户向本地控制入口派发固定启动语后，授权一次 C140。接续 Rethlas C139，不恢复旧 Goal、C138/C139 或 Pharos。

## 1. 唯一主目标

终极目标仍是一般 CB 唯一性。本轮攻下一非球形原场，而不是继续优化球附近的扰动半径。

固定 k>0、d∈S²、c∈R³、a_parallel>a_perp>0，取

    E={x: ((x-c)·d)^2/a_parallel^2
          + (|x-c|^2-((x-c)·d)^2)/a_perp^2 < 1}。

入射严格为系数一的 p(x)=exp(ik d·x)，轴线与入射方向平行。这是对参考障碍的公开限制，不是旋转原数据后增加入射。主目标为

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E，                    (T_pro)

其中 D 是任意合法光滑 CB 竞争障碍：非空有界、材料路径连通、完整边界紧致嵌入单侧 C∞ 且连通、自身外域连通。D 不预先是旋转体、椭球、解析、星形、凸或近参考；不要求与 E 嵌套，也不要求包含其焦线。全部共振及原完整复远场保留。

T_pro 是待研究命题，不是已存在结果。即使完成，也不是任意两件非球形障碍的一般 CB；非轴向照射、三轴椭球及一般 N/X 仍分别记范围。

## 2. C139 基线和旧机制边界

仓库 ddd99-debug/single-far-field-root。
C139 数学 ref=6a5d2a2dc566e78aaf92dfedae0cbd329ba58848；最后回执 ref=7cc51ec9ce79bf19e49b0514fa8bfce5756096df。
固定目录、原生响应及旧 C048 入口见 SOURCES.md。

先读取 C139 PROOF/DEPENDENCIES/实际响应/NEXT_DECISION。C139 现有 correct 已覆盖球对任意原 CB 竞争者的 B_all，不重复提交。该回执不覆盖本轮椭球命题。旧文中的 pending 标题按实际冻结绑定解释，不改旧正文。

C048 已有共焦长旋转椭球的原平面波排除、完整角算子和径向方程。这些优先复用，不能再次作为本轮新成果。特别注意：C048 通过“两张共焦零壁”先消去全部高角模，再延拓剩余有限和；它没有自动证明原单椭球实际场的无穷和在整个焦线补集收敛。

MATH_NOTE.md 是本次提出的推导入口，不是新接受事实。先核对每个公式、归一化、域与极限；不得因任务书给出就当作前件。

## 3. 首要困难与必要取舍

先尝试证明指定原实际椭球场有一个单值数学延拓

    U_tilde_E ∈ C^omega(R³\Sigma)，
    Sigma={c+s d: |s|≤f}， f=sqrt(a_parallel²-a_perp²)， (P1)

并在原实际外域等于 U_E=p+s_E，保留全模态及完整出射尾。P1 尚未证明，焦线 Sigma 只是本轮首先检验的充分例外集，不预设它恰为最小非可去奇异集。

不把“精确找出每一个不可去奇点”设为强制先决条件。一个足以支持任意竞争者比较的已证延拓域即可；只有其边界妨碍后续比较时，再支付所需不可去性或端部结构。若 P1 过强，须区分：某种级数不收敛、某条路径有单值化问题、真实场不能延拓——三者不等同。寻找另一合法表示或给出准确失败行，不伪称反例。

P1 本身是工具入口，不是新的唯一性机制。本轮继续追求来自同一实际场两相位的限制，排除任意原竞争壁提供的共同零曲线。优先争取

    W(gamma)=W^sharp(gamma)=0，
    gamma 是通过实 xi>1 点的非恒定全纯曲线芽
          => 该实点 xi=xi0，                           (P2)

或只对原竞争壁产生的曲线芽证明同样结论。P2 不要求消除所有孤立零点，也不预设每点横截。若更强的“所有复共同曲线 xi 恒定”失败，不因此放弃足够的原壁结论。

## 4. 具体数学推进顺序

### 4.1 全场表示与首个统一估计

按 MATH_NOTE 的规范建立轴对称角算子、积分定义的完整入射系数 I_n 和真实出射径向解 R_n^+，避免混淆不同手册的特征值位移或径向归一化。

从 k,f,xi0 固定且 n→∞ 的估计，证明无穷和在声明实/复域中的紧集正规收敛，包括所需固定阶导数、实际轴线处的光滑性、原壁迹和出射性。不得用固定 n 的远场渐近去控制全 n 尾；不得用大 kf 渐近当固定 kf 的全阶定理。

若对复 eta 的全平面估计不能立即成立，写出真实已证域和全尾，说明它是否够用。只列标准球长函数或定义一个未知“全和范数”不是已完成的新估计。

### 4.2 两相位与焦点端部：本轮核心研究

对同一场写出完整 W 和系数共轭全纯化 W^sharp，保留原散射系数。计算 MATH_NOTE 的双相指数关系，证明能用于共同零集的界，而非仅给任意输入的正问题有界性。

具体检查复径向变量 xi=1、xi=-1、分支切口、可能的无穷端及 ramification。区别：真实焦线、坐标轴退化、选定单值化切口、实际场不可去集。每个比较函数必须在全部新增边界端有已证明的值/符号/界；不能照抄球的 t→0 赋零操作。

不要仅把 t 改名 xi 或 xi-1 后调用 C138 的曲线定理。若采用最大模/包络方法，重新证明紧化、边界控制、上半连续性与所用复基域条件。若实际端部不允许同一方法，允许采用保留精确场相关性的另一证明，不强制一般 Cauchy 传递或稳定逆。

### 4.3 任意原竞争者的真实比较

若 P1 已付清，核实三维连通开集去掉固定闭直线段仍路径连通；由同远场在 G_D\Sigma 比较 U_D 和 U_tilde_E。不要要求 Sigma⊂D；边界与焦线相交处仅用远离该集合的稠密正规点再取极限。

从实际 q_D 非开片恒零及旋转切向得到局部正规子午弧，并复化为 P2 所需的实际 germ。只用局部切向即可，不强制先证明整个竞争者有径向图。条件闭合证明见 MATH_NOTE；它本身较短，不应代替首个真正新的全场或端部估计。

若只能证明焦线包含于竞争者等额外条件，准确降低范围；不得仍称任意 CB。若 P2 仅得到常数 xi，再按完整场延拓与 C048 的真实共焦排除证明该常数为 xi0。

## 5. 成果分级与去留标准

主成功：T_pro 的完整原对排除得到实际独立原生 correct，全部承重前件可读，范围准确。
实质中间成果：新的全模态继续域与完整尾估计，或可用于原壁的焦点端部/两相位定量限制；明确其尚未闭合的下一箭头，不算已经扩大唯一性覆盖。
仅表示、分离变量、标准 ODE、去线段连通和条件闭合均是参考/入口；不单独作为本轮主成果。

约90分钟用关键公式回答：新证据是什么、它限制了哪个实际对象、还欠哪个具体全尾或端部估计。没有定理不是默认停机点；在本轮时间内继续实算该难点或改实施办法。禁止为了填满时间重做 C048、再证球唯一性、优化 C137 局部常数或转成大规模辅助入射反测试。

发现合法反向证据要保存，不压下；但不授权原题反例参数搜索或用近零远场冒充精确反例。未证不能写成已否定。

## 6. 执行、审查与 Archon Horizon

初始 RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和一个独立原生验证者为核心，最多3个同时活动模型角色，包含协调器、helper、verifier 与 Horizon；最多一个原生审查在途。不要复建 Pharos 大编排。

成熟对象先冻结完整陈述、证明、依赖和来源；新验证者必须实际收到所用 C139/C048 原文和新推导，重点独立检查全 n 估计、复域、端部、实际数据入口与任意竞争者范围。不以作者报告/旧 correct 代替。拒绝、修复、未返和最终正确版本分别保存。

本机 Archon Horizon 可在完整新承重非形式证明与语义冻结后、现有权限及剩余时间允许时调用；先检查本机帮助和当前安装，不升级重装、不绕过本机工具限制。只形式化 ODE 或最后条件推论不等于证明 T_pro；记录 Lean 构建、公理依赖及未形式化分析。不要为调用 Horizon 而提前牺牲关键研究窗口。

## 7. 时限和交付

一次新 C140，上限4小时。首次本机处理授权（含准备、阅读、上传）之前登记唯一 T0 和 T_stop=T0+14400秒；同轮已活动继承时钟，已结束不重启，有后继不覆盖。更早真实账户硬限额或用户停止优先，不购额、不自动切按量后端、不以耗尽周额度为目标。

前20分钟核对输入/旧范围；20—90分钟实际处理全模态延拓；90—180分钟集中新的两相位或端部难点；约180分钟优先冻结最强成熟对象，及时原生审查；240分钟停止全部本轮模型活动与修订。时间点是安排不是要求第一阶段必须成功才能继续；若直接出现完整反证可提前送审。

保持一份连贯数学主稿和必要配套：STATEMENT.md、PROOF.md、DEPENDENCIES.md、DOMAIN_AND_ENDS.md、RESULT.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、真实审核/计算/形式化记录。每次实质成果及终场增量上传私有 GitHub author/* 新分支，完整对象索引、哈希、远端逐路径回读齐全；回复给固定仓库链接，不只给本机路径。复用旧固定对象，不反复复制长证明包。

保护 main、C064、原分叉、canonical/control、PR91、C138/C139 冻结证据。旧 Goal 只读确认 paused，旧外层定时任务暂停或不存在均不恢复。停止/保存/上传独立处理，旧任务已删除不能使归档中断。截止后仅非模型工具处理已有字节，不补开模型写总结。结束不自动启动 C141；用户贴回结果后由网页协调者继续评估和准备任务。
````

## proof

Set f=sqrt(a_parallel^2-a_perp^2), q=kf and x0=a_parallel/f.
Sections 1–4 establish the actual coefficient-one axial field, its complete
all-mode analytic continuation off the physical focal segment, and its
correlated complex phase bounds. Section 5 pays all finite segment ends,
all radial-infinity ends and local ramification, then proves the real
positive common-germ classification; its final constant classification uses
only the accurately bound C048 confocal assertion. Section 6 compares the
actual competitor on its connected own exterior with the segment removed,
constructs the requisite germs on a dense set of its actual wall, and closes
the entire boundary and material argument. Hence equal complete complex far
fields imply D=E for every parameter and competitor in the exact statement.
This is the complete author proof proposed for independent review; acceptance
is not inferred before the coordinator's actual review returns.

<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/PROOF.md -->

## Exact archived source: sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md

Bytes: 9573; SHA256: 84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md -->
# C140 exact dependency boundary

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
No claim is imported from an old verdict label alone. All local supplied
bindings are remeasured in SOURCE_CHECK.json. No fresh remote authentication
is claimed by this native author, and no repository branch is changed.

## Carrying local sources: exact statements used

### D1. Fixed-domain outgoing variational foundation

Source: data/c140.refs/C048_P.md, Appendix F, “Actual analytic dependence for a
fixed smooth obstacle.” Its parameter-dependence clauses are unused.

Complete used statement: for a fixed bounded smooth sound-soft obstacle with
connected exterior, a sphere of radius R enclosing its closure, and real k>0,
the exact outgoing spherical operator has multipliers
T_k,l=k h_l'(kR)/h_l(kR). It is bounded H^(1/2)->H^(-1/2).
On the H1 space with zero inner trace, the form
integral(grad u.grad conjugate(v)-k^2u conjugate(v))
minus the outer pairing <T_k gamma u,gamma v> is a bounded invertible map to
the dual. The exterior Dirichlet problem therefore has its unique actual
outgoing solution; smooth data give smooth one-sided traces. Outgoing fields
are O(1/r), and zero complete complex far field implies zero in the connected
exterior. These assertions include every real k>0, without excluding interior
Dirichlet resonances.

The supplied proof provides the explicit spherical outgoing polynomials,
nonzero denominators from their Wronskian, a coercive reference form, compact
perturbation, Fredholm index zero and the positive imaginary outgoing-flux
kernel argument. Its unused forward reference to an amplitude identity is
not relied on. C140 defines C_a and beta in the precise fixed H1 norm in
PROOF §3, and proves a concrete lift estimate and exact Green pairing.
Thus no unknown target full-sum norm is a premise.

### D2. Angular compact spectral construction

Same source, C048_P.md §2. Complete used statement: on the unit sphere the
form integral(|grad Y|^2+q^2 eta^2|Y|^2), domain H1, gives a nonnegative
selfadjoint operator with compact inverse after adding 1 and a complete real
orthonormal spectral basis; its rotation-invariant subspace is invariant.
Restricting to that subspace gives the Legendre baseline l(l+1).
For a potential between 0 and q^2, min-max gives
n(n+1)<=lambda_n<=n(n+1)+q^2. The compactness proof is the complete
spherical-harmonic tail estimate in the supplied text.
C140 supplies all new degree tails, simplicity, parity and entire continuation.

### D3. Exact original-plane confocal exclusion

Sources: data/c140.refs/C048_S.md statement (A), C048_P.md §§1–4 and Appendix F,
and exact C048_req1.json / C048_resp1_body.json.

Complete statement in its used specialization: fix k>0, an axis d and focal
distance f>0. For the same coefficient-one axial plane exp(ik y.d), and
E_t={|y_perp|^2/[f^2(t^2-1)]+(y.d)^2/[f^2t^2]<1}, any 1<a<b have the property
that the actual outgoing sound-soft total field of E_a cannot vanish on the
whole surface partial E_b. Its full surface L2 residual is strictly positive.
The original stronger (A) permits an arbitrary fixed common outside obstacle
C disjoint from closure(E_b), with both exteriors connected; C140 uses C empty.

Its proof uses two whole confocal zero walls to eliminate every angular
coefficient with eigenvalue above q^2 b^2, then extends the resulting finite
sum and contradicts the prescribed plane at infinity. C140 invokes this only
after proving xi constant on the actual common curve and hence obtaining
the second entire confocal zero wall. It does not use that old elimination
to truncate the single-spheroid actual field.

Measured exact request binding: C048_req1.statement is character-for-character
C048_S.md, and C048_req1.proof is C048_P.md. Actual response 1 says correct,
with empty critical_errors and gaps, for precisely (A)–(C); it is supplied
in full. Response 2 and req2c concern additional shield results, unused here.
The recorded DLMF E9/E10 pointer correction and stale unused amplitude pointer
remain preserved in the original C048_ACCEPT.md and are not silently edited.

Fixed remote binding for C048 files:
repository ddd99-debug/single-far-field-root,
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/.
Local filename C048_P.md maps to P.md, etc.
P.md SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd;
S.md SHA-256 c30c32f81f82dc850809c96a80db51555ad438abad0a74b610b1a39f154a3519.
SOURCE_CHECK.json expands every exact path, byte count, SHA-256 and Git blob.
paper_id/arXiv_id: not applicable to these local artifacts.

### D4. Local analytic-set and physical-wall arguments

Source: data/c140.refs/C139_PROOF.md §§2.2–2.5 and §§3–6, with
C139_DEPENDENCIES.md and the actual bound response supplied.

Complete local analytic-set statement used: the proper zero set of finitely
many holomorphic functions on a complex surface has a relatively closed pure
one-dimensional part, locally represented by finitely many parametrized
nonconstant analytic branches. A connected component of that part is closed
and analytic in the surface. Local singular branches are handled by a finite
power substitution; this imposes neither a finite global sheet count nor a
proper coordinate projection. The supplied proof constructs the root
polynomial by contour integrals, removes repeated factors, uses finite local
monodromy, and removes bounded singularities of the resulting roots.

The precise subharmonic facts used are also reconstructed there:
a finite upper-semicontinuous locally bounded-above function satisfying disk
harmonic comparison is subharmonic; a bounded-above subharmonic function on
the entire plane is constant. C140 proves its own compact-end comparison,
global radius bound and floor envelope. It does not import the sphere's
zero-at-the-center boundary treatment.

Complete physical-wall facts used: smooth sound-soft exterior fields have
smooth exterior traces; zero Cauchy data on an open wall patch permit
distributional zero extension, elliptic regularity and analytic continuation,
so the actual normal derivative cannot vanish on any nonempty open patch.
At an off-axis point with nonzero normal derivative, a locally tangent
rotational field gives a transverse smooth meridian arc; the nonzero real
phase gradient and the analytic implicit function theorem make it analytic,
and complexification gives a common-zero germ. C140 restates these arguments
with its proved focal-complement continuation and its prolate Jacobian.

C139's sphere response, its positive sphere-radius law and its final B_all
are not premises for any new spheroidal estimate.

Fixed binding:
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/.
C139_PROOF.md maps to PROOF.md;
SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
The complete declared source bindings, not a transcript, define the bytes.
paper_id/arXiv_id: not applicable.

## New derivations and foundational facts

PROOF §§1–4 prove the spheroidal all-degree estimates, outgoing construction,
monodromy and physical continuation from the displayed equations.
The spherical j_l/h_l finite and power-series formulas are rederived there;
they are consistent with the supplied C139 formulas but require no missing
C059 or C138 file. No external research-paper theorem is imported.

Foundational facts used with their assumptions: compact selfadjoint spectral
theory and min-max for the closed forms above; bounded positive resolvent
bounds; the holomorphic identity and maximum principles; termwise derivatives
of normally convergent holomorphic sums; Cauchy estimates; ODE uniqueness and
Gronwall on compact nonsingular paths; the residue theorem and reduction of
order; real analytic implicit functions; local elliptic regularity for the
constant-coefficient Helmholtz equation; and the elementary smooth-surface
inverse function theorem. The Helmholtz analyticity can be seen by the
harmonic lift exp(ks)u(x). All are applied on the domains stated in PROOF.

## Unaccepted suggestions and unused bridge

The input TASK, MATH_NOTE and SOURCES, and the three new coordinator notes,
were read as unaccepted proposals. The manuscript independently proves its
claims. The coordinator's weaker P1 coefficient estimate is not a needed
premise. The compact-end suggestion agrees with the independently developed
floor argument and is checked in full in §5. The Wronskian denominator
proposal is not needed: §3.2 controls the normalized amplitude at infinity
by a compact-circle ODE estimate and the maximum principle. No quantitative
endpoint lower bound or a second-factorial denominator claim is assumed.

Native memory initialization and theorem retrieval were actually refused.
They were not retried or bypassed; the exact refusals are in TOOL_AND_RUN_RECORD.
No new verifier or Horizon request was dispatched by the author.

## First open arrow and scope

No unproved mathematical arrow is identified in the completed author
candidate after its self-audit. The open validation arrow is:
this exact frozen T_pro packet and all carrying source bytes ->
coordinator-dispatched independent native review.
This is not an accepted theorem until that review actually returns and is
adjudicated. No formalization or broader two-nonprolate uniqueness is claimed.


<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md -->

## Exact archived source: sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md

Bytes: 3427; SHA256: c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md -->
# C140 domains, phases, and all ends

This is a map of the proof's domains, not a substitute for PROOF.md.

| Object | Domain | Evidence and boundary treatment |
|---|---|---|
| S_n | Entire complex eta plane | High-degree leakage and normally convergent Legendre sum, §1 |
| Outgoing amplitude xi exp(-iqxi)R_n^+ | |xi|>sqrt(8), including infinity | Convergent Hankel-polynomial transform, §2.1 |
| R_n^+, r_n | Omega=C\[-1,1] | Combined endpoint monodromy cancellation, §2.2 |
| Complete W and W^sharp | Omega x C | Explicit factorial tails (4.3), both coefficient reflections on the same domain |
| U_tilde_E | R^3\Sigma | Analytic focal-distance composition, including the exterior axis, §4.1 |
| Actual competitor equality | G_D\Sigma | Segment-removal connectivity and actual Rellich/continuation, §6 |
| Common-curve compact closure over bounded eta disk | Subset of C^2 | Local radial bound (4.7); added radial values lie in [-1,1] |

The two logarithmic endpoint monodromies are not separately zero.
Reduction of order has residues 1/[2S_n(1)^2] and -1/[2S_n(-1)^2].
Parity cancels the combined period. Each nontrivial outgoing mode is
independent of the real regular solution (its nonzero real-axis flux proves
this), so individual endpoint logarithms need not disappear. No conclusion
about a minimum singular set of the summed actual field is drawn.

The interior points of the chosen cut are finite added boundary ends of the
complex radial domain. They are not additional physical singularities by
definition. Full-sum convergence or a field trace on the cut is not assumed.
Only the coordinate bound |xi|<=1 is used at these ends.

At common zeros the exact same coefficients give

    exp(±iqxi(eta-1))=A_out, A_out^sharp respectively,

and hence the all-degree bound

    |xi|exp(|Im(qxi(eta-1))|)
        <=C_A exp(b_A(1+2|eta|))     for |xi|>=r.

For |xi|<r the phase itself is bounded directly. Thus radial infinity is
excluded over each bounded eta disk, before any compact maximum argument.
The subsequent tanh comparison yields a global radial bound, even as eta
tends to infinity.

For the tanh comparison over |eta-1|<=R, the finite segment cost is

    |F_R|<=pi q/(4L(R+2))<=1/R.

It is retained, not replaced by zero. At eta=1 the quotient is explicitly
removable with value pi q xi/[8L(R+2)]. Its possible ramification is irrelevant
because the strict squared-coordinate-norm term treats every nonconstant
local parametrization, including vertical branches.

For the fiber comparison, u=log max(1,sup|xi|) is nonnegative. A harmonic
majorant with nonnegative boundary values is nonnegative inside, and therefore
each finite segment end satisfies |xi exp(-H)|<=1. Empty fibers have u=0.
Maximizing sequences with u>0 attain their maximum strictly outside the
segment. These are the exact points where the floor is needed.

No field value, field removability, analytic closure of the curve at the
segment, proper projection, finite global branching or radial graph is used.
The real condition b>1 makes the constant envelope positive, allowing an
attained maximum and constant-xi propagation. C048 is used only after that.

Remaining scope: the actual input is the axial prolate coefficient-one plane.
Nonaxial incidence, triaxial ellipsoids and arbitrary pairs of nonprolate CB
obstacles are not covered. All reference semiaxes and all frequencies k>0
within the declared scope are retained.


<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md -->

## Exact archived source: sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json

Bytes: 2242; SHA256: 99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json -->
{"verification_report":{"summary":"The submitted proof is correct for the exact T_pro statement. Sequential verification of Sections 1–7 and the final theorem found no critical mathematical errors or proof gaps. The supplied C048 S/P, including Appendix F, and C139 PROOF/DEPENDENCIES were actually read; their carrying arguments were checked independently of historical verdicts. All 17 indexed source files match the declared byte counts and SHA-256 hashes, and C048's request matches its supplied statement and proof.\n\nSections 1–4 establish the all-degree angular estimates, factorial plane coefficients, convergent outgoing Hankel construction, paired endpoint monodromy cancellation, noncircular fixed-domain derivative bound, and scaled propagation. These justify the explicit full-sum tails, mixed derivatives, analytic continuation off the focal segment, and radiation of the actual coefficient-one field. The coefficient-reflected amplitude has the stated opposite phase, yielding (4.6) and (4.7).\n\nSection 5 correctly handles radial infinity, every added segment end with its nonzero coordinate value, empty fibers, ramification and all local branches. The floored envelope is upper semicontinuous and subharmonic; its positive constant and an attained maximum force constant xi. Only after obtaining the second whole confocal zero wall is the independently checked C048(A) exclusion applied to obtain xi=x0.\n\nSection 6 compares fields on the connected own exterior minus the segment without focal containment. Nonzero-Neumann off-axis wall points are dense and yield the required analytic meridian germs. Continuity, the surface inclusion argument and the complementary-component argument establish the whole boundary and material equality D=E.\n\nSupplementary formula checks agree with the prolate eigenvalue convention and outgoing Hankel normalization. [NIST DLMF 30.13](https://dlmf.nist.gov/30.13), [NIST DLMF 10.49](https://dlmf.nist.gov/10.49). The verdict covers every stated k, semiaxis and admissible competitor for the same axial plane; it makes no assertion about arbitrary pairs of nonprolate obstacles, novelty or Lean formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json -->

## Exact archived source: sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json

Bytes: 1255; SHA256: 064760f28160c969ce32f006bc91a986ffb9035a61280af4fd023aba3ef9e4b3.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json -->
{
  "at": "2026-10-15T11:41:33.671776+00:00",
  "request_bytes": 68605,
  "request_sha256": "37014792389d9efb06ff237f5e9ee3ed588249e4ecb3a189dc98e941be57e9cd",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2443,
      "sha256": "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7"
    },
    {
      "file": "PROOF.md",
      "bytes": 43322,
      "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0"
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 9573,
      "sha256": "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4"
    },
    {
      "file": "DOMAIN_AND_ENDS.md",
      "bytes": 3427,
      "sha256": "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f"
    }
  ],
  "full_originals_supplied_locally": true,
  "dependency_provision_sha256": "a54720259623db43c9010be3537c81c727946f26439b465f42f4806e76ea2fdb",
  "attempt": 1,
  "automatic_retry": false,
  "requested_model": "gpt-6-astra",
  "requested_effort": "ultra",
  "backend_identity_beyond_metadata": "UNKNOWN",
  "timeout_seconds": 3600,
  "max_native_inflight": 1,
  "max_active_model_roles": 3,
  "new_context": true,
  "not_blind_discovery": true
}

<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json -->

## Exact archived source: sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json

Bytes: 467; SHA256: 8635a170c7f41deea7e6f44d3ed724775af86ae92bb0347e76ffb21311bc8076.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json -->
{
  "at": "2026-10-15T11:49:54.079138+00:00",
  "native_run_id": "20261015T114133Z_bedc304362fe",
  "native_verification_bytes": 2284,
  "native_verification_sha256": "b986fb8e11d22abd1a40329ea7ece1875c6c3145176a2256107afbc10e8bad5b",
  "api_response_sha256": "99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06",
  "semantic_match": true,
  "verdict": "correct",
  "scope": "Only the bound immutable packet; no global CB or Lean promotion"
}

<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json -->

## Exact archived source: sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json

Bytes: 1159; SHA256: ca1f5fecd3810ca46ae6ebef1bbece3915ea35da4199311df0a19a9d39507d1a.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json -->
{
  "at": "2026-10-15T11:49:42.702714+00:00",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2443,
      "sha256": "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7",
      "current_sha256": "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7",
      "unchanged": true
    },
    {
      "file": "PROOF.md",
      "bytes": 43322,
      "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0",
      "current_sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 9573,
      "sha256": "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4",
      "current_sha256": "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4",
      "unchanged": true
    },
    {
      "file": "DOMAIN_AND_ENDS.md",
      "bytes": 3427,
      "sha256": "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f",
      "current_sha256": "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f",
      "unchanged": true
    }
  ]
}

<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json -->

## Exact archived source: sources/consumer_original/sources/C142/STATEMENT.md

Bytes: 10966; SHA256: bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/STATEMENT.md -->
# C142 — exact T_ell statement and hypotheses

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Complete author candidate, independently
unaccepted. The ten-hour upgrade and current user instructions supersede
historical scheduling text in the original input; the mathematical target
and every hypothesis remain unchanged.

In the stipulated sound-soft scattering problem, fix any real k>0, real
unit direction d, center c in R3, real orthonormal principal axes e1,e2,e3,
and positive semiaxes a1>=a2>=a3>0. Let

    E={x: sum_i [((x-c).e_i)^2/a_i^2] <1}.

For the SAME coefficient-one incident plane p(x)=exp(ik d.x), equality
F_D(.;d,k)=F_E(.;d,k) of the COMPLETE COMPLEX far fields implies D=E.
D is any nonempty bounded path-connected open material whose complete
boundary is compact, embedded, one-sided C-infinity and connected, and
whose own exterior R3closure(D) is connected. No relative position,
nesting, focal-disk inclusion, competitor symmetry, analyticity, convexity,
star shape, smallness, handle restriction, spectral simplicity, low-frequency
condition or incidence-direction exception is added. All multiplicities
and every real k>0, including interior resonances, are retained.

The reference includes strict triaxial, oblate, prolate and spherical cases.
Sphere and prolate are the accurate prior C139/C141 scopes; only strict
triaxial and oblate are new reference coverage in this candidate. This
does not assert uniqueness for two arbitrary nonellipsoidal CB obstacles.

The complete original input follows without shortening. Its operational
history is preserved as text, not executed as a replacement schedule.

````text
# C142：任意椭球参考的单入射可识别性——双角算子与焦盘可达壁

状态 PREPARED；网页发布不启动本机。用户将固定启动语交给本地 Rethlas 后，授权一次新 C142。接续 C141，不恢复旧 Goal、Pharos 或定时任务。

## 1. 唯一目标与准确范围

终极目标仍是一般 CB 唯一性。本轮去掉参考椭球的旋转对称限制，不要求竞争者对称，不从局部扰动或更多模态反测试重新开始。

固定任意 k>0、实单位入射 d、中心 c、正交主轴 e1,e2,e3 与半轴 a1>=a2>=a3>0。令

    E={x: sum_i ((x-c)·ei)^2/ai^2 <1}。

唯一主目标：对任意题定合法光滑 CB 障碍 D，

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E。                 (T_ell)

原 p=exp(ik d·x) 的系数始终为一，只使用该固定 k,d 的完整复远场。D 非空有界、材料路径连通，完整边界紧致、嵌入、单侧 C∞ 且连通，自身外域连通；不加位置、嵌套、焦盘包含、解析、凸、星形、近参考、无柄或谱简单假设。

球和长旋转椭球分支分别由 C139/C141 准确继承。本轮真正新增范围是三轴不等和扁旋转椭球，不能将旧分支重复计数。若证明只覆盖严格三轴、某个方向或额外条件，必须缩小结论而非保留 T_ell 的标签。即使整个 T_ell 完成，也不是两件任意非椭球障碍的一般 CB。

## 2. 固定前件与新草图身份

仓库 ddd99-debug/single-far-field-root。
C141 正文 ref=83e882173d92252065ae4c7838258b69c2acd679；接受 ref=d2f0f7250193daf5cd2cf505333c12b1b336ed20；终场回执 ref=92baae644a7c72590ea19fb4c95fa12a9595a82b。准确路径见 SOURCES.md。

先读 C141 的完整 PROOF、DEPENDENCIES、实际响应及 ACCEPTANCE，复用其完整角谱泄漏方法、原实际出射逆、曲线刚性与两族复直线的准确范围。C140 的抽象切口曲线引理也须给新验证者全文。C136 的任意方向共焦排除可选使用，但不要只读标签。

MATH_NOTE.md 的双角算子、径向算子铅笔、Green 表示在无穷处的解析控制和可达壁闭合，是本次网页侧新增待核推导，不是 RETHLAS_VERIFIED。先核实，发现错误则保留最小失败式并修正；目标公式不是公理。旧稿末尾复制的任务文字只作历史绑定，不执行其调度。

## 3. 四个承重对象，按此顺序实际推进

### A. 真实三轴方程与联合角谱

使用 MATH_NOTE 的归一化：f=sqrt(a1²-a3²)、alpha=(a1²-a2²)/f²、q=kf、z0=a1/f。
对非球形可取0<=alpha<=1；alpha=1是C141已解决的长旋转分支，本轮重点0<=alpha<1。

核对两个角算子 A、B 的完整坐标恒等式、[A,B]=0及0<=B<=A，建立整个 L²(S²) 的实联合本征基。所有重数必须保留；不能把无轴对称问题重新拆成守恒 m 扇区。

利用 A 减去常数后是 -Delta_S² 加有界二次势，其球谐次数带宽仍为2，建立按总次数的完整谱簇估计、全复角Q上的增长和同一个原壁平面波系数的阶乘衰减。不能用固定少数联合本征函数代替整个空间。

### B. 完整实际场的焦盘外延拓与足够增长

联合径向方程见札记。先在实 z>1 建立出射 Jost 解、非零通量和原壁归一化，再用固定真实椭球外域逆控制归一化初值。

本次优先尝试一个不同于C141加权Hankel级数的方案：对每个已识别的实际单模外域场，用完整 Green 单层/双层表示，在一个合适的实角方向上证明 z exp(-iqz)r_j(z) 在共同复无穷邻域全纯。该共同邻域只依赖固定几何，不依赖模态；相关常数必须由真实边界范数支付，不把未知全场继续范数定义为常数。

随后由径向ODE沿切口补域继续、缩放状态和实际角系数证明全求和及全部固定阶导数尾。目标是同一完整场在 Omega×Q 的全纯延拓，Omega=C\[-1,1]，以及能支持两族直线的线性指数角增长。允许比全Q估计更弱但足够的线别估计，不把强充分版本变成必须解决的第二原题。

### C. 同一个实际场的两相位与共焦零壁

保留两个非零的有界相位修正 sqrt(z²-alpha)-z、sqrt(z²-1)-z。先定义整个 W^sharp，再和 W 限制到同一复直线；禁止先限制后错误共轭换线。

实际支付 C140/C141 切口曲线引理的所有假设。用真实二维原壁的复化及两族直线证明正规可达壁片上 z 恒定，恢复整张共焦零壁，然后用已经证明的任意方向共焦排除或札记的完整径向能量重建，将常数固定为z0。

整层实际场的对应关系不可用单模、形式级数或共识代替。不能在第二张整壁尚未证明前先截断高模。

### D. 焦盘不能直接删除：只比较无穷远可达分量

实焦集是平面内的闭椭圆盘，不是直线段。一般连通开集去一个盘可能断开；禁止沿用C141的去线段连通结论。

只在 O_infty=unbounded component of G_D\Sigma 上由同远场比较实际场。定义可达壁点集合A_acc为其自身外侧局部流体领圈属于O_infty的点，均在Sigma外。

札记给出一个完整候选拓扑闭合：A_acc非空；在partial D\Sigma相对开且相对闭；若已由新实际场刚性证明 A_acc⊂partial E，而partial E与Sigma保持正距离，则A_acc在整个partial D中闭。使用原CB的边界连通性，得到A_acc=partial D，再闭合整个材料。

必须独立检查非空性、外侧领圈、相对闭性与稠密正规点；不能把隐藏流体中的场相等作为前提。这里边界连通性有真实作用，不是任意添加的限制。

## 4. 成功标准与允许的中间结论

主成功是 T_ell 的完整非形式证明，经新原生独立正确返回绑定并归档。旧 C141 不自动给这个标签。

有价值的中间成果包括：真正新的联合谱及完整场继续域；保留焦盘端和全部源的增长控制；或可作用于实际原壁的独立刚性约束。精确注明尚欠哪个箭头，不称已扩大唯一性范围。

只定义A/B、写分离方程、证明去盘会断开、复述条件性闭合、证明参考邻域开放性，均不单独构成本轮主目标完成。也不要求一开始已有完整机制；本轮按札记深入推导、修补具体缺口，不因90分钟无定理默认结束。

若完整非球形公式迫使增加假设，要公开降范围；合法反向证据如实保留，不授权大规模原题反例搜索。不要因为全CB是终极目标而把任意椭球参考与任意两件CB混同。

## 5. 执行、独立审查与Horizon

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和原生独立验证为核心，最多3个实际同时活动模型角色，包含协调器、helper、verifier和Horizon；最多一个原生验证请求在途。没有授权复建Pharos大编排或切换收费后端。

新验证者必须实际收到完整陈述、证明、所有承重前件及来源绑定。重点独立重建：真实三轴坐标算子、A/B交换与联合基、全次数及重数估计、单模真实解到Green无穷解析的非循环性、全场继续和monodromy、实际两相位同线限制、可达壁拓扑与所有几何端点。

拒绝、修复、pending与correct按实际冻结版本分别记录。旧事实图不改写；作者原生correct、Lean、人工终审、root最终裁决分开。未回不判数学错误。

本机已有Archon Horizon：完整新承重非形式证明及语义冻结后，在本机现有权限及剩余时间内可以调用。不得升级重装、绕过拒绝，或用sorry/admit/目标等价公理补主分析。仅形式化交换子代数不意味着完整散射定理已形式化。

## 6. 时限、GitHub和停止

一次新C142，最多4小时。首次本机处理授权（准备、阅读和上传也计入）前记录唯一T0，T_stop=T0+14400秒。同轮active继承时钟，已结束不重启，有后继不回滚；先检查冲突，不恢复旧Goal或Pharos。

前20分钟核对前件与新公式；20—90分钟实际推进A/B；约90分钟给关键新公式和首缺口，90—180分钟集中全场/焦盘的困难；成熟稿随时送审，约180分钟优先冻结；240分钟停止全部本轮模型研究、修订和审查。完成可提前结束，不以用满时长、额度或fact_id数量为目标。真实更早硬限制优先，不购额、不自动溢出付费API。

维持一份连贯主稿，输出STATEMENT、PROOF、DEPENDENCIES、DOMAIN_AND_VISIBLE_WALL、RESULT、STATE_DELTA、DEPENDENCY_GRAPH、SCOPE_DELTA和真实审查记录。新增数学及终场增量上传私有GitHub的author/*新分支、continuation_142新activation；旧文件用固定链接复用。完整对象索引、SHA-256和逐路径远端回读必须齐全，回复给仓库固定链接，不只给本机路径。

保护main、C064、原分叉、canonical/control、PR91和旧冻结包。旧Goal仅只读确认paused，旧定时任务不恢复。启动时准备不依赖剩余额度的保存/停机/最小归档；停止、保存与上传各自独立处理，旧任务不存在不得破坏归档。截止后只有非模型工具处理已有字节，不再开模型补总结，不自动C143。

````

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/STATEMENT.md -->

## Exact archived source: sources/consumer_original/sources/C142/PROOF.md

Bytes: 68513; SHA256: f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/PROOF.md -->
# C142 — arbitrary ellipsoid reference, complete author candidate

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Author research, not independent acceptance.
The unchanged target is T_ell in STATEMENT.md. The webpage MATH_NOTE is a
candidate independently checked below, not a premise. PROOF.md is the one
main manuscript; the review snapshot and blueprint.md are byte-identical
delivery copies. No numerical scattering or finite-mode surrogate is used.

## 1. Actual coordinates and the complete differential identity

Work in the given orthonormal principal frame, without rotating the incident
direction relative to the ellipsoid. For a1>a3 put

    f=(a1^2-a3^2)^(1/2), alpha=(a1^2-a2^2)/f^2,
    q=kf, z0=a1/f>1, Omega=C\[-1,1],
    Q={omega in C^3: omega.omega=1},
    D_alpha(z)=diag(z,sqrt(z^2-alpha),sqrt(z^2-1)),
    X(z,omega)=c+f D_alpha(z)omega.

All square roots have quotient by z tending to 1 at infinity. For alpha=0
the middle entry is exactly z. Initially 0<=alpha<1; alpha=1 and the sphere
will be treated in their precise historical scope. Complex dots are bilinear;
norms of complex vectors are Hermitian.

For 0<a<=1 the infinity-normalized root on C\[-sqrt(a),sqrt(a)] exists
by the Joukowski map. On Omega its difference from z has modulus less
than sqrt(a), since sqrt(z^2-a)-z=-a/(z+sqrt(z^2-a)). In particular

    ||D_alpha(z)-zI||<=1.                              (1.1)

For real z>1, X is a real analytic diffeomorphism onto R^3\Sigma, where

    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1}, y=x-c.

Write tau=(0,-alpha,-1) for the coordinate shifts, distinct from the
physical positive semiaxes. Then sum y_i^2/[f^2(z^2+tau_i)] is strictly
decreasing in z>1. At infinity it is zero. At 1 its
limit is infinite if y3!=0, and greater than 1 exactly at the points of
the plane outside the displayed closed disk. There is therefore exactly
one solution of the level equation with right-hand side 1 at some z>1
for every y outside Sigma. The derivative there is negative. The implicit
function theorem and omega_i=y_i/[f sqrt(z^2+tau_i)] give the inverse and
its analyticity. Extending z by 1 on Sigma is continuous: any bounded
sequence has bounded z, and a subsequential limit greater than 1 would
give a level equation at a point in Sigma, which is impossible. The wall
of E is z=z0 and is a positive distance from Sigma.

### Lemma 1.1. Metric identity, including every first-order term

Set u=z^2, s_i=u+tau_i, D=s1 s2 s3, h=sum omega_i^2/s_i, and
L_ij=omega_i partial_j-omega_j partial_i. On real u>1 the exact identity is

    f^2 D h (Delta_x+k^2)
      =4D partial_uu+2D' partial_u+q^2 u^2-u A+B,       (1.2)
    A=-Delta_S2+q^2(1+alpha-alpha omega2^2-omega3^2),
    B=-L_12^2-alpha L_13^2+q^2 alpha omega1^2.           (1.3)

Proof. A tangent vector v at omega satisfies omega.v=0. Direct
differentiation of X gives g_uu=f^2 h/4, g_u,v=0, and
g(v,w)=f^2 sum s_i v_i w_i. On the tangent plane the determinant of
diag(s_i) is omega.cof(diag(s_i))omega=Dh, so the volume density is
f^3 sqrt(D)h/2 relative to du dOmega. Its radial divergence gives exactly
(4D partial_uu+2D' partial_u)/(f^2 Dh).

The inverse angular tensor multiplied by Dh is

    K=sum_{i<j} s_k (omega_i e_j-omega_j e_i)
                         tensor (omega_i e_j-omega_j e_i),
    {i,j,k}={1,2,3}.

To check it, on the tangent plane the cofactor of the restricted matrix S
is (tr(S|T))I_T-S|T. Its quadratic form is
(sum s_i-omega.S omega)|v|^2-v.Sv, which expands into
sum s_k(omega_i v_j-omega_j v_i)^2. This is precisely K. In the
Laplace divergence expression the factor h cancels against the volume
density and sqrt(D) is angularly constant. Since each rotation L_ij is
divergence-free for dOmega, the full angular operator is sum s_k L_ij^2.
In ambient derivatives, explicitly,

    L_ij^2=omega_i^2 partial_jj+omega_j^2 partial_ii
            -2omega_i omega_j partial_ij
            -omega_i partial_i-omega_j partial_j.

Thus no first-order drift has been suppressed. The angular sum equals
u Delta_S2-L_12^2-alpha L_13^2. Finally

    Dh=u^2+u(alpha omega2^2+omega3^2-1-alpha)
                      +alpha omega1^2.

Multiplying k^2 by f^2 Dh and collecting proves (1.2). As an independent
first-order check, the right-hand side with k=0 annihilates each physical
coordinate sqrt(s_i)omega_i: its coefficient is
-D/s_i^(3/2)+D'/sqrt(s_i)-(s_j+s_k)sqrt(s_i)=0.
The identity is first a real-coordinate identity. Holomorphic coefficient
continuation does not authorize division at a complex Jacobian zero. QED.

### Lemma 1.2. Full commutator and quadratic forms

On C-infinity(S^2), [A,B]=0 and 0<=B<=A as quadratic forms.

Proof. Write V=sum tau_i omega_i^2, s=sum tau_i and
T=sum tau_j tau_k omega_i^2. Then A=-Delta+q^2(V-s),
B=sum tau_k L_ij^2+q^2 T. The Casimir Delta commutes with each rotation
and hence its square. For each pair, L_ij T=-tau_k L_ij V, and consequently
L_ij^2 T=-tau_k L_ij^2 V. For every smooth F,

    [L_ij^2,F]=(L_ij^2 F)+2(L_ij F)L_ij.

It follows, retaining both displayed terms, that
[Delta,T]+sum tau_k[L_ij^2,V]=0. Substitution gives [A,B]=0.
The skew symmetry of each real rotation follows by its measure-preserving
flow. Integration by parts therefore gives

    <BY,Y>=||L_12 Y||^2+alpha||L_13 Y||^2
                       +q^2 alpha||omega1 Y||^2>=0,
    <(A-B)Y,Y>=(1-alpha)||L_13 Y||^2+||L_23 Y||^2
           +q^2 integral[1-(1-alpha)omega3^2]|Y|^2>=0. (1.4)

These assertions include alpha=0 directly. No limiting spectrum is used. QED.

## 2. The entire joint spectrum, with multiplicities

Put H=A-q^2 alpha=-Delta+V0, where
V0=q^2[omega1^2+(1-alpha)omega2^2] and 0<=V0<=q^2.
The closed H1 form defines a selfadjoint operator with compact resolvent:
in the complete spherical harmonic decomposition, the H1 unit ball has
L2 tail bounded by 1/[1+L(L+1)] above degree L, and finite heads are
compact. A bounded real potential preserves the form construction and
compact embedding. Elliptic regularity makes its eigenfunctions smooth.

For each eigenvalue of A, Lemma 1.2 maps its finite-dimensional smooth
eigenspace into itself by B. The restriction of B is real symmetric.
Diagonalize it there, simultaneously with antipodal parity, which commutes
with both A and B. This produces a complete real orthonormal joint basis
Y_j, with

    AY_j=lambda_jY_j, BY_j=beta_jY_j,
    0<=beta_j<=lambda_j.                               (2.1)

This argument does not require B to have compact resolvent. Order the
A spectrum with multiplicity, labeling positions n^2+1 through (n+1)^2
by (n,rho), 1<=rho<=2n+1. Min-max on the full sphere gives

    n(n+1)+q^2 alpha<=lambda_(n,rho)
                       <=n(n+1)+q^2(alpha+1).         (2.2)

Overlapping low clusters and every eigenspace multiplicity remain present.
No m-sector, simple spectrum or preferred direction of d has been assumed.

### Lemma 2.1. Compressed full-degree tails and parity

Let Pi_l denote the entire degree-l spherical harmonic projection, d_l=l(l+1),
nu_j=lambda_j-q^2 alpha, and N=max(2,ceil(q^2)+2). For every joint
eigenfunction indexed by (n,rho),

    ||Pi_(<=n-2r)Y_j|| <= (q^2/n)^r/r!,
       n>=N, 1<=r<=floor(n/2),                         (2.3)
    ||Pi_(>=p+2r)Y_j||
       <=(q^2/2)^r/[r!(p+1)...(p+r)]
       <=(q^2/2)^r/(r!)^2,
       p>=max(n,N), r>=0.                              (2.4)

For n>=N, Y_j has parity (-1)^n. These are full-degree block estimates,
not estimates on a fixed azimuthal order.

Proof. Multiplication by a quadratic polynomial on the sphere has only
degree differences 0,+2,-2. For completeness, a harmonic homogeneous
polynomial H_l times omega_i omega_j decomposes into harmonic homogeneous
degrees l+2,l,l-2 by successively subtracting multiples of |omega|^2;
parity excludes the other degrees. Thus V0 has this bandwidth and operator
norm at most q^2, even though it mixes the components within degree l.

For a low cutoff a, the compressed H is at most d_a+q^2. Project
(H-nu_j)Y_j=0 and invert the low compression whenever its gap is positive.
The cross block sees only the part of Y_j of degrees <=a+2, giving
E_a<=q^2 E_(a+2)/(nu_j-d_a-q^2), E_a=||Pi_(<=a)Y_j||.
For a=n-2r the denominator is at least
2r(2n-2r+1)-q^2>=nr. Iterating from E_n<=1 gives (2.3).
For a high cutoff a, its compressed H is at least d_a and similarly
F_a<=q^2 F_(a-2)/(d_a-nu_j). At a=p+2r, r>=1, the denominator is at
least 2r(2p+2r+1)-q^2>=2r(p+r). This proves (2.4), including its empty
product at r=0. The resolvents are bounded inverses of the corresponding
compressed closed forms, not a finite truncation of the eigen-equation.

For n>=N the diagonal operator d_l-nu_j on all l!=n has inverse norm
at most 1/n: below n the gap is >=2n and above n it is >=2n+2-q^2>=n.
Consequently ||Pi_(l!=n)Y_j||<=q^2/n<1. Its degree-n projection is nonzero.
The previously chosen parity eigenvector must therefore have parity (-1)^n.
This uses no simplicity of its A or joint eigenspace. QED.

### Lemma 2.2. Entire angular continuation and joint growth

Every Y_(n,rho) has a single-valued holomorphic extension to Q. With

    M=2(1+||omega||), C_S=6(N+2), a_S=N+2+2q,

one has

    |Y_(n,rho)(omega)|<=C_S(n+1)M^n exp(a_S M).         (2.5)

All fixed derivatives of each angular expansion converge normally on
compact subsets of Q.

Proof. For any real orthonormal spherical harmonic basis H_lm, the
polynomial addition identity continued in its two independent sphere
arguments gives

    sum_m |H_lm(omega)|^2
                  =(2l+1)P_l(||omega||^2)/(4pi).

One can continue first in one variable from the totally real sphere and
then in the other; Q is connected. The elementary generating function
gives P_l(t)=pi^(-1) integral_0^pi(t+sqrt(t^2-1)cos v)^l dv for t>=1.
Thus P_l(t)<=(2t)^l. Since ||omega||>=1, Cauchy-Schwarz within the entire
degree block gives

    |(Pi_lY_j)(omega)|<=||Pi_lY_j|| sqrt(l+1) M^l.      (2.6)

For n>=N the head through n is at most (n+1)M^n. Its remaining degrees
have the single parity n, and (2.4) bounds their sum by

    sqrt(n+1)M^n sum_(r>=1) sqrt(2r+1)
                       (q^2 M^2/2)^r/(r!)^2
       <=sqrt(n+1)M^n exp(2qM).

Here sqrt(2r+1)<=2^r and sum x^r/(r!)^2<=exp(2sqrt(x)); the latter
follows by comparing with the even terms of exp(2sqrt(x)), since
(2r)!/(r!)^2<=4^r. For n<N retain the head through N+1 and use (2.4)
on both tails starting at N,N+1. Their sum is bounded by
3(N+2)M^(N+1)exp(2qM), absorbed by the displayed constants. The same
bounds prove normal convergence on every angular compact. Derivatives
follow by Cauchy estimates on slightly enlarged Q charts. Their real L2
sum is the original Y_j. No angular square-root or longitude branch was
introduced. QED.

### Lemma 2.3. Factorial coefficients for the one actual incident plane

Put v0=D_alpha(z0)d, t0=q|v0|, B0=exp(t0+q^2), and

    a_j=integral_S2 exp(iq v0.omega)Y_j(omega)dOmega.

Then for every n and 1<=rho<=2n+1,

    |a_(n,rho)|<=C_I B0^n/n!,                         (2.7)
    C_I=sqrt(4pi)e^t0[1+e^t0 max(1,t0)]+sqrt(4pi)N!.

Proof. The complete degree-l projection b_l of the same plane has norm
at most sqrt(4pi)e^t0 t0^l/l!. Subtract its Taylor polynomial of degree
l-1, whose degree-l projection is zero, and bound the remainder on the
real sphere to prove this estimate. There is no multiplicity factor:
this is the norm of the entire degree-l projection, not a scalar bound
summed over individual m. For n>=N, (2.3) and parity bound the low-degree
part of a_j, after the common prefactor, by

    sum_(r=0)^floor(n/2) (q^2/n)^r t0^(n-2r)/[r!(n-2r)!]
      =[s^n]exp(t0 s+q^2 s^2/n)
      <=n^(-n)exp((t0+q^2)n)<=B0^n/n!.

For l>n use ||Pi_lY_j||<=1 and
sum_(l>n)t0^l/l!<=e^t0 t0^(n+1)/(n+1)!
<=e^t0 max(1,t0)B0^n/n!. For n<N the L2 norm of the plane gives
|a_j|<=sqrt(4pi), covered by the last term of C_I. All sums converge
absolutely. No incident coefficient is presumed nonzero or divided by. QED.

## 3. Actual radial modes and the fixed physical inverse

Write P(z)=(z^2-alpha)(z^2-1), S(z)=sqrt(z^2-alpha)sqrt(z^2-1).
Thus S^2=P, S is nonzero and single-valued on Omega, and S>0 on z>1.
Changing u=z^2 in (1.2) gives exactly

    P r''+(P'/2)r'+(q^2z^4-lambda_j z^2+beta_j)r=0.   (3.1)

Indeed 4D partial_uu becomes (D/z^2)partial_zz-(D/z^3)partial_z,
and 2D'partial_u contributes (D'/z)partial_z; since D=z^2P,
the combined first derivative is P'/2. All finite singularities lie in
[-1,1]. In particular alpha=0 gives P=z^2(z^2-1), with no singularity
on Omega or the real interval z>1.

### Fixed forward foundation used in this section

The complete used statement from C048_P.md, Appendix F, is: for a fixed
bounded smooth sound-soft obstacle with connected exterior, real k>0 and
an enclosing sphere, the exact outgoing DtN T_k:H^(1/2)->H^(-1/2) is
bounded; on H1 functions with zero whole inner trace, the form

    a_k(u,v)=integral(grad u.grad conjugate(v)-k^2u conjugate(v))
                         -<T_k gamma_R u,gamma_R v>

is an isomorphism onto the dual. It yields the unique outgoing Dirichlet
solution, smooth one-sided traces for smooth data, O(1/r) decay and the
full complex far-field Rellich implication. There is no interior-frequency
exclusion and no assertion of a uniform inverse over changing obstacles.
The complete source proof was read: its Wronskian, coercive reference form,
compact perturbation, positive outgoing flux and continuation establish
this statement independently of all the new continuation estimates.
Source identifier C048, Appendix F, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; exact path and hash in
DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).

### Lemma 3.1. Real outgoing existence, flux and physical single-mode identity

For every j there is a unique outgoing solution normalized by

    R_j^+(z)=e^(iqz)z^(-1)(1+O_j(z^(-1))),
    (R_j^+)'=e^(iqz)(iq/z+O_j(z^(-2)))                (3.2)

on the real positive half-line. Its conserved flux is

    S(z) Im(conjugate(R_j^+)(R_j^+)')=q.              (3.3)

Hence R_j^+(z0)!=0 and r_j=R_j^+/R_j^+(z0) is well defined. The real
field u_j(X(z,omega))=r_j(z)Y_j(omega), z>=z0, is exactly the outgoing
Dirichlet solution for whole-wall datum Y_j on Gamma=partial E.

Proof. On z>1 set v=P^(1/4)R. Direct differentiation, including the
first derivative removal, gives

    v''+(q^2+V_j)v=0,
    V_j=(q^2z^4-lambda_jz^2+beta_j)/P-q^2
                     -P''/(4P)+3(P')^2/(16P^2).      (3.4)

For each fixed j, this real smooth potential is O_j(z^(-2)). The Volterra
equation

    v(z)=e^(iqz)-q^(-1) integral_z^infinity
                       sin(q(t-z))V_j(t)v(t)dt       (3.5)

has a convergent successive-substitution series. Its term of order h is
bounded by [q^(-1) integral_z^infinity |V_j|]^h/h! on every sufficiently
far real half-line. Thus v=e^(iqz)+O_j(1/z); differentiating the integral
gives v'=iqe^(iqz)+O_j(1/z). The integral equation differentiated twice
gives (3.4); its derivative sign is consistent with (D^2+q^2) of the
integral kernel being V_jv. Real ODE continuation reaches every z>1.
As P^(1/4)=z(1+O(z^(-2))), this gives (3.2). Uniqueness with the two
outgoing asymptotics follows from the same Volterra equation, or the
constant Wronskian and its zero asymptotic. Equation (3.1), in the form
(S R')'+(q^2z^4-lambda_jz^2+beta_j)R/S=0, makes the flux constant.
Its limit from (3.2) is q, proving (3.3) and nonvanishing.

The coordinate identity and smooth Y_j show that u_j solves Helmholtz
and has datum Y_j. If rphys=|x-c| and theta=(x-c)/rphys, direct expansion
of the inverse coordinate equation, uniformly for theta in S2, gives
z=rphys/f+O(rphys^(-1)), omega=theta+O(rphys^(-2)),
partial_rphys z=1/f+O(rphys^(-2)), partial_rphys omega=O(rphys^(-3)).
Using (3.2) and the fixed smooth Y_j gives the Sommerfeld condition and
O(1/rphys) decay. Fixed exterior Dirichlet uniqueness identifies the
solution. This is only fixed-j existence; no joint estimate was inferred
from the O_j constants. QED.

### Lemma 3.2. Independent source bounds and normalized radial initial trace

Use the full fixed smooth-obstacle foundation stated above Lemma 3.1.

Choose delta=1/2, z1=z0+delta and Rphys=f(z1+1). On the fixed shell
X_R=B_Rphys(c)\closure(E), let C_a>=1 bound the form on H1 x H1 and
beta>0 be its inf-sup constant on the zero-inner-trace subspace. These
constants exist independently of any analytic continuation by that theorem.
Set sigma_j=sqrt(1+lambda_j), and

    C_E^2=f^3 z1^2 S(z1) delta/[3(z0^2-1)]
                          +f S(z1)/delta
                          +f z1^2 delta/[3S(z0)],
    C_*=C_a(1+C_a/beta) C_E^2/f.

Then

    S(z0)|r_j'(z0)|<=C_* sigma_j^2,                   (3.6)
    ||t_j||H^(-1/2)(Gamma)+||Y_j||H^(1/2)(Gamma)
                         <=C_src sigma_j,             (3.7)
    t_j=partial_nu u_j,

where nu points from E into its exterior, and C_src depends only on the
fixed physical shell and k. In the trace norm, Y_j denotes its pullback to
Gamma by X(z0,omega).

Proof. The metric calculation also gives the exact real volume and energy

    dx=f^3 z^2 S(z)h dz dOmega,
    integral|grad G|^2 dx
      =f integral [S|G_z|^2
              +S^(-1)sum_(i<j)(z^2+tau_k)|L_ij G|^2] dz dOmega. (3.8)

Let chi(z)=1-(z-z0)/delta on [z0,z1], zero above z1, and G_j=chi Y_j.
Since h<=1/(z0^2-1) in this collar, z^2+tau_k<=z1^2,
sum||L_ijY_j||^2=||grad_S2Y_j||^2<=lambda_j, and ||Y_j||2=1,
(3.8) proves ||G_j||H1<=C_E sigma_j. The piecewise linear lift is H1
and vanishes near the outer sphere. Writing u_j=G_j+w_j in the fixed
variational problem gives ||u_j||H1<=(1+C_a/beta)C_E sigma_j.

The exact area and normal scale satisfy dS/h_z=f S(z0)dOmega. Green
pairing against G_j, with the inner normal of X_R equal to -nu, gives

    a_k(u_j,G_j)=-f S(z0)r_j'(z0).

The form bound proves (3.6). For arbitrary psi in H^(1/2)(Gamma), choose
a fixed bounded trace extension E_Gamma psi in H1(X_R) with inner trace
psi and outer trace zero. Fixed smooth charts, half-space trace extension
and a partition of unity give its norm bound C_ext||psi||H^(1/2).
The weak normal identity
<t_j,psi>=-a_k(u_j,E_Gamma psi) gives
||t_j||H^(-1/2)<=C_a C_ext(1+C_a/beta)C_E sigma_j.
The trace of G_j bounds ||Y_j||H^(1/2) by C_trace C_E sigma_j.
Their sum supplies the explicit permissible C_src. Thus both physical
layer sources, not just a Dirichlet datum, have independently paid norms.
QED.

## 4. Both actual Green layers on one common complex infinity disk

The following derivation independently checks MATH_NOTE (14)-(15) and the
new COORDINATOR_GREEN_KERNEL_001.md, including its signs and explicit disk.
Neither note is an accepted premise.

### Lemma 4.1. Exact two-layer identity

With Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), nu directed out of E, and the
actual traces of Lemma 3.2,

    u_j(x)=integral_Gamma Y_j(y) partial_nu_y Phi_k(x-y)dS_y
                                      -<t_j,Phi_k(x-.)>_Γ. (4.1)

The pairing here is the complex-bilinear distribution/test pairing. The
norm estimates in section 3 use conventional sesquilinear duality; passing
to the bilinear test convention here leaves their norm bounds unchanged
and makes holomorphy in the kernel parameter explicit.

Proof. Apply Green's second identity in B_R\closure(E), punctured at x,
using (Delta+k^2)Phi=-delta_x. Equivalently,
-u_j(x)=integral_boundary(u_j partial_n Phi-Phi partial_n u_j).
The domain normal on Gamma is -nu, giving the signs in (4.1). On the outer
sphere the leading outgoing terms cancel: both fields are O(R^(-1)) and
their radial derivative minus ik times the field is O(R^(-2)), so the
integral is O(R^(-1)) and tends to zero. This proves the formula first
with the smooth traces already available for each j and then also as the
weak Sobolev pairing. Both layers remain present. QED.

### Lemma 4.2. Explicit analytic distance branch and uniform kernel bounds

Let w0=1/[16(1+z0)], v=(y-c)/f, and, for real omega in S2, set

    s(w,omega)=(omega1,sqrt(1-alpha w^2)omega2,
                               sqrt(1-w^2)omega3),
    H(w,omega,y)^2=s.s-2w s.v+w^2 v.v,
    H(0,omega,y)=1, Psi=f(H-1)/w.

The roots in s are their power-series branches at zero. Uniformly for
omega in the real sphere, y in Gamma and |w|<=w0, these functions are
holomorphic in w, including at zero, and

    |H|>=1/sqrt(2), |H+1|>=1,
    Psi(0)=-omega.(y-c), |Psi|<=6a1.                  (4.2)

The exact normalized kernels, with z=1/w, are

    K_S:=z e^(-iqz)Phi_k(X(z,omega)-y)
                   =exp(ikPsi)/(4pi f H),             (4.3)
    K_D:=z e^(-iqz)partial_nu_y Phi_k(X(z,omega)-y)
       =exp(ikPsi)/(4pi f H) [ik-w/(fH)]
                             [-(s-wv).nu_y/H].        (4.4)

They extend holomorphically, as H^(1/2)(Gamma)-valued functions, to a
neighborhood of the closed disk |w|<=w0. Their norms there are bounded
uniformly in the real omega. In particular a fixed finite constant

    C_ker=sup_(|w|<=w0,omega in S2)
                   (||K_S||H^(1/2)+||K_D||H^(-1/2))  (4.5)

is paid by the displayed elementary kernels and fixed smooth Gamma chart
norms; it is not a continued-field norm.

Proof. On |w|<=w0, ||s||<=2 and s.s=1-w^2(alpha omega2^2+omega3^2).
Since |v|<=z0,

    |H^2-1|<=|w|^2(1+z0^2)+4|w|z0
                              <1/256+1/4<1/2.

The square-root series centered at 1 therefore defines H with Re H>0,
and supplies the two lower bounds. In fact the same inequality with
|w|<=5w0/4 has upper bound 25/4096+5/16<1/2. Thus there is a strict,
common margin past the closed disk. The numerator H-1 vanishes at zero;
division by w is removable. Rationalizing it gives

    |Psi|<=f[|w|+4z0+|w|z0^2]<=6fz0=6a1,

also on a slightly larger disk. Differentiation at zero gives its stated
value. For positive real w small, rho=fH/w is precisely the positive
Euclidean distance |X(1/w,omega)-y|. This fixes the outgoing complex
bilinear distance branch, with rho=fz+Psi. It is not a Hermitian norm at
complex z. Formula (4.3) follows exactly.

Differentiating the squared distance in the source variable gives
partial_nu_y rho=-(s-wv).nu_y/H. Since
partial_rho Phi=(ik-1/rho)Phi, (4.4) follows with its negative sign.
For the source bounds note also the nonsingular identities

    partial_y_l H=-w(s_l-wv_l)/(fH),
    partial_y_l Psi=-(s_l-wv_l)/H.

All further fixed source derivatives are rational expressions with powers
of H in their denominators and bounded s,v,w in their numerators, with
only fixed powers of f^(-1). Differentiating nu adds only the fixed smooth
normal derivatives of Gamma. For example |K_S|<=sqrt(2)e^(6ka1)/(4pi f).
These formulas give uniform bounds on K_S,K_D and every fixed source-chart
derivative, using only f,z0,k and the finitely many chart and normal bounds.
In particular uniform C1 bounds give uniform H1 and hence H^(1/2) bounds
on the fixed compact surface. Cauchy's formula in w on the larger disk,
valid also for these chart derivatives, proves Banach-valued holomorphy.
The continuous inclusion into H^(-1/2) gives the second norm in (4.5).
This proves all its finiteness and uniformity claims from explicit kernels.
QED.

### Lemma 4.3. Common-radius actual radial amplitude and outgoing monodromy

Set R_*=1/w0=16(1+z0). For every j the actual normalized radial solution
has a single-valued holomorphic continuation on Omega, and

    g_j(w):=z e^(-iqz)r_j(z)

is holomorphic on a common neighborhood of |w|<=w0, including w=0, with

    |g_j(w)|<=C_G sigma_j, |w|<=w0,
    C_G=sqrt(4pi) C_ker C_src.                         (4.6)

Proof. Choose a real point omega_j maximizing |Y_j|. Its L2 normalization
implies |Y_j(omega_j)|>=1/sqrt(4pi). On the positive real tail, (4.1),
after multiplication by z e^(-iqz), says exactly

    g_j(w)=[integral_Gamma Y_j K_D(w,omega_j,.)dS
                          -<t_j,K_S(w,omega_j,.)>]/Y_j(omega_j). (4.7)

Both physical source norms were bounded in (3.7) before any continuation.
The right side of (4.7) is holomorphic on the common disk by Lemma 4.2,
and its norm is bounded by (4.6). It agrees with the actual radial solution
on a real open interval, so is its holomorphic germ near infinity. The
choice omega_j is a test evaluation of a mathematical Dirichlet mode,
not an additional physical illumination or a change to the prescribed
incident plane. No small angular value is divided by.

Equation (3.1) has holomorphic nonsingular coefficients on Omega. Its
solution and derivative continue along every compact path by successive
linear ODE disks, with uniqueness giving homotopy invariance. A large
circle enclosing [-1,1] fixes the outgoing germ and derivative because
(4.7) is already single-valued on that entire outer annulus. The Joukowski
map identifies Omega with the exterior of the unit disk, so this circle
generates its fundamental group. Every loop fixes this particular germ.
The monodromy principle therefore gives the asserted single-valued r_j.
This does not assert trivial monodromy of arbitrary solutions, or any
removability at individual radial endpoints. QED.

### Lemma 4.4. Joint compact propagation and fixed derivative bounds

On any radial compact K contained in Omega there are finite D_K,H_K>=1
such that, for all 1<=rho<=2n+1,

    |r_(n,rho)(z)|<=D_K(n+1)H_K^n, z in K.             (4.8)

Every fixed radial derivative has the analogous bound on K, with its
explicit Cauchy factor on a chosen larger compact.

Proof. Use the scaled state (r_j,S r_j'/sigma_j), whose derivative matrix
is exactly

    [0, sigma_j/S;
       (lambda_j z^2-beta_j-q^2z^4)/(sigma_j S), 0].

On paths of length <=ell in |z|<=rho0, |S|>=delta0>0, its induced l1 norm
is <=b_path sigma_j, where
b_path=(1+rho0^2+q^2rho0^4)/delta0. This uses 0<=beta_j<=lambda_j,
and sigma_j>=1. Its initial norm is <=1+C_*sigma_j by (3.6). Gronwall
along the path gives (1+C_*sigma_j)exp(b_path ell sigma_j).
From (2.2), sigma_j<=n+gamma, gamma=2+sqrt(2)q, valid for 0<=alpha<=1.
Take D_K=(1+C_*gamma)exp(b_path ell gamma), H_K=exp(b_path ell).
A finite collection of paths and endpoint disks covers K; maximize the
resulting constants. All paths stay in Omega and so have positive delta0.
Cauchy estimates on the slightly enlarged endpoint disks prove the fixed
derivative bounds. No formal radial asymptotic controls this joint limit.
QED.

## 5. Complete actual field, every fixed derivative tail and both phases

Define on Omega x Q, before making any line restriction,

    S_out(z,omega)=sum_(n>=0) sum_(rho=1)^(2n+1)
                                a_(n,rho) r_(n,rho)(z)Y_(n,rho)(omega),
    Phi(z,omega)=q d.D_alpha(z)omega,
    W(z,omega)=exp(iPhi(z,omega))-S_out(z,omega),
    F^sharp(z,omega)=overline(F(bar z,bar omega)),
    A_out=e^(-iqz)S_out.                               (5.1)

### Lemma 5.1. Full normal convergence and physical identification

W and W^sharp are holomorphic and single-valued on Omega x Q. Their
series have all fixed mixed derivatives normally convergent. On a radial
compact with constants D_K,H_K from (4.8), and angular compact with
M>=sup 2(1+||omega||), put X_K=B0 H_K M. The entire tail starting at n=J
obeys

    Tail_J<=2 C_I D_K C_S exp(a_S M+8X_K)(8X_K)^J/J!.  (5.2)

For a fixed mixed multi-index m=(m_z,m_1,m_2) in product charts, the same
tail on smaller polydisks is bounded by the right side on the enlarged
compact multiplied by m! epsilon^(-m). A finite chart cover proves the
corresponding bound on any specified compact, including all real axes.

The function

    U_tilde_E(x)=exp(ikd.c)W(z(x),omega(x))             (5.3)

is real analytic and Helmholtz on R3\Sigma and equals the actual total
field of E for the original coefficient-one exp(ikd.x) in its exterior.

Proof. The complete degree-n sum has modulus at most
2 C_I D_K C_S e^(a_S M)(n+1)^3 X_K^n/n!, including every one of its
2n+1 indices. Since (n+1)^3<=8^n,
sum_(n>=J)(8X_K)^n/n!<=e^(8X_K)(8X_K)^J/J!, proving (5.2).
Cauchy's formula in enlarged product charts gives the derivative claim.
Each separated term satisfies the real Helmholtz equation (1.2); the
normally convergent second derivatives pass it to the full sum.
At z=z0 the L2 expansion of the actual boundary plane gives
sum a_jY_j=exp(iq v0.omega). Normal convergence upgrades equality to every
point of S2. Thus W has zero trace on the whole reference wall.

By (4.6), sigma_j<=gamma(n+1), the amplitude z e^(-iqz)S_out also
converges normally including w=0, on |w|<=w0 and every angular compact,
with the bound obtained from (5.2) by D_K=C_G gamma and H_K=1.
Cauchy estimates in w and angular charts imply, uniformly for real omega,
S_out=O(1/z), (partial_z-iq)S_out=O(1/z^2), and angular derivatives
of the amplitude are bounded. The coordinate asymptotics in Lemma 3.1
give the physical Sommerfeld condition. The real analytic inverse X
establishes regularity on all R3\Sigma. Fixed exterior uniqueness
identifies (5.3) with the actual field. The prefactor restores exactly
the original plane, its phase, direction, frequency and unit coefficient.
The reflected series has the same normal convergence by conjugation.
QED.

### Lemma 5.2. Linear angular growth and the two retained phase corrections

For |z|>=R_* and every omega in Q,

    max(|A_out|,|A_out^sharp|)
              <=C_A exp(B_A(1+||omega||))/|z|,         (5.4)
    C_A=max(1,2 C_I C_G gamma C_S),
    B_A=2(a_S+8B0).

At every common zero W=W^sharp=0, put mu=d.omega and

    g=Phi-qz=qz(mu-1)
       +q d2[sqrt(z^2-alpha)-z]omega2
       +q d3[sqrt(z^2-1)-z]omega3.                    (5.5)

Then exactly

    exp(ig)=A_out, exp(-ig)=A_out^sharp.               (5.6)

Consequently |z| is bounded over each bounded angular subset of the
common zero set, and a fixed L0>0 satisfies

    |Im(qz(mu-1))|<=L0(1+||omega||).                  (5.7)

Proof. Sum the three bounds (2.5),(2.7),(4.6) including the complete
multiplicities, as in (5.2). This gives (5.4). Conjugation preserves
Omega,Q and both norms, so the bound for A_out^sharp is identical.
Because D_alpha^sharp=D_alpha and q,d are real, Phi^sharp=Phi; (5.6)
follows from the two zero equations and the full-field definition (5.1).
Taking the larger of their moduli yields

    |z| exp(|Im g|)<=C_A exp(B_A(1+||omega||))         (5.8)

when |z|>=R_*. Dropping the exponential proves local radial boundedness;
smaller z are already bounded. The sum of the two corrections in (5.5)
is bounded in modulus by q||omega||, using the operator norm in (1.1)
and Cauchy-Schwarz, not by declaring either correction zero. Taking
logarithms in (5.8), and increasing a fixed constant, gives (5.7).
For |z|<R_* bound |qz(mu-1)| directly by qR_*(1+||omega||).
For example L0=qR_*+log C_A+B_A+q is a valid fixed choice.
At alpha=0 the middle correction is exactly zero by its definition;
the last correction is still retained. For 0<alpha<1 both are retained.
QED.

## 6. The compact-cut curve theorem and the two same-line restrictions

### Lemma 6.1. Exact compact-segment curve law

Let C be a closed connected pure one-dimensional analytic subset of
C_mu x (C_z\[-1,1]). Assume that |z| is bounded on C over every bounded
mu disk, and that q>0, r0>=4 and L>=qr0 satisfy

    |Im(q(mu-1)z)|<=L(1+|mu|) on C.                   (6.1)

If C contains a point with real z>1, then z is constant on C. No proper
projection, finite global sheet number, radial graph, endpoint removability
or field trace on the segment is assumed.

This is exactly C140_PROOF.md Lemma 5.2, with its Lemma 5.1. The complete
carrying proof was read, not just its verdict. Source identifier C140,
Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f;
full path and hash in DEPENDENCIES.md; paper_id/arXiv_id not applicable.
We reconstruct its proof to expose every cut-end hypothesis here.

Proof. Over a bounded closed base disk, the closure K of the relevant
curve portion in C2 is compact, by local radial boundedness. Every added
point has z in [-1,1], since C is closed in C x Omega. If F is holomorphic
near the actual curve and continuous on K, bounds |F|<=b on the base
circle and all added segment ends imply the same bound inside. Indeed an
alleged larger value would force an interior maximum of
log|F|+epsilon(|mu|^2+|z|^2), for sufficiently small positive epsilon.
On any nonconstant local analytic branch its Laplacian is
4epsilon(|mu'|^2+|z'|^2), not identically zero. The subharmonic maximum
principle forbids that maximum. This covers vertical and ramified branches.

The local branch fact used here is C139_PROOF.md section 2.2 in its exact
scope: a proper common holomorphic zero set in a complex surface has a
closed pure one-dimensional part, with finitely many parametrized analytic
branches at each point; its connected components are closed analytic.
The construction chooses a transverse variable, fixes the root count by
a contour, obtains its monic root polynomial from contour power sums,
removes repeated factors over meromorphic germs, and makes the finite
local monodromy single-valued by a power substitution. Bounded roots then
remove at the origin. Restricting other equations retains whole branches
or only isolated points. This is local finiteness, not a global covering
assumption. Its exact source identifier is C139, section 2.2, commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path and hash are in
DEPENDENCIES.md, paper_id/arXiv_id not applicable.

For R>1 put L_R=L(R+2) and consider over |mu-1|<=R

    F_R=tanh(pi q(mu-1)z/(8L_R))/(mu-1),
    F_R(1,z)=pi qz/(8L_R).

The argument has imaginary part at most pi/8 on the curve, so there is
no tanh pole and |tanh|<=1 there. This follows from
|tanh(x+iy)|^2=(sinh^2 x+sin^2 y)/(sinh^2 x+cos^2 y).
On the base circle |F_R|<=1/R. At every added segment end |z|<=1 and
the argument has modulus <=pi qR/(8L_R)<=pi/32<1/2. Using
|tanh w|<=2|w| for |w|<=1/2, obtained from the sinh and cosh series,
gives the retained nonzero-end cost

    |F_R|<=pi q/(4L_R)<=1/R.                           (6.2)

The quotient at mu=1 is removable. Poles avoid both the actual curve and
the added ends, so F_R is continuous on K. Compact comparison applies.
Letting R tend to infinity at any fixed curve point gives
|z|<=8L/(pi q) globally on C.

Now set u(mu)=log max(1,sup{|z|:(mu,z) in C}), with empty fibers
contributing 1. This is finite, nonnegative and bounded above. Whenever
its supremum is positive it is attained outside the segment; the same
compactness for a converging sequence of base points proves upper
semicontinuity, including at empty fibers. If a harmonic h majorizes u
on a disk circle, then h>=0 inside. With H holomorphic and Re H=h,
compare F=z exp(-H(mu)) on the compact curve over the disk. Its modulus
is at most 1 on the base circle and on every added end, because |z|<=1
and h>=0 there. Compact comparison gives u<=h throughout, including the
floor 1. For harmonic h continuous only up to the circle, inward dilation
plus its uniform boundary error supplies the same comparison in the limit.
Thus u is subharmonic on the whole plane. A bounded-above subharmonic
function there is constant: any positive Laplacian mass forces logarithmic
growth of circle means, and zero mass leaves a bounded-above harmonic
function. The constant is positive because a given fiber has real z>1.

An attained fiber maximum is therefore a global maximum of |z| on C at
an actual point of Omega. The maximum modulus principle makes z equal to
that value on every local branch through it. By finite local branches,
the locus of this value is open in C as well as closed. Connectedness
extends it to all C. This proves the lemma with every finite and infinite
radial end paid, and without assigning any field value on the cut. QED.

### Lemma 6.2. Same-line common germs through a real radius are constant-radius

Fix real omega0!=+d,-d. Let u,v be a real orthonormal tangent basis to S2
there, ell_+=u+iv, ell_-=u-iv. The two complex lines through omega0 are
contained in Q and have affine parameterizations

    omega_±(mu)=omega0+ell_±(mu-d.omega0)/(d.ell_±).     (6.3)

Every nonconstant holomorphic common-zero curve germ of
W(z,omega_±(mu)), W^sharp(z,omega_±(mu)) through real z>1 has constant z.

Proof. The identities omega0.ell=ell.ell=0 put each complete line in Q.
Because d is real, d.ell_±=0 would give both d.u=d.v=0, hence
d=±omega0, excluded. Thus (6.3) is legitimate. Its norm is bounded by
A_line+B_line|mu|. Equations (5.7)-(5.8) pay both local radial boundedness
and (6.1), with one finite line-specific L, enlarged to at least 4q.
Uniformity as omega0 tends to ±d is not claimed or needed.

The same-line common zero set is proper: at mu=d.omega0 and real
z tending to infinity, |exp(iPhi)|=1 while S_out=O(1/z). It has no
two-dimensional component. The pure curve part and a closed connected
analytic component carrying the given germ exist by the local branch
construction in Lemma 6.1. Apply its compact-cut theorem to that component.
Both functions were defined on the entire product in (5.1) before being
restricted to this same line. Reflecting a restricted function would in
general switch to the conjugate line, and is not what is done here. QED.

## 7. Only the infinity-accessible fluid and its actual wall

Write G_D=R3\closure(D) and

    O_infinity=the unbounded component of G_D\Sigma,
    M=partial D.

It is the unique unbounded component, since the complement of a sufficiently
large ball is contained in G_D\Sigma and is connected. Define A_acc to be
the points x in M\Sigma for which a sufficiently small one-sided wall
chart has its whole connected exterior half-neighborhood in O_infinity.
No assertion that removing Sigma leaves G_D connected is made.

### Lemma 7.1. Nonempty relatively clopen accessible wall

A_acc is nonempty, relatively open and relatively closed in M\Sigma.
It is also open in M. If A_acc is proved contained in partial E, then
A_acc=M.

Proof. For openness, a smaller chart around any neighboring wall point
has its connected exterior half contained in the same original exterior
half-neighborhood. For relative closedness, let x_l in A_acc tend to
x in M\Sigma. Choose one wall chart at x avoiding Sigma. Its exterior
half-neighborhood is connected and lies in G_D\Sigma. For sufficiently
large l it intersects the exterior collar of x_l, hence O_infinity.
It is therefore wholly in that component, showing x in A_acc.
Since M\Sigma is open in M, A_acc is open in M as well.

For nonemptiness, Sigma lies in the plane (x-c).e3=0. The nonempty open
material D has a point off this plane. Choose v=e3 or -e3 so that some
point has positive v.(x-c). The maximum h of that linear function on
the compact closure(D) is positive and attained at a wall point x_*.
For every t>0, x_*+tv has height greater than h, hence lies outside
closure(D), and its height stays positive so it avoids Sigma. This ray
connects to infinity. Its initial portion belongs to the local exterior
half-neighborhood at x_*; that connected neighborhood consequently lies
in O_infinity. Thus x_* is accessible.

The final assertion is deliberately conditional on actual containment:
partial E is compact and has positive distance from Sigma. If
A_acc subset partial E, its closure in M cannot meet Sigma. Relative
closedness then makes A_acc closed in all M. It is a nonempty open and
closed subset of the stipulated connected full boundary M, so A_acc=M.
The containment will be proved below, before this last inference is used.
QED.

### Lemma 7.2. Actual comparison and dense accessible regular points

Equality of the stipulated complete complex far fields gives

    U_D=U_tilde_E on O_infinity.                       (7.1)

At each x in A_acc the actual exterior traces give

    U_tilde_E(x)=0, grad U_tilde_E(x)=q_D(x)nu_D(x),
    q_D=partial_nu_D U_D.                             (7.2)

Points in A_acc with q_D!=0 and omega(x)!=±d are relatively open dense
in A_acc. These assertions make no comparison in any hidden component
of G_D\Sigma.

Proof. Outside a large ball, the outgoing difference of scattered fields
has zero full far field, hence is zero by the precise Rellich implication
of Appendix F. Both total fields solve Helmholtz on O_infinity, and
unique continuation from that far open region proves (7.1). A wall chart
in the definition of A_acc avoids Sigma; U_tilde_E is analytic through
it and equals the actual smooth exterior field on its exterior side.
Taking traces and first derivatives gives (7.2), with zero tangential
derivatives from the Dirichlet condition.

The actual q_D cannot vanish on any nonempty open wall patch. If it did,
extend U_D by zero through that patch. Both interface terms in the
distributional Helmholtz equation vanish because both Cauchy traces
vanish. Interior elliptic regularity and the harmonic lift e^(kt)U_D(x)
make the extension real analytic. Vanishing on the material side forces
vanishing in a ball, then in connected G_D, contradicting the original
plane plus O(1/r). Thus {q_D!=0} is open dense on M, also in its open
subset A_acc. This is the exact local physical argument reconstructed
in C139_PROOF.md sections 3-4; it uses the actual field, including at
potential focal wall points, not an assumed value of its continuation.

Off Sigma, the inverse coordinate diffeomorphism makes omega=±d two
embedded one-dimensional coordinate curves. Their union is closed
locally off Sigma and cannot contain a two-dimensional wall patch.
Its complement is therefore relatively open dense in A_acc. Intersect
the two open dense conditions. QED.

### Lemma 7.3. The whole local complex wall, and both ruling directions

At every regular point from Lemma 7.2, a sufficiently small actual wall
patch has constant z=b>1 and W(b,omega)=0 on the entire real S2.

Proof. In real product coordinates, the differential of W at the point
is a nonzero complex scalar times a nonzero real conormal by (7.2) and
the invertible real Jacobian of X. A constant phase rotation makes
F=Re(e^(-i theta)W) have nonzero real gradient. Its real analytic zero
surface contains the smooth actual wall. Both are two-dimensional;
their implicit graphs over the common tangent plane agree locally.
The wall is consequently real analytic in this neighborhood, without a
global analyticity assumption on D.

Complexify this real graph in both of its parameters. It gives a smooth
complex two-dimensional hypersurface H in Omega x Q. On its real part
W=W^sharp=0. Fixing one real parameter and then the other, the holomorphic
identity theorem proves both vanish on H. Since dW!=0, the complex
implicit function theorem makes H exactly the local hypersurface {W=0}.
The complex coordinate Jacobian is invertible on this sufficiently small
neighborhood of the real point; no assertion about it everywhere in Q
is used.

The vectors ell_+,ell_- in (6.3) span the complex angular tangent plane.
Suppose W_z=0. Then at least one of these vectors has nonzero angular
derivative of W, because dW!=0. On Omega x that line, W=0 is locally a
curve mu=psi(z) with z nonconstant. It lies in H and hence also satisfies
W^sharp=0. Lemma 6.2 makes its z constant, a contradiction. Thus W_z!=0.
Now each of the two line restrictions yields a regular curve z=psi_±(mu).
Each is a common-zero curve, and each has constant z by Lemma 6.2.
Differentiating gives d_omega W(ell_+)=d_omega W(ell_-)=0, hence
d_omega W=0. These arguments apply at every point of a small connected
regular accessible wall patch. On its real tangents dW=W_z dz=0, so
dz=0 there and z is a constant b>1 throughout the patch.

The angular projection of this patch is an open real sphere patch,
because X is a diffeomorphism and z is constant. The real analytic
function W(b,.) vanishes on that open set and hence on connected S2.
Equivalently its holomorphic extension vanishes on connected Q by
real-form uniqueness. Only at this point has a whole confocal zero wall
been obtained. No projection of the unknown nonconfocal wall condition
onto individual modes was made. QED.

## 8. Current-coordinate full confocal exclusion, then whole material

### Lemma 8.1. No second whole confocal zero wall for the actual plane

For the full W of (5.1), two identities W(a,.)=W(b,.)=0 on S2 with
1<a<b are impossible.

Proof. On the closed shell set rho_j(z)=integral_S2 W(z,omega)Y_j dOmega.
Smoothness, (1.2), selfadjointness of A,B and (2.1) give exactly

    (S rho_j')'+(q^2z^4-lambda_jz^2+beta_j)rho_j/S=0,
    rho_j(a)=rho_j(b)=0.

Integrate against conjugate(rho_j), retaining both zero endpoints:

    integral_a^b S|rho_j'|^2
      +integral_a^b (lambda_j z^2-beta_j)|rho_j|^2/S
                =q^2 integral_a^b z^4|rho_j|^2/S.      (8.1)

Since 0<=beta_j<=lambda_j,
lambda_j z^2-beta_j>=lambda_j(a^2-1). Every coefficient with
lambda_j>q^2b^4/(a^2-1) is identically zero. Compact resolvent leaves
only finitely many indices below this threshold, with all multiplicities.
The complete basis therefore gives an exact finite representation of W
on the open shell, first in L2 and then pointwise by smoothness. This is
exact elimination after two whole zero walls, not an approximation to
the original single-wall field.

Continue the finitely many remaining rho_j by their nonsingular real
ODE to every z>1. With v_j=P^(1/4)rho_j, equation (3.4) holds. Its
potential is real and integrable on each [z1,infinity), z1>1. The energy
E_j=|v_j'|^2+q^2|v_j|^2 satisfies
|E_j'|<=|V_j|E_j/q. Gronwall bounds v_j and hence rho_j=O(1/z).
The finite sum is a smooth Helmholtz field off Sigma and is O(1/rphys)
uniformly in physical direction. No radial phase assumption is needed
for these finitely many solutions.

On z>a the original W has whole zero inner trace, the same coefficient-one
plane at infinity and an outgoing scattered part. Thus (5.3) is the
actual total field of the smaller confocal obstacle E_a by fixed forward
uniqueness. Sigma is strictly inside E_a. Both this field and the finite
continued sum solve Helmholtz on its connected actual exterior; their
equality on the open shell continues to infinity. One is p+O(1/rphys),
with |p|=1, and the other is O(1/rphys), a contradiction. This proves
the current-coordinate exclusion without importing C136 or widening the
axial statement C048(A). QED.

### Proposition 8.2. Accessible wall containment precedes whole-boundary closure

Under the equal-far-field hypothesis, D=E for 0<=alpha<1.

Proof. Every regular accessible point of Lemma 7.2 gives a whole confocal
zero trace at its radius b by Lemma 7.3. The original whole trace z=z0
already vanishes. Lemma 8.1 forces b=z0. The regular points are dense
in A_acc, and X has continuous inverse there, so

    A_acc subset partial E.                           (8.2)

Now, and only now, the positive distance between partial E and Sigma,
the relative closedness in Lemma 7.1 and the original boundary
connectedness give A_acc=M. Thus the whole boundary M is contained in
partial E. There was no need to compare fields inside a hidden fluid
component, or to assume that deleting the disk preserves connectedness.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface has an invertible tangent derivative, since both
tangent spaces have dimension two. The inverse function theorem makes
its image open, and compactness makes it closed. It is nonempty, hence
M=partial E. An invertible affine map from a sphere shows that the
complement has exactly the bounded component E and the unbounded outside.
D is disjoint from its own boundary; its intersection with either
component is both open and closed. Boundedness excludes the outside and
nonemptiness forces the inside. Therefore D=E. This last material argument
is precisely the local full-boundary closure of C139 section 6, with
the new accessible-wall step paid before it. QED.

## 9. Endpoints and the exact historical scope

### 9.1 The oblate endpoint is already included directly

For a1=a2>a3, alpha=0. The actual formulas are

    D_0(z)=diag(z,z,sqrt(z^2-1)),
    A=-Delta+q^2(1-omega3^2), B=-L_12^2,
    P=z^2(z^2-1), Sigma={y3=0,y1^2+y2^2<=f^2}.

Every computation and estimate in sections 1-8 applies with these values.
The repeated radial zero at 0 lies in the deleted cut. B need not have
compact resolvent or simple spectrum; the finite A-eigenspace construction
retains its full multiplicities. The real metric on z>=z0>1 is uniformly
nondegenerate on the fixed collar, the Green kernels have the same disk,
and the accessible wall proof uses the circular focal disk exactly as it
uses an elliptical one. No passage to alpha=0 by continuity is invoked.

### 9.2 The prolate endpoint, and consistency with the precise C141 theorem

The already established historical theorem C141 T_pro_all states: for every
k>0, center c, real unit axis b and independently fixed real unit direction
d, with a_parallel>a_perp>0, the same coefficient-one plane exp(ikd.x)
and equality of complete complex far fields between its prolate reference
E and any TASK-defined smooth CB competitor imply D=E, without direction
exceptions, nesting, focal inclusion, symmetry or simple-spectrum conditions.
Its full PROOF, DEPENDENCIES, actual native return and acceptance have been
read. The source is C141_PROOF.md at commit
83e882173d92252065ae4c7838258b69c2acd679, with its exact binding in
DEPENDENCIES.md. The actual correct response is a distinct scoped evidence
record, not a premise for the triaxial estimates.

The current proof also has a direct endpoint check. For alpha=1 use
D_1=diag(z,sqrt(z^2-1),sqrt(z^2-1)) and
Sigma={c+t e1:|t|<=f}. Its real inverse is
z=(|x-c-fe1|+|x-c+fe1|)/(2f), with the displayed coordinate divisions
giving omega. Thus it is a real analytic diffeomorphism off the segment.
The metric calculation, full joint spectral construction and every bound
above hold directly for alpha=1; S=z^2-1 and P=(z^2-1)^2 on Omega.
The segment is contained in the plane y3=0, so the nonempty-accessible-wall
and closure proof in section 7 is still valid. One need not assume or use
connectedness after segment deletion. The confocal energy proof is unchanged.

For an exact convention check against C141, with its symmetry axis relabeled
e1 and angular eigenvalues Lambda and azimuthal order m, our joint values
are lambda=Lambda+q^2 and beta=Lambda-m^2. Substitution into (3.1) yields

    (z^2-1){[(z^2-1)r']'+(q^2z^2-Lambda)r}-m^2r=0,

which is precisely its full-order prolate radial equation after division
by z^2-1. This is a check of accurate reuse, not an assumption of m
conservation when 0<alpha<1, and prolate coverage is not counted as new.

### 9.3 Sphere: the exact C139 scope and a complete interface reconstruction

C139 B_all is the precise sphere theorem: for every k>0, d in S2, radius
a>0 and center c, equality of the same coefficient-one plane's complete
complex far field between B_a(c) and any TASK-defined smooth CB competitor
implies D=B_a(c), without a center-location or relative-position assumption.
Its local-wall and material proofs, its full displayed reconstruction,
DEPENDENCIES and actual response have been read. Its source identifier
is C139 B_all, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
exact path and hash in DEPENDENCIES.md. It is not a triaxial theorem.

For completeness the exact sphere interface needed here can be reconstructed
from the current lemmas and C048's explicit outgoing functions, so no
unprovided older C138/C059 text is needed for a step of this manuscript.
Set z=|x-c|/a>0, q=ka and X=c+az omega. The angular basis is the full real
degree-n harmonic basis, with lambda=n(n+1), multiplicity 2n+1. Its
evaluation bound is (2.6) and the actual incident coefficients satisfy
|a_nm|<=sqrt(4pi)e^q q^n/n! by the same whole-block Taylor argument.
The normalized radial solution is

    r_n(z)=h_n(qz)/h_n(q),
    h_n(t)=(-i)^(n+1)e^(it)t^(-1)
                 sum_(j=0)^n (n+j)!(i/t)^j/[2^j j!(n-j)!]. (9.1)

Substitution gives (z^2 r_n')'+(q^2z^2-n(n+1))r_n=0. The real/imaginary
Wronskian of h_n is t^(-2), as proved in C048 Appendix F from its l=0
initial value and recurrence; hence h_n(q)!=0 at every real q>0.
Each r_n is single-valued and holomorphic on C*, and z e^(-iqz)r_n is
a finite polynomial in 1/z times a fixed constant. This is an exact
convergent expression, not an asymptotic ansatz.

The fixed-sphere inverse and collar lift give the same source bounds
||t_nm||H^(-1/2)+||Y_nm||H^(1/2)<=C sqrt(1+n(n+1)) and
|r_n'(1)|<=C(1+n(n+1)). To check the metric explicitly, volume is
a^3 z^2 dz dOmega and gradient energy is
a integral[z^2|G_z|^2+|grad_S2G|^2]dz dOmega, while dS/h_z=a at z=1.
Thus the lift, inverse, Green pairing and weak trace proof of Lemma 3.2
apply with these coefficients. Its compact scaled system is

    (r_n,z^2r_n'/sigma_n)'=
    [0,sigma_n/z^2;(n(n+1)-q^2z^2)/sigma_n,0]
                              (r_n,z^2r_n'/sigma_n).

Gronwall on compact paths in C* supplies D_K(n+1)H_K^n and Cauchy
derivative bounds. In the two Green kernels use f=a, s(w,omega)=omega,
|v|=1 and w0=1/32; then H^2=1-2w omega.v+w^2 v.v. Every branch,
source derivative and Sobolev bound in Lemma 4.2 holds, with an even
simpler polynomial H^2. Maximum real evaluation and the actual two-layer
identity give |z e^(-iqz)r_n(z)|<=C(n+1) on |z|>=32. This supplies
the joint infinity bound independently of the individual denominator
in (9.1).

The same sum and explicit derivative-tail argument as in section 5 now
construct the entire actual sphere field W(z,omega) on C* x Q, including
all n,m. Its two-phase estimate has g=qz(d.omega-1), with no correction,
and |A_out|,|A_out^sharp|<=C exp(B(1+||omega||))/|z| at infinity.
At a real wall point of radius b>0, choose epsilon<min(b,1) and restrict
the same-line common-zero set to C_mu x (C_z\[-epsilon,epsilon]).
In t=z/epsilon it satisfies Lemma 6.1 with positive q'=q epsilon,
local radial boundedness and a suitable L. Its initial t is >1. That
lemma forces constant t and hence constant z. This restriction introduces
no assumed field behavior at the artificial cut; the proof pays its
coordinate ends exactly as before. Both rulings and the two-parameter
wall complexification consequently give a whole spherical zero trace
at each accessible regular radius.

Two such whole traces at 0<a0<b0 give, in the complete harmonic basis,

    integral_(a0)^(b0) z^2|rho_nm'|^2
      +n(n+1) integral_(a0)^(b0)|rho_nm|^2
                      =q^2 integral_(a0)^(b0)z^2|rho_nm|^2.

Thus all degrees with n(n+1)>q^2 b0^2 vanish exactly. Each remaining
solution has v=z rho satisfying v''+[q^2-n(n+1)/z^2]v=0, whose real
integrable potential bounds its energy and gives rho=O(1/z). Continuing
this finite field in the actual smaller-ball exterior contradicts the
coefficient-one plane, exactly as in Lemma 8.1. The radius must therefore
be 1. Finally apply Lemmas 7.1-7.2 with Sigma={c}, which lies in a plane:
the same support ray proves nonempty accessibility, the same connected
local half-neighborhood proves relative clopenness, and containment in
the sphere gives positive distance from c before boundary connectedness
closes all M. The full material argument then gives D=B_a(c).
This reconstructs precisely C139's scope; it claims no new sphere result.

## 10. Dependency, reproduction and candidate boundary

All axes, the original real d and every real k>0 are retained. The proof
uses the given CB hypotheses; it adds no nesting, focal-disk containment,
competitor symmetry, analyticity, convexity, star shape, smallness, handle
restriction or simple spectrum. The new reference scope is strict triaxial
and oblate; sphere and prolate remain the accurate C139/C141 old scope.
The assertion is not general uniqueness for two arbitrary nonellipsoids.

Analytic reproduction: verify the tangent metric cofactor and its drift;
the full commutator identity and form inequalities; finite A-eigenspace
joint diagonalization; the block compressed gaps and parity; whole-block
plane Taylor remainder; real Jost normalization and its flux; the fixed
metric lift and both weak source norms; signed two-layer Green formula;
the common distance branch and source derivatives; outgoing-only monodromy;
all-degree normal tails and fixed derivative factors; whole-field sharp
and both phase corrections; compact-cut comparison with nonzero end costs;
both actual wall parameters and both ruling directions; the complete
two-wall energy identity; then accessible containment before whole-boundary
clopenness and material closure. The oblate and sphere/prolate checks are
direct, not parameter-continuity assertions.

No large numerical search, optimization, finite scattering truncation,
formal proof, or external research-paper theorem supplies a missing step.
NIST DLMF 29.18(ii) and 29.11 were read only as terminology/separation
consistency sources (paper_id DLMF29.18/DLMF29.11, theorem_id not applicable,
arXiv_id not applicable). They are not quantitative premises. The exact
local carrying statements and immutable source bindings are in DEPENDENCIES.

The author self-audit identifies no remaining mathematical gap in the
assembled full T_ell candidate. This is not an independent verdict.
The single first open validation arrow is: the exact frozen full target,
proof and carrying sources -> coordinator-owned independent native review.
No review, Horizon or GitHub write is dispatched here, and no extension
has started. General CB remains unresolved beyond this reference class.


# theorem T_ell — original complete final target

## statement

The complete original input is reproduced below without shortening. Its
mathematical target is T_ell in section 1, with every original quantifier
and CB hypothesis. Historical scheduling text is retained for identity;
the ten-hour upgrade and current activation instructions control execution.

````text
# C142：任意椭球参考的单入射可识别性——双角算子与焦盘可达壁

状态 PREPARED；网页发布不启动本机。用户将固定启动语交给本地 Rethlas 后，授权一次新 C142。接续 C141，不恢复旧 Goal、Pharos 或定时任务。

## 1. 唯一目标与准确范围

终极目标仍是一般 CB 唯一性。本轮去掉参考椭球的旋转对称限制，不要求竞争者对称，不从局部扰动或更多模态反测试重新开始。

固定任意 k>0、实单位入射 d、中心 c、正交主轴 e1,e2,e3 与半轴 a1>=a2>=a3>0。令

    E={x: sum_i ((x-c)·ei)^2/ai^2 <1}。

唯一主目标：对任意题定合法光滑 CB 障碍 D，

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E。                 (T_ell)

原 p=exp(ik d·x) 的系数始终为一，只使用该固定 k,d 的完整复远场。D 非空有界、材料路径连通，完整边界紧致、嵌入、单侧 C∞ 且连通，自身外域连通；不加位置、嵌套、焦盘包含、解析、凸、星形、近参考、无柄或谱简单假设。

球和长旋转椭球分支分别由 C139/C141 准确继承。本轮真正新增范围是三轴不等和扁旋转椭球，不能将旧分支重复计数。若证明只覆盖严格三轴、某个方向或额外条件，必须缩小结论而非保留 T_ell 的标签。即使整个 T_ell 完成，也不是两件任意非椭球障碍的一般 CB。

## 2. 固定前件与新草图身份

仓库 ddd99-debug/single-far-field-root。
C141 正文 ref=83e882173d92252065ae4c7838258b69c2acd679；接受 ref=d2f0f7250193daf5cd2cf505333c12b1b336ed20；终场回执 ref=92baae644a7c72590ea19fb4c95fa12a9595a82b。准确路径见 SOURCES.md。

先读 C141 的完整 PROOF、DEPENDENCIES、实际响应及 ACCEPTANCE，复用其完整角谱泄漏方法、原实际出射逆、曲线刚性与两族复直线的准确范围。C140 的抽象切口曲线引理也须给新验证者全文。C136 的任意方向共焦排除可选使用，但不要只读标签。

MATH_NOTE.md 的双角算子、径向算子铅笔、Green 表示在无穷处的解析控制和可达壁闭合，是本次网页侧新增待核推导，不是 RETHLAS_VERIFIED。先核实，发现错误则保留最小失败式并修正；目标公式不是公理。旧稿末尾复制的任务文字只作历史绑定，不执行其调度。

## 3. 四个承重对象，按此顺序实际推进

### A. 真实三轴方程与联合角谱

使用 MATH_NOTE 的归一化：f=sqrt(a1²-a3²)、alpha=(a1²-a2²)/f²、q=kf、z0=a1/f。
对非球形可取0<=alpha<=1；alpha=1是C141已解决的长旋转分支，本轮重点0<=alpha<1。

核对两个角算子 A、B 的完整坐标恒等式、[A,B]=0及0<=B<=A，建立整个 L²(S²) 的实联合本征基。所有重数必须保留；不能把无轴对称问题重新拆成守恒 m 扇区。

利用 A 减去常数后是 -Delta_S² 加有界二次势，其球谐次数带宽仍为2，建立按总次数的完整谱簇估计、全复角Q上的增长和同一个原壁平面波系数的阶乘衰减。不能用固定少数联合本征函数代替整个空间。

### B. 完整实际场的焦盘外延拓与足够增长

联合径向方程见札记。先在实 z>1 建立出射 Jost 解、非零通量和原壁归一化，再用固定真实椭球外域逆控制归一化初值。

本次优先尝试一个不同于C141加权Hankel级数的方案：对每个已识别的实际单模外域场，用完整 Green 单层/双层表示，在一个合适的实角方向上证明 z exp(-iqz)r_j(z) 在共同复无穷邻域全纯。该共同邻域只依赖固定几何，不依赖模态；相关常数必须由真实边界范数支付，不把未知全场继续范数定义为常数。

随后由径向ODE沿切口补域继续、缩放状态和实际角系数证明全求和及全部固定阶导数尾。目标是同一完整场在 Omega×Q 的全纯延拓，Omega=C\[-1,1]，以及能支持两族直线的线性指数角增长。允许比全Q估计更弱但足够的线别估计，不把强充分版本变成必须解决的第二原题。

### C. 同一个实际场的两相位与共焦零壁

保留两个非零的有界相位修正 sqrt(z²-alpha)-z、sqrt(z²-1)-z。先定义整个 W^sharp，再和 W 限制到同一复直线；禁止先限制后错误共轭换线。

实际支付 C140/C141 切口曲线引理的所有假设。用真实二维原壁的复化及两族直线证明正规可达壁片上 z 恒定，恢复整张共焦零壁，然后用已经证明的任意方向共焦排除或札记的完整径向能量重建，将常数固定为z0。

整层实际场的对应关系不可用单模、形式级数或共识代替。不能在第二张整壁尚未证明前先截断高模。

### D. 焦盘不能直接删除：只比较无穷远可达分量

实焦集是平面内的闭椭圆盘，不是直线段。一般连通开集去一个盘可能断开；禁止沿用C141的去线段连通结论。

只在 O_infty=unbounded component of G_D\Sigma 上由同远场比较实际场。定义可达壁点集合A_acc为其自身外侧局部流体领圈属于O_infty的点，均在Sigma外。

札记给出一个完整候选拓扑闭合：A_acc非空；在partial D\Sigma相对开且相对闭；若已由新实际场刚性证明 A_acc⊂partial E，而partial E与Sigma保持正距离，则A_acc在整个partial D中闭。使用原CB的边界连通性，得到A_acc=partial D，再闭合整个材料。

必须独立检查非空性、外侧领圈、相对闭性与稠密正规点；不能把隐藏流体中的场相等作为前提。这里边界连通性有真实作用，不是任意添加的限制。

## 4. 成功标准与允许的中间结论

主成功是 T_ell 的完整非形式证明，经新原生独立正确返回绑定并归档。旧 C141 不自动给这个标签。

有价值的中间成果包括：真正新的联合谱及完整场继续域；保留焦盘端和全部源的增长控制；或可作用于实际原壁的独立刚性约束。精确注明尚欠哪个箭头，不称已扩大唯一性范围。

只定义A/B、写分离方程、证明去盘会断开、复述条件性闭合、证明参考邻域开放性，均不单独构成本轮主目标完成。也不要求一开始已有完整机制；本轮按札记深入推导、修补具体缺口，不因90分钟无定理默认结束。

若完整非球形公式迫使增加假设，要公开降范围；合法反向证据如实保留，不授权大规模原题反例搜索。不要因为全CB是终极目标而把任意椭球参考与任意两件CB混同。

## 5. 执行、独立审查与Horizon

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和原生独立验证为核心，最多3个实际同时活动模型角色，包含协调器、helper、verifier和Horizon；最多一个原生验证请求在途。没有授权复建Pharos大编排或切换收费后端。

新验证者必须实际收到完整陈述、证明、所有承重前件及来源绑定。重点独立重建：真实三轴坐标算子、A/B交换与联合基、全次数及重数估计、单模真实解到Green无穷解析的非循环性、全场继续和monodromy、实际两相位同线限制、可达壁拓扑与所有几何端点。

拒绝、修复、pending与correct按实际冻结版本分别记录。旧事实图不改写；作者原生correct、Lean、人工终审、root最终裁决分开。未回不判数学错误。

本机已有Archon Horizon：完整新承重非形式证明及语义冻结后，在本机现有权限及剩余时间内可以调用。不得升级重装、绕过拒绝，或用sorry/admit/目标等价公理补主分析。仅形式化交换子代数不意味着完整散射定理已形式化。

## 6. 时限、GitHub和停止

一次新C142，最多4小时。首次本机处理授权（准备、阅读和上传也计入）前记录唯一T0，T_stop=T0+14400秒。同轮active继承时钟，已结束不重启，有后继不回滚；先检查冲突，不恢复旧Goal或Pharos。

前20分钟核对前件与新公式；20—90分钟实际推进A/B；约90分钟给关键新公式和首缺口，90—180分钟集中全场/焦盘的困难；成熟稿随时送审，约180分钟优先冻结；240分钟停止全部本轮模型研究、修订和审查。完成可提前结束，不以用满时长、额度或fact_id数量为目标。真实更早硬限制优先，不购额、不自动溢出付费API。

维持一份连贯主稿，输出STATEMENT、PROOF、DEPENDENCIES、DOMAIN_AND_VISIBLE_WALL、RESULT、STATE_DELTA、DEPENDENCY_GRAPH、SCOPE_DELTA和真实审查记录。新增数学及终场增量上传私有GitHub的author/*新分支、continuation_142新activation；旧文件用固定链接复用。完整对象索引、SHA-256和逐路径远端回读必须齐全，回复给仓库固定链接，不只给本机路径。

保护main、C064、原分叉、canonical/control、PR91和旧冻结包。旧Goal仅只读确认paused，旧定时任务不恢复。启动时准备不依赖剩余额度的保存/停机/最小归档；停止、保存与上传各自独立处理，旧任务不存在不得破坏归档。截止后只有非模型工具处理已有字节，不再开模型补总结，不自动C143。

````

## proof

For a1>a3 and 0<=alpha<1, sections 1-5 construct the exact coordinate
operators, entire joint spectrum and full actual coefficient-one field,
including both physical Green layers, every degree/multiplicity, all fixed
derivative tails, single-valued outgoing continuation and both retained
phase corrections. Section 6 pays the exact compact-cut curve theorem
on each of the two same-line restrictions of the full W and Wsharp.
Section 7 compares the fields only in the infinity-accessible component
of the actual competitor exterior and obtains local wall rigidity from
both real wall parameters and both complex ruling directions. Section 8
derives the current-coordinate complete confocal energy exclusion, obtains
accessible-wall containment in partial E, and only then uses positive
distance from the focal disk and the original connected full boundary to
close the entire boundary and material. Section 9 directly includes the
oblate endpoint and supplies the accurate prolate and sphere cases without
a limiting-parameter or missing-source premise. Thus equality of the
stipulated complete complex far fields implies D=E throughout the exact
original T_ell scope.

This is the full author candidate for independent native review, not an
independent verification or final root acceptance. The sole first open
validation arrow is the exact frozen full packet and carrying sources to
the coordinator-owned independent native review. No verified blueprint,
formal proof, broader general-CB conclusion or extension is claimed.

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/PROOF.md -->

## Exact archived source: sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md

Bytes: 3163; SHA256: b9eab60aa8c582477eb6dffcf7afffd1380808c52a2adb02e57cc31cd2411d87.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md -->
# C142 domains and infinity-accessible wall

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
This is a domain index to PROOF.md, not a substitute proof or acceptance.

| Object | Domain | Established treatment |
|---|---|---|
| Joint Y_j | Entire complex quadric Q | Full degree projections, all multiplicities, Lemmas 2.1-2.3 |
| Actual radial r_j before continuation | Real z>1 | Jost/Volterra, nonzero flux, actual fixed Dirichlet identity |
| z exp(-iqz)r_j | Common |z|>=16(1+z0), including infinity | Both actual Green layers and physical H^(1/2)/H^(-1/2) sources |
| Radial continuation | Omega=C\[-1,1] | Whole outgoing-germ generator fixed; arbitrary solutions' monodromy not asserted |
| W and full Wsharp | Omega x Q | Complete normal sums and all fixed mixed derivative tails |
| Physical reference continuation | R3\Sigma | Actual real analytic coordinate inverse |
| Actual equal-field comparison | O_infinity only | Unbounded component of G_D\Sigma; Rellich and continuation |
| Accessible wall A_acc | Subset of partial D\Sigma | Whole connected local exterior half-neighborhood belongs to O_infinity |
| Regular accessible wall | Dense open subset of A_acc | Actual nonzero Neumann trace and omega!=±d |
| Complex local wall | Two complex dimensional hypersurface | Both real wall parameters complexified; locally exactly {W=0}, also Wsharp=0 |
| Same-line curve | C_mu x Omega | Full W/Wsharp restricted to the same one of the two Q rulings |
| Curve compactification | Closure over each bounded mu disk | All added radial values in [-1,1], with nonzero coordinate end costs |

For 0<=alpha<1, Sigma is the closed ellipse disk
y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1. At alpha=0 it is a circular
disk. Alpha=1 has the prolate focal segment. Sphere treatment uses only
the point c and its punctured continuation.

The logical order is essential:

1. A support ray in +e3 or -e3 proves A_acc is nonempty.
2. Connected one-sided exterior charts prove relative openness and
   closedness in partial D\Sigma. No disk-deletion connectivity is used.
3. Compare the actual fields only in O_infinity, then take accessible
   exterior traces. Dense regular points give the local common hypersurface.
4. Both rulings and the full growth bounds give a whole confocal zero wall.
   The complete current-coordinate energy identity fixes its radius to z0.
5. Only after A_acc subset partial E is proved, use the positive distance
   from partial E to Sigma to get closedness in the entire partial D.
6. The original boundary connectedness then gives A_acc=partial D, and
   surface inclusion and material components give D=E.

No equality was used in a hidden fluid component. No value of W was assigned
on the physical disk or the complex cut. The cut need not be the smallest
singular set of the summed field. Complex coordinate Jacobian zeros are
never divided out globally; the real diffeomorphism and local invertibility
at real wall points are sufficient.

The two phase corrections are q d2(sqrt(z^2-alpha)-z)omega2 and
q d3(sqrt(z^2-1)-z)omega3. Their sum is bounded by q||omega|| and retained.
Only the first vanishes identically at alpha=0.

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md -->

## Exact archived source: sources/consumer_original/sources/C142/DEPENDENCIES.md

Bytes: 10390; SHA256: 977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/DEPENDENCIES.md -->
# C142 exact dependency boundary

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Local paths below are inside this workspace. SOURCE_CHECK.json remeasures
the staged immutable byte declarations; check_sources.ps1 is its source.
Local matching is not fresh remote GitHub authentication. Historical
acceptance and actual response files are distinct records, not premises.

## D1. Fixed smooth-obstacle outgoing foundation

Complete used statement: for a fixed bounded smooth sound-soft obstacle
with connected exterior, an enclosing sphere S_R and real k>0, the exact
outgoing spherical DtN with multipliers k h_l'(kR)/h_l(kR) is bounded
H^(1/2)(S_R)->H^(-1/2)(S_R). The form integral(grad u.grad conjugate(v)
-k^2u conjugate(v)) minus the outer DtN pairing, on H1 functions with
zero whole inner trace, is an isomorphism onto the dual. It gives unique
outgoing Dirichlet solutions, smooth one-sided traces for smooth data,
O(1/r) outgoing behavior and the Rellich implication from zero complete
complex far field to zero on the connected exterior. It applies at every
real k>0, including interior Dirichlet resonances, and asserts no uniform
inverse over varying obstacles.

Source: data/c142.refs/C048_P.md, complete Appendix F, read in full, plus
its sections 1-4 for the exact scope of the earlier confocal mechanism.
Repository ddd99-debug/single-far-field-root, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, path
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md.
SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.
paper_id=local-C048; theorem_id=Appendix F; arXiv_id=not applicable.

The source actually derives the outgoing finite spherical polynomials and
the Wronskian, constructs the coercive reference form, proves compact
perturbation/Fredholm index zero and excludes the kernel by positive
imaginary flux and connected-domain continuation. Its unused stale
amplitude-identity pointer is not a dependency. C142 PROOF Lemma 3.2
proves the present metric lift, form bound, exact area/normal pairing
and both weak trace norms. Mere solvability is not substituted for a bound.

## D2. Complete joint angular spectrum and quantitative bounds

These are new direct derivations in PROOF sections 1-2. The compact form
construction follows the elementary full-sphere harmonic argument displayed
in C048_P.md section 2, with the new bounded real quadratic potential.
No old m-sector formula is used in the triaxial setting.

Complete new statements: A and B are the exact operators (1.3), commute
including first-order terms, and satisfy 0<=B<=A. A has compact resolvent;
B is diagonalized on each finite-dimensional smooth A-eigenspace. This
gives a complete real joint orthonormal basis with all multiplicities,
n(n+1)+q^2 alpha<=lambda_(n,rho)<=n(n+1)+q^2(alpha+1),
1<=rho<=2n+1. Lemmas 2.1-2.3 give whole-degree factorial low/high tails,
full Q growth and the actual prescribed boundary plane's factorial
coefficients. The endpoint alpha=0 is direct. No simple spectrum is assumed.

The C141 compressed-resolvent method was read in full and adapted to
entire degree projections. Its source is C141_PROOF.md sections 2-5,
fixed commit 83e882173d92252065ae4c7838258b69c2acd679, path
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_141/activations/20261015T134639Z/publication/archives/candidate_001/files/math/PROOF.md.
SHA-256 1af9a80047b59f0c72e6bfe2e7985200fda8844f9d7fa62c319767d75235fb24.
Its complete DEPENDENCIES.md was also read, SHA-256
aa46e7dae3a48928b6ed84087273ace2b11a1b3d7f5787d0b7deb8de86eede10.
paper_id=local-C141; theorem_id=Lemmas 2.1-2.4 (method, not widened statement);
arXiv_id=not applicable.

## D3. Compact-segment curve rigidity

Complete used statement: a closed connected pure one-dimensional analytic
subset C of C_mu x (C_z\[-1,1]), with |z| bounded over each bounded mu
disk and |Im(q(mu-1)z)|<=L(1+|mu|), q>0, L>=q r0 and r0>=4, has constant
z if it contains a point with real z>1. No proper projection, finite global
sheet count, radial graph, cut field trace or endpoint removability is assumed.
The companion compact comparison retains every added radial value in
[-1,1] and uses its actual nonzero coordinate cost. The entire proof is
reconstructed in C142 PROOF Lemma 6.1, including the tanh comparison,
floor envelope, upper semicontinuity, subharmonicity and attained maximum.

Source: data/c142.refs/C140_PROOF.md, full carrying proof read, especially
Lemmas 5.1-5.2; complete DEPENDENCIES.md and DOMAIN_AND_ENDS.md also read.
Fixed commit c7189317c2cfe897a3077d80c41489dd2d02114f, path
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md.
SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.
paper_id=local-C140; theorem_id=Lemmas 5.1-5.2; arXiv_id=not applicable.

The actual C140 response and acceptance at
fd8d23eb97c6070b1a60b23fe233238d9f388389 were read as separate evidence;
they cover the axial prolate theorem only. Its axial field estimates and
line-segment deletion argument are not used as triaxial/oblate estimates.
C142 pays every curve hypothesis anew from its own full field and retains
both current phase corrections before each same-line restriction.

## D4. Local analytic sets and actual physical wall

Complete used analytic-set statement: a proper common holomorphic zero set
in a complex surface has a closed pure one-dimensional part and isolated
points. It has finitely many nonconstant local parametrizations after finite
power substitutions, and its connected curve components are closed analytic.
The root-polynomial, finite local monodromy and bounded-root-removal
construction is given in the source and restated in PROOF Lemma 6.1.
It entails no global properness or finite global sheet hypothesis.

Complete used physical facts: zero actual Dirichlet and Neumann traces on
an open one-sided smooth wall patch allow distributional zero extension;
elliptic regularity and the harmonic lift yield analyticity and zero
continuation, contradicting the same unit plane plus outgoing behavior.
Thus actual nonzero Neumann points are dense. A regular real analytic
zero surface containing a same-dimensional smooth wall agrees with it
locally. A compact embedded full boundary contained in a connected
reference surface equals that surface by tangent-space inclusion and
open/closed image; boundedness and nonemptiness then select its material
inside. C142 proves its two-real-parameter complexification, both rulings
and focal-disk accessibility separately in sections 7-8.

Source: data/c142.refs/C139_PROOF.md sections 2.2-2.5 and 3-6, read in full
for these uses; full DEPENDENCIES.md and actual response/acceptance read.
Fixed commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, path
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/PROOF.md.
SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
paper_id=local-C139; theorem_id=sections 2.2-2.5 and 3-6; arXiv_id=not applicable.

## D5. Exact sphere/prolate reuse and absence of a hidden C136 import

PROOF section 9 gives the complete exact C139 B_all and C141 T_pro_all
statements in their original sphere/prolate scopes. Their bound actual
correct responses are available and separately hashed. C139's historical
proof refers to C138/C059; those older bytes are not staged here and are
not claimed to have been read. Section 9.3 supplies a direct complete
sphere interface using the actual fixed inverse, the explicit spherical
functions in D1, full-degree Taylor bounds, both Green layers, the already
proved curve theorem on arbitrarily small artificial cuts, and the exact
spherical energy exclusion. Thus no missing older source carries a step
of this manuscript. It proves precisely the old sphere scope, not new coverage.

Section 9.2 directly checks alpha=1 with its focal segment and identifies
lambda=Lambda_C141+q^2, beta=Lambda_C141-m^2, confirming the exact prolate
radial equation. No prolate m conservation or scalar equation is transferred
to strict triaxial axes. The current-coordinate full energy identity (8.1)
is derived here for arbitrary d. C136 is neither read nor used, and the
axial C048(A) is not silently widened. All high modes are eliminated only
after the second entire confocal zero wall has been established.

## D6. Candidate notes, public checks and remaining validation

MATH_NOTE.md and COORDINATOR_GREEN_KERNEL_001.md are author research, not
accepted premises. Their formulas are independently derived or checked
in PROOF sections 1-5; SOURCE_COUNTERCHECKS.md records the exact use.
The common Green radius, distance branch, both kernel signs, all required
source Sobolev bounds, actual single-mode identity and outgoing monodromy
are proved in the manuscript. Their constants depend on explicit kernels
and fixed real-domain norms, never on the unknown full continuation.

Public sources read: [DLMF 29.18(ii)](https://dlmf.nist.gov/29.18.ii) and
[DLMF 29.11](https://dlmf.nist.gov/29.11). They confirm the terminology of
Helmholtz separation and the Lamé wave equation; no quantitative theorem
from them is used. paper_id=DLMF29.18/DLMF29.11, theorem_id=not applicable,
arXiv_id=not applicable. No external research-paper theorem is imported.

Other foundational results are used with their hypotheses exposed in
PROOF: compact selfadjoint form/min-max theory, bounded compressed
resolvents, harmonic polynomial completeness, real linear ODE Volterra
construction, analytic ODE continuation and homotopy invariance, Gronwall,
Cauchy/identity/maximum principles, harmonic comparison and subharmonic
Liouville on the complex plane, fixed smooth trace/extension estimates,
constant-coefficient elliptic regularity and analytic continuation, and
real/complex implicit-function theorems. There is no formalization claim.

Memory initialization and theorem-search MCP calls were actually refused
and were not retried. Ordinary workspace persistence was explicitly
authorized. The sole author has dispatched no additional role, native
review, Horizon or GitHub write. Independent native verification remains
coordinator-owned and is not inferred from this author self-check.

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/DEPENDENCIES.md -->

## Exact archived source: sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md

Bytes: 19794; SHA256: 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md -->
# Reference-field identifiability criterion extracted from C142

This is structural reuse of the accepted main proof. It is a conditional theorem with explicit, reference-field hypotheses. It is not a new unconditional nonellipsoid uniqueness theorem and is not used as a premise of T_quartic_product. In particular condition C4 below remains a separate whole-coordinate-layer exclusion; it must be certified independently.

## 1. Objects and independently inspectable hypotheses

Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.

## 2. The compact-cut curve statement being reused

The exact carried analytic theorem is: if a closed connected pure one-dimensional analytic subset C of C_mu x (C_z\[-1,1]) has |z| bounded over every bounded mu disk and

    |Im(q_*(mu-1)z)|<=L(1+|mu|),
    q_*>0, r0>=4, L>=q_* r0,

then the presence of a point with real z>1 implies z is constant on C. This requires no proper projection, finite global sheet number, radial graph, removable cut endpoint or field value on the cut. The local analytic-set fact used with it is that a proper common holomorphic zero set in a complex surface has a closed pure curve part, with finitely many local parametrized branches, and its connected curve components are closed analytic. This is local finiteness, not a finite global covering.

Exact sources: C140_PROOF.md Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f, SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0; the local analytic-set construction is C139_PROOF.md section 2.2, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. Full statements and paths are in DEPENDENCIES.md. paper_id values are local-C140 and local-C139, theorem_id values are the indicated sections, arXiv_id not applicable. Both carrying arguments were read. The full curve proof is also reconstructed in accepted C142 PROOF.md Lemma 6.1, SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.

Its key end control is explicit: compact closure over a bounded base disk adds points only on [-1,1]. On |mu-1|<=R the function tanh(pi q_*(mu-1)z/[8L(R+2)])/(mu-1) has base-circle bound 1/R and nonzero-end bound pi q_*/[4L(R+2)]<=1/R. Compact maximum comparison yields a global bound on |z|. The floored fiber envelope log max(1,sup_fiber |z|) is upper semicontinuous, subharmonic and bounded above; its positive constant value is attained, giving constant z by the analytic-branch maximum principle and connectedness. The segment is not silently deleted.

For sigma>0, replace z by z/sigma and q_* by q sigma, enlarging L if necessary. For sigma=0, a germ through any positive b may be restricted to Omega_h for any 0<h<b; apply the same rescaling to that component. Its constant-z conclusion is a local conclusion for the original germ. This uses no trace on an artificial cut.

## 3. Proof that C0-C4 imply the original reference identifiability

First pay the curve hypotheses from the full field. At a simultaneous W=W^sharp=0 put g=Phi-qz. Exactly

    exp(ig)=A, exp(-ig)=A^sharp,
    |z| exp(|Im g|)<=C exp(B(1+||omega||))                 (3.1)

when |z|>=Z. Dropping the exponential bounds |z| on every bounded angular subset of the common-zero set. Taking logarithms and using (C2b) gives

    |Im(qz(v.omega-1))|<=L0(1+||omega||)                  (3.2)

there, for a specified finite L0 obtained from log C,B,C_Phi. For |z|<Z, the direct bound qZ(1+||omega||) pays (3.2) after increasing L0. Thus it holds on the full common-zero set.

The vectors ell_+,ell_- satisfy omega0.ell=ell.ell=0 and span the complex angular tangent plane; hence the displayed affine lines lie in Q. Since v is real, v.ell=0 would give both v.u1=v.u2=0, forcing omega0=+/-v. This proves the nonzero denominators in C3. On either line, v.omega=mu and its norm grows at most linearly in |mu|. Equations (3.1)-(3.2) therefore supply local radial boundedness and the precise phase inequality in section 2, with a finite line-dependent L. The same-line common zero set is proper: at omega0 real and z sufficiently large positive, |exp(iPhi)|=1 while |S|=O(1/z) by C2a. The common set cannot be the entire complex surface. Its curve component containing any given common germ is consequently a closed analytic curve, to which section 2 applies. Every such germ through positive real z>sigma has constant z.

Now fix ANY TASK-defined CB competitor D with equal COMPLETE COMPLEX far field at the original k,d. Let G_D=R^3\closure(D), M=partial D, and let O_infinity be the unbounded component of G_D\Sigma. It is unique because the complement of a sufficiently large ball is connected and lies there. Define

    A_acc={x in M\Sigma: some sufficiently small whole connected
            exterior wall half-chart at x lies in O_infinity}.  (3.3)

This set is nonempty and relatively clopen in M\Sigma. For openness shrink a wall chart. For relative closedness, a chart at a limit point off Sigma avoids Sigma and has connected exterior half; it intersects an accessible nearby collar, hence lies in the same component. For nonemptiness let n be a unit normal to a plane containing Sigma. The nonempty open material D has a point off that plane. Choose one sign of n so the maximum height h of closure(D) above that plane is positive. At a maximizing wall point x_*, the ray x_*+t n, t>0, is outside closure(D), stays at positive height, avoids Sigma and reaches infinity. Its initial part meets the exterior half-chart, whose connectedness gives accessibility. No assertion that G_D\Sigma is connected is made.

The fixed physical Rellich theorem and unique continuation give U_D=U_tilde only on O_infinity: they agree outside a large ball by equal far fields and both solve Helmholtz on this component. At an accessible wall chart, C1 continues U_tilde across the chart while U_D is its actual smooth exterior restriction. Therefore their actual traces give

    U_tilde=0,  grad U_tilde=(partial_nu U_D)nu_D on A_acc.  (3.4)

Actual nonzero-Neumann points are open dense on every wall patch. If both Dirichlet and Neumann traces vanished on a nonempty patch, extending U_D by zero through that patch would have no interface terms in the distributional Helmholtz equation. Interior elliptic regularity and the harmonic lift exp(kt)U_D make that extension analytic; zero continuation then forces U_D=0 throughout connected G_D, contradicting p+O(1/r), |p|=1. This uses the actual fluid and does not assume analyticity of M. Moreover omega=+/-v describes two one-dimensional coordinate curves off Sigma, whose union cannot contain a two-dimensional wall patch. Thus regular accessible points with nonzero Neumann trace and omega!=+/-v are dense in A_acc.

At such a point the invertible real coordinate map gives dW as a nonzero complex scalar times a real conormal. Choose a constant phase so Re(exp(-i theta)W) has nonzero real gradient. Its real analytic zero surface contains the smooth wall and has the same dimension; their local implicit graphs agree. The wall is therefore locally real analytic as a consequence. Complexify BOTH real wall parameters. The identity theorem in each variable gives W=W^sharp=0 on the resulting smooth complex hypersurface, and dW!=0 makes this exactly the local hypersurface {W=0}. This proves legal complex slicing of the actual wall.

If W_z=0, one of ell_+,ell_- has nonzero angular derivative. On that same line the implicit equation W=0 has a graph mu=psi(z), with nonconstant z, contained in the full common hypersurface. This contradicts the constant-radius common-germ conclusion. Thus W_z!=0. Each of the two lines now gives a local graph z=psi_+(mu) or z=psi_-(mu); each is common-zero and constant-radius. Their derivatives show d_omega W=0. On a small connected regular accessible real wall patch, dW=W_z dz=0 along the wall, so z=b is constant. Its angular projection is an open sphere patch; real analytic identity on connected S^2 gives W(b,.)=0 on the ENTIRE layer. Only now is C4 invoked: it forces b=b0. Density gives

    A_acc subset partial K.                               (3.5)

Finally dist(partial K,Sigma)>0 implies that the closure of A_acc in M cannot approach Sigma. Its relative closedness from (3.3) becomes closedness in all M. It is also nonempty and open in M; the original connectedness of M gives A_acc=M. Thus M subset partial K. Between these two-dimensional smooth surfaces the inclusion has invertible tangent derivative, so its image is open; compactness makes it closed. The connected reference surface is therefore the entire M. Since R^3\partial K is the disjoint union of connected K and connected unbounded G_K, and D has that same full boundary, D has open-and-closed intersection with each. Boundedness excludes G_K, and nonemptiness forces K. Hence D=K.

This proof compares no hidden fluid component, assumes no competitor inclusion of Sigma, and uses positive distance only AFTER the actual accessible-wall containment (3.5).

## 4. How ellipsoids pay the hypotheses; what is not a criterion premise

For nonround ellipsoids the accepted C142 coordinates have sigma=1,

    X=c+f diag(z,sqrt(z^2-alpha),sqrt(z^2-1))omega,
    q=kf, 0<=alpha<=1, b0=a1/f.

At 0<=alpha<1, Sigma is the actual planar focal disk; at alpha=1 it is the focal segment. At alpha=0 the middle square root is exactly z and the oblate endpoint is paid directly. These facts certify C0. A sphere uses sigma=0, Sigma={c}, X=c+a z omega. Sphere and prolate are historical C139/C141 coverage, not new extension outcomes.

Exact A/B commutation, including first-order terms, is a TOOL producing the complete joint L2 basis and radial equations in this example. It is not a hypothesis of the criterion. Finite spherical-degree bandwidth is a TOOL proving the full high/low spectral leakage, entire angular growth and factorial coefficients of this one plane. It is not a hypothesis either. The real outgoing radial construction, fixed-wall inverse and both Green layers give actual modal identities, source bounds, a common infinity radius and single-valued monodromy. The all-degree sums with multiplicities and fixed derivative tails then pay C1 and C2a. Formal separation alone pays neither.

For C2b the actual phase is

    Phi=q[z d1 omega1+sqrt(z^2-alpha)d2 omega2
                         +sqrt(z^2-1)d3 omega3],
    Phi-qz d.omega=q d2(sqrt(z^2-alpha)-z)omega2
                         +q d3(sqrt(z^2-1)-z)omega3.

Both nonzero corrections are retained; their norm is bounded by q||omega||. At alpha=0 only the middle correction vanishes. In all cases v is the original direction expressed in the frame. The two full reflections and both ruling directions pay C3.

The SEPARATE test of C4 is the full current-coordinate energy identity, accepted C142 Lemma 8.1, not a slogan about no second wall. If two whole layers at 1<a0<b1 have zero trace, project the complete W onto its complete joint basis Y_j. With P=(z^2-alpha)(z^2-1), S=sqrt(P), joint eigenvalues 0<=beta_j<=lambda_j, every coefficient r_j obeys

    (S r_j')'+(q^2 z^4-lambda_j z^2+beta_j)r_j/S=0,
    r_j(a0)=r_j(b1)=0,
    integral S|r_j'|^2+integral (lambda_j z^2-beta_j)|r_j|^2/S
                              =q^2 integral z^4|r_j|^2/S.  (4.1)

For lambda_j>q^2 b1^4/(a0^2-1), (4.1) forces r_j=0 exactly. Compact resolvent, with all multiplicities, leaves finitely many modes. Each remaining real radial equation, after v_j=P^(1/4)r_j, has the form v_j''+(q^2+V_j)v_j=0 with real V_j=O_j(z^(-2)). Its energy obeys |E_j'|<=|V_j|E_j/q, so r_j=O(1/z). The finite continued field is therefore O(1/r) on the actual smaller-layer exterior. It agrees on the open shell with the original reference continuation, so ordinary unique continuation there makes it equal at infinity, contradicting the coefficient-one plane plus outgoing response. This exact elimination occurs ONLY after the second ENTIRE layer has been proved; it is no finite-mode approximation. It certifies C4 independently of the curve argument. For a sphere the same identity is integral z^2|r_nm'|^2+n(n+1)integral|r_nm|^2=q^2 integral z^2|r_nm|^2, with threshold n(n+1)>q^2 b1^2.

An alternative reference could certify C4 by another exact integral or geometric argument. Until supplied, C4 remains visible and open for that reference. The criterion has eliminated a requirement to use A/B or a particular separated construction, but has not eliminated the full-field hypotheses those tools establish.

## 5. Relation to the single quartic probe and exact limits

The equal-axis quartic reference is admissible and nonellipsoidal, but spherical coordinates do not make its boundary a single constant layer: r(theta) varies by (2.1) in PROOF.md. Accordingly this probe is not simply an instance of C0-C4 with an unproved label. The new obstruction directly tests the analytically natural whole-quadric product continuation of its ORIGINAL field in those coordinates. It disproves that specific continuation premise even without demanding the stronger all-Q linear growth of C2a. It does not assert that every other coordinate system or angle-cut/branched domain fails.

There is no unconditional new CB reference class from this criterion extraction. The exact missing generalization is a replacement, proved continuation and growth/slicing mechanism for the actual nonellipsoid field, together with an independent whole-layer or other global wall exclusion and accessible-boundary closure. The current single probe supplies a concrete obstruction to one specified continuation route, rather than relabeling those missing inputs.

# conditional theorem T_reference_criterion

## statement

For any reference CB obstacle K, any original real k>0 and real unit direction d with coefficient-one plane exp(ik d.x), if the independently specified reference geometry and actual-field conditions C0-C4 above hold, then equality of the COMPLETE COMPLEX far fields between K and ANY TASK-defined smooth CB competitor D at that same k,d implies D=K. No nesting, exceptional-set inclusion, symmetry, analyticity, convexity, star shape, smallness, spectral simplicity or direction restriction is imposed on D. Condition C4 is an explicitly separate whole-coordinate-layer hypothesis requiring its own certificate. No unconditional nonellipsoid instance is asserted.

## proof

Section 3 proves this statement using the fully stated compact-cut theorem in section 2 and the fixed physical exterior foundation. Section 4 specifies how the frozen ellipsoid proof certifies every hypothesis and which methods are only certification tools. The result is structural reuse; its independent review is part of the present extension packet, not inherited from the main acceptance label.

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md -->

## Exact archived source: sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json

Bytes: 3921; SHA256: caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json -->
{
  "verification_report": {
    "summary": "The submitted proof establishes T_ell for the full stated sound-soft scattering problem: every real k>0, fixed real incident direction, and ellipsoid reference, against every stipulated smooth CB competitor. Sequential verification found no critical errors or gaps. The same coefficient-one plane and complete complex far field are retained, including interior resonances and all spectral multiplicities.\n\nSections 1–2 correctly derive the metric, volume, angular first-order terms, commutator and inequalities 0<=B<=A. Diagonalization on finite A-eigenspaces gives the complete joint basis. The full-degree compressed resolvents, parity argument, complex angular growth and factorial incident coefficients apply uniformly to every index; overlapping low clusters are retained.\n\nSections 3–5 correctly identify the real outgoing modes and their nonzero flux, then obtain normalized derivative and both physical source bounds from the independently justified fixed-domain inverse. Both Green-layer signs, the analytic distance branch and the common disk w0=1/[16(1+z0)] are valid. Real angular maximum evaluation yields the joint radial amplitude bound without circular continuation constants. The large-circle argument fixes the actual outgoing germ, and compact propagation supplies the complete normally convergent field and every fixed derivative tail. Radiation and boundary cancellation identify the actual incident-plus-scattered field. The full reflected field is defined before restriction, and both nonzero phase corrections are retained.\n\nSection 6 correctly pays the compact-cut curve theorem: local radial boundedness gives compact closures, all added segment ends retain their nonzero coordinate costs, and the tanh comparison gives a global radial bound. The floored envelope is upper semicontinuous and satisfies harmonic comparison; subharmonic Liouville and an attained maximum force constant radius on the connected curve. No proper projection or finite global sheet count is assumed. Both functions are restricted to the same quadric ruling.\n\nSections 7–8 compare fields only on O_infinity. The support ray and connected exterior wall charts prove accessible-wall nonemptiness and relative clopenness. Actual nonzero-Neumann points are dense. Two real wall parameters yield the full local common complex hypersurface; both ruling directions, including the W_z=0 contradiction, force a whole confocal zero wall. Only then does the full radial energy identity eliminate high modes and exclude a second radius. Accessible containment precedes the positive-distance and connected-boundary closure, which yields equality of the entire boundary and material.\n\nSection 9 treats oblate and prolate endpoints directly and supplies a complete sphere reconstruction, without an unavailable predecessor premise or a parameter limit. Sphere/prolate remain the historical scopes; strict triaxial and oblate are the new reference coverage. Material path-connectedness is harmless redundancy in the concluding argument.\n\nThe complete used C048 Appendix F, C140 compact-cut proof and relevant C139/C141 arguments were read and checked independently of historical verdicts. All 32 staged historical bindings match their declared byte counts and SHA-256 hashes; this is local identity, not fresh remote authentication. The staged C142 PROOF.md has SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353. The terminology checks agree with [DLMF 29.18(ii)](https://dlmf.nist.gov/29.18#ii) and [DLMF 29.11](https://dlmf.nist.gov/29.11); neither supplies a quantitative premise. No external-paper theorem requires arXiv retrieval. This verdict concerns T_ell only and asserts neither general two-nonellipsoid uniqueness nor formalization.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json -->

## Exact archived source: sources/consumer_original/sources/C142/ACCEPTANCE.json

Bytes: 1160; SHA256: 9b5ce1d12b1c2323698f700b59cc01cc2f6d5edb2d9e67df396f2f0962e7bdf7.

<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/ACCEPTANCE.json -->
{
  "at": "2026-10-15T18:00:39.766966+00:00",
  "theorem": "T_ell",
  "status": "RETHLAS_VERIFIED",
  "native_verdict": "correct",
  "native_run_id": "20261015T174455Z_bf98fee39a42",
  "proof_sha256": "f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353",
  "proof_bytes": 68513,
  "statement_sha256": "bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5",
  "dependencies_sha256": "977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f",
  "request_sha256": "cc65e22c5894f42b836b9cd534ecc59fed58dbc4a9c3a9e96f552adfba3e7fba",
  "response_sha256": "caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421",
  "critical_errors": [],
  "gaps": [],
  "scope": "Arbitrary ellipsoid reference, arbitrary fixed real k>0 and unit d, same coefficient-one plane, against every TASK-defined smooth CB competitor. New coverage: strict triaxial and oblate. Sphere and prolate are historical coverage.",
  "general_two_nonellipsoid_CB": "UNRESOLVED",
  "Lean_status": "NOT_FORMALIZED",
  "novelty_world_first": "NOT_CLAIMED",
  "canonical_changed": false,
  "model_review_is_not_human_peer_review": true
}

<!-- END EXACT SOURCE sources/consumer_original/sources/C142/ACCEPTANCE.json -->


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its references using text-only reasoning, and write the verdict JSON to the specified run path.
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

 succeeded in 0ms:
# 当前最高方向与实际分工：原题反例3C＋唯一性3U

用户原话（2026-10-22）：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U：2026-10-21 20:38:10UTC／香港04:38:10；首C证明工人04:35:13先启动。** 当前23:03UTC核实六份研究；22:45控制已逐路线评估。a25唯一完整审核已于21:47:41UTC接受终结；当前0在途审核，六研究加main共7。未启动的审核容量保留到完整新对象就绪，不以片段填充。

**本授权明确替代下文历史UNIQUENESS_ONLY、只证明、禁止原题物理反例的human-closed及全研究N4/X2配置。** 原题固定k/d、系数一同一平面波、完整合法CB及全部复FF4不变。严格原题反例也是解决出口；旧分离材料、自由入射、有限模态或辅助引理反例均不充数。模型/当前账户、单审核、不得外发或接管其它项目/C158保留。U侧继续N两份额、X一份额。

| 份额 | 当前实际角色 | 具体问题、历史复用与非重复边界 | 实际交接 |
|---|---|---|---|
| C1 | stage11n，running round27 | 不等正端口＋六真实affine腔壁调谐：完整相对辐射列、actual ReZ精确root、原load/Gram及整外壁入口 | 22:18:25UTC前完整TASK assign/cmp/start；n26完整221545Z自然报告已读，不再扫描C4旧band |
| C2 | sub56，PID1180452 | 完整物理关联端口场的剩余non-spherical整零壁seed：compact系数/全部核/真实相位约束 | 22:49UTC前新原生TASK生效；旧整壁筛查自然结束/main全卡与最终log已读；不重复sphere或AP |
| C3 | sub57，PID1191234 | 实际六正通道体的全内壁实函数控制：能否供应完整外壁相位的无限维方向及真实空间/衰减预算 | 22:57:26UTC新原生TASK；旧正宽连接体完整卡自然完成/main已全读，无actual module；复用R019实函数逆，不重复C1 AP/C2根 |
| U1 | stage11a，实际running round28 | 完整oblate全fiber整包审核准备；原F/C/Z/O完整保留，最终whole版本/来源绑定 | 23:03UTC前新TASK assign/cmp/start确认；a27完整225833Z报告main全读；release=false，尚无fact_submit |
| U2 | sub55，PID1187342 | 最终a27全版本、233行新组合与完整publication独立审读；此前亲读F/C/Z/O按字节复用 | 22:56:40UTC新原生TASK；完整consumer卡自然完成/main全读，不认证未来版本 |
| U3 | sub58，PID1187374 | 定向C089–C092实际原源正面机制/原审，选一承重证明补当前exceptionalX源缺口 | 22:56:40UTC新原生TASK；globalcontinuation全卡自然完成/main全读，域和物理分支不免费识别 |

**最新接受536348d713ad1b11，共59项接受事实。** 对每固定k,d,c,f,xi0，轴向prolate有预选有限Q_S强解析邻域，每个known D_g对全部原题CB的完整fiber单点；未知B不附加几何/预算。实际全m延拓及任意竞争体消费者内部完整支付。不是全C1小解析墙、任意照射或一般CB。C029/C043/C137/C139/C140/C142既有信用保留。main全native S、实际correct/0/0、绑定及214952Z报告已读，未冒称全P；getter内嵌标题截断不等于graph漏写，完整原P/graph保全。9c6765dbbdd8695f的泛型X仍按原范围，N两向及例外X一般仍OPEN。

C侧n26一次26秒defaultcompute没有credible完整返回，1782/2048采样纤维无signchange且partialroot第二相位仍大；未付actual误差，非严格排除；shiftedgrid是原grid子集，报告已纠正。sub57新ADVICE排所选|delta|≤K sqrt(g*)奇形变整壁匹配；sub56相对孔径O(h)机制与固定闭腔实失谐分开。新n27恢复原C050六真实调谐，C2检验leading fullwall，C3有限源无新seed，已转有限正宽连接体；其两个子类排除仅advice。没有原题反例，全部新派工先读自然报告。

22:15:31到期宏审/控制在自然工具边界执行，当前完成全局评估及个别分配；22:45:31控制已完成；下次control23:15:31、macro2026-10-22 02:15:31UTC，原锚不重置。连续Goal未完结，旧Goal文字中的UNIQUENESS_ONLY已被人类新授权覆盖；不另建Goal。下文按原时点保留。完整执行见HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md；共享综合GMf4c9bf1d7f41ad7b。

23:03自然接续：完整oblate作者稿GM6dae08c60ebb944a（S821/P5206）已经自然发布并readback；main全最终S_THEOREM68、新P_INTEGRATION233、RESULT及225833Z报告已读。正容量零体积核心的独立H1预算→参考jump→固定height→薄core→全shell/tube→最终阈值在新组合中支付。F全域Green拼接覆盖ell超出有限矩形的部分。当前仅作者完整，非接受；单次gate准备不增加数学角色。C1指数相对AP及C2完整非球根均仍未付，C3补真正无限维内壁相位方向；X上一轮延拓未给独立原源约束。共享接续GM97bdae1cb2291be1。

---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "sed -n '1,470p' ../fact_graph/facts/f0504a2b98a31670.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: f0504a2b98a31670
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, 788781237016f43a]
glossary_introduces: {}
external_refs: [{"key": "C142_reviewed_analytic_input", "authors": ["Historical C142 project manuscript; fixed source and review identity"], "title": "Reference-field identifiability criterion extracted from C142", "arxiv": null, "year": 2026, "cited_for": "Exact reviewed analytic input to the entire internal stage11b8 proof. C0–C4, whole-product holomorphy, full-angle estimates, both legitimate rulings, and independent C4 retained.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "original_review_run": "20261015T183053Z_461eca6eceb8", "paper_id": "local-C142", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md", "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "status_boundary": "Original reviewed external input; not a native acceptance of the new b8 bridge or the present integrated consumer.", "theorem_id": "TRANSFERABLE_CRITERION.md §2 compact-cut theorem and local complex-surface analytic-set input; §3 sliced-germ consequence"}]
---

## statement
# One reference, its actual response neighborhoods, and full FF4 fibers

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is one complete conditional theorem proposed
for a later whole review. The internal n19 response/continuity and b8
C142 arguments are fully reproduced and are not native predecessors.
The direct accepted inputs, at the scopes specified in the proof, are
4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, and
788781237016f43a. No fact_submit is authorized in this round.

## Fixed physical definitions

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacle.
Keep the incident field \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. For \(r>0,c\in\mathbb R^3\), write
\(B_r(c)=\{x:|x-c|<r\}\), \(B_r=B_r(0)\),
\(C\triangle A=(C\setminus A)\cup(A\setminus C)\), and \(|H|\) for
three-dimensional Lebesgue measure. The notation \(K_*\Subset V\)
means that \(K_*\) is a compact subset of the open set \(V\).

An admissible obstacle \(C\) is a nonempty bounded open subset of
\(\mathbb R^3\) with complete compact embedded one-sided
\(C^\infty\) boundary and connected complete exterior
\(G_C=\mathbb R^3\setminus\overline C\). One-sided means that the
material and exterior occupy opposite sides of a smooth graph in
each wall chart. A legal CB obstacle is admissible and additionally
has path-connected material and connected complete boundary.
No genus restriction is imposed.

For every admissible \(C\), \(U_C=p+s_C\) denotes the actual
sound-soft total field on all of \(G_C\):
\[
 (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,\qquad
 (\partial_r-ik)s_C(r\omega)=o(r^{-1})
\]
uniformly for \(\omega\in\mathbb S^2\). The fields are locally \(H^1\)
up to their own smooth walls. The complete complex FF4 data use
\[
 s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
\]
Let \(u_C\in H^1_{\rm loc}(\mathbb R^3;\mathbb C)\) be extension of
\(U_C\) by zero in the material \(C\). This extension is not asserted
to solve the homogeneous equation through the wall. Every \(H^1(B_L)\)
norm below includes the whole function and all three weak first
derivatives on the entire ball, including both materials.
For bounded open \(O\), \(H^1_0(O)\) is the \(H^1\)-closure of
\(C_c^\infty(O)\).

For legal \(D\), define
\[
 \mathcal F_{k,d}(D)=
 \{B:\ B\text{ is any legal CB obstacle and }
       F_B(\omega;d,k)=F_D(\omega;d,k)\ \forall\omega\in\mathbb S^2\}.
\]
For such a matched pair, \(E(D,B)\) is the unbounded component of
\(G_D\cap G_B\), and
\[
 O_D=G_D\setminus\overline{E(D,B)}.
\]
This is the complete known-side filled open region, including every
hidden common-fluid component. No initial enclosing ball, response
norm, distance, size, curvature, topology, or nesting constraint is
imposed on a fiber member \(B\).

Fix a smooth admissible reference \(A_0\), an enclosing radius \(R>0\)
with \(\overline{A_0}\subset B_R\), and write
\[
 G_0=G_{A_0},\quad U_0=U_{A_0},\quad u_0=u_{A_0},\quad
 Z_0=\{x\in G_0:U_0(x)=0\},\quad \mathcal O_0=G_0\setminus Z_0.
\]
The following condition is imposed only in the theorem parts that
explicitly name it:
\[
 \text{every complete connected component of }\mathcal O_0
       \text{ is unbounded}.                              \tag{W}
\]
It is independent of admissibility and is not inferred merely from
connectedness of \(G_0\). No simplicity or regular-gradient condition
on \(Z_0\) is imposed. In particular part 0 below assumes neither
(W) nor any other condition on the reference nonzero set.

For \(R<S<L\), let \(\mathfrak D_S\) be the smooth ambient
diffeomorphisms \(\Phi:\mathbb R^3\to\mathbb R^3\) equal to the
identity outside \(B_S\), and set
\[
 t(\Phi)=\sup_{\mathbb R^3}|\Phi(x)-x|
          +\sup_{\mathbb R^3}\|D\Phi(x)-I\|_{\rm op}.
\]
Only this \(C^1\) size will be bounded. Each map is smooth to keep
its image in the original smooth class; there is no uniform bound
on any derivative of order at least two.

For compact \(K_*\subset\mathbb R^3\), fix
\[
 \operatorname{cap}_N(K_*)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K_*}}
       \int_{\mathbb R^3}|\nabla\eta|^2 .
\]
For bounded smooth \(C\), \(\lambda_2(C)\) is the second real
Dirichlet eigenvalue on \(H^1_0(C;\mathbb R)\), counted with
multiplicity.

A smooth embedded wall has a real analytic hypersurface germ at
\(x_0\) if some ambient neighborhood \(V\) admits a real analytic
real-valued \(f\) with \(df(x_0)\ne0\) and
\(\partial D\cap V=\{x\in V:f(x)=0\}\), after shrinking \(V\).
The additional known-wall condition is
\[
 \exists x_0\in\partial D:\quad
 \partial D\text{ has no real analytic embedded hypersurface germ
 at }x_0.                                                \tag{NA}
\]
It is a condition on the actual known \(D\), not on a
parametrization, \(A_0\), or the unknown \(B\). It does not require
the chosen point to be a regular zero of a physical field.

## Exact optional C142 reference input

For this input \(K=A_0\) is required to be legal CB. The following
entire C0–C4 block is unchanged from the original reviewed
TRANSFERABLE_CRITERION.md §1, fixed commit
f4788f132341cad3e94de5e98ab789add29b72bb, SHA-256
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7,
paper_id local-C142, theorem_id T_reference_criterion.

All notation inside this block is local to it and the reproduced
b8 proof. In particular its holomorphic \(W\) is not condition (W),
its holomorphic phase \(\Phi\) is not an ambient diffeomorphism,
its \(B\) is a growth constant rather than a competitor, and its
\(S,A,Z\) are not a support radius, reference material, or physical
zero set. Its section references mean the original criterion,
preserved in sources/C142/TRANSFERABLE_CRITERION.md.

<!-- BEGIN VERBATIM C142 C0-C4 -->
Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.
<!-- END VERBATIM C142 C0-C4 -->

The external analytic statements used with this input are precisely
the following reviewed C142 §2 statements. If \(\mathcal C\) is a
closed connected pure one-dimensional complex analytic subset of
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)
coordinate is bounded over every bounded \(\mu\)-disk, and
\[
 |\operatorname{Im}(q_*(\mu-1)z)|\le L_*(1+|\mu|),\qquad
 q_*>0,\quad r_*\ge4,\quad L_*\ge q_*r_*,
\]
then a point of \(\mathcal C\) with real \(z>1\) forces \(z\)
to be constant on \(\mathcal C\). No proper projection, finite
global sheet count, radial graph, removable cut endpoint, or trace
on the cut is assumed. The accompanying local analytic-set statement
is that a proper common holomorphic zero set in a complex surface
has a closed pure curve part, finitely many local parametrized
branches, and closed analytic connected curve components.
These are two-complex-dimensional surface statements.

The complete source identifiers and their actual same-line
specialization are stated in PROOF Part C §1. The carrying source
identities are C140_PROOF.md Lemmas 5.1–5.2 at commit
c7189317c2cfe897a3077d80c41489dd2d02114f and C139_PROOF.md §2.2
at commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
The reviewed historical input is retained explicitly; it is not a
native acceptance of the new C142 weak-reference bridge.
C0–C4 are not certified here for any new geometry.

For the C142 conclusion below, let
\(Z_K=\{x\in G_K:U_K(x)=0\}\), \(O_K=G_K\setminus Z_K\).
A complete-component fragment means a union \(M\) of complete
connected components of \(O_K\) and a function
\(w\in H^1(\mathbb R^3;\mathbb C)\) of compact essential support,
vanishing almost everywhere in \(K\), with
\[
 w=\mathbf1_MU_K,\qquad
 \nabla w=\mathbf1_M\nabla U_K
       \quad\text{almost everywhere on the entire }G_K.    \tag{CF}
\]
Here \(\mathcal H^2\) below denotes two-dimensional Hausdorff measure.

## Exact optional sphere input

Fix \(a>0\), \(c\in\mathbb R^3\), and
\(\overline{B_a(c)}\subset B_R\). Put \(A=ka\),
\(t(x)=k|x-c|\), and \(\mu(x)=(x-c)\cdot d/|x-c|\).
Let \(j_\ell,y_\ell\) be spherical Bessel functions,
\(h_\ell^{(1)}=j_\ell+i y_\ell\), and \(P_\ell\) the Legendre
polynomial with \(P_\ell(1)=1\). Define the full series
\[
 W_A(t,\mu)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
 \left[j_\ell(t)-
       \frac{j_\ell(A)}{h_\ell^{(1)}(A)}h_\ell^{(1)}(t)\right]
 P_\ell(\mu).
\]

**P1.** For every \(A>0\), this has the C139 holomorphic realization
on \(\mathbb C^*\times\mathbb C\), where
\(\mathbb C^*=\mathbb C\setminus\{0\}\). The full series and every
finite derivative converge on compact punctured real sets.
\(\widetilde U_0(x)=e^{ikd\cdot c}W_A(t(x),\mu(x))\) is real
analytic on \(\mathbb R^3\setminus\{c\}\), solves Helmholtz there,
is invariant under rotations about \(c+\mathbb R d\), and agrees
with the actual ball field on \(G_0\). It is
\(p+O(|x-c|^{-1})\) uniformly in real directions at infinity.
The full reflected holomorphic function is
\(W_A^\sharp(t,\mu)=\overline{W_A(\overline t,\overline\mu)}\).

**P2.** For every \(A>0\), any nonconstant holomorphic disk germ
\(\gamma:(\Delta,0)\to\mathbb C^*\times\mathbb C\) with
\[
 W_A\circ\gamma=W_A^\sharp\circ\gamma=0,\qquad
 t(\gamma(0))=b\in(0,\infty)
\]
satisfies \(b=A\). The disk \(\Delta\) is a neighborhood of zero
in \(\mathbb C\); ramified germs are allowed. There is no upper
bound on \(b\), center-location hypothesis, or competitor-wall
hypothesis.


These are the same complete P1/P2 hypotheses of accepted
788781237016f43a, part 3, from the C139 source at commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df. The sphere application
consumes that accepted conclusion directly. It does not construct a
new series or derive P1/P2 from arbitrary admissibility.

## The integrated conditional theorem

**0. Pure forward geometric continuity, with no (W) hypothesis.**
For every fixed admissible \(A_0,k,d\) and every fixed
\(0<R<S<L<\infty\) with \(\overline{A_0}\subset B_R\), for every
\(\eta_H,\eta_V>0\) there exists
\[
 \delta=\delta(A_0,k,d,R,S,L,\eta_H,\eta_V)>0
\]
such that every \(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta\)
has \(D=\Phi(A_0)\) admissible, \(\overline D\subset B_R\), and
\[
 \|u_D-u_0\|_{H^1(B_L)}<\eta_H,\qquad
 |D\triangle A_0|<\eta_V.                                 \tag{F0}
\]
The two fields are the actual same-\(p\), material-zero extensions.
This part assumes no matching obstacle, no wall nonanalyticity,
no capacity condition, and no reference nonzero-set hypothesis.
It asserts qualitative Eulerian \(H^1\) continuity, without an
Eulerian linear rate or composition-operator norm convergence.
If \(A_0\) is legal CB then every such image is legal CB and has
the reference's ambient diffeomorphism type.

**1. Response and material-volume criterion under independent (W).**
For every fixed admissible \(A_0,k,d,R\) satisfying (W), and every
fixed \(L>R\), there exist
\(\varepsilon_H,\varepsilon_V>0\), depending only on
\(A_0,k,d,R,L\), such that every legal CB \(D\) with
\[
 \overline D\subset B_R,\qquad
 \|u_D-u_0\|_{H^1(B_L)}<\varepsilon_H,\qquad
 |D\triangle A_0|<\varepsilon_V                            \tag{R1}
\]
satisfies, for every \(B\in\mathcal F_{k,d}(D)\),
\[
 O_D=\varnothing,\qquad
 B\ne D\ \Longrightarrow\ \overline B\Subset D.             \tag{R2}
\]
The prescribed input ball \(B_L\) need not initially enclose the
competitor or the eventual confinement ball. The thresholds are
chosen before \(D\) and \(B\). The full hidden fluid is included
before the emptiness assertion.

**2. Two separate neighborhood realizations.**
If \(A_0\) is legal CB and satisfies (W), then for every
\(R<S<L\) as above there exists
\(\delta_*=\delta_*(A_0,k,d,R,S,L)>0\) such that all
\(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta_*\) have legal
\(D=\Phi(A_0)\) satisfying (R1), hence (R2) for every matching
legal \(B\). This follows by part 0 with the two tolerances from
part 1. The known \(D\) retains the reference topology; \(B\) has
no corresponding topological restriction.

Separately, for every admissible \(A_0,k,d,R\) satisfying (W),
part 1 (T1) of accepted 788781237016f43a supplies
\(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every legal
\(D\) with
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                  <\varepsilon_{\rm out}                  \tag{C2}
\]
satisfies (R2) for every \(B\in\mathcal F_{k,d}(D)\).
The capacity is that of the closed symmetric difference. This
alternative imposes no ambient-map representation of \(D\).
No assertion that ordinary \(C^1\) smallness implies (C2) is made,
and (C2) is not a premise of the forward or response proof.

**3. The inherited NA-point exit at the same thresholds.**
In any of the response neighborhood (R1), its \(C^1\) realization,
or the separate capacity neighborhood (C2), every actual known \(D\)
satisfying (NA) has
\[
                 \mathcal F_{k,d}(D)=\{D\}.               \tag{U3}
\]
No threshold is further decreased for this condition and no
\(\lambda_2\) or unknown-inner response bound is required.
Indeed the first assertion of conclusion 1 of accepted
9777c4cd61c4e2fd applies to the original strict pair with
inner \(B\), outer \(D\), and makes the entire outer wall analytic,
including critical zeros. Without (NA), the conclusions of
parts 1–2 leave the possibility of a strict smaller \(B\);
they do not claim such a competitor exists.

**4. Complete C142 reference-input application.**
For every fixed legal CB reference \(K\) satisfying exactly all
C0–C4 and the declared reviewed analytic input, its actual
\(Z_K\) has a countable cover by \(C^1\) images of compact real
intervals, \(\mathcal H^2(Z_K)=0\), and \(O_K\) is polygonally
path connected and contains the exterior of a sufficiently large
ball. Every fragment (CF) is zero. In particular \(K\) satisfies
(W).

Consequently, for every enclosing \(R\), every \(L>R\), and every
\(S\in(R,L)\), parts 1–3 apply with \(A_0=K\). There are fixed
positive \(\varepsilon_H,\varepsilon_V,\delta_*\), and the separate
accepted \(\varepsilon_{\rm out}\), with their displayed
dependencies, giving (R2) in the response, \(C^1\), and capacity
neighborhoods, and (U3) for the members \(D\) satisfying (NA).
There is no assertion of local finiteness or simple zeros, and no
new certificate for a reference outside C0–C4.

**5. Exact fixed-sphere application.**
For every fixed \(k,a>0,d,c,R\) with
\(\overline{B_a(c)}\subset B_R\), under precisely P1/P2, accepted
788781237016f43a part 3 supplies (W) for \(A_0=B_a(c)\).
Thus for every \(L>R\) and \(S\in(R,L)\) the response and \(C^1\)
conclusions of parts 1–3 hold, together with the separate accepted
capacity conclusion. Each threshold depends on this fixed sphere
and the stated radii. In each neighborhood (NA) belongs to the
actual known \(D\), even though its reference sphere is analytic.
No uniform radius in \(k,a\) is asserted. C139's exact-ball
all-frequency theorem keeps its existing attribution.

**6. Independent spectral alternative, only at its accepted capacity scope.**
For any admissible \(A_0,k,d,R\) satisfying (W) and
\(\lambda_2(A_0)>k^2\), part 2 (T2) of accepted
788781237016f43a supplies a possibly smaller
\(\varepsilon_{\rm full}(A_0,k,d,R)>0\) such that
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                   <\varepsilon_{\rm full}
 \quad\Longrightarrow\quad \mathcal F_{k,d}(D)=\{D\}
\]
for every legal CB \(D\), without (NA).
This applies in particular to a C142 or spherical reference meeting
that independent spectral hypothesis. No extension of this spectral
alternative to the new response or ordinary \(C^1\) neighborhoods
is claimed here.

All assertions keep the original fixed unit plane and complete
complex FF4 data. No general analytic-known-wall closure,
arbitrary-reference (W), density/genericity, new physical family,
or all-CB/SC uniqueness is concluded. C043's mass/mask/component
mechanisms and C137's single-body weak-form method retain their
historical credit; C029 already contains a particular \(C^3\)
near-\(B_{4/k}\) class against arbitrary competitors.

## proof
# Complete internal proof of the integrated theorem

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**

This proof establishes the theorem in STATEMENT.md as one conditional
object. The n19 response/C1 proposition (GM 0980325b7ca3aa84), b8 C142
bridge (GM 6805d74715ec3663), and a19 consumer (GM bc8c93b4005bab39)
are author-level sources. None is cited as a native predecessor;
the required mathematics is included here.

The direct native inputs are 4cd51a75ed22d09d part 1 and the hidden
decomposition of part 6; e069ec44db95bf21 parts 1–3;
9777c4cd61c4e2fd's first whole-outer-wall assertion in conclusion 1;
and 788781237016f43a at its unchanged T1/T2/T3 interfaces. The
standard static outgoing-form calculation also agrees with the
last fact's proof §1.2; no Mosco/capacity argument is used for part 0.

The proof order makes the logical separation explicit. Part F proves
the pure forward assertion for every admissible reference, with no
(W). Part R separately assumes (W) and proves the complete response
consumer, including confinement from the prescribed input ball,
hidden restrictions, original mass, full gradient, and complete
components. Part C contains all 509 lines of the b8 C142 bridge.
Part A applies these internal arguments and the unchanged accepted
capacity and wall results to the stated neighborhoods.

Equation numbers in Part F are the preserved n19 labels (29)–(42);
those in Part R are its labels (5)–(28). References within either
part are local unless a letter is given. Within the verbatim Part C,
all numbered sections and equations are its own; cite them as C §1,
C (1), and so on. Its local \(W,\Phi,B,S,A,Z,E,O\) retain their
original meanings and do not redefine the integrated theorem's
weak condition (W), ambient map, competitor, support radius, or
common exterior. Sesquilinear forms are linear in the first variable;
pairings stated without a conjugate are bilinear.

## Part F. Pure forward continuity without any nonzero-set hypothesis

Fix any smooth admissible \(A_0\), the actual original-\(p\) field
\(u_0\), and \(R<S<L\) as in part 0. In this part do not assume
(W), a matched pair, C142, sphere P1/P2, nonanalyticity, or any
interior/shell spectral gap. The following full argument is adapted
from n19 §6, whose original statement was inside a (W)-based context.
The present independent statement and proof are new explicit
interfaces, not a claim that n19 was already a W-free accepted theorem.

### F.1 The full fixed outgoing problem

On the prescribed ball let
\[
 H=H^1(B_L;\mathbb C),\qquad
 V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}

exec
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/536348d713ad1b11.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 536348d713ad1b11
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [f0504a2b98a31670]
glossary_introduces: {}
external_refs: [{"key": "NIST-DLMF-Ch30", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Chapter 30: Spheroidal Wave Functions", "arxiv": null, "year": 2026, "cited_for": "Convention check of 30.2.1, 30.3(i-ii), 30.13.1 and 30.13.3-11; weak form and uniform estimates are derived internally, not imported from fixed-m asymptotics.", "role": "primary_formula_crosscheck", "url": "https://dlmf.nist.gov/30.13", "version": "1.2.8, 2026-09-15"}, {"key": "DH24-scope-only", "authors": ["Jürgen Dölz", "Fernando Henríquez"], "title": "Parametric Shape Holomorphy of Boundary Integral Operators with Applications", "arxiv": "2305.19853v2", "year": 2024, "doi": "10.1137/23M1576451", "cited_for": "Scope comparison only: Proposition 2.5 and Corollaries 3.3, 4.8, 4.9 concern fixed-space parameter holomorphy and do not provide the spatial weighted estimate. Not a carrying premise.", "role": "scope_only_not_carrying"}, {"key": "C043_phase031_B", "authors": ["Historical C043 project manuscript"], "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness", "arxiv": null, "year": 2026, "cited_for": "Exact arbitrary-competitor uniqueness for an independently small absolute-capacity reference, applied to the whole B only after containment.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "local-C043", "theorem_id": "phase031 statement (B)"}, {"key": "C140_original", "authors": ["Historical C140 project manuscript"], "title": "Full axial prolate response and compact-segment common-curve rigidity", "arxiv": null, "year": 2026, "cited_for": "Exact all-mode reference continuation, all-complex-angle correlated phases, carrier radial constancy, and original whole-confocal-layer exclusion.", "commit": "c7189317c2cfe897a3077d80c41489dd2d02114f", "original_review_run": "20261015T114133Z_bedc304362fe", "paper_id": "local-C140", "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0", "theorem_id": "Lemmas 4.1–4.2, 5.1–5.3; C048(A) as applied at P607–617"}, {"key": "C142_exact_interface", "authors": ["Historical C142 project manuscript"], "title": "Reference-field identifiability criterion extracted from C142", "arxiv": null, "year": 2026, "cited_for": "Exact reference hypotheses certified before application of native f0504a2b98a31670 part4.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "paper_id": "local-C142", "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "theorem_id": "C0–C4 and section 2 declared analytic inputs"}, {"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "arxiv": null, "year": 2012, "cited_for": "Compact analytic fibers are finite; finite holomorphic projection gives the dimension bound; fixed side-boundary method reconstructed for perturbations.", "paper_id": "Demailly-CADG-2012-06-21", "theorem_id": "II-5.9; II-8.1(a); proof of II-8.2", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"}, {"key": "Denkowski2014", "authors": ["Maciej P. Denkowski"], "title": "A c-holomorphic effective Nullstellensatz with parameter", "arxiv": "1406.5310", "year": 2014, "cited_for": "Method source for the integral Hadamard division written and estimated directly; no parameter-space theorem is applied.", "grounding": "Exact Lemma2.1 Matlas result archived in this worker's round23 SEARCH_RECORD, copied into sources/HADAMARD_PRIOR_SEARCH_RECORD.json.", "paper_id": "arxiv:1406.5310v1", "theorem_id": "Lemma 2.1", "version": "v1"}, {"key": "C048_exact_A_source_supplement", "authors": ["Historical project authors; original exact source supplied"], "title": "Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion", "year": 2026, "cited_for": "Clause A with empty common outside obstacle; full Appendix F and sections 1-4 of P. Complete proof, request and actual original response supplied.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "original_prefix": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/", "proof_sha256": "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd"}, {"key": "C137_packet002_fixed_outgoing_foundation", "authors": ["Historical C137 project manuscript"], "title": "Complete outgoing sphere operator, fixed exterior inverse, and actual original-plane transparent load", "arxiv": null, "year": 2026, "cited_for": "Only real full outgoing foundation, fixed smooth real weak inverse and unchanged original load; all new confocal and weighted estimates remain internal.", "commit": "99e34bc1c748dda09f0130ed9220dc87be4813da", "paper_id": "local-C137", "proof_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38", "theorem_id": "packet002 Lemma 2 and first part of Lemma 6"}, {"key": "C139_original_local_analytic_and_Cauchy", "authors": ["Historical C139 project manuscript"], "title": "Exact original sphere proof: local finite analytic branches and physical Cauchy continuation mechanisms", "arxiv": null, "year": 2026, "cited_for": "Finite local parametrized analytic branches, closed pure curve components and actual-field Cauchy mechanism; no new sphere theorem or unproved transfer of sphere symmetry.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "paper_id": "local-C139", "proof_sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a", "theorem_id": "PROOF section 2.2 and local physical Cauchy argument"}]
---

## statement
# Strong analytic perturbed-prolate singleton full CB fibers

execution_backend: PHAROS. Worker stage11a, continuation round24.
Status: AUTHOR_UNVERIFIED complete unconditional candidate.
No fact_submit is authorized or made. This is not a verifier verdict.

The full weighted forward argument of stage11a round23 and the full
compact-core consumer of stage11r2b round24 are reproduced as internal
parts of this one proof. Neither is an accepted predecessor. The direct
native input is fact f0504a2b98a31670, parts 2 and 4, at its stated scope.
The exact originally reviewed C043 phase031(B), C137 packet002,
C140 reference-field and C142 criterion inputs retain their source
identities and original ranges. They are provided with the proof.

## Physical definitions

Fix k>0 and a real unit vector d in S^2 before any obstacle.
The only incident field is p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB obstacle A is a nonempty bounded open subset of R^3 with
path-connected material, a complete compact embedded one-sided C-infinity
connected boundary, and connected own exterior G_A=R^3\closure(A).
No genus restriction is imposed.

Let U_A=p+s_A be its actual sound-soft total field on its complete
exterior, solving (Delta+k^2)U_A=0 there and U_A=0 on its entire
boundary, with outgoing s_A. Use the full complex FF4 convention

    s_A(r theta)=exp(ikr) F_A(theta;d,k)/(4 pi r)+O(r^-2),
    theta in S^2.

For any such A define

    FIB_(k,d)(A)={B: B is any legal CB obstacle and
                    F_B(theta;d,k)=F_A(theta;d,k) for every theta in S^2}.

## Reference geometry and strong analytic neighborhood

Fix c in R^3, focal length f>0, and xi_0>1. For omega in S^2 write
eta=d·omega and omega_perp=omega-eta d, and set

    X(xi,omega)=c+f(sqrt(xi^2-1) omega_perp+xi eta d), xi>1,
    Sigma={c+s d: |s|<=f},
    xi(x)=(|x-c-fd|+|x-c+fd|)/(2f).

The square root in the real map is positive. For x outside Sigma, xi(x)>1
and the inverse angular coordinate is

    omega(x)=[x-c-(d·(x-c))d]/[f sqrt(xi(x)^2-1)]
                     +[d·(x-c)/(f xi(x))]d.

The reference ellipsoid is E={x:xi(x)<xi_0}. Its semiaxes are
f xi_0 and f sqrt(xi_0^2-1), with long axis parallel to the original d.

For S>0 define

    Q={omega in C^3: omega·omega=1},
    Q_S={omega in Q: |Im omega|<S},
    ||g||_S=sup_(Q_S)|g|.

The dot in Q is bilinear; complex norms are Hermitian Euclidean norms.
The closure of Q_S is taken in Q and is compact. Holomorphy near that
closure means holomorphy on an open neighborhood in the manifold Q.

Given g real on S^2 with xi_0+g(omega)>1, define the complete material

    D_g=Sigma union
        {x outside Sigma: 1<xi(x)<xi_0+g(omega(x))}.

## Proposed unconditional theorem

For every fixed k>0, d in S^2, c in R^3, f>0 and xi_0>1 there exist
finite S>0 and epsilon>0, chosen before g and before any competitor,
such that every g holomorphic near closure(Q_S), real on S^2, and
satisfying ||g||_S<epsilon defines a legal CB obstacle D_g with complete
boundary

    partial D_g={X(xi_0+g(omega),omega): omega in S^2},

and satisfies

                         FIB_(k,d)(D_g)={D_g}.

Equivalently, every original legal CB obstacle B with the same complete
complex FF4 data for this same coefficient-one p equals D_g.

The hypothesis places no extra analyticity, proximity, topology, size,
location, focal-segment containment, response norm, capacity, spectral
gap or nonresonance requirement on B. The actual whole-tube continuation
of U_(D_g) and its error bound are derived inside the proof, not assumed.
All constants may depend on all fixed reference and frequency data;
no uniformity over these parameters is asserted. The known-body class
is precisely the displayed strong analytic confocal graph neighborhood.
There is no conclusion here for arbitrary known-body topology, all
C^1-small analytic walls, or all CB pairs.

## proof
# Complete proof of the unconditional perturbed-prolate full-fiber candidate

execution_backend: PHAROS. Worker stage11a, round24. AUTHOR_UNVERIFIED.
The theorem proved here is exactly S.md; no forward continuation is an
external hypothesis of that theorem.

Part I reproduces the whole stage11a round23 forward statement and its
740-line proof byte for byte. Part II reproduces the whole stage11r2b
round24 consumer statement and its 1101-line proof byte for byte.
Their original status/scope sentences remain unchanged and apply
locally to those internal modules. In particular Part I's sentence
that it has no consumer and Part II's sentence that its forward input
is conditional do not replace the final theorem of this document.
Part III supplies that input and proves the integration without
inheriting a verdict from either module.

Authorship: stage11a authored the weighted forward module and this
integration; stage11r2b authored the compact-core consumer. Historical
C043/C137/C140/C142 inputs retain their original credit. The direct
native predecessor is f0504a2b98a31670, parts 2 and 4. The two GM IDs
are provenance, not accepted mathematical building blocks.

Notation is local within the verbatim modules. For the integration
the forward a_f=a equals the consumer f; their k,d,c,xi_0,X,Sigma,E
and g are identified physically in Part III. S is the angular input
width; L is a confocal level; mathsf R<mathsf S<mathsf L are physical
origin-centered radii. The consumer's P_g,Q_g are holomorphic
quotients, not the forward P(xi)=xi^2-1 or the quadric Q.
All section references within a verbatim module remain local to it.

The forward statement's phrase "full real joint basis" means a fixed
real-parameter orthonormal joint basis. As its proof explicitly writes,
the basis functions for m nonzero may be complex and satisfy
Z Psi_(n,m)=i m Psi_(n,m). No real-valued-basis assertion is used.

Unchanged source copies and original review bindings accompany
this proof under sources/forward and sources/consumer.
Supplemental exact C140 dependency originals, C142 actual review,
and the primary complex-analysis sources are also provided.
SOURCE_SCOPE.md records personal reading separately from supplied
bytes, source acceptance separately from new-author status, and
the access routes for the original repository.

## Part I. Complete internal forward argument

<!-- BEGIN VERBATIM FORWARD_STATEMENT -->
# Fixed deep analytic continuation near one prolate reference

execution_backend: PHAROS. Worker stage11a, continuation round 23.
AUTHOR_UNVERIFIED complete candidate. No fact_submit is authorized or made.
This is a forward extension theorem, not a uniqueness theorem.

Fix k>0, d in the real unit sphere S², c in R³, a_f>0, and xi_0>1.
For omega in S² put eta=omega·d, omega_perp=omega-eta d, and

    X(xi,omega)=c+a_f(sqrt(xi²-1) omega_perp+xi eta d), xi>1.

The square root here is positive. Let E be the bounded interior of the
complete ellipsoid X(xi_0,S²), and let

    Sigma={c+s d: |s|<=a_f}.

Fix, before any perturbation, 1<xi_*<xi_0<L, and the entire compact real shell

    K={X(xi,omega): xi_*<=xi<=L, omega in S²}.

For S>0 define the complex quadric neighborhood and its norm by

    Q_S={omega in C³: omega·omega=1, |Im omega|<S},
    ||g||_S=sup_(Q_S)|g|.

The dot in the equation of the quadric is bilinear; the norm of the imaginary
part is Euclidean. Define

    T_tau(K)={z in C³: inf_(x in K)|z-x|<tau}.

For a legal smooth obstacle D, write U_D=p+s_D for its sound-soft total
field in its own complete exterior G_D=R³\closure(D), with
p(x)=exp(ik d·x), coefficient exactly one, and outgoing s_D. The complete
far-field convention, where needed to identify the physical problem, is
s_D(r theta)=exp(ikr)F_D(theta;d,k)/(4 pi r)+O(r^-2).

Let H_0 denote the actual-reference continuation from the originally
reviewed C140: it is the continuation of U_E off Sigma. On the small complex
tube used below it is obtained with the positive real focal-distance
branches. Its identity is fixed by its equality to U_E on the exterior.

**Proposed theorem.** There exist finite S>0, tau>0, epsilon>0, and C<infinity,
depending only on the fixed data above, with the following property. Every
g holomorphic on a neighborhood of closure(Q_S), real on the real S²,
and satisfying ||g||_S<epsilon defines a legal known obstacle D_g whose
whole boundary is

    Gamma_g={X(xi_0+g(omega),omega): omega in S²}.

Here D_g is its bounded interior. Its material, entire boundary, and own
exterior are connected, and the boundary is smooth, embedded, and one-sided.
The actual total field for the same original p has a single-valued
holomorphic continuation H_g on the ENTIRE T_tau(K), satisfying

    (sum_(j=1)^3 partial_(z_j)^2+k²)H_g=0,
    sup_(T_tau(K)) |H_g-H_0| <= C ||g||_S.

Moreover H_g(x)=U_(D_g)(x) for every real x in G_(D_g) intersect T_tau(K).
Thus the conclusion is an actual field extension through the material
portion of a whole fixed shell, with a quantitative modulus.

All input domains and constants precede g and any unknown competitor.
No matching-data assertion, response analyticity norm, continuation premise,
capacity restriction, spectral nonresonance, auxiliary illumination, or
finite angular cutoff is assumed. No parameter-uniform bound over different
k, ellipsoids, or inner levels is asserted. The topology on g is the stated
strong confocal embedding norm, not merely analytic C¹ smallness of a
Euclidean normal graph.

The proof retains the full real joint basis of -Delta_(S²)+(ka_f)² eta²
and axial rotation, including all |m|<=n and every degeneracy. The precise
same-weight inverse and perturbation estimates are proved inside P.md.
They are internal steps of this one candidate, not separately verified facts.

Historical C137 supplies the real outgoing foundation at its exact reviewed
scope; C140 supplies the identity of H_0 and the spectral/propagation proof
methods. The full-m weighted estimates and perturbed extension here are new
author obligations and have no inherited verdict. The fixed-sphere
candidate from round 21 is methodological context only. No compact-core,
common-zero, inner-wall, full-fiber, or general CB conclusion is included.

<!-- END VERBATIM FORWARD_STATEMENT -->

<!-- BEGIN VERBATIM FORWARD_PROOF -->
# Proof of the proposed prolate forward extension theorem

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Round 23, stage11a.
All intermediate assertions below belong to this single proof attempt.

exec
/bin/bash -lc "rg -n -A 9 '"'^## Do not cite'"' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
76:## Do not cite / superseded
77-
78-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
79-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
80-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
81-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
82-
83-## 当前 main 已接收启动指令
84-
85-2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

codex
The cited fact `f0504a2b98a31670` matches the reproduced statement: parts 2 and 4 provide the nesting reduction only after their reference-field and ambient-map hypotheses are established. I’m checking those hypotheses, the weighted forward inverse, and the consumer’s common-zero argument.
exec
/bin/bash -lc "sed -n '330,435p' ../fact_graph/facts/f0504a2b98a31670.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

Separately, for every admissible \(A_0,k,d,R\) satisfying (W),
part 1 (T1) of accepted 788781237016f43a supplies
\(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every legal
\(D\) with
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                  <\varepsilon_{\rm out}                  \tag{C2}
\]
satisfies (R2) for every \(B\in\mathcal F_{k,d}(D)\).
The capacity is that of the closed symmetric difference. This
alternative imposes no ambient-map representation of \(D\).
No assertion that ordinary \(C^1\) smallness implies (C2) is made,
and (C2) is not a premise of the forward or response proof.

**3. The inherited NA-point exit at the same thresholds.**
In any of the response neighborhood (R1), its \(C^1\) realization,
or the separate capacity neighborhood (C2), every actual known \(D\)
satisfying (NA) has
\[
                 \mathcal F_{k,d}(D)=\{D\}.               \tag{U3}
\]
No threshold is further decreased for this condition and no
\(\lambda_2\) or unknown-inner response bound is required.
Indeed the first assertion of conclusion 1 of accepted
9777c4cd61c4e2fd applies to the original strict pair with
inner \(B\), outer \(D\), and makes the entire outer wall analytic,
including critical zeros. Without (NA), the conclusions of
parts 1–2 leave the possibility of a strict smaller \(B\);
they do not claim such a competitor exists.

**4. Complete C142 reference-input application.**
For every fixed legal CB reference \(K\) satisfying exactly all
C0–C4 and the declared reviewed analytic input, its actual
\(Z_K\) has a countable cover by \(C^1\) images of compact real
intervals, \(\mathcal H^2(Z_K)=0\), and \(O_K\) is polygonally
path connected and contains the exterior of a sufficiently large
ball. Every fragment (CF) is zero. In particular \(K\) satisfies
(W).

Consequently, for every enclosing \(R\), every \(L>R\), and every
\(S\in(R,L)\), parts 1–3 apply with \(A_0=K\). There are fixed
positive \(\varepsilon_H,\varepsilon_V,\delta_*\), and the separate
accepted \(\varepsilon_{\rm out}\), with their displayed
dependencies, giving (R2) in the response, \(C^1\), and capacity
neighborhoods, and (U3) for the members \(D\) satisfying (NA).
There is no assertion of local finiteness or simple zeros, and no
new certificate for a reference outside C0–C4.

**5. Exact fixed-sphere application.**
For every fixed \(k,a>0,d,c,R\) with
\(\overline{B_a(c)}\subset B_R\), under precisely P1/P2, accepted
788781237016f43a part 3 supplies (W) for \(A_0=B_a(c)\).
Thus for every \(L>R\) and \(S\in(R,L)\) the response and \(C^1\)
conclusions of parts 1–3 hold, together with the separate accepted
capacity conclusion. Each threshold depends on this fixed sphere
and the stated radii. In each neighborhood (NA) belongs to the
actual known \(D\), even though its reference sphere is analytic.
No uniform radius in \(k,a\) is asserted. C139's exact-ball
all-frequency theorem keeps its existing attribution.

**6. Independent spectral alternative, only at its accepted capacity scope.**
For any admissible \(A_0,k,d,R\) satisfying (W) and
\(\lambda_2(A_0)>k^2\), part 2 (T2) of accepted
788781237016f43a supplies a possibly smaller
\(\varepsilon_{\rm full}(A_0,k,d,R)>0\) such that
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                   <\varepsilon_{\rm full}
 \quad\Longrightarrow\quad \mathcal F_{k,d}(D)=\{D\}
\]
for every legal CB \(D\), without (NA).
This applies in particular to a C142 or spherical reference meeting
that independent spectral hypothesis. No extension of this spectral
alternative to the new response or ordinary \(C^1\) neighborhoods
is claimed here.

All assertions keep the original fixed unit plane and complete
complex FF4 data. No general analytic-known-wall closure,
arbitrary-reference (W), density/genericity, new physical family,
or all-CB/SC uniqueness is concluded. C043's mass/mask/component
mechanisms and C137's single-body weak-form method retain their
historical credit; C029 already contains a particular \(C^3\)
near-\(B_{4/k}\) class against arbitrary competitors.

## proof
# Complete internal proof of the integrated theorem

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**

This proof establishes the theorem in STATEMENT.md as one conditional
object. The n19 response/C1 proposition (GM 0980325b7ca3aa84), b8 C142
bridge (GM 6805d74715ec3663), and a19 consumer (GM bc8c93b4005bab39)
are author-level sources. None is cited as a native predecessor;
the required mathematics is included here.

The direct native inputs are 4cd51a75ed22d09d part 1 and the hidden
decomposition of part 6; e069ec44db95bf21 parts 1–3;
9777c4cd61c4e2fd's first whole-outer-wall assertion in conclusion 1;
and 788781237016f43a at its unchanged T1/T2/T3 interfaces. The
standard static outgoing-form calculation also agrees with the
last fact's proof §1.2; no Mosco/capacity argument is used for part 0.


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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Demailly "Complex Analytic and Differential Geometry" "5.9" "compact" "separate" ...
web search: 
web search: '(5.9) Theorem'
context compacted
web search: 
web search: https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf
codex
The cited analytic-set results match the version and hypotheses used in the proof. The remaining check is the final localization argument: whether it confines every distinct competitor to the fixed thin core before applying the uniform energy bound.
exec
/bin/bash -lc 'rg --files runs/20261021T231143Z_662ab3ec6ea8' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
runs/20261021T231143Z_662ab3ec6ea8/log.md

exec
/bin/bash -lc "sed -n '1,45p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
started_at_utc: 2026-10-21T23:11:43.796466+00:00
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
session id: 01a160bc-229f-71b0-8011-48e274c4d118
--------
user
Run_id: 20261021T231143Z_662ab3ec6ea8. Statement: # Strong-analytic oblate neighborhoods with singleton full CB fibers

execution_backend: PHAROS. Worker stage11a, continuation round27.
Status: AUTHOR_UNVERIFIED. This is one complete author theorem and proof.
No native verification is authorized or performed in this assignment.

The complete forward statement F and complete conditional consumer
statement C follow as internal supporting statements. Their entire proofs
are included in P.md. The final theorem below supplies all of C's F1–F5
internally from F; it has no independent continuation or competitor
premise. No unverified global-memory entry is a predecessor.

Each marked source has local notation and equation numbering. In F,
u_D denotes the scattered field; in C, s_D denotes the scattered field
and u_D denotes the material-zero extension of the total field. In the
final theorem we use s_D for the scattered field and u_D for that zero
extension. These conventions describe identical physical fields after
this explicit translation; no amplitude or norm is renormalized.
F's E is C's A0, with the same disk K, map X and whole material D_g.
C's M_res, C_B and M_J remain distinct. Radial polynomials, physical
annuli and analytic quotient letters are local to their marked blocks.

All original source text, including its historical author-status and
scope clauses, is retained byte for byte. A sentence that a full-fiber
application is future work describes that source module in isolation.
The final theorem and final integration below are the new combined
claim. The sole native predecessor used at conclusion scope is
f0504a2b98a31670, parts 2 and 4, with its hypotheses paid internally.
Accepted 536348d713ad1b11 supplies method provenance, not an oblate
conclusion. Exact historical C142/C140/C139 inputs and their actual

exec
/bin/bash -lc "rg -n '"'^<!-- (BEGIN|END)|''^## [IVX]+'"\\.|"'^## [0-9]+'"\\.|"'^# .*proof|''^# Final|''^###.*(compact|inverse)'"' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
49:<!-- BEGIN COMPLETE_FORWARD_STATEMENT -->
211:<!-- END COMPLETE_FORWARD_STATEMENT -->
213:<!-- BEGIN COMPLETE_CONSUMER_STATEMENT -->
240:<!-- BEGIN MODULE_Z_STATEMENT -->
400:<!-- END MODULE_Z_STATEMENT -->
402:<!-- BEGIN MODULE_O_STATEMENT -->
611:<!-- END MODULE_O_STATEMENT -->
613:# Final integrated statement: the complete conditional consumer
765:<!-- END COMPLETE_CONSUMER_STATEMENT -->
767:<!-- BEGIN FINAL_UNCONDITIONAL_THEOREM -->
768:# Final theorem: unconditional strong-analytic oblate full-fiber uniqueness
836:<!-- END FINAL_UNCONDITIONAL_THEOREM -->
838:# Complete proof of the strong-analytic oblate full-fiber theorem
879:<!-- BEGIN NATIVE_F0504_EXACT_STATEMENT -->
1014:<!-- BEGIN VERBATIM C142 C0-C4 -->
1060:<!-- END VERBATIM C142 C0-C4 -->
1285:<!-- END NATIVE_F0504_EXACT_STATEMENT -->
1287:<!-- BEGIN C048_COMPLETE_APPENDIX_F -->
1290:## 2. Actual analytic dependence for a fixed smooth obstacle
1329:<!-- END C048_COMPLETE_APPENDIX_F -->
1331:<!-- BEGIN C137_COMPLETE_SOURCE_STATEMENT -->
1503:<!-- END C137_COMPLETE_SOURCE_STATEMENT -->
1505:<!-- BEGIN C137_COMPLETE_LEMMA2 -->
1591:<!-- END C137_COMPLETE_LEMMA2 -->
1593:<!-- BEGIN C137_ORIGINAL_TOTAL_FIELD_LOAD -->
1630:<!-- END C137_ORIGINAL_TOTAL_FIELD_LOAD -->
1632:<!-- BEGIN C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION -->
1641:<!-- END C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION -->
1643:<!-- BEGIN C140_COMPLETE_COMPACT_CUT_LAWS -->
1644:## 5. Every finite and infinite curve end is paid
1646:### Lemma 5.1 — compact maximum comparison with the segment retained
1771:<!-- END C140_COMPLETE_COMPACT_CUT_LAWS -->
1773:<!-- BEGIN C142_EXACT_REFERENCE_STATEMENT -->
1802:<!-- END C142_EXACT_REFERENCE_STATEMENT -->
1804:<!-- BEGIN C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT -->
1814:## 1. Actual coordinates and the complete differential identity
1926:## 2. The entire joint spectrum, with multiplicities
2070:## 3. Actual radial modes and the fixed physical inverse
2212:## 4. Both actual Green layers on one common complex infinity disk
2354:### Lemma 4.4. Joint compact propagation and fixed derivative bounds
2383:## 5. Complete actual field, every fixed derivative tail and both phases
2484:## 6. The compact-cut curve theorem and the two same-line restrictions
2486:### Lemma 6.1. Exact compact-segment curve law
2599:## 7. Only the infinity-accessible fluid and its actual wall
2729:## 8. Current-coordinate full confocal exclusion, then whole material
2805:## 9. Endpoints and the exact historical scope
2823:<!-- END C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT -->
2825:<!-- BEGIN COMPLETE_FORWARD_PROOF -->
2826:# Complete author proof of the actual oblate forward theorem
2858:## 0. Exact geometry, smoothness, and the real weak form
2913:## 1. The fixed angular spaces and a two-sided factorial matrix bound
3007:## 2. Quantitative analytic multipliers and rotations
3104:## 3. The complete fixed outgoing inverse and all separated modes
3244:## 4. Confocal realization and the exact positive-weight inverse
3287:## 5. Complete oblate pullback and the negative-weight dual estimate
3378:## 6. The original load, the complete inverse, and actual-field identity
3425:## 7. All-m radial propagation through zero and normal convergence
3498:## 8. One common physical complex domain covering all real points off K
3630:## 9. Explicit physical face charts and uniform height estimates
3702:## 10. Paying the fixed reference jump and retaining it for all perturbations
3822:## 11. Complete order of choices and downstream scope
3869:<!-- END COMPLETE_FORWARD_PROOF -->
3871:<!-- BEGIN COMPLETE_CONSUMER_PROOF -->
3872:# Complete proof of the conditional positive-capacity-core consumer
3882:<!-- BEGIN MODULE_Z_PROOF -->
3883:# Complete author proof: confined zero-volume cores and original sources
3895:## 1. Fixed Sobolev space and whole-wall zero extension
3927:## 2. Full outgoing sphere operator, with every harmonic degree
4006:## 3. A fixed coercive form and the complete compact remainder
4055:## 4. Individual injectivity and the exact original-p load
4101:## 5. Uniformity under one-sided confinement: the new step
4167:## 6. Actual response and the full original normal-source budget
4206:## 7. Complete consumer for an independently known reference continuation
4270:## 8. What the independent continuation premise must actually supply
4335:<!-- END MODULE_Z_PROOF -->
4337:<!-- BEGIN MODULE_O_PROOF -->
4338:# Complete author proof: the original-plane oblate focal-disk jump
4344:## 0. Exact historical input and what is newly proved
4413:## 1. The actual axial sector, without deleting any active mode
4466:## 2. Real parity and the full plane's factorial loading
4602:## 3. Outgoing radial flux through the disk parameter
4675:## 4. All-mode identification and the two physical faces
4723:## 5. A guaranteed nonzero active coefficient for every parameter
4779:## 6. A fixed physical patch, a stable jump, and ambient H1 obstruction
4852:## 7. Parameter and downstream boundaries
4887:<!-- END MODULE_O_PROOF -->
4897:## I. Physical oblate coordinates and the order of fixed choices
4998:## II. The exact reference C142 inputs, with oblate signs and branches
5156:## III. One reference physical complex tube, including both axes
5235:## IV. The reference quotient: meridional carriers and axial fibers
5339:## V. Fixed proper projections and stability for the full complex pair
5408:## VI. The actual moving-wall division and both conjugate equations
5501:## VII. Full ambient C1 realization and the native all-competitor entry
5582:## VIII. Every distinct matching competitor is forced into the fixed core
5673:## IX. Fixed-height energy excludes the whole core-contained competitor
5743:## X. Final thresholds, quantifiers and precise remaining input
5807:<!-- END COMPLETE_CONSUMER_PROOF -->
5809:<!-- BEGIN FINAL_UNCONDITIONAL_INTEGRATION -->
5810:# Final integration: supplying F1–F5 and proving the unconditional theorem
6043:<!-- END FINAL_UNCONDITIONAL_INTEGRATION -->
6055:<!-- BEGIN EXACT SOURCE SOURCE_SCOPE.md -->
6324:<!-- END EXACT SOURCE SOURCE_SCOPE.md -->
6330:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C048/P.md -->
6331:# Full carrying proof for the exact selected statement
6335:## 2. Actual analytic dependence for a fixed smooth obstacle
6379:## 1. Geometry and the exact fixed-frequency operator
6404:## 2. Complete angular eigenbasis, including every azimuthal mode
6424:## 3. Whole-shell energy eliminates the full high tail exactly
6442:## 4. The finite field continues on the ACTUAL exterior and decays
6463:## 5. An exact excited cavity with a WHOLE internal zero wall
6479:## 6. Actual analytic apertured obstacles for this excited design
6487:## 7. Dependency, literature and reproduction boundary
6533:<!-- END EXACT SOURCE sources/consumer_original/sources/C048/P.md -->
6539:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json -->
6549:<!-- END EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json -->
6555:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_FOUNDATION_AUDIT.md -->
6618:<!-- END EXACT SOURCE sources/consumer_original/sources/C048/ORIGINAL_FOUNDATION_AUDIT.md -->
6624:<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/STATEMENT_PACKET_002.md -->
6797:<!-- END EXACT SOURCE sources/forward_original/sources/C137/STATEMENT_PACKET_002.md -->
6803:<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md -->
6804:# C137 proof: a complete source budget and an actual resonant nonconfocal calibration
7265:<!-- BEGIN COMPLETE MATHEMATICAL STATEMENT -->
7438:<!-- END COMPLETE MATHEMATICAL STATEMENT -->
7452:<!-- END EXACT SOURCE sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md -->
7458:<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json -->
7460:<!-- END EXACT SOURCE sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json -->
7466:<!-- BEGIN EXACT SOURCE sources/forward_original/sources/C137/FINAL_PACKET_BINDING.json -->
7491:<!-- END EXACT SOURCE sources/forward_original/sources/C137/FINAL_PACKET_BINDING.json -->
7497:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C139/STATEMENT.md -->
7515:<!-- END EXACT SOURCE sources/consumer_original/sources/C139/STATEMENT.md -->
7521:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C139/PROOF.md -->
7526:## 1. Field, notation and exact imported statements
7559:## 2. Reconstruction and scope audit of P1/P2
7689:## 3. Punctured exterior comparison in every center position
7717:## 4. Actual Neumann regular points are dense on the entire wall
7729:## 5. Every point of P supplies the precise common germ
7758:## 6. Dense wall conclusion, full sphere, and full material
7772:## 7. Dependencies, limitations and reproduction
7793:## 1. 唯一目标与范围
7806:## 2. 固定前件与准确接受状态
7822:## 3. 要完成的证明链
7833:## 4. 独立核验重点
7848:## 5. 角色、时限与本机工具
7858:## 6. 定向历史比较与完成后的决策
7866:## 7. 交付、上传和停止
7882:<!-- END EXACT SOURCE sources/consumer_original/sources/C139/PROOF.md -->
7888:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json -->
7890:<!-- END EXACT SOURCE sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json -->
7896:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/STATEMENT.md -->
7944:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/STATEMENT.md -->
7950:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/PROOF.md -->
7957:## 1. Angular basis and quantitative tails
8103:## 2. Outgoing radial construction and combined monodromy
8200:## 3. Fixed physical boundary and scaled radial propagation
8267:### Lemma 3.2 — compact exponential propagation and exterior amplitude
8307:## 4. The full actual field and explicit summable tails
8415:## 5. Every finite and infinite curve end is paid
8417:### Lemma 5.1 — compact maximum comparison with the segment retained
8569:## 6. Arbitrary smooth CB competitors
8662:## 7. Proof status and reproduction boundary
8695:## 1. 唯一主目标
8712:## 2. C139 基线和旧机制边界
8724:## 3. 首要困难与必要取舍
8743:## 4. 具体数学推进顺序
8769:## 5. 成果分级与去留标准
8779:## 6. 执行、审查与 Archon Horizon
8787:## 7. 时限和交付
8814:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/PROOF.md -->
8820:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md -->
8856:### D2. Angular compact spectral construction
8991:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md -->
8997:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md -->
9064:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md -->
9070:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json -->
9072:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json -->
9078:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json -->
9119:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json -->
9125:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json -->
9137:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json -->
9143:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json -->
9178:<!-- END EXACT SOURCE sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json -->
9184:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/STATEMENT.md -->
9222:## 1. 唯一目标与准确范围
9238:## 2. 固定前件与新草图身份
9247:## 3. 四个承重对象，按此顺序实际推进
9284:## 4. 成功标准与允许的中间结论
9294:## 5. 执行、独立审查与Horizon
9304:## 6. 时限、GitHub和停止
9316:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/STATEMENT.md -->
9322:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/PROOF.md -->
9332:## 1. Actual coordinates and the complete differential identity
9444:## 2. The entire joint spectrum, with multiplicities
9588:## 3. Actual radial modes and the fixed physical inverse
9730:## 4. Both actual Green layers on one common complex infinity disk
9872:### Lemma 4.4. Joint compact propagation and fixed derivative bounds
9901:## 5. Complete actual field, every fixed derivative tail and both phases
10002:## 6. The compact-cut curve theorem and the two same-line restrictions
10004:### Lemma 6.1. Exact compact-segment curve law
10117:## 7. Only the infinity-accessible fluid and its actual wall
10247:## 8. Current-coordinate full confocal exclusion, then whole material
10323:## 9. Endpoints and the exact historical scope
10460:## 10. Dependency, reproduction and candidate boundary
10511:## 1. 唯一目标与准确范围
10527:## 2. 固定前件与新草图身份
10536:## 3. 四个承重对象，按此顺序实际推进
10573:## 4. 成功标准与允许的中间结论
10583:## 5. 执行、独立审查与Horizon
10593:## 6. 时限、GitHub和停止
10631:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/PROOF.md -->
10637:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md -->
10687:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md -->
10693:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/DEPENDENCIES.md -->
10865:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/DEPENDENCIES.md -->
10871:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md -->
10876:## 1. Objects and independently inspectable hypotheses
10924:## 2. The compact-cut curve statement being reused
10939:## 3. Proof that C0-C4 imply the original reference identifiability
10977:## 4. How ellipsoids pay the hypotheses; what is not a criterion premise
11008:## 5. Relation to the single quartic probe and exact limits
11024:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md -->
11030:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json -->
11041:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json -->
11047:<!-- BEGIN EXACT SOURCE sources/consumer_original/sources/C142/ACCEPTANCE.json -->
11070:<!-- END EXACT SOURCE sources/consumer_original/sources/C142/ACCEPTANCE.json -->
11745:<!-- BEGIN VERBATIM C142 C0-C4 -->
11791:<!-- END VERBATIM C142 C0-C4 -->
12018:# Complete internal proof of the integrated theorem
12181:# Complete proof of the unconditional perturbed-prolate full-fiber candidate
12226:<!-- BEGIN VERBATIM FORWARD_STATEMENT -->
12308:<!-- END VERBATIM FORWARD_STATEMENT -->
12310:<!-- BEGIN VERBATIM FORWARD_PROOF -->
12423:# Complete internal proof of the integrated theorem

exec
/bin/bash -lc "sed -n '3882,4205p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
<!-- BEGIN MODULE_Z_PROOF -->
# Complete author proof: confined zero-volume cores and original sources

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
This proof keeps all new steps inside one object. No unverified sibling
lemma is used as a predecessor, and no native acceptance is claimed.

The notation and quantifiers are exactly those of S.md. The C043
phase032 foundation and its compactness proof are the methodological
baseline. The changed limiting argument is proved below rather than
attributed to its Mosco theorem. Precise historical access and reading
scope appear in SOURCE_SCOPE.md.

## 1. Fixed Sobolev space and whole-wall zero extension

For an individually smooth one-sided B, an H^1 function on its exterior
has zero inner trace if and only if its extension by zero to B belongs
to H^1 across the wall. In a flattened wall chart this is the
one-dimensional H^1 slice statement: the two traces of an ambient H^1
function agree; conversely, piecewise H^1 functions with equal traces
have distributional first derivatives equal to their piecewise first
derivatives, because the interface term is their trace difference.
Integration against smooth tests, a finite partition of unity, and
the individual smooth change of coordinates give the assertion on
the whole compact wall. Thus its zero extension has gradient zero
inside B, exterior gradient outside, and the norm specified in S.md
is exactly the physical exterior H^1 norm. This is not an extension
operator for arbitrary, nonzero-trace exterior functions.

V_B is closed in H: strong H convergence implies L^2 convergence on B,
so the condition of vanishing there passes to the limit. All outer
traces are now taken from the SINGLE ball D_L. Its trace bound and
compact embedding H^1(D_L)->L^2(D_L) have constants independent of B.
One can obtain these fixed-ball statements by a finite flattening and
reflection construction at S_L, followed by the one-dimensional trace
inequality and Fourier truncation on a fixed cube. For compactness,
the squared L^2 tail above Fourier frequency N is at most N^-2 times
the squared H^1 bound. No boundary chart for a varying B occurs in
this compactness argument.

We will also use the corresponding outer zero-extension statement:
if v in H^1(D_L) has gamma v=0, extension by zero outside D_L belongs
to H^1(R^3), and its weak gradient is the zero extension of grad v.
The same trace/gluing proof at the fixed sphere establishes it.

## 2. Full outgoing sphere operator, with every harmonic degree

This subsection gives the exact fixed-frequency foundation, including
its compact remainder, rather than an estimate for a truncated problem.
Let e_lm(L omega)=Y_lm(omega)/L, where Y_lm is orthonormal for ordinary
area on S^2. Equivalent sphere Sobolev norms are

    ||phi||_{H^s(S_L)}^2
       =sum_lm (1+l(l+1)/L^2)^s |phi_lm|^2.

The outgoing solution of the radial equation in degree l is

    h_l(z)=exp(iz) sum_{j=0}^l
       i^(j-l-1) (l+j)!/[2^j j!(l-j)!] z^(-j-1).          (2.1)

Substitution into h''+2h'/z+[1-l(l+1)/z^2]h=0 gives this finite
recursion, with leading outgoing coefficient (-i)^(l+1).
For positive real z, writing h_l=j_l+i y_l, the radial equation
gives (z^2(j_l y_l'-j_l' y_l))'=0. The leading real sine and cosine
coefficients of (2.1) at infinity fix its value to one. Hence

    j_l y_l'-j_l' y_l=1/z^2,
    h_l(z)!=0,
    Im(k h_l'(kL)/h_l(kL))=1/[k L^2 |h_l(kL)|^2]>0.       (2.2)

All low degrees are included in this strict positivity statement.

To check the high-degree operator bound and compactness, reverse the
finite polynomial (2.1). For l>=1,

    h_l(z)=-i(2l-1)!! z^(-l-1) exp(iz) b_l(z),
    b_l(z)=sum_{m=0}^l (-iz)^m/m!
             product_{h=0}^{m-1} 2(l-h)/(2l-h).           (2.3)

The products are in [0,1]. Their distance from one is at most
m(m-1)/(2l), since each factor is 1-h/(2l-h), and the sum of these
h/(2l-h) is at most m(m-1)/(2l). For m>l the missing coefficient
is bounded by m^2/l. Summing m^2 Z^m/m! gives, uniformly on |z|<=Z,

    b_l(z)=exp(-iz)+O_Z(1/l).

Cauchy estimates on the disk of radius Z+1 give the same bound for
each fixed derivative on |z|<=Z. In particular, for high l,
b_l is nonzero there and b_l'/b_l=-i+O_Z(1/l). Therefore

    t_l=-(l+1)/L+k(i+b_l'(kL)/b_l(kL)),
    t_l+(l+1)/L=O_{k,L}(1/l).                            (2.4)

Together with the finite nonzero low denominators, this proves that
T_k is bounded H^(1/2)->H^(-1/2). Define the static operator T_0 by
the multiplier -(l+1)/L. Then R_k=T_k-T_0 is compact between these
trace spaces: truncation through degree N is finite rank, and (2.4)
bounds the norm of its omitted tail by C/(N+1)^2.

For clarity, the exact outgoing realization of boundary trace phi is

    E_k phi(t omega)=sum_lm phi_lm h_l(kt)/h_l(kL)
                                      Y_lm(omega)/L,   t>L.   (2.5)

On any fixed annulus, (2.3) bounds the high-degree ratios by
C(L/t)^(l+1), and their first radial derivatives by that expression
times C(l+1). Integrating the squared radial/tangential terms up to
the sphere gives a bound by C sum_lm(l+1)|phi_lm|^2; low degrees are
finite in number. Consequently the partial sums converge in H^1 on
bounded exterior annuli up to S_L, with trace phi and conormal T_k phi.
Away from the sphere the same estimates give every fixed derivative.
They represent the outgoing solution; alternatively Green representation
on a slightly larger sphere gives its usual outgoing asymptotic.

These formulas also prove the only Rellich implication used below.
An outgoing homogeneous solution outside a sphere has an expansion
s(t omega)=sum_lm a_lm h_l(kt)Y_lm(omega). In FF4 normalization its
coefficient of Y_lm in F is exactly
4pi(-i)^(l+1)a_lm/k. In (2.5), a_lm=phi_lm/[L h_l(kL)].
Zero complete far field forces EVERY coefficient to vanish, hence
the field vanishes outside the sphere. Analytic unique continuation
then propagates equality wherever the relevant common domain is
connected. No finite collection of moments is substituted for FF4.

## 3. A fixed coercive form and the complete compact remainder

Define on the full H, before choosing any B,

    a_0(u,v)=integral_D_L grad u dot grad conjugate(v)
                    -<T_0 gamma u,gamma v>,
    c(u,v)=-k^2 integral_D_L u conjugate(v)
                    -<R_k gamma u,gamma v>.

Then a=a_0+c, and

    a_0(v,v)=||grad v||_2^2
                 +sum_lm (l+1)/L |(gamma v)_lm|^2.       (3.1)

This positive Hermitian form is equivalent to the H norm. For the
lower bound, a contrary sequence with H norm one and a_0 energy
tending to zero has a strongly L^2 convergent subsequence and weakly
H^1 convergent limit. Its gradient is zero, so it is constant on the
ball. Its trace is zero, because (3.1) controls the L^2 sphere trace
and the trace map is weakly continuous. The constant is zero. Strong
L^2 convergence and the vanishing gradients contradict H norm one.
The upper bound is the fixed trace theorem. Thus, for fixed c_0>0,

    a_0(v,v)>=c_0 ||v||_H^2.                             (3.2)

The operator C:H->H' associated with c is compact: its volume part
factors through the compact embedding into L^2, and its boundary
part is gamma' R_k gamma with R_k compact by (2.4).

One obtains the full fixed Gårding estimate

    Re a(v,v)>= (c_0/2)||v||_H^2-C_G||v||_{L^2(D_L)}^2,  v in H. (3.3)

Here is a justification that its constants are independent of V_B.
For each eta>0, compactness of C implies
|c(v,v)|<=eta||v||_H^2+C_eta||v||_2^2. If this failed, homogeneous
normalization would give H-unit vectors with L^2 norms tending to
zero and |c(v,v)|>eta. Their weak H limit is zero, so compactness
gives Cv->0 in H', a contradiction. Take eta=c_0/2 in (3.2).
This proves (3.3) on the ambient ball itself. Every V_B inherits it.

Restriction of a_0 to any closed V_B is coercive. Its Riesz operator
is an isomorphism; composition of A_B with its inverse is identity
plus compact on V_B. Such an operator is Fredholm of index zero:
finite-rank approximation of the compact operator gives index zero,
and the usual approximate-null-vector compactness argument gives
closed range and a finite-dimensional kernel and cokernel. Thus
injectivity of A_B will also give surjectivity onto its ENTIRE anti-dual.

## 4. Individual injectivity and the exact original-p load

Suppose v in V_B and a(v,w)=0 for every w in V_B. Taking w=v and
using (2.2) yields

    0=-Im a(v,v)=sum_lm Im t_l |(gamma v)_lm|^2.

All summands are nonnegative, and every coefficient Im t_l is strictly
positive. Hence gamma v=0. Extend v by zero outside D_L, calling the
result v^0. Section 1 makes it an ambient H^1 function. For any
psi in C_c^infinity(G_B), its restriction to D_L is in V_B.
The variational equation and T_k gamma v=0 give

    integral_R3 (grad v^0 dot grad conjugate(psi)
                             -k^2 v^0 conjugate(psi))=0.

This also treats tests crossing S_L: it proves the zero exterior
extension glues with the correct conormal, rather than inferring
a Cauchy condition from zero trace alone. Thus v^0 solves Helmholtz
on connected G_B and vanishes on the open region outside D_L.

The constant-coefficient unique continuation used here has a direct
analytic basis. If (Delta+k^2)w=0 distributionally, exp(kt)w(x)
is weakly harmonic in one more real variable. Interior harmonic
regularity and mean-value derivative estimates make it real analytic.
Its restriction w is real analytic, and the identity theorem along
overlapping balls propagates a zero open set throughout a connected
domain. Apply this to v^0. It is zero on G_B and already zero inside
B. The smooth wall has measure zero, so v=0 in H. Section 3 now
proves that A_B is an isomorphism, including at every interior resonance.

For the actual total field, whole-wall zero trace removes the inner
boundary term when testing against V_B. On S_L its scattered part
satisfies partial_r(U_B-p)=T_k(gamma U_B-gamma p). Green's formula
therefore gives exactly

    a(u_B,v)=<partial_r p-T_k gamma p,gamma v>=ell_p(v),
                                                        v in V_B. (4.1)

Conversely, the solution of (4.1) has the homogeneous interior-fluid
equation and whole inner zero trace. Formula (2.5) applied to its
outer trace minus gamma p glues its scattered part to an outgoing
exterior solution with the same conormal; the load in (4.1) is exactly
what pays this gluing. Individual uniqueness identifies it as U_B.
Thus no auxiliary incident field or arbitrary source density enters.

## 5. Uniformity under one-sided confinement: the new step

Assume (U) is false. By individual invertibility, there are positive
epsilon_j tending to zero and admissible B_j with
closure(B_j) contained in N_epsilon_j(K), and w_j in V_B_j such that

    ||w_j||_H=1,
    rho_j:=||a(w_j,.)||_{V_B_j'} ->0.                     (5.1)

For example, choose inverse norms tending to infinity in each of
the neighborhoods with epsilon<=1/j and normalize the corresponding
solutions. We may assume all obstacles lie in D_r. A subsequence has

    w_j weakly ->w in H,
    w_j strongly ->w in L^2(D_L).                        (5.2)

We do NOT put w in a capacitary Dirichlet space at K.

Self-testing (5.1) gives |a(w_j,w_j)|<=rho_j. Its imaginary part
is precisely the full outgoing quadratic form:

    0<=sum_lm Im t_l |(gamma w_j)_lm|^2<=rho_j.           (5.3)

For each FIXED l,m, weak trace convergence in H^(1/2) gives convergence
of that coefficient to (gamma w)_lm. Its strictly positive weight
in (5.3) forces the limit coefficient to vanish. Every coefficient
of gamma w is therefore zero. This argument does not claim a
uniform positive lower bound for Im t_l over high degrees, and it
does not exchange an uncontrolled infinite sum with a limit.

Let w^0 be the zero extension of w outside D_L. It belongs to
H^1(R^3) by gamma w=0. Fix any psi in C_c^infinity(R^3\K).
Its compact support has positive distance from K. Therefore
v=psi|D_L belongs to V_B_j for all sufficiently large j, regardless
of whether B_j contains K or of how B_j meets other confined sets.
The fixed norm ||v||_H and (5.1) give a(w_j,v)->0; weak continuity
in the first entry gives a(w,v)=0. Because gamma w=0,

    integral_R3 (grad w^0 dot grad conjugate(psi)
                             -k^2 w^0 conjugate(psi))=0. (5.4)

Equation (5.4) includes sphere-crossing tests, so the complete outer
conormal gluing is paid. It says that w^0 solves Helmholtz on all
of G_K. That fixed domain is connected, and w^0 is zero on its
open exterior portion. The analytic continuation argument in
Section 4 gives w^0=0 on G_K. Finally |K|=0 implies w^0=0 almost
everywhere on R^3, so w=0 as an H^1 vector.

By (5.2), ||w_j||_2->0. Apply the full, fixed Gårding estimate (3.3)
and the self-test bound in (5.1):

    c_0/2 <= Re a(w_j,w_j)+C_G||w_j||_2^2 ->0,

a contradiction. Equivalently, the compact remainder c(w_j,w_j)
vanishes and would force a_0(w_j,w_j)->0. This is the step that
rules out concentration of gradient energy after the weak limit
has vanished. Vanishing outside K or small volume alone would not
pay it.

The negation argument proves there is ONE epsilon_0 and ONE M
working for EVERY confined admissible B. Shrink epsilon_0 if
needed to keep its closed neighborhood inside D_r. Inverse norms
and all intermediate constants use only k,K,r,L. No reference A,
direction d, matching data, limiting space, or unknown response
appears in this choice. This proves (U).

## 6. Actual response and the full original normal-source budget

The fixed smooth plane and fixed sphere trace theorem make ell_p
an element of H'. Restriction to V_B cannot increase its anti-dual
norm. Applying (U) to the ACTUAL equation (4.1) proves (P) with
its original, unnormalized amplitude.

To check the source and its sign, take a smooth compactly supported
test phi. Integrate on G_B, where its outward normal at the inner
wall is -nu_B. Green's formula and U_B=0 on the whole wall give

    <(Delta+k^2)u_B,phi>
       = integral_partial B (partial_nu_B U_B) conjugate(phi) dS. (6.1)

The zero extension solves Helmholtz away from that wall, so this
is the ENTIRE supported distribution. It is not only an exposed
patch or one component of the wall. No normalization changes it.

Since chi equals one on a neighborhood of every such wall, for an
arbitrary phi in H^1(R^3) the source is paired by

    <T_B,phi>=-integral_D_L grad u_B dot grad conjugate(chi phi)
                         +k^2 integral_D_L u_B conjugate(chi phi).

Cauchy-Schwarz and the multiplier norm give

    |<T_B,phi>| <= (1+k^2) C_chi ||u_B||_H ||phi||_{H^1(R^3)}.

Combining with (P) proves (S). In particular all source bounds
are obtained before selecting any hypothetical matching B.

For a confined sequence with epsilon_j->0, any weak H^1 subsequential
limit of its actual u_B_j solves Helmholtz off K, because every fixed
compact interior test there is eventually admissible in (4.1).
The corresponding weak H^(-1) source cluster is supported on K:
tests a positive distance from K eventually miss every complete
wall. Nothing here makes that source zero, identifies a capacity
trace on K, or proves strong gradient or source convergence.


exec
/bin/bash -lc "sed -n '4206,4465p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 7. Complete consumer for an independently known reference continuation

Assume (C1)-(C2) and suppose no positive epsilon_A gives (C).
Choose epsilon_j->0, eventually below epsilon_0 and below half
dist(K,R^3\A), and legal CB B_j with closure(B_j) contained in
N_epsilon_j(K) and F_B_j=F_A. All these are the actual fields for
the SAME coefficient-one p. Then closure(B_j) is compactly contained
in A. The uniform estimate gives an H^1(D_L)-bounded sequence
u_j=u_B_j, so after extraction u_j weakly converges to some u in H
and strongly in L^2(D_L).

For any phi in C_c^infinity(D_L\K), the test belongs to V_B_j
eventually, and its sphere trace is zero. Equation (4.1) gives

    integral_D_L (grad u dot grad conjugate(phi)
                                 -k^2 u conjugate(phi))=0. (7.1)

Thus u solves Helmholtz on the WHOLE D_L\K. Every compact region
there is genuinely fluid for B_j at sufficiently large j. Equation
(7.1) therefore retains all limiting regions; it does not compare
the two fields in an inaccessible finite-j common-fluid component.

The far-field equality, the outgoing nature of s_B_j-s_A, and
Section 2 give U_B_j=U_A outside a sufficiently large sphere.
Since G_A is connected and contained in G_B_j, unique continuation
gives this equality on all of G_A. In particular it holds on a
FIXED open collar inside S_L. Its weak limit there is U_A, so
u=U_A on that collar.

Glue u in D_L to U_A outside D_L. The two functions coincide
in a collar, so the glued function v is in H^1_loc(R^3) and solves
Helmholtz on all of G_K by (7.1) and the actual exterior equation.
It equals H_A on a nonempty exterior open set by (C1). Both are
single-valued Helmholtz solutions on connected G_K. Therefore

    v=H_A on G_K.                                       (7.2)

But u=v|D_L is an H^1(D_L) extension of H_A across K, contradicting
(C2). This establishes the positive epsilon_A in (C), independent
of the unknown B. Shrinking it gives the stated containment in A.

The whole original source accounting is consistent with this
argument. The fixed cutoff formula in Section 6 gives weak
H^(-1)(R^3) convergence T_B_j ->(Delta+k^2)v, with support of that
limit contained in K. The reference source remains
T_A=(partial_nu_A U_A)dS_partial A. For every finite j,

    T_B_j-T_A=(Delta+k^2)(u_B_j-u_A).

No wall source is removed. If one uses the shell notation, nesting
and the full G_A comparison give exactly
u_B_j-u_A=1_(A\closure(B_j))u_B_j. These are the old full-shell
identities, not a new mass/mask or strong two-source result. The
contradiction here is the nonexistent ambient H^1 extension (7.2),
not an unsupported assertion that the limiting source on K vanishes.

For the weaker fixed-domain version stated in S.md, the same
bounded sequence and (7.1) apply. On the fixed outer seed Q it
equals U_A by the far-field comparison. Thus u-H_A solves Helmholtz
on connected Omega and vanishes on Q; it vanishes on all Omega.
Since O\K is contained in Omega, u|O supplies the forbidden H^1(O)
extension. This proves that variant without assigning H_A anywhere
outside its independently supplied domain.

## 8. What the independent continuation premise must actually supply

Only H^1_loc regularity OFF K and a distributional homogeneous
equation on the complete specified continuation domain are needed;
elliptic regularity then supplies analyticity and unique continuation.
Equality on a nonempty fixed open physical seed is sufficient when
the domain is connected. A local wall germ or an exterior-only
function, without extension to the punctured neighborhood where
nonextendibility is asserted, is insufficient. Monodromy or omitted
fluid cannot be hidden in the phrase "continuation".

Condition (C2) is a separate assertion about this known reference
field. It could be certified, for example, by divergent local
H^1 energy off K. It could also follow from a nonzero jump of two
well-defined one-sided traces across a smooth open patch of K:
an ambient H^1 function has a single trace there by Section 1.
The latter obstruction need not be described as divergent energy
on the punctured domain. Neither certificate is supplied for a
new physical reference family in this round.

The uniform bound is compatible with the previously identified
failure of one-sided confinement to select V_K. Small balls near
one point of a positive-capacity disk and whole-disk approximations
need not have the same response; a common finite bound does not
claim they do. Similarly, W for the exterior of a smooth reference
is not W for a screen exterior. Neither W occurs in the present proof.

The connectedness of R^3\K is used exactly in (5.4) to reach all
of that fixed domain from the exterior zero set. Zero volume is
used only after that propagation to kill the ambient weak vector.
The compact Gårding remainder then excludes concentrated energy.
These are separate steps; none is replaced by small capacity.

C142's precise relevant original theorem is Lemma 5.1, equations
(5.2)-(5.3): its full normally convergent W on
(C\[-1,1]) times Q, Q={omega in C^3:omega dot omega=1}, gives the
actual original-p field on R^3\Sigma through its real coordinate
inverse. For a1>a3 and 0<=alpha<1,

    f=sqrt(a1^2-a3^2), alpha=(a1^2-a2^2)/f^2,
    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1},
    y_i=(x-c) dot e_i.

This is a compact zero-volume focal disk with connected complement;
the alpha=0 case is the circular oblate disk. The original domain
record explicitly assigns no value on Sigma and does not assert
that it is the smallest singular set. Lemma 5.1 and the inspected
original review do not establish failure of ambient H^1 extension.
Their off-disk normal convergence is only on compact subsets away
from the cut, which supplies no such boundary conclusion. Thus they
provide (C1) for those exact references, but not the further input
(C2) needed for THIS consumer. Exact C142 reference uniqueness is
already proved by its separate rigidity/whole-wall mechanism and
is not reproved or advertised as a consequence here.

The new uniform estimate removes the independent possible blow-up
of arbitrary confined inner responses. It supplies a complete
conditional core consumer with a fixed known-reference hypothesis.
It does not yet supply a new unconditional strong-analytic perturbed
oblate/triaxial family, select a limiting screen field, or settle
general CB. The prolate focal segment is already handled by the
earlier absolute-small-capacity route. R019's actual disconnected
material examples remain intact: this argument neither removes
their remote original sources nor asserts exclusion without the
fixed confinement and independent nonextension premises.
<!-- END MODULE_Z_PROOF -->

<!-- BEGIN MODULE_O_PROOF -->
# Complete author proof: the original-plane oblate focal-disk jump

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
All new steps below belong to this one proof; no unverified partial
result or previous worker packet is adopted as a predecessor.

## 0. Exact historical input and what is newly proved

The reference and its field are exactly those in S.md, with \(k,d\)
fixed first. We use the following portions of the reviewed original
C142, fixed commit f4788f132341cad3e94de5e98ab789add29b72bb,
paper_id local-C142, PROOF.md sections 1–5 and 9.1:

* At the oblate endpoint \(\alpha=0\), its physical coordinates are
  \(x=c+a\operatorname{diag}(z,z,\sqrt{z^2-1})\omega\), \(z>1\),
  \(\omega\in\mathbb S^2\). They cover \(\mathbb R^3\setminus K\).
  Its commuting angular operators are
  \(A=-\Delta_{\mathbb S^2}+q^2(1-\omega_3^2)\) and
  \(B=-L_{12}^2\), on the entire sphere space, including all
  multiplicities and both physical axes.
* For joint eigenvalues \(\lambda,\beta\), the outgoing solution
  \(R^+(z)\sim e^{iqz}/z\), with its differentiated asymptotic,
  solves
  \[
   z^2(z^2-1)R''+(2z^3-z)R'
       +(q^2z^4-\lambda z^2+\beta)R=0.                 \tag{17}
  \]
  Its flux is
  \(z\sqrt{z^2-1}\operatorname{Im}(\overline R R')=q\).
  Normalization by \(R^+(z_0)\) is legitimate on every real \(z_0>1\).
* For \(r=R^+/R^+(z_0)\), Lemma 3.2 gives a finite fixed-domain
  constant \(C_*\ge1\), independent of the angular mode, such that
  \[
   z_0\sqrt{z_0^2-1}|r_z(z_0)|\le C_*(1+\lambda).     \tag{18}
  \]
  It is paid by the actual exterior Dirichlet inverse, a fixed collar
  lift, the exact normal/area pairing, and the full physical trace
  norms. It is not defined by an unknown continued-field norm.
  Applying this same estimate in the dimensionless physical variable
  \((x-c)/a\) lets \(C_*\) be chosen as a function of \(q,s\) alone:
  the reference semiaxes become \(\sqrt{1+s^2},\sqrt{1+s^2},s\) and
  the wave number in those coordinates is \(q\). This is a rescaling
  of the same boundary-value problem, not new illumination data.
* Lemma 5.1 identifies the complete normally convergent series
  \(e^{ikd\cdot c}[e^{iqd\cdot D_0(z)\omega}
       -\sum_j a_jr_j(z)Y_j(\omega)]\), where
  \(a_j=\int_{\mathbb S^2}e^{iqd\cdot D_0(z_0)\omega}Y_j\),
  with the actual coefficient-one total field on the full exterior
  and its single-valued continuation off \(K\). Its continuation is
  a real physical field, not a selected single separated solution.

These are historical analytic inputs, not a new C142 uniqueness claim.
The actual original review is correct with no errors or gaps, run
20261015T174455Z_bf98fee39a42. SOURCE_SCOPE.md gives the original
paths, hashes, actual reading ranges, and source/review distinction.

The fixed-domain foundation behind (18) is C048 Appendix F, fixed
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, paper_id local-C048.
Its complete used statement is: for a fixed bounded smooth obstacle
with connected exterior and an enclosing sphere, the Helmholtz
variational form with exact outgoing spherical Dirichlet-to-Neumann
map is an isomorphism on the space with zero whole inner trace, for
every real \(k>0\). It yields the unique outgoing Dirichlet solution,
the usual local Sobolev bounds, smooth traces for smooth data, and
the full-far-field Rellich implication. The original Appendix F was
read, including the coercive comparison, compact perturbation, and
strict positive outgoing flux. It supplies neither a disk jump nor
an oblate nonextension statement.

The new transition is to the regular radial coordinate
\(\xi=\sqrt{z^2-1}\) and the two physical disk faces. Compact
convergence away from C142's cut does not give convergence at those
faces. Sections 3–5 below pay that transition and prove nonvanishing
for the entire fixed-parameter family.

## 1. The actual axial sector, without deleting any active mode

Take \(e_3=d\). This chooses the orientation of the already prescribed
symmetry axis; it does not change the incident wave. Put
\(z_0=\sqrt{1+s^2}\), \(z=\sqrt{1+\xi^2}\), and
\(\eta=\omega_3\). The C142 plane is exactly
\[
 e^{ikd\cdot c}e^{iq\xi\eta}.                          \tag{19}
\]
In particular its whole-wall angular loading is \(e^{it\eta}\).

The circle of rotations around \(d\) commutes with the angular
operator. The \(B=0\) subspace consists precisely of the functions
independent of longitude. On it, under the isometry
\(S(\eta)\mapsto Y(\omega)=S(\omega_3)/\sqrt{2\pi}\), the
operator \(A\) is exactly (3). The projection of the plane onto every
nonzero longitude order is zero, by integration in \(\phi\). Thus
its C142 expansion has all and only the \(B=0\) coefficients; no
physical active azimuthal mode has been truncated. A basis change
inside a repeated full-sphere joint eigenspace leaves the projection
sum unchanged. In this sector
\[
 Y_n=S_n/\sqrt{2\pi},\quad \lambda_n=\Lambda_n,
 \quad \beta_n^{\rm joint}=0,\quad
 a_n^{\rm C142}=\sqrt{2\pi}\,b_n.                     \tag{20}
\]
The symbol \(\beta_n^{\rm joint}\) in (20) is unrelated to the
positive bound \(\beta_N\) of S.md.

Changing variables in (17), with joint value zero, gives (4).
Indeed
\[
 r_z=(z/\xi)r_\xi,\qquad
 r_{zz}=(z^2/\xi^2)r_{\xi\xi}-r_\xi/\xi^3.
\]
After dividing (17) by \(z^2\), the second-derivative term is
\((z^2-1)r_{zz}\), and the first-derivative term is
\((2z-z^{-1})r_z\). Their sum is
\((1+\xi^2)r_{\xi\xi}+2\xi r_\xi\). This proves the stated
regular radial equation, including its sign and constant shift.

Equivalently, the metric of (2) gives, for axisymmetric fields,
\[
 a^2(\xi^2+\eta^2)(\Delta+k^2)
 =\partial_\xi((1+\xi^2)\partial_\xi)
  +\partial_\eta((1-\eta^2)\partial_\eta)
  +q^2(\xi^2+\eta^2).                                 \tag{21}
\]
The difference between \(q^2\xi^2\) and \(q^2(1+\xi^2)\) in the
radial equation is accounted for by the \(q^2(1-\eta^2)\) convention
in (3). No prolate equation or sign of the spheroidal parameter has
been transferred without this check.


exec
/bin/bash -lc "sed -n '4466,4778p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Real parity and the full plane's factorial loading

Here are the spectral details and estimates used at the disk. They
also make the normalization in (20) explicit.

On the axisymmetric sphere subspace, the nonnegative form of (3) is
the Legendre form plus a bounded real multiplication operator
\(V(\eta)=q^2(1-\eta^2)\), with \(0\le V\le q^2\). The normalized
Legendre polynomials
\(L_\ell=\sqrt{(2\ell+1)/2}\,P_\ell\) give a complete orthonormal
basis with unperturbed eigenvalues \(\ell(\ell+1)\). Their
completeness follows from polynomial density and Gram–Schmidt, or
from the restricted spherical-harmonic construction in C142.
The corresponding form unit ball has squared \(L^2\) tail at most
\([L(L+1)]^{-1}\) times its energy above degree \(L\). Finite-head
compactness and the bounded potential give a compact resolvent.
The real selfadjoint spectral construction gives a complete real
basis; min–max gives
\[
 n(n+1)\le\Lambda_n\le n(n+1)+q^2.                    \tag{22}
\]
Eigenfunctions are smooth invariant functions on the whole sphere,
by fixed-chart elliptic regularity. In the variable \(\eta\) they
and their derivatives extend to \(\eta=\pm1\): in a polar chart a
smooth rotation-invariant function is a smooth function of the
squared transverse radius, which is a smooth local coordinate
equivalent to \(1\mp\eta\).

If two such eigenfunctions have the same eigenvalue, their weighted
Wronskian \((1-\eta^2)(S T'-S'T)\) is constant. It tends to zero at
an endpoint by this smoothness, so the constant is zero. At any
interior point where one solution is nonzero, the other is a scalar
multiple, and ODE uniqueness extends this dependence. Thus every
axisymmetric eigenvalue is simple, even when other longitude orders
share a full-sphere eigenvalue.

Reflection \(\eta\mapsto-\eta\) commutes with (3), so simplicity
makes its action on each real eigenline either (+1) or (-1).
Consider the bounded perturbation \(u(1-\eta^2)\), \(0\le u\le q^2\).
The min–max eigenvalues are Lipschitz in \(u\), and simple eigenlines
are locally continuous: a small circle around an isolated eigenvalue
defines its projection by the resolvent integral, and the resolvent
varies continuously by its Neumann series under a small bounded
perturbation. This rank-one projection provides a continuous local
unit eigenvector. Its reflection sign is continuous and takes only
the two values \(\pm1\), hence is constant. At \(u=0\) it is the
Legendre sign \((-1)^n\). The sign is therefore \((-1)^n\) for all
real \(q\), proving the exact parity used below, including low modes.

For explicit bounds put
\[
 N_0=\max\{2,\lceil q^2\rceil+2\},\qquad
 B_I=e^{t+q^2},\qquad
 C_I=\sqrt2e^t[1+e^t\max(1,t)]+\sqrt2 N_0!.           \tag{23}
\]
We verify the first estimate in (10), using the same compressed
spectral method as C142 Lemmas 2.1–2.3. Multiplication by \(V\) has
Legendre degree bandwidth two: multiply by \(\eta\) twice using the
three-term recurrence. Its operator norm is at most \(q^2\).
Let \(E_j=\|\Pi_{\le j}S_n\|_2\). The compression of the angular
operator to degrees at most \(j\) has spectrum at most
\(j(j+1)+q^2\). Projecting the eigen-equation and inverting that
finite compression, when its gap is positive, gives
\[
 E_j\le \frac{q^2 E_{j+2}}
                   {\Lambda_n-j(j+1)-q^2}.
\]
For \(n\ge N_0\), \(j=n-2r\ge0\), the denominator is at least
\(2r(2n-2r+1)-q^2\ge nr\). Iterating yields
\[
 E_{n-2r}\le (q^2/n)^r/r!,\qquad
 0\le r\le\lfloor n/2\rfloor.                        \tag{24}
\]

The coefficient of \(e^{it\eta}\) in degree \(\ell\) has modulus
at most \(\sqrt2e^t t^\ell/\ell!\): subtract its Taylor polynomial
of degree \(\ell-1\), orthogonal to \(L_\ell\), and bound the
remainder in \(L^2(-1,1)\). Exact parity removes the other degrees
from \(S_n\). By (24) the contribution through degree \(n\), divided
by \(\sqrt2e^t\), is bounded by
\[
 \sum_{r=0}^{\lfloor n/2\rfloor}
 \frac{(q^2/n)^r t^{n-2r}}{r!(n-2r)!}
 =[v^n]\exp(tv+q^2v^2/n)
 \le n^{-n}e^{(t+q^2)n}\le B_I^n/n!.                 \tag{25}
\]
The coefficient bound follows by evaluating the nonnegative
generating series at \(v=n\). The degrees above \(n\), using each
coefficient of the unit vector \(S_n\) bounded by one, contribute at
most
\(\sqrt2e^{2t}t^{n+1}/(n+1)!\), which is bounded by
\(\sqrt2e^{2t}\max(1,t)B_I^n/n!\), since \(t\le B_I\).
For \(n<N_0\), use \(|b_n|\le\sqrt2\) and \(n!\le N_0!\).
Equations (23)–(25) prove the claimed bound at every mode.

For later holomorphy we also spell out the complementary angular
bound. The compression to degrees at least \(j\) has spectrum at
least \(j(j+1)\). With
\(F_j=\|\Pi_{\ge j}S_n\|_2\), the same projection argument gives
\[
 F_{p+2r}\le\frac{(q^2/2)^r}
                  {r!(p+1)\cdots(p+r)}
 \le\frac{(q^2/2)^r}{(r!)^2},
 \quad p\ge\max(n,N_0),\ r\ge0.                      \tag{26}
\]
In fact the successive denominator is at least
\(2r(2p+2r+1)-q^2\ge2r(p+r)\), by (22).

For \(|\eta|\le R\), the Legendre recurrence, starting with \(1,\eta\),
gives \(|P_\ell(\eta)|\le[2(1+R)]^\ell\). To check the induction,
put \(M_R=2(1+R)\); the recurrence coefficients are at most \(2R\)
and (1), and \(2R/M_R+1/M_R^2\le1\). Thus
\(|L_\ell(\eta)|\le\sqrt{\ell+1}M_R^\ell\).
For \(n\ge N_0\), the head through \(n\) is bounded, by
Cauchy–Schwarz, by \((n+1)M_R^n\). Equations (26) and parity bound
the remaining sum by
\[
 \sqrt{n+1}M_R^n
 \sum_{r\ge1}\sqrt{2r+1}
      \frac{(q^2M_R^2/2)^r}{(r!)^2}
 \le\sqrt{n+1}M_R^n e^{2qM_R}.                        \tag{27}
\]
Here \(\sqrt{2r+1}\le2^r\) for \(r\ge1\), and
\(\sum x^r/(r!)^2\le e^{2\sqrt x}\), by the elementary comparison
\((2r)!/(r!)^2\le4^r\). For \(n<N_0\), choose \(p=N_0\) or \(N_0+1\)
of the same parity as \(n\), retain the head through \(p\), and use
(26) on that tail. These estimates prove normal convergence of the
Legendre expansion on every complex compact, so each \(S_n\) is
entire. At \(R=2\) the explicit choice
\[
 C_S=2(N_0+2)6^{N_0+1}e^{12q}                         \tag{28}
\]
gives the third estimate of (10). Cauchy's formula on larger disks
gives all fixed angular derivatives. These are full tails, not
large-mode formal asymptotics.

## 3. Outgoing radial flux through the disk parameter

Set \(O_n(\xi)=R_n^+(\sqrt{1+\xi^2})\) initially for real \(\xi>0\).
C142's normalization at infinity gives exactly (4), since
\(\sqrt{1+\xi^2}=\xi+O(\xi^{-1})\) and its derivative tends to one.
The regular equation (4), whose finite complex singularities are
only \(\xi=\pm i\), extends this solution and its derivative
analytically to a neighborhood of the whole interval \([0,s]\).
This is ordinary ODE continuation of the actual outgoing solution.
It does not assume that the physical field is already regular on
the disk.

Since the coefficients of (4) are real on the real line,
\[
 \frac{d}{d\xi}\left[(1+\xi^2)
       \operatorname{Im}(\overline{O_n}O_n')\right]=0.
\]
The outgoing asymptotic makes the limit at infinity equal to \(q\).
Continuity at zero proves (6). It also follows by changing variables
in C142's original flux, because
\(z\xi R_z=z^2O_\xi=(1+\xi^2)O_\xi\).
If either \(O_n(0)\) or \(O_n'(0)\) were zero, (6) at zero would
give \(q=0\). If \(O_n(s)=0\), its value at \(s\) would give the
same contradiction. All three values are therefore nonzero for
every mode and every allowed fixed parameter. In particular
\[
 |r_n(0)|^2\ge
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2}>0.                 \tag{29}
\]
This conclusion does not require a nonzero incident coefficient,
nonresonance of an interior problem, or a large-order estimate.

Joint convergence still requires a bound uniform in \(n\); fixed-mode
ODE regularity alone is insufficient. Write
\(\sigma_n=\sqrt{1+\Lambda_n}\le n+1+q\) and
\(P_\xi=1+\xi^2\). The state
\[
 Z_n=(r_n,P_\xi r_n'/\sigma_n)
\]
satisfies the exact first-order system
\[
 Z_n'=\begin{pmatrix}
     0&\sigma_n/P_\xi\\
     (\Lambda_n-q^2P_\xi)/\sigma_n&0
    \end{pmatrix}Z_n.                                \tag{30}
\]
There is no lost derivative of \(P_\xi\); it is incorporated in the
second component. Under the change of variables, (18) becomes
\[
 (1+s^2)|r_n'(s)|\le C_*\sigma_n^2,
 \quad \|Z_n(s)\|_1\le(1+C_*)(1+q)(n+1).             \tag{31}
\]

For an explicit common neighborhood use the closed rectangle
\[
 \mathcal R=\{\xi:-1/4\le\Re\xi\le s+1/4,
                         |\Im\xi|\le1/4\}.
\]
On it \(|P_\xi|\ge9/16\), \(|P_\xi|\le P_*=1+(s+1)^2\).
The matrix in (30) has induced \(\ell^1\) norm at most
\(C\sigma_n\), where \(C=2+q^2P_*\). The straight path from \(s\)
to each point of \(\mathcal R\) has length at most \(s+1\) and stays
in the rectangle. Complex ODE existence on a slightly larger
rectangle and Gronwall along this path give
\[
 |r_n(\xi)|\le C_R(n+1)H_R^n\quad(\xi\in\mathcal R),
 \quad H_R=e^{C(s+1)},
 \quad C_R=(1+C_*)(1+q)e^{C(s+1)(1+q)}.                \tag{32}
\]
Cauchy estimates on any smaller rectangle give every fixed radial
derivative. The constants use fixed actual boundary data estimates
before continuation; they are independent of \(n\).

## 4. All-mode identification and the two physical faces

Insert (20) into the actual C142 expansion. Its two factors of
\(\sqrt{2\pi}\) cancel, giving exactly (7), with the original phase
\(e^{ikd\cdot c}\). This identifies the whole sum with the same
physical continuation on \(\xi>0\); there is no choice of a new
incident field or a free source density.

On \(\mathcal R\) times any fixed complex angular disk, (23),
(27), and (32) bound the \(n\)-th scattered summand by
\(C(n+1)^2D^n/n!\), for finite fixed \(C,D\). This series converges.
Enlarge the angular disk and use a smaller radial rectangle to
apply Cauchy's derivative estimates. Every fixed mixed derivative
then converges normally, including at \(\xi=0\). Therefore
\[
 W(0,\eta)=1-\sum_{n\ge0}b_nr_n(0)S_n(\eta)           \tag{33}
\]
is an entire function of \(\eta\), and the convergence also holds
uniformly with all real derivatives on \([-1,1]\).

Fix a physical disk point with radius \(\rho\) satisfying
\(0<\rho<a\). Put \(\eta_+=\sqrt{1-\rho^2/a^2}\).
At that point the upper physical face has coordinates
\((\xi,\eta)\to(0,\eta_+)\), whereas the lower face has
\((\xi,\eta)\to(0,-\eta_+)\), always with physical \(\xi>0\).
They are not the same angular sheet.

This limiting assertion also gives actual smooth one-sided traces,
not just a limit along coordinate curves. Near \((0,\eta_+)\)
allow signed \(\xi\). In the meridian plane,
\[
 \rho=a\sqrt{1+\xi^2}\sqrt{1-\eta^2},\quad z=a\xi\eta.
\]
At \(\xi=0\), the Jacobian in \((\xi,\eta)\) has determinant
\(a^2\eta^2/\sqrt{1-\eta^2}\ne0\) for \(0<|\eta|<1\).
The azimuthal direction is nonzero because \(\rho>0\).
The inverse-function theorem gives physical analytic charts across
each face separately; (33) and normal convergence give analytic
extensions from the respective half-neighborhoods. A finite cover
of any compact annulus inside the disk gives uniform convergence to
these one-sided traces. No invertibility at the rim \(\eta=0\) or
at the longitude pole \(|\eta|=1\) is invoked.

Subtracting the two limits of (33), and using the exact parity in
section 2, gives (8). The plane contributes (1-1=0), and the even
terms cancel exactly. In particular the value jump, not merely a
normal-derivative jump, is the quantity being measured.

## 5. A guaranteed nonzero active coefficient for every parameter

The numbers \(b_n\) are real for even \(n\) and purely imaginary for
odd \(n\), directly by integrating the cosine and sine parts against
their respective parity. Completeness of the odd eigenfunctions is
completeness of the odd reflection subspace; hence
\[
 i\sin(t\eta)=\sum_{n\ \mathrm{odd}}b_nS_n(\eta)
 \quad\hbox{in }L^2(-1,1).
\]
Parseval and elementary integration give
\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =\int_{-1}^1\sin^2(t\eta)d\eta
 =1-\sin(2t)/(2t)=B(t)>0.                             \tag{34}
\]
The positivity follows because \(t>0\) and the continuous function
\(\sin(t\eta)\) is not identically zero on any neighborhood of zero.
Thus at least one actual odd coefficient is nonzero for every fixed
parameter. This conclusion includes all possible zeros of individual
modal loadings; it does not presume a particular first mode survives.

Normal convergence and (23), (32) imply
\(\sum |b_nr_n(0)|^2<\infty\). Orthonormality applied to the full
series (8) therefore gives
\[
 \int_{-1}^1|J|^2=4\sum_{n\ \mathrm{odd}}|b_n r_n(0)|^2.
                                                               \tag{35}
\]
At least one summand is strictly positive by (29) and (34), and
different modes cannot cancel this norm. The entire odd function
\(J\) is nonzero. This rules out total cancellation on the disk
without exchanging an incomplete series with a trace or discarding
its high modes.

For the more explicit certificate (11), the tail estimate
\[
 \sum_{n>N}|b_n|^2
 \le C_I^2\left(\sum_{n>N}B_I^n/n!\right)^2
 \le C_I^2 e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}       \tag{36}
\]
follows by factoring the first power from the exponential tail.
The right side tends to zero, so \(N\ge1\) as specified exists.
Equations (34), (36) give
\(\sum_{n\le N,\ n\text{ odd}}|b_n|^2\ge B(t)/2\).
In particular a nonzero odd coefficient occurs among this finite
set, with no frequency exclusion. Each of its radial weights has
the positive lower bound in (29). By oddness of \(J\), (35) now gives
\[
 \int_0^1|J|^2
 =2\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2
 \ge\beta_N B(t)=L_*.                                \tag{37}
\]
The finite set is used only to lower-bound the exact nonnegative
Parseval sum. The field and its trace still contain every mode.


exec
/bin/bash -lc "sed -n '4779,4997p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. A fixed physical patch, a stable jump, and ambient H1 obstruction

Equations (23), (28), (32) give, on \(|\eta|\le2\),
\[
 |J(\eta)|\le 2C_IC_RC_S
       \sum_{n\ge0}(n+1)^2T^n/n!
 =2C_IC_RC_S(T^2+3T+1)e^T\le M.                       \tag{38}
\]
Cauchy's formula on the unit circle about any \(\eta\in[0,1]\),
contained in \(|\zeta|\le2\), also gives \(|J'(\eta)|\le M\).
Consequently the mass lost by deleting the two endpoint intervals
of length \(\epsilon\) is at most \(2\epsilon M^2\le L_*/4\).
By (37), the remaining interval has squared norm at least
\(3L_*/4\). Its length is at most one, so its maximum is at least
\(\sqrt{3L_*/4}\), and in particular is at least
\(\gamma=\sqrt{L_*/2}\). Choose a maximum point \(\eta_0\) there.
For \(|\eta-\eta_0|\le h\), the derivative bound and (13) give
\[
 |J(\eta)|\ge |J(\eta_0)|-Mh\ge\gamma/2=j_*.
\]
The interval stays in \([\epsilon/2,1-\epsilon/2]\), hence away
from the rim and center. In the physical disk,
\(\rho=a\sqrt{1-\eta^2}\) gives
\(\rho|d\rho|=a^2\eta d\eta\). Thus the complete annulus \(P\)
has area
\[
 2\pi a^2\int_{\eta_0-h}^{\eta_0+h}\eta d\eta
       =4\pi a^2\eta_0h,
\]
which proves (15). The translation phase has modulus one and is
retained throughout; it cannot remove this jump.

The trace-stability assertion is the triangle inequality:
\[
 |h_+-h_-|\ge|H_A^+-H_A^-|
                -|h_+-H_A^+|-|h_--H_A^-|\ge j_*/2.
\]
It assumes the two actual limiting traces have been supplied on the
same physical patch. It does not claim they follow from closeness
of obstacle walls alone.

For the filling estimate, the two analytic face charts from section 4
give uniform convergence
\(H_A(y\pm\delta d)\to H_A^\pm(y)\) for
\(y\in\overline P\). Choose \(\delta_0>0\) so both errors are at
most \(j_*/4\) for \(0<\delta<\delta_0\). The two height values then
differ by at least \(j_*/2\). For an \(H^1\) filling on the normal
cylinder, Fubini's Sobolev slicing property and the one-dimensional
fundamental theorem for almost every normal segment give
\[
 |v(y,\delta)-v(y,-\delta)|^2
 \le 2\delta\int_{-\delta}^{\delta}|\partial_dv(y,z)|^2dz.
\]
Integrating over \(P\) proves (16). Slicing follows, for example,
by approximating in \(H^1\) by smooth functions on this Lipschitz
annular cylinder and applying Fubini to the function and its normal
weak derivative. This bound concerns the attempted filling. No
claim about the actual edge-energy integral has been used.

Finally let \(V\) be a bounded open neighborhood of \(K\), and
suppose \(v\in H^1(V)\) equals \(H_A\) almost everywhere off \(K\).
The compact set \(\overline P\) is contained in \(V\), so some
normal cylinder about it lies in \(V\). On each of its open upper
and lower halves, \(v\) equals the respective smooth physical
branch from section 4. For almost every \(y\in P\), its normal
slice is a one-dimensional \(H^1\) function and therefore has a
continuous representative through zero. Equality almost everywhere
to the two smooth half-slices forces their one-sided limits to
equal that same representative's value. Hence
\(H_A^+(y)=H_A^-(y)\) for almost every \(y\in P\), contradicting
the pointwise bound \(|H_A^+-H_A^-|\ge j_*>0\).
This proves the asserted ambient nonextension.

## 7. Parameter and downstream boundaries

Every positive parameter is retained: \(q=ka>0\), \(t=qs>0\),
and arbitrary translation \(c\). Interior resonances do not affect
the outgoing flux or the fixed exterior inverse. No odd loading
may be assumed nonzero individually; (34)–(36) pay the existential
nonzero coefficient for every parameter. The constants are fixed
reference constants, not uniform as \(q\) or \(s\) degenerates.
At \(s=0\), the odd plane loading becomes zero; that zero-thickness
object is not an allowed obstacle here. At \(a=0\) the coordinate
family degenerates, and \(k=0\) is outside the original problem.

This proof assigns no ambient value on the rim. The analytic odd
jump has \(J(0)=0\) in the angular parameter, which is consistent
with the need to stay away from that rim when making physical face
charts. The nonextension is already forced on the fixed interior
annulus and needs no edge blow-up assertion. The longitude singularity
at the disk center is likewise avoided, without restricting any
allowed reference parameter.

The unverified zero-volume uniform-source theorem of the preceding
round is not used anywhere above. If that independent consumer is
later accepted at its stated scope, this theorem supplies its missing
actual reference non-\(H^1\) input for each exact axial oblate
spheroid. Exact ellipsoid uniqueness was already proved in C142;
that consequence would not be new exact-oblate uniqueness.

A new perturbed-oblate uniqueness family still requires production
of the actual same-\(p\) continuation on the requisite whole domain,
control of its two traces by a margin such as \(j_*/4\), the required
outer-wall/competitor access argument, and a complete permitted gate
for the combined theorem. Ordinary exterior convergence, coordinate
cut notation, or finite \(C^1\) wall closeness does not supply any
of those missing assertions. No arbitrary-incidence statement,
general CB theorem, or new physical counterexample is claimed.
<!-- END MODULE_O_PROOF -->

# Integration: fixed-height exit and all-competitor localization

All statements in this section are internal to the single conditional
theorem. Z and O refer to the complete proofs just reproduced, not to
unverified GM facts. Native fact f0504a2b98a31670 is cited only at its
accepted statement scope. Historical C142 inputs are specified below,
with exact original review and source identities in SOURCE_SCOPE.md.

## I. Physical oblate coordinates and the order of fixed choices

Use the final statement's k,d,c,a,s. Set q=ka and theta0=kd·c.
For y=x-c write v=(y·d)/a and R=(y·y)/a². For real x outside K put

    D=(R-1)²+4v²,
    t=(R-1+sqrt(D))/2,
    xi=sqrt(t),
    omega=y_perp/[a sqrt(1+xi²)]+v d/xi.               (I.1)

The roots in this real formula are positive. Indeed t is the unique
positive solution of

    |y_perp|²/[a²(1+t)]+v²/t=1.                       (I.2)

For v!=0 the left side decreases strictly from infinity to zero.
For v=0 outside K, |y_perp|>a and t=|y_perp|²/a²-1>0.
Multiplication by t(1+t) yields t²+(1-R)t-v²=0, giving (I.1).
The inverse angular vector has norm one by (I.2), and substitution
recovers X exactly. The derivative in t of (I.2) is strictly negative,
so the inverse is real analytic, including on the axis. Conversely
X has this inverse on (0,infinity)×S² and is a real analytic
diffeomorphism. In particular dxi never vanishes off K.

At a physical point X(xi,omega), eta=d·omega, algebra gives

    R=1+xi²-eta²,  v=xi eta,  D=(xi²+eta²)².           (I.3)

As xi decreases to zero these points approach K. Formula (I.1)
extends xi continuously by zero on K; the expression for t is
continuous and vanishes at every point of K. Thus xi has a maximum
on the closure of every bounded obstacle, including ones meeting K.

The complete closed sublevel K_b is exactly the closed ellipsoid in
the statement. For every point in it,

    dist(x,K)<=a b+a(sqrt(1+b²)-1)<=3ab/2   (0<b<=1), (I.4)
    |x-c|<=a sqrt(1+b²),      |(x-c)·d|<=ab.

For (I.4), project first to the disk plane and then radially onto the
closed radius-a disk. The two displacement lengths are bounded by
ab and a(sqrt(1+b²)-1); sqrt(1+b²)-1<=b²/2<=b/2.
This also covers interior points, by their smaller xi values.

The disk K has zero three-dimensional volume. Its complement is
connected because it is the image of the connected product
(0,infinity)×S² under X. These pay the two DIFFERENT hypotheses of Z.
Choose ell,r,L as in S.md and then use the whole proof Z to obtain
epsilon_0 and M_res, shrinking epsilon_0 if necessary as Z allows.
Its full original-plane equation gives the uniform bound

    ||u_B||_H1(B_L)<=C_B=M_res ||ell_p||                (I.5)

for every admissible B confined in N_epsilon_0(K). This estimate is
fixed before B, before a matched-data condition, and before any
choice of the smaller confocal core. The full source bound of Z is

    ||(Delta+k²)u_B||_H^-1(R3)
        <=(1+k²)C_chi C_B,                             (I.6)

with precisely the whole-wall positive source
(partial_nu_B U_B)dS. We do not replace (I.5) by (I.6) in the
slice argument, nor require this finite bound to tend to zero.

The complete O proof supplies P,j_*, and the actual two physical
face charts for H0. Call its angular majorant M_J. Pick delta as
in (C.2); the two face errors are at most j_*/8. Then pick b_c as
in that equation. By (I.4),

    K_b_c subset N_epsilon_0(K),      a b_c<delta/4.    (I.7)

The reference cylinder closure(P)+[-delta,delta]d is inside B_r:
its distance to c is at most a+1, whereas the chosen r has a
strict margin beyond |c|+a+1. This fixes the domain in which the
later H1 contradiction will be measured.

For x=y±delta d on either observation sheet, y in closure(P),

    xi(x)>=delta/a>4b_c,
    xi(x)²<=R(x)<=1+delta²/a²,
    xi(x)<=1+delta/a<1+1/a<ell-1/2.                    (I.8)

The middle inequality follows from R=1+xi²-eta²>=xi².
Both compact sheets therefore lie strictly inside
X((b_c,ell)×S²) and inside
X((b_c/2,ell-1/2)×S²). In particular they have neighborhoods
there; there is no trace on a boundary of the continuation region.

Here are exact path statements for the disk and this core. For any
two points X(xi_1,omega_1), X(xi_2,omega_2) with b_c<xi_i<ell,
choose h with max(xi_1,xi_2)<h<ell. Move radially at fixed omega_i
to h, then along any sphere path on the entire level xi=h, then
radially back. All segments stay in Omega_c, and hence outside
K_b_c. The same construction connects each sheet to Q_ext.
One can choose h also greater than s+3/2 when needed. Thus Omega_c
is connected and reaches an actual exterior seed around the rim
of the disk. This proves precisely the required connectivity;
we make no assertion about an arbitrary N_epsilon(K) or about
G_B with K deleted. After B is proved contained in K_b_c,
all these paths and neighborhoods are actual own fluid for B.


exec
/bin/bash -lc "sed -n '4998,5234p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## II. The exact reference C142 inputs, with oblate signs and branches

This section pays C0–C4 for A0 before using the native reference
reduction. Write z_s=sqrt(1+s²), Omega=C\[-1,1]. In C142's
principal frame (e1,e2,d), the oblate endpoint has alpha=0, f=a,

    X_C(z,omega)=c+a(z omega_perp+sqrt(z²-1) eta d),
    Phi(z,omega)=q sqrt(z²-1) eta.                     (II.1)

The square root is the single-valued branch on Omega with quotient
by z tending to one at infinity. It is positive for real z>1
and is fixed by coefficient conjugation. The variables relate
by z=sqrt(1+xi²) for real xi>0. Their complex branch points differ:
the C142 radial cut is [-1,1] in z, while the regular xi equation
has singularities ±i. No prolate sqrt(xi²-1) is used.

The exact reviewed C142 result used here is PROOF.md §§1–6 and
Lemma 8.1, with the direct alpha=0 endpoint in §9.1, at commit
f4788f132341cad3e94de5e98ab789add29b72bb; proof SHA-256
f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
Its actual original run 20261015T174455Z_bf98fee39a42 returned
correct with no critical errors and no gaps. This is historical
credit, not a verdict on this new integration.

Here is its complete used continuation/growth assertion. There is
a real complete joint orthonormal basis Y_j of the WHOLE sphere
for A=-Delta_S²+q²(1-eta²), B=-L_12², with joint eigenvalues
0<=beta_j<=lambda_j. At every index the actual outgoing radial
mode r_j=R_j^+/R_j^+(z_s) is nonzero in its normalization, and

    z²(z²-1)r_j''+(2z³-z)r_j'
          +(q²z⁴-lambda_j z²+beta_j)r_j=0.             (II.2)

The actual wall-plane coefficients are
a_j=integral_S² exp(iqs eta)Y_j dOmega. The full sums

    S0(z,omega)=sum_j a_j r_j(z)Y_j(omega),
    W(z,omega)=exp(iPhi(z,omega))-S0(z,omega)            (II.3)

and every fixed derivative converge normally on compact subsets of
Omega×Q, with all multiplicities retained. They are single-valued.
The physical field e^(i theta0)W(z(x),omega(x)) is Helmholtz on
ALL R3\K and equals U_A0 on its complete exterior.

With F^sharp(z,omega)=overline(F(bar z,bar omega)), the two amplitudes
defined BEFORE any restriction satisfy

    max(|e^(-iqz)S0|,|e^(iqz)S0^sharp|)
         <=C_A exp(B_A(1+||omega||))/|z|,
         |z|>=R_*, omega in Q.                        (II.4)

C142 pays these constants from actual fixed exterior data and full
modal estimates, not from an unknown norm of a continued field.
Its choices, in its locally defined notation, are
R_*=16(1+z_s), gamma=2+sqrt(2)q,
C_A=max(1,2 C_I C_G gamma C_S), B_A=2(a_S+8B0),
B0=exp(qs+q²), N=max(2,ceil(q²)+2),
C_S=6(N+2), a_S=N+2+2q, and
C_I=sqrt(4pi)e^(qs)[1+e^(qs)max(1,qs)]+sqrt(4pi)N!.
The constant C_G=sqrt(4pi)C_ker C_src is paid there by the actual
two Green layers with the fixed physical trace and conormal norms
and explicit kernel disk |1/z|<=1/[16(1+z_s)].
The preceding full reference module O uses that same fixed inverse
only for the initial derivative estimate, and proves its disk
limit separately. This new packet does not derive any perturbed
forward inverse or replace stage11a26's task.

For the exact C0 criterion set sigma=1, b0=z_s, Sigma=K.
Formula (I.1) together with z=sqrt(1+xi²) proves the required real
diffeomorphism and nonsingular Jacobian for all z>1, including the
axes. K is planar, compactly inside A0, at positive distance from
its wall. The reference ellipsoid has connected material, boundary
and own exterior and is legal CB. This pays C0.

Equation (II.3), its actual identification, homogeneous equation,
full derivative convergence and whole z_s-layer zero trace pay C1.
They specify the field throughout R3\K, not a formal separated germ.

For C2 use q>0, v=d, theta0=kd·c and exactly (II.1).
Both phases are retained: Phi^sharp=Phi and

    Phi-qz(d·omega)=q(sqrt(z²-1)-z)eta,
    |Phi-qz(d·omega)|<=q||omega||.                    (II.5)

The last inequality follows from the infinity-normalized root identity
sqrt(z²-1)-z=-1/[z+sqrt(z²-1)], whose modulus is less than one
on Omega (the exterior-disk Joukowski parametrization).
Thus C_Phi=q is valid; it is not zero in the oblate case.
Equation (II.4) pays C2a with C=C_A,B=B_A,Z=R_* on ALL Q.

For C3 choose real omega0!=±d and a real orthonormal tangent pair
u1,u2. The complete two rulings are

    e_±=u1±i u2,
    omega_±(mu)=omega0+e_±(mu-d·omega0)/(d·e_±).        (II.6)

Because omega0·e_±=e_±·e_±=0, both full lines lie in Q.
If d·e_±=0, reality gives d·u1=d·u2=0, forcing omega0=±d.
Their denominators are consequently nonzero, and
||omega_±(mu)||<=1+sqrt(2)(|mu|+|d·omega0|)/|d·e_±|.
The Jacobian near every real point was paid above. Both complete
functions W and W^sharp are restricted to the SAME line. This
pays C3 without inferring reflected data from a different incidence.

For C4 the exact C142 Lemma 8.1 applies at alpha=0. We reproduce
its whole-layer mechanism to fix its range. If W(u,.)=W(v,.)=0
on S² for 1<u<v, the complete joint coefficients rho_j of W obey

    (T rho_j')'+(q²z⁴-lambda_j z²+beta_j)rho_j/T=0,
    T=z sqrt(z²-1),   rho_j(u)=rho_j(v)=0.

Multiplication by conjugate(rho_j) and integration give

    integral_u^v T|rho_j'|²
      +integral_u^v (lambda_j z²-beta_j)|rho_j|²/T
       =q² integral_u^v z⁴|rho_j|²/T.                 (II.7)

Since 0<=beta_j<=lambda_j, every mode with
lambda_j>q²v⁴/(u²-1) vanishes exactly. Compact resolvent leaves
finitely many modes, with every multiplicity included. Their
nonsingular real ODEs continue to z>1. With
V_j=(z²(z²-1))^(1/4)rho_j, the equation is
V_j''+(q²+potential_j)V_j=0, where potential_j is real and
O_j(z^-2). The energy |V_j'|²+q²|V_j|² has derivative bounded
in modulus by |potential_j| times that energy divided by q.
Gronwall bounds it at infinity, hence rho_j=O_j(1/z).
The resulting FINITE exact sum is a smooth Helmholtz field off K
and O(1/|x|). It equals the full actual continuation on the open
shell. Unique continuation in the connected exterior of the
smaller whole confocal ellipsoid carries this equality to infinity,
where the actual field is p+O(1/|x|), |p|=1: a contradiction.
Thus a second whole layer cannot vanish. This is exactly the
current-coordinate C142 certificate, not an extension of C048's
prolate-only whole-layer statement. It gives C4 on either side
of z_s, since the z_s-layer already vanishes.

The remaining reviewed analytic input in f0504 part 4 is also
available at exactly its stated scope: a closed connected pure
analytic curve in C_mu×(C_z\[-1,1]), radially bounded over bounded
mu disks and satisfying
|Im(q_*(mu-1)z)|<=L_*(1+|mu|), q_*>0, r_*>=4,
L_*>=q_*r_*, has constant z if it contains a point with real z>1.
Its accompanying local-branch statement includes the closed pure
curve part, all ramified branches and closed connected curve
components. This is C142 Lemma 6.1's full reconstruction of C140
Lemmas 5.1–5.2 and C139 §2.2. Its compact-cut maximum comparison
retains nonzero costs at all added segment ends; it assumes no
global proper projection or finite sheet count. The exact original
carrying proof and original review were read.

All C0–C4 and declared analytic inputs of native fact
f0504a2b98a31670 part 4 have now been certified. That accepted
part gives that the actual exterior nonzero set
G_A0\{U_A0=0} is polygonally path connected and contains a full
far exterior. In particular every complete component is unbounded.
This is exactly condition (W) needed by its part 2. Bare
ellipsoid identifiability was not substituted for (W).

## III. One reference physical complex tube, including both axes

Work on the fixed compact Acal of (C.3). On its real points,
the discriminant D of (I.1) is strictly positive and the positive
root t is strictly positive. Compactness gives positive minima.
The polynomials R,v,D are now evaluated using the complex bilinear
dot. By uniform continuity, choose tau_geom>0 so that on a
neighborhood of closure(T_(2tau_geom)(Acal)) the principal square
root of D is defined by Re D>0, t has positive real part, xi=sqrt(t)
has positive real part, and sqrt(1+xi²) is the branch positive on
the real shell. Decrease this width to make z=sqrt(1+xi²) have
Re z>1 throughout. All operations in (I.1) are holomorphic there
and commute with conjugation. The angular inverse lies in Q by
the same algebra as (I.2); the real inverse identities extend
holomorphically.

Define H0 there by the actual C142 composition (II.3). It is
holomorphic. Its holomorphic Helmholtz expression vanishes on the
real open shell, so successive one-variable identity theorems
give zero on a complex neighborhood; then identity on the connected
tube gives zero throughout. The tube is connected because it is
the union of intersecting balls centered along the connected shell
Acal. This supplies the reference realization requested in C.3.

For every holomorphic physical field F on one of these conjugation-
invariant domains define F^sharp(zeta)=overline(F(bar(zeta))),
where zeta is the physical point in C3. This is holomorphic on the
same domain. This physical reflection agrees with coefficient
reflection after composition with the inverse coordinates, which
commute with conjugation. It is distinct from an extra incident field.

Now fix the S,tau of F1. Set
b_-=b_c/2, b_+=ell-1/2, I=[b_-,b_+] and
K_w=X(I×S²). Let R_h={xi in C:dist(xi,I)<h}.
Choose h,tau_ang>0 so small that

    closure(R_4h) is in Re xi>0 and |Im xi|<1/2,
    4h<b_-/4, 4tau_ang<min(S,b_-/4),
    a[(M_r+1)4h sqrt(1+32tau_ang²)
       +sqrt(1+b_+²)(4tau_ang+8tau_ang²)]<tau/2.       (III.1)

Here M_r is a fixed bound on the derivative of sqrt(1+xi²)
on a preliminary closed convex neighborhood of I avoiding ±i.
All these choices exist by decreasing h,tau_ang. For j=2,3,4 let

    U_j=R_(jh)×Q_(j tau_ang),       Omega_j=X(U_j).     (III.2)

For omega=u+iv in Q_4tau_ang, u·v=0, |u|²=1+|v|².
With e=u/|u|, one has
||omega||<=sqrt(1+32tau_ang²),
||omega-e||<=4tau_ang+8tau_ang².
Comparison to X(xi_r,e), xi_r in I with |xi-xi_r|<=4h,
then gives exactly the upper displacement in (III.1).
Thus closure(Omega_4) is compactly contained in T_tau(Acal).

We verify that these are physical biholomorphic domains, not only
parametrized images. On U_4, using eta=d·omega,

    Re(xi²+eta²)
       >=(b_--4h)²-(4h)²-(4tau_ang)²>0.

Equations (I.3) hold algebraically. The physical principal root
sqrt(D) equals xi²+eta², because this root has positive real part.
Formula (I.1) therefore yields t=xi² and then the same xi, as
Re xi>0. Its angular formula recovers exactly omega. Hence X
has a holomorphic inverse and full rank on U_4, including the two
real axes. Its derivative obstruction xi²+eta²=0 is excluded
explicitly. Consequently Omega_j are open, conjugation invariant,

    K_w subset Omega_2,
    closure(Omega_2) compactly inside Omega_3,
    closure(Omega_3) compactly inside Omega_4.          (III.3)

The sets Q_t are connected: for u+iv as above the path
lambda ->sqrt(1+lambda²|v|²)e+i lambda v joins it to e in Q_t,
and S² is connected. All products are bounded. Their definition
uses the SAME supplied H_g on the one tube, by restriction; no
new germ or new inner depth is requested.


codex
The uniform inverse argument does not require the thin core to have small capacity: its fixed-ball compactness argument uses zero volume and a connected complement. The reference jump proof also retains all odd modes and rules out cancellation for every allowed parameter.
exec
/bin/bash -lc "sed -n '5235,5500p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## IV. The reference quotient: meridional carriers and axial fibers

Axial symmetry of the reference and the ORIGINAL plane puts the
full reference field in the B=0 sector. The detailed proof and
normalizations are internal module O, §1. In C142 variables this
means

    W(z,omega)=w(z,eta),    eta=d·omega,                (IV.1)

where w is single-valued holomorphic on Omega×C; normal convergence
follows either from O's entire angular bounds on each compact
and C142's radial compact bounds, or directly by restriction of
the full field to the fixed ruling

    omega(mu)=e1-i mu e2+mu d.                         (IV.2)

It lies in Q, satisfies d·omega(mu)=mu, and is exactly (II.6)
with omega0=e1, u1=e2, u2=d and the plus sign. The B=0 expansion
is a sum of entire functions of eta, so (IV.1) holds on all Q.
The reflected field likewise equals w^sharp(z,eta).
In particular restricting W^sharp to (IV.2) is the SAME meridional
w^sharp; one is not reflecting the line in place of the full field.

Every nonconstant common curve germ of w,w^sharp through any
(z,eta) with real z>1 has constant z. To see the exact premises,
(II.4) on (IV.2) gives the two amplitudes and local radial
boundedness, and (II.5) retains the oblate phase correction.
At common zeros,

    exp(i(Phi-qz))=e^(-iqz)S0,
    exp(-i(Phi-qz))=e^(iqz)S0^sharp.

The larger modulus, followed by logarithms and the bound (II.5),
gives |Im(qz(mu-1))|<=L_line(1+|mu|) with finite fixed L_line,
including bounded z by direct estimation. The common set is
proper, since at mu=0 and large positive real z the incident
value has modulus one and S0=O(1/z).
The local analytic branch statement produces a closed connected
pure curve carrier for any common curve germ. The compact-cut
law in II makes z constant on that carrier. This argument is the
exact same-line C142 Lemma 6.2, with no reality condition on mu.

Since w(z_s,eta)=0 on the real interval and is entire in eta, it
vanishes identically there. Define the holomorphic quotients on
Omega×C, removing the apparent wall pole,

    r0(z,eta)=w(z,eta)/(z-z_s),
    r0^sharp(z,eta)=w^sharp(z,eta)/(z-z_s).             (IV.3)

The radial integral of the derivative defines them jointly across
z=z_s. Moreover r0(z_s,.) is not identically zero. Otherwise the
reference field and its full gradient would vanish on its entire
wall: the angular derivatives of the zero wall trace vanish, and
the radial derivative would vanish as well. The real coordinate
map has full rank, so both physical Cauchy traces would be zero.
Extending the actual field by zero through a small wall patch
would produce a distributional Helmholtz solution (both interface
terms vanish). Its harmonic lift exp(kt)U(x) in one extra real
variable is weakly harmonic, hence real analytic; zero on the
material side would continue to the whole connected own exterior.
This contradicts U=p+O(1/|x|), |p|=1.
This proves generic wall multiplicity one while permitting arbitrary
individual higher-multiplicity or critical angular zeros.

At every (b,eta_*) with real b>1 the common-zero germ of
r0,r0^sharp is empty or zero dimensional. A nonisolated common
zero would contain a nonconstant local analytic curve branch,
also common to w,w^sharp. The previous carrier argument forces
z=b constant. If b!=z_s its nonconstant angular projection makes
w(b,.) identically zero, contrary to C4. If b=z_s it instead
makes r0(z_s,.) identically zero, contrary to the Cauchy argument.
This handles singular and ramified branches as well as smooth ones.

On Omega_4 let h0=H0∘X and define the actual reference quotients

    P0=H0/(xi-s),       Q0=H0^sharp/(xi-s).

They extend holomorphically across the known wall. On product
coordinates their relation to (IV.3) is

    P0∘X=e^(i theta0) [(xi+s)/(z+z_s)] r0(z,eta),
    Q0∘X=e^(-i theta0)[(xi+s)/(z+z_s)] r0^sharp(z,eta),
    z=sqrt(1+xi²).                                   (IV.4)

The multiplier is a holomorphic unit near the whole real shell.
The derivative dz/dxi=xi/z is nonzero there. Thus at a real
common zero the meridional common-zero germ is isolated also in
(xi,eta). Locally the full common-zero set is contained in one
fiber of (xi,omega)->(xi,d·omega). In the frame e1,e2,d that fiber is

    xi=b, omega3=eta_*, omega1²+omega2²=1-eta_*².      (IV.5)

It has complex dimension one. At eta_*=±1 it is the union of
the two lines omega1+i omega2=0 and omega1-i omega2=0; their
intersection and projection criticality are retained. At other
values it is a complex curve. Biholomorphy from III therefore gives

    dim_C({P0=Q0=0},x)<=1 for EVERY x in K_w.           (IV.6)

This is the required three-variable assertion. It follows from
the exact oblate full field and its wall quotient, not from the
bare exact-ellipsoid uniqueness conclusion and not from a claim
that all reference zeros are regular.

## V. Fixed proper projections and stability for the full complex pair

We give the local dimension argument for changing functions, rather
than interpreting a fixed-map semicontinuity theorem as a theorem
about arbitrary shape parameters.

The exact complex-analysis inputs are the following. In a complex
space whose global holomorphic functions separate points, every
compact analytic subset is finite. A proper holomorphic map with
finite fibers has source dimension at most target dimension.
These are Jean-Pierre Demailly, Complex Analytic and Differential
Geometry, version 2012-06-21, Chapter II Theorem 5.9 and Lemma 8.1(a),
printed pp.104,116; the side-boundary method is in the full proof of
Proposition 8.2, pp.116–117. Here the fibers lie in an open ball in C²,
whose two coordinate functions separate points, and “finite map”
means precisely proper with finite fibers. All source spaces are
analytic subsets of finite-dimensional complex manifolds.
The exact statements, definitions and these proofs were read from
the fixed primary text; no infinite-dimensional parameter theorem
or smooth-transversality assumption is being invoked.

At x in K_w with (P0,Q0)(x) nonzero, choose a small ball with compact
closure in Omega_2 on which the norm of the pair has a positive
minimum. Small uniform pair perturbations are zero-free there.

At a common zero x, (IV.6) gives finitely many local positive-dimensional
irreducible components, each a complex curve. Choose a complex
linear coordinate w, centered at x, which is not identically zero
on any of these finitely many germs. Forbidden linear forms constitute
a finite union of proper linear subspaces, so such a coordinate
exists. Complete it to coordinates (w,zeta), zeta in C².
The intersection of the reference analytic set with w=0 is isolated
at x. Choose a sufficiently small closed fiber ball Bbar_beta in
that plane containing no other zero. Its boundary has a positive
joint margin. Continuity then gives alpha>0 such that

    closure(Delta_alpha)×closure(B_beta) compactly inside Omega_2,
    m_x=min_(closure(Delta_alpha)×partial B_beta)
                       (|P0|²+|Q0|²)^(1/2)>0.        (V.1)

A zero-dimensional reference germ has the same construction.
No differential of the pair is required to be nonzero.

For any holomorphic P,Q on Omega_2 with
sup_Omega_2(|P-P0|+|Q-Q0|)<m_x/2, the common zero set misses the
entire side boundary in (V.1). Its projection from
Delta_alpha×B_beta to Delta_alpha is proper: the preimage of a
compact base set is closed in its product with the closed fiber
ball and cannot meet the fiber boundary. Each fiber is consequently
a compact analytic subset of the open ball B_beta. The stated
compact-analytic-set result makes it finite. The finite-map dimension
bound gives complex dimension at most one. Equivalently a hypothetical
component of dimension at least two has, on its regular maximum-rank
stratum, positive-dimensional fibers over a one-dimensional base,
contradicting finiteness. This argument includes all singular points
and all components.

Take smaller neighborhoods compactly inside these products or
zero-free balls. A finite collection covers the compact K_w.
The minimum of their positive margins gives eta_*>0, and their
union gives an open V, K_w subset V compactly inside Omega_2, such that

    sup_Omega_2(|P-P0|+|Q-Q0|)<eta_*
       implies dim_C({P=Q=0},z)<=1 for every z in V.   (V.2)

Every chart, projection, side boundary, and positive tolerance has
now been fixed from the reference and the supplied positive tube
width, before g,H_g or B.

## VI. The actual moving-wall division and both conjugate equations

Let e=||g||_S. Initially require

    e<min(epsilon_F,s/4,1/4,h/2).                     (VI.1)

The known material (C.1) is legal. Its wall is the embedded smooth
graph of S² under the real diffeomorphism X. Since s+g>=3s/4>0,
the complete material includes N_(s/2), so it is open at K.
Decreasing xi at fixed omega reaches this connected open ellipsoid,
proving material path connectedness. The full wall is connected,
and increasing xi reaches one outer level from every exterior
point, proving its complete exterior connected. These facts
also identify the entire boundary, with the stipulated one-sided
property. In particular K_b_c is compactly inside D_g.

For the wall identity we must use the actual field, not merely the
formal graph equation. The real region

    E_g={X(xi,omega):s+g(omega)<xi<ell, omega in S²}

is connected: increase xi to a fixed level above s+1/4, connect on
that sphere, then decrease. It lies in the true G_D_g and in the
supplied tube, and contains Q_ext. F3 and F4 give H_g=U_D_g on
E_g by unique continuation. Smooth actual Dirichlet traces and
holomorphic continuity to the wall give

    H_g(X(s+g(omega),omega))=0 for all real omega.     (VI.2)

Write h_g=H_g∘X on U_4. Since e<h/2, the complex graph s+g
lies in R_h. The function h_g(s+g(omega),omega) is holomorphic
on Q_(4tau_ang). A holomorphic function vanishing on the real
sphere vanishes on that connected quadric neighborhood: in local
charts omega=(u1,u2,sqrt(1-u1²-u2²)) after a real rotation,
apply the one-variable identity theorem in u1 and then u2, and
then continue over the connected Q_(4tau_ang). The same argument
on Q_S gives g^sharp=g. Therefore (VI.2) holds for every complex
omega in Q_(4tau_ang), for h_g and h_g^sharp.

Define the actual known-wall factor in the physical coordinates by

    f_g(z)=xi(z)-s-g(omega(z)).                        (VI.3)

It is holomorphic on Omega_4 and fixed by sharp. On U_2 set

    P_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g
          (s+g(omega)+u[xi-s-g(omega)],omega)du,
    Q_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g^sharp
          (s+g(omega)+u[xi-s-g(omega)],omega)du.        (VI.4)

The radial stadium R_2h is convex and contains both endpoints
of each segment. Holomorphic parameter integration therefore
defines holomorphic quotients, and the fundamental theorem of
calculus and the exact complex wall identity give

    H_g=f_g P_g,      H_g^sharp=f_g Q_g on Omega_2.    (VI.5)

Thus division is paid jointly THROUGH the known wall, even at its
critical field zeros. No positive lower bound on |f_g| or on the
known conormal is used.

Put d_H=sup_T_tau(Acal)|H_g-H0|<=m(e), and let

    M2=sup_(closure(R_3h)×closure(Q_2tau_ang))
                                  |partial_xi² h0|<infinity.

For every xi in R_2h the radial disk of radius h is contained in
R_3h. The same full-tube error and Cauchy's estimate give
|partial_xi(h_g-h0)|<=d_H/h on R_2h×Q_2tau_ang.
In the baseline integral with g=0, the reference arguments in
(VI.4) differ by (1-u)g(omega). Their joining segment remains in
R_2h. Integrating its derivative bound gives

    sup_Omega_2 |P_g-P0| <=d_H/h+(M2/2)e,
    sup_Omega_2 |Q_g-Q0| <=d_H/h+(M2/2)e.               (VI.6)

Conjugation invariance makes the reflected bound identical. The
integral formula is proved here directly; it is not a black-box
division assertion for an unspecified parameter topology.

If

    e<eta_*/[4(1+M2)],       m(e)<h eta_*/8,            (VI.7)

the sum of the bounds in (VI.6) is less than eta_*. By (V.2),

    dim_C({P_g=Q_g=0},z)<=1 for every z in V.           (VI.8)

This is the entire perturbed off-core common-zero estimate,
including the axial and critical strata identified in IV.


exec
/bin/bash -lc "sed -n '5501,5807p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## VII. Full ambient C1 realization and the native all-competitor entry

Choose a fixed real smooth chi with compact support in
(s/2,s+1/2), values in [0,1], equal to one near s. For real
xi>0, omega in S² set

    t_g(xi,omega)=xi+chi(xi)g(omega),
    Psi_g(X(xi,omega))=X(t_g(xi,omega),omega).          (VII.1)

Set Psi_g to the identity near K. The definitions agree, because
chi vanishes on a full neighborhood of the lower radial end.
If e<[2(1+||chi'||_infinity)]^-1, then partial_xi t_g>1/2.
At each fixed angle t_g is a smooth increasing diffeomorphism of
(0,infinity) onto itself, equal to the identity near both ends;
its inverse is smooth in the angle by that strict derivative.
Formula (I.1) consequently makes Psi_g a global smooth ambient
diffeomorphism, identity off the fixed compact support shell.
No coordinate singularity at K is differentiated.

Since chi(s)=1, monotonicity sends (0,s) exactly onto
(0,s+g(omega)); it fixes K. Thus

    Psi_g(A0)=D_g                                    (VII.2)

for the entire material, not only the boundary.

For every fixed S>0, finitely many sphere charts with complex
polydisk closures in Q_S give by Cauchy's estimate a fixed
C'_S bounding the first real angular chart derivatives of g
by C'_S e. Each g is smooth, with no uniform higher derivative
bound needed. On the support shell enlarge the xi interval to
[s/4,s+1] and require e<min(s/4,1/4). In each of a fixed finite
atlas write Y=X^-1 and F_g(xi,u)=(xi+chi(xi)g(u),u).
Let M_X,M_Y>=1 bound DX,D²X and DY on these fixed enlarged
chart domains, including all chart metric constants. Then

    |F_g-id|<=e,
    ||DF_g-I||<=(||chi'||+||chi|| C'_S)e,
    D Psi_g-I
       =[DX(F_g)-DX]DY+DX(F_g)(DF_g-I)DY.             (VII.3)

Integration of D²X along the radial segment bounds the first
difference by M_X e, and |Psi_g-id|<=M_X e.
Taking the finite maximum and using identity outside the support
gives the FULL ambient norm bound

    sup_R3 |Psi_g-id|+sup_R3 ||D Psi_g-I||<=C_map e,
    C_map=M_X[1+M_Y(1+||chi'||+||chi|| C'_S)].          (VII.4)

All these constants are fixed before g. The support and
closure(D_g) lie inside B_r(0), by the explicit level ell and
r choices in S.md. Take the three distinct origin-centered radii
for the native theorem to be R_native=r, S_native=r+1,
L_native=L=r+3. Psi_g is the identity outside B_(r+1).

Section II established the EXACT condition (W) for A0 using
native f0504a2b98a31670 part 4 only after all C0–C4 inputs.
Its accepted part 2, with these radii, now supplies a fixed
delta_amb>0 such that

    sup|Psi-id|+sup||D Psi-I||<delta_amb

for a smooth map identity outside B_(r+1) gives, for every legal
matching B of D=Psi(A0),

    O_D=empty,
    B!=D implies closure(B) compactly contained in D. (VII.5)

Here E(D,B) is the unbounded component of G_D intersection G_B,
and O_D=G_D\closure(E(D,B)) is the COMPLETE known-side filled
open region, including all hidden common-fluid components.
That accepted theorem has no initial B size, norm, topology,
analytical regularity, focal-containment or nesting premise.
Its part 0 pays the actual zero-extension H1 and material-volume
continuity used in part 2. We do not infer a small closed-defect
capacity from the C1 bound.

Imposing e<delta_amb/[2(1+C_map)] pays the native hypothesis
by (VII.4). We have now earned strict nesting for every distinct
matching B without presuming any unknown response bound.

## VIII. Every distinct matching competitor is forced into the fixed core

Suppose B is a legal competitor with the same full FF4 data as D_g,
and B!=D_g. Section VII gives closure(B) compactly inside D_g.
The outgoing difference has zero full far field, so Z §2's
complete harmonic Rellich implication gives equality outside a
large sphere. Since G_D_g is connected and contained in G_B,
unique continuation gives

    U_B=U_D_g on ALL G_D_g.                           (VIII.1)

Only this paid actual domain is compared at this stage.

Let b_B=max_closure(B) xi, using the continuous extension of xi.
Since D_g has xi<s+g off K, compact strict nesting gives
b_B<s+e<ell-1/2. Also b_B>0 because a nonempty open material
cannot be contained in the zero-volume K.

If b_B>b_c, let x_* be a maximizing point. It lies off K.
It lies on partial B: if it were interior material, increasing
the nonsingular xi coordinate a little would contradict the
maximum. The entire open confocal shell

    S_B={x:b_B<xi(x)<ell}                             (VIII.2)

is actual own fluid for B, lies in the supplied real tube and
is connected by the explicit paths of I. It contains Q_ext,
because b_B<s+1/4. On that seed, F4 and (VIII.1) identify
H_g with U_B. Both solve Helmholtz on all S_B, so they agree
there by unique continuation.

Write x_*=X(b_B,omega_*). Its increasing radial path
X(b_B+t,omega_*), t>0, stays outside the WHOLE closure(B)
by maximality. Its initial part is in S_B and it reaches
the actual known exterior. Choose a sufficiently small actual
one-sided wall box at x_*, with compact closure in

    D_g intersection V intersection {b_c/2<xi<ell-1/2}.

Its exterior half-box is connected. The initial radial path
lies in it for small positive t and intersects S_B in an open
set. Unique continuation from that intersection gives H_g=U_B
throughout that actual fluid half-box. On its open wall patch M,

    H_g=0,       grad H_g=q_B nu_B,
    q_B=partial_nu_B U_B,                             (VIII.3)

with the original unnormalized field and material-to-fluid normal.

The actual q_B cannot vanish on all M. Otherwise the same
zero-extension Cauchy argument proved in IV, now for the actual
connected own exterior G_B, would give U_B=0 everywhere there,
contrary to its coefficient-one incident plane at infinity.
Choose y in M with q_B(y)!=0. Pick a constant unit phase alpha
so Re(alpha q_B(y))!=0. The real analytic function
Re(alpha H_g) has nonzero gradient there and a real analytic
zero surface. The smooth wall contained in that surface has
the same tangent dimension and projects diffeomorphically to
the common tangent plane; uniqueness of the implicit graph
makes them equal locally. This DERIVES a real analytic actual
wall patch. No analyticity hypothesis on B was used.

The holomorphic function

    A_h=(alpha H_g+bar(alpha) H_g^sharp)/2

has nonzero differential at y and is fixed by sharp. Its
complex zero graph is a smooth complex hypersurface of
dimension two. Its real graph is the wall just obtained.
Restrict H_g and H_g^sharp to this graph. They vanish for both
real graph parameters, so two successive identity theorems
make them vanish on the whole complex hypersurface germ.
Both equations, and both wall parameters, have been retained.

Because y is strictly inside D_g and off K, f_g(y)<0 in
(VI.3). It is a holomorphic unit on a small neighborhood.
Equation (VI.5) therefore puts this complex hypersurface in
{P_g=Q_g=0}, contradicting (VI.8) at y in V.

This rules out b_B>b_c. Hence every such distinct matching
competitor would have

    closure(B) subset K_b_c.                         (VIII.4)

The maximum was taken over the ENTIRE compact obstacle.
No radial representation of B, second whole confocal wall,
regularity of every zero, removal of hidden material, or
containment of the focal disk has been assumed. Its small
wall box and nonzero-conormal point may depend on B; no
constant or threshold in the proof depends on those choices.

## IX. Fixed-height energy excludes the whole core-contained competitor

By (VIII.4) and (I.7), the uniform inverse applies to this actual
B and gives (I.5). The fixed domain Omega_c of (C.4) lies wholly
in its actual G_B. It is connected and contains Q_ext and
neighborhoods of both observation sheets, by the explicit
radial/sphere paths in I. On Q_ext, (VIII.1) and F4 give equality.
Unique continuation of the SAME H_g and actual U_B on Omega_c gives

    U_B(y±delta d)=H_g(y±delta d) for y in closure(P), (IX.1)

including neighborhood traces. This argument does not claim
G_B\K is connected and does not assign values in a hidden
component by analytic continuation without a path.

If also m(e)<j_*/8, reference face approximation (C.2) and F5
give, for every y in P,

    |H_g(y+delta d)-H_g(y-delta d)|
      >= |H0^+(y)-H0^-(y)|
         -|H0(y+delta d)-H0^+(y)|
         -|H0(y-delta d)-H0^-(y)|
         -|H_g(y+delta d)-H0(y+delta d)|
         -|H_g(y-delta d)-H0(y-delta d)|
      >= j_*/2.                                     (IX.2)

There are four separate errors, each at most j_*/8.
The finite height delta was fixed before core, tube and g.

The actual material-zero extension u_B is in H1 on the ENTIRE
normal cylinder C=P+(-delta,delta)d by Z §1. It fills any
material pieces by zero and retains the actual field on every
fluid piece. No homogeneous equation through a material wall
is asserted. Its upper and lower traces equal (IX.1), since
the sheets have neighborhoods in actual fluid. For almost every
y in P its normal slice is a one-dimensional H1 function and

    |u_B(y+delta d)-u_B(y-delta d)|²
         <=2delta integral_(-delta)^delta
                             |partial_d u_B(y+td)|²dt.

This is the one-dimensional fundamental theorem and
Cauchy–Schwarz; Sobolev slicing follows by H1 approximation
on this fixed Lipschitz annular cylinder and Fubini.
Integrating and using (IX.2), the inclusion C subset B_L,
and (I.5) gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_C |partial_d u_B|²
          >= |P|j_*²/(8delta)
          > C_B².                                   (IX.3)

Thus no distinct core-contained matching B exists.
Together with VIII and the native reduction this proves (C.6).

The entire source accounting is preserved. For each such
hypothetical strict pair,

    T_B=(Delta+k²)u_B=(partial_nu_B U_B)dS_partial B,
    T_D=(Delta+k²)u_D=(partial_nu_D U_D)dS_partial D,
    T_B-T_D=(Delta+k²)(u_B-u_D).

Equality on G_D and the zero materials give
u_B-u_D=1_(D_g\closure(B))U_B almost everywhere on R3.
This retains the WHOLE shell and all original source walls.
Estimate (I.6) is still valid for the entire T_B, but the
contradiction uses the actual H1 budget, not a source norm
substituted for a slice energy. No limiting screen, vanishing
source on K or Mosco convergence has been selected.

## X. Final thresholds, quantifiers and precise remaining input

Here is the complete admissible order, including every shrinking step.

1. Fix k,d,c,a,s, then ell,r,L, the disk K and the original plane.
   Use the internal Z proof to choose epsilon_0,M_res and C_B.
2. Use the internal O proof to choose P,j_*,M_J. Choose one
   reference approximation height delta as (C.2), with
   |P|j_*²/(8delta)>C_B².
3. Choose b_c satisfying (C.2), and fix Acal, Omega_c,
   Sigma_±, Q_ext, I,K_w. Establish their exact containment and
   paths as I. Choose tau_geom by III. All of these precede g.
4. Obtain S,tau,epsilon_F,m and the actual field supply F1–F5
   from the independent forward task. A smaller positive tau
   may be obtained by restriction; all errors concern the same
   actual H_g. There is no requirement to shrink b_c or delta
   after this supply.
5. For that fixed tau and S choose h,tau_ang and Omega_2,3,4
   by III. Fix the baseline zero-set products, V,eta_* in V
   and M2 in VI. Certify C0–C4/W as II; choose chi,C_map and
   delta_amb for the actual global ambient map as VII.

Let

    epsilon_geom=min(s/4,1/4,h/2,
                         [2(1+||chi'||)]^-1),
    epsilon_pair=eta_*/[4(1+M2)],
    epsilon_map=delta_amb/[2(1+C_map)],
    theta_H=min(j_*/8,h eta_*/8).

Because m(e)->0, choose epsilon_error>0 with
m(e)<theta_H for every 0<=e<epsilon_error.
Finally choose any positive

    epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                        epsilon_map,epsilon_error). (X.1)

All inequalities in VI–IX are then strict as needed for all
||g||_S<epsilon. The only dependence on the forward quantitative
constant is through this last size choice. For m(e)=C_F e one
may take epsilon_error<=theta_H/[2(1+C_F)].
No radius, height, core or complex domain is chosen from B.
Constants may deteriorate at a fixed small positive core or
height; the proof never sends delta to zero after selecting g.

This completes the author proof of the conditional consumer
for EVERY fixed genuine axial oblate reference. The only
independent mathematical interface remaining in this result is
F1–F5 for the actual perturbed original-plane field. The off-core
quotient, both conjugate equations, finite projection stability,
critical and axial fibers, actual accessible nonzero conormal
patch, all-competitor reduction and positive-capacity exit have
all been supplied internally or through the exact accepted
native theorem with its hypotheses paid.

This last completeness assessment is author judgment, not a
verifier verdict. The modules and this integration are still
unverified; no native fact has been written. The exact C142
ellipsoid theorem, C048 fixed-domain foundation and C043phase032
mass/mask/two-source result keep their original scopes. The
accepted prolate theorem 536348d713ad1b11 supplies architectural
comparison only; its small-capacity exit is not used. General
CB uniqueness and nonaxial known-reference perturbations remain
outside this conditional theorem.
<!-- END COMPLETE_CONSUMER_PROOF -->

exec
/bin/bash -lc "sed -n '5809,6043p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
<!-- BEGIN FINAL_UNCONDITIONAL_INTEGRATION -->
# Final integration: supplying F1–F5 and proving the unconditional theorem

F and C below mean the complete internal statement/proof blocks above.
Neither name is a citation to an unverified external lemma. Their proofs
are part of this manuscript. We now check their common physical object,
all quantifiers, the complex-domain restriction and the final conclusion.

## A. One fixed experiment and one whole material

Fix the k,d,c,a,s of the final theorem. Both blocks use
p(x)=exp(ik d·x), with coefficient one, the same physical map X,
the same closed radius-a disk K in the plane perpendicular to d,
and the same whole graph material D_g. Their real inverse formulas
are identical: C's dimensionless discriminant is a^(-4) times
F's discriminant, and both select the unique positive xi off K.
In particular the set denoted E in F equals A0 in C, including
the open neighborhood of the disk within its material. No boundary-only
identification is being used.

F writes U_D=p+u_D with u_D outgoing. C writes U_D=p+s_D and reserves
u_D for the material-zero extension of U_D. These are notation changes
only; physical U_D and FF4 in the two blocks are exactly the same.
Every comparison in the integration concerns U_D. Every filling or
budget norm concerns C's ambient u_D. The plane is never normalized
by a continued-field norm, a flux, a source or a modal coefficient.

The two constructions of the reference also coincide. F §§3–8
construct its field from the full original-plane load and identify
it with the actual reference field on all G_A0. C's reference H0 is
the exact C142 physical continuation on all R³\K. Both solve the
real Helmholtz equation on that entire domain. It is connected,
as shown independently by the real coordinate diffeomorphism.
Their equality on G_A0 therefore gives equality everywhere on R³\K.
This identifies the reference value without any angular basis choice.
In particular F's reference face limits on a fixed interior annulus
are C's physical face limits. F's area-orthonormal sphere basis and
O's L²(-1,1)-orthonormal basis need not be identified coefficientwise;
O explicitly accounts for the factor sqrt(2pi) in its own proof.

## B. Fixed budget, reference height and then the thinner core

Follow C's order, without a perturbation or a competitor present.
Put ell=s+2+1/a, r=|c|+a sqrt(1+ell²)+2 and L=r+3.
The disk K has zero three-dimensional volume and connected complement.
The complete internal Z proof gives epsilon_0>0 and a finite M_res
for every individually smooth admissible B confined in
N_epsilon_0(K), including its entire anti-dual inverse. With its
fixed total-field load ell_p, put C_B=M_res||ell_p||_(H¹(B_L)').
This is an independently established bound for the actual whole
material-zero total field whenever that confinement is later proved.
No matching assumption occurs in selecting epsilon_0 or C_B.

Use the complete internal O proof to fix its annulus P and j_*>0.
We use these same P and j_* at every subsequent consumer step.
O gives uniform physical reference limits on closure(P), on both
sides of the disk. Select one delta>0 with

    delta<min(1, |P|j_*²/[16(1+C_B²)]),
    sup_(y in closure(P)) |H0(y±delta d)-H0^±(y)|<=j_*/8

for both signs. These conditions are simultaneous because the
reference limits are uniform and the first upper bound is positive.
In particular |P|j_*²/(8delta)>C_B². Select next

    0<b_c<min(1,s/4,epsilon_0/(4a),delta/(4a)).

Set Acal=X([b_c/4,ell]×S²),
Sigma_±=closure(P)±delta d, Q_ext=X((s+1,s+3/2)×S²), and
Omega_c=X((b_c,ell)×S²), exactly as in C. No later step changes
delta, b_c or these sets. C I proves all inclusions, including
K_b_c subset N_epsilon_0(K), both observation sheets strictly
inside Omega_c, the whole normal cylinder inside B_r, and fixed
radial/sphere paths in Omega_c joining both sheet neighborhoods
to the actual seed. All this geometry precedes any B.

The full C III reference construction gives tau_geom>0 and its
single holomorphic realization of H0 on T_(2tau_geom)(Acal).
Its real inverse coordinates are nonsingular, including at both
axes. This is the reference tube used in the remaining argument.

## C. The global forward field supplies the entire tube interface

Apply the complete construction F at this fixed reference. It gives
a finite angular width S, a positive forward radius epsilon_fwd,
a finite C_F and a connected conjugation-invariant open physical
domain mathcal D in C³ containing ALL R³\K. For every allowed
g with ||g||_S<epsilon_fwd, its actual field has one holomorphic
Helmholtz continuation H_g on mathcal D, with

    sup_mathcalD |H_g-H_0^F|<=C_F||g||_S.             (J.1)

The choices in F depend only on k,d,c,a,s. We may either perform
them now or keep the same choices made earlier from that reference.
They do not depend on the height/core or create a reverse dependency.
The full all-m inverse, original load and negative-weight test-slot
estimates are supplied in F §§1–6. Normal convergence in F §7 and
the entire-overlap outgoing Green gluing in F §8 pay this particular
global physical domain and (J.1).

The distinction between those last two steps is necessary here.
F's finite separated rectangle only has upper edge b+2=s+4.
C's ell=s+2+1/a can exceed that edge. We do not place Acal in
the rectangle or enlarge it by assertion. Acal is a compact subset
of R³\K, so it lies in the GLOBAL mathcal D already constructed
by F §8. The exterior part of that domain is obtained from the
actual full Cauchy data on a fixed physical sphere. Thus it covers
the entire Acal for every allowed a, including the stated large ell.

Let d_A be the smaller of 1 and the distance from Acal to the
closed complement of mathcal D; if that complement is empty set
d_A=1. Compactness and openness give d_A>0. Choose, for example,

    tau=(1/8)min(1,tau_geom,d_A)>0.                    (J.2)

Then the closure of T_(4tau)(Acal) is compactly inside both
mathcal D and T_(2tau_geom)(Acal). This is a sufficiently small
tube chosen AFTER the entire shell is fixed, not an assertion
about an arbitrarily prescribed tube width. All its choices
are independent of g and B. Both domains and the tube are
invariant under physical conjugation.

The C142 reference on this tube and H_0^F agree on its real
shell interior by A. The tube is connected: Acal is connected,
and its union of complex balls of any fixed positive radius
is connected. Local identity in real boxes followed by the
holomorphic identity theorem consequently gives equality on
ALL T_tau(Acal), indeed on the larger common buffer tube.
Thus the baseline in (J.1) restricted here is exactly C's H0.

Take epsilon_F=min(epsilon_fwd,1) and m(e)=C_F e on
[0,epsilon_F). This is finite, nondecreasing, m(0)=0 and
m(e) tends to zero with e. The five consumer conditions hold:

1. F1: S,tau,epsilon_F,m are fixed before every g and B; real
   holomorphy and ||g||_S are exactly the same input class.
2. F2: use the restriction of the ONE global H_g to the entire
   tube T_tau(Acal). There is no separate choice of local germs.
3. F3: the complex Helmholtz equation is retained on that whole
   tube under restriction, with the same fixed k.
4. F4: when e<1/4, every point of Q_ext has xi>s+g(omega),
   and is in the actual G_D_g. F already identifies H_g with
   the actual U_D_g at every real exterior point, so gives
   the entire fixed seed identity with coefficient one.
5. F5: restriction of (J.1), with the baseline just identified,
   gives exactly sup_T_tau(Acal)|H_g-H0|<=m(e).

Sharp conjugation in C is therefore defined on the same physical
domain, and both its equations inherit the same error bound.
C's smaller biholomorphic products Omega_2,Omega_3,Omega_4
are chosen inside this tube by its explicit III.1 estimates.
Every Cauchy derivative and division constant may depend on
this fixed tau. No uniformity as tau tends to zero is needed.

The stronger physical-face estimates of F §§9–10 remain fully
proved in the retained text, but the consumer uses only the
fixed positive-height values just supplied. It never identifies
the two physical faces or assumes one ambient H_g through K.
The reference jump and height were selected from C's complete O
proof before the core, not from an unknown perturbed field.

## D. One final positive threshold and all original competitors

With S and tau fixed, run the remaining constant choices in C
III–VII. These fix h,tau_ang, the entire reference common-zero
products and joint margin eta_*, M2, chi,C_map and delta_amb.
C II proves the exact C142 C0–C4 inputs and applies accepted
fact_id f0504a2b98a31670 part 4 to obtain (W). C VII constructs
the full smooth ambient map, its whole-material identity and
ambient C1 norm, and uses accepted part 2 at its exact radii
r<r+1<L. All of this precedes selection of g or B.

Use C X's strictly positive epsilon_geom, epsilon_pair and
epsilon_map and put

    theta_H=min(j_*/8,h eta_*/8),
    epsilon_error=theta_H/[2(1+C_F)].

Choose any

    0<epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                  epsilon_map,epsilon_error). (J.3)

For e<epsilon, m(e)=C_Fe<theta_H. Hence all geometric,
quotient, ambient-map and observation errors in the complete C
proof hold simultaneously. All quantities in (J.3) depend only
on the original fixed reference parameters and our fixed choices.
If epsilon_fwd was originally larger than the optional reference
jump threshold in F, that optional threshold may also be included
in this finite minimum; it does not change any consumer parameter.

Fix any such g. F or C VI/VII gives legality of the whole D_g.
Let B be ANY original legal CB body with its full complex FF4 data.
If B differs from D_g, C VII first gives the complete hidden-fluid
conclusion and strict closure(B) compactly inside D_g, via the
native fact just cited. This is the only native reduction; no
unknown response or confinement has been presumed.

C IV–VI proves the full three-complex-variable quotient dimension
bound, with both axial lines, singular zeros, both reflections,
generic known-wall division and fixed proper projection margins
retained. C VIII then takes the maximum of xi over the ENTIRE
closure(B). If that maximum exceeded b_c, its actual upper shell
and increasing radial path give a true exterior wall half-box.
The actual nonzero conormal yields a two-parameter analytic wall
and a common complex hypersurface, contradicting that dimension
bound. This is the complete internal argument C VIII, not an
extra confinement premise. Consequently closure(B) subset K_b_c.

Only now does the independently fixed Z budget apply to B.
C I/IX gives one connected actual-fluid region Omega_c joining
the outer equality seed to both observation-sheet neighborhoods.
Unique continuation of the same actual U_B identifies its two
values with H_g. The four separately controlled errors from the
reference jump leave modulus at least j_*/2 between them.
The material-zero u_B lies in H1 on the whole observation cylinder,
including every material and fluid piece. C IX's slice estimate
therefore gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_(P+(-delta,delta)d)|partial_d u_B|²
          >= |P|j_*²/(8delta) > C_B².

The complete Z proof, O proof and C localization/slicing proof
above justify every part of this chain. No source is deleted,
no homogeneous equation is imposed through B, and no screen
limit or capacity-small hypothesis is inserted. Thus B=D_g.
The body D_g is itself a member of its fiber, so that fiber is
exactly {D_g}. This proves the final theorem of S.md as one
unconditional author proof for every fixed axial oblate reference.

There remains no independent F1–F5 premise in this final theorem.
This is the author's completeness conclusion, not a native
correctness verdict. No gate or new fact is claimed in this round.
<!-- END FINAL_UNCONDITIONAL_INTEGRATION -->

exec
/bin/bash -lc "rg -n 'Dunster|ar[Xx]iv|Demailly|DLMF|well.known|by (an? )?(obvious|elementary|standard|classical).* (argument|theorem|principle)|problem\\.md|data/["'^ ]+'"\\.md' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
1540:These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.
2103:DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).
2501:full path and hash in DEPENDENCIES.md; paper_id/arXiv_id not applicable.
2527:DEPENDENCIES.md, paper_id/arXiv_id not applicable.
2908:The formulas agree with the primary coordinate check DLMF30.14,
2909:equations30.14.1,3–7. Our angular parameter in DLMF30.2 is gamma²=-q²
5349:These are Jean-Pierre Demailly, Complex Analytic and Differential
6252:Jean-Pierre Demailly, Complex Analytic and Differential Geometry,
6266:new fixed-m asymptotic or Mosco result is imported. DLMF references
6422:Normalization check against the retrieved primary formulas: DLMF 30.13.E9 and Dunster arXiv:1601.00699, equation(1.20), write their angular equation using lambda_D+q^2(1-eta^2). Our eigenvalue is Lambda=lambda_D+q^2, NOT lambda_D. All estimates below use our nonnegative Lambda. These references check the formulas; their special-function asymptotic theorems are not proof premises here.
6491:Primary formula records: NIST Digital Library of Mathematical Functions, chapter30, sections30.13(i)--(v), equations30.13.E6,E9,E10 (https://dlmf.nist.gov/30.13); paper_id DLMF30.13, theorem_id not applicable, arXiv not applicable. The specific checked formulas are exactly the metric/Laplacian/separated equations displayed in sections1--2, with Lambda=lambda_D+q^2. T. M. Dunster, Asymptotics of Prolate Spheroidal Wave Functions, paper_id arXiv:1601.00699v3, equations(1.1),(1.20),(2.1), theorem_id not applicable, was downloaded and its local definitions and first-derivative-removal computation read. Its gamma->infinity, bounded-m asymptotic theorems are NOT used for our fixed-q/all-m argument. Equation(2.1), after the eigenvalue shift, matches(5). Our integrable-potential energy proof establishes the needed statement for ALL radial solutions independently, without its Floquet/Bessel-series or other uninspected parent results.
6542:    "summary": "PROVED for the exact selected statement (A)-(C). Sequential verification of Appendix F and sections 1-7 found no critical mathematical errors or proof gaps. The full angular basis and two whole-wall conditions yield an exact finite expansion; radial decay and continuation in the actual connected exterior then contradict the prescribed plane wave. Consecutive simple radial zeros construct a sign-changing member of the full cavity eigenspace, and the analytic aperture obstacles satisfy the required geometry for every allowed positive epsilon. Primary formula checks confirm Lambda=lambda_D+q^2 and equation (5): [DLMF 30.13](https://dlmf.nist.gov/30.13), [Dunster, equations (1.1), (1.20), (2.1)](https://arxiv.org/pdf/1601.00699v3). The DLMF angular pointer should read E10 rather than E9, and the unused amplitude-identity pointer is stale; neither affects a mathematical inference. This verdict establishes only the stated confocal nonattainment result, not general uniqueness, a uniform residual bound, or a resonant-limit claim.",
6908:These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.
7459:{"verification_report":{"summary":"The repaired C137 packet002 proof is correct for the complete statement supplied in this run. All seven lemmas and the main theorem were checked in textual order, with independent cross-checks and no acceptance inherited from an earlier packet. Lemma 1 establishes the stated regularity, full Dirichlet spectrum, trace constants and fixed reduced-inverse bound. Lemma 2 retains every outgoing harmonic and correctly proves the DtN bounds, whole-series outgoingness, exterior invertibility and uniqueness. The cited spherical Hankel identities and their real-positive-argument specialization match [DLMF §10.49](https://dlmf.nist.gov/10.49) and [DLMF §10.50](https://dlmf.nist.gov/10.50), checked after the required arXiv-first search. Lemma 3 correctly reconstructs the confocal boundary algebra, correlated-source gluing and whole-kernel annihilator, including ell_0(p)=1. Lemmas 4–5 correctly use the ordinary reference L2 projection, both transformed normal/area factors and both source-error terms; the constants 128, 26 and 14 and the resulting epsilon_src bound are valid. Lemma 6 uses the full nonhomogeneous total-field load to obtain (P) independently of equal data, proves the physical/source implications with consistent signs, and obtains epsilon_src A_*<=1/2. Lemma 7 explicitly fixes alpha_i=0; its complete angular/radial comparison proves reference multiplicity exactly three and g0>=1/(2rho^2). The parity minimizers, calibrated scaling, cutoff diffeomorphisms, nonellipsoid argument and all stated parameter bounds are valid, giving actual multiplicity at least three and epsilon_src(F_t)A_*(F_t)<=1/4 for every stipulated nonzero t. All required constants are fixed and finite, and both thresholds are positive. No critical error or gap was found. The verdict covers the stated quantitative neighborhood and family; it does not extend to arbitrary nested geometries or constitute a numerical or Lean certificate.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
7513:The complete fixed input data/c139.md is reproduced verbatim in the final statement section of PROOF.md. Its historical operational provisions are subordinate to the current sole-author dispatch; they are not additional mathematical hypotheses. C138's old accepted statement and metadata are unchanged.
7889:{"verification_report":{"summary":"The supplied proof establishes B_all for every stated k, d, a, c and admissible smooth CB competitor D, without a relative-position or center-location assumption. The sequential review found no critical errors or gaps. The full-mode sphere construction preserves the coefficient-one incident plane, converges with the required derivatives on punctured compact sets, satisfies radiation outside the ball, and gives the claimed holomorphic continuation. The finite Hankel formula and positive sum-of-squares identity also agree with [NIST DLMF §10.49](https://dlmf.nist.gov/10.49).\n\nThe carrying C138 §§1–9 were rebuilt independently of their historical verdict. The two-phase estimates, closed pure analytic curve, compact maximum argument including all added t=0 limits, tanh radius bound, upper-semicontinuous fiber envelope, harmonic comparison and subharmonic Liouville argument are valid. The attained-maximum argument propagates constant t through every local branch of the connected curve. The all-degree Bessel asymptotics and Legendre orthogonality then force b=A for every positive starting radius b; neither b<A nor c∈D is needed.\n\nFor the new physical closure, G_D with c removed remains connected, so equal far fields give equality with the sphere continuation throughout that precise domain in all three center cases. Exterior traces yield the correct normal-gradient identity. Zero extension of the actual competitor field proves that nonzero Neumann points are dense, including near a possible center-on-boundary point. Every off-axis such point supplies a transverse meridian arc, whose local analyticity and complexification produce exactly the common germ required above. Density gives the whole boundary inside S_a(c); the inverse function theorem and compactness give equality with the sphere, and boundedness and nonemptiness identify the whole material as B_a(c). The unused material-path and boundary-connectedness assumptions are redundant in this chain.\n\nAll supplied carrying predecessor files are locally present, and their measured byte counts and SHA-256 values match the declared bindings; no fresh remote authentication is claimed. The reviewed local PROOF.md has SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. No external research-paper theorem is a premise requiring arXiv theorem retrieval. This verdict covers exactly B_all and its carrying proof, without changing C138's historical acceptance or asserting general two-obstacle uniqueness, novelty or formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
7939:The exact complete original input data/c140.md is reproduced in the final
8832:Source: data/c140.refs/C048_P.md, Appendix F, “Actual analytic dependence for a
8870:Sources: data/c140.refs/C048_S.md statement (A), C048_P.md §§1–4 and Appendix F,
8892:The recorded DLMF E9/E10 pointer correction and stale unused amplitude pointer
8903:paper_id/arXiv_id: not applicable to these local artifacts.
8907:Source: data/c140.refs/C139_PROOF.md §§2.2–2.5 and §§3–6, with
8946:paper_id/arXiv_id: not applicable.
9071:{"verification_report":{"summary":"The submitted proof is correct for the exact T_pro statement. Sequential verification of Sections 1–7 and the final theorem found no critical mathematical errors or proof gaps. The supplied C048 S/P, including Appendix F, and C139 PROOF/DEPENDENCIES were actually read; their carrying arguments were checked independently of historical verdicts. All 17 indexed source files match the declared byte counts and SHA-256 hashes, and C048's request matches its supplied statement and proof.\n\nSections 1–4 establish the all-degree angular estimates, factorial plane coefficients, convergent outgoing Hankel construction, paired endpoint monodromy cancellation, noncircular fixed-domain derivative bound, and scaled propagation. These justify the explicit full-sum tails, mixed derivatives, analytic continuation off the focal segment, and radiation of the actual coefficient-one field. The coefficient-reflected amplitude has the stated opposite phase, yielding (4.6) and (4.7).\n\nSection 5 correctly handles radial infinity, every added segment end with its nonzero coordinate value, empty fibers, ramification and all local branches. The floored envelope is upper semicontinuous and subharmonic; its positive constant and an attained maximum force constant xi. Only after obtaining the second whole confocal zero wall is the independently checked C048(A) exclusion applied to obtain xi=x0.\n\nSection 6 compares fields on the connected own exterior minus the segment without focal containment. Nonzero-Neumann off-axis wall points are dense and yield the required analytic meridian germs. Continuity, the surface inclusion argument and the complementary-component argument establish the whole boundary and material equality D=E.\n\nSupplementary formula checks agree with the prolate eigenvalue convention and outgoing Hankel normalization. [NIST DLMF 30.13](https://dlmf.nist.gov/30.13), [NIST DLMF 10.49](https://dlmf.nist.gov/10.49). The verdict covers every stated k, semiaxis and admissible competitor for the same axial plane; it makes no assertion about arbitrary pairs of nonprolate obstacles, novelty or Lean formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
9621:DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).
10019:full path and hash in DEPENDENCIES.md; paper_id/arXiv_id not applicable.
10045:DEPENDENCIES.md, paper_id/arXiv_id not applicable.
10484:NIST DLMF 29.18(ii) and 29.11 were read only as terminology/separation
10485:consistency sources (paper_id DLMF29.18/DLMF29.11, theorem_id not applicable,
10486:arXiv_id not applicable). They are not quantitative premises. The exact
10716:Source: data/c142.refs/C048_P.md, complete Appendix F, read in full, plus
10722:paper_id=local-C048; theorem_id=Appendix F; arXiv_id=not applicable.
10756:arXiv_id=not applicable.
10770:Source: data/c142.refs/C140_PROOF.md, full carrying proof read, especially
10775:paper_id=local-C140; theorem_id=Lemmas 5.1-5.2; arXiv_id=not applicable.
10806:Source: data/c142.refs/C139_PROOF.md sections 2.2-2.5 and 3-6, read in full
10811:paper_id=local-C139; theorem_id=sections 2.2-2.5 and 3-6; arXiv_id=not applicable.
10844:Public sources read: [DLMF 29.18(ii)](https://dlmf.nist.gov/29.18.ii) and
10845:[DLMF 29.11](https://dlmf.nist.gov/29.11). They confirm the terminology of
10847:from them is used. paper_id=DLMF29.18/DLMF29.11, theorem_id=not applicable,
10848:arXiv_id=not applicable. No external research-paper theorem is imported.
10933:Exact sources: C140_PROOF.md Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f, SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0; the local analytic-set construction is C139_PROOF.md section 2.2, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. Full statements and paths are in DEPENDENCIES.md. paper_id values are local-C140 and local-C139, theorem_id values are the indicated sections, arXiv_id not applicable. Both carrying arguments were read. The full curve proof is also reconstructed in accepted C142 PROOF.md Lemma 6.1, SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
11033:    "summary": "The submitted proof establishes T_ell for the full stated sound-soft scattering problem: every real k>0, fixed real incident direction, and ellipsoid reference, against every stipulated smooth CB competitor. Sequential verification found no critical errors or gaps. The same coefficient-one plane and complete complex far field are retained, including interior resonances and all spectral multiplicities.\n\nSections 1–2 correctly derive the metric, volume, angular first-order terms, commutator and inequalities 0<=B<=A. Diagonalization on finite A-eigenspaces gives the complete joint basis. The full-degree compressed resolvents, parity argument, complex angular growth and factorial incident coefficients apply uniformly to every index; overlapping low clusters are retained.\n\nSections 3–5 correctly identify the real outgoing modes and their nonzero flux, then obtain normalized derivative and both physical source bounds from the independently justified fixed-domain inverse. Both Green-layer signs, the analytic distance branch and the common disk w0=1/[16(1+z0)] are valid. Real angular maximum evaluation yields the joint radial amplitude bound without circular continuation constants. The large-circle argument fixes the actual outgoing germ, and compact propagation supplies the complete normally convergent field and every fixed derivative tail. Radiation and boundary cancellation identify the actual incident-plus-scattered field. The full reflected field is defined before restriction, and both nonzero phase corrections are retained.\n\nSection 6 correctly pays the compact-cut curve theorem: local radial boundedness gives compact closures, all added segment ends retain their nonzero coordinate costs, and the tanh comparison gives a global radial bound. The floored envelope is upper semicontinuous and satisfies harmonic comparison; subharmonic Liouville and an attained maximum force constant radius on the connected curve. No proper projection or finite global sheet count is assumed. Both functions are restricted to the same quadric ruling.\n\nSections 7–8 compare fields only on O_infinity. The support ray and connected exterior wall charts prove accessible-wall nonemptiness and relative clopenness. Actual nonzero-Neumann points are dense. Two real wall parameters yield the full local common complex hypersurface; both ruling directions, including the W_z=0 contradiction, force a whole confocal zero wall. Only then does the full radial energy identity eliminate high modes and exclude a second radius. Accessible containment precedes the positive-distance and connected-boundary closure, which yields equality of the entire boundary and material.\n\nSection 9 treats oblate and prolate endpoints directly and supplies a complete sphere reconstruction, without an unavailable predecessor premise or a parameter limit. Sphere/prolate remain the historical scopes; strict triaxial and oblate are the new reference coverage. Material path-connectedness is harmless redundancy in the concluding argument.\n\nThe complete used C048 Appendix F, C140 compact-cut proof and relevant C139/C141 arguments were read and checked independently of historical verdicts. All 32 staged historical bindings match their declared byte counts and SHA-256 hashes; this is local identity, not fresh remote authentication. The staged C142 PROOF.md has SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353. The terminology checks agree with [DLMF 29.18(ii)](https://dlmf.nist.gov/29.18#ii) and [DLMF 29.11](https://dlmf.nist.gov/29.11); neither supplies a quantitative premise. No external-paper theorem requires arXiv retrieval. This verdict concerns T_ell only and asserts neither general two-nonellipsoid uniqueness nor formalization.",
11120:9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
11438:1. Query `search_arxiv_theorems` with the full referenced statement text.
11513:3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
11537:> premises, vague appeals to well-known results — not only the exact wording.
11539:### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source
11543:- "as declared in problem.md" / "as declared in data/<NAME>.md"
11544:- "from problem.md item N" / "from data/<NAME>.md item N"
11545:- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
11547:- "by the verified reductions / building blocks listed in problem.md"
11548:- "as stated in problem.md"
11549:- "the master reduction package declared in problem.md"
11551:then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."
11553:`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.
11569:### P5. Vague gestures at "well-known" results
11573:- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
11574:- "as is well known [that | in the literature]"
11575:- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"
11579:The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).
11607:external_refs: [{"key": "C142_reviewed_analytic_input", "authors": ["Historical C142 project manuscript; fixed source and review identity"], "title": "Reference-field identifiability criterion extracted from C142", "arxiv": null, "year": 2026, "cited_for": "Exact reviewed analytic input to the entire internal stage11b8 proof. C0–C4, whole-product holomorphy, full-angle estimates, both legitimate rulings, and independent C4 retained.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "original_review_run": "20261015T183053Z_461eca6eceb8", "paper_id": "local-C142", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md", "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "status_boundary": "Original reviewed external input; not a native acceptance of the new b8 bridge or the present integrated consumer.", "theorem_id": "TRANSFERABLE_CRITERION.md §2 compact-cut theorem and local complex-surface analytic-set input; §3 sliced-germ consequence"}]
12081:external_refs: [{"key": "NIST-DLMF-Ch30", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Chapter 30: Spheroidal Wave Functions", "arxiv": null, "year": 2026, "cited_for": "Convention check of 30.2.1, 30.3(i-ii), 30.13.1 and 30.13.3-11; weak form and uniform estimates are derived internally, not imported from fixed-m asymptotics.", "role": "primary_formula_crosscheck", "url": "https://dlmf.nist.gov/30.13", "version": "1.2.8, 2026-09-15"}, {"key": "DH24-scope-only", "authors": ["Jürgen Dölz", "Fernando Henríquez"], "title": "Parametric Shape Holomorphy of Boundary Integral Operators with Applications", "arxiv": "2305.19853v2", "year": 2024, "doi": "10.1137/23M1576451", "cited_for": "Scope comparison only: Proposition 2.5 and Corollaries 3.3, 4.8, 4.9 concern fixed-space parameter holomorphy and do not provide the spatial weighted estimate. Not a carrying premise.", "role": "scope_only_not_carrying"}, {"key": "C043_phase031_B", "authors": ["Historical C043 project manuscript"], "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness", "arxiv": null, "year": 2026, "cited_for": "Exact arbitrary-competitor uniqueness for an independently small absolute-capacity reference, applied to the whole B only after containment.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "local-C043", "theorem_id": "phase031 statement (B)"}, {"key": "C140_original", "authors": ["Historical C140 project manuscript"], "title": "Full axial prolate response and compact-segment common-curve rigidity", "arxiv": null, "year": 2026, "cited_for": "Exact all-mode reference continuation, all-complex-angle correlated phases, carrier radial constancy, and original whole-confocal-layer exclusion.", "commit": "c7189317c2cfe897a3077d80c41489dd2d02114f", "original_review_run": "20261015T114133Z_bedc304362fe", "paper_id": "local-C140", "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0", "theorem_id": "Lemmas 4.1–4.2, 5.1–5.3; C048(A) as applied at P607–617"}, {"key": "C142_exact_interface", "authors": ["Historical C142 project manuscript"], "title": "Reference-field identifiability criterion extracted from C142", "arxiv": null, "year": 2026, "cited_for": "Exact reference hypotheses certified before application of native f0504a2b98a31670 part4.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "paper_id": "local-C142", "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "theorem_id": "C0–C4 and section 2 declared analytic inputs"}, {"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "arxiv": null, "year": 2012, "cited_for": "Compact analytic fibers are finite; finite holomorphic projection gives the dimension bound; fixed side-boundary method reconstructed for perturbations.", "paper_id": "Demailly-CADG-2012-06-21", "theorem_id": "II-5.9; II-8.1(a); proof of II-8.2", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"}, {"key": "Denkowski2014", "authors": ["Maciej P. Denkowski"], "title": "A c-holomorphic effective Nullstellensatz with parameter", "arxiv": "1406.5310", "year": 2014, "cited_for": "Method source for the integral Hadamard division written and estimated directly; no parameter-space theorem is applied.", "grounding": "Exact Lemma2.1 Matlas result archived in this worker's round23 SEARCH_RECORD, copied into sources/HADAMARD_PRIOR_SEARCH_RECORD.json.", "paper_id": "arxiv:1406.5310v1", "theorem_id": "Lemma 2.1", "version": "v1"}, {"key": "C048_exact_A_source_supplement", "authors": ["Historical project authors; original exact source supplied"], "title": "Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion", "year": 2026, "cited_for": "Clause A with empty common outside obstacle; full Appendix F and sections 1-4 of P. Complete proof, request and actual original response supplied.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "original_prefix": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/", "proof_sha256": "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd"}, {"key": "C137_packet002_fixed_outgoing_foundation", "authors": ["Historical C137 project manuscript"], "title": "Complete outgoing sphere operator, fixed exterior inverse, and actual original-plane transparent load", "arxiv": null, "year": 2026, "cited_for": "Only real full outgoing foundation, fixed smooth real weak inverse and unchanged original load; all new confocal and weighted estimates remain internal.", "commit": "99e34bc1c748dda09f0130ed9220dc87be4813da", "paper_id": "local-C137", "proof_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38", "theorem_id": "packet002 Lemma 2 and first part of Lemma 6"}, {"key": "C139_original_local_analytic_and_Cauchy", "authors": ["Historical C139 project manuscript"], "title": "Exact original sphere proof: local finite analytic branches and physical Cauchy continuation mechanisms", "arxiv": null, "year": 2026, "cited_for": "Finite local parametrized analytic branches, closed pure curve components and actual-field Cauchy mechanism; no new sphere theorem or unproved transfer of sphere symmetry.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "paper_id": "local-C139", "proof_sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a", "theorem_id": "PROOF section 2.2 and local physical Cauchy argument"}]
12447:description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
12463:1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
12491:  "arxiv_match_found": false,
12495:    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
12502:- `search_arxiv_theorems`
12507:mcp: pharos/search_arxiv_theorems started
12508:mcp: pharos/search_arxiv_theorems (completed)
12509:mcp: pharos/search_arxiv_theorems started
12510:mcp: pharos/search_arxiv_theorems (completed)
12511:mcp: pharos/search_arxiv_theorems started
12512:mcp: pharos/search_arxiv_theorems (completed)
12513:mcp: pharos/search_arxiv_theorems started
12514:mcp: pharos/search_arxiv_theorems (completed)
12516:web search: Demailly "Complex Analytic and Differential Geometry" "5.9" "compact" "separate" ...
14306:These are Jean-Pierre Demailly, Complex Analytic and Differential

exec
/bin/bash -lc "sed -n '6055,6324p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
<!-- BEGIN EXACT SOURCE SOURCE_SCOPE.md -->
# Source scope, exact bindings and personal reading

execution_backend: PHAROS. Worker stage11a, continuation round27.
New result: AUTHOR_UNVERIFIED. No fact_submit or fact-graph write.
The final theorem has no independent continuation hypothesis, but this
author's completeness assessment is not a correctness verdict.

## Assignment, recall and the single-object boundary

Read TASK.md first, the full fixed PROBLEM.md, current
expert_guidance/GUIDANCE.md including its current 3C+3U allocation and
do-not-cite section, and both launch START_HERE documents. The current
assignment is one complete oblate integration, with no gate or automatic
next route. Old operational clauses embedded in sources are history.
Own recent local notes/events were consulted; no sibling private memory
was accessed. Query-memory and direct-proving skills were read and used.

Indexed gm_search/fact_search preceded proof work. Relevant recalled
objects were the complete actual forward, complete conditional consumer,
source/jump precedents and accepted native reference reduction. Broad
irrelevant fact-search output was screened, not counted as a full proof
reading. No new literature route or mathematical computation was needed.
The designated primary complex-analysis passages were read directly.

## The entire two unverified author inputs

F is the entire packet at
workers/stage11a/results/launch-20261021/N_OBLATE_ACTUAL_FORWARD/,
GM c8afab7059f0d46d. C is the entire packet at
workers/stage11r2b/results/launch-20261021/N_OBLATE_POSITIVE_CAPACITY_CONSUMER/,
GM 260f8d5dae37b449. The TASK explicitly designates these public sources.
They are preserved without edits under sources/forward_original and
sources/consumer_original, including all their source and receipt files.

| Source | Entire S SHA-256 | Entire P SHA-256 |
| --- | --- | --- |
| F | 40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600 | 8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe |
| C | cfc921ae76324b8d9d6f3d2cae7f1e5c4a2b55636a66bff8a85696dbf0482e4f | 06f998d104c1c95e845b38fba2af23fa89db3408d73c6f0c221e0df9e0115499 |

Personal reading this round: all F S161/P1043; all C S551/P1935,
including the complete Z S159/P452, O S208/P549, final consumer S152
and integration P918; complete F/C RESULT, SOURCE_SCOPE, SELF_AUDIT,
C CHANGE_REUSE_MAP, and both internal Z/O original source maps.
Long combined displays that truncated were followed by smaller reads
of the missing named documents. No truncated mathematical source was
used as a substitute for the whole carrying text.

Both native gm_get responses were fetched again and saved in
sources/native. Complete claim/evidence/kind and all five principal
document bodies were compared against the supplied native payloads.
Both entries remain unverified proof_attempts with null fact_id.
These complete native comparisons are identity checks; they neither
verify the claims nor imply a new independent read of administrative
receipts. The full F/C proofs are internal here, never predecessors.

The complete Z blocks are byte-exact. O in C has exactly the two
previously documented punctuation corrections, with original O files
preserved in modules/O_original and corrected O in modules/O. This
integration introduces no further source change, omission or normalization.
All entire-block line/byte ranges are in CHANGE_REUSE_MAP.md and
BYTE_BINDINGS.json. The final original-copy comparison checks every
file in both copied input packets against its designated original.

## Native accepted input, at its actual scope

Direct native fact_get retrieved f0504a2b98a31670. Its entire current
405-line statement was read, including physical definitions, original
C0–C4, analytic carrier input, W, all ambient-map conditions and parts
0–6. The exact current statement is saved and also included in P.md.
Its original AUTHOR_UNVERIFIED header is frozen author text, not the
current graph status. This round did not reread its entire accepted
proof. C's prior full native readback is preserved unchanged.

Only parts 2 and 4 are used as native conclusions. C II pays all the
exact C0–C4 for the oblate reference before part4 yields W. C VII pays
the full ambient smooth map, C1 bound, identity outside the fixed ball,
whole-material image and three radii before part2 gives the complete
hidden-fluid/strict-nesting reduction. No capacity conclusion is used.

Accepted 536348d713ad1b11 is prolate method provenance, acknowledged in
F and the source archives. All required weighted angular and inverse
arguments are reconstructed in F; its prolate theorem is not invoked
to deduce any oblate geometry or full-fiber assertion. Neither it nor
the accepted sphere result c9b870abbc056ca4 is widened by citation.

## Historical carrying proofs and actual original reviews

The read-only original repository is this project's
materials/rethlas-history-20261021/repository.git. The common original
path prefix is

    research/SPRINT-10D-20260905/A01/independent_relay_001/

Exact paths, commits, file byte lengths and SHA-256 measurements for
each checked object are in SOURCE_BINDINGS.json. The checks read only
the explicitly named Git blobs in that project mirror, not another
project or a broad repository tree. They are local identity checks,
not fresh remote authentication. Original copies and all preexisting
review/request/return binding files are retained unchanged.

**C142.** Commit f4788f132341cad3e94de5e98ab789add29b72bb;
suffix continuation_142/activations/20261015T170717Z/publication/archives/.
The candidate source is candidate_001/files/math/PROOF.md, SHA
f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
The actual review is accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json,
SHA caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421;
its run is 20261015T174455Z_bf98fee39a42, correct/zero errors/zero gaps
for exact T_ell. The actual ACCEPTANCE separately binds S/P/response.

This round personally read its complete mathematical statement lines
1–28, P1–1019 (every carrying section through the direct oblate endpoint),
the entire DOMAIN_AND_VISIBLE_WALL, actual response and acceptance,
and the relevant dependency declarations. P1–1018 and the mathematical
statement are included internally with exact bytes. No new reading
of its later sphere reconstruction or appended historical task is claimed.

Used content: actual oblate geometry and full differential identity;
complete spectrum and original-plane loading; actual outgoing radial
normalization and fixed-domain initial derivative; both complete Green
layers and single-valued mode continuation; all derivative tails and
whole-field physical identity; full-Q two-phase growth with its nonzero
oblate phase correction; compact-cut law and same-line carriers;
actual wall Cauchy argument; full current-coordinate layer energy;
direct alpha=0 endpoint. Exact ellipsoid uniqueness remains old credit.
It is not by itself a claim about perturbed common-zero sets.

The original C0–C4 is preserved as
extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md,
same commit, SHA 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
This round read and checked the entire identical block in native f0504.
Its separate original criterion review identity remains
20261015T183053Z_461eca6eceb8, as recorded in the accepted native source
and C. That separate review was not freshly reread here; the current
criterion conclusion is consumed through accepted native f0504.

**C137 packet002.** Commit 99e34bc1c748dda09f0130ed9220dc87be4813da;
suffix continuation_137/activations/20261015T031630Z/publication/archives/
final_001/files/math/. Personally read its complete S171, P70–155
(complete Lemma2), P306–341 (original total-field load), complete actual
review and FINAL_PACKET_BINDING. The complete S and those carrying P
blocks are internal in this manuscript. S/P hashes are
62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4 and
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38.
The actual review_002/ACTUAL_RESPONSE.json hash is
f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121;
original run 20261015T040241Z_62bfffa4d9dc was correct/zero/zero.
Its earlier packet001 rejection is not confused with this actual result.
Only the complete outgoing foundation and exact original load are used;
no source-annihilator or triple-resonant-family conclusion is imported.

**C048.** Commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848;
suffix continuation_048/phase038/native_phase_038/P.md, SHA
869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.
Complete Appendix F, P3–43, was personally read and is reproduced.
The original service_1/results/20260917T190308Z_c30c32f81f82/
verification.json and foundation_audit.md were read completely.
The actual correct/zero/zero review is for its original A–C; the
present use is the fixed smooth-obstacle inverse/whole radiation
foundation only. Its prolate full-layer exclusion is not used as
an oblate result. Its unused old amplitude pointer is not a premise.

**C140/C139.** C140 candidate commit
c7189317c2cfe897a3077d80c41489dd2d02114f; suffix
continuation_140/activations/20261015T110126Z/publication/archives/
candidate_001/files/math/PROOF.md, SHA
9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.
The complete carrying Lemmas5.1–5.2, P465–591, were personally read
and reproduced, as was their complete reconstruction in C142.
The actual original review was read; run20261015T114133Z_bedc304362fe
is correct/zero/zero for exact prolate T_pro, final commit
fd8d23eb97c6070b1a60b23fe233238d9f388389, response SHA
99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06.
All supplied request/response/final bindings match their fixed Git blobs.
No whole C140 source reread or prolate-geometry transfer is claimed.

C139 at commit6a5d2a2dc566e78aaf92dfedae0cbd329ba58848 has suffix
continuation_139/activations/20261015T091130Z/publication/archives/
final_001/files/math/PROOF.md, SHA
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
Its complete §2.2 local curve construction P88–95 and complete actual
original response were personally read; the source block is internal.
Only this local analytic-set input and the explicitly reconstructed
physical wall reasoning are relevant. Its exact-ball theorem retains
credit; no fresh whole-sphere-proof reading is claimed.

**C043/C029.** C043 phase032's full original source and actual-review
archive is retained unchanged from C. Its complete Z-method source
map was read, with precise old decreasing-family, retained-space,
mass/mask/strong-gradient/two-distinct-source scope. This round did not
freshly reread every original C043 proof/review. Its results are not
premises in the new internally proved one-sided-confinement Z argument.
C029's earlier particular C3 neighborhood of B_(4/k) against arbitrary
competitors remains acknowledged; it is not claimed as this increment.

## Primary finite-dimensional complex analysis

Jean-Pierre Demailly, Complex Analytic and Differential Geometry,
version2012-06-21; primary URL
https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf.
This round directly read the fixed project text lines5555–5618 and
6222–6292, including II-5.7–5.9 and proofs, II-8.1–8.2 and full proofs,
printed pp.104,116–117. PDF SHA is
d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1;
text SHA is b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35.

C V states the complete used compact-analytic-subset and finite-map
dimension assertions and pays their hypotheses on finite-dimensional
analytic subsets of coordinate balls. Its side-boundary proof works
for changing pairs, without an infinite-dimensional parameter theorem.
C VI proves the integral division formula directly. No other paper,
new fixed-m asymptotic or Mosco result is imported. DLMF references
in the unchanged F/O proofs remain their original normalization checks;
no new web search or fresh online-reading credit is claimed here.

## Independent review, exact versions and limits

Read completely and preserve unchanged under sources/reviews:

* N_ZERO_VOLUME_AND_OBLATE_JUMP_WHOLE_REVIEW.md: complete original Z/O
  readings and exact byte ledger, ADVICE_ONLY; its two punctuation
  findings are exactly the preexisting C editorial fixes.
* N_OBLATE_FORWARD_WHOLE_INDEPENDENT_REVIEW.md: complete F S/P and
  actual-source reading, ADVICE_ONLY, no carrying gap found.
* N_OBLATE_CONSUMER_WHOLE_INDEPENDENT_REVIEW.md: complete new C
  integration with exact whole Z/O reuse and F interface, ADVICE_ONLY,
  no carrying gap found. This new card was read after it appeared.
* N_POSITIVE_CAPACITY_FIXED_HEIGHT_ARCHITECTURE.md: main's ordering
  advice; the mathematics is paid internally, not taken as a fact.

While this packet was being assembled, the consumer review card acquired its
completed final-integration appendix. The earlier copied version was
preserved as versions/N_OBLATE_CONSUMER_BEFORE_FINAL_APPENDIX.md, and
the exact update is versions/CONSUMER_REVIEW_UPDATE.diff. The entire
added appendix and its changed source-reading qualification were read.
It covers the exact current S821/P5206, all15 blocks, the complete
233-line final integration and its change/reuse map. Its S/P hashes
match BYTE_BINDINGS.json. It explicitly distinguishes reused exact
whole-proof reading credit from newly read text. The later author
RESULT/SOURCE_SCOPE/SELF_AUDIT, native publication/readback and round
report were not part of that completed reviewer reading.

The final interface finding remains ADVICE_ONLY and was independently
checked by this author. No mathematical repair was requested. Both
input packets and the current final S/P therefore remain exact; no
pre-fix mathematical version or new correction diff is needed. Original
O pre-fix bytes/diff remain untouched. Main retains the gate decision.

## Administrative identity and operations

assemble.pl and check_sources.pl are document-only copying, extraction,
byte-offset and SHA-256 checks; they perform no mathematical computation.
The original-source checks, whole native evidence comparisons, source
module extraction, current TASK equality and final block offsets all
pass in SOURCE_BINDINGS.json: 181 checks, zero failures. One transient
public-review identity check caught the simultaneous completion of the
review appendix; the pre-update card and exact diff are preserved as
specified above, and the refreshed final card passes. No mathematical
proof byte changed. These checks are not mathematical verification.

One full native proof_attempt publishes the final S/P and all principal
author documentation, followed by exact native readback. No partial
module is submitted, and no fact_submit is made. The only new writes
are own output/local memory, authorized native GM publication and the
mandatory project-level worker report. No new actor, model/account,
Goal, root/truth record, private sibling memory, other project/C158 or
outward publication is involved. The assigned natural boundary is
the completed author object and report, not general-CB acceptance.

<!-- END EXACT SOURCE SOURCE_SCOPE.md -->

exec
/bin/bash -lc "sed -n '3104,3377p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 3. The complete fixed outgoing inverse and all separated modes

Fix b=s+2 and I=(s,b). Let V be the zero-inner-trace space with norm

    ||u||_V²=sum_(n,m) integral_I
                  (|u'_(n,m)|²+(n+1)²|u_(n,m)|²) dxi. (3.1)

It equals physical H¹ on this fixed shell with equivalent norms.
Indeed (0.2) has a uniformly positive metric here, and
< A_q u,u >=||grad_Su||²+Q||(1-eta²)^(1/2)u||².
Together with (1.1) this identifies the degree norm. The endpoint trace
estimate, with N=n+1, is

    N|u_(n,m)(b)|²<=C_I integral_I(|u'|²+N²|u|²).     (3.2)

Integrate the fundamental theorem over the last interval of length
min((b-s)/2,1/N), and use 2N|u u'|<=N²|u|²+|u'|².
This proves (3.2) with a uniform N constant. A right inverse at b is

    Eh=rho(xi) sum h_(n,m)e^(-N(b-xi))Psi_(n,m),

where rho is one near b and zero near s. Integration of the exponential
gives ||Eh||_V²<=C sum N|h_(n,m)|². There is the same outward lift at b
on a fixed collar. Section1 identifies these trace norms with the full
physical H^(1/2) and, by duality, H^(-1/2). All these constructions
commute with inserting an exponential angular weight.

Here is the fixed outgoing foundation in the exact scope used. For any
fixed smooth obstacle with connected exterior and any enclosing sphere
of radius R, the form integral(grad u·grad conjugate(v)-k²u conjugate(v))
minus the COMPLETE outgoing sphere DtN pairing is an isomorphism from
zero-whole-inner-trace H¹ onto its anti-dual. It constructs the actual
outgoing solution for every k>0, with no excluded interior frequency.
This is C137 packet002 Lemma2, explicitly present in the accepted proof
of native fact536348d713ad1b11; the complete needed mechanism follows.

For spherical degree ell the outgoing function is

 h_ell(z)=(-i)^(ell+1)e^(iz)/z
      sum_(j=0)^ell [(ell+j)!/(j!(ell-j)!)](i/(2z))^j.

Its positive square is

 |h_ell(z)|²=z^-2 sum_(j=0)^ell c_(ell,j)z^(-2j),
 c_(ell,j)=(2j)!(ell+j)!/[2^(2j)(j!)²(ell-j)!]>0

for real z>0. Substitution in the radial equation checks the finite
formula. Differentiating |z h_ell|² gives
S'''+4[1-ell(ell+1)/z²]S'+4ell(ell+1)S/z³=0;
coefficient comparison gives precisely the displayed c_(ell,j), with
c_(ell,0)=1. The outgoing Wronskian is z² Im(conjugate(h_ell)h'_ell)=1.
Thus the exact sphere multipliers mu_ell=k h'_ell(kR)/h_ell(kR) obey

    -(ell+1)/R<=Re mu_ell<=-1/R,
    0<Im mu_ell<=k, |mu_ell|<=(ell+1)/R+k.            (3.3)

Their full form is bounded H^(1/2)->H^(-1/2); its imaginary quadratic
form is strictly positive on every nonzero trace. For a trace f, the
full exterior series has radial factors h_ell(kr)/h_ell(kR).
The coefficient ratios
c_(ell,j-1)/c_(ell,j)<=2/[ell(ell-j+1)] imply, on each fixed
R<=r<=R1 and ell>=1,

 |h_ell(kr)/h_ell(kR)|<=(R/r)^(ell+1)e^((kR1)²/ell),
 |partial_r h_ell(kr)|<=[(ell+1)/r+k]|h_ell(kr)|.

Integration gives the complete H¹ extension bound from H^(1/2);
its conormal is the full multiplier in (3.3). On any larger sphere
this series is smooth. The outgoing Green layer of those Cauchy data
has the same harmonic coefficients by the radial Green identity;
therefore it equals the complete extension. Its compact-surface kernel
gives the Sommerfeld and full far-field expansions. This establishes
whole-series radiation without interchanging an uncontrolled modal
limit with infinity.

Adding (k²+1) times the volume L² pairing to the bounded form makes its
real part coercive by (3.3). The H¹->L² embedding on the fixed smooth
bounded region is compact: finite boundary charts give an H¹ extension
to boxes and Fourier tail truncation gives compactness. Thus subtracting
the mass is a compact perturbation of an isomorphism of index zero.
For specificity, approximating the compact operator by finite-rank K_N
with ||K-K_N||<1 factors I-K into an invertible Neumann factor and
I-L with finite-rank L. Relative to range(L) and its orthogonal
complement the latter is an upper triangular matrix with one square
finite-dimensional block and an identity block. Its injectivity is
equivalent to surjectivity and a bounded inverse.

A kernel vector has zero sphere trace by the strictly positive
imaginary form in (3.3), and zero conormal by the weak equation.
Zero extension across the sphere is a homogeneous weak Helmholtz field.
Interior regularity and analyticity make it zero on the connected
truncated exterior. Analyticity follows, for example, by observing that
e^(kt)u(x) is harmonic in four variables. This proves injectivity and
the finite inverse. The same argument proves outgoing uniqueness for
every real D_g below. Nonzero inner Dirichlet data are handled by an
H¹ lift, and the exterior solution is attached by the full sphere
operator. This proves the stated foundation with its own fixed-domain
constants, not a numerical constant transported from another geometry.

Apply it to the fixed ellipsoid xi=b. Its full outgoing Poisson
operator is denoted P_b. Define D_b h=partial_xi P_b h at b in the weak
sense. Green's formula, (0.3), and the outward lift give

    ||D_b h||_(H^(-1/2)_q)<=C_b||h||_(H^(1/2)_q).     (3.4)

Pair its conormal with a collar lift of the test trace and bound the
volume energy by the two H¹ norms. Thus (3.4) is obtained from real
physical estimates before any inward continuation.

For h=Psi_(n,m), project the actual Poisson solution at each xi onto
that angular mode. Its projection r solves

    (P r')'+[Q P-lambda_(n,m)+m²/P]r=0, r(b)=1.       (3.5)

This sign follows from (0.2): its modal angular term is
lambda-Q-m²/P, so its total zeroth-order weak coefficient is
lambda-QP-m²/P. At large xi,
|X-c|=a xi+O(xi^-1) and its unit direction is omega+O(xi^-2), with
differentiated uniform expansions. The actual complete spherical
radiation expansion gives r=O(xi^-1), (partial_xi-iq)r=O(xi^-2).
Consequently r Psi_(n,m) is an outgoing Euclidean solution with the
same boundary trace. Fixed exterior uniqueness identifies it with
P_b Psi_(n,m). This holds for every signed m and every multiplicity.

Write this actual normalized solution as r_(n,m)(xi;b) and
mu_(n,m)=r'_(n,m)(b;b). From (3.4) on a single mode,

    D_b Psi_(n,m)=mu_(n,m)Psi_(n,m),
    |mu_(n,m)|<=C_b(n+1).                            (3.6)

There is no division by an assumed complex zero-free radial function.
Normalization at b is supplied by the boundary problem itself.
For every h in H^(1/2)_q, continuity of P_b and full basis convergence
give

    P_b h=sum_(n,m)h_(n,m)r_(n,m)(xi;b)Psi_(n,m)       (3.7)

in H¹ on every fixed finite real exterior shell. Its conormal is the
complete diagonal D_b, including both infinite degree tails.

## 4. Confocal realization and the exact positive-weight inverse

On V let B_0 be (0.2) minus a P(b)<D_b u_b,v_b>. Dividing by a gives

 sum_(n,m) { integral_I[P u' conjugate(v')
          +(lambda_(n,m)-QP-m²/P)u conjugate(v)] dxi
                  -P(b)mu_(n,m)u(b)conjugate(v(b)) }. (4.1)

It is bounded V->V' by (3.2),(3.4). The WHOLE operator, including the
outer conormal-area term, is diagonal. The physical unit-normal DtN
alone is not being called diagonal.

To prove onto, choose an enclosing sphere outside xi=b. For F in V',
apply F to the restriction of a test function on the larger
zero-inner-trace H¹ space. This defines a bounded functional there.
Solve by section3. Outside b the result is homogeneous and outgoing,
so is P_b of its trace. Restrict the result to I. Extend any test in V
past b by its trace lift and use Green's identity to cancel the exterior
volume term with (0.3). This gives B_0 u=F and a finite bound
||u||_V<=M_0||F||_(V'). Conversely a kernel vector glued to its outgoing
P_b extension solves the zero-forcing larger problem and vanishes.
Thus B_0 is an isomorphism with ||B_0^-1||<=M_0.
No sign for Re D_b and no interior nonresonance premise was used.

Let W_t multiply the (n,m) coefficient by e^(tn), also on anti-dual
coefficients. For finite real t set

    V_t={u:W_tu in V}, Y_t={F:W_tF in V'},
    ||u||_(V_t)=||W_tu||_V, ||F||_(Y_t)=||W_tF||_(V').

For positive t these are genuine subspaces of V and V'. Y_t is NOT
the ordinary anti-dual of V_t, which would have the opposite weight.
For negative t use completions of finite arrays where needed.
Equation (4.1) commutes with W_t on finite arrays. Each mode and its
orthogonal complement are invariant under B_0 and its inverse by
uniqueness. Orthogonal summation of their inverse estimates and
density give

    ||B_0^-1||_(Y_t->V_t)<=M_0                       (4.2)

for every finite t>=0. This is a weighted realization of one fixed real
inverse. It does not require inversion of a large complex deformation.

## 5. Complete oblate pullback and the negative-weight dual estimate

Choose a fixed smooth cutoff chi on (0,infinity), zero near zero,
one near s, and zero on a neighborhood of b and above. Its support
can be contained in (s/2,b). For the fixed radial coordinate v put

    T_g(v,omega)=v+chi(v)g(omega), J_g=1+chi'(v)g,
    h_j=chi L_jg, h_Z=chi Zg.

If g is real and small in C¹, J_g>0 and T_g>0. The map
Phi_g(X(v,omega))=X(T_g(v,omega),omega) is a global real diffeomorphism
off K: each ray maps increasingly onto itself and the inverse is smooth
in sphere charts. It equals the identity on an open confocal ellipsoid
about K, so extends smoothly through K by the identity. It is identity
outside a compact set, sends E onto precisely D_g, and transports the
whole boundary and both material and exterior connectedness. This proves
all CB legality assertions. The cutoff and Cauchy bound (2.6) also give
||Phi_g-Id||_(C¹)<=C_S||g||_S with fixed constants.

The chain rule is
u_xi=w_v/J_g, L_ju=L_jw-h_jw_v/J_g, Zu=Zw-h_Zw_v/J_g,
and dxi=J_g dv. Substitution in (0.2) gives the complete pulled form

 a integral [ P(T_g)/J_g w_v conjugate(z_v)
  +J_g sum_j(L_jw-h_jw_v/J_g)
                         (conjugate(L_jz)-h_j conjugate(z_v)/J_g)
  -J_g/P(T_g)(Zw-h_Zw_v/J_g)
                         (conjugate(Zz)-h_Z conjugate(z_v)/J_g)
  -Q(T_g²+eta²)J_g w conjugate(z)] dv d omega.        (5.1)

The outer term is unchanged, because the map is the identity on its
whole collar. For complex g, (5.1) means holomorphic coefficient
extension: h_j,h_Z,J_g,P(T_g) in its second factors are NOT conjugated.
This is the inverse-transpose complexified geometric formula.

The complete scalar coefficient list is

 w_v conjugate(z_v):
       P(T_g)/J_g+sum_j h_j²/J_g-h_Z²/[J_g P(T_g)];
 L_jw conjugate(L_jz): J_g;
 Zw conjugate(Zz): -J_g/P(T_g);
 L_jw conjugate(z_v), w_v conjugate(L_jz): -h_j;
 Zw conjugate(z_v), w_v conjugate(Zz): +h_Z/P(T_g);
 w conjugate(z): -Q(T_g²+eta²)J_g.                  (5.2)

The physical volume a³(T_g²+eta²)J_g has canceled the Laplacian
denominator. In (5.2) the ONLY denominators are J_g and 1+T_g².
In particular the complex equation T_g²+eta²=0 introduces no inverse
coefficient in the weak operator. This is essential for a wide angular
analytic input; small real C¹ control alone would not suffice.

Fix finite t>=0 provisionally, put sigma_1=sinh(t+2), and S=sigma_1+1.
Cauchy (2.6) bounds h_j on Q_sigma1 by C||g||_S uniformly in v.
Choose epsilon_0>0 so that ||g||_S<epsilon_0 gives
|J_g-1|<1/2 and |T_g-v|<min(s/4,1/4) on I x Q_sigma1.
Since v is real and |Im T_g|<1/4, Re(1+T_g²)>15/16.
All inverse coefficients are bounded. The differences of every
coefficient in (5.2) from its g=0 value have sup norm <=C_(t,S)||g||_S
on Q_sigma1, uniformly in v. This follows by the reciprocal-difference
identity, the displayed linear and quadratic h terms, and
|eta|²<=1+sigma_1². Choose epsilon_0<=1 to absorb quadratic g terms.
The term eta²(J_g-1) is included.

The analytic multiplier bound (2.4), with T=t+1, and the two basis
changes (1.4) give, for each coefficient difference c,

    sup_v||W_(+/-t) M_c W_(+/-t)^-1||_(L²->L²)
                                     <=C_(t,S)||g||_S. (5.3)

For D equal to partial_v, any L_j, Z, or the identity, (2.5) gives

    ||W_(+/-t)D W_(+/-t)^-1||_(V->L²)<=C_t.          (5.4)

If D* is the unweighted anti-dual adjoint, exact pairing on finite
arrays gives

    W_t D* W_t^-1=(W_-t D W_-t^-1)*.                 (5.5)

Thus the negative-weight estimate in (5.4), not an unproved dual
positive-weight assertion, bounds (5.5) from L² to V'. Each term
of B_g-B_0 is D* M_c E. Multiplying these three bounded conjugations,
then summing the finite coefficient list, proves

    ||W_t(B_g-B_0)W_t^-1||_(V->V')
                                    <=A_(t,S)||g||_S. (5.6)

The factorial envelope (1.4) and multiplier sum (2.4) pay all
infinite sums. These are same-weight estimates; iterations will not
spend angular width. Every constant is known from fixed geometry,
the real inverse, and a convergent scalar majorant.


exec
/bin/bash -lc "sed -n '2913,3103p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. The fixed angular spaces and a two-sided factorial matrix bound

Let Y_(ell,m), ell>=|m|, be the area-orthonormal complex spherical harmonics,
with -Delta_S Y_(ell,m)=ell(ell+1)Y_(ell,m) and ZY_(ell,m)=imY_(ell,m).
For each m, the closed span of these harmonics is invariant under

    A_q=-Delta_S+Q(1-eta²).

Its diagonal unperturbed operator has compact resolvent. Adding the bounded nonnegative
self-adjoint multiplication Q(1-eta²) preserves self-adjointness and compact
resolvent, for example by the resolvent identity at a sufficiently negative
real point. The min-max principle applied on this fixed m space gives an
orthonormal eigenbasis Psi_(n,m), n>=|m|, with

    n(n+1)<=lambda_(n,m)<=n(n+1)+Q.                    (1.1)

Choose this basis also to diagonalize the commuting reflection eta->-eta
on each finite-dimensional eigenspace; in the m=0 sector choose it real.
No prescribed degree-parity sign or simplicity is assumed.
All m spaces together give the full L² sphere basis. There is no global
simple-spectrum assumption, and every cross-m degeneracy is retained.
The parameter q and these eigenvectors remain real-parameter objects
throughout; they are not reselected at complex shape parameters.

Write C^(m)_(ell,n)=<Psi_(n,m),Y_(ell,m)>. These matrices are unitary on
their respective sequence spaces. Multiplication by eta sends degree ell
only to ell-1 and ell+1, preserving m: the product is a degree ell+1
polynomial, and orthogonality against lower harmonics eliminates degrees
below ell-1. Its parity eliminates degree ell. Consequently V=Q(1-eta²) has bandwidth two, is nonnegative,
and has norm <=Q, independently of m. Both tail recurrences below
apply to this V, including its diagonal part.

Here is a uniform estimate which controls ROWS as well as columns. Choose
an integer R>=2 with R²>=2Q. For a unit Psi_(n,m) put

    T_r^+=||Proj_(ell>=n+r) Psi_(n,m)||_2,
    T_r^-=||Proj_(ell<=n-r) Psi_(n,m)||_2.

A projection outside ell>=|m| is empty and has norm zero. The compression
of A_q to ell>=n+r is bounded below by (n+r)(n+r+1). The compression to
ell<=n-r is bounded above by (n-r)(n-r+1)+Q. Projecting the eigen-equation
and using its bandwidth, for r>=R one obtains, whenever the lower
projection is nonempty,

    T_r^+ <= 2Q r^-2 T_(r-2)^+,
    T_r^- <= 2Q r^-2 T_(r-2)^-.                       (1.2)

Indeed both separating spectral distances are at least r(r+1)-Q>=r²/2.
The off-block multiplication has norm at most Q and only reaches the
corresponding larger tail with threshold r-2. The inverse on each
compressed tail therefore exists at the actual lambda_(n,m). These are
compression resolvents, not deletion of a tail of the equation.

For r=R+2j and r=R+1+2j, iterate (1.2) for j steps and use
(R+2h)²>=(2h)². Define an envelope on nonnegative integers by

    f_r=1                         (0<=r<R),
    f_r=(Q/2)^j/(j!)²,
        j=floor((r-R)/2)          (r>=R).

Then, for every n,ell,m in their full index ranges,

    |C^(m)_(ell,n)| <= f_(|ell-n|).                   (1.3)

The bound also covers r=R,R+1 since f_r=1 there. For every finite real t
and real s,

    K_(t,s)=f_0+2 sum_(r>=1) exp(|t|r)(1+r)^|s| f_r
            <infinity.                              (1.4)

Convergence follows by the ratio test on each of the two factorial-square
tails, with the finite head included. Since
(1+ell)/(1+n) and its reciprocal are <=1+|ell-n|, every row sum AND every
column sum of the absolute weighted matrix

    exp(t ell)(1+ell)^s C^(m)_(ell,n)
                    exp(-t n)(1+n)^(-s)

is bounded by K_(t,s). Cauchy-Schwarz with these row/column sums proves
the Schur bound on l². The same argument applies to the adjoint matrix,
with ell and n interchanged. Thus the change of basis and its inverse are
bounded, uniformly in m, for every same exponential weight t and every
same polynomial Sobolev weight s. The orthogonal sum over m has the same
bound. In particular this covers s=-1,-1/2,0,1/2,1 and both signs of t.
It does not use fixed-m asymptotics or unnormalized special functions.

We use the notation H^s_(t,q) for the coefficient norm

    ||v||_(H^s_(t,q))²=
       sum_(n>=0, |m|<=n) exp(2tn)(1+n)^(2s)|v_(n,m)|². (1.5)

The analogous spherical norm replaces n,Psi by ell,Y. Equation (1.4)
identifies these two spaces with bounded maps in both directions.

## 2. Quantitative analytic multipliers and rotations

We give the analytic estimates used later instead of assuming that an
unspecified analytic class is an algebra. Let h be holomorphic near
closure(Q_sigma), with M=sup_(Q_sigma)|h|. If sinh T<sigma and T>0, then
its degree ell spherical projection h_ell satisfies

    ||h_ell||_2 <= sqrt(4 pi(2ell+1)) M exp(-T ell).    (2.1)

For a real rotation A, the map z -> h(A R_3(z)omega), for real omega,
is holomorphic and bounded by M on |Im z|<=T. Here R_3 is rotation about
e_3 and |Im R_3(z)omega|<=sinh T. Projecting onto Y_(ell,-ell), the
real rotation identity extends by the one-variable identity theorem to
the strip. At z=iT it yields

    |<h(A·),Y_(ell,-ell)>|<=sqrt(4 pi) M exp(-T ell).

Average its square in A with normalized Haar measure. The result is
||h_ell||²/(2ell+1). For completeness, the finite-dimensional reason is
that the rotation representation on degree ell harmonics is irreducible:
the self-adjoint generators J_j=-iL_j have weights m=-ell,...,ell of
multiplicity one and raising/lowering squared factors
(ell-m)(ell+m+1), (ell+m)(ell-m+1). These follow by differentiating the
rotation commutators and sum J_j²=ell(ell+1). The nonzero adjacent factors
force any nonzero invariant subspace to contain every weight. The Haar
average of a conjugated rank-one projection therefore is scalar, and its
trace gives scalar 1/(2ell+1). This proves (2.1).

On the real sphere evaluation on degree h harmonics has norm
sqrt((2h+1)/(4 pi)): the sum of squared absolute values of an orthonormal
basis is rotation invariant, and its integral is 2h+1. Therefore

    ||h_h||_infinity <= (2h+1) M exp(-T h).             (2.2)

If a_h is any degree h harmonic, multiplication by it connects only
degrees j,ell with |j-ell|<=h. The upper bound j<=h+ell follows from
harmonic decomposition of a polynomial product. For j<ell-h, pair the
product against a degree j harmonic and move conjugate(a_h) to that
harmonic; its degree is at most h+j<ell, giving zero by orthogonality.
Each block of multiplication has L² norm <=||a_h||_infinity. Block Schur
sums, with at most 2h+1 nonzero degree blocks in each row and column, give

    ||exp(tN)(1+N)^s M_(a_h) exp(-tN)(1+N)^(-s)||
       <=(2h+1) exp(|t|h)(1+h)^|s| ||a_h||_infinity.   (2.3)

Here N denotes spherical degree and the norm is L² to L². Summing (2.3)
with (2.2), for T>|t|, gives the explicit finite majorant

    M sum_(h>=0) (2h+1)²(1+h)^|s| exp(-(T-|t|)h).     (2.4)

The spherical series for h converges uniformly, so the limit is its actual
pointwise multiplier. Thus (2.4) is a bound for the complete infinite
operator. Conjugating by the two changes of basis of section 1 proves
the same-weight multiplier bound in H^s_(t,q). No output radius is lost.

Each L_j preserves spherical degree and has norm <=ell+1 on that degree.
Together with section 1 this proves, for either sign of t,

    ||L_j v||_(H^0_(t,q)) <= C_t ||v||_(H^1_(t,q)).    (2.5)

These bounds apply to tensor coefficients by treating their finitely many
scalar components. If sigma_1<sigma_2, Cauchy's estimate along the complex
flows exp(z L_j) gives

    sup_(Q_sigma1)|L_j g| <= C_(sigma1,sigma2)||g||_sigma2. (2.6)

To justify its domain uniformly, closure(Q_sigma1) is compact, the flows
preserve omega·omega=1, and a sufficiently small complex disk of flow
times sends that compact set into Q_sigma2. Its radius depends only on
the two fixed widths. The same observation bounds any fixed number of
angular derivatives when required for real smoothness.

We also need complex angular growth for each mode. Every omega in Q_sigma
is a real rotation of cosh r e_3+i sinh r e_1 with 0<=r<asinh sigma,
because its real and imaginary parts are orthogonal and their squared
lengths differ by one. This point is obtained from e_3 by an imaginary
rotation of length r. On degree ell the norm of that rotation is <=e^(r ell),
since its self-adjoint infinitesimal generator has spectrum -ell,...,ell.
The polynomial continuation of a spherical harmonic hence obeys

    |Y_(ell,m)(omega)|
       <=sqrt((2ell+1)/(4 pi)) exp(r ell).             (2.7)

Use (1.3) and sum over ell. Factoring out sqrt(n+1)exp(r n) leaves a
convergent sum bounded by a constant times
sum_r f_r (1+r)^(1/2) exp(r asinh sigma). Consequently

    sup_(Q_sigma)|Psi_(n,m)|
       <=C_sigma sqrt(n+1) exp((asinh sigma)n).        (2.8)

The same harmonic expansion converges normally on every compact part of
the complex quadric, so Psi_(n,m) is single-valued there. Cauchy estimates
give derivative convergence in its charts. In particular it is smooth on
the complete real sphere, including the rotation axes. No polar division
or removal of poles occurs anywhere in this construction.



exec
/bin/bash -lc "sed -n '3378,3629p' runs/20261021T231143Z_662ab3ec6ea8/log.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. The original load, the complete inverse, and actual-field identity

On xi=b put

    p_b=exp(ik d·c)exp(iq b eta), p'_b=iq eta p_b,
    F_p(v)=a P(b)<p'_b-D_b p_b,v_b>.                  (6.1)

This is the TOTAL-field transparent load, because only U-p is outgoing.
The pullback is identity near b, so this load is independent of g.
No new illumination, angular incident derivative, or free source is
introduced. The translation phase and coefficient one are preserved.

For every finite t, p_b and p'_b are bounded and holomorphic on every
finite Q_sigma. Choose T>t+1 in (2.1), sum its entire exponential
tail with the trace polynomial factors, and use (1.4). This gives
p_b in H^(1/2)_(t,q), p'_b in H^(-1/2)_(t,q). By (3.6), D_b maps
the first to the second. The weighted trace (3.2) therefore gives

    ||F_p||_(Y_t)<=L_t<infinity.                     (6.2)

This bound is for the specified original load before solving, not for
an unknown solution trace.

If M_0 A_(t,S)||g||_S<1/2, the norm-convergent Neumann series on the
SINGLE space V_t gives

    w_g=B_g^-1 F_p, ||B_g^-1||_(Y_t->V_t)<=2M_0,
    ||w_g-w_0||_(V_t)<=2M_0² A_(t,S)L_t||g||_S.      (6.3)

For real g, w_g lies in V. Push it through Phi_g into the actual
truncated fluid, and attach outside b the field
p+P_b(w_g(b)-p_b). Values match, and (5.1),(6.1) match conormals.
Green's formula gives a homogeneous Helmholtz field with zero entire
inner trace and outgoing scattered part. Interior and smooth-boundary
regularity give the usual physical solution. The uniqueness proved
in section3 identifies it with U_(D_g) on its COMPLETE own exterior.

Set A_g=w_g(b)-p_b and h_g=A_g-A_0. They are full angular arrays, and

    ||A_g||_(H^(1/2)_(t,q))<=C_t,
    ||h_g||_(H^(1/2)_(t,q))<=C_h||g||_S.             (6.4)

Here C_t is uniform for the chosen small ball. In coefficients the
second bound means sum_(n,m)(n+1)e^(2tn)|h_(g,n,m)|²<=C_h²||g||_S².
Thus the field has been identified physically, with its full original
load, before defining any continuation inside the obstacle.

## 7. All-m radial propagation through zero and normal convergence

Now choose the finite t used in sections5–6. Let h=1/4 and
Omega={-h<Re xi<b+2, |Im xi|<h}. On its closure put

    delta=min|1+xi²|>0, Pmax=max|1+xi²|,
    ell_Omega=max|xi-b|.

In fact Re(1+xi²)>=15/16. The radial equation (3.5) has holomorphic
nonsingular coefficients on a neighborhood of this closure. Its actual
initial data (1,mu_(n,m)) at b define a single-valued holomorphic
solution there by ordinary linear ODE uniqueness; the rectangle is
simply connected. In particular zero is an ordinary point of this
equation, for EVERY azimuthal order.

For N=n+1 the state y=(r,P r'/N) satisfies exactly

 y'=[ 0                         N/P
      (lambda_(n,m)-m²/P-QP)/N     0 ] y.             (7.1)

Using |m|<=n and (1.1), the induced l¹ matrix norm is at most B N,
where B=2+2/delta+Q(1+Pmax) is a safe fixed bound. The initial state
has norm at most 1+P(b)C_b by (3.6). Gronwall on the straight segment
from b gives

    sup_(Omega)|r_(n,m)|<=C_rad exp(L_rad n),
    L_rad=B ell_Omega,
    C_rad=(1+P(b)C_b)exp(L_rad).                     (7.2)

The full term -m²/P in (7.1) is retained. No fixed-m asymptotic
or sign argument near the disk is substituted for this uniform bound.

Combine (7.2) with (2.8) on Q_1. Put L_out=L_rad+asinh(1) and choose

    t=L_out+2, sigma_1=sinh(t+2), S=sigma_1+1.        (7.3)

All are finite and fixed before g. For any A in H^(1/2)_(t,q),

 sup_(Omega x Q_1)|sum A_(n,m)r_(n,m)Psi_(n,m)|
   <=C ||A||_(H^(1/2)_(t,q))
                  [sum_(n>=0)(2n+1)e^(-2(t-L_out)n)]^(1/2). (7.4)

This is Cauchy-Schwarz after dividing each term by
sqrt(n+1)e^(tn). The complete multiplicity 2n+1 is present.
The same estimate with n>=N gives a tail tending to zero uniformly.
It proves normal absolute convergence, joint holomorphy, and all fixed
mixed derivative convergence by Cauchy estimates on smaller product
charts. This includes xi=0 and negative xi in Omega.

Define

 mathcal H_g(xi,omega)=exp(ik d·c)exp(iq xi eta)
                     +sum A_(g,n,m)r_(n,m)(xi;b)Psi_(n,m)(omega). (7.5)

Equations (6.4),(7.4) prove (S2), a uniform absolute bound as well,
and the analogous derivative bounds on smaller products. For real
b<xi<b+1 its scattered series agrees with the actual P_b A_g by
(3.7). H¹ agreement implies pointwise agreement since both sides
are continuous. Each summand solves physical Helmholtz on xi>0 by
(0.2),(3.5); normal derivative convergence passes the equation to the
sum, including the physical axes.

For real g reduce epsilon so s/2<s+g<b. The set

    {X(xi,omega):s+g(omega)<xi<b+2}

is connected: move outward at fixed omega to any fixed leaf between
sup(s+g) and b+2, then along that connected leaf. Analytic unique
continuation from b<xi<b+1 identifies (7.5) with the actual U_(D_g)
on this ENTIRE real fluid set. No inward continuation was used to
construct the physical inverse. In particular its limit on xi=s+g
is the actual zero whole-wall trace.

## 8. One common physical complex domain covering all real points off K

This section supplies a single-valued physical domain, not merely
separated-coordinate notation. For a complex point z in C³ set
v=z-c, Z=v·d, V=v-Zd, R2=v·v, and define

    D(z)=(R2-a²)²+4a² Z²,
    u(z)=(R2-a²+sqrt(D(z)))/(2a²),
    xi(z)=sqrt(u(z)),
    omega(z)=V/[a sqrt(1+u(z))]+[Z/(a xi(z))]d.       (8.1)

Start where Re D>0 and Re u>0, using the principal square roots.
Also require xi in Omega and omega in Q_1. These conditions define
an open branch domain D_br. The identity
a²u²+(a²-R2)u-Z²=0 proves omega·omega=1 there.
Since Re u>0, sqrt(1+u) is unambiguous; alternatively it is the
positive continuation of sqrt(P(xi)). Formula (8.1) has no polar
angle or division by a transverse radius. Every real point with
0<xi<b+2 belongs to this domain.

On D_br the function H_in,g=mathcal H_g(xi(z),omega(z)) is
single-valued holomorphic with the uniform difference bound (7.4).
On the component containing the real shell it solves complex
Helmholtz: the holomorphic differential expression vanishes on the
real open shell and hence identically by the several-variable
identity theorem (apply the one-variable identity theorem successively
in local real boxes). The same reasoning applies to any restriction
below. The real shell is connected, so is contained in one component.

To attach a common complex exterior, set

    R0=a sqrt(1+(b+1/2)²),
    ell=[a(b+2)-R0]/10>0.

Positivity follows from b=s+2>2. Every point of the real sphere
|x-c|=R0 has b+1/2<=xi<=sqrt(1+(b+1/2)²)<b+1.
Thus this whole sphere and a fixed collar are within the already
identified exterior and the convergent continuation.

On the larger real collar
R0+ell/2<=|x-c|<=R0+4ell, the coordinates still satisfy 0<xi<b+2.
Its compactness gives theta>0 so that its complex tube of width
2theta lies in D_br, has coordinates in smaller product subsets,
and theta<ell/2. Shrink theta if necessary for the same coordinate
and derivative controls on the sphere |x-c|=R0 and a collar of it.
All choices involve only the fixed data.

Let D_in be the connected component, containing the indicated real
points, of

    D_br intersect {|Re(z-c)|<R0+3ell, |Im z|<theta}.

It contains every real x outside K with |x-c|<R0+3ell. To see that
these real points are connected, write the radial upper bound as
xi<sqrt(((R0+3ell)/a)²-1+eta²), whose minimum is positive.
Each point can move on its confocal ray to a common sufficiently
small positive xi leaf, and that leaf is connected. D_in is
conjugation invariant because its defining conditions are and the
component contains a real set.

Let

    D_out={z:|Re(z-c)|>R0+ell, |Im z|<theta}.

For y on the sphere S_R0 and z=x+i v in D_out,

    Re((z-y)·(z-y))=|x-y|²-|v|²>ell²-theta²>0.

The principal outgoing kernel
Phi_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/(4pi sqrt((z-y)·(z-y)))
is therefore holomorphic there. Use the actual scattered Cauchy
data f_g=H_in,g-p and t_g=partial_nu(H_in,g-p) on S_R0 and define

 H_out,g(z)=p(z)+integral_(S_R0)
             [f_g(y)partial_(nu_y)Phi_k(z-y)-Phi_k(z-y)t_g(y)]dS_y. (8.2)

The sign uses the normal directed out of the ball. On the real
exterior it is exactly the actual outgoing representation, by section3
and Green's identity. Both data and their differences are bounded in
C^0 by C and C||g||_S respectively, from (7.4) and Cauchy estimates
on the fixed sphere collar. Thus (8.2) is a complete physical
representation, not an independently prescribed layer density.

The kernel and its indicated y derivative are uniformly bounded
throughout D_out. Indeed the squared root has modulus bounded away
from zero by ell²-theta²; as |x| grows its modulus grows proportionally
to |x-y|. Moreover |Im sqrt((x-y+i v)²)|<=|v|<=theta:
squaring the usual formula for the imaginary part reduces this to
((x-y)·v)²<=|x-y|²|v|². Hence its exponential is bounded by e^(k theta).
The differentiated kernel contains only fixed k, reciprocal powers
of this root, and bounded ratios of |z-y| to the root. This proves

    sup_(D_out)|H_out,g-H_out,0|<=C_out||g||_S.       (8.3)

Differentiation on compact subsets or under the compact-surface
integral proves holomorphy and the complex Helmholtz equation.

The intersection D_in intersect D_out is EXACTLY the tube-shaped set
R0+ell<|Re(z-c)|<R0+3ell, |Im z|<theta: the whole of this set
was placed in D_br by the compact collar choice and is connected,
so it lies in the chosen D_in component. This intersection is
connected and contains the real full collar. On that collar (7.5)
and (8.2) equal the same actual field. The holomorphic identity
theorem gives equality throughout the intersection.

We may therefore glue them on

    mathcal D=D_in union D_out.                     (8.4)

It is a fixed connected conjugation-invariant open set, and contains
ALL real R³\K. Formula (8.4) and the two proven sup bounds give (S1).
The gluing has been checked on the entire overlap, so no unexplained
monodromy or incompatible continuation branch is being suppressed.
On every real exterior point the glued field is the actual U_(D_g).

Every compact T subset R³\K has a positive tube radius inside this
open set by compactness; Cauchy estimates on a smaller tube give
the stated derivative bounds. This holds even when T includes the
whole material-interior region outside a prescribed neighborhood
of K. The real field is single-valued on all R³\K; no statement about
a single physical value on K has been made.

For g=0 our field is the unique actual reference field outside E.
C142 Lemma5.1 supplies a real analytic single-valued continuation
on the same connected R³\K; analytic unique continuation therefore
identifies it with H_0 there. At its oblate endpoint, C142 uses
z_old=sqrt(1+xi²), alpha=0 and
A=-Delta+q²(1-eta²), B=-L_12². Changing variable in its radial equation
gives exactly (3.5). Thus geometry, normalization, and every active
mode agree. The old exact-ellipsoid uniqueness result is not being
reproved or claimed as new.


codex
The localization and energy steps close correctly. The proof obtains strict nesting from the cited native fact, proves confinement using the actual competitor’s wall, and then applies the fixed inverse bound. The final integration also supplies the full continuation tube, including when the shell extends beyond the separated-coordinate rectangle.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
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

web search: 
web search: Dunster "1601.00699" "1.20" spheroidal ...
web search: 
web search: '(1.1)'
codex
The mathematical and reference checks are complete. I’m writing the verification report, covering the forward estimates, the competitor localization, and the final energy contradiction within the stated strong analytic neighborhood.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a51ec73d8da6c9ec0151a4d70e714b842ccae855
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a51ec73d8da6c9ec0151a4d70e714b842ccae855
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a51ec73d8da6c9ec0151a4d70e714b842ccae855
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a51ec73d8da6c9ec0151a4d70e714b842ccae855
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T231143Z_662ab3ec6ea8/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
427,601
{
  "verification_report": {
    "summary": "The proof establishes the stated unconditional strong-analytic oblate full-fiber theorem. Sequential verification of the carrying arguments, the complete internal forward and consumer proofs, and their final integration found no critical errors or gaps. The statement is self-contained, the local notation translations preserve the physical fields, and no prohibited source substitution or unproved residual narrowing is used. Historical review records do not establish any new mathematical step.\n\nThe forward construction retains every angular mode and multiplicity. Its two-sided factorial basis estimates justify the same-weight multiplier and rotation bounds, including the negative-weight adjoint estimate needed for the test slot. The fixed physical inverse and unchanged original-plane load yield the actual perturbed solution before continuation. Uniform radial propagation and the weighted trace estimate justify the normally convergent expansion through xi=0. The physical branch construction and outgoing Green representation agree on their entire connected overlap, giving one common complex domain containing all real points off K. The separate physical face charts and their uniform estimates do not identify the two disk sheets.\n\nModule Z correctly proves a uniform inverse for arbitrary admissible obstacles confined near the zero-volume core. Its contradiction argument obtains zero outer trace, propagates the weak limit to zero on the connected complement, and uses the fixed compact remainder to exclude concentration of gradient energy. The resulting bound concerns the actual material-zero total field with the original load. Module O correctly combines the complete odd-plane loading with nonzero outgoing flux to obtain a nonzero physical value jump for every allowed parameter, a fixed annulus, and the stated Sobolev filling obstruction.\n\nThe statement of native fact f0504a2b98a31670 was checked in the fact graph. The proof supplies its exact C142 C0–C4 inputs before applying part 4, and supplies the global smooth ambient map, full C1 bound, support condition and radii before applying part 2. No unproved conditional narrowing is inherited. The meridional quotient argument handles critical zeros and both axial fiber branches. Fixed side-boundary margins preserve the dimension bound for the perturbed common-zero pair, and the integral division formula justifies removing the moving known wall. These uses match Demailly's 2012-06-21 text, Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition 8.2: [primary text](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).\n\nFor a distinct matching competitor, strict nesting is established first. Maximizing xi over its entire closure then produces an actual accessible wall patch whenever it reaches outside the fixed core. Its nonzero physical conormal and two real wall parameters give a common complex hypersurface, contradicting the quotient dimension bound. After confinement is proved, the connected actual-fluid region identifies both observation-sheet values, and Sobolev slicing contradicts the independently fixed H1 budget. No competitor regularity, topology or response restriction beyond the stated CB hypotheses is inserted.\n\nThe final integration supplies all F1–F5 internally. In particular, it uses the global physical continuation when the consumer shell exceeds the finite separated rectangle, identifies the same reference field on the whole tube, and fixes every threshold before g and B. The spherical and oblate formula checks agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and [DLMF 30.14](https://dlmf.nist.gov/30.14). The archived prolate normalization check also matches [Dunster v3, equations (1.20) and (2.1)](https://arxiv.org/pdf/1601.00699v3); its asymptotic theorems are not used for the oblate estimates. External checks followed arXiv theorem search with primary-source web retrieval. The verdict covers the specified strong analytic neighborhoods of fixed axial oblate references, not general CB uniqueness or all C1-small analytic perturbations. No mathematical computation was used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
