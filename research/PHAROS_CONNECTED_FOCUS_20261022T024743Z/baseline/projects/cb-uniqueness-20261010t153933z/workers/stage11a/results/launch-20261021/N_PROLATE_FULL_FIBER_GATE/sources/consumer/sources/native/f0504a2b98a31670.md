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
\]
This is a closed subspace. For this smooth volume obstacle it is
exactly the space of zero extensions of exterior \(H^1\) functions
with zero trace on the complete inner wall. To check the correspondence,
the two traces of a whole-ball \(H^1\) function agree across a smooth
wall, so a material-side zero value gives the exterior zero trace.
Conversely a zero exterior trace allows zero extension across the
wall in local smooth charts, with the weak gradient extended by zero.
The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
\(H^1_0(B_L\setminus\overline{A_0})\).

Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
Dirichlet-to-Neumann map for the exterior of the ball, with normal
pointing out of the ball. The fixed form and original load are
\[
 \begin{split}
 a_{\rm id}(v,w)
 &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
                              -k^2v\overline w\right)
          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
 f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
 \end{split}                                               \tag{30}
\]
The boundary pairing is linear in its first argument and antilinear
in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).

We recall the complete fixed-sphere facts used to prove invertibility,
also supplied in 788781237016f43a, proof Section 1.2, independently of
its capacity argument. In all spherical harmonic degrees
\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]
Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)
shows that no denominator vanishes and
\(\operatorname{Im}t_\ell=1/(kL^2|h_\ell^{(1)}(kL)|^2)>0\).
The fixed-argument large-degree expansion is
\(t_\ell=-(\ell+1)/L+O((\ell+1)^{-1})\).
It implies boundedness on the stated trace spaces. With \(T_{0,L}\)
having multipliers \(-(\ell+1)/L\), it also implies compactness of
\(T_{k,L}-T_{0,L}:H^{1/2}\to H^{-1/2}\), by truncating its diagonal
in the weighted harmonic norms. Every low mode is retained.

The form
\[
 b(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w+v\overline w)
                    -\langle T_{0,L}\gamma v,\gamma w\rangle
\]
is bounded and coercive on \(H\), hence on \(V_0\), because the
boundary term has nonnegative real quadratic form. The difference
\(a_{\rm id}-b\) is compact: its volume term uses the compact
embedding into \(L^2(B_L)\), and its boundary term uses the compact
operator just described. Thus the operator
\(\mathcal A_{\rm id}:V_0\to V_0'\) of \(a_{\rm id}\) is Fredholm of
index zero.

If \(a_{\rm id}(v,w)=0\) for every \(w\in V_0\), taking \(w=v\) and
imaginary parts shows \(\operatorname{Im}\langle
T_{k,L}\gamma v,\gamma v\rangle=0\). The convergent harmonic sum has
strictly positive coefficients in each degree, so \(\gamma v=0\).
Its exact outgoing exterior extension is zero. The variational
identity gives the matching conormal on \(S_L\); extending by that
outgoing solution gives a weak homogeneous Helmholtz solution on
all connected \(G_0\). Unique continuation from the exterior of
the ball makes it zero on \(G_0\). Membership in \(V_0\) makes it
zero in \(A_0\), too. Hence the kernel is zero, and
\[
 \mathcal A_{\rm id}\text{ is invertible},\qquad
 M_0:=\|\mathcal A_{\rm id}^{-1}\|_{V_0'\to V_0}<\infty.    \tag{31}
\]
No interior or shell nonresonance enters this exterior argument.
There is no asserted positive lower bound uniform in \(\ell\) for
the imaginary DtN coefficients.

Green's identity for the actual reference field gives
\[
 a_{\rm id}(u_0,w)=f_p(w)\quad(w\in V_0).                  \tag{32}
\]
The same identity holds on the corresponding inner-zero space for
each admissible obstacle in \(B_R\). Its outer boundary relation is
\(\partial_r U-T_{k,L}\gamma U=\partial_r p-T_{k,L}\gamma p\).
It is \(U-p\) that extends outgoing. This exact relation identifies
the variational field with the actual total field for the unchanged
coefficient-one incident wave.

### F.2 Pullback and uniform coefficient perturbation

Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
\[
 J(x)=D\Phi(x),\qquad j(x)=\det J(x),\qquad
 A(x)=j(x)J(x)^{-1}J(x)^{-T}.                             \tag{33}
\]
The derivative closeness makes \(j>0\). Invertibility and identity
outside \(B_S\) imply \(\Phi(B_L)=B_L\): an interior point could not
map outside the ball, where its image is already its own preimage.
The map is the identity on an entire neighborhood of \(S_L\).

For small enough \(t\), the displacement bound and the positive
distance from \(\overline{A_0}\) to \(\mathbb R^3\setminus B_R\)
give \(\overline{\Phi(A_0)}\subset B_R\). The image \(D=\Phi(A_0)\)
is admissible. Smooth one-sided embedded walls and connected full
exteriors are preserved by a global diffeomorphism.

Set \(v_\Phi=u_D\circ\Phi\) on \(B_L\). This composition includes
the material zero extension, so \(v_\Phi\in V_0\).
Changing variables \(y=\Phi(x)\) in the full physical variational
identity gives
\[
 a_\Phi(v_\Phi,w)=f_p(w)\quad(w\in V_0),                   \tag{34}
\]
where
\[
 a_\Phi(v,w)
 =\int_{B_L}\bigl(A\nabla v\cdot\nabla\overline w
                         -k^2jv\overline w\bigr)
       -\langle T_{k,L}\gamma v,\gamma w\rangle.           \tag{35}
\]
Indeed \(\nabla_y u_D(\Phi x)=J^{-T}\nabla_x v_\Phi\).
The transformed test is \(w\circ\Psi\); on the outer collar it equals
\(w\). Thus neither the complete outer DtN operator, the surface
measure, nor \(f_p\) changes. There is no replacement by a load for
a freely chosen or rescaled incident field.

The finite-dimensional matrix inverse and determinant on
\(\|J-I\|_{\rm op}<1/2\) satisfy
\[
 \|A-I\|_\infty+\|j-1\|_\infty\le C t.
\]
For example, \(\|J^{-1}\|\le(1-t)^{-1}\) and
\(\|J^{-1}-I\|\le t/(1-t)\); the determinant polynomial and the
product in (33) give the displayed bound. Therefore
\[
 \|\mathcal A_\Phi-\mathcal A_{\rm id}\|_{V_0\to V_0'}
                  \le C_a t,                            \tag{36}
\]
with \(C_a\) fixed by \(k\) and the chosen norms. Only first
derivatives of \(\Phi\) occur. No coefficient is differentiated.

For \(M_0C_at<1\), the Neumann inverse on this one fixed space gives
\[
 \|\mathcal A_\Phi^{-1}\|
       \le \frac{M_0}{1-M_0C_at}.
\]
Subtracting (32) from (34) gives the exact equation
\(\mathcal A_\Phi(v_\Phi-u_0)
       =(\mathcal A_{\rm id}-\mathcal A_\Phi)u_0\), hence
\[
 \|v_\Phi-u_0\|_{H^1(B_L)}
 \le \frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}.        \tag{37}
\]
The right side is fixed-reference data times a prescribed map norm.
It is independent of any matching hypothesis or competitor.
This proves response continuity on the fixed reference domain, with
the actual physical outer condition retained.


### F.3 Return to the physical coordinates, including the zero extension

Estimate (37) is not yet the Eulerian norm required in (F0).
We provide that step explicitly. The inverse map obeys
\[
 \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
 \|D\Psi-I\|_\infty\le t/(1-t).                            \tag{38}
\]
For the first inequality write \(x=\Phi(y)\), so
\(\Psi(x)-x=y-\Phi(y)\); the second follows from the inverse
matrix bound at \(y=\Psi(x)\).

Composition by \(\Psi\) is uniformly bounded on \(H^1(B_L)\) for
\(t<1/2\). In fact, change of variables and the Sobolev chain rule give
\[
 \begin{split}
 \|f\circ\Psi\|_2^2
    &=\int_{B_L}|f(y)|^2j(y)\,dy
       \le(1+t)^3\|f\|_2^2,\\
 \|\nabla(f\circ\Psi)\|_2^2
    &\le (1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
 \end{split}
\]
Thus one fixed \(C_{\rm comp}\) bounds the composition norms for all
these maps. The chain rule follows first for smooth functions and
then by approximation and these same estimates.

For each fixed \(f\in H^1(B_L)\), the compositions also converge
strongly to \(f\), uniformly over maps with \(t(\Phi)\to0\).
Here is the needed uniform argument. Take any smooth \(g\) on a
neighborhood of \(\overline{B_L}\). Such functions are dense in
\(H^1(B_L)\). For this fixed \(g\), the mean value theorem applied
to \(g\) and \(\nabla g\), followed by (38) and the chain rule, gives
\[
 \|g\circ\Psi-g\|_{H^1(B_L)}\le C_g t.
\]
The constant uses only this fixed smooth approximant and the ball;
it puts no bound on a second derivative of the map. Consequently
\[
 \|f\circ\Psi-f\|_{H^1(B_L)}
 \le(C_{\rm comp}+1)\|f-g\|_{H^1(B_L)}+C_g t.              \tag{39}
\]
First choose \(g\) so that the first term is small, then choose \(t\)
so that the second is small. This is fixed-vector strong continuity,
not convergence in operator norm of composition to the identity.

Apply (39) to the fixed zero-extended reference \(f=u_0\). Since
\(u_D=v_\Phi\circ\Psi\) on the entire ball, including \(D\),
\[
 \begin{split}
 \|u_D-u_0\|_{H^1(B_L)}
 &\le C_{\rm comp}\|v_\Phi-u_0\|_{H^1(B_L)}
                    +\|u_0\circ\Psi-u_0\|_{H^1(B_L)}\\
 &\le
 C_{\rm comp}\frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}
 +(C_{\rm comp}+1)\|u_0-g\|_{H^1(B_L)}+C_g t.             \tag{40}
 \end{split}
\]
All quantities on the last line are fixed-reference objects or
prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
a positive \(t\)-threshold making this bound less than \(\eta_H\).
This proves exactly the field assertion in (F0), uniformly over all
smooth maps satisfying that C1 threshold. Smoothness of the zero
extension across the reference wall was never assumed. The proof
does not claim an Eulerian Lipschitz rate from (37).

### F.4 The material measure and the final thresholds

Let \(D=\Phi(A_0)\). If \(x\in D\setminus A_0\), write
\(x=\Phi(y)\) with \(y\in A_0\); then \(|x-y|\le t\) and the segment
from \(y\) to \(x\) meets \(\partial A_0\). If \(x\in A_0\setminus D\),
then \(y=\Psi(x)\notin A_0\), \(|x-y|\le t\), and the same segment
argument applies. Thus
\[
 D\triangle A_0
 \subset\{x:\operatorname{dist}(x,\partial A_0)\le t\}.    \tag{41}
\]
The fixed compact smooth wall has a tubular neighborhood. In its
normal coordinates the volume Jacobian is bounded on a sufficiently
small fixed tube; integrating over the wall and a normal interval of
length \(2t\) gives constants \(t_0,C_{A_0}>0\) with
\[
 |D\triangle A_0|\le C_{A_0}t\quad(0<t<t_0).              \tag{42}
\]
Only the fixed reference's tubular neighborhood is used.

Given \(\eta_H,\eta_V>0\), choose one \(\delta>0\) smaller than:
the fixed displacement margin ensuring \(\overline D\subset B_R\);
\(1/2\); \(t_0\); a Neumann margin such as
\(1/(2M_0C_a)\); the threshold supplied by (40) for \(\eta_H\);
and \(\eta_V/C_{A_0}\). Increasing \(C_a\) if necessary makes it
positive. Every map with \(t(\Phi)<\delta\) then satisfies (F0).
This proves the whole geometric continuity assertion, with no
small-capacity step.

### F.5 Audit of the assumptions and the universal forward quantifier

Every step F.1–F.4 has used only the hypotheses of part 0.
The space \(V_0\), its inner zero trace, and zero extension require
only the fixed smooth wall. The DtN calculation uses only \(k,L\)
and retains every spherical harmonic degree and order. The
homogeneous fixed inverse uses the connected *own exterior*
\(G_0\) and unique continuation of a homogeneous test solution;
it makes no assertion about components or zeros of \(U_0\).
The nonhomogeneous load is the same physical \(f_p\), independently
of any matching relation. Coefficient perturbation uses only
\(D\Phi-I\); composition uses only the first derivatives of the map
and a fixed smooth approximant of the single \(H^1\) function \(u_0\).
The volume bound uses the fixed reference wall's tube and displacement.
None of these steps calls (W), the complex zero set, or Part R.

For the prescribed \(\eta_H,\eta_V\), the finite choices in F.4 give
a positive \(\delta\) before \(\Phi\) is chosen. Estimate (40) is
uniform for all smooth maps with that \(C^1\) size: choose its
approximant \(g\) once from the fixed \(u_0,\eta_H\), then choose
the single map threshold. This is why no bound on \(D^2\Phi\)
and no operator-norm continuity of composition is needed.
Admissibility and inclusion in \(B_R\) were proved in F.2.
A global diffeomorphism also preserves path connectedness of the
material and connectedness of the full wall and full exterior.
Therefore legal CB references give legal CB images, with their
ambient diffeomorphism type preserved. This proves all of part 0.

## Part R. Independent weak-reference response consumer

Now add (W), fix \(L>R\), and consider the actual same-\(p\)
responses and material-volume inputs of (R1). Part F is not used
to prove this implication; it later provides a sufficient geometric
way to meet its inputs. All of the following response argument is
internal, adapted from n19 §§1–5. The mass/mask/full-gradient and
complete-component mechanisms belong to C043 phase032, with the
outgoing confinement also in phase031 and their positive-volume,
arbitrary-CB adaptation in accepted 788781. The accepted capacity
conclusion is never applied after a change of premise.

### R.1. Propagation from the prescribed ball and confinement

Choose once and for all radii
\[
 R<r_-<\rho<r_+<L.
\]
All constants in this section depend only on these fixed radii and on
\(k\), unless reference data are explicitly added. If \(C\) is an
admissible obstacle with \(\overline C\subset B_R\), the actual
\(s_C=u_C-p\) solves Helmholtz on the fixed annulus
\(B_L\setminus\overline{B_R}\) and is outgoing outside it.
Interior elliptic estimates on nested fixed annuli, followed by the
three-dimensional Sobolev embedding for an integer order at least
three, give
\[
 \|s_C\|_{C^0(S_\rho)}+\|\nabla s_C\|_{C^0(S_\rho)}
 \le C\|s_C\|_{H^1(B_L\setminus\overline{B_R})},
 \qquad S_\rho=\partial B_\rho.                            \tag{5}
\]
For completeness, localizing with finitely many fixed cutoffs in the
annulus gives the interior estimates
\(\|z\|_{H^{m+2}(A')}\le C_m\|z\|_{H^m(A)}\) for Helmholtz
solutions and fixed \(A'\Subset A\). Iteration starting from \(H^1\)
and restriction of the function and its full ambient gradient to
\(S_\rho\) gives (5), including the normal derivative.
No chart of \(\partial C\)
occurs in this estimate.

With \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\) and \(\nu_y\) pointing out
of \(B_\rho\), the complete outgoing representation is
\[
 s_C(x)=\int_{S_\rho}
 \bigl[s_C(y)\partial_{\nu_y}\Phi_k(x-y)
             -\Phi_k(x-y)\partial_{\nu_y}s_C(y)\bigr]\,dS_y,
 \qquad |x|>\rho.                                         \tag{6}
\]
This is the exterior Green identity with the outgoing condition at
infinity; its sign uses the normal out of the ball, opposite to the
inner normal of the exterior integration region.

If \(\|u_C-u_0\|_{H^1(B_L)}<1\), (5) bounds both Cauchy data in (6)
by a number depending only on \(A_0,k,d,R,L\). For \(|x|\ge2\rho\),
both kernels in (6) are bounded by a constant times \(|x|^{-1}\).
Consequently there is one \(C_{\rm tail}<\infty\), chosen for this
whole response neighborhood before \(C\) or any competitor, such that
\[
 |s_C(x)|\le C_{\rm tail}/|x|\quad(|x|\ge2\rho).
\]
Fix
\[
 M>\max\{R,2\rho,2C_{\rm tail}\},\qquad
 T>\max\{L,M\}+1.                                        \tag{7}
\]
The coefficient-one incident field has \(|p|=1\), so
\[
 |U_C(x)|\ge\tfrac12\quad (|x|\ge M).                     \tag{8}
\]

We also need propagation of the error, not just a bound. If
\(z=s_C-s_{A_0}\), then \(z=u_C-u_0\) on the fixed outer annulus,
and \(z\) is an outgoing Helmholtz solution there and beyond. Applying
(5) to \(z\) bounds its full Cauchy data on \(S_\rho\) by
\(C\|u_C-u_0\|_{H^1(B_L)}\). Apply (6) to \(z\). For
\(r_+\le |x|\le T\), the kernels and their first x-derivatives are
uniformly bounded, since \(|x-y|\ge r_+-\rho>0\).
Integration over this fixed region, together with the given error on
\(B_L\), proves
\[
 \|u_C-u_0\|_{H^1(B_T)}
 \le C_T\|u_C-u_0\|_{H^1(B_L)}.                            \tag{9}
\]
The larger ball may contain both materials; its new portion outside
\(B_L\) is entirely fluid, and the smaller-ball norm already includes
the two materials. The same argument works for every fixed finite
\(T\). This is where using the actual outgoing responses, rather than
arbitrary approximating functions in \(H^1(B_L)\), is essential.

Now take any matched legal CB pair \((D,B)\) with
\(\overline D\subset B_R\) and \(\|u_D-u_0\|_{H^1(B_L)}<1\).
Fact e069ec44db95bf21, part 1, gives \(U_D=U_B\) on \(E=E(D,B)\).
Let \(r_*\) be the maximum of \(|x|\) on \(\overline B\).
If \(r_*\ge M\), choose a maximizing point \(x_*\in\partial B\).
The point is on the boundary because an interior ball would permit a
strictly larger radius. Since \(r_*>R\), \(x_*\) is in \(G_D\).
For every \(t>0\), \((1+t)x_*\) lies outside both closed obstacles;
the whole outward ray connects to infinity in their common fluid.
It is therefore in \(E\). Sending \(t\downarrow0\), smooth-wall
continuity and the actual zero trace of \(U_B\) imply
\(U_D(x_*)=0\), contradicting (8). Thus
\[
 \overline B\subset B_M.                                  \tag{10}
\]
The entire connected exterior of \(\overline{B_M}\) belongs to \(E\),
so, with \(\mathcal K=\mathbb R^3\setminus E\),
\[
 \mathcal K\subset\overline{B_M},\qquad
 \overline{O_D}\subset\overline{B_M}\Subset B_T.             \tag{11}
\]
This includes all hidden common fluid and all other filled portions.
There is no norm bound on \(U_B\) in (5)–(11).

### R.2. Complete one-sided restrictions and their original amplitude

If \(O_D\ne\varnothing\), fact 4cd51a75ed22d09d, part 1, gives
\[
 U_D|_{O_D}\ne0,\qquad U_D|_{O_D}\in H^1_0(O_D),\qquad
 \int_{O_D}\nabla U_D\cdot\nabla\overline\varphi
       =k^2\int_{O_D}U_D\overline\varphi
 \quad(\varphi\in H^1_0(O_D)).                             \tag{12}
\]
It applies to this complete filled open set even when its boundary is
rough or it has arbitrarily many components. Extend the restriction
by zero, using the definition of \(H^1_0\). Then
\[
 \begin{split}
 w_D&=\mathbf1_{O_D}u_D\in H^1_0(B_T),\qquad w_D\ne0,\\
 \nabla w_D&=\mathbf1_{O_D}\nabla u_D\quad\hbox{a.e.},\\
 \|\nabla w_D\|_2^2&=k^2\|w_D\|_2^2,
 \qquad\operatorname{supp}w_D\subset\overline{B_M}.
 \end{split}                                               \tag{13}
\]
The last equality tests (12) by the restriction itself. All norms here
are those of its original physical amplitude.

There is still an interface source. For every
\(\varphi\in C_c^\infty(\mathbb R^3)\), its full expression is
\[
 \langle(\Delta+k^2)w_D,\varphi\rangle
 =-\int_{O_D}\nabla U_D\cdot\nabla\varphi
     +k^2\int_{O_D}U_D\varphi.                             \tag{14}
\]
We do not set (14) to zero for unrestricted tests. No distribution at
a nodal set or at a material wall is removed.

To specify the hidden-fluid content, put
\(H=(G_D\cap G_B)\setminus\overline E\) and \(M_D=B\cap G_D\).
Up to null original walls, \(O_D=M_D\sqcup H\); its field on every
hidden component is its own \(U_D\). A portion of \(\partial B\)
interior to \(O_D\) is not excised as an artificial boundary.
If \(O_B\) and \(w_B\) are defined in the same way, equality of
the actual fields on \(E\) and the complete decomposition in
4cd51a75ed22d09d, part 6, imply
\[
 u_D-u_B=w_D-w_B\quad\hbox{a.e.}                           \tag{15}
\]
Indeed on \(E\) both sides vanish; on \(B\cap G_D\) only the
known-side field remains, and on \(D\cap G_B\) only its negative
counterpart remains. On every hidden common-fluid component both
sides are the difference of the two own fields, while on common
material both sides vanish. The remaining original walls are null.
This derives (15) without attributing it as a verbatim displayed
formula in the native statement.
The field used in the proof is \(w_D\), which in X need not be
\(u_D-u_B\). No estimate or convergence of the latter difference, of
\(u_B\), or of both physical wall sources is inferred from (13).

### R.3. Positive exterior mass in a hypothetical failing sequence

We prove that positive joint thresholds exclude \(O_D\ne\varnothing\).
If no such thresholds exist, for each positive integer \(n\) choose a
matched legal pair \((D_n,B_n)\) with
\[
 \overline{D_n}\subset B_R,\quad O_n:=O_{D_n}\ne\varnothing,
 \quad \|u_{D_n}-u_0\|_{H^1(B_L)}<1/n,
 \quad |D_n\triangle A_0|<1/n.                             \tag{16}
\]
After deleting finitely many indices, (7)–(11) give the same \(M,T\)
for all pairs. Set \(u_n=u_{D_n}\), \(\chi_n=\mathbf1_{O_n}\), and
\(w_n=\chi_nu_n\). In particular, (9) gives
\[
 u_n\longrightarrow u_0\quad\hbox{strongly in }H^1(B_T).     \tag{17}
\]

Let \(C_S\) be a fixed Sobolev constant in
\(\|v\|_6\le C_S\|\nabla v\|_2\) for compactly supported complex
\(H^1\) functions on \(\mathbb R^3\). By Hölder and (13),
\[
 \|w_n\|_2\le |O_n|^{1/3}\|w_n\|_6
        \le C_S k |O_n|^{1/3}\|w_n\|_2.
\]
The field is nonzero, so cancellation gives the amplitude-independent
support-volume bound
\[
 |O_n|\ge v_k:=(C_Sk)^{-3}>0.                              \tag{18}
\]
This cancellation does not replace the physical field by a normalized
eigenfunction.

The reference material has positive volume and \(u_0=0\) on it.
The relevant error is paid explicitly by
\[
 O_n\cap A_0\subset A_0\setminus\overline{D_n},\qquad
 |O_n\cap A_0|\le |D_n\triangle A_0|\longrightarrow0.       \tag{19}
\]
Write \(Q=B_T\setminus\overline{A_0}\) and
\(Z_0=\{x\in G_0:U_0(x)=0\}\). The actual \(U_0\) is nontrivial
and real analytic on connected \(G_0\). Nontriviality follows from
\(U_0=p+O(|x|^{-1})\) and \(|p|=1\). Analyticity can be seen by
applying harmonic analyticity to the real and imaginary parts of
\(e^{ks}U_0(x)\) on \(G_0\times\mathbb R_s\), since its
four-dimensional Laplacian is zero.

We record the zero-volume consequence without a regularity hypothesis
on \(Z_0\). The real analytic function \(h=|U_0|^2\) is nontrivial.
At any zero of \(h\), some derivative of positive finite order is
nonzero, since an infinite-order zero would give a zero neighborhood
and then identical vanishing on connected \(G_0\). If
\(\partial^\beta h\ne0\) is of minimal order there, choose
\(j\) with \(\beta_j>0\) and put \(\alpha=\beta-e_j\). Then
\(\partial^\alpha h=0\) and
\(\nabla\partial^\alpha h\ne0\) at that point. It follows that
\[
 Z_0\subset\bigcup_{\alpha\in\mathbb N_0^3}
 \{x\in G_0:\partial^\alpha h(x)=0,
                    \ \nabla\partial^\alpha h(x)\ne0\}.
\]
Every regular zero set on the right has a countable smooth-graph
cover by the implicit function theorem and hence has volume zero.
Thus \(|Z_0|=0\). This does not establish (W) and does not make a
possible interface distribution vanish.

Since \(Q\) has finite measure, there is \(a>0\) with
\[
 |\{x\in Q:|U_0(x)|<a\}|<v_k/4.
\]
By (19), for large \(n\), \(|O_n\cap A_0|<v_k/4\).
The smooth reference boundary has measure zero. From (18),
\[
 |O_n\cap Q\cap\{|U_0|\ge a\}|\ge v_k/2.
\]
Consequently (17) gives the original-amplitude lower bound
\[
 \|w_n\|_2
 \ge\|\chi_nu_0\|_2-\|u_n-u_0\|_{L^2(B_T)}
 \ge a\sqrt{v_k/2}-o(1).                                  \tag{20}
\]
This is positive mass in the reference exterior. No uniform lower
pointwise bound for the moving response near its wall is used.


### R.4. The full binary mask, entire gradient, and complete components

The identities (13) and convergence (17) bound \(w_n\) in \(H^1_0(B_T)\).
After taking one common subsequence, Rellich compactness gives
\[
 \begin{split}
 w_n&\rightharpoonup w\quad\hbox{in }H^1_0(B_T),\\
 w_n&\to w\quad\hbox{in }L^2(B_T)\hbox{ and a.e.},\\
 u_n&\to u_0\quad\hbox{a.e.}
 \end{split}                                               \tag{21}
\]
The supports of \(w_n\), hence of the zero extension of \(w\), lie in
\(\overline{B_M}\).

At almost every \(x\in Q\setminus Z_0\), the nonzero limit
\(u_n(x)\to U_0(x)\) permits division for all sufficiently large \(n\).
Thus
\[
 \chi_n(x)=\frac{w_n(x)}{u_n(x)}
       \longrightarrow \theta(x):=\frac{w(x)}{U_0(x)}
       \in\{0,1\}.                                       \tag{22}
\]
Define \(\theta=0\) on \(A_0\), its boundary, \(Z_0\), and outside
\(B_T\). The assignments on the two null sets are only measurable
representative choices, not trace conditions. In \(A_0\),
\(|w_n|\le |u_n|\) and (17) give \(w=0\). Since \(|Z_0|=0\),
dominated convergence on \(Q\), and then (19) on \(A_0\), prove
\[
 \chi_n\longrightarrow\theta\quad\hbox{in }L^1(B_T).        \tag{23}
\]
No division was performed in the material or on the complex zeros.

On all of \(Q\), the exact identity for the entire gradient is
\[
 \nabla w_n-\theta\nabla U_0
 =\chi_n(\nabla u_n-\nabla u_0)
        +(\chi_n-\theta)\nabla U_0.                        \tag{24}
\]
The first term tends to zero in \(L^2\) by (17). The squared modulus
of the second is dominated by \(4|\nabla U_0|^2\in L^1(Q)\) and
tends to zero almost everywhere by (22), apart from the null
\(Z_0\). It therefore tends to zero in \(L^2\).
In particular the fixed dominating function has zero integral on
\(Z_0\); every moving-field error near that set is already included
in the first term of (24). This uses volume-zero of \(Z_0\), not
capacity-zero or removability of a source supported there.

On \(A_0\), \(\nabla u_0=0\) almost everywhere and
\[
 \|\nabla w_n\|_{L^2(A_0)}
 \le\|\nabla u_n-\nabla u_0\|_{L^2(A_0)}\longrightarrow0.
\]
The smooth reference wall has volume zero. Identifying the weak
gradient in (21) therefore gives
\[
 \begin{gathered}
 w_n\to w\quad\hbox{strongly in }H^1(B_T),\\
 w=\theta U_0,\qquad \nabla w=\theta\nabla U_0
                   \quad\hbox{a.e. on }Q,\\
 w=\nabla w=0\quad\hbox{a.e. in }A_0.                       \tag{25}
 \end{gathered}
\]
The common zero collar outside \(\overline{B_M}\) makes the zero
extensions converge strongly in \(H^1(\mathbb R^3)\) as well.
From (20),
\[
 \|w\|_{L^2(G_0)}
 =\|w\|_{L^2(\mathbb R^3)}
 \ge a\sqrt{v_k/2}>0.                                    \tag{26}
\]
Thus the limiting mass has not migrated into the reference material.

Define \(\Theta=w/U_0\) only on the full nonzero exterior
\(\mathcal O_0\). On every compact subset there, \(U_0^{-1}\) and
its first derivatives are bounded. The Sobolev product rule and
(25) imply \(\Theta\in H^1_{\rm loc}(\mathcal O_0)\) and
\[
 \nabla\Theta=\frac{\nabla w}{U_0}
                    -\frac{w\nabla U_0}{U_0^2}=0.         \tag{27}
\]
For points outside \(B_T\) the quotient is zero; the collar between
\(B_M\) and \(S_T\) ensures that no artificial jump was introduced.
Equation (27) never extends the reciprocal across \(Z_0\).

Poincaré's inequality makes \(\Theta\) almost everywhere constant on
each ball compactly contained in \(\mathcal O_0\). Any two points in
one connected open component can be joined by a finite chain of such
overlapping balls. Consequently \(\Theta\) has one constant value
\(a_C\in\{0,1\}\) almost everywhere on each complete component \(C\).
There are at most countably many components, since each contains a
rational point. These componentwise statements therefore hold
simultaneously almost everywhere on the whole nonzero exterior.

By (W), every \(C\) is unbounded. It contains a point outside
\(\overline{B_M}\), and a small ball there still inside \(C\).
On this ball \(w=0\) and \(U_0\ne0\), forcing \(a_C=0\).
Thus \(w=0\) almost everywhere on \(\mathcal O_0\). It is already
zero in \(A_0\); the remaining reference wall and \(Z_0\) have
measure zero. This contradicts (26).

The contradiction proves that there are \(\varepsilon_H,\varepsilon_V>0\)
excluding nonempty \(O_D\) for every matched pair satisfying (R1).
They can be decreased so that \(\varepsilon_H<1\), as required in
R.1. For example, the impossibility of (16) implies that for
some integer \(n_0\), the joint bounds \(1/n_0\) exclude every such
pair, and both thresholds can be taken to be \(1/n_0\), decreased
if necessary. This is an existence proof of fixed thresholds from
independent response and measure inputs, not a definition of a
budget by the desired contradiction.

### R.5. Original CB branches and the analytic-wall exit

Let \(D\ne B\) be any matched legal CB pair under these thresholds.
Fact e069ec44db95bf21, parts 1–3, exhausts the original pair by
\[
 \overline D\Subset B,\qquad
 \overline B\Subset D,\qquad
 \text{X with a nonempty exposed transverse intersection}. \tag{28}
\]
The first branch has \(E=G_B\) and
\(O_D=B\setminus\overline D\ne\varnothing\).

In X, part 2 of that fact supplies a coordinate box at an exposed
intersection with \(G_D=\{a>0\}\), \(G_B=\{b>0\}\), and the whole
quadrant \(\{a>0,b>0\}\) in \(E\). The nonempty open sector
\(\{a>0,b<0\}\) lies in \(G_D\) and in the interior of \(B\);
it is disjoint from \(\overline E\) and therefore is in \(O_D\).
Thus X also has \(O_D\ne\varnothing\). Both branches are excluded
by R.4. The remaining branch is exactly \(\overline B\Subset D\).

There is no fourth contact branch being suppressed here.
The cited accepted theorem propagates same-side exposed coincident
patches to equality in the CB class, rules out opposite-side exposed
contacts, and asserts strict N/X exhaustion for every distinct
original matched pair. It does not require a classification or
deletion of hidden contacts. This proves part 1 of the statement.

If \(\partial D\) has a genuinely nonanalytic point, the remaining
branch is impossible as well. Apply the first conclusion of
9777c4cd61c4e2fd to the original inner obstacle \(D_-=B\) and
outer obstacle \(D_+=D\). Its smoothness, connected material and
complete wall, connected own exterior, strict nesting, same original
\(k,d,p\), outgoing conditions and equality of complete complex FF4
data are precisely present. It states that the entire outer wall
\(\partial D\) is real analytic. This contradicts the chosen wall
point. The accepted assertion includes critical zeros and does not
require a nonzero outer conormal at that point. Only its first
conclusion is invoked; its shape-lifting and jet-source conclusions
play no role. This proves part 3 for the response neighborhood. The same
strict-pair exit applies in Part A to either geometric neighborhood.

## Part C. Complete internal C142 reference-input proof

Here is the entire 509-line stage11b8 PROOF.md as preserved within
a19 and recovered identically from GM 6805d74715ec3663. Its SHA-256 is
e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57.
It is included verbatim. No step relies on an unverified sibling
conclusion instead of this internal proof.

Inside this bounded block, STATEMENT.md means the complete b8
statement preserved at sources/b8/STATEMENT.md; its exact C0–C4
are reproduced in the present statement. \(K=A_0\),
\(U=U_K\), and \(O=O_K\) at the application interface.
Its TASK.md and execution/status sentences are historical local
references, not present instructions. Its holomorphic \(W\) is not
the weak condition (W). The exact reviewed compact-cut and local
complex-surface analytic-set statements are in C §1; their
original source file and bindings are in sources/C142/.
The old sub56 readings remain advice at their original byte scopes,
not acceptance of this proof or the current integrated theorem.

<!-- BEGIN COMPLETE VERBATIM STAGE11B8 PROOF -->
# Proof: the weak zero-set interface for the exact C142 criterion

Execution backend: PHAROS. Author: stage11b, continuation round 8.
Status: **AUTHOR_UNVERIFIED**. All new steps below form one integrated
candidate. No internal step is asserted to be an accepted fact.

Throughout, the physical objects and C0–C4 are exactly those in
STATEMENT.md. Write \(G=G_K\), \(U=U_K\), \(Z=Z_K\), and \(O=O_K\).
The new argument uses no competitor obstacle.

## 1. The exact external analytic input and its legitimate slices

The external reference is the reviewed C142
TRANSFERABLE_CRITERION.md, §2 and §3 through its sliced-germ conclusion
(original lines 55–81). Its fixed identity is:

    Commit: f4788f132341cad3e94de5e98ab789add29b72bb
    Path:
    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
    SHA-256:
    80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7
    paper_id: local-C142
    theorem_id: T_reference_criterion, carrying compact-cut and slice input
    arXiv_id: not applicable
    Original review run: 20261015T183053Z_461eca6eceb8
    Original verdict: correct; critical_errors=[]; gaps=[]

The complete compact-cut statement carried there is the following.
If \(C\) is a closed connected pure one-dimensional complex analytic
subset of
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)-coordinate
is bounded over every bounded \(\mu\)-disk, and
\[
 |\operatorname{Im}(q_*(\mu-1)z)|\le L(1+|\mu|),\qquad
 q_*>0,\quad r_0\ge4,\quad L\ge q_*r_0,                    \tag{1}
\]
then the presence of a point with real \(z>1\) forces \(z\) to be
constant on \(C\). No proper projection, finite global sheet count,
removable cut endpoint, radial graph, or trace on the cut is required.
The same source carries the local analytic-set input: a proper common
holomorphic zero set in a complex surface has a closed pure curve part,
finitely many local parametrized branches, and closed analytic connected
curve components. These are statements about complex surfaces, of
complex dimension two.

The source identifies the carrying proof as C140_PROOF.md,
Lemmas 5.1–5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f,
SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0,
and the local construction as C139_PROOF.md §2.2,
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
These earlier long carrying arguments are imported through the exact
reviewed C142 input, rather than claimed as newly proved or newly read.

Here is its specialization, with the hypotheses checked for the actual
field. At a common zero \(W=W^\sharp=0\), put \(g_0=\Phi-qz\). The
definitions in C2, with reflection taken on the entire product first, give
\[
 A=e^{ig_0},\qquad A^\sharp=e^{-ig_0}.
\]
Consequently, when \(|z|\ge Z_{\rm C2}\), where \(Z_{\rm C2}\) denotes
the constant called \(Z\) in C2,
\[
 |z|e^{|\operatorname{Im}g_0|}
       \le C e^{B(1+\|\omega\|)}.                         \tag{2}
\]
This bounds \(|z|\) on the common-zero set over every bounded angular
subset, including the part \(|z|<Z_{\rm C2}\). Since
\(Z_{\rm C2}\ge1\), taking logarithms and using C2b yields on the
large-\(|z|\) part
\[
 |\operatorname{Im}(qz(v\cdot\omega-1))|
 \le \log C+(B+C_\Phi)(1+\|\omega\|).
\]
On the remaining part, the direct bound is
\(qZ_{\rm C2}(1+\|\omega\|)\). Thus a finite constant \(L_0\) gives
\[
 |\operatorname{Im}(qz(v\cdot\omega-1))|
       \le L_0(1+\|\omega\|)                              \tag{3}
\]
on the whole common-zero set.

Fix a real \(\omega_0\ne\pm v\), and take either full line of C3.
Its points satisfy \(v\cdot\omega_\pm(\mu)=\mu\) and
\(\|\omega_\pm(\mu)\|\le a_{\rm line}+b_{\rm line}|\mu|\).
Equations (2)–(3) give the bounded-radius and phase conditions of
(1) on that same-line common-zero set.

This common-zero set is proper in
\(\Omega_\sigma\times\mathbb C_\mu\).
Indeed at \(\mu_0=v\cdot\omega_0\) and sufficiently large positive real
\(z\), \(|e^{i\Phi(z,\omega_0)}|=1\), whereas
\[
 |S(z,\omega_0)|=|A(z,\omega_0)|
       \le C e^{2B}/z<1.
\]
So \(W(z,\omega_0)\ne0\). Holomorphic identity on the connected
complex surface excludes an open common-zero subset.

If \(\sigma>0\), rescale \(z\) by \(\sigma\) in (1), use
\(q_*=q\sigma\), and enlarge \(L\) to meet its displayed lower
bound. If \(\sigma=0\) and the germ starts at a real \(b>0\), choose
\(0<h<b\), restrict to
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-h,h])\), take the curve
component containing the germ, and rescale by \(h\). This uses no
trace on the artificial cut. The quoted local analytic-set input
places each nonconstant common-zero germ in a closed connected pure
curve component to which (1) applies.

We have therefore obtained exactly the following sliced consequence:
on either C3 line through a real \(\omega_0\ne\pm v\), every
nonconstant holomorphic common-zero disk germ of \(W,W^\sharp\)
through a point \((b,\omega_0)\), \(b>\sigma\) real, has constant
\(z\)-coordinate. This is a statement on those two-dimensional
complex slices. No assertion about arbitrary common curves in the
three-dimensional complex product \(\Omega_\sigma\times Q\) is used.

## 2. Excluding a regular real zero surface in the physical exterior

Define the coordinate-axis set
\[
 \mathcal L=X\big((\sigma,\infty)\times\{v,-v\}\big).
                                                               \tag{4}
\]
It is a union of two real analytic embedded curves. They may be
noncompact; compact parameter intervals give a countable \(C^1\)
curve cover of all of \(\mathcal L\).

Suppose there were a nonempty embedded real analytic surface patch
\(P\subset G\setminus\mathcal L\) on which \(U=0\), and with
\(dU\ne0\) throughout after shrinking. We show a contradiction.
No closed surface, separating property, Neumann trace, or physical
competitor is assumed.

Take any \(x_0\in P\) and use the real coordinates
\((z,\omega)=X^{-1}(x)\). C0–C3 provide local biholomorphic
complexifications. Since \(U=e^{i\theta_0}W\) on these real points,
\(dW\ne0\) at the coordinate image of \(x_0\).

A real analytic parametrization of \(P\) by two real variables has
a holomorphic complexification with complex rank two. The
restrictions of both \(W\) and \(W^\sharp\) to this complexification
vanish identically: on the real parameter patch \(W=0\), and
\(W^\sharp=\overline W=0\); applying the one-variable identity
theorem successively to the two parameters gives the claimed
holomorphic identities. The holomorphic implicit function theorem
makes \(\{W=0\}\) a smooth complex hypersurface near the point.
The rank-two parametrization is locally open in that hypersurface
by the inverse function theorem. After shrinking, \(W^\sharp\)
therefore vanishes on the whole local hypersurface \(\{W=0\}\).

Write \(\omega_0=\omega(x_0)\) and \(b=z(x_0)>\sigma\).
If \(W_z(b,\omega_0)=0\), then \(dW\ne0\) and the spanning property
of the two C3 directions imply that one of
\(d_\omega W(\ell_+),d_\omega W(\ell_-)\) is nonzero. On that same
line, \(\partial_\mu W\ne0\), since \(v\cdot\ell_\pm\ne0\).
The implicit function theorem gives a curve
\(\mu=\psi(z)\) in \(\{W=0\}\), with \(z\) itself the parameter.
It lies in the local common hypersurface just established, hence
is also zero for \(W^\sharp\). This nonconstant-\(z\) germ
contradicts §1. Thus \(W_z(b,\omega_0)\ne0\).

Each of the two lines now gives a holomorphic graph
\(z=\psi_\pm(\mu)\) in the common hypersurface. By §1 each graph
has constant \(z\). Differentiating its defining equation gives
\(d_\omega W(\ell_+)=d_\omega W(\ell_-)=0\).
Those directions span the complex angular tangent plane, so
\[
 d_\omega W=0,\qquad dW=W_z\,dz,\qquad W_z\ne0            \tag{5}
\]
at the point. This reasoning applies at every point of a sufficiently
small connected patch of \(P\). Since \(dW\) annihilates its real
tangent plane, (5) makes \(dz\) vanish on that plane. Integration
along paths in a connected parameter disk shows that \(z=b\) is
constant on the patch.

The angular projection of this patch is open in \(\mathbb S^2\).
Indeed the tangent derivative of the coordinate map is injective,
its \(z\)-component vanishes, and both the patch and the angular
space have real dimension two. The real inverse function theorem
therefore applies to the angular projection. Hence
\(W(b,\omega)=0\) on an open real angular patch. Its real analytic
restriction to the connected sphere is identically zero:
\[
 \int_{\mathbb S^2}|W(b,\omega)|^2\,d\Omega=0.
\]
C4 forces \(b=b_0\). C0 then puts every point of the patch on
\(\partial K=X(\{b_0\}\times\mathbb S^2)\), contrary to \(P\subset G\).

We have proved that no such regular real analytic zero surface
exists in \(G\setminus\mathcal L\). Only \(b>\sigma\) and
\(b\ne b_0\) were needed for an exterior point; no assumption that
the physical exterior equals the side \(z>b_0\) was inserted.
The two slices were used only after a whole common hypersurface
had been obtained from two real surface parameters.

## 3. A fixed real phase and its entire critical nodal subset

The physical asymptotic \(U=p+O(|x|^{-1})\), \(|p|=1\), supplies
a point \(x_*\in G\) with \(U(x_*)\ne0\). Choose a constant real
\(\alpha\) so that \(e^{-i\alpha}U(x_*)=|U(x_*)|>0\), and set
\[
 f=\operatorname{Re}(e^{-i\alpha}U),\qquad
 h=\operatorname{Im}(e^{-i\alpha}U).                       \tag{6}
\]
Both are real analytic on \(G\), and both solve the real Helmholtz
equation there. This follows from C1 and the real coefficients of
\(\Delta+k^2\). In particular \(f\) is not identically zero.
The operation (6) is an analysis of the same measured field,
not another incident field.

No point of connected \(G\) can be an infinite-order zero of \(f\).
If all Taylor coefficients vanished, analyticity would give zero
on a neighborhood, and real analytic identity on connected \(G\)
would contradict \(f(x_*)>0\).

We prove directly that
\[
 E=\{x\in G:f(x)=0,\ \nabla f(x)=0\}                       \tag{7}
\]
has a countable \(C^1\) curve cover. In particular this covers the
full complex critical nodal set
\(\{U=0,\nabla U=0\}\). All complex critical zeros are retained,
even though \(E\) can be larger than that set.

For each integer \(m\ge2\), let \(E_m\) consist of the points where
all derivatives of \(f\) of total order less than \(m\) vanish,
and at least one derivative of order \(m\) does not vanish.
Then \(E=\bigcup_{m\ge2}E_m\).

Fix \(a\in E_m\). In \(y=x-a\), let \(P_m(y)\) be the nonzero
homogeneous degree-\(m\) term of the Taylor expansion of \(f\).
The degree-\(m-2\) term of
\((\Delta+k^2)f=0\) is just \(\Delta P_m\):
terms of degree less than \(m\) in \(f\) are absent, and \(k^2f\)
has degree at least \(m\). Hence
\[
 \Delta P_m=0.                                           \tag{8}
\]

Consider the real vectors
\(\nabla(\partial^\beta f)(a)\) with \(|\beta|=m-1\).
They span a space of dimension at least two. To prove this,
they cannot all be zero, because some order-\(m\) derivative
is nonzero. If their span were a line, choose orthonormal
coordinates in which that line is the first coordinate axis.
The same rank statement holds for directional derivatives
in the rotated coordinates: the order-\(m\) derivative tensor
transforms multilinearly. Its symmetry implies that every
component containing an index \(2\) or \(3\) vanishes. Indeed
place that index last, so that it is a transverse component
of one of the displayed gradient vectors. Therefore
\(P_m(y)=c\,y_1^m\), with \(c\ne0\). But
\(\Delta P_m=c\,m(m-1)y_1^{m-2}\ne0\), contradicting (8).

Select two multiindices \(\beta,\gamma\) of order \(m-1\) whose
gradients are independent at \(a\). On a sufficiently small
neighborhood \(V_a\subset G\), the simultaneous zero set
\[
 \{\partial^\beta f=0,\ \partial^\gamma f=0\}\cap V_a
                                                               \tag{9}
\]
is an embedded real analytic curve, by the rank-two implicit
function theorem. Every point of \(E_m\cap V_a\) lies in (9),
since its order-\((m-1)\) derivatives vanish. This is a cover
of the order-\(m\) stratum; it does not assert that (9) covers
all orders near \(a\).

The neighborhoods \(V_a\), \(a\in E_m\), form an open cover of
the subspace \(E_m\) of \(\mathbb R^3\). A second-countable space
and each of its subspaces are Lindelöf: from a countable base,
select for each basis element contained in a member of an
open cover one such member. The resulting countable selection
covers. Thus countably many \(V_a\) suffice for each \(m\).
Each curve (9) is locally a graph over an open real interval;
exhausting its parameter interval by countably many compact
subintervals gives a countable cover by \(C^1\) images of compact
intervals. Taking the countable union over \(m\) proves the claim
for \(E\), with every finite multiplicity retained.

This argument supplies the required critical-nodal-set estimate
internally. No real-analytic stratification or external nodal
dimension theorem is being assumed.

## 4. The regular phase surfaces and rank-one common zeros

Consider the regular zero set of the chosen real phase away
from the coordinate axes,
\[
 R_f=\{x\in G\setminus\mathcal L:f(x)=0,\ \nabla f(x)\ne0\}.
                                                               \tag{10}
\]
The implicit function theorem gives it a countable atlas of real
analytic surface graph charts
\(\varphi:V\longrightarrow R_f\), where each \(V\subset\mathbb R^2\)
is a connected open disk. Countability follows by the same
second-countable cover argument used in §3. Shrink each graph
chart inside \(G\setminus\mathcal L\); this is possible because
the inverse coordinate map is continuous and
\(\{v,-v\}\) is closed in the sphere.

On one such chart put \(H=h\circ\varphi\). This is real analytic
on the connected disk \(V\), and it is not identically zero.
If it were, \(f=h=0\) on the whole surface graph, so \(U=0\)
there; moreover \(df\ne0\) gives \(dU\ne0\) there. This would
be the surface patch excluded by §2.

Here is an elementary countable curve cover of \(\{H=0\}\).
Every zero has a finite order \(j\ge1\), by real analyticity and
nontriviality on connected \(V\). Fix the order-\(j\) stratum.
At one of its points \(t\), choose a multiindex \(\delta\) of
length \(j\) with \(\partial^\delta H(t)\ne0\), choose an index
\(i\) with \(\delta_i>0\), and put \(\eta=\delta-e_i\).
Then
\[
 \partial^\eta H(t)=0,\qquad
 \partial_i(\partial^\eta H)(t)=\partial^\delta H(t)\ne0.
                                                               \tag{11}
\]
The zero set of \(\partial^\eta H\) near \(t\) is therefore a
real analytic curve in the parameter plane. It contains all
nearby points of the order-\(j\) stratum, because derivatives
of order \(j-1\) vanish at those points. Use a countable
subcover for this stratum, then take the union over \(j\).
Compact interval exhaustions of the resulting curves and
composition with \(\varphi\) yield a countable \(C^1\) curve
cover of \(\varphi(\{H=0\})\) in physical space.

This includes the rank-one common-zero points at which the
tangential first derivative of \(H\) is zero: equation (11)
uses the first nonzero derivative of whatever finite order
is required. It also covers rank-two common zeros. Points
where \(\nabla f=0\), even if \(\nabla U\ne0\), already lie
in \(E\) and were covered in §3.

Every point of the physical complex zero set \(Z\) is now covered.
If it lies on \(\mathcal L\), use §2's two axis curves. Otherwise,
if \(\nabla f=0\), use §3. In the remaining case it belongs to
a chart in (10) and has \(H=0\), so §4 applies. Thus there
are \(C^1\) maps \(\gamma_\ell:[0,1]\to\mathbb R^3\),
\(\ell\in\mathbb N\), such that
\[
 Z\subset\bigcup_{\ell=1}^{\infty}\gamma_\ell([0,1]).
                                                               \tag{12}
\]
Affine reparametrization of compact intervals gives the displayed
common parameter domain; a singleton may use a constant map.

A \(C^1\) map on a compact interval is Lipschitz. Subdividing
\([0,1]\) into \(N\) equal intervals covers its image by \(N\)
sets of diameter at most \(L/N\), where \(L\) is a fixed Lipschitz
constant. The sum of squared diameters is at most \(L^2/N\).
Taking \(N\to\infty\) proves that each image has zero
two-dimensional Hausdorff measure. Countable subadditivity in
(12) gives \(\mathcal H^2(Z)=0\), and the same covering with
cubes proves zero three-dimensional Lebesgue measure.
Continuity of \(U\) makes \(Z\) relatively closed in \(G\).

There is no assertion that the cover (12) is locally finite,
that its curves lie in \(Z\), or that they have uniformly
bounded lengths. No such assertion will be needed.

## 5. Direct polygonal nonseparation for a countable curve cover

We give the needed topological implication in full. Let
\(B\subset G\) be an open Euclidean ball, and take
\(a,b\in B\setminus Z\). For a fixed \(a\), call \(c\in B\)
bad if the segment \([a,c]\) meets \(Z\). If \(q\) is such an
intersection, then \(q\ne a\) and, by (12),
\(q=\gamma_\ell(t)\) for some \(\ell,t\). Since \(q\) lies on
the segment, there exists a finite \(\lambda\ge1\) such that
\[
 c=a+\lambda(\gamma_\ell(t)-a).                            \tag{13}
\]
For each integer \(n\ge2\), the map
\[
 F_{a,\ell,n}:[0,1]\times[1,n]\longrightarrow\mathbb R^3,
 \qquad F_{a,\ell,n}(t,\lambda)
       =a+\lambda(\gamma_\ell(t)-a)                       \tag{14}
\]
is Lipschitz on its compact rectangle. Its image has zero
three-dimensional Lebesgue measure. For completeness, divide
the rectangle into at most \(C_nN^2\) squares of diameter
at most \(C_n/N\). Lipschitz continuity puts each image
inside a ball of radius at most \(C'_{a,\ell,n}/N\).
The sum of the ball volumes is at most
\(C''_{a,\ell,n}/N\), which tends to zero. This proves
the claimed measure-zero image without a dimension theorem.

Equations (13)–(14) place all bad \(c\) for \(a\) in a countable
union of zero-volume sets. The same is true for \(b\).
Choose \(c\in B\) outside these two unions, possible because
\(B\) has positive volume. Then both \([a,c]\) and \([c,b]\)
avoid \(Z\), and they stay in \(B\) by convexity. Thus any
two points of \(B\setminus Z\) are joined there by a path
of at most two straight segments.

We pass from balls to the arbitrary connected open exterior \(G\).
First, any connected open subset of Euclidean space is polygonally
connected: the points reachable from a fixed point by finite
polygonal paths form a relatively open subset, and its complement
is relatively open too, since a small ball is convex. Connectedness
makes the reachable subset the whole domain.

Take a polygonal path in \(G\) from any \(a\in O\) to any
\(b\in O\). Compactness of its image provides an ordered finite
chain of balls \(B_1,\ldots,B_N\subset G\), containing the
successive path pieces, with \(a\in B_1\), \(b\in B_N\), and
nonempty open consecutive intersections. One can obtain the
chain by a finite subdivision of the parameter interval
subordinate to the pullback of a ball cover; a common subdivision
point belongs to the two consecutive balls.

Because \(Z\) has zero volume, choose
\(a_i\in(B_i\cap B_{i+1})\setminus Z\) for \(1\le i<N\).
Put \(a_0=a\), \(a_N=b\). The local two-segment result joins
\(a_{i-1}\) to \(a_i\) inside \(B_i\setminus Z\).
Concatenating these finitely many paths gives a polygonal path
in \(O\) from \(a\) to \(b\). Thus \(O\) is polygonally path
connected. It is open because \(U\) is continuous and \(G\)
is open.

This proof permits infinitely many curve pieces, unbounded curve
pieces before compact exhaustion, and arbitrarily complicated
accumulation within the cover. The sum of the exceptional
sets in (14) stays countable. No finite number of crossings,
positive lower bound on separations, or compactness of \(Z\)
was assumed. All balls lie inside \(G\); accumulation at the
excluded \(\partial K\) or at \(\Sigma\subset K\) is never
adjoined to \(Z\). This also explains why no limit at the
reference wall, or extra smoothness of a separator, is needed.

Sections 2–5 in particular prove the route formulated in TASK.md
by contraposition: for a nontrivial analytic Helmholtz field,
if its zero set separated this connected three-dimensional
domain, it could not be confined to the critical phase set,
the two coordinate curves, and the zero subsets of nontrivial
analytic restrictions on regular phase surfaces. Hence one
such restriction would have to vanish on a surface patch.
That patch has \(dU\ne0\) and lies off the axes, exactly the
local object consumed by C142.

## 6. Unboundedness and the full compact-\(H^1\) consumer

The actual outgoing asymptotic provides constants \(C_\infty,R_0\)
such that \(K\subset B_{R_0}\) and
\[
 |s_K(x)|\le C_\infty/|x|\quad (|x|\ge R_0).
\]
Choose \(R_1\) large enough that \(R_1\ge R_0\) and
\(C_\infty/R_1\le1/2\). Since the incident coefficient is one,
\[
 |U(x)|\ge |p(x)|-|s_K(x)|\ge\tfrac12
       \quad (|x|\ge R_1).                               \tag{15}
\]
Thus \(O\) contains the entire far exterior. Combined with
§5, it has one connected component, and that component is
unbounded.

Now let \(M,w\) have exactly the properties in part 3 of the
statement, including both full-exterior identities (F).
As \(M\) is a union of complete components of the nonempty
connected \(O\), either \(M=\varnothing\) or \(M=O\).
If \(M=O\), compact essential support gives a radius \(R_2\)
such that \(w=0\) almost everywhere outside \(B_{R_2}\).
The field identity in (F) and (15) instead give
\(|w|\ge1/2\) almost everywhere on, for example, any positive
volume annulus outside \(B_{\max(R_1,R_2)}\).
This is a contradiction. Hence \(M=\varnothing\) and (F)
gives \(w=0\) almost everywhere on all of \(G\).

By hypothesis \(w=0\) almost everywhere in \(K\).
The compact smooth boundary \(\partial K\) has zero
three-dimensional measure: finitely many smooth graph charts
cover it, and each such graph has zero volume. Therefore
\(w=0\) almost everywhere on \(\mathbb R^3\), so it is the
zero \(H^1\) element, with zero weak gradient as well.
The zero extension of an \(H_0^1(B_R)\) element has precisely
the required global \(H^1\) meaning, so the stated variant
follows.

Both field and gradient identities have remained on the full
\(G\), and material-side zero and compact support were explicit
hypotheses. The proof does not obtain these identities from a
weak limit, derive component selection from a formal mask, or
erase a distributional interface source. Those are obligations
of a separate application. No capacity estimate, convergence
argument, or competitor classification occurs in this proof.

## 7. Scope of the result

This completes the author proof of the single conditional
proposition under the exact C0–C4 reference conditions and the
reviewed C142 analytic carrying input. The new content is the
interface from arbitrary actual complex zeros to a regular
patch or a countable curve cover, followed by nonseparation
and the complete compact-fragment conclusion.

It preserves the full complex extension, both full reflections,
all-angle growth, both legitimate rulings, and the independent
C4 certificate. It proves no such input for references outside
the criterion, and does not alter the accepted quartic
small-cut-product-extension obstruction. The original
sphere bridge is not a predecessor and has not been changed.
The general N, X, and CB conclusions remain open.

No fact_submit was called. The original correct review
identifies the imported analytic input; it does not verify
the new argument above.
<!-- END COMPLETE VERBATIM STAGE11B8 PROOF -->

## Part A. Applications to the actual neighborhoods

### A.1 The C1 neighborhood under an independent weak reference

Fix a legal CB reference \(A_0\) satisfying (W) and fixed
\(R<S<L\). Part R has produced \(\varepsilon_H,\varepsilon_V>0\)
depending only on \(A_0,k,d,R,L\). Apply Part F with those two
tolerances. It gives \(\delta_*>0\), depending only on the data in
statement part 2, for all maps in \(\mathfrak D_S\) with
\(t(\Phi)<\delta_*\). Their images are legal CB and lie in \(B_R\),
and their actual zero extensions satisfy (R1).
For every legal CB \(B\) with the same complete FF4 data, Part R
then gives \(O_D=\varnothing\) and, if \(B\ne D\),
\(\overline B\Subset D\).

This composition uses Part F exactly as a forward continuity theorem;
(W) enters through Part R alone. There is no additional condition on
the size, norm, topology, geometry, or location of \(B\).
Only the known \(D\) is an image of the reference. No step asserts
that these maps give small capacity of the closed symmetric difference.

### A.2 The distinct accepted capacity alternative

Fix any admissible \(A_0,k,d,R\) satisfying (W). Apply exactly
part 1 (T1) of native fact 788781237016f43a. Its hypotheses are
the same fixed coefficient-one \(p\), admissible reference with
(W), fixed enclosing \(B_R\), legal known \(D\), and
\[
 \operatorname{cap}_N(\overline{D\triangle A_0})
           <\varepsilon_{\rm out}(A_0,k,d,R).
\]
They are precisely (C2). Its conclusion is (R2), for every
matching legal CB \(B\), with no initial budget on \(B\).
The closure in this capacity premise is retained.
No capacity proof is repeated, and neither response closeness
nor a thin wall layer is substituted for that premise.
This establishes the second alternative in part 2.

### A.3 One NA-point gives the full fiber at either radius

The accepted assertion used in R.5 is the first assertion of
conclusion 1 of fact 9777c4cd61c4e2fd: whenever
\(D_-\Subset D_+\) is an original legal strictly nested CB pair
for the same fixed \(k,d\), coefficient-one \(p\), actual outgoing
sound-soft fields, and equal complete complex FF4 data, the entire
original outer wall \(\partial D_+\) is a real analytic embedded
hypersurface. Its hypotheses include no nonvanishing-gradient
condition on that wall. Critical zeros are included.
Later lifting, divisibility, jet-source, and radiation conclusions
are not invoked.

Take any \(D\) in (R1), its C1 realization, or (C2), and any
\(B\in\mathcal F_{k,d}(D)\). If \(B\ne D\), Part R or A.2 has
already given the original strict pair \(\overline B\Subset D\).
Set \(D_-=B,D_+=D\). Both materials, complete smooth embedded
one-sided walls, and own exteriors have the connectedness required
by the native assertion; material path connectedness is part of
legal CB. The same \(k,d,p\), outgoing fields, and complete FF4
normalization are exactly the native ones. Its entire-outer-wall
conclusion contradicts (NA) on the actual known \(D\).
Thus the fiber is \(\{D\}\).

The point in (NA) need not be fixed in advance, and its location
does not enter any neighborhood threshold. This is the inherited
a19 NA-point interface in the correct inner/outer order.
No HNS, Malgrange proof, unknown-inner response estimate, extra
illumination, or uniform collar has been substituted for the
accepted assertion. Without (NA), R.5 leaves precisely the smaller
branch; it does not close the analytic-known-wall case.

### A.4 C142 pays W and hence both neighborhood conclusions

Fix exactly the legal reference \(K\) and independently certified
C0–C4 in the statement, with the stated reviewed C142 analytic input.
The internal Part C proves the countable compact-curve cover and
\(\mathcal H^2(Z_K)=0\), polygonal path connectedness of \(O_K\),
and the full compact-fragment conclusion (CF). Its outgoing
estimate C (15) shows that \(O_K\) contains a whole far exterior.
Its only connected component is consequently unbounded. This is
precisely (W) for \(A_0=K\), without asserting that the physical
field has no zeros.

Choose any \(R\) with \(\overline K\subset B_R\), any \(L>R\),
and any \(S\in(R,L)\). Apply Part R with \(A_0=K\) to obtain
the response thresholds and conclusion (R2). Apply A.1 to obtain
the ordinary C1 neighborhood with the same conclusion, since \(K\)
is legal CB. Separately apply A.2 with \(A_0=K\) to obtain the
capacity neighborhood. In each of them A.3 proves singleton fiber
for the known members satisfying (NA). These are the quantifiers
of statement part 4, and the radii are chosen before either actual
\(D\) or arbitrary competitor \(B\).

The derivative-stratum, rank-one restriction, axes, and polygonal
steps are fully internal in Part C; its new weak bridge has no
native fact_id. The holomorphic continuation is the actual same-p
field on its complete product; its full reflection is formed before
either ruling restriction; all complex angles, finite
multiplicities, and the independent whole-layer C4 are retained.
No new reference geometry, no weakened product domain, and no
conclusion for a reference lacking these certificates is supplied.
The C142 quartic small-cut whole-product obstruction keeps its
existing precise scope.

### A.5 Sphere supplies W only through accepted part 3

Fix \(k,a>0,c,d,R\) and the entire P1/P2 stated above.
Part 3 of native fact 788781237016f43a states that the actual
sphere's full complex nonzero exterior is path connected,
unbounded, and contains a complete far exterior. It also retains
the critical/ramified meridional zeros and both axes under exactly
P1/P2. This supplies (W) for \(A_0=B_a(c)\).

For every \(L>R\), Part R now gives (R1)–(R2). For every
\(S\in(R,L)\), Part F and A.1 give their C1 realization.
A.2 supplies the separate accepted capacity alternative
(equivalently its sphere T3 corollary), and A.3 supplies the
NA-point exit at those same thresholds.
No sphere-series or meridional-zero proof is repeated.
The reference sphere is analytic; (NA) is imposed on the actual
known \(D\). All choices are fixed-\(k,a,c,d\) choices, with no
frequency/radius uniformity. The exact-ball all-frequency
C139 result remains its existing historical result.

### A.6 The spectral alternative stays at capacity scope

If additionally \(\lambda_2(A_0)>k^2\), invoke only
part 2 (T2) of native fact 788781237016f43a, with its possibly
smaller \(\varepsilon_{\rm full}(A_0,k,d,R)\).
Its original hypotheses and closed-symmetric-difference capacity
condition are the ones in statement part 6. The native conclusion
is the full singleton fiber without (NA). No new spectral
stability or two-real-directions proof is needed or supplied.

Although Parts F and R provide a different geometric entry,
they have not been used to weaken the spectral theorem's premise.
In particular no \(\lambda_2\)-based singleton assertion is made
for every \(D\) satisfying only (R1), nor for every C1-small image.
For a C142 or sphere reference this spectral alternative requires
the same independently supplied second-eigenvalue condition and
the accepted capacity threshold.

## Status, source credit, and exact remaining scope

This completes the one author-level conditional theorem. The pure
forward part needs no W; the inverse response consumer does.
The new weak-reference and topology interfaces do not claim new
ownership of C043's original-amplitude mass, full binary mask,
entire-gradient or complete-component mechanisms; C137's fixed
single-body outgoing weak-form budget and the standard pullback
method also retain their original credit. C029 already supplied a
particular \(C^3\)-near-\(B_{4/k}\) arbitrary-competitor class.
No first-ever nonball/nonanalytic-neighborhood claim is made.

The separate response and capacity alternatives retain the actual
unit input and the complete hidden/source accounting. General W
for an arbitrary reference, analytic-known-wall closure without an
independent exit, density/genericity, uniform radii, and the full
all-CB/SC target remain outside the assertion. Independent n19 and
b8 reviews apply only to their exact versions and are advice;
none is a verdict on this integration. A later whole native
verification, if allocated by main, must read this complete object.


---

## Gate source-access appendix: verbatim sources and identity metadata only

The complete author statement and the entire author proof above are unchanged. The original author/status/execution headings are preserved as historical text. The current worker assignment alone authorizes the present single whole gate; these source records do not authorize actions. The appended texts expose the exact references already declared in Part C. They introduce no mathematical correction, weakened hypothesis, new reference geometry, module acceptance, or extension of the theorem. The sole direct native predecessors remain 4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, and 788781237016f43a. The C142 analytic input retains its exact original statements and domains.

### Source 1: Complete original internal b8 statement

Author source GM6805d74715ec3663. This is the local statement referenced inside the unchanged Part C; no independent native predecessor is introduced.

Source file: author/sources/b8/STATEMENT.md; exact included UTF-8 bytes 8639; SHA256 874f8a993053894d55ba5ebff00a4e5b1304a973ca98ec3f685a0e36f0ed4ccf.

<!-- BEGIN VERBATIM SOURCE 1 -->
# C142 reference fields: nonseparation and compact component fragments

Execution backend: PHAROS. Author: stage11b, continuation round 8.
Status: **AUTHOR_UNVERIFIED**. This is one complete conditional proof probe.
No fact submission is authorized or made; no new fact_id is claimed.

## Physical setting and the unchanged reference hypotheses

Fix \(k>0\) and \(d\in\mathbb S^2\), chosen before the obstacles, and use
only \(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. For the reference
CB obstacle \(K\), let
\[
 G_K=\mathbb R^3\setminus\overline K,\qquad U_K=p+s_K,
\]
where \(U_K\) is the actual sound-soft total field on the entire connected
\(G_K\), solves \((\Delta+k^2)U_K=0\), and has zero trace on the entire
\(\partial K\). The scattered field \(s_K\) is outgoing. The far-field
normalization remains FF4:
\[
 s_K(r\theta)=\frac{e^{ikr}}{4\pi r}F_K(\theta;d,k)+O(r^{-2}).
\]
In particular the actual scattered field is \(O(|x|^{-1})\) uniformly
at infinity.

The following objects and C0–C4 are reproduced verbatim from §1 of the
fixed C142 TRANSFERABLE_CRITERION.md. References within this reproduced
text to sections of the criterion refer to that original file, archived
in sources/C142/ beside this statement. They do not refer to sections
of the present proof.

---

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

---

## Proposed conclusion

Assume exactly the C0–C4 conditions above, with their independent
certificates. Define the physical complex zero and nonzero sets
\[
 Z_K=\{x\in G_K:U_K(x)=0\},\qquad
 O_K=\{x\in G_K:U_K(x)\ne0\}.
\]

1. \(Z_K\) is relatively closed in \(G_K\) and is contained in a
   countable union of images of \(C^1\) maps from compact real intervals
   into \(\mathbb R^3\). Consequently
   \(\mathcal H^2(Z_K)=0\) and its three-dimensional Lebesgue measure
   is zero. This is a covering assertion, not a claim that the curves
   equal the zero set, that they are locally finite, or that zeros
   are simple.

2. \(O_K\) is open, polygonally path connected, and contains the entire
   exterior of a sufficiently large ball. It therefore has no bounded
   connected component.

3. Let \(M\subset O_K\) be any union of complete connected components
   of \(O_K\). Let \(w\in H^1(\mathbb R^3;\mathbb C)\) have compact
   essential support, vanish almost everywhere in the full material
   \(K\), and satisfy on the **entire** physical exterior \(G_K\)
   \[
       w=\mathbf1_M U_K,\qquad
       \nabla w=\mathbf1_M\nabla U_K
       \quad\text{almost everywhere}.                         \tag{F}
   \]
   Then \(w=0\) as an \(H^1\) element. In particular such a fragment
   cannot have \(\|w\|_{L^2(G_K)}>0\).
   This also covers an element of \(H_0^1(B_R)\), for a fixed enclosing
   ball \(B_R\), extended by zero to \(\mathbb R^3\), when it has
   exactly these material and full-exterior identities.

The proof uses the exact reviewed C142 compact-cut/sliced-common-germ
input as an explicit external reference. Its full statement and the
specialization needed here appear in PROOF.md §1. The new zero-set
interface and polygonal-path argument are proved within this one
candidate; no unverified sibling result is a predecessor.

For any subsequent weak-limit application, complete component selection,
both identities (F), nonzero exterior mass, material-side zero, and
compact support remain inputs to be established in that application.
This proposition supplies none of the capacity convergence or competitor
classification assigned elsewhere. It does not establish C0–C4 for a new
reference geometry or prove general CB uniqueness.


<!-- END VERBATIM SOURCE 1 -->

### Source 2: Complete C142 reviewed criterion

Commit f4788f132341cad3e94de5e98ab789add29b72bb; extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md under the exact archive in author/SOURCE_SCOPE.md. paper_id local-C142; theorem_id T_reference_criterion, with the declared section 2 analytic inputs.

Source file: sources/C142/TRANSFERABLE_CRITERION.md; exact included UTF-8 bytes 19794; SHA256 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.

<!-- BEGIN VERBATIM SOURCE 2 -->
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

<!-- END VERBATIM SOURCE 2 -->

### Source 3: Complete C142 dependency and carrying-source ledger

Same fixed commit and extension_candidate_001/files/math/extension/DEPENDENCIES.md. All historical status and execution text remains historical source metadata.

Source file: sources/C142/DEPENDENCIES.md; exact included UTF-8 bytes 12216; SHA256 784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669.

<!-- BEGIN VERBATIM SOURCE 3 -->
# C142 extension — exact dependencies and source lineage

The new actual-field obstruction and the structural conditional criterion have different dependencies. The actual main acceptance permits entering this extension; it does not accept either extension statement. All referenced bytes are inside the current workspace. LINEAGE.json records measured SHA-256 identities and fixed remote identifiers supplied by the staged manifests; it is not fresh remote authentication.

## E1. Fixed physical outgoing foundation — used by both outputs

Full used statement: for a fixed bounded smooth obstacle with connected exterior, a fixed enclosing sphere and real k>0, the outgoing spherical DtN with multipliers k h_l'(kR)/h_l(kR) is bounded H^(1/2)->H^(-1/2). The variational form integral(grad u.grad conjugate(v)-k^2u conjugate(v)) minus its outer DtN pairing, restricted to zero inner Dirichlet trace H^1 functions, is an isomorphism onto the dual. Hence every inner H^(1/2) datum has a unique outgoing solution, with a fixed H^1 annulus norm bound; its weak inner normal trace is H^(-1/2) with a bounded norm. Smooth data give smooth exterior traces and outgoing O(1/r) asymptotics with derivatives. An outgoing solution with zero complete complex far field vanishes in its connected exterior. No interior nonresonance assumption or uniform inverse over varying obstacles is imposed.

Source: data/c142.refs/C048_P.md, Appendix F, section 2, read completely. paper_id=local-C048, theorem_id=Appendix F section 2, arXiv_id=not applicable. Repository ddd99-debug/single-far-field-root; commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md; SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.

Applicability: section 2 of the extension PROOF independently verifies the quartic obstacle's smooth boundary and connected exterior. The same k is positive real and the particular datum is f=exp(ik d.(s-c)), the signed normalized original scattered field's trace. Equations (1.1)-(1.2) derive the precise norm bounds from the fixed inverse and a collar extension, including the normal sign. The source proves invertibility by a coercive compact perturbation and the strictly positive imaginary flux of every full spherical DtN coefficient, with the Wronskian proving no real positive outgoing denominator vanishes. It does not assume an eigenvalue exclusion. Its separate confocal-design theorem and any freely designed source constructions are not used.

## E2. New direct derivations — obstruction only

Sections 2-7 of extension/PROOF.md give the full new argument: exact geometric calibration; the two actual physical layer kernels (3.7)-(3.8); the common disk |w|<=1/48 on ||omega||<2 and |Psi|<=5a; both source Sobolev bounds; legitimate far-germ identity; two-real-parameter wall complexification; the exact fourth-order curve with all finite branch points; the chosen holomorphic fourth root on Re z>rho; and the exact phase-product contradiction.

No compact-cut curve theorem, separated angular or radial equation, A/B commutation, entire-Q linear growth, ellipsoid uniqueness, numerical search, first-order shape derivative or finite-mode truncation carries this obstruction. The curve is obtained directly from the exact quartic wall. The elementary complex tools used are the holomorphic implicit and identity theorems, a holomorphic logarithm of a nonvanishing function on a simply connected half-plane, and uniform kernel differentiation. Their required hypotheses are proved where applied. The two physical layer sources are those of this one actual solution; no extra source norm or incidence is supplied.

## E3. Compact-cut analytic curve theorem — criterion only

Full used statement: a closed connected pure one-dimensional analytic subset C of C_mu x (C_z\[-1,1]) whose radial coordinate is bounded over every bounded mu disk, and which obeys |Im(q(mu-1)z)|<=L(1+|mu|) with q>0, r0>=4, L>=q r0, has constant z if it contains a point with real z>1. No proper projection, global finite sheet count, graph hypothesis, endpoint removability or field trace on the segment is assumed. The compact comparison retains the coordinate values of all added segment ends. The proof uses the tanh comparison, the floored upper-semicontinuous subharmonic fiber envelope, and an attained maximum.

Source: data/c142.refs/C140_PROOF.md Lemmas 5.1-5.2, full carrying proof already read; paper_id=local-C140, theorem_id=Lemmas 5.1-5.2, arXiv_id=not applicable. Commit c7189317c2cfe897a3077d80c41489dd2d02114f; path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md; SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0. The full proof is also reconstructed in frozen C142 PROOF.md Lemma 6.1.

Applicability: C2 and the explicit same-line restrictions C3 in TRANSFERABLE_CRITERION.md pay both radial boundedness and the precise phase inequality. Positive cut scale is handled by explicit rescaling; zero cut scale is handled by restriction to a positive artificial cut below the given germ. No C140 axial far-field estimate is imported into the quartic problem or into a new reference class.

## E4. Local analytic branches and actual wall/material closure — criterion only

Full used analytic-set statement: a proper common holomorphic zero set in a complex surface has a closed pure curve part and isolated points; at every point it has finitely many parametrized nonconstant analytic branches after finite power substitutions. Its connected curve components are closed analytic. This follows from a transverse root polynomial, removal of repeated factors over meromorphic germs, finite local monodromy and bounded-root removal. It is not a global sheet-count theorem.

Full physical facts used: zero Dirichlet and Neumann traces on an open smooth actual wall patch give a distributional zero extension solving Helmholtz; interior elliptic regularity and the harmonic lift imply analytic zero continuation. Consequently actual nonzero-Neumann points are dense. A regular analytic zero surface containing a smooth same-dimensional wall agrees with it locally. A compact full boundary contained in a connected reference surface is all that surface by the tangent-space inverse function theorem and open/closed image; connected known inside and outside, boundedness and nonemptiness then select the material.

Source: data/c142.refs/C139_PROOF.md sections 2.2-2.5 and 3-6, read for these precise uses; paper_id=local-C139, theorem_id=those sections, arXiv_id=not applicable. Commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/PROOF.md; SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. Current C142 PROOF.md sections 6-8 reconstruct the required versions. The criterion proves accessibility for a compact planar exceptional set, two-parameter complexification and both ruling arguments explicitly; these are not supplied by a historical verdict alone.

## E5. Accepted ellipsoid example and structural extraction

Frozen local source results/c142/PROOF.md, SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353; paper_id=local-C142-main; theorem_id=Lemmas 5.2, 6.1-6.2, 7.1-7.3, 8.1 and Proposition 8.2, plus sections 1-5 and 9 for their hypothesis certificates; arXiv_id=not applicable. Exact dependencies source results/c142/DEPENDENCIES.md has SHA-256 977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f. Full main theorem and original hypotheses remain unchanged in its own STATEMENT.md and PROOF.md.

The criterion uses these exact complete interfaces: actual single-valued Helmholtz continuation off the focal set; all-Q linear-exponential outgoing amplitudes and retained phase corrections; common-curve rigidity; accessible-wall comparison restricted to the unbounded component; the complete current-coordinate two-layer energy exclusion; and containment-before-material closure. TRANSFERABLE_CRITERION.md restates the interfaces and proves the conditional implication. It explicitly separates the whole-layer certificate from local wall rigidity. A/B exact commutation, bandwidth, separated radial construction and full spectral tails certify the ellipsoid hypotheses; they are not axioms of the abstract criterion.

The main accepted statement is T_ell: any positive ellipsoid axes, any original real k>0 and real unit d, and any TASK-defined smooth CB competitor, with equality of the complete complex far field for that same coefficient-one plane, imply equality of obstacles. Strict triaxial and oblate are its new coverage; sphere and prolate have the exact historical C139/C141 scope. General two-nonellipsoid CB remains unresolved. None of this turns the new criterion into an unconditional nonellipsoid theorem.

## E6. Author inputs, exact defect and correction

The authoritative extension selection and proposed countertest are the exact current user instruction preserved in INPUT_PROMPT.md, plus INPUT_FOLLOWUPS.md. The original fixed task and upgrade are data/c142.md and data/c142.refs/{TASK.md,UPGRADE_10H.md,START_AUTHORIZATION.md}; their exact bytes/hashes and staged remote bindings are retained in LINEAGE.json. UPGRADE_10H sections 4.1-4.2 authorize a single probe only after the main gate. data/c142.refs/MATH_NOTE.md remains a candidate note, not an accepted premise.

The coordinator Green note 001, SHA-256 6fa7478c3e4e3177c2e4fb81e03a4f11d08f759d206fa3ec4474a7454bef34a1, is author research about the ellipsoid Green interface. The extension kernels are rederived directly for x=c+a O z omega and bounded complex angles, with actual quartic sources. No ellipsoid recurrence is imported.

New data/c142.refs/COORDINATOR_EXTENSION_BOUND_002.md and its separate _ERRATUM.md are read and hashed without modification. The exact finite-angle budget is verified by differentiation in PROOF equation (6.5). The raw note's initial exponent i*q*a*z*(mu-1) has an extra a; the same note's parenthetical correction and the separate erratum specify i*q*z*(mu-1), q=ka. The extension uses only that dimensionally and algebraically correct phase, derived from the original plane. Our S is minus the normalized scattered field, whereas note 002's S is the scattered field: our H=P-S has positive right sides in (7.1), while H=P+S has two negative right sides. Either exact convention has product one. This is a sign convention, not a second physical problem.

No new source note, acceptance label, model consensus or backend launch metadata replaces a proof step. No path bound is promoted to a localized pole theorem.

## E7. Main acceptance versus extension review

Read records: results/c142/ACCEPTANCE.json, EXTENSION_GATE.json, review_001/ACTUAL_RESPONSE.json, REQUEST.json, REQUEST_BINDING.json, NATIVE_REQUEST_BINDING.json, NATIVE_RETURN_BINDING.json, NATIVE_VERIFICATION.json, FINAL_PACKET_BINDING.json and their source provisions. The main actual response says correct, with empty critical_errors and gaps. It is bound to request SHA-256 cc65e22c5894f42b836b9cd534ecc59fed58dbc4a9c3a9e96f552adfba3e7fba, actual-response SHA-256 caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421, native-verification SHA-256 777106a1c1534817a6d7dfd5565b0a77fb9bde1c45511a22f9d3dc8989539313, and native run 20261015T174455Z_bf98fee39a42. The request contains the frozen main proof verbatim. Its native prompt binding reports Windows-newline equivalence, not exact logical byte equality. Backend attestation is UNKNOWN; external launcher paths are recorded metadata and are not read by this author.

The extension has no independent response yet. BINDING_CHECK.json checks local bytes and request/return linkage; it is not a proof verifier. REVIEW_READY.json will freeze this extension for the coordinator's distinct native review with independent_acceptance=false. The sole author dispatches no roles, verifier, Horizon or publication.

<!-- END VERBATIM SOURCE 3 -->

### Source 4: C140 exact radial-domain definition

Verbatim source lines 153–157, commit c7189317c2cfe897a3077d80c41489dd2d02114f; original entire source SHA256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.

Source file: sources/C140/PROOF.md; exact included UTF-8 bytes 207; SHA256 80cdf5b3af714f64bb832b151a82574bdc39b28c1ec749d80a08c4479014455e.

<!-- BEGIN VERBATIM SOURCE 4 -->
## 2. Outgoing radial construction and combined monodromy

Set Omega=C\[-1,1]. This complex radial domain differs from the physical
focal segment. Its fundamental loop surrounds both regular singularities.


<!-- END VERBATIM SOURCE 4 -->

### Source 5: C140 complete Lemmas 5.1–5.2

Verbatim source lines 465–591 from that same fixed C140 source; paper_id local-C140; theorem_id Lemmas 5.1–5.2. This exposes the already declared carrying source, without adding a new hypothesis or conclusion.

Source file: sources/C140/PROOF.md; exact included UTF-8 bytes 6185; SHA256 445f8a46a4c6f15d53dcc3d2513aac5dbeeeefe4632a4b09630282d3edb8a4b6.

<!-- BEGIN VERBATIM SOURCE 5 -->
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


<!-- END VERBATIM SOURCE 5 -->

### Source 6: C139 complete local analytic-set construction

Verbatim section 2.2, source lines 88–95; commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; entire source SHA256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a; paper_id local-C139.

Source file: sources/C139/PROOF.md; exact included UTF-8 bytes 1971; SHA256 f6834cc05b5f855a373a40a17931cd413289d726a55fc02de6d83e00fbbe62c6.

<!-- BEGIN VERBATIM SOURCE 6 -->
### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.


<!-- END VERBATIM SOURCE 6 -->

### Source 7: C139 exact envelope and planar Liouville source

Verbatim section 2.5, source lines 129–145, from that same fixed source. It is included for the explicit reference made inside C140 Lemma 5.2; the current proof does not acquire new sphere premises from this appendix.

Source file: sources/C139/PROOF.md; exact included UTF-8 bytes 2475; SHA256 fa7259e35050528aadb53740c27dcb30013dae9eac802e850f6e4bec5c254ef6.

<!-- BEGIN VERBATIM SOURCE 7 -->
### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.


<!-- END VERBATIM SOURCE 7 -->

### Source 8: Original C142 ACTUAL_RESPONSE

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/ACTUAL_RESPONSE.json; exact included UTF-8 bytes 3015; SHA256 f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3.

<!-- BEGIN VERBATIM SOURCE 8 -->
{
  "verification_report": {
    "summary": "Both extension claims were checked separately, in the submitted mathematical order, and no critical error or gap was found.\n\nT_quartic_product is proved for every fixed a>0, real c, real orthogonal O, real k>0, real unit d, epsilon in (0,1], and 0<R<rho_epsilon. The geometry establishes a bounded nonempty strictly convex real analytic obstacle with connected smooth full boundary, connected exterior, and unequal axial and diagonal radii excluding an ellipsoid. The fixed outgoing foundation and collar lift bound the two actual physical traces. The signed normalization V=-exp(-ik d.c)u^s, q=ka, exterior double-layer-minus-single-layer formula, physical normals and surface factors are consistent. The common square-root branch gives holomorphic source kernels with the required Sobolev bounds; conjugation supplies both amplitude estimates on the same connected angular neighborhood. Far-exterior identity legitimately identifies these germs with hypothetical H and its full reflection. Two real wall parameters give the common complex wall before restriction to the ruling. The nonzero fourth-order coefficient, four simple branch zeros and order-four pole are correct. The right-half-plane logarithm carries the local common-zero germ to the positive tail, where |Lambda|<=1. There the exact original phases give A A^sharp=1, contradicting |A A^sharp|<=C_epsilon^2/z^2. The full-ray maximum |Lambda|^4=1/2+1/(8epsilon), attained at z=sqrt(2), and the stated Hermitian angular norm bound are correct.\n\nT_reference_criterion is proved conditionally under C0-C4. The full phase and all-Q amplitude hypotheses supply precisely the bounded-radius and phase estimates required on both legal ruling lines. The compact-cut carrying proof retains all segment ends and treats ramification without assuming proper projection. Actual field comparison is confined to the infinity-accessible fluid component. Dense nonzero-Neumann points, two-parameter wall complexification and both rulings reduce accessible patches to whole coordinate layers. C4 is invoked only after that reduction and remains an independent whole-layer exclusion. Positive distance from the exceptional set then closes the entire connected boundary, and the material argument gives D=K. The separate ellipsoid energy certificate and spherical threshold are consistent with their supplied carrying proofs.\n\nThe required local C048, C139, C140 and C142 carrying texts were read and their supplied hashes matched. The preserved author-note scale typo is explicitly corrected and is not used in the proof. This verdict concerns only these two extension claims: it does not re-adjudicate frozen T_ell, establish quartic single-incidence uniqueness or nonuniqueness, locate a singularity, exclude alternative continuation domains, or assert uniform source or inverse bounds as epsilon tends to zero.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

<!-- END VERBATIM SOURCE 8 -->

### Source 9: Original C142 NATIVE_VERIFICATION

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/NATIVE_VERIFICATION.json; exact included UTF-8 bytes 3013; SHA256 e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde.

<!-- BEGIN VERBATIM SOURCE 9 -->
{
  "verification_report": {
    "summary": "Both extension claims were checked separately, in the submitted mathematical order, and no critical error or gap was found.\n\nT_quartic_product is proved for every fixed a>0, real c, real orthogonal O, real k>0, real unit d, epsilon in (0,1], and 0<R<rho_epsilon. The geometry establishes a bounded nonempty strictly convex real analytic obstacle with connected smooth full boundary, connected exterior, and unequal axial and diagonal radii excluding an ellipsoid. The fixed outgoing foundation and collar lift bound the two actual physical traces. The signed normalization V=-exp(-ik d.c)u^s, q=ka, exterior double-layer-minus-single-layer formula, physical normals and surface factors are consistent. The common square-root branch gives holomorphic source kernels with the required Sobolev bounds; conjugation supplies both amplitude estimates on the same connected angular neighborhood. Far-exterior identity legitimately identifies these germs with hypothetical H and its full reflection. Two real wall parameters give the common complex wall before restriction to the ruling. The nonzero fourth-order coefficient, four simple branch zeros and order-four pole are correct. The right-half-plane logarithm carries the local common-zero germ to the positive tail, where |Lambda|<=1. There the exact original phases give A A^sharp=1, contradicting |A A^sharp|<=C_epsilon^2/z^2. The full-ray maximum |Lambda|^4=1/2+1/(8epsilon), attained at z=sqrt(2), and the stated Hermitian angular norm bound are correct.\n\nT_reference_criterion is proved conditionally under C0-C4. The full phase and all-Q amplitude hypotheses supply precisely the bounded-radius and phase estimates required on both legal ruling lines. The compact-cut carrying proof retains all segment ends and treats ramification without assuming proper projection. Actual field comparison is confined to the infinity-accessible fluid component. Dense nonzero-Neumann points, two-parameter wall complexification and both rulings reduce accessible patches to whole coordinate layers. C4 is invoked only after that reduction and remains an independent whole-layer exclusion. Positive distance from the exceptional set then closes the entire connected boundary, and the material argument gives D=K. The separate ellipsoid energy certificate and spherical threshold are consistent with their supplied carrying proofs.\n\nThe required local C048, C139, C140 and C142 carrying texts were read and their supplied hashes matched. The preserved author-note scale typo is explicitly corrected and is not used in the proof. This verdict concerns only these two extension claims: it does not re-adjudicate frozen T_ell, establish quartic single-incidence uniqueness or nonuniqueness, locate a singularity, exclude alternative continuation domains, or assert uniform source or inverse bounds as epsilon tends to zero.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
<!-- END VERBATIM SOURCE 9 -->

### Source 10: Original C142 FINAL_PACKET_BINDING

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/FINAL_PACKET_BINDING.json; exact included UTF-8 bytes 1889; SHA256 0f1cb63f9cec0334e0ff15eb380c15442d914ead05a6023da18afe73a78d3fae.

<!-- BEGIN VERBATIM SOURCE 10 -->
{
  "at": "2026-10-15T18:39:41.797294+00:00",
  "request_sha256": "2893a792ac8788c7c5e90ed965230dbcd76eb2880cf435d72afa7f477f6ec55f",
  "verdict": "correct",
  "critical_errors": [],
  "gaps": [],
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 3369,
      "sha256": "8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5",
      "current_sha256": "8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5",
      "unchanged": true
    },
    {
      "file": "PROOF.md",
      "bytes": 23650,
      "sha256": "9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831",
      "current_sha256": "9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 12216,
      "sha256": "784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669",
      "current_sha256": "784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669",
      "unchanged": true
    },
    {
      "file": "TRANSFERABLE_CRITERION.md",
      "bytes": 19794,
      "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
      "current_sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
      "unchanged": true
    },
    {
      "file": "ACTUAL_FIELD_AND_SCOPE.md",
      "bytes": 4254,
      "sha256": "214fd542ac57ae819c5fc1d77e8e1aa72f208216f066d075d7c9dd9b168d77b5",
      "current_sha256": "214fd542ac57ae819c5fc1d77e8e1aa72f208216f066d075d7c9dd9b168d77b5",
      "unchanged": true
    },
    {
      "file": "SOURCE_COUNTERCHECKS.md",
      "bytes": 6678,
      "sha256": "704ead077af57afc88effafbb866d6ced31692958ba69f5811c5193845ad9861",
      "current_sha256": "704ead077af57afc88effafbb866d6ced31692958ba69f5811c5193845ad9861",
      "unchanged": true
    }
  ]
}

<!-- END VERBATIM SOURCE 10 -->

### Source 11: Original C142 NATIVE_RETURN_BINDING

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/NATIVE_RETURN_BINDING.json; exact included UTF-8 bytes 401; SHA256 5f196707aa373e5369133152aee50bc2cf2b01509c370e6d21eb08149b68db57.

<!-- BEGIN VERBATIM SOURCE 11 -->
{
  "at": "2026-10-15T18:38:34.356751+00:00",
  "native_run_id": "20261015T183053Z_461eca6eceb8",
  "native_verification_sha256": "e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde",
  "request_sha256": "2893a792ac8788c7c5e90ed965230dbcd76eb2880cf435d72afa7f477f6ec55f",
  "verdict": "correct",
  "actual_native_return": true,
  "HTTP_used": false,
  "semantic_match": true
}

<!-- END VERBATIM SOURCE 11 -->

## intuition
The fixed exterior weak form gives full physical zero-extension H1 and material-volume continuity using only C1 maps. Under the separate reference condition W, confinement, unnormalized mass, complete binary masks and all gradient components exclude every nonempty known-side filled region. Exact native N/X exhaustion and inherited whole-outer analyticity give the stated NA-point fiber result. The unchanged internal C142 proof supplies W; sphere and capacity alternatives retain only their accepted scopes.
