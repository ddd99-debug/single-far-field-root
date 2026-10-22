# Complete native author publication: unconditional strong-analytic axial oblate full-fiber theorem

execution_backend: PHAROS. Worker stage11a, continuation round27.
Status: AUTHOR_UNVERIFIED. This is one complete proof_attempt, not a fact or a native correctness verdict. No fact_submit is authorized or made in this assignment.

The complete F and C proofs, including all Z/O arguments, are reproduced internally. Their unverified GM records are provenance only. The sole native conclusion used is fact_id f0504a2b98a31670 parts 2 and 4, with its exact hypotheses paid in the retained proof. The accepted prolate theorem is not extended by citation.

The full following document bodies are the publication evidence; no path-only proof or summary replaces them. Independent review is ADVICE_ONLY.


===== BEGIN COMPLETE DOCUMENT S.md =====

# Strong-analytic oblate neighborhoods with singleton full CB fibers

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

===== END COMPLETE DOCUMENT S.md =====


===== BEGIN COMPLETE DOCUMENT P.md =====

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

===== END COMPLETE DOCUMENT P.md =====


===== BEGIN COMPLETE DOCUMENT RESULT.md =====

# Result: one complete author proof of the oblate full-fiber theorem

execution_backend: PHAROS. Worker stage11a, continuation round27.
Status: AUTHOR_UNVERIFIED. No fact_submit, verifier verdict or new fact.

The assigned integration is complete as an author proof. For every fixed
k>0,d,c,a,s with a,s>0 and the oblate short axis parallel to d, the final
statement selects a finite strong angular width S and epsilon>0 before
g and before B. Every allowed whole graph D_g with ||g||_S<epsilon is
legal CB and is asserted to have singleton full complex FF4 fiber among
ALL original legal CB competitors. The final theorem has no independent
F1–F5 premise or additional constraint on B.

The complete 1043-line forward proof and 1935-line consumer proof are
internal and byte-exact, including the entire Z uniform inverse/source
proof, O actual jump proof, reference C0–C4, known-wall division,
complete axial fibers, fixed proper projections, actual accessible wall,
whole-B confinement and fixed fluid paths. No unverified GM is cited as
a predecessor. The source proofs and actual historical review bindings
remain available in full; selected complete carrying sections are also
inside the 5206-line P.md. The 821-line S.md puts the final unconditional
statement after its internal supporting statements.

The new integration fixes the independent H1 budget first, then the
reference annulus and positive jump, then a fixed positive height whose
slice energy exceeds that budget, and then the thinner confocal core.
F's global physical complex domain covers the consumer's ENTIRE compact
shell, even if ell=s+2+1/a exceeds the finite separated rectangle.
Only then is a sufficiently small common tube chosen. The restriction
of the same actual H_g gives all F1–F5 with m(e)=C_F e and the same
physical C142 reference H0. The shape threshold is decreased last.

The old source conventions are reconciled explicitly: F's u_D is its
scattered field; C's u_D is its material-zero total field. The two
reference angular normalizations are retained, not equated. C's annulus
P and margin j_* are used throughout the final energy contradiction.

The only native conclusion invoked is f0504a2b98a31670 parts 2 and 4,
after their exact hypotheses are paid. The accepted prolate theorem
536348d713ad1b11 remains prolate and is method provenance only here.
Original C029/C043/C048/C137/C139/C140/C142 credit is preserved.

Author assessment: no remaining independent mathematical interface or
carrying gap was identified in the full integration. The new sub55
consumer review and earlier forward and Z/O reviews were read completely;
all are ADVICE_ONLY. While packaging, the consumer review acquired its
completed final-integration appendix, which was then read in full. That
appendix independently covers the exact current S821/P5206, all 15
embedded blocks and the entire new 233-line integration, with matching
hashes. It requests no mathematical correction. The reviewer did not
read the subsequently written result/source/audit documents or native
publication/report. No native correctness verdict is claimed.

Route worth continuing: yes. Main should settle the final publication
and source identities against that exact whole reading, then decide
any single subsequent gate.
This author assignment ends after the one full native proof_attempt,
exact readback and timestamped round report. No auxiliary gate or next
route is launched. The scope remains the specified strong analytic
neighborhood of each fixed axial oblate reference; general CB uniqueness,
nonaxial references and all C1-small analytic walls are not concluded.

===== END COMPLETE DOCUMENT RESULT.md =====


===== BEGIN COMPLETE DOCUMENT SOURCE_SCOPE.md =====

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

===== END COMPLETE DOCUMENT SOURCE_SCOPE.md =====


===== BEGIN COMPLETE DOCUMENT SELF_AUDIT.md =====

# Whole integration author audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is an author audit,
not an independent review or a native correctness verdict.

| Obligation | Check in the complete manuscript |
| --- | --- |
| Original experiment | Final theorem fixes k,d before all geometry; coefficient-one exp(ikd·x), translation phase and every complex FF4 value are retained. |
| Whole known body | F E equals C A0; both exact definitions of D_g include an open ellipsoid around K. The maps send entire material, wall and exterior. |
| Legal input class | The same bilinear Q, Hermitian angular norm, finite Q_S, real g and neighborhood-of-closure holomorphy occur in F, C and the final theorem. |
| Complete source proofs | Entire F S161/P1043 and C S551/P1935 are embedded unchanged. The complete Z/O blocks remain inside C, including their full infinite-mode and source arguments. |
| Notation collision | u_D is explicitly translated between scattered and material-zero fields. M_res, C_B and M_J stay distinct. No global source substitution changes the original proofs. |
| Reference identity | Both g=0 fields equal the same actual exterior solution. Real analytic continuation on connected R³ minus K identifies the physical reference everywhere off the disk; complex identity on the connected common tube identifies its holomorphic realizations. |
| Modal normalizations | The sphere-area and one-dimensional angular bases are kept local. Physical equality, not coefficientwise equality, identifies H0. C's P,j_* are used consistently. |
| Independent full inverse | Z fixes the ambient ball, coercive form and complete compact remainder before B; its confinement estimate uses eventual off-K tests, full radiation and gradient-concentration exclusion. No Mosco, containing-disk or capacity-small premise is added. |
| Original plane load | The full transparent total-field load is retained in F and Z. The budget C_B is fixed from that load, not from an unknown response. |
| Height order | Z budget, O reference annulus/jump, fixed positive delta, then smaller b_c, then complete shell and tube. No height or core is selected from g or B. |
| Entire shell | ell=s+2+1/a may exceed the separated rectangle. P_INTEGRATION C uses F §8's global physical domain and actual outgoing sphere Green gluing, including its full connected complex overlap. |
| Tube quantifier | Compact Acal lies off K. Positive d_A and tau=(1/8)min(1,tau_geom,d_A) give a larger buffer inside both domains. No arbitrary fixed-width claim is used. |
| Actual field throughout | Restriction preserves one global H_g. F already pays the entire own-exterior identity. C's fixed seed lies there for e<1/4. |
| Both complex equations | Physical conjugation preserves the same tube. The sharp reference and perturbed error bounds are consequently the same; both quotient equations are kept. |
| F1–F5 | All five are explicitly supplied with finite reference-only S, epsilon_F, chosen tau and m(e)=C_F e; no B condition or desired-conclusion assumption occurs. |
| Strong forward all modes | F retains both basis transformations, all rows/columns, signed weights, negative-dual test estimate, full original load/inverse and all-m propagation through xi=0. |
| Physical faces | F's signed charts are retained as opposite physical lifts. No glued ambient field through the disk or identification of the two face values is asserted. Only fixed-height values enter the consumer. |
| Exact native entry | C proves C142 C0–C4 with nonzero oblate phase correction, complete layer energy and analytic carrier input. Native f0504 part4 yields W; full global C1 map and r<r+1<L pay part2. |
| Complete common-zero sets | Meridional quotients, critical wall zeros and the two crossing axial lines are retained. Fixed side-boundary joint margins and finite proper projections control the whole complex pair. |
| Moving-wall division | Actual physical zero trace is paid before complexification. Integral division crosses the whole known wall; both errors are controlled by d_H/h+M2 e/2. |
| Every original B | Native strict nesting is obtained first. C VIII maximizes xi over the entire obstacle, gives a true exterior half-box and actual nonzero conormal, then a forbidden common hypersurface. B need not be analytic or radial. |
| Hidden fluid and paths | The native full O_D includes all hidden common fluid. After whole-core containment, explicit radial/sphere paths make the observation region actual own fluid; no unproved connectivity of G_B minus K is used. |
| Ambient energy | The physical material-zero extension fills the entire cylinder. Only its top/bottom values use continuation; no homogeneous equation through material is claimed. Four errors <=j_*/8 leave j_*/2 and slice energy >C_B². |
| Final threshold | All shape, pair, map and field tolerances are positive and fixed first. One finite minimum in J.3 works for every g, then every B. |
| Native dependency boundary | Only f0504 parts2/4 are invoked as native conclusions. All new F/C/Z/O mathematics is internal, not a chain of unverified facts. |
| Historical scope | Exact ellipsoid uniqueness and prior sphere/prolate theorems are not claimed new. C043's positive-capacity mass/mask/two-source mechanism and C137's full original load retain credit. |
| Independent reading | Three completed sub55 cards were read; no carrying repair requested. The last card's completed appendix covers the exact S821/P5206, 15 embedded blocks and final integration. The later author metadata/publication/report are outside its reading scope. None is treated as the verifier. |
| Source identity | 181 administrative source, native-evidence, public-review and assembly checks passed after refreshing the concurrently completed review. These test bytes and status/scope records; they do not certify the mathematics. |

Written stress tests included a small a making the shell larger than
F's rectangle; tiny positive s; a competitor avoiding or crossing the
disk; a maximum on an axis; singular reference/perturbed zeros; and
a wall patch with nonuniform conormal size. Each uses the existing
fixed-domain argument with constants allowed to depend on the fixed
reference. No parameter is sent to a forbidden zero value.

The author found no additional carrying assumption or unresolved
interface. No mathematical computation, auxiliary fact, fact_submit,
new actor or source edit was used. Final review and gate remain with main.

===== END COMPLETE DOCUMENT SELF_AUDIT.md =====


===== BEGIN COMPLETE DOCUMENT CHANGE_REUSE_MAP.md =====

# Exact whole-source reuse and final integration

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No source bytes were edited.

The F and C S/P are copied completely, including their local notation and historical scope text. The two original O punctuation repairs already belong to C; they remain documented in sources/consumer_original/EDITORIAL.diff with both original and corrected files. This integration makes no further edit, omission, or normalization inside either source. Source and destination SHA-256, exact lengths and zero-based byte offsets are in BYTE_BINDINGS.json. The following table gives all one-based line ranges.

| Block | Source file and lines | Destination lines | Exact block SHA-256 |
| --- | --- | --- | --- |
| COMPLETE_FORWARD_STATEMENT | sources/forward_original/S.md:1-161 | S.md:35-195 | 40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600 |
| COMPLETE_CONSUMER_STATEMENT | sources/consumer_original/S.md:1-551 | S.md:199-749 | cfc921ae76324b8d9d6f3d2cae7f1e5c4a2b55636a66bff8a85696dbf0482e4f |
| FINAL_UNCONDITIONAL_THEOREM | S_THEOREM.md:1-68 | S.md:753-820 | 37df20bd61881ba545770b82bd2d5f63946553ce032b9c8216df04d99b333f07 |
| NATIVE_F0504_EXACT_STATEMENT | sources/native/f0504_STATEMENT.md:1-405 | P.md:43-447 | d73e22cb7e2258d11c45e42f475b84e1d910b59da729b29633b18a876459e15e |
| C048_COMPLETE_APPENDIX_F | sources/consumer_original/sources/C048/P.md:3-43 | P.md:451-491 | 0a6446648659053f66b7acd728f28315c1ea5400c884b9c7d33908cc43f21ab2 |
| C137_COMPLETE_SOURCE_STATEMENT | sources/forward_original/sources/C137/STATEMENT_PACKET_002.md:1-171 | P.md:495-665 | 62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4 |
| C137_COMPLETE_LEMMA2 | sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md:71-155 | P.md:669-753 | b14d722cb17a5ebf21a6174a49b2d603a5dd988de8d1b842ac54471b046c9b59 |
| C137_ORIGINAL_TOTAL_FIELD_LOAD | sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md:306-341 | P.md:757-792 | c48cfd4659ac657dbfa6adbf5d9cd20a78ab4584d20f21597818e02a7d9aae69 |
| C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION | sources/consumer_original/sources/C139/PROOF.md:88-95 | P.md:796-803 | f6834cc05b5f855a373a40a17931cd413289d726a55fc02de6d83e00fbbe62c6 |
| C140_COMPLETE_COMPACT_CUT_LAWS | sources/consumer_original/sources/C140/candidate_001/PROOF.md:465-591 | P.md:807-933 | 445f8a46a4c6f15d53dcc3d2513aac5dbeeeefe4632a4b09630282d3edb8a4b6 |
| C142_EXACT_REFERENCE_STATEMENT | sources/consumer_original/sources/C142/STATEMENT.md:1-28 | P.md:937-964 | 4b76ce5066ff9b2c75337abd8e4cf4c0485826f27123e16a6c9d42060df63c67 |
| C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT | sources/consumer_original/sources/C142/PROOF.md:1-1018 | P.md:968-1985 | bc89480fd017a6c3d815435183d1df70b32abfc8e8c1f632c4ddefeaf2748b8f |
| COMPLETE_FORWARD_PROOF | sources/forward_original/P.md:1-1043 | P.md:1989-3031 | 8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe |
| COMPLETE_CONSUMER_PROOF | sources/consumer_original/P.md:1-1935 | P.md:3035-4969 | 06f998d104c1c95e845b38fba2af23fa89db3408d73c6f0c221e0df9e0115499 |
| FINAL_UNCONDITIONAL_INTEGRATION | P_INTEGRATION.md:1-233 | P.md:4973-5205 | a7fa56a3702a98a58b6bda7a2aded0d6ace87a14979c15b0c8720660a312c0cc |

The new mathematics is solely the explicit composition in P_INTEGRATION.md: identical whole materials and actual reference field; budget then reference jump/height then core; global physical-domain restriction after the complete shell is fixed; all five actual forward premises with m(e)=C_F e; final fixed threshold; application of the entire internally reproduced all-B argument. The complete 1043-line F proof and 1935-line C proof remain the arguments behind that composition. In particular Z/O are not replaced by summaries, and the accessible-wall/quotient/projection/axis/path steps remain entire.

No duplicate reference normalization is collapsed: F uses sphere area of mass 4pi; O uses L2(-1,1) modes and explicitly restores sqrt(2pi). Their physical reference fields agree by uniqueness and continuation. C's P,j_* are the constants used in the final energy inequality. The symbol u_D is explicitly disambiguated in S_HEADER and P_HEADER. No mathematical correction to either original source was required by the author's whole reading.

===== END COMPLETE DOCUMENT CHANGE_REUSE_MAP.md =====


===== BEGIN COMPLETE DOCUMENT BYTE_BINDINGS.json =====

{
   "blocks" : [
      {
         "destination" : "S.md",
         "destination_byte_end_exclusive" : 9269,
         "destination_byte_start" : 1907,
         "destination_first_line" : 35,
         "destination_last_line" : 195,
         "exact" : true,
         "marker" : "COMPLETE_FORWARD_STATEMENT",
         "selected_bytes" : 7362,
         "selected_sha256" : "40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600",
         "source" : "sources/forward_original/S.md",
         "source_bytes" : 7362,
         "source_first_line" : 1,
         "source_last_line" : 161,
         "source_sha256" : "40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600"
      },
      {
         "destination" : "S.md",
         "destination_byte_end_exclusive" : 32388,
         "destination_byte_start" : 9353,
         "destination_first_line" : 199,
         "destination_last_line" : 749,
         "exact" : true,
         "marker" : "COMPLETE_CONSUMER_STATEMENT",
         "selected_bytes" : 23035,
         "selected_sha256" : "cfc921ae76324b8d9d6f3d2cae7f1e5c4a2b55636a66bff8a85696dbf0482e4f",
         "source" : "sources/consumer_original/S.md",
         "source_bytes" : 23035,
         "source_first_line" : 1,
         "source_last_line" : 551,
         "source_sha256" : "cfc921ae76324b8d9d6f3d2cae7f1e5c4a2b55636a66bff8a85696dbf0482e4f"
      },
      {
         "destination" : "S.md",
         "destination_byte_end_exclusive" : 35708,
         "destination_byte_start" : 32473,
         "destination_first_line" : 753,
         "destination_last_line" : 820,
         "exact" : true,
         "marker" : "FINAL_UNCONDITIONAL_THEOREM",
         "selected_bytes" : 3235,
         "selected_sha256" : "37df20bd61881ba545770b82bd2d5f63946553ce032b9c8216df04d99b333f07",
         "source" : "S_THEOREM.md",
         "source_bytes" : 3235,
         "source_first_line" : 1,
         "source_last_line" : 68,
         "source_sha256" : "37df20bd61881ba545770b82bd2d5f63946553ce032b9c8216df04d99b333f07"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 23430,
         "destination_byte_start" : 2336,
         "destination_first_line" : 43,
         "destination_last_line" : 447,
         "exact" : true,
         "marker" : "NATIVE_F0504_EXACT_STATEMENT",
         "selected_bytes" : 21094,
         "selected_sha256" : "d73e22cb7e2258d11c45e42f475b84e1d910b59da729b29633b18a876459e15e",
         "source" : "sources/native/f0504_STATEMENT.md",
         "source_bytes" : 21094,
         "source_first_line" : 1,
         "source_last_line" : 405,
         "source_sha256" : "d73e22cb7e2258d11c45e42f475b84e1d910b59da729b29633b18a876459e15e"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 30384,
         "destination_byte_start" : 23514,
         "destination_first_line" : 451,
         "destination_last_line" : 491,
         "exact" : true,
         "marker" : "C048_COMPLETE_APPENDIX_F",
         "selected_bytes" : 6870,
         "selected_sha256" : "0a6446648659053f66b7acd728f28315c1ea5400c884b9c7d33908cc43f21ab2",
         "source" : "sources/consumer_original/sources/C048/P.md",
         "source_bytes" : 29812,
         "source_first_line" : 3,
         "source_last_line" : 43,
         "source_sha256" : "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 41086,
         "destination_byte_start" : 30469,
         "destination_first_line" : 495,
         "destination_last_line" : 665,
         "exact" : true,
         "marker" : "C137_COMPLETE_SOURCE_STATEMENT",
         "selected_bytes" : 10617,
         "selected_sha256" : "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4",
         "source" : "sources/forward_original/sources/C137/STATEMENT_PACKET_002.md",
         "source_bytes" : 10617,
         "source_first_line" : 1,
         "source_last_line" : 171,
         "source_sha256" : "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 49604,
         "destination_byte_start" : 41167,
         "destination_first_line" : 669,
         "destination_last_line" : 753,
         "exact" : true,
         "marker" : "C137_COMPLETE_LEMMA2",
         "selected_bytes" : 8437,
         "selected_sha256" : "b14d722cb17a5ebf21a6174a49b2d603a5dd988de8d1b842ac54471b046c9b59",
         "source" : "sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md",
         "source_bytes" : 57762,
         "source_first_line" : 71,
         "source_last_line" : 155,
         "source_sha256" : "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 53033,
         "destination_byte_start" : 49685,
         "destination_first_line" : 757,
         "destination_last_line" : 792,
         "exact" : true,
         "marker" : "C137_ORIGINAL_TOTAL_FIELD_LOAD",
         "selected_bytes" : 3348,
         "selected_sha256" : "c48cfd4659ac657dbfa6adbf5d9cd20a78ab4584d20f21597818e02a7d9aae69",
         "source" : "sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md",
         "source_bytes" : 57762,
         "source_first_line" : 306,
         "source_last_line" : 341,
         "source_sha256" : "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 55103,
         "destination_byte_start" : 53132,
         "destination_first_line" : 796,
         "destination_last_line" : 803,
         "exact" : true,
         "marker" : "C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION",
         "selected_bytes" : 1971,
         "selected_sha256" : "f6834cc05b5f855a373a40a17931cd413289d726a55fc02de6d83e00fbbe62c6",
         "source" : "sources/consumer_original/sources/C139/PROOF.md",
         "source_bytes" : 37249,
         "source_first_line" : 88,
         "source_last_line" : 95,
         "source_sha256" : "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 61387,
         "destination_byte_start" : 55202,
         "destination_first_line" : 807,
         "destination_last_line" : 933,
         "exact" : true,
         "marker" : "C140_COMPLETE_COMPACT_CUT_LAWS",
         "selected_bytes" : 6185,
         "selected_sha256" : "445f8a46a4c6f15d53dcc3d2513aac5dbeeeefe4632a4b09630282d3edb8a4b6",
         "source" : "sources/consumer_original/sources/C140/candidate_001/PROOF.md",
         "source_bytes" : 43322,
         "source_first_line" : 465,
         "source_last_line" : 591,
         "source_sha256" : "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 63016,
         "destination_byte_start" : 61478,
         "destination_first_line" : 937,
         "destination_last_line" : 964,
         "exact" : true,
         "marker" : "C142_EXACT_REFERENCE_STATEMENT",
         "selected_bytes" : 1538,
         "selected_sha256" : "4b76ce5066ff9b2c75337abd8e4cf4c0485826f27123e16a6c9d42060df63c67",
         "source" : "sources/consumer_original/sources/C142/STATEMENT.md",
         "source_bytes" : 10966,
         "source_first_line" : 1,
         "source_last_line" : 28,
         "source_sha256" : "bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 111602,
         "destination_byte_start" : 63124,
         "destination_first_line" : 968,
         "destination_last_line" : 1985,
         "exact" : true,
         "marker" : "C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT",
         "selected_bytes" : 48478,
         "selected_sha256" : "bc89480fd017a6c3d815435183d1df70b32abfc8e8c1f632c4ddefeaf2748b8f",
         "source" : "sources/consumer_original/sources/C142/PROOF.md",
         "source_bytes" : 68513,
         "source_first_line" : 1,
         "source_last_line" : 1018,
         "source_sha256" : "f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 159530,
         "destination_byte_start" : 111702,
         "destination_first_line" : 1989,
         "destination_last_line" : 3031,
         "exact" : true,
         "marker" : "COMPLETE_FORWARD_PROOF",
         "selected_bytes" : 47828,
         "selected_sha256" : "8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe",
         "source" : "sources/forward_original/P.md",
         "source_bytes" : 47828,
         "source_first_line" : 1,
         "source_last_line" : 1043,
         "source_sha256" : "8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 248785,
         "destination_byte_start" : 159606,
         "destination_first_line" : 3035,
         "destination_last_line" : 4969,
         "exact" : true,
         "marker" : "COMPLETE_CONSUMER_PROOF",
         "selected_bytes" : 89179,
         "selected_sha256" : "06f998d104c1c95e845b38fba2af23fa89db3408d73c6f0c221e0df9e0115499",
         "source" : "sources/consumer_original/P.md",
         "source_bytes" : 89179,
         "source_first_line" : 1,
         "source_last_line" : 1935,
         "source_sha256" : "06f998d104c1c95e845b38fba2af23fa89db3408d73c6f0c221e0df9e0115499"
      },
      {
         "destination" : "P.md",
         "destination_byte_end_exclusive" : 260771,
         "destination_byte_start" : 248870,
         "destination_first_line" : 4973,
         "destination_last_line" : 5205,
         "exact" : true,
         "marker" : "FINAL_UNCONDITIONAL_INTEGRATION",
         "selected_bytes" : 11901,
         "selected_sha256" : "a7fa56a3702a98a58b6bda7a2aded0d6ace87a14979c15b0c8720660a312c0cc",
         "source" : "P_INTEGRATION.md",
         "source_bytes" : 11901,
         "source_first_line" : 1,
         "source_last_line" : 233,
         "source_sha256" : "a7fa56a3702a98a58b6bda7a2aded0d6ace87a14979c15b0c8720660a312c0cc"
      }
   ],
   "byte_offsets" : "zero based, end exclusive; source/destination line numbers one based",
   "mathematical_verdict" : "AUTHOR_UNVERIFIED",
   "proof" : {
      "bytes" : 260816,
      "lines" : 5206,
      "sha256" : "2a2b36b889502ccec70d1fbd481aba4c27348eb5a1d859223ce7444cf79e353a"
   },
   "statement" : {
      "bytes" : 35749,
      "lines" : 821,
      "sha256" : "662ab3ec6ea855de3cca05291fbc7740dc4cd36989e88edab8056e53f9ac39f4"
   },
   "status" : "DOCUMENT_IDENTITY_ONLY"
}

===== END COMPLETE DOCUMENT BYTE_BINDINGS.json =====


===== BEGIN COMPLETE DOCUMENT SOURCE_BINDINGS.json =====

{
   "checks" : [
      {
         "bytes" : 884,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/CONTENT_SHA256SUMS",
         "pass" : true,
         "sha256" : "59f63e57ee5806d8342978ad8174ced586c40645af507d286b0e87a7aff587ac"
      },
      {
         "bytes" : 73164,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/GM_EVIDENCE.md",
         "pass" : true,
         "sha256" : "7343fdcf60f2eb889f83ba1fdcc7aacf34ad471dc4fdebc47fcd9d9e4f10ec09"
      },
      {
         "bytes" : 76300,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/GM_PAYLOAD.json",
         "pass" : true,
         "sha256" : "9367b0eccb9e4ae373d3a8699a690be80d083b09ffbfe0e6a72636b1838cce22"
      },
      {
         "bytes" : 76527,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/GM_READBACK.json",
         "pass" : true,
         "sha256" : "ab8d89e003988a57be01d400cfaa9297d4cf7e37f5baea1aa427aa3bf8f5bab1"
      },
      {
         "bytes" : 177,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/GM_READBACK_CHECK.json",
         "pass" : true,
         "sha256" : "f8bfaef188626a8e05a5e59aa0ba55105effc0855200c94d15c85f1f6e99b219"
      },
      {
         "bytes" : 59,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/GM_RECEIPT.json",
         "pass" : true,
         "sha256" : "e5d095c13c98d7b1c13879ae1288adff06963a6b049cd0a0958fdedf62ec0020"
      },
      {
         "bytes" : 47828,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/P.md",
         "pass" : true,
         "sha256" : "8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe"
      },
      {
         "bytes" : 350,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/REPORT_RECEIPT.json",
         "pass" : true,
         "sha256" : "41b7a973bf84868cda86a1c06b03ee94df3b692eb71bc41ff80fe0fba58282f1"
      },
      {
         "bytes" : 3181,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/RESULT.md",
         "pass" : true,
         "sha256" : "6a1257c1c3b6aa0de86a10e5b1f6cbfb37babd4796a925681e1d7d1674861dc3"
      },
      {
         "bytes" : 1891,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/ROUND_STATUS.json",
         "pass" : true,
         "sha256" : "cd7dee47f8dd8226df877888905083ea67859affa653a219aff92525666f132b"
      },
      {
         "bytes" : 7362,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/S.md",
         "pass" : true,
         "sha256" : "40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600"
      },
      {
         "bytes" : 5065,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/SELF_AUDIT.md",
         "pass" : true,
         "sha256" : "e81ce63837affab52491229236fae2fe61d9f9893cc603af9142221b7db7f0fd"
      },
      {
         "bytes" : 2767,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/SOURCE_BINDINGS.json",
         "pass" : true,
         "sha256" : "b219e938246bc8400c5009c1a1d646dc1600ba41dbcf6c68611bc7191e98d2f3"
      },
      {
         "bytes" : 9146,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/SOURCE_SCOPE.md",
         "pass" : true,
         "sha256" : "99b4eb8d310d598cb9b035a0e4577e6eeb9b008e4bcd3835686e17f56f3eae12"
      },
      {
         "bytes" : 2799,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/check_bindings.pl",
         "pass" : true,
         "sha256" : "00762135e6d9bc19fdb747bb7b48b02a4064d48f358fce097b7b05c46532cd1e"
      },
      {
         "bytes" : 2042,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json",
         "pass" : true,
         "sha256" : "f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121"
      },
      {
         "bytes" : 57762,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md",
         "pass" : true,
         "sha256" : "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38"
      },
      {
         "bytes" : 875,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C137/FINAL_PACKET_BINDING.json",
         "pass" : true,
         "sha256" : "f907e717ca4b7a4051d874c2aacc3ca8bc5f087e7e054f62ebd1f1dea84879d1"
      },
      {
         "bytes" : 10617,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C137/STATEMENT_PACKET_002.md",
         "pass" : true,
         "sha256" : "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4"
      },
      {
         "bytes" : 1160,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C142/ACCEPTANCE.json",
         "pass" : true,
         "sha256" : "9b5ce1d12b1c2323698f700b59cc01cc2f6d5edb2d9e67df396f2f0962e7bdf7"
      },
      {
         "bytes" : 3921,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C142/ACTUAL_RESPONSE.json",
         "pass" : true,
         "sha256" : "caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421"
      },
      {
         "bytes" : 68513,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/C142/PROOF.md",
         "pass" : true,
         "sha256" : "f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353"
      },
      {
         "bytes" : 24467,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/PRIMARY_READBACK.txt",
         "pass" : true,
         "sha256" : "1bbb8e376166cfb9c2207341c5e8725358513e90b82fc266f5e645eae4015ba4"
      },
      {
         "bytes" : 56507,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/R2B26_GM.json",
         "pass" : true,
         "sha256" : "d7f85be1177307cd2c9e77d462ba668273ac808630b7694f1653f29f5ee8a082"
      },
      {
         "bytes" : 2310,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/SEARCH_RECORD.json",
         "pass" : true,
         "sha256" : "4c8567e890eec23f372ab40d85cae20e8fcb143acb0674c1b1cb2ace0f1f7324"
      },
      {
         "bytes" : 6284,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/TASK_AT_ROUND.md",
         "pass" : true,
         "sha256" : "3951d4678199ceed35debd6a5c9e30547d32c946d2a36f132b5edee8822c23e5"
      },
      {
         "bytes" : 34098,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/method/PROLATE_FORWARD_P.md",
         "pass" : true,
         "sha256" : "ffe0e1d08b8be179712ae49f8cdd62c3e89a95e4badf07d5cd5b43f5d1716396"
      },
      {
         "bytes" : 4101,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/native/536348d713ad1b11.json",
         "pass" : true,
         "sha256" : "d30050a43b2669df41f7161446e65ba0a7c31ffb912388acd8d97363dbcef189"
      },
      {
         "bytes" : 3946,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/forward_original/sources/native/536348d713ad1b11_VERDICT.json",
         "pass" : true,
         "sha256" : "a060dc6229130f22ec9bca7b08423760b134b80bbf477d83034f685eb03c827f"
      },
      {
         "bytes" : 812,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/BYTE_BINDINGS.json",
         "pass" : true,
         "sha256" : "3077a1ba5d49b0e66f0a541e51b0a2bb7bfafc93c4aa7b9cb76cf39ec745edd9"
      },
      {
         "bytes" : 3345,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/CHANGE_REUSE_MAP.md",
         "pass" : true,
         "sha256" : "ef069d49a57b30522b96403397a7070d4e00abe9b98d165e4290445680599d3b"
      },
      {
         "bytes" : 681,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/EDITORIAL.diff",
         "pass" : true,
         "sha256" : "c5465df892a8db1dc291f619336527438bcb16ebdaa332d243c153d69cb7eb04"
      },
      {
         "bytes" : 616,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/HANDOFF.json",
         "pass" : true,
         "sha256" : "ca59eb3946475c40ede59eed207c53d6f91a3bbaa2a3b36dcbe97e8dec6731ea"
      },
      {
         "bytes" : 313,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/NATIVE_GM_BINDING.json",
         "pass" : true,
         "sha256" : "b7751687b2e4541b75bbc35039d235345cbb9ae3b5c1e33263f10ec63825383b"
      },
      {
         "bytes" : 141318,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/NATIVE_GM_EVIDENCE.md",
         "pass" : true,
         "sha256" : "6720b78a3e293db1b70de52a08a15515a7f700b2387cec351cbeddfc25e29666"
      },
      {
         "bytes" : 148268,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/NATIVE_GM_PAYLOAD.json",
         "pass" : true,
         "sha256" : "117460f52cedbde4fb0df8e99b87ce1c1fd9a34ba1ea6acd433cef7e77d03446"
      },
      {
         "bytes" : 303548,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/NATIVE_GM_READBACK.json",
         "pass" : true,
         "sha256" : "6b599f4326303933ad25a478e2e2dbc55d95d59cef848a33b55223807bc011a2"
      },
      {
         "bytes" : 276,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/NATIVE_GM_RECEIPT.json",
         "pass" : true,
         "sha256" : "5d2f1f749d6f19ef8b7d23453633220513ffd88b41edd0b61d0e91093a190db3"
      },
      {
         "bytes" : 89179,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/P.md",
         "pass" : true,
         "sha256" : "06f998d104c1c95e845b38fba2af23fa89db3408d73c6f0c221e0df9e0115499"
      },
      {
         "bytes" : 545,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/P_HEADER.md",
         "pass" : true,
         "sha256" : "1f5b3329e4e71484e9859f4fb7f41a4e73c90e4cb65cab957b31f317c3ea2297"
      },
      {
         "bytes" : 41750,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/P_INTEGRATION.md",
         "pass" : true,
         "sha256" : "dce09855d247ae8fbec153d681418c8d37bfc711c933047f9f9e8ae5917fb62f"
      },
      {
         "bytes" : 3796,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/RESULT.md",
         "pass" : true,
         "sha256" : "743d80a62af3c25ac44974fd74d3bdcd7ce188e6d8f8c7ec74349deb41578923"
      },
      {
         "bytes" : 5840,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/ROUND_REPORT.md",
         "pass" : true,
         "sha256" : "6237d3df525e9240570993c69d804d7012f9ed9625f26a4a0762f4384dbc00f9"
      },
      {
         "bytes" : 23035,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/S.md",
         "pass" : true,
         "sha256" : "cfc921ae76324b8d9d6f3d2cae7f1e5c4a2b55636a66bff8a85696dbf0482e4f"
      },
      {
         "bytes" : 32927,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/SEARCH_RECORD.json",
         "pass" : true,
         "sha256" : "2b7dd249b15eaa8c2584520a760e95cdc9c0290204a0c6c0be7546effcb2043d"
      },
      {
         "bytes" : 5721,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/SELF_AUDIT.md",
         "pass" : true,
         "sha256" : "b681baec75f6ead948567c95136f992c93daaaadbf0acb53670ddfa6f78a7e61"
      },
      {
         "bytes" : 11530,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/SHA256SUMS",
         "pass" : true,
         "sha256" : "615d35856dd9945616228a2f705848b5b911bdf5526ca2b7f82ba65fbe34a4d2"
      },
      {
         "bytes" : 13592,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/SOURCE_SCOPE.md",
         "pass" : true,
         "sha256" : "6eae9dd491aed783276f64afa2b4a5c195fe4702d60a84151ac7b336380366e9"
      },
      {
         "bytes" : 6890,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/S_CONSUMER.md",
         "pass" : true,
         "sha256" : "f78edde49960e305975cc0007fb1dfe1058024923cf0d0728287496ef1077532"
      },
      {
         "bytes" : 1453,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/S_HEADER.md",
         "pass" : true,
         "sha256" : "6e6698e1b5d2c227818417bed3e261cdf1926275d694f335a7258e7497ec7935"
      },
      {
         "bytes" : 6337,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/TASK_SNAPSHOT.md",
         "pass" : true,
         "sha256" : "bded4e890f3e0b7da4aa4bdee993fd77742733aa6d84dd2f69d88bdbf6891750"
      },
      {
         "bytes" : 58276,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/VERIFICATION_RECALL.json",
         "pass" : true,
         "sha256" : "3d72411b39d659ee64789cb6ac399cb88ef525cb32996f8e4e2d3c457ca622a4"
      },
      {
         "bytes" : 24917,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/O/P.md",
         "pass" : true,
         "sha256" : "4d608799a523f6881841ab73a4f299943510478d14d2ecdac0bd0424f491982f"
      },
      {
         "bytes" : 7371,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/O/S.md",
         "pass" : true,
         "sha256" : "fb5fcb8478e0351dc416e361b20421fe36619468118927467c7e9261f2c3d52c"
      },
      {
         "bytes" : 9139,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/O_original/ORIGINAL_SOURCE_SCOPE.md",
         "pass" : true,
         "sha256" : "f5cf74ec27909325910a832e7da48c917822056e2686f2f5c6b661ed5ea67572"
      },
      {
         "bytes" : 24917,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/O_original/P.md",
         "pass" : true,
         "sha256" : "6acbabe29781b4e28510d6f401918bd692d058b25858c409ca50ac73e5324b3f"
      },
      {
         "bytes" : 7372,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/O_original/S.md",
         "pass" : true,
         "sha256" : "2304dcf3fd723c7a66a56f060d557cd03821e910835e52763c0571b09b77730e"
      },
      {
         "bytes" : 10840,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/Z/ORIGINAL_SOURCE_SCOPE.md",
         "pass" : true,
         "sha256" : "b8909ef695a56b64789e38b8f63b718ec2d7deb78a9bf35bd5e0f4063cd3fe78"
      },
      {
         "bytes" : 21848,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/Z/P.md",
         "pass" : true,
         "sha256" : "c091a4125a169b8203a58836a57be0c5fe4949f3fa27d8fc9dac6db827b423a7"
      },
      {
         "bytes" : 7186,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/modules/Z/S.md",
         "pass" : true,
         "sha256" : "38681d9415ec0043028b30393d7bd05daa5368810cbdd39101f47dc420b97007"
      },
      {
         "bytes" : 30197,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/P.md",
         "pass" : true,
         "sha256" : "0c77852d872c22e5b05504a6dbc0b3c11d158014ac1fe0e68e6aa34899138457"
      },
      {
         "bytes" : 3683,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/REVIEW_RESULT.md",
         "pass" : true,
         "sha256" : "9f6ba5b61dad4de9de39d169e3440c12dbc79594d06fe3a6e5a36a13b992736f"
      },
      {
         "bytes" : 2348,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/REVIEW_reference_check.json",
         "pass" : true,
         "sha256" : "12e31b76646a6db7298443e38efac7556cf160129881bb32de4096c224012513"
      },
      {
         "bytes" : 14615,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/REVIEW_statement_checks.json",
         "pass" : true,
         "sha256" : "c93dd8937653678f373f919eb22d6f89867f71c3b141404172f2ba8e642d5ce7"
      },
      {
         "bytes" : 1417,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/REVIEW_verification.json",
         "pass" : true,
         "sha256" : "184fbf831c06ea96c095be6b62f52fb58f28c2cfa2782310b949587e6b0e9c28"
      },
      {
         "bytes" : 4396,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/S.md",
         "pass" : true,
         "sha256" : "bab5151a406b4bfef47b51522b1f73adb4d6e69584f7e1b95054b9c4e9cdc45b"
      },
      {
         "bytes" : 34849,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/req1.json",
         "pass" : true,
         "sha256" : "81813544681923e2a1093bbd96d9375fbffa2daf4c7bea432938c414c5948e91"
      },
      {
         "bytes" : 11953,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C043phase032/resp1.json",
         "pass" : true,
         "sha256" : "bff4e22d45084b4dff189c0e23f12c3589847f26fe877059a9c8c725fef4ab90"
      },
      {
         "bytes" : 7983,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C048/ORIGINAL_FOUNDATION_AUDIT.md",
         "pass" : true,
         "sha256" : "e765f73b8beaa5bbb92facf48f68fec5a25208b5d9fd3950abff17b993b47cf4"
      },
      {
         "bytes" : 1186,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json",
         "pass" : true,
         "sha256" : "3b4a7a09b0c0957c264e354af20a16bbf4cde68524aa7ded4dbd1efd3f881e1e"
      },
      {
         "bytes" : 29812,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C048/P.md",
         "pass" : true,
         "sha256" : "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd"
      },
      {
         "bytes" : 2647,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json",
         "pass" : true,
         "sha256" : "0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f"
      },
      {
         "bytes" : 37249,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C139/PROOF.md",
         "pass" : true,
         "sha256" : "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a"
      },
      {
         "bytes" : 2043,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C139/STATEMENT.md",
         "pass" : true,
         "sha256" : "1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8"
      },
      {
         "bytes" : 1608,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/BINDING_CHECKS.json",
         "pass" : true,
         "sha256" : "59dbaa9333729bb4b1549328ce3caa69e47c583a6e7d5da248b3f7411f9c8ccf"
      },
      {
         "bytes" : 2402,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/SHA256SUMS",
         "pass" : true,
         "sha256" : "01a67d06f6f8105682edae3b90532aa35eb779751edb382b5dd7634abedb62b4"
      },
      {
         "bytes" : 5839,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/SOURCE_MANIFEST.tsv",
         "pass" : true,
         "sha256" : "ba74d2fa4bcca2b8db7567115e93db0778cbed0f96481e4a07cbab1b84c37836"
      },
      {
         "bytes" : 9573,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md",
         "pass" : true,
         "sha256" : "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4"
      },
      {
         "bytes" : 3427,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md",
         "pass" : true,
         "sha256" : "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f"
      },
      {
         "bytes" : 43322,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/candidate_001/PROOF.md",
         "pass" : true,
         "sha256" : "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0"
      },
      {
         "bytes" : 2443,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/candidate_001/STATEMENT.md",
         "pass" : true,
         "sha256" : "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7"
      },
      {
         "bytes" : 1920,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/ACCEPTANCE.json",
         "pass" : true,
         "sha256" : "a909f5c8916e1668cf025064e931269a1322f4086118241d7480b8080e042e3b"
      },
      {
         "bytes" : 1511,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/FINAL_SCOPE_DELTA.md",
         "pass" : true,
         "sha256" : "6b5b0fdfd2813224e80a944a54149efd1cf0b8260003defc20d03a12db3fa8d5"
      },
      {
         "bytes" : 877,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/VERIFIED_BLUEPRINT_BINDING.json",
         "pass" : true,
         "sha256" : "4fb0656f0bb2e058dac9da5405cc3ad3cbcf5ceb016e8dbd97055e6b11602815"
      },
      {
         "bytes" : 2242,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json",
         "pass" : true,
         "sha256" : "99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06"
      },
      {
         "bytes" : 10005,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/DEPENDENCY_PROVISION.json",
         "pass" : true,
         "sha256" : "a54720259623db43c9010be3537c81c727946f26439b465f42f4806e76ea2fdb"
      },
      {
         "bytes" : 1159,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json",
         "pass" : true,
         "sha256" : "ca1f5fecd3810ca46ae6ebef1bbece3915ea35da4199311df0a19a9d39507d1a"
      },
      {
         "bytes" : 1199,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/NATIVE_REQUEST_BINDING.json",
         "pass" : true,
         "sha256" : "b04c9cb690c34a03a5a554972afa1b30af5b54adc2ebe4ed49b14a2502fe6d51"
      },
      {
         "bytes" : 467,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json",
         "pass" : true,
         "sha256" : "8635a170c7f41deea7e6f44d3ed724775af86ae92bb0347e76ffb21311bc8076"
      },
      {
         "bytes" : 2284,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/NATIVE_VERIFICATION.json",
         "pass" : true,
         "sha256" : "b986fb8e11d22abd1a40329ea7ece1875c6c3145176a2256107afbc10e8bad5b"
      },
      {
         "bytes" : 68605,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/REQUEST.json",
         "pass" : true,
         "sha256" : "37014792389d9efb06ff237f5e9ee3ed588249e4ecb3a189dc98e941be57e9cd"
      },
      {
         "bytes" : 1255,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json",
         "pass" : true,
         "sha256" : "064760f28160c969ce32f006bc91a986ffb9035a61280af4fd023aba3ef9e4b3"
      },
      {
         "bytes" : 443,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C140/final_001/review_001/RESPONSE_BINDING.json",
         "pass" : true,
         "sha256" : "1958824f39fd20cfbf3ea584b4b5400b6e17ac6120dbe1822858b5572a377853"
      },
      {
         "bytes" : 1160,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/ACCEPTANCE.json",
         "pass" : true,
         "sha256" : "9b5ce1d12b1c2323698f700b59cc01cc2f6d5edb2d9e67df396f2f0962e7bdf7"
      },
      {
         "bytes" : 3921,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json",
         "pass" : true,
         "sha256" : "caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421"
      },
      {
         "bytes" : 10390,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/DEPENDENCIES.md",
         "pass" : true,
         "sha256" : "977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f"
      },
      {
         "bytes" : 3163,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md",
         "pass" : true,
         "sha256" : "b9eab60aa8c582477eb6dffcf7afffd1380808c52a2adb02e57cc31cd2411d87"
      },
      {
         "bytes" : 68513,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/PROOF.md",
         "pass" : true,
         "sha256" : "f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353"
      },
      {
         "bytes" : 10966,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/STATEMENT.md",
         "pass" : true,
         "sha256" : "bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5"
      },
      {
         "bytes" : 19794,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md",
         "pass" : true,
         "sha256" : "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7"
      },
      {
         "bytes" : 8481,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/native/536348_READBACK.json",
         "pass" : true,
         "sha256" : "e511da861c447a9b22b598e706690a19800e66e2d96329fc043a3ece12797197"
      },
      {
         "bytes" : 253080,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/native/f0504_READBACK.json",
         "pass" : true,
         "sha256" : "92f0531681d521450a1ce7d5ee20ff94748a2bd9329122a9d13f5a581e139ee5"
      },
      {
         "bytes" : 2420,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/reviews/N_POSITIVE_CAPACITY_FIXED_HEIGHT_ARCHITECTURE.md",
         "pass" : true,
         "sha256" : "cf12bc04891c0fd7c8a0b2ed9aba04a8f316ca833d0e8eceab277ed0638291ec"
      },
      {
         "bytes" : 24830,
         "name" : "full original copy results/launch-20261021/N_OBLATE_FULL_FIBER/sources/consumer_original/sources/reviews/N_ZERO_VOLUME_AND_OBLATE_JUMP_WHOLE_REVIEW.md",
         "pass" : true,
         "sha256" : "90632e503fad20db4442cecdc0282c0d54a37f94517658d376e066cb504af822"
      },
      {
         "name" : "forward native full claim",
         "pass" : true
      },
      {
         "name" : "forward native full evidence",
         "pass" : true
      },
      {
         "name" : "forward native full kind",
         "pass" : true
      },
      {
         "name" : "forward remains author unverified",
         "pass" : true
      },
      {
         "name" : "forward whole S.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "forward whole P.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "forward whole RESULT.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "forward whole SOURCE_SCOPE.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "forward whole SELF_AUDIT.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "consumer native full claim",
         "pass" : true
      },
      {
         "name" : "consumer native full evidence",
         "pass" : true
      },
      {
         "name" : "consumer native full kind",
         "pass" : true
      },
      {
         "name" : "consumer remains author unverified",
         "pass" : true
      },
      {
         "name" : "consumer whole S.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "consumer whole P.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "consumer whole RESULT.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "consumer whole SOURCE_SCOPE.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "consumer whole SELF_AUDIT.md inside native evidence",
         "pass" : true
      },
      {
         "name" : "assembled block COMPLETE_FORWARD_STATEMENT",
         "pass" : true
      },
      {
         "name" : "assembled block COMPLETE_CONSUMER_STATEMENT",
         "pass" : true
      },
      {
         "name" : "assembled block FINAL_UNCONDITIONAL_THEOREM",
         "pass" : true
      },
      {
         "name" : "assembled block NATIVE_F0504_EXACT_STATEMENT",
         "pass" : true
      },
      {
         "name" : "assembled block C048_COMPLETE_APPENDIX_F",
         "pass" : true
      },
      {
         "name" : "assembled block C137_COMPLETE_SOURCE_STATEMENT",
         "pass" : true
      },
      {
         "name" : "assembled block C137_COMPLETE_LEMMA2",
         "pass" : true
      },
      {
         "name" : "assembled block C137_ORIGINAL_TOTAL_FIELD_LOAD",
         "pass" : true
      },
      {
         "name" : "assembled block C139_COMPLETE_LOCAL_CURVE_CONSTRUCTION",
         "pass" : true
      },
      {
         "name" : "assembled block C140_COMPLETE_COMPACT_CUT_LAWS",
         "pass" : true
      },
      {
         "name" : "assembled block C142_EXACT_REFERENCE_STATEMENT",
         "pass" : true
      },
      {
         "name" : "assembled block C142_COMPLETE_SECTIONS1_THROUGH_OBLATE_ENDPOINT",
         "pass" : true
      },
      {
         "name" : "assembled block COMPLETE_FORWARD_PROOF",
         "pass" : true
      },
      {
         "name" : "assembled block COMPLETE_CONSUMER_PROOF",
         "pass" : true
      },
      {
         "name" : "assembled block FINAL_UNCONDITIONAL_INTEGRATION",
         "pass" : true
      },
      {
         "name" : "complete internal Z STATEMENT",
         "pass" : true
      },
      {
         "name" : "complete internal Z PROOF",
         "pass" : true
      },
      {
         "name" : "complete internal O STATEMENT",
         "pass" : true
      },
      {
         "name" : "complete internal O PROOF",
         "pass" : true
      },
      {
         "bytes" : 68513,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/PROOF.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/candidate_001/files/math/PROOF.md",
         "sha256" : "f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353"
      },
      {
         "bytes" : 10966,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/STATEMENT.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/candidate_001/files/math/STATEMENT.md",
         "sha256" : "bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5"
      },
      {
         "bytes" : 3163,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/DOMAIN_AND_VISIBLE_WALL.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/candidate_001/files/math/DOMAIN_AND_VISIBLE_WALL.md",
         "sha256" : "b9eab60aa8c582477eb6dffcf7afffd1380808c52a2adb02e57cc31cd2411d87"
      },
      {
         "bytes" : 10390,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/DEPENDENCIES.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/candidate_001/files/math/DEPENDENCIES.md",
         "sha256" : "977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f"
      },
      {
         "bytes" : 3921,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json",
         "sha256" : "caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421"
      },
      {
         "bytes" : 1160,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/ACCEPTANCE.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/accepted_main_001/files/math/ACCEPTANCE.json",
         "sha256" : "9b5ce1d12b1c2323698f700b59cc01cc2f6d5edb2d9e67df396f2f0962e7bdf7"
      },
      {
         "bytes" : 19794,
         "commit" : "f4788f132341cad3e94de5e98ab789add29b72bb",
         "name" : "exact historical blob sources/consumer_original/sources/C142/TRANSFERABLE_CRITERION.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md",
         "sha256" : "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7"
      },
      {
         "bytes" : 57762,
         "commit" : "99e34bc1c748dda09f0130ed9220dc87be4813da",
         "name" : "exact historical blob sources/forward_original/sources/C137/C137_PROOF_PACKET_002.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/PROOF_PACKET_002.md",
         "sha256" : "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38"
      },
      {
         "bytes" : 10617,
         "commit" : "99e34bc1c748dda09f0130ed9220dc87be4813da",
         "name" : "exact historical blob sources/forward_original/sources/C137/STATEMENT_PACKET_002.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/STATEMENT_PACKET_002.md",
         "sha256" : "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4"
      },
      {
         "bytes" : 2042,
         "commit" : "99e34bc1c748dda09f0130ed9220dc87be4813da",
         "name" : "exact historical blob sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/review_002/ACTUAL_RESPONSE.json",
         "sha256" : "f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121"
      },
      {
         "bytes" : 29812,
         "commit" : "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848",
         "name" : "exact historical blob sources/consumer_original/sources/C048/P.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md",
         "sha256" : "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd"
      },
      {
         "bytes" : 1186,
         "commit" : "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848",
         "name" : "exact historical blob sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/service_1/results/20260917T190308Z_c30c32f81f82/verification.json",
         "sha256" : "3b4a7a09b0c0957c264e354af20a16bbf4cde68524aa7ded4dbd1efd3f881e1e"
      },
      {
         "bytes" : 37249,
         "commit" : "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848",
         "name" : "exact historical blob sources/consumer_original/sources/C139/PROOF.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/PROOF.md",
         "sha256" : "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a"
      },
      {
         "bytes" : 2443,
         "commit" : "c7189317c2cfe897a3077d80c41489dd2d02114f",
         "name" : "exact historical blob sources/consumer_original/sources/C140/candidate_001/STATEMENT.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/STATEMENT.md",
         "sha256" : "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7"
      },
      {
         "bytes" : 43322,
         "commit" : "c7189317c2cfe897a3077d80c41489dd2d02114f",
         "name" : "exact historical blob sources/consumer_original/sources/C140/candidate_001/PROOF.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md",
         "sha256" : "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0"
      },
      {
         "bytes" : 9573,
         "commit" : "c7189317c2cfe897a3077d80c41489dd2d02114f",
         "name" : "exact historical blob sources/consumer_original/sources/C140/candidate_001/DEPENDENCIES.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/DEPENDENCIES.md",
         "sha256" : "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4"
      },
      {
         "bytes" : 3427,
         "commit" : "c7189317c2cfe897a3077d80c41489dd2d02114f",
         "name" : "exact historical blob sources/consumer_original/sources/C140/candidate_001/DOMAIN_AND_ENDS.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/DOMAIN_AND_ENDS.md",
         "sha256" : "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f"
      },
      {
         "bytes" : 1920,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/ACCEPTANCE.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/ACCEPTANCE.json",
         "sha256" : "a909f5c8916e1668cf025064e931269a1322f4086118241d7480b8080e042e3b"
      },
      {
         "bytes" : 877,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/VERIFIED_BLUEPRINT_BINDING.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/VERIFIED_BLUEPRINT_BINDING.json",
         "sha256" : "4fb0656f0bb2e058dac9da5405cc3ad3cbcf5ceb016e8dbd97055e6b11602815"
      },
      {
         "bytes" : 1511,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/FINAL_SCOPE_DELTA.md",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/FINAL_SCOPE_DELTA.md",
         "sha256" : "6b5b0fdfd2813224e80a944a54149efd1cf0b8260003defc20d03a12db3fa8d5"
      },
      {
         "bytes" : 68605,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/REQUEST.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/REQUEST.json",
         "sha256" : "37014792389d9efb06ff237f5e9ee3ed588249e4ecb3a189dc98e941be57e9cd"
      },
      {
         "bytes" : 2242,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/ACTUAL_RESPONSE.json",
         "sha256" : "99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06"
      },
      {
         "bytes" : 2284,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/NATIVE_VERIFICATION.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/NATIVE_VERIFICATION.json",
         "sha256" : "b986fb8e11d22abd1a40329ea7ece1875c6c3145176a2256107afbc10e8bad5b"
      },
      {
         "bytes" : 1255,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/REQUEST_BINDING.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/REQUEST_BINDING.json",
         "sha256" : "064760f28160c969ce32f006bc91a986ffb9035a61280af4fd023aba3ef9e4b3"
      },
      {
         "bytes" : 443,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/RESPONSE_BINDING.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/RESPONSE_BINDING.json",
         "sha256" : "1958824f39fd20cfbf3ea584b4b5400b6e17ac6120dbe1822858b5572a377853"
      },
      {
         "bytes" : 1199,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/NATIVE_REQUEST_BINDING.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/NATIVE_REQUEST_BINDING.json",
         "sha256" : "b04c9cb690c34a03a5a554972afa1b30af5b54adc2ebe4ed49b14a2502fe6d51"
      },
      {
         "bytes" : 467,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/NATIVE_RETURN_BINDING.json",
         "sha256" : "8635a170c7f41deea7e6f44d3ed724775af86ae92bb0347e76ffb21311bc8076"
      },
      {
         "bytes" : 1159,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/FINAL_PACKET_BINDING.json",
         "sha256" : "ca1f5fecd3810ca46ae6ebef1bbece3915ea35da4199311df0a19a9d39507d1a"
      },
      {
         "bytes" : 10005,
         "commit" : "fd8d23eb97c6070b1a60b23fe233238d9f388389",
         "name" : "exact historical blob sources/consumer_original/sources/C140/final_001/review_001/DEPENDENCY_PROVISION.json",
         "pass" : true,
         "path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/final_001/files/math/review_001/DEPENDENCY_PROVISION.json",
         "sha256" : "a54720259623db43c9010be3537c81c727946f26439b465f42f4806e76ea2fdb"
      },
      {
         "name" : "historical correct/zero errors/zero gaps sources/consumer_original/sources/C142/ACTUAL_RESPONSE.json",
         "pass" : true
      },
      {
         "name" : "historical correct/zero errors/zero gaps sources/forward_original/sources/C137/C137_ACTUAL_RESPONSE.json",
         "pass" : true
      },
      {
         "name" : "historical correct/zero errors/zero gaps sources/consumer_original/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json",
         "pass" : true
      },
      {
         "name" : "historical correct/zero errors/zero gaps sources/consumer_original/sources/C139/ACTUAL_RESPONSE.json",
         "pass" : true
      },
      {
         "name" : "historical correct/zero errors/zero gaps sources/consumer_original/sources/C048/ORIGINAL_VERIFICATION.json",
         "pass" : true
      },
      {
         "name" : "current TASK identical",
         "pass" : true
      },
      {
         "name" : "exact public advice N_ZERO_VOLUME_AND_OBLATE_JUMP_WHOLE_REVIEW.md",
         "pass" : true,
         "sha256" : "90632e503fad20db4442cecdc0282c0d54a37f94517658d376e066cb504af822"
      },
      {
         "name" : "exact public advice N_OBLATE_FORWARD_WHOLE_INDEPENDENT_REVIEW.md",
         "pass" : true,
         "sha256" : "1ad11d21dc5f9c7271e3cd66a639f46fcef37697473e814acf402f89c053ae54"
      },
      {
         "name" : "exact public advice N_OBLATE_CONSUMER_WHOLE_INDEPENDENT_REVIEW.md",
         "pass" : true,
         "sha256" : "0a1ce8716788efd90176a0920c1bde4989c510b1a03782388c0e1ac6bde5e80a"
      },
      {
         "name" : "exact public advice N_POSITIVE_CAPACITY_FIXED_HEIGHT_ARCHITECTURE.md",
         "pass" : true,
         "sha256" : "cf12bc04891c0fd7c8a0b2ed9aba04a8f316ca833d0e8eceab277ed0638291ec"
      },
      {
         "name" : "native f0504 complete statement preserved",
         "pass" : true
      }
   ],
   "execution_backend" : "PHAROS",
   "failed" : 0,
   "status" : "DOCUMENT_IDENTITY_ONLY_NOT_MATHEMATICAL_VERIFICATION"
}

===== END COMPLETE DOCUMENT SOURCE_BINDINGS.json =====


===== BEGIN COMPLETE DOCUMENT REVIEW_BINDINGS.json =====

{
   "cards" : [
      {
         "bytes" : 24830,
         "path" : "sources/reviews/N_ZERO_VOLUME_AND_OBLATE_JUMP_WHOLE_REVIEW.md",
         "sha256" : "90632e503fad20db4442cecdc0282c0d54a37f94517658d376e066cb504af822",
         "status" : "ADVICE_ONLY"
      },
      {
         "bytes" : 22575,
         "path" : "sources/reviews/N_OBLATE_FORWARD_WHOLE_INDEPENDENT_REVIEW.md",
         "sha256" : "1ad11d21dc5f9c7271e3cd66a639f46fcef37697473e814acf402f89c053ae54",
         "status" : "ADVICE_ONLY"
      },
      {
         "bytes" : 24648,
         "path" : "sources/reviews/N_OBLATE_CONSUMER_WHOLE_INDEPENDENT_REVIEW.md",
         "sha256" : "0a1ce8716788efd90176a0920c1bde4989c510b1a03782388c0e1ac6bde5e80a",
         "status" : "ADVICE_ONLY"
      },
      {
         "bytes" : 2420,
         "path" : "sources/reviews/N_POSITIVE_CAPACITY_FIXED_HEIGHT_ARCHITECTURE.md",
         "sha256" : "cf12bc04891c0fd7c8a0b2ed9aba04a8f316ca833d0e8eceab277ed0638291ec",
         "status" : "ADVICE_ONLY"
      }
   ],
   "exact_update" : "sources/reviews/versions/CONSUMER_REVIEW_UPDATE.diff",
   "execution_backend" : "PHAROS",
   "final_mathematical_reading" : {
      "disposition" : "No carrying gap found; no mathematical repair requested; advice only.",
      "embedded_blocks" : 15,
      "integration_lines" : 233,
      "proof_lines" : 5206,
      "proof_sha256" : "2a2b36b889502ccec70d1fbd481aba4c27348eb5a1d859223ce7444cf79e353a",
      "scope" : "The completed consumer review appendix covers the entire final mathematical object, all embedded blocks and the final integration; later author result/source/audit documents, native publication/readback and the round report are outside that completed reading.",
      "statement_lines" : 821,
      "statement_sha256" : "662ab3ec6ea855de3cca05291fbc7740dc4cd36989e88edab8056e53f9ac39f4"
   },
   "previous_consumer_review" : "sources/reviews/versions/N_OBLATE_CONSUMER_BEFORE_FINAL_APPENDIX.md",
   "status" : "ADVICE_ONLY_NOT_NATIVE_VERIFICATION"
}

===== END COMPLETE DOCUMENT REVIEW_BINDINGS.json =====
