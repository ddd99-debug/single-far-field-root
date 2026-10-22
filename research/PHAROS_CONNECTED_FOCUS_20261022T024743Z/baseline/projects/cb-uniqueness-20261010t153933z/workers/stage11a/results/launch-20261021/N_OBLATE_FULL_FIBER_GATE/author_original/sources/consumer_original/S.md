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
