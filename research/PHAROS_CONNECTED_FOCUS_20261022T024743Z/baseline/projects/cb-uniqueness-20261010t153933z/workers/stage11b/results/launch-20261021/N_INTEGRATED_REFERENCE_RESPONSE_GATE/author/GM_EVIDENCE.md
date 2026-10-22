# One complete AUTHOR_UNVERIFIED reference-to-actual-neighborhood theorem

Worker stage11a, round20. Execution backend: PHAROS.
No fact_submit or fragment submission is authorized or made.
Native inputs retain their exact scopes; b8/n19/a19 remain internal author mathematics.
The complete author text and literal diffs follow. All prior GMs and sources remain unchanged.

---

## Complete STATEMENT.md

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

---

## Complete PROOF.md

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

## Complete RESULT.md

# Result: one complete reference-to-response neighborhood consumer

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated author theorem.**
Native fact submissions: **0**. Route worth continuing: **yes**.

The assignment is completed as one theorem, with its assumptions
separated and all required author-level mathematics internal.

For every fixed smooth admissible reference, the pure forward
part proves actual same-p zero-extension continuity in full
\(H^1(B_L)\) and material-volume continuity under smooth ambient
diffeomorphisms sufficiently small in C1 and fixed outside
\(B_S\), \(R<S<L\). This part has **no W or nonzero-set hypothesis**.
The full outgoing load and inverse are retained. Fixed-function
strong continuity of composition returns the pullback estimate
to physical coordinates; neither higher map derivative bounds
nor an Eulerian linear rate is asserted.

Under the independent W condition, a sufficiently small joint
actual response/material-volume neighborhood of the known legal
\(D\) forces every distinct same-FF4 legal CB competitor \(B\)
strictly inside \(D\), with the complete \(O_D\) empty.
The competitor has no initial budget. The proof propagates error
from the prescribed input ball before confining competitors,
then retains the full hidden restriction, original-amplitude
mass, material error, binary mask, all gradient components, and
quotients on complete nonzero components.

The forward part realizes that criterion in an ordinary C1
neighborhood when the reference is itself legal CB.
The accepted 788781 capacity neighborhood remains a separate
alternative, with its exact closed-symmetric-difference condition.
No inference from a thin or C1-small wall layer to small capacity
is made.

In either neighborhood, one genuinely nonanalytic point of the
actual known embedded wall yields singleton full FF4 fiber by
the first whole-outer-wall conclusion of accepted 9777, with
inner \(B\), outer \(D\). Critical zeros are included. Without
that condition the smaller competitor remains a logical
possibility. The independent lambda2 alternative is stated
only at its already accepted capacity scope.

The complete 509-line b8 C142 proof and exact C0–C4 are included
unchanged. That internal argument supplies W and hence the
response, C1, and capacity applications. The sphere application
supplies W only through accepted 788781 part 3 under its exact
P1/P2. Neither input is automatic for arbitrary references.

## What is new in this integration

The new explicit interface is a pure forward continuity theorem
without W, together with its full proof and a hypothesis audit,
followed by the independently W-based inverse consumer.
C142 is then connected to the actual ordinary shape neighborhood
as well as the separate capacity neighborhood.
The n19 and b8 propositions remain internal author arguments,
not invented accepted predecessors.

The full direct native list is:
4cd51a75ed22d09d, e069ec44db95bf21,
9777c4cd61c4e2fd, 788781237016f43a.
C043 owns the mass/mask/gradient/component mechanism; C137 and
standard forward analysis own the weak-form pullback method;
the NA-point exit is inherited. C029 already had a specific
C3-near-\(B_{4/k}\) arbitrary-competitor class. No world-first
nonball/nonanalytic-neighborhood assertion is made.

## Audit and independent status

The author self-audit found no unresolved carrying gap in the
assembled theorem. This is not a verifier verdict.
The complete sub58 n19 review was read after it became available;
it found no carrying gap at its exact five-file scope.
Its two wording clarifications are implemented explicitly:
the annulus estimate controls the full ambient gradient,
and the difference identity is derived from equality on E and
the complete hidden decomposition.
Sub56's completed b8 and old a18 integration reviews were also
read and retain only their exact earlier scopes.
No independent review of this new assembled packet is claimed.

The completed primary prior-scope report was read before
publication. Its limited literature search supplies no worldwide
novelty claim. It preserves the positive C029/C043/C137/C139
cases and distinguishes the two-controlled-candidate
Stefanov–Uhlmann and HNS comparison classes from the present
arbitrary-competitor quantifier. Those papers are not new
logical premises of this proof.

All required files are under
results/launch-20261021/N_INTEGRATED_REFERENCE_RESPONSE_CONSUMER/.
SOURCE_SCOPE.md distinguishes direct facts, internal author
arguments, historical inputs, and advisory reviews.
CHANGE_NOTE.md explains every substantive integration change.
EXACT_DIFF.md provides unabridged literal differences, and the
source bindings and SHA256SUMS record exact recovery and reuse.
The original GMs and available original files are unchanged.

General analytic-known-wall closure, arbitrary-reference W,
density/genericity, frequency-uniform radii, new physical
constructions, and the all-CB/SC target are not established.
No fact_submit or separate fragment submission is made.
Main's next step is one whole reading and, only if later allocated,
one whole native gate of this integrated object.

---

## Complete SOURCE_SCOPE.md

# Source scope, internal proof obligations, and review boundary

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** The deliverable is one complete conditional
reference-to-neighborhood theorem, not an accepted fact or a general
CB theorem. No fact_submit is authorized or performed.

Paths beginning sources/ are relative to this packet. Other paths
named below are project-relative. Historical status sentences in
verbatim source snapshots describe their own original versions.
They do not describe current authorization or make an author
module a native predecessor.

## Exact direct native inputs

| Fact | Use here | Scope retained |
| --- | --- | --- |
| 4cd51a75ed22d09d | Part 1 gives the complete nonempty known-side \(H^1_0(O_D)\) restriction, nonzero actual field, and variational identity. Part 6 supplies the full hidden-fluid decomposition. | Rough or infinitely disconnected filled regions are allowed. No unknown-response bound, source deletion, or nonresonance is added. The identity \(u_D-u_B=w_D-w_B\) is derived explicitly in R.2 from this decomposition and equality on \(E\); it is not called a verbatim native displayed formula. |
| e069ec44db95bf21 | Parts 1–3 give equality on the common unbounded exterior, the exposed X sector, and original CB strict N/X exhaustion. | No equality is extended to hidden fluid. No fourth contact branch or replaced obstacle is introduced. |
| 9777c4cd61c4e2fd | Only the first whole-outer-wall assertion of conclusion 1, applied with inner \(B\), outer \(D\). | Entire-wall analyticity includes critical zeros. Later lifting, divisor, jet-source and radiation results are unused. No new HNS or Malgrange proof. |
| 788781237016f43a | T1 is the separate exact closed-symmetric-difference capacity alternative; T2 is the independent capacity-only spectral alternative; T3 supplies sphere W at exact P1/P2. Its proof §1.2 also supplies historical context for the fully reconstructed static outgoing form. | Its capacity premise is never replaced by the response criterion or by C1 smallness. The sphere premises and fixed-\(k,a\) quantifiers are unchanged. Its Mosco argument is not used in Part F. |

The complete native statements were retrieved. The full statements
of 4cd, e069 and 788781, and the complete assumptions and first
conclusion of 9777, were read at the needed scopes. Some initial
combined output was truncated; the needed statement portions were
then read separately before use. Exact JSON string snapshots,
including predecessor lists, are preserved in sources/native/.
The old candidate headers in frozen accepted statements do not
override their fact-graph identity.

Only proof §1.2 was read from the accepted 788781 proof in this
round; its complete excerpt is saved separately. Fetching its full
proof object does not imply a new reading of its remaining capacity,
spectral, sphere, or source-appendix proof. The complete static form,
positive imaginary multipliers, connected-exterior inverse, and
original load appear in that excerpt. All steps needed for the
new C1 implication are written internally in Part F.

## Author-level inputs actually incorporated

**n19.** The full five files STATEMENT/PROOF/RESULT/SOURCE_SCOPE/
CHANGE_NOTE and the complete 20261021T183341Z report were read.
All five original files are copied unchanged in sources/n19/.
The fixed identities are:

| File | SHA-256 |
| --- | --- |
| STATEMENT.md | ed4ed3cc92592778a10db9613a356a4e3ee63e92245fbb046fb2cfbaca6e6cbf |
| PROOF.md | 3b87b530be19786cf03fba96d5bc24b97ee044516dec96079f1e6879f8592423 |
| RESULT.md | 32c55f3b6d8cb6483a5f96b0d2fcaab459c2aa25f397ffeeed59ce591c4b27b1 |
| SOURCE_SCOPE.md | 95a64fefed4d90937813d48c3f02e9a81227a78cdcf2d2537bb74155f7cec8ab |
| CHANGE_NOTE.md | 93a6fb80f26a5603e4dc191d4397959f946ff1b7ef6ed4799a742ee2e4a12b88 |

Its GM is 0980325b7ca3aa84. This remains AUTHOR_UNVERIFIED.
Part F contains the complete form/pullback/composition/volume proof
of its §6, now independently stated without W. Part R contains
its complete §§1–5 argument under the exact response/volume inputs.
Part A supplies the map consumer and sphere application that
completed n19's §6–7, and integrates C142 and the capacity alternative.
Nothing is cited as a native result merely because n19 wrote it.

The precise changes within those proof blocks are exposed in
EXACT_DIFF.md: local heading/reference scoping; a full ambient
gradient trace in R (5); and an explicit derivation/attribution
clarification of R (15). No response, volume, or competitor
hypothesis has been silently weakened. The major logical extraction
is the separately quantified W-free forward part. Its proof F.5
checks every hypothesis used. No step of F.1–F.4 uses W or a
nonzero-set condition, although n19's original statement put that
module in a W-based theorem context.

**a19.** The complete saved statement, proof, result, source scope
and change note were read. The old directory named in the local
notes was absent in this workspace snapshot. Rather than alter or
invent an old packet, the complete evidence from GM bc8c93b4005bab39
was retrieved and copied into sources/a19/. Delimiter and terminal
newline recovery was checked against the recorded hashes:

- STATEMENT.md: 7c32b11382fd5c176929c8cc9f01f3c16052e27bf6a32d9a1d3bbaef03dbebdc
- PROOF.md: d9ad9d89dabab21f638a1603e25efd0a9e147b83e5f575e47f7841934b2afd2f
- EXACT_DIFF.md: 6dc254a52876b1972d850ab05653a9c914ff6db532fd443ac9385fcbc8574a25

The old GM and all existing old packets are unchanged. This is
source recovery into the new packet, not an edit to their originals.
The a19 direct NA-point argument is retained in R.5/A.3 with exactly
the same physical assumptions and correct inner/outer labels.

**b8.** GM 6805d74715ec3663 supplies all four original author files.
The entire 509-line PROOF.md also appears inside a19; those two
recoveries match exactly. Part C embeds it byte for byte.
The original S/P/RESULT/SOURCE_SCOPE copies have the independent
sub56 review's hashes:

| File | SHA-256 |
| --- | --- |
| STATEMENT.md | 874f8a993053894d55ba5ebff00a4e5b1304a973ca98ec3f685a0e36f0ed4ccf |
| PROOF.md | e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57 |
| RESULT.md | 967a466008be1f1be0fb0c9eaf73efc59b5e399ed0469eb87b5afbed8a0c465f |
| SOURCE_SCOPE.md | d084f2da8ab0dfc103c19ef7a31471b753df73dc54a359bd45fdf41952436688 |

The full b8 proof and statement were reread, including the exact
analytic input, two-parameter complexification, both legitimate
rulings, critical derivative ranks, rank-one restrictions, axes,
countable compact-curve cover, polygonal argument, and complete
compact-fragment consumer. Its own notation and numbering are
explicitly local. In particular its \(W\) is a holomorphic
function; the weak-reference condition (W) is a separate proposition.
This internal bridge has no accepted native fact_id.

## Original C142 analytic source and exact sphere scope

The C142 input is the original reviewed TRANSFERABLE_CRITERION.md,
not an inferred consequence of a title or of smooth forward
solvability. Its fixed identity is:

    commit: f4788f132341cad3e94de5e98ab789add29b72bb
    archive:
    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/
    criterion:
    extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
    original review:
    final_001/files/math/extension/review_001/
    paper_id: local-C142
    theorem_id: T_reference_criterion, §2 compact-cut and local
                complex-surface analytic-set input; §3 sliced-germ use
    arXiv: not applicable

Its 151 lines were reread from an exact copy recovered from that
fixed commit in the project's read-only historical mirror.
All four original review/binding files were recovered without
changing their bytes and read. Their original return run is
20261015T183053Z_461eca6eceb8, with correct, no critical errors
or gaps. Their scope is the original conditional criterion and
specified quartic product-extension result, not the new weak bridge
or present integrated theorem.

Criterion SHA-256:
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
Original ACTUAL_RESPONSE SHA-256:
f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3.
Original NATIVE_VERIFICATION SHA-256:
e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde.

The complete 45-line C0–C4 block is byte-identical to criterion
lines 7–51. The full compact-cut and local complex-surface
analytic-set statements are retained in the new statement and,
without alteration, in Part C §1. That proof spells out their
actual same-line applicability and rescaling. The C140/C139
carrying identities remain in that block; their long proofs were
not reread in this round and are imported only through the
declared reviewed C142 input. No new reference certificate is
manufactured, and the original quartic obstruction is not widened.

The sphere definitions, complete all-mode series, and P1/P2
analytic premises are copied exactly from a19. Their native
consumer is solely 788781 part 3: path connectedness/unboundedness
of the full complex nonzero exterior and hence W. The positive-radius
germ law retains ramification and both axes; no center-location,
competitor-wall, or frequency-uniform restriction is inserted.
C139's exact-ball all-frequency uniqueness retains its original
attribution. No fresh sphere-series, meridional-zero, or physical
reference construction was undertaken.

EXTERNAL_REFS.json retains the existing C142 logical external
metadata. Kirsch, HNS, and Malgrange are attribution/context here,
not new unverified black-box premises. No external mathematical
result was newly found or used from an internet search in this round.

## Independent readings actually available before publication

All the following complete reports were read and copied into
sources/reading/. Their advisory scope is kept separate from
native correctness.

| Report | Completed scope and effect |
| --- | --- |
| control/launch-20261021/N_RESPONSE_TOPOLOGY_INDEPENDENT_REVIEW.md | sub58 read all five exact n19 files, including all 730 proof lines and the full report, with matching before/after hashes. No carrying gap found. Its two optional wording clarifications are incorporated. It expressly did not review this new integration. |
| control/launch-20261021/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md | sub56's completed entire b8 review, with exact 509-line proof and source bindings. No carrying gap found under precisely C0–C4. The current unchanged internal block preserves its byte scope. |
| control/launch-20261021/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md | sub56's complete old a18 NA-patch integration reading and exact reuse of the full b8 proof. Its recovery of the 9777 NA-point interface is reflected in the preserved a19 revision. It is not a review of a19's later bytes or the present theorem. |
| control/launch-20261021/N_CAPACITY_VS_SHAPE_TOPOLOGY_SCOPE.md | sub58's completed scope card: the closed-difference capacity premise does not automatically follow from ordinary C1 perturbation; C137's weak-form coefficients use first derivatives, but the Eulerian zero-extension step needs its own proof. This card predates its later full n19 review. |
| literature/notes/N_one_known_shape_neighborhood_prior_scope_20261021.md | sub56's completed primary prior-scope comparison was read before final publication. Its finite search did not verify a public theorem with all of the proposed mixed quantifiers. This is not a worldwide novelty or absence claim. The older positive cases below must be deducted. |

The n19 independent review was absent at the first read, then became
available and was read in full before publication; its status is
therefore completed, not pending. The separate prior-scope note was
also found and fully read before publication. Neither one's source
reading credit transfers to this worker as a fresh primary-paper
reading. There is no independent review of the newly assembled
theorem, only the author self-audit and the listed prior scopes.

The prior-scope note compares the actual Stefanov–Uhlmann 2004
common-envelope theorem, which controls both candidates, and HNS2013's
two nowhere-analytic-wall comparison class. Those scoped source
statements are not used as premises of this theorem and do not
supply its one-known-body/arbitrary-competitor quantifier.
This worker did not duplicate that literature search or reread
those papers.

## Attribution and deductions from older positive results

| Source | Existing contribution retained |
| --- | --- |
| C043 phase031/032 | Known-side confinement, original-amplitude mass, binary mask, complete gradient and complete nonzero-component mechanism. Its absolute-capacity and monotone-limit scopes are not relabeled as new. |
| C084 and accepted 4cd | Complete filled geometry and all hidden-fluid accounting. |
| C137 packet002 | Single-body complete outgoing inverse, fixed unit-p load, and first-derivative weak-form pullback. Its complete two-controlled-wall/shell-source theorem keeps its original C4 conditions, full kernel, and both source errors. |
| C029 | Whole-exterior nonvanishing/second-spectrum criterion and a specific C3-near-\(B_{4/k}\) class against arbitrary competitors, including nonball and possibly nonanalytic walls. |
| C139 | Exact-ball all-frequency result and the full P1/P2 source. |
| C142 | Exact independently certified analytic reference criterion; no automatic openness under smooth shape perturbation. |
| stage11b8 | Internal full-zero-set to weak-reference bridge, still author-unverified. |
| stage11n19 | Internal complete response/material criterion and independent C1 forward proof, still author-unverified. |
| stage11a19 and native 9777 | Correctly scoped inherited NA-point exit; not a new outer-wall theorem. |

The positive increment claimed here is the complete conditional
interface from reference data to actual response/ordinary C1
neighborhoods, with the pure forward part explicitly independent
of W and with arbitrary legal competitors in the inverse part.
It is not a first nonball, nonanalytic, near-ball, or arbitrary-
competitor result. General analytic-known-wall closure and
arbitrary-reference W remain outside the statement. No radius
uniform in frequency/size, density/genericity assertion, or
all-CB/SC result is claimed.

## Execution and preservation

Only this new result directory, own local memory, the one authorized
complete shared proof_attempt, and the mandatory timestamped
worker_report/stage11a report are written. No old source or GM is
changed. No new actor, Goal, mathematical computation/certificate,
physical construction, source/donor/tori/root/material modification,
private sibling memory, active manuscript, root-control record,
fact graph, model/account, or outward publication is touched.

Shell text recovery, exact hash/diff checks and source copying are
document operations, not mathematical computation. The attempted
single oversized heredoc failed at process creation and was safely
split; no partial old-file edit occurred. No new gate permission is
inferred from b11's accepted result. Main may later allocate one
whole gate for this complete packet; none is requested or launched
as a fragment here.

---

## Complete CHANGE_NOTE.md

# Change note: integrate the independent reference and response interfaces

Worker stage11a, continuation round20. **AUTHOR_UNVERIFIED.**
Baselines: a19 GM bc8c93b4005bab39, n19 GM 0980325b7ca3aa84,
and the complete b8 source within a19, GM 6805d74715ec3663.
Their original texts and GMs remain unchanged. Exact source
snapshots and full literal diffs accompany this note.

1. **Separate the pure forward result from W.**
   In n19 the geometric module appeared under a global W assumption.
   The new statement part 0 quantifies over every smooth admissible
   reference, every fixed \(R<S<L\), every pair of positive
   tolerances, and every sufficiently C1-small smooth ambient map
   fixed outside \(B_S\). Part F contains the complete fixed-space
   outgoing form, original-p load, invertibility, coefficient
   perturbation, physical composition and material-volume proof.
   F.5 audits every step and confirms it never uses W or a reference
   nonzero-set condition. This is an explicit new statement/proof
   interface, not a claim that the earlier W-based theorem was an
   already accepted W-free theorem.

2. **Keep the response consumer's exact separate hypotheses.**
   Part 1 retains W, actual full material-zero-extension H1 error
   on an arbitrary prescribed \(B_L\), material symmetric-difference
   volume error, and confinement of only \(D\) in \(B_R\).
   The complete n19 proof is included internally in Part R.
   Outgoing error propagation pays the possibly larger confinement
   ball before all hidden restrictions, original mass, masks,
   full gradients and complete component quotients are used.
   No unknown-inner field norm or initial competitor budget is added.

3. **Connect to ordinary C1 geometry independently.**
   Part 0 is applied with the two response thresholds only after
   part 1 is proved. A legal CB reference gives legal CB images
   with the same ambient diffeomorphism type. The arbitrary
   competitor has no such topology restriction. The coordinate
   argument keeps the same physical incident wave and full outer
   load. It asserts fixed-function strong H1 composition continuity,
   not operator-norm convergence of composition or a physical
   H1 Lipschitz rate. Only first derivatives of the map are bounded.

4. **Leave capacity as its exact accepted alternative.**
   The statement separately invokes 788781 T1 with capacity of the
   closed symmetric difference and its original fixed-data radius.
   Ordinary C1 smallness is not claimed to imply that capacity
   premise. The spectral T2 alternative is left at its existing
   capacity scope; there is no new spectral derivation or statement
   about every merely response-close or C1-close obstacle.

5. **Retain the inherited NA-point exit and extend only its use.**
   From either established reduction, every distinct matched pair
   has inner \(B\), outer \(D\). The first conclusion of accepted
   9777 makes the entire outer embedded wall analytic, contradicting
   the same actual-D NA-point condition used in a19.
   No threshold is decreased for this qualitative exit.
   No HNS/Malgrange proof, regular-zero assumption, lambda2 input,
   or uniform unknown-inner estimate is introduced.

6. **Insert the whole C142 bridge, without promoting it to a fact.**
   All 509 b8 proof lines are byte-identical to a19's internal block
   and the recovered b8 original. C0–C4 and the complete analytic
   source statements retain their original domains and quantifiers.
   This internal proof supplies W to both exact neighborhood
   alternatives and to the response criterion. The statement and
   proof explicitly scope C142's holomorphic W, phase Phi, growth B
   and local numbering separately from the consumer notation.
   No new reference or automatic certificate is claimed.

7. **Keep sphere premises exact.**
   The whole sphere series and P1/P2 formulas are unchanged from
   a19. W comes solely from accepted 788781 part 3; the new use is
   its consumption by the response/C1 theorem as well as the old
   capacity alternative. No new sphere-series proof, uniform
   \(k,a\) radius, or extension to all analytic known walls occurs.

8. **Implement the completed n19 reader's two clarity suggestions.**
   R (5) now displays the C0 norm of the field plus the C0 norm
   of its full ambient gradient on the fixed sphere; the same
   internal elliptic estimate supplies both. R (15) is now
   explicitly derived by partition into E, exclusive material,
   hidden common fluid, and common material. It is attributed
   to the accepted decomposition, not to a nonexistent verbatim
   displayed equation in the native statement.
   These are clarifications of existing valid steps, not a new
   estimate or a change of hypotheses. Both literal edits are shown.

9. **Update native and historical scope.**
   The direct native list now includes 4cd and e069 again because
   the new response proof directly uses their restrictions and
   branch exhaustion; in a19 they were only inside the accepted
   capacity node. Both 788781 and 9777 keep their previous scope.
   C043/C137 mechanisms and C029's existing specific C3 class are
   credited. The completed primary prior-scope note gives no
   worldwide novelty claim and is not a mathematical predecessor.

10. **Preserve exact earlier bytes and review statuses.**
    n19's five files are copied unchanged. The absent local a19
    directory and b8 source files are recovered into the new
    sources directory from complete GM evidence, with recorded
    hashes and terminal newlines checked. C142 original files
    are recovered from their fixed archived commit and match
    their original source/review hashes. No prior packet is edited.
    sub58's n19 review and sub56's b8/old-a18 reviews remain advice
    for exactly those versions. They do not review this newly
    assembled theorem. No gate or separate fragment is submitted.

---

## Complete EXACT_DIFF.md

# Exact source bindings and unabridged literal integration diffs

Worker stage11a, continuation round20. **AUTHOR_UNVERIFIED.**
These are document-identity checks, not mathematical verification.
The only edited author destination is the new integrated packet.
No old source file or GM entry is changed.

The old a19/b8 files absent from this workspace snapshot were
recovered into sources/ from their complete GM evidence. Every
listed historical hash was then matched, including terminal
newlines. The available original n19 files were copied unchanged.
The original C142 source and four review/binding files were copied
from the exact archived commit. REUSE_MAP.json records the exact
internal-block locations and equality checks.

## Fixed source and new file identities

| Object | SHA-256 |
| --- | --- |
| a19 STATEMENT.md | 7c32b11382fd5c176929c8cc9f01f3c16052e27bf6a32d9a1d3bbaef03dbebdc |
| a19 PROOF.md | d9ad9d89dabab21f638a1603e25efd0a9e147b83e5f575e47f7841934b2afd2f |
| a19 EXACT_DIFF.md | 6dc254a52876b1972d850ab05653a9c914ff6db532fd443ac9385fcbc8574a25 |
| n19 STATEMENT.md | ed4ed3cc92592778a10db9613a356a4e3ee63e92245fbb046fb2cfbaca6e6cbf |
| n19 PROOF.md | 3b87b530be19786cf03fba96d5bc24b97ee044516dec96079f1e6879f8592423 |
| b8 complete PROOF.md | e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57 |
| integrated STATEMENT.md | d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd |
| integrated PROOF.md | 2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2 |
| integrated RESULT.md | 4cd70808d2f6f9bb676cbdaa8d9f2cb73a878913d02fcd34d9861dccba0f0b4d |
| integrated SOURCE_SCOPE.md | 0ee11ce141df6e651a385e381ddb0ff124dcb18694d00afaaa4d51c3953dd6bc |
| integrated CHANGE_NOTE.md | 8128cc840295b7a86b4130f46d937119ee845aab7fb9fa55ec2ea9e48f467288 |
| integrated EXTERNAL_REFS.json | d368ee81668e87ad10cc8ef1f6b241737355e21f28b204045b297ee7cccae8e1 |
| integrated NATIVE_DEPENDENCIES.json | 3ebb428713078d88ec00b3050848dee71d3f56332d185464713e03f627282b9e |

The 509 b8 proof lines at integrated PROOF lines 759–1267 equal
the complete b8 original, also equal to the a19 embedded block.
The 45 C0–C4 lines at integrated STATEMENT lines 136–180 equal
the original criterion lines 7–51. The full sphere definitions,
series and P1/P2 are unchanged. The external-reference JSON is
byte-identical to a19's.

## Exact changes inside the reused n19 proof blocks

These two small diffs isolate every edit within the actual reused
forward and response blocks, excluding only their relocation.
Forward edits are local heading names and the changed target label.
The new W-free quantifier and its full hypothesis audit are explicit
new surrounding text, visible in the complete statement/proof diffs.

The response changes scope local references, show the full ambient
gradient trace already controlled by the interior estimate, and
derive the hidden-fluid difference identity from the accepted
decomposition instead of calling it a verbatim native display.
The final NA-point paragraph now points to its proper integrated
theorem part and separate capacity application. No analytic or
physical premise is silently deleted.

### Forward block: n19 §6.1–6.4 to Part F.1–F.4

```diff
--- n19/PROOF.md:425-682
+++ integrated/PROOF.md:48-305
@@ -1,4 +1,4 @@
-### 6.1 The full fixed outgoing problem
+### F.1 The full fixed outgoing problem
 
 On the prescribed ball let
 \[
@@ -90,7 +90,7 @@
 the variational field with the actual total field for the unchanged
 coefficient-one incident wave.
 
-### 6.2 Pullback and uniform coefficient perturbation
+### F.2 Pullback and uniform coefficient perturbation
 
 Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
 temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
@@ -162,9 +162,9 @@
 the actual physical outer condition retained.
 
 
-### 6.3 Return to the physical coordinates, including the zero extension
+### F.3 Return to the physical coordinates, including the zero extension
 
-Estimate (37) is not yet the Eulerian norm required in (1).
+Estimate (37) is not yet the Eulerian norm required in (F0).
 We provide that step explicitly. The inverse map obeys
 \[
  \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
@@ -223,12 +223,12 @@
 All quantities on the last line are fixed-reference objects or
 prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
 a positive \(t\)-threshold making this bound less than \(\eta_H\).
-This proves exactly the field assertion in (4), uniformly over all
+This proves exactly the field assertion in (F0), uniformly over all
 smooth maps satisfying that C1 threshold. Smoothness of the zero
 extension across the reference wall was never assumed. The proof
 does not claim an Eulerian Lipschitz rate from (37).
 
-### 6.4 The material measure and the final thresholds
+### F.4 The material measure and the final thresholds
 
 Let \(D=\Phi(A_0)\). If \(x\in D\setminus A_0\), write
 \(x=\Phi(y)\) with \(y\in A_0\); then \(|x-y|\le t\) and the segment
@@ -253,6 +253,6 @@
 \(1/2\); \(t_0\); a Neumann margin such as
 \(1/(2M_0C_a)\); the threshold supplied by (40) for \(\eta_H\);
 and \(\eta_V/C_{A_0}\). Increasing \(C_a\) if necessary makes it
-positive. Every map with \(t(\Phi)<\delta\) then satisfies (4).
+positive. Every map with \(t(\Phi)<\delta\) then satisfies (F0).
 This proves the whole geometric continuity assertion, with no
 small-capacity step.
```

### Response block: n19 §§1–5 to Part R.1–R.5

```diff
--- n19/PROOF.md:36-414
+++ integrated/PROOF.md:347-736
@@ -1,4 +1,4 @@
-## 1. Propagation from the prescribed ball and confinement
+### R.1. Propagation from the prescribed ball and confinement
 
 Choose once and for all radii
 \[
@@ -13,7 +13,7 @@
 three-dimensional Sobolev embedding for an integer order at least
 three, give
 \[
- \|s_C\|_{C^1(S_\rho)}
+ \|s_C\|_{C^0(S_\rho)}+\|\nabla s_C\|_{C^0(S_\rho)}
  \le C\|s_C\|_{H^1(B_L\setminus\overline{B_R})},
  \qquad S_\rho=\partial B_\rho.                            \tag{5}
 \]
@@ -21,7 +21,9 @@
 annulus gives the interior estimates
 \(\|z\|_{H^{m+2}(A')}\le C_m\|z\|_{H^m(A)}\) for Helmholtz
 solutions and fixed \(A'\Subset A\). Iteration starting from \(H^1\)
-and restriction to \(S_\rho\) gives (5). No chart of \(\partial C\)
+and restriction of the function and its full ambient gradient to
+\(S_\rho\) gives (5), including the normal derivative.
+No chart of \(\partial C\)
 occurs in this estimate.
 
 With \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\) and \(\nu_y\) pointing out
@@ -97,7 +99,7 @@
 This includes all hidden common fluid and all other filled portions.
 There is no norm bound on \(U_B\) in (5)–(11).
 
-## 2. Complete one-sided restrictions and their original amplitude
+### R.2. Complete one-sided restrictions and their original amplitude
 
 If \(O_D\ne\varnothing\), fact 4cd51a75ed22d09d, part 1, gives
 \[
@@ -135,16 +137,24 @@
 Up to null original walls, \(O_D=M_D\sqcup H\); its field on every
 hidden component is its own \(U_D\). A portion of \(\partial B\)
 interior to \(O_D\) is not excised as an artificial boundary.
-If \(O_B\) and \(w_B\) are defined in the same way, fact
-4cd51a75ed22d09d, part 6, gives
+If \(O_B\) and \(w_B\) are defined in the same way, equality of
+the actual fields on \(E\) and the complete decomposition in
+4cd51a75ed22d09d, part 6, imply
 \[
  u_D-u_B=w_D-w_B\quad\hbox{a.e.}                           \tag{15}
 \]
+Indeed on \(E\) both sides vanish; on \(B\cap G_D\) only the
+known-side field remains, and on \(D\cap G_B\) only its negative
+counterpart remains. On every hidden common-fluid component both
+sides are the difference of the two own fields, while on common
+material both sides vanish. The remaining original walls are null.
+This derives (15) without attributing it as a verbatim displayed
+formula in the native statement.
 The field used in the proof is \(w_D\), which in X need not be
 \(u_D-u_B\). No estimate or convergence of the latter difference, of
 \(u_B\), or of both physical wall sources is inferred from (13).
 
-## 3. Positive exterior mass in a hypothetical failing sequence
+### R.3. Positive exterior mass in a hypothetical failing sequence
 
 We prove that positive joint thresholds exclude \(O_D\ne\varnothing\).
 If no such thresholds exist, for each positive integer \(n\) choose a
@@ -228,7 +238,7 @@
 pointwise bound for the moving response near its wall is used.
 
 
-## 4. The full binary mask, entire gradient, and complete components
+### R.4. The full binary mask, entire gradient, and complete components
 
 The identities (13) and convergence (17) bound \(w_n\) in \(H^1_0(B_T)\).
 After taking one common subsequence, Rellich compactness gives
@@ -329,16 +339,16 @@
 measure zero. This contradicts (26).
 
 The contradiction proves that there are \(\varepsilon_H,\varepsilon_V>0\)
-excluding nonempty \(O_D\) for every matched pair satisfying (1).
+excluding nonempty \(O_D\) for every matched pair satisfying (R1).
 They can be decreased so that \(\varepsilon_H<1\), as required in
-Section 1. For example, the impossibility of (16) implies that for
+R.1. For example, the impossibility of (16) implies that for
 some integer \(n_0\), the joint bounds \(1/n_0\) exclude every such
 pair, and both thresholds can be taken to be \(1/n_0\), decreased
 if necessary. This is an existence proof of fixed thresholds from
 independent response and measure inputs, not a definition of a
 budget by the desired contradiction.
 
-## 5. Original CB branches and the analytic-wall exit
+### R.5. Original CB branches and the analytic-wall exit
 
 Let \(D\ne B\) be any matched legal CB pair under these thresholds.
 Fact e069ec44db95bf21, parts 1–3, exhausts the original pair by
@@ -356,7 +366,7 @@
 \(\{a>0,b<0\}\) lies in \(G_D\) and in the interior of \(B\);
 it is disjoint from \(\overline E\) and therefore is in \(O_D\).
 Thus X also has \(O_D\ne\varnothing\). Both branches are excluded
-by Section 4. The remaining branch is exactly \(\overline B\Subset D\).
+by R.4. The remaining branch is exactly \(\overline B\Subset D\).
 
 There is no fourth contact branch being suppressed here.
 The cited accepted theorem propagates same-side exposed coincident
@@ -376,4 +386,5 @@
 point. The accepted assertion includes critical zeros and does not
 require a nonzero outer conormal at that point. Only its first
 conclusion is invoked; its shape-lifting and jet-source conclusions
-play no role. This proves part 2.
+play no role. This proves part 3 for the response neighborhood. The same
+strict-pair exit applies in Part A to either geometric neighborhood.
```

## Complete author-file diffs

The statement and ledgers compare a19 to the new integration. The proof
compares n19 to the complete new proof, so all new surrounding mathematics
and the entire unchanged C142 insertion are visible. These are unabridged
outputs of diff -u with stable labels; exit status 1 means differences.

### STATEMENT.md

```diff
--- a19/STATEMENT.md
+++ integrated/STATEMENT.md
@@ -1,144 +1,136 @@
-# One-body capacity uniqueness with an independent reference and a nonanalytic wall point
+# One reference, its actual response neighborhoods, and full FF4 fibers
 
-Worker stage11a, continuation round19. Execution backend: PHAROS.
-**AUTHOR_UNVERIFIED — complete integrated consumer.**
+Worker stage11a, continuation round20. Execution backend: PHAROS.
+**AUTHOR_UNVERIFIED.** This is one complete conditional theorem proposed
+for a later whole review. The internal n19 response/continuity and b8
+C142 arguments are fully reproduced and are not native predecessors.
+The direct accepted inputs, at the scopes specified in the proof, are
+4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, and
+788781237016f43a. No fact_submit is authorized in this round.
+
+## Fixed physical definitions
+
+Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacle.
+Keep the incident field \(p(x)=e^{ikd\cdot x}\), with coefficient
+exactly one. For \(r>0,c\in\mathbb R^3\), write
+\(B_r(c)=\{x:|x-c|<r\}\), \(B_r=B_r(0)\),
+\(C\triangle A=(C\setminus A)\cup(A\setminus C)\), and \(|H|\) for
+three-dimensional Lebesgue measure. The notation \(K_*\Subset V\)
+means that \(K_*\) is a compact subset of the open set \(V\).
 
-The direct accepted predecessors are **788781237016f43a** (the exact
-T1/T2/T3 capacity interfaces, including sphere P1/P2) and
-**9777c4cd61c4e2fd** (the first assertion of conclusion 1: the entire
-outer wall of the original strictly nested matched CB pair is real
-analytic). Their native statements were retrieved; all of the former
-and the complete assumptions and first conclusion of the latter were
-read. The stronger wall exit is inherited. This packet reproduces the
-complete new C142 weak-reference bridge internally and remains
-author-unverified until one whole native gate. Neither accepted proof
-is copied, reproved, modified, or resubmitted.
-
-## Fixed physical data and comparison class
-
-Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacles and put
-\(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. Write
-\(B_a(c)=\{x\in\mathbb R^3:|x-c|<a\}\) for \(a>0\), \(c\in\mathbb R^3\),
-\(B_R=B_R(0)\), and
-\(C\triangle A=(C\setminus A)\cup(A\setminus C)\).
-An admissible reference is a nonempty bounded open set
-\(A_0\subset\mathbb R^3\) with complete compact embedded one-sided
+An admissible obstacle \(C\) is a nonempty bounded open subset of
+\(\mathbb R^3\) with complete compact embedded one-sided
 \(C^\infty\) boundary and connected complete exterior
-\(G_0=\mathbb R^3\setminus\overline{A_0}\).
-A legal CB obstacle has these properties and additionally has
-path-connected material and connected complete boundary. Handles are
-allowed.
+\(G_C=\mathbb R^3\setminus\overline C\). One-sided means that the
+material and exterior occupy opposite sides of a smooth graph in
+each wall chart. A legal CB obstacle is admissible and additionally
+has path-connected material and connected complete boundary.
+No genus restriction is imposed.
 
-For any such obstacle \(C\), its actual total field \(U_C=p+s_C\) on
-its entire own exterior \(G_C=\mathbb R^3\setminus\overline C\) satisfies
+For every admissible \(C\), \(U_C=p+s_C\) denotes the actual
+sound-soft total field on all of \(G_C\):
 \[
  (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,\qquad
  (\partial_r-ik)s_C(r\omega)=o(r^{-1})
 \]
-uniformly in \(\omega\in\mathbb S^2\). The full complex FF4 data are
+uniformly for \(\omega\in\mathbb S^2\). The fields are locally \(H^1\)
+up to their own smooth walls. The complete complex FF4 data use
 \[
  s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
 \]
-The fields are locally \(H^1\) up to their own smooth boundaries.
-Write \(\nu_C\) for the normal from the material \(C\) into \(G_C\).
-For a legal known obstacle \(D\), define its full fiber by
+Let \(u_C\in H^1_{\rm loc}(\mathbb R^3;\mathbb C)\) be extension of
+\(U_C\) by zero in the material \(C\). This extension is not asserted
+to solve the homogeneous equation through the wall. Every \(H^1(B_L)\)
+norm below includes the whole function and all three weak first
+derivatives on the entire ball, including both materials.
+For bounded open \(O\), \(H^1_0(O)\) is the \(H^1\)-closure of
+\(C_c^\infty(O)\).
+
+For legal \(D\), define
 \[
  \mathcal F_{k,d}(D)=
  \{B:\ B\text{ is any legal CB obstacle and }
        F_B(\omega;d,k)=F_D(\omega;d,k)\ \forall\omega\in\mathbb S^2\}.
 \]
-There is no enclosing-ball, proximity, symmetry, analyticity, size,
-topology, or nesting restriction on a member \(B\) of this fiber.
+For such a matched pair, \(E(D,B)\) is the unbounded component of
+\(G_D\cap G_B\), and
+\[
+ O_D=G_D\setminus\overline{E(D,B)}.
+\]
+This is the complete known-side filled open region, including every
+hidden common-fluid component. No initial enclosing ball, response
+norm, distance, size, curvature, topology, or nesting constraint is
+imposed on a fiber member \(B\).
 
-For a compact set \(K_*\subset\mathbb R^3\) use the fixed normalization
+Fix a smooth admissible reference \(A_0\), an enclosing radius \(R>0\)
+with \(\overline{A_0}\subset B_R\), and write
+\[
+ G_0=G_{A_0},\quad U_0=U_{A_0},\quad u_0=u_{A_0},\quad
+ Z_0=\{x\in G_0:U_0(x)=0\},\quad \mathcal O_0=G_0\setminus Z_0.
+\]
+The following condition is imposed only in the theorem parts that
+explicitly name it:
+\[
+ \text{every complete connected component of }\mathcal O_0
+       \text{ is unbounded}.                              \tag{W}
+\]
+It is independent of admissibility and is not inferred merely from
+connectedness of \(G_0\). No simplicity or regular-gradient condition
+on \(Z_0\) is imposed. In particular part 0 below assumes neither
+(W) nor any other condition on the reference nonzero set.
+
+For \(R<S<L\), let \(\mathfrak D_S\) be the smooth ambient
+diffeomorphisms \(\Phi:\mathbb R^3\to\mathbb R^3\) equal to the
+identity outside \(B_S\), and set
+\[
+ t(\Phi)=\sup_{\mathbb R^3}|\Phi(x)-x|
+          +\sup_{\mathbb R^3}\|D\Phi(x)-I\|_{\rm op}.
+\]
+Only this \(C^1\) size will be bounded. Each map is smooth to keep
+its image in the original smooth class; there is no uniform bound
+on any derivative of order at least two.
+
+For compact \(K_*\subset\mathbb R^3\), fix
 \[
  \operatorname{cap}_N(K_*)=
  \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                   \eta\ge1\ {\rm near}\ K_*}}
-       \int_{\mathbb R^3}|\nabla\eta|^2.
+       \int_{\mathbb R^3}|\nabla\eta|^2 .
 \]
-Fix \(R>0\) with \(\overline{A_0}\subset B_R\). Set
-\[
- U_0=U_{A_0},\quad
- Z_0=\{x\in G_0:U_0(x)=0\},\quad
- \mathcal O_0=G_0\setminus Z_0.
-\]
-The independent weak reference condition is
-\[
- \text{every connected component of }\mathcal O_0
-       \text{ is unbounded}. \tag{W}
-\]
-No regularity or simplicity condition on the complex zeros is added.
-
-The full wall \(\partial D\) has a *real analytic embedded hypersurface
-germ* at \(x_0\in\partial D\) if there are an ambient open neighborhood
-\(V\) of \(x_0\) and a real-valued real analytic function \(f\) on \(V\)
-with \(df(x_0)\ne0\) such that
-\(\partial D\cap V=\{x\in V:f(x)=0\}\).
-Define
-\[
- \exists\,x_0\in\partial D:\quad
- \partial D\text{ does not have a real analytic embedded
- hypersurface germ at }x_0. \tag{NA-point}
-\]
-This is a property of the actual known \(D\)'s embedded full wall.
-It is not a condition on \(A_0\) or \(B\), and a nonanalytic choice
-of parametrization does not establish it. No assumption is made
-that a specified point is a regular zero of the physical field.
-
-## Precise interfaces of accepted capacity fact 788781237016f43a
-
-The preserved complete packet is
-../N_WEAK_REFERENCE_CAPACITY_CONSUMER/STATEMENT.md and PROOF.md
-(GM 53471789832f313b). Its statement SHA-256 is
-55542e3f24bad57b96b92d2f2f8b97c4b8ace01efb41d23e380997010f4b537a;
-its proof SHA-256 is
-d35d22198ea716179de5ce330cc51d435d9a277034c645e17bc9f851919e3ff9.
-The whole native gate by stage11n round18 accepted the capacity
-theorem as **788781237016f43a**. Its complete native statement,
-including the explicit sphere premises, was read. The following
-interfaces are invoked only at that accepted scope:
-
-* **T1.** For each fixed admissible \(A_0,k,d,R\) satisfying (W),
-  there is \(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every
-  legal \(D\) with \(\overline D\subset B_R\) and
-  \(\operatorname{cap}_N(\overline{D\triangle A_0})
-       <\varepsilon_{\rm out}\) satisfies
-  \[
-    B\in\mathcal F_{k,d}(D),\ B\ne D
-          \ \Longrightarrow\ \overline B\Subset D.
-  \]
-  Here \(\overline B\Subset D\) means compact containment.
-  The full known-side filled region
-  \(G_D\setminus\overline{E(D,B)}\) is empty, where \(E(D,B)\) is the
-  unbounded component of \(G_D\cap G_B\). The module retains all hidden
-  fluid before reaching this conclusion.
-* **T2.** If also \(\lambda_2(A_0)>k^2\), a possibly smaller
-  \(\varepsilon_{\rm full}(A_0,k,d,R)>0\) makes
-  \(\mathcal F_{k,d}(D)=\{D\}\) for every such \(D\), without
-  (NA-point). Here \(\lambda_2\) is the second real Dirichlet
-  eigenvalue, counted with multiplicity.
-* **T3.** Under exactly the C139 P1/P2 below, every fixed ball
-  \(A_0=B_a(c)\), with \(k,a>0\), satisfies (W); its full complex
-  nonzero exterior is path connected and contains a whole far
-  exterior. Its a16 capacity corollary therefore supplies a positive
-  \(\varepsilon_{\rm sph}(k,a,c,d,R)\) with precisely the T1 conclusion.
-  No uniformity in \(k,a\) is part of T3.
-
-The native verification entry b4478ed8f36a6f9f records a correct
-verdict, no critical errors or gaps, and no write error. This
-acceptance covers the capacity theorem; it does not verify this
-new integrated consumer or the internal new C142 bridge.
-
-## Independently supplied C142 reference data, exactly C0–C4
-
-For this application put \(K=A_0\) and require it to be a legal CB
-reference. The following full block is copied verbatim from the
-reviewed C142 criterion §1. All auxiliary notation in the block is
-local to that reference input; in particular its constant \(B\) is
-a growth constant, not the competitor \(B\) quantified above.
-Its references to sections 3 or 4 mean sections of the original
-TRANSFERABLE_CRITERION.md, supplied in sources/C142/.
+For bounded smooth \(C\), \(\lambda_2(C)\) is the second real
+Dirichlet eigenvalue on \(H^1_0(C;\mathbb R)\), counted with
+multiplicity.
+
+A smooth embedded wall has a real analytic hypersurface germ at
+\(x_0\) if some ambient neighborhood \(V\) admits a real analytic
+real-valued \(f\) with \(df(x_0)\ne0\) and
+\(\partial D\cap V=\{x\in V:f(x)=0\}\), after shrinking \(V\).
+The additional known-wall condition is
+\[
+ \exists x_0\in\partial D:\quad
+ \partial D\text{ has no real analytic embedded hypersurface germ
+ at }x_0.                                                \tag{NA}
+\]
+It is a condition on the actual known \(D\), not on a
+parametrization, \(A_0\), or the unknown \(B\). It does not require
+the chosen point to be a regular zero of a physical field.
+
+## Exact optional C142 reference input
+
+For this input \(K=A_0\) is required to be legal CB. The following
+entire C0–C4 block is unchanged from the original reviewed
+TRANSFERABLE_CRITERION.md §1, fixed commit
+f4788f132341cad3e94de5e98ab789add29b72bb, SHA-256
+80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7,
+paper_id local-C142, theorem_id T_reference_criterion.
+
+All notation inside this block is local to it and the reproduced
+b8 proof. In particular its holomorphic \(W\) is not condition (W),
+its holomorphic phase \(\Phi\) is not an ambient diffeomorphism,
+its \(B\) is a growth constant rather than a competitor, and its
+\(S,A,Z\) are not a support radius, reference material, or physical
+zero set. Its section references mean the original criterion,
+preserved in sources/C142/TRANSFERABLE_CRITERION.md.
 
 <!-- BEGIN VERBATIM C142 C0-C4 -->
 Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.
@@ -188,35 +180,47 @@
 This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.
 <!-- END VERBATIM C142 C0-C4 -->
 
-The exact reviewed compact-cut theorem and local complex-surface
-analytic-set input carried by C142 §2 are fully stated in PROOF.md
-Part I §1. Their role as external historical inputs remains explicit.
-Neither this packet nor the new b8 proof certifies C0–C4 for a new
-shape.
-
-Under these data the complete internal reference bridge has the
-following conclusion. The actual physical complex zero set
-\[
- Z_K=\{x\in G_K:U_K(x)=0\}
-\]
-has a countable cover by images of \(C^1\) maps from compact real
-intervals; \(\mathcal H^2(Z_K)=0\). The entire
-\(O_K=G_K\setminus Z_K\) is polygonally path connected and contains
-a sufficiently far exterior, so (W) holds. No local finiteness,
-simple-zero, or regular-gradient assumption is made.
-The internal proof also retains the following full fragment statement:
-if \(M\) is a union of complete connected components of \(O_K\) and
-\(w\in H^1(\mathbb R^3;\mathbb C)\) has compact essential support,
-vanishes almost everywhere in \(K\), and on all of \(G_K\) obeys
+The external analytic statements used with this input are precisely
+the following reviewed C142 §2 statements. If \(\mathcal C\) is a
+closed connected pure one-dimensional complex analytic subset of
+\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)
+coordinate is bounded over every bounded \(\mu\)-disk, and
+\[
+ |\operatorname{Im}(q_*(\mu-1)z)|\le L_*(1+|\mu|),\qquad
+ q_*>0,\quad r_*\ge4,\quad L_*\ge q_*r_*,
+\]
+then a point of \(\mathcal C\) with real \(z>1\) forces \(z\)
+to be constant on \(\mathcal C\). No proper projection, finite
+global sheet count, radial graph, removable cut endpoint, or trace
+on the cut is assumed. The accompanying local analytic-set statement
+is that a proper common holomorphic zero set in a complex surface
+has a closed pure curve part, finitely many local parametrized
+branches, and closed analytic connected curve components.
+These are two-complex-dimensional surface statements.
+
+The complete source identifiers and their actual same-line
+specialization are stated in PROOF Part C §1. The carrying source
+identities are C140_PROOF.md Lemmas 5.1–5.2 at commit
+c7189317c2cfe897a3077d80c41489dd2d02114f and C139_PROOF.md §2.2
+at commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
+The reviewed historical input is retained explicitly; it is not a
+native acceptance of the new C142 weak-reference bridge.
+C0–C4 are not certified here for any new geometry.
+
+For the C142 conclusion below, let
+\(Z_K=\{x\in G_K:U_K(x)=0\}\), \(O_K=G_K\setminus Z_K\).
+A complete-component fragment means a union \(M\) of complete
+connected components of \(O_K\) and a function
+\(w\in H^1(\mathbb R^3;\mathbb C)\) of compact essential support,
+vanishing almost everywhere in \(K\), with
 \[
  w=\mathbf1_MU_K,\qquad
- \nabla w=\mathbf1_M\nabla U_K\quad\text{almost everywhere},
+ \nabla w=\mathbf1_M\nabla U_K
+       \quad\text{almost everywhere on the entire }G_K.    \tag{CF}
 \]
-then \(w=0\). Here \(\mathcal H^2\) denotes two-dimensional Hausdorff
-measure, and \(H^1\) is the space of square-integrable functions
-with square-integrable first weak derivatives.
+Here \(\mathcal H^2\) below denotes two-dimensional Hausdorff measure.
 
-## Exact retained sphere inputs for the separate T3 application
+## Exact optional sphere input
 
 Fix \(a>0\), \(c\in\mathbb R^3\), and
 \(\overline{B_a(c)}\subset B_R\). Put \(A=ka\),
@@ -254,75 +258,148 @@
 bound on \(b\), center-location hypothesis, or competitor-wall
 hypothesis.
 
-These are the unchanged historical C139 inputs, fixed commit
-7cc51ec9ce79bf19e49b0514fa8bfce5756096df, PROOF.md lines 26–36
-and carrying lines 40–166, supplied with the a16 packet. The new
-sphere conclusion below consumes a16 T3, including its complete
-internal sphere bridge. It is not a new sphere proof.
-
-## Geometric exit and integrated theorem
-
-The geometric exit is inherited from native fact
-**9777c4cd61c4e2fd**, conclusion 1, applied with inner obstacle
-\(D_-=B\) and outer obstacle \(D_+=D\): for any legal CB \(D\)
-satisfying (NA-point), no legal CB \(B\) with
-\(\overline B\Subset D\) belongs to \(\mathcal F_{k,d}(D)\).
-The accepted conclusion makes the entire original outer wall
-real analytic, including critical zeros, contradicting (NA-point).
-This exit needs neither a reference nor a capacity assumption.
-It uses no later source-lifting or radiation conclusion of that fact.
-
-**Main theorem with independent reference inputs.** Retain the physical
-data and invoke accepted facts 788781237016f43a and
-9777c4cd61c4e2fd at exactly the interfaces stated above.
-
-1. **General independent weak reference.** For every fixed admissible
-   \(A_0,k,d,R\) satisfying (W), there is
-   \(\varepsilon_{\rm NA}(A_0,k,d,R)>0\) such that every legal CB \(D\)
-   with
-   \[
-      \overline D\subset B_R,\qquad
-      \operatorname{cap}_N(\overline{D\triangle A_0})
-            <\varepsilon_{\rm NA},\qquad D\text{ satisfies (NA-point)}
-   \]
-   has \(\mathcal F_{k,d}(D)=\{D\}\).
-   One may take \(\varepsilon_{\rm NA}=\varepsilon_{\rm out}\)
-   from T1, independent of the location of the nonanalytic point.
-   There is no hypothesis \(\lambda_2(A_0)>k^2\).
-
-2. **C142 reference-input corollary.** For every fixed legal CB
-   reference \(K\) satisfying the entire C0–C4 block and the
-   declared reviewed C142 analytic inputs, the complete internal
-   bridge proves (W) for the actual original-\(p\) field \(U_K\).
-   Thus for every enclosing \(R\), a positive
-   \(\varepsilon_{\rm out}(K,k,d,R)\) gives the T1 conclusion for
-   every legal \(D\) in that closed-symmetric-difference capacity
-   neighborhood. Without (NA-point) this leaves precisely the
-   possibility \(\overline B\Subset D\). With (NA-point), the full
-   fiber is singleton at the same radius. Alternatively, if
-   \(\lambda_2(K)>k^2\), T2 gives the singleton fiber at its possibly
-   smaller radius without (NA-point).
-
-3. **Fixed-sphere consequence.** Under exactly P1/P2 and T3, for each
-   fixed \(k,a>0\), \(d\in\mathbb S^2\), \(c\in\mathbb R^3\), and
-   \(R\) with \(\overline{B_a(c)}\subset B_R\), there is
-   \(\varepsilon_{\rm sph,NA}(k,a,c,d,R)>0\) such that every legal
-   CB \(D\) with \(\overline D\subset B_R\),
-   \[
-      \operatorname{cap}_N(\overline{D\triangle B_a(c)})
-                    <\varepsilon_{\rm sph,NA},
-      \qquad D\text{ satisfies (NA-point)},
-   \]
-   has \(\mathcal F_{k,d}(D)=\{D\}\).
-   One may take the same \(\varepsilon_{\rm sph}\) supplied by T3.
-   The reference sphere is analytic; (NA-point) belongs to the actual
-   \(D\). No spectral condition or uniformity across \(k,a\) is added.
-
-All competitor quantifiers range over the original smooth legal CB
-class with the same fixed unit plane and full FF4 data. No density,
-genericity, existence of a deformed family, new reference certificate,
-unknown-inner response estimate, or uniqueness for arbitrary smooth
-\(D\) lacking the stated hypotheses is asserted. The C142 quartic
-small-cut product-extension failure remains exactly in its original
-scope. C139's exact-ball all-frequency theorem is an existing baseline.
-This author packet is not a verified proof of the general CB goal.
+
+These are the same complete P1/P2 hypotheses of accepted
+788781237016f43a, part 3, from the C139 source at commit
+7cc51ec9ce79bf19e49b0514fa8bfce5756096df. The sphere application
+consumes that accepted conclusion directly. It does not construct a
+new series or derive P1/P2 from arbitrary admissibility.
+
+## The integrated conditional theorem
+
+**0. Pure forward geometric continuity, with no (W) hypothesis.**
+For every fixed admissible \(A_0,k,d\) and every fixed
+\(0<R<S<L<\infty\) with \(\overline{A_0}\subset B_R\), for every
+\(\eta_H,\eta_V>0\) there exists
+\[
+ \delta=\delta(A_0,k,d,R,S,L,\eta_H,\eta_V)>0
+\]
+such that every \(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta\)
+has \(D=\Phi(A_0)\) admissible, \(\overline D\subset B_R\), and
+\[
+ \|u_D-u_0\|_{H^1(B_L)}<\eta_H,\qquad
+ |D\triangle A_0|<\eta_V.                                 \tag{F0}
+\]
+The two fields are the actual same-\(p\), material-zero extensions.
+This part assumes no matching obstacle, no wall nonanalyticity,
+no capacity condition, and no reference nonzero-set hypothesis.
+It asserts qualitative Eulerian \(H^1\) continuity, without an
+Eulerian linear rate or composition-operator norm convergence.
+If \(A_0\) is legal CB then every such image is legal CB and has
+the reference's ambient diffeomorphism type.
+
+**1. Response and material-volume criterion under independent (W).**
+For every fixed admissible \(A_0,k,d,R\) satisfying (W), and every
+fixed \(L>R\), there exist
+\(\varepsilon_H,\varepsilon_V>0\), depending only on
+\(A_0,k,d,R,L\), such that every legal CB \(D\) with
+\[
+ \overline D\subset B_R,\qquad
+ \|u_D-u_0\|_{H^1(B_L)}<\varepsilon_H,\qquad
+ |D\triangle A_0|<\varepsilon_V                            \tag{R1}
+\]
+satisfies, for every \(B\in\mathcal F_{k,d}(D)\),
+\[
+ O_D=\varnothing,\qquad
+ B\ne D\ \Longrightarrow\ \overline B\Subset D.             \tag{R2}
+\]
+The prescribed input ball \(B_L\) need not initially enclose the
+competitor or the eventual confinement ball. The thresholds are
+chosen before \(D\) and \(B\). The full hidden fluid is included
+before the emptiness assertion.
+
+**2. Two separate neighborhood realizations.**
+If \(A_0\) is legal CB and satisfies (W), then for every
+\(R<S<L\) as above there exists
+\(\delta_*=\delta_*(A_0,k,d,R,S,L)>0\) such that all
+\(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta_*\) have legal
+\(D=\Phi(A_0)\) satisfying (R1), hence (R2) for every matching
+legal \(B\). This follows by part 0 with the two tolerances from
+part 1. The known \(D\) retains the reference topology; \(B\) has
+no corresponding topological restriction.
+
+Separately, for every admissible \(A_0,k,d,R\) satisfying (W),
+part 1 (T1) of accepted 788781237016f43a supplies
+\(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every legal
+\(D\) with
+\[
+ \overline D\subset B_R,\qquad
+ \operatorname{cap}_N(\overline{D\triangle A_0})
+                  <\varepsilon_{\rm out}                  \tag{C2}
+\]
+satisfies (R2) for every \(B\in\mathcal F_{k,d}(D)\).
+The capacity is that of the closed symmetric difference. This
+alternative imposes no ambient-map representation of \(D\).
+No assertion that ordinary \(C^1\) smallness implies (C2) is made,
+and (C2) is not a premise of the forward or response proof.
+
+**3. The inherited NA-point exit at the same thresholds.**
+In any of the response neighborhood (R1), its \(C^1\) realization,
+or the separate capacity neighborhood (C2), every actual known \(D\)
+satisfying (NA) has
+\[
+                 \mathcal F_{k,d}(D)=\{D\}.               \tag{U3}
+\]
+No threshold is further decreased for this condition and no
+\(\lambda_2\) or unknown-inner response bound is required.
+Indeed the first assertion of conclusion 1 of accepted
+9777c4cd61c4e2fd applies to the original strict pair with
+inner \(B\), outer \(D\), and makes the entire outer wall analytic,
+including critical zeros. Without (NA), the conclusions of
+parts 1–2 leave the possibility of a strict smaller \(B\);
+they do not claim such a competitor exists.
+
+**4. Complete C142 reference-input application.**
+For every fixed legal CB reference \(K\) satisfying exactly all
+C0–C4 and the declared reviewed analytic input, its actual
+\(Z_K\) has a countable cover by \(C^1\) images of compact real
+intervals, \(\mathcal H^2(Z_K)=0\), and \(O_K\) is polygonally
+path connected and contains the exterior of a sufficiently large
+ball. Every fragment (CF) is zero. In particular \(K\) satisfies
+(W).
+
+Consequently, for every enclosing \(R\), every \(L>R\), and every
+\(S\in(R,L)\), parts 1–3 apply with \(A_0=K\). There are fixed
+positive \(\varepsilon_H,\varepsilon_V,\delta_*\), and the separate
+accepted \(\varepsilon_{\rm out}\), with their displayed
+dependencies, giving (R2) in the response, \(C^1\), and capacity
+neighborhoods, and (U3) for the members \(D\) satisfying (NA).
+There is no assertion of local finiteness or simple zeros, and no
+new certificate for a reference outside C0–C4.
+
+**5. Exact fixed-sphere application.**
+For every fixed \(k,a>0,d,c,R\) with
+\(\overline{B_a(c)}\subset B_R\), under precisely P1/P2, accepted
+788781237016f43a part 3 supplies (W) for \(A_0=B_a(c)\).
+Thus for every \(L>R\) and \(S\in(R,L)\) the response and \(C^1\)
+conclusions of parts 1–3 hold, together with the separate accepted
+capacity conclusion. Each threshold depends on this fixed sphere
+and the stated radii. In each neighborhood (NA) belongs to the
+actual known \(D\), even though its reference sphere is analytic.
+No uniform radius in \(k,a\) is asserted. C139's exact-ball
+all-frequency theorem keeps its existing attribution.
+
+**6. Independent spectral alternative, only at its accepted capacity scope.**
+For any admissible \(A_0,k,d,R\) satisfying (W) and
+\(\lambda_2(A_0)>k^2\), part 2 (T2) of accepted
+788781237016f43a supplies a possibly smaller
+\(\varepsilon_{\rm full}(A_0,k,d,R)>0\) such that
+\[
+ \overline D\subset B_R,\qquad
+ \operatorname{cap}_N(\overline{D\triangle A_0})
+                   <\varepsilon_{\rm full}
+ \quad\Longrightarrow\quad \mathcal F_{k,d}(D)=\{D\}
+\]
+for every legal CB \(D\), without (NA).
+This applies in particular to a C142 or spherical reference meeting
+that independent spectral hypothesis. No extension of this spectral
+alternative to the new response or ordinary \(C^1\) neighborhoods
+is claimed here.
+
+All assertions keep the original fixed unit plane and complete
+complex FF4 data. No general analytic-known-wall closure,
+arbitrary-reference (W), density/genericity, new physical family,
+or all-CB/SC uniqueness is concluded. C043's mass/mask/component
+mechanisms and C137's single-body weak-form method retain their
+historical credit; C029 already contains a particular \(C^3\)
+near-\(B_{4/k}\) class against arbitrary competitors.
```

### PROOF.md

```diff
--- n19/PROOF.md
+++ integrated/PROOF.md
@@ -1,39 +1,350 @@
-# Proof of the response criterion and its ambient C1 consumer
+# Complete internal proof of the integrated theorem
 
-Worker stage11n, continuation round19. Execution backend: PHAROS.
+Worker stage11a, continuation round20. Execution backend: PHAROS.
 **AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**
-All new arguments below are internal to this one proposed theorem.
-Definitions and quantifiers are those of STATEMENT.md. Sesquilinear
-forms are linear in the first variable. Distributional pairings
-without a conjugate are bilinear.
-
-## 0. Dependencies and the change of hypothesis
-
-The native inputs are **4cd51a75ed22d09d**, part 1 (the nonzero complete
-known-side variational restriction) and part 6 (hidden-fluid accounting);
-**e069ec44db95bf21**, parts 1–3 (common unbounded fluid and exact original
-CB N/X exhaustion); and **9777c4cd61c4e2fd**, first conclusion (the whole
-outer wall of a strictly nested matched pair is analytic). Only the
-optional spherical reference invokes **788781237016f43a**, part 3,
-with its exact P1/P2 premises, to supply (W).
-
-The proof architecture in Sections 1–5 below adapts Sections 3–6 of
-the accepted 788781237016f43a proof, whose author is stage11a round16,
-with its stage11a15 and stage11b7 sources. The mass, mask, full-gradient
-and complete-component mechanisms originate in C043 phase032; the
-outgoing confinement also appears in phase031. They are credited,
-not claimed as new mechanisms. Every carrying argument under the new
-hypotheses is given here. In particular, the capacity theorem is never
-applied after substituting a different premise.
-
-There are two genuine applicability obligations. First, the input ball
-\(B_L\) is prescribed before the competitor confinement radius is known.
-Actual outgoing propagation must transfer its field error to a larger
-fixed ball. Second, the new geometric premise must imply continuity of
-the actual original-p zero extensions independently of capacity.
-Section 6 supplies that implication by a full weak-form pullback.
 
-## 1. Propagation from the prescribed ball and confinement
+This proof establishes the theorem in STATEMENT.md as one conditional
+object. The n19 response/C1 proposition (GM 0980325b7ca3aa84), b8 C142
+bridge (GM 6805d74715ec3663), and a19 consumer (GM bc8c93b4005bab39)
+are author-level sources. None is cited as a native predecessor;
+the required mathematics is included here.
+
+The direct native inputs are 4cd51a75ed22d09d part 1 and the hidden
+decomposition of part 6; e069ec44db95bf21 parts 1–3;
+9777c4cd61c4e2fd's first whole-outer-wall assertion in conclusion 1;
+and 788781237016f43a at its unchanged T1/T2/T3 interfaces. The
+standard static outgoing-form calculation also agrees with the
+last fact's proof §1.2; no Mosco/capacity argument is used for part 0.
+
+The proof order makes the logical separation explicit. Part F proves
+the pure forward assertion for every admissible reference, with no
+(W). Part R separately assumes (W) and proves the complete response
+consumer, including confinement from the prescribed input ball,
+hidden restrictions, original mass, full gradient, and complete
+components. Part C contains all 509 lines of the b8 C142 bridge.
+Part A applies these internal arguments and the unchanged accepted
+capacity and wall results to the stated neighborhoods.
+
+Equation numbers in Part F are the preserved n19 labels (29)–(42);
+those in Part R are its labels (5)–(28). References within either
+part are local unless a letter is given. Within the verbatim Part C,
+all numbered sections and equations are its own; cite them as C §1,
+C (1), and so on. Its local \(W,\Phi,B,S,A,Z,E,O\) retain their
+original meanings and do not redefine the integrated theorem's
+weak condition (W), ambient map, competitor, support radius, or
+common exterior. Sesquilinear forms are linear in the first variable;
+pairings stated without a conjugate are bilinear.
+
+## Part F. Pure forward continuity without any nonzero-set hypothesis
+
+Fix any smooth admissible \(A_0\), the actual original-\(p\) field
+\(u_0\), and \(R<S<L\) as in part 0. In this part do not assume
+(W), a matched pair, C142, sphere P1/P2, nonanalyticity, or any
+interior/shell spectral gap. The following full argument is adapted
+from n19 §6, whose original statement was inside a (W)-based context.
+The present independent statement and proof are new explicit
+interfaces, not a claim that n19 was already a W-free accepted theorem.
+
+### F.1 The full fixed outgoing problem
+
+On the prescribed ball let
+\[
+ H=H^1(B_L;\mathbb C),\qquad
+ V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}
+\]
+This is a closed subspace. For this smooth volume obstacle it is
+exactly the space of zero extensions of exterior \(H^1\) functions
+with zero trace on the complete inner wall. To check the correspondence,
+the two traces of a whole-ball \(H^1\) function agree across a smooth
+wall, so a material-side zero value gives the exterior zero trace.
+Conversely a zero exterior trace allows zero extension across the
+wall in local smooth charts, with the weak gradient extended by zero.
+The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
+\(H^1_0(B_L\setminus\overline{A_0})\).
+
+Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
+Dirichlet-to-Neumann map for the exterior of the ball, with normal
+pointing out of the ball. The fixed form and original load are
+\[
+ \begin{split}
+ a_{\rm id}(v,w)
+ &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
+                              -k^2v\overline w\right)
+          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
+ f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
+ \end{split}                                               \tag{30}
+\]
+The boundary pairing is linear in its first argument and antilinear
+in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).
+
+We recall the complete fixed-sphere facts used to prove invertibility,
+also supplied in 788781237016f43a, proof Section 1.2, independently of
+its capacity argument. In all spherical harmonic degrees
+\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
+\[
+ t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
+\]
+Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
+\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)
+shows that no denominator vanishes and
+\(\operatorname{Im}t_\ell=1/(kL^2|h_\ell^{(1)}(kL)|^2)>0\).
+The fixed-argument large-degree expansion is
+\(t_\ell=-(\ell+1)/L+O((\ell+1)^{-1})\).
+It implies boundedness on the stated trace spaces. With \(T_{0,L}\)
+having multipliers \(-(\ell+1)/L\), it also implies compactness of
+\(T_{k,L}-T_{0,L}:H^{1/2}\to H^{-1/2}\), by truncating its diagonal
+in the weighted harmonic norms. Every low mode is retained.
+
+The form
+\[
+ b(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w+v\overline w)
+                    -\langle T_{0,L}\gamma v,\gamma w\rangle
+\]
+is bounded and coercive on \(H\), hence on \(V_0\), because the
+boundary term has nonnegative real quadratic form. The difference
+\(a_{\rm id}-b\) is compact: its volume term uses the compact
+embedding into \(L^2(B_L)\), and its boundary term uses the compact
+operator just described. Thus the operator
+\(\mathcal A_{\rm id}:V_0\to V_0'\) of \(a_{\rm id}\) is Fredholm of
+index zero.
+
+If \(a_{\rm id}(v,w)=0\) for every \(w\in V_0\), taking \(w=v\) and
+imaginary parts shows \(\operatorname{Im}\langle
+T_{k,L}\gamma v,\gamma v\rangle=0\). The convergent harmonic sum has
+strictly positive coefficients in each degree, so \(\gamma v=0\).
+Its exact outgoing exterior extension is zero. The variational
+identity gives the matching conormal on \(S_L\); extending by that
+outgoing solution gives a weak homogeneous Helmholtz solution on
+all connected \(G_0\). Unique continuation from the exterior of
+the ball makes it zero on \(G_0\). Membership in \(V_0\) makes it
+zero in \(A_0\), too. Hence the kernel is zero, and
+\[
+ \mathcal A_{\rm id}\text{ is invertible},\qquad
+ M_0:=\|\mathcal A_{\rm id}^{-1}\|_{V_0'\to V_0}<\infty.    \tag{31}
+\]
+No interior or shell nonresonance enters this exterior argument.
+There is no asserted positive lower bound uniform in \(\ell\) for
+the imaginary DtN coefficients.
+
+Green's identity for the actual reference field gives
+\[
+ a_{\rm id}(u_0,w)=f_p(w)\quad(w\in V_0).                  \tag{32}
+\]
+The same identity holds on the corresponding inner-zero space for
+each admissible obstacle in \(B_R\). Its outer boundary relation is
+\(\partial_r U-T_{k,L}\gamma U=\partial_r p-T_{k,L}\gamma p\).
+It is \(U-p\) that extends outgoing. This exact relation identifies
+the variational field with the actual total field for the unchanged
+coefficient-one incident wave.
+
+### F.2 Pullback and uniform coefficient perturbation
+
+Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
+temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
+\[
+ J(x)=D\Phi(x),\qquad j(x)=\det J(x),\qquad
+ A(x)=j(x)J(x)^{-1}J(x)^{-T}.                             \tag{33}
+\]
+The derivative closeness makes \(j>0\). Invertibility and identity
+outside \(B_S\) imply \(\Phi(B_L)=B_L\): an interior point could not
+map outside the ball, where its image is already its own preimage.
+The map is the identity on an entire neighborhood of \(S_L\).
+
+For small enough \(t\), the displacement bound and the positive
+distance from \(\overline{A_0}\) to \(\mathbb R^3\setminus B_R\)
+give \(\overline{\Phi(A_0)}\subset B_R\). The image \(D=\Phi(A_0)\)
+is admissible. Smooth one-sided embedded walls and connected full
+exteriors are preserved by a global diffeomorphism.
+
+Set \(v_\Phi=u_D\circ\Phi\) on \(B_L\). This composition includes
+the material zero extension, so \(v_\Phi\in V_0\).
+Changing variables \(y=\Phi(x)\) in the full physical variational
+identity gives
+\[
+ a_\Phi(v_\Phi,w)=f_p(w)\quad(w\in V_0),                   \tag{34}
+\]
+where
+\[
+ a_\Phi(v,w)
+ =\int_{B_L}\bigl(A\nabla v\cdot\nabla\overline w
+                         -k^2jv\overline w\bigr)
+       -\langle T_{k,L}\gamma v,\gamma w\rangle.           \tag{35}
+\]
+Indeed \(\nabla_y u_D(\Phi x)=J^{-T}\nabla_x v_\Phi\).
+The transformed test is \(w\circ\Psi\); on the outer collar it equals
+\(w\). Thus neither the complete outer DtN operator, the surface
+measure, nor \(f_p\) changes. There is no replacement by a load for
+a freely chosen or rescaled incident field.
+
+The finite-dimensional matrix inverse and determinant on
+\(\|J-I\|_{\rm op}<1/2\) satisfy
+\[
+ \|A-I\|_\infty+\|j-1\|_\infty\le C t.
+\]
+For example, \(\|J^{-1}\|\le(1-t)^{-1}\) and
+\(\|J^{-1}-I\|\le t/(1-t)\); the determinant polynomial and the
+product in (33) give the displayed bound. Therefore
+\[
+ \|\mathcal A_\Phi-\mathcal A_{\rm id}\|_{V_0\to V_0'}
+                  \le C_a t,                            \tag{36}
+\]
+with \(C_a\) fixed by \(k\) and the chosen norms. Only first
+derivatives of \(\Phi\) occur. No coefficient is differentiated.
+
+For \(M_0C_at<1\), the Neumann inverse on this one fixed space gives
+\[
+ \|\mathcal A_\Phi^{-1}\|
+       \le \frac{M_0}{1-M_0C_at}.
+\]
+Subtracting (32) from (34) gives the exact equation
+\(\mathcal A_\Phi(v_\Phi-u_0)
+       =(\mathcal A_{\rm id}-\mathcal A_\Phi)u_0\), hence
+\[
+ \|v_\Phi-u_0\|_{H^1(B_L)}
+ \le \frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}.        \tag{37}
+\]
+The right side is fixed-reference data times a prescribed map norm.
+It is independent of any matching hypothesis or competitor.
+This proves response continuity on the fixed reference domain, with
+the actual physical outer condition retained.
+
+
+### F.3 Return to the physical coordinates, including the zero extension
+
+Estimate (37) is not yet the Eulerian norm required in (F0).
+We provide that step explicitly. The inverse map obeys
+\[
+ \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
+ \|D\Psi-I\|_\infty\le t/(1-t).                            \tag{38}
+\]
+For the first inequality write \(x=\Phi(y)\), so
+\(\Psi(x)-x=y-\Phi(y)\); the second follows from the inverse
+matrix bound at \(y=\Psi(x)\).
+
+Composition by \(\Psi\) is uniformly bounded on \(H^1(B_L)\) for
+\(t<1/2\). In fact, change of variables and the Sobolev chain rule give
+\[
+ \begin{split}
+ \|f\circ\Psi\|_2^2
+    &=\int_{B_L}|f(y)|^2j(y)\,dy
+       \le(1+t)^3\|f\|_2^2,\\
+ \|\nabla(f\circ\Psi)\|_2^2
+    &\le (1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
+ \end{split}
+\]
+Thus one fixed \(C_{\rm comp}\) bounds the composition norms for all
+these maps. The chain rule follows first for smooth functions and
+then by approximation and these same estimates.
+
+For each fixed \(f\in H^1(B_L)\), the compositions also converge
+strongly to \(f\), uniformly over maps with \(t(\Phi)\to0\).
+Here is the needed uniform argument. Take any smooth \(g\) on a
+neighborhood of \(\overline{B_L}\). Such functions are dense in
+\(H^1(B_L)\). For this fixed \(g\), the mean value theorem applied
+to \(g\) and \(\nabla g\), followed by (38) and the chain rule, gives
+\[
+ \|g\circ\Psi-g\|_{H^1(B_L)}\le C_g t.
+\]
+The constant uses only this fixed smooth approximant and the ball;
+it puts no bound on a second derivative of the map. Consequently
+\[
+ \|f\circ\Psi-f\|_{H^1(B_L)}
+ \le(C_{\rm comp}+1)\|f-g\|_{H^1(B_L)}+C_g t.              \tag{39}
+\]
+First choose \(g\) so that the first term is small, then choose \(t\)
+so that the second is small. This is fixed-vector strong continuity,
+not convergence in operator norm of composition to the identity.
+
+Apply (39) to the fixed zero-extended reference \(f=u_0\). Since
+\(u_D=v_\Phi\circ\Psi\) on the entire ball, including \(D\),
+\[
+ \begin{split}
+ \|u_D-u_0\|_{H^1(B_L)}
+ &\le C_{\rm comp}\|v_\Phi-u_0\|_{H^1(B_L)}
+                    +\|u_0\circ\Psi-u_0\|_{H^1(B_L)}\\
+ &\le
+ C_{\rm comp}\frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}
+ +(C_{\rm comp}+1)\|u_0-g\|_{H^1(B_L)}+C_g t.             \tag{40}
+ \end{split}
+\]
+All quantities on the last line are fixed-reference objects or
+prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
+a positive \(t\)-threshold making this bound less than \(\eta_H\).
+This proves exactly the field assertion in (F0), uniformly over all
+smooth maps satisfying that C1 threshold. Smoothness of the zero
+extension across the reference wall was never assumed. The proof
+does not claim an Eulerian Lipschitz rate from (37).
+
+### F.4 The material measure and the final thresholds
+
+Let \(D=\Phi(A_0)\). If \(x\in D\setminus A_0\), write
+\(x=\Phi(y)\) with \(y\in A_0\); then \(|x-y|\le t\) and the segment
+from \(y\) to \(x\) meets \(\partial A_0\). If \(x\in A_0\setminus D\),
+then \(y=\Psi(x)\notin A_0\), \(|x-y|\le t\), and the same segment
+argument applies. Thus
+\[
+ D\triangle A_0
+ \subset\{x:\operatorname{dist}(x,\partial A_0)\le t\}.    \tag{41}
+\]
+The fixed compact smooth wall has a tubular neighborhood. In its
+normal coordinates the volume Jacobian is bounded on a sufficiently
+small fixed tube; integrating over the wall and a normal interval of
+length \(2t\) gives constants \(t_0,C_{A_0}>0\) with
+\[
+ |D\triangle A_0|\le C_{A_0}t\quad(0<t<t_0).              \tag{42}
+\]
+Only the fixed reference's tubular neighborhood is used.
+
+Given \(\eta_H,\eta_V>0\), choose one \(\delta>0\) smaller than:
+the fixed displacement margin ensuring \(\overline D\subset B_R\);
+\(1/2\); \(t_0\); a Neumann margin such as
+\(1/(2M_0C_a)\); the threshold supplied by (40) for \(\eta_H\);
+and \(\eta_V/C_{A_0}\). Increasing \(C_a\) if necessary makes it
+positive. Every map with \(t(\Phi)<\delta\) then satisfies (F0).
+This proves the whole geometric continuity assertion, with no
+small-capacity step.
+
+### F.5 Audit of the assumptions and the universal forward quantifier
+
+Every step F.1–F.4 has used only the hypotheses of part 0.
+The space \(V_0\), its inner zero trace, and zero extension require
+only the fixed smooth wall. The DtN calculation uses only \(k,L\)
+and retains every spherical harmonic degree and order. The
+homogeneous fixed inverse uses the connected *own exterior*
+\(G_0\) and unique continuation of a homogeneous test solution;
+it makes no assertion about components or zeros of \(U_0\).
+The nonhomogeneous load is the same physical \(f_p\), independently
+of any matching relation. Coefficient perturbation uses only
+\(D\Phi-I\); composition uses only the first derivatives of the map
+and a fixed smooth approximant of the single \(H^1\) function \(u_0\).
+The volume bound uses the fixed reference wall's tube and displacement.
+None of these steps calls (W), the complex zero set, or Part R.
+
+For the prescribed \(\eta_H,\eta_V\), the finite choices in F.4 give
+a positive \(\delta\) before \(\Phi\) is chosen. Estimate (40) is
+uniform for all smooth maps with that \(C^1\) size: choose its
+approximant \(g\) once from the fixed \(u_0,\eta_H\), then choose
+the single map threshold. This is why no bound on \(D^2\Phi\)
+and no operator-norm continuity of composition is needed.
+Admissibility and inclusion in \(B_R\) were proved in F.2.
+A global diffeomorphism also preserves path connectedness of the
+material and connectedness of the full wall and full exterior.
+Therefore legal CB references give legal CB images, with their
+ambient diffeomorphism type preserved. This proves all of part 0.
+
+## Part R. Independent weak-reference response consumer
+
+Now add (W), fix \(L>R\), and consider the actual same-\(p\)
+responses and material-volume inputs of (R1). Part F is not used
+to prove this implication; it later provides a sufficient geometric
+way to meet its inputs. All of the following response argument is
+internal, adapted from n19 §§1–5. The mass/mask/full-gradient and
+complete-component mechanisms belong to C043 phase032, with the
+outgoing confinement also in phase031 and their positive-volume,
+arbitrary-CB adaptation in accepted 788781. The accepted capacity
+conclusion is never applied after a change of premise.
+
+### R.1. Propagation from the prescribed ball and confinement
 
 Choose once and for all radii
 \[
@@ -48,7 +359,7 @@
 three-dimensional Sobolev embedding for an integer order at least
 three, give
 \[
- \|s_C\|_{C^1(S_\rho)}
+ \|s_C\|_{C^0(S_\rho)}+\|\nabla s_C\|_{C^0(S_\rho)}
  \le C\|s_C\|_{H^1(B_L\setminus\overline{B_R})},
  \qquad S_\rho=\partial B_\rho.                            \tag{5}
 \]
@@ -56,7 +367,9 @@
 annulus gives the interior estimates
 \(\|z\|_{H^{m+2}(A')}\le C_m\|z\|_{H^m(A)}\) for Helmholtz
 solutions and fixed \(A'\Subset A\). Iteration starting from \(H^1\)
-and restriction to \(S_\rho\) gives (5). No chart of \(\partial C\)
+and restriction of the function and its full ambient gradient to
+\(S_\rho\) gives (5), including the normal derivative.
+No chart of \(\partial C\)
 occurs in this estimate.
 
 With \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\) and \(\nu_y\) pointing out
@@ -132,7 +445,7 @@
 This includes all hidden common fluid and all other filled portions.
 There is no norm bound on \(U_B\) in (5)–(11).
 
-## 2. Complete one-sided restrictions and their original amplitude
+### R.2. Complete one-sided restrictions and their original amplitude
 
 If \(O_D\ne\varnothing\), fact 4cd51a75ed22d09d, part 1, gives
 \[
@@ -170,16 +483,24 @@
 Up to null original walls, \(O_D=M_D\sqcup H\); its field on every
 hidden component is its own \(U_D\). A portion of \(\partial B\)
 interior to \(O_D\) is not excised as an artificial boundary.
-If \(O_B\) and \(w_B\) are defined in the same way, fact
-4cd51a75ed22d09d, part 6, gives
+If \(O_B\) and \(w_B\) are defined in the same way, equality of
+the actual fields on \(E\) and the complete decomposition in
+4cd51a75ed22d09d, part 6, imply
 \[
  u_D-u_B=w_D-w_B\quad\hbox{a.e.}                           \tag{15}
 \]
+Indeed on \(E\) both sides vanish; on \(B\cap G_D\) only the
+known-side field remains, and on \(D\cap G_B\) only its negative
+counterpart remains. On every hidden common-fluid component both
+sides are the difference of the two own fields, while on common
+material both sides vanish. The remaining original walls are null.
+This derives (15) without attributing it as a verbatim displayed
+formula in the native statement.
 The field used in the proof is \(w_D\), which in X need not be
 \(u_D-u_B\). No estimate or convergence of the latter difference, of
 \(u_B\), or of both physical wall sources is inferred from (13).
 
-## 3. Positive exterior mass in a hypothetical failing sequence
+### R.3. Positive exterior mass in a hypothetical failing sequence
 
 We prove that positive joint thresholds exclude \(O_D\ne\varnothing\).
 If no such thresholds exist, for each positive integer \(n\) choose a
@@ -263,7 +584,7 @@
 pointwise bound for the moving response near its wall is used.
 
 
-## 4. The full binary mask, entire gradient, and complete components
+### R.4. The full binary mask, entire gradient, and complete components
 
 The identities (13) and convergence (17) bound \(w_n\) in \(H^1_0(B_T)\).
 After taking one common subsequence, Rellich compactness gives
@@ -364,16 +685,16 @@
 measure zero. This contradicts (26).
 
 The contradiction proves that there are \(\varepsilon_H,\varepsilon_V>0\)
-excluding nonempty \(O_D\) for every matched pair satisfying (1).
+excluding nonempty \(O_D\) for every matched pair satisfying (R1).
 They can be decreased so that \(\varepsilon_H<1\), as required in
-Section 1. For example, the impossibility of (16) implies that for
+R.1. For example, the impossibility of (16) implies that for
 some integer \(n_0\), the joint bounds \(1/n_0\) exclude every such
 pair, and both thresholds can be taken to be \(1/n_0\), decreased
 if necessary. This is an existence proof of fixed thresholds from
 independent response and measure inputs, not a definition of a
 budget by the desired contradiction.
 
-## 5. Original CB branches and the analytic-wall exit
+### R.5. Original CB branches and the analytic-wall exit
 
 Let \(D\ne B\) be any matched legal CB pair under these thresholds.
 Fact e069ec44db95bf21, parts 1–3, exhausts the original pair by
@@ -391,7 +712,7 @@
 \(\{a>0,b<0\}\) lies in \(G_D\) and in the interior of \(B\);
 it is disjoint from \(\overline E\) and therefore is in \(O_D\).
 Thus X also has \(O_D\ne\varnothing\). Both branches are excluded
-by Section 4. The remaining branch is exactly \(\overline B\Subset D\).
+by R.4. The remaining branch is exactly \(\overline B\Subset D\).
 
 There is no fourth contact branch being suppressed here.
 The cited accepted theorem propagates same-side exposed coincident
@@ -411,320 +732,699 @@
 point. The accepted assertion includes critical zeros and does not
 require a nonzero outer conormal at that point. Only its first
 conclusion is invoked; its shape-lifting and jet-source conclusions
-play no role. This proves part 2.
-
-## 6. Independent C1 stability of the actual response
-
-This section proves part 3 without capacity. It uses a fixed inner-zero,
-outer-free variational space and the physical outgoing boundary
-operator. The method is the fixed-domain variational pullback already
-present in Kirsch's 1993 proof and in C137's independent response budget.
-The new use here is a qualitative C1 consumer for a one-known-body,
-arbitrary-competitor theorem, including Eulerian zero extensions.
-
-### 6.1 The full fixed outgoing problem
-
-On the prescribed ball let
-\[
- H=H^1(B_L;\mathbb C),\qquad
- V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}
-\]
-This is a closed subspace. For this smooth volume obstacle it is
-exactly the space of zero extensions of exterior \(H^1\) functions
-with zero trace on the complete inner wall. To check the correspondence,
-the two traces of a whole-ball \(H^1\) function agree across a smooth
-wall, so a material-side zero value gives the exterior zero trace.
-Conversely a zero exterior trace allows zero extension across the
-wall in local smooth charts, with the weak gradient extended by zero.
-The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
-\(H^1_0(B_L\setminus\overline{A_0})\).
-
-Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
-Dirichlet-to-Neumann map for the exterior of the ball, with normal
-pointing out of the ball. The fixed form and original load are
-\[
- \begin{split}
- a_{\rm id}(v,w)
- &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
-                              -k^2v\overline w\right)
-          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
- f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
- \end{split}                                               \tag{30}
-\]
-The boundary pairing is linear in its first argument and antilinear
-in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).
-
-We recall the complete fixed-sphere facts used to prove invertibility,
-also supplied in 788781237016f43a, proof Section 1.2, independently of
-its capacity argument. In all spherical harmonic degrees
-\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
-\[
- t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
-\]
-Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
-\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)
-shows that no denominator vanishes and
-\(\operatorname{Im}t_\ell=1/(kL^2|h_\ell^{(1)}(kL)|^2)>0\).
-The fixed-argument large-degree expansion is
-\(t_\ell=-(\ell+1)/L+O((\ell+1)^{-1})\).
-It implies boundedness on the stated trace spaces. With \(T_{0,L}\)
-having multipliers \(-(\ell+1)/L\), it also implies compactness of
-\(T_{k,L}-T_{0,L}:H^{1/2}\to H^{-1/2}\), by truncating its diagonal
-in the weighted harmonic norms. Every low mode is retained.
-
-The form
-\[
- b(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w+v\overline w)
-                    -\langle T_{0,L}\gamma v,\gamma w\rangle
-\]
-is bounded and coercive on \(H\), hence on \(V_0\), because the
-boundary term has nonnegative real quadratic form. The difference
-\(a_{\rm id}-b\) is compact: its volume term uses the compact
-embedding into \(L^2(B_L)\), and its boundary term uses the compact
-operator just described. Thus the operator
-\(\mathcal A_{\rm id}:V_0\to V_0'\) of \(a_{\rm id}\) is Fredholm of
-index zero.
-
-If \(a_{\rm id}(v,w)=0\) for every \(w\in V_0\), taking \(w=v\) and
-imaginary parts shows \(\operatorname{Im}\langle
-T_{k,L}\gamma v,\gamma v\rangle=0\). The convergent harmonic sum has
-strictly positive coefficients in each degree, so \(\gamma v=0\).
-Its exact outgoing exterior extension is zero. The variational
-identity gives the matching conormal on \(S_L\); extending by that
-outgoing solution gives a weak homogeneous Helmholtz solution on
-all connected \(G_0\). Unique continuation from the exterior of
-the ball makes it zero on \(G_0\). Membership in \(V_0\) makes it
-zero in \(A_0\), too. Hence the kernel is zero, and
-\[
- \mathcal A_{\rm id}\text{ is invertible},\qquad
- M_0:=\|\mathcal A_{\rm id}^{-1}\|_{V_0'\to V_0}<\infty.    \tag{31}
-\]
-No interior or shell nonresonance enters this exterior argument.
-There is no asserted positive lower bound uniform in \(\ell\) for
-the imaginary DtN coefficients.
-
-Green's identity for the actual reference field gives
-\[
- a_{\rm id}(u_0,w)=f_p(w)\quad(w\in V_0).                  \tag{32}
-\]
-The same identity holds on the corresponding inner-zero space for
-each admissible obstacle in \(B_R\). Its outer boundary relation is
-\(\partial_r U-T_{k,L}\gamma U=\partial_r p-T_{k,L}\gamma p\).
-It is \(U-p\) that extends outgoing. This exact relation identifies
-the variational field with the actual total field for the unchanged
-coefficient-one incident wave.
-
-### 6.2 Pullback and uniform coefficient perturbation
-
-Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
-temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
-\[
- J(x)=D\Phi(x),\qquad j(x)=\det J(x),\qquad
- A(x)=j(x)J(x)^{-1}J(x)^{-T}.                             \tag{33}
-\]
-The derivative closeness makes \(j>0\). Invertibility and identity
-outside \(B_S\) imply \(\Phi(B_L)=B_L\): an interior point could not
-map outside the ball, where its image is already its own preimage.
-The map is the identity on an entire neighborhood of \(S_L\).
-
-For small enough \(t\), the displacement bound and the positive
-distance from \(\overline{A_0}\) to \(\mathbb R^3\setminus B_R\)
-give \(\overline{\Phi(A_0)}\subset B_R\). The image \(D=\Phi(A_0)\)
-is admissible. Smooth one-sided embedded walls and connected full
-exteriors are preserved by a global diffeomorphism.
-
-Set \(v_\Phi=u_D\circ\Phi\) on \(B_L\). This composition includes
-the material zero extension, so \(v_\Phi\in V_0\).
-Changing variables \(y=\Phi(x)\) in the full physical variational
-identity gives
-\[
- a_\Phi(v_\Phi,w)=f_p(w)\quad(w\in V_0),                   \tag{34}
-\]
-where
-\[
- a_\Phi(v,w)
- =\int_{B_L}\bigl(A\nabla v\cdot\nabla\overline w
-                         -k^2jv\overline w\bigr)
-       -\langle T_{k,L}\gamma v,\gamma w\rangle.           \tag{35}
-\]
-Indeed \(\nabla_y u_D(\Phi x)=J^{-T}\nabla_x v_\Phi\).
-The transformed test is \(w\circ\Psi\); on the outer collar it equals
-\(w\). Thus neither the complete outer DtN operator, the surface
-measure, nor \(f_p\) changes. There is no replacement by a load for
-a freely chosen or rescaled incident field.
-
-The finite-dimensional matrix inverse and determinant on
-\(\|J-I\|_{\rm op}<1/2\) satisfy
-\[
- \|A-I\|_\infty+\|j-1\|_\infty\le C t.
-\]
-For example, \(\|J^{-1}\|\le(1-t)^{-1}\) and
-\(\|J^{-1}-I\|\le t/(1-t)\); the determinant polynomial and the
-product in (33) give the displayed bound. Therefore
-\[
- \|\mathcal A_\Phi-\mathcal A_{\rm id}\|_{V_0\to V_0'}
-                  \le C_a t,                            \tag{36}
-\]
-with \(C_a\) fixed by \(k\) and the chosen norms. Only first
-derivatives of \(\Phi\) occur. No coefficient is differentiated.
-
-For \(M_0C_at<1\), the Neumann inverse on this one fixed space gives
-\[
- \|\mathcal A_\Phi^{-1}\|
-       \le \frac{M_0}{1-M_0C_at}.
-\]
-Subtracting (32) from (34) gives the exact equation
-\(\mathcal A_\Phi(v_\Phi-u_0)
-       =(\mathcal A_{\rm id}-\mathcal A_\Phi)u_0\), hence
-\[
- \|v_\Phi-u_0\|_{H^1(B_L)}
- \le \frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}.        \tag{37}
-\]
-The right side is fixed-reference data times a prescribed map norm.
-It is independent of any matching hypothesis or competitor.
-This proves response continuity on the fixed reference domain, with
-the actual physical outer condition retained.
-
-
-### 6.3 Return to the physical coordinates, including the zero extension
-
-Estimate (37) is not yet the Eulerian norm required in (1).
-We provide that step explicitly. The inverse map obeys
-\[
- \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
- \|D\Psi-I\|_\infty\le t/(1-t).                            \tag{38}
-\]
-For the first inequality write \(x=\Phi(y)\), so
-\(\Psi(x)-x=y-\Phi(y)\); the second follows from the inverse
-matrix bound at \(y=\Psi(x)\).
+play no role. This proves part 3 for the response neighborhood. The same
+strict-pair exit applies in Part A to either geometric neighborhood.
 
-Composition by \(\Psi\) is uniformly bounded on \(H^1(B_L)\) for
-\(t<1/2\). In fact, change of variables and the Sobolev chain rule give
-\[
- \begin{split}
- \|f\circ\Psi\|_2^2
-    &=\int_{B_L}|f(y)|^2j(y)\,dy
-       \le(1+t)^3\|f\|_2^2,\\
- \|\nabla(f\circ\Psi)\|_2^2
-    &\le (1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
- \end{split}
-\]
-Thus one fixed \(C_{\rm comp}\) bounds the composition norms for all
-these maps. The chain rule follows first for smooth functions and
-then by approximation and these same estimates.
-
-For each fixed \(f\in H^1(B_L)\), the compositions also converge
-strongly to \(f\), uniformly over maps with \(t(\Phi)\to0\).
-Here is the needed uniform argument. Take any smooth \(g\) on a
-neighborhood of \(\overline{B_L}\). Such functions are dense in
-\(H^1(B_L)\). For this fixed \(g\), the mean value theorem applied
-to \(g\) and \(\nabla g\), followed by (38) and the chain rule, gives
-\[
- \|g\circ\Psi-g\|_{H^1(B_L)}\le C_g t.
-\]
-The constant uses only this fixed smooth approximant and the ball;
-it puts no bound on a second derivative of the map. Consequently
-\[
- \|f\circ\Psi-f\|_{H^1(B_L)}
- \le(C_{\rm comp}+1)\|f-g\|_{H^1(B_L)}+C_g t.              \tag{39}
-\]
-First choose \(g\) so that the first term is small, then choose \(t\)
-so that the second is small. This is fixed-vector strong continuity,
-not convergence in operator norm of composition to the identity.
-
-Apply (39) to the fixed zero-extended reference \(f=u_0\). Since
-\(u_D=v_\Phi\circ\Psi\) on the entire ball, including \(D\),
-\[
- \begin{split}
- \|u_D-u_0\|_{H^1(B_L)}
- &\le C_{\rm comp}\|v_\Phi-u_0\|_{H^1(B_L)}
-                    +\|u_0\circ\Psi-u_0\|_{H^1(B_L)}\\
- &\le
- C_{\rm comp}\frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}
- +(C_{\rm comp}+1)\|u_0-g\|_{H^1(B_L)}+C_g t.             \tag{40}
- \end{split}
-\]
-All quantities on the last line are fixed-reference objects or
-prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
-a positive \(t\)-threshold making this bound less than \(\eta_H\).
-This proves exactly the field assertion in (4), uniformly over all
-smooth maps satisfying that C1 threshold. Smoothness of the zero
-extension across the reference wall was never assumed. The proof
-does not claim an Eulerian Lipschitz rate from (37).
-
-### 6.4 The material measure and the final thresholds
-
-Let \(D=\Phi(A_0)\). If \(x\in D\setminus A_0\), write
-\(x=\Phi(y)\) with \(y\in A_0\); then \(|x-y|\le t\) and the segment
-from \(y\) to \(x\) meets \(\partial A_0\). If \(x\in A_0\setminus D\),
-then \(y=\Psi(x)\notin A_0\), \(|x-y|\le t\), and the same segment
-argument applies. Thus
-\[
- D\triangle A_0
- \subset\{x:\operatorname{dist}(x,\partial A_0)\le t\}.    \tag{41}
-\]
-The fixed compact smooth wall has a tubular neighborhood. In its
-normal coordinates the volume Jacobian is bounded on a sufficiently
-small fixed tube; integrating over the wall and a normal interval of
-length \(2t\) gives constants \(t_0,C_{A_0}>0\) with
-\[
- |D\triangle A_0|\le C_{A_0}t\quad(0<t<t_0).              \tag{42}
-\]
-Only the fixed reference's tubular neighborhood is used.
-
-Given \(\eta_H,\eta_V>0\), choose one \(\delta>0\) smaller than:
-the fixed displacement margin ensuring \(\overline D\subset B_R\);
-\(1/2\); \(t_0\); a Neumann margin such as
-\(1/(2M_0C_a)\); the threshold supplied by (40) for \(\eta_H\);
-and \(\eta_V/C_{A_0}\). Increasing \(C_a\) if necessary makes it
-positive. Every map with \(t(\Phi)<\delta\) then satisfies (4).
-This proves the whole geometric continuity assertion, with no
-small-capacity step.
+## Part C. Complete internal C142 reference-input proof
 
-When \(A_0\) is legal CB, a global diffeomorphism preserves material
-path connectedness, complete-boundary connectedness and full-exterior
-connectedness. Hence every resulting \(D\) is legal CB. Use (4) with
-\(\eta_H=\varepsilon_H\) and \(\eta_V=\varepsilon_V\) from Sections
-3–4. The resulting fixed \(\delta_*>0\) proves the geometric part of
-(2); Section 5 gives (3) for those known walls with a genuinely
-nonanalytic point. No analogous condition is imposed on the unknown
-wall.
-
-## 7. Sphere input and precise scope of the new consumer
-
-For the optional spherical reference, part 3 of accepted
-788781237016f43a proves path connectedness and unboundedness of its
-full complex nonzero exterior under exactly that fact's P1/P2
-analytic premises. This supplies (W) in the statement here. No sphere
-series or critical-zero bridge is repeated, and no C142 conclusion
-is used or changed.
-
-The proof of the response criterion uses only the actual response
-error and material-measure error as continuity inputs, plus the fixed
-enclosing ball. In the C1 consumer, the precise differentiability
-requirement is the uniform control of \(D\Phi-I\) in (33)–(36) and
-the uniformly bounded change of variables in (38)–(40). Smooth
-members are required to remain in the original admissible class,
-but their second and higher derivatives have no common bound.
-The measure assertion needs only displacement control at the fixed
-smooth reference. No curvature estimate on the moving known wall
-or on the competitor has been introduced.
-
-This is not a proof that C1-small symmetric differences have small
-Newtonian capacity. The closure of a thin displaced-wall layer can
-retain a fixed positive-capacity surface patch as its thickness tends
-to zero. None of (29)–(42) uses such an implication.
-
-C137's full historical theorem retains its stated C4 map neighborhood,
-its two controlled walls, whole reference-kernel test, and strict
-source-error budget. Its independent fixed-load exterior response
-calculation already has the first-derivative weak-form mechanism
-used here. We do not lower the regularity of C137's entire theorem
-or claim that routine pullback continuity is new. The present
-proposition instead supplies a C1 geometric realization of the
-one-known-body response criterion under (W), against every legal
-CB competitor, and uses the accepted whole analytic-wall obstruction
-to close the smaller-competitor branch for specified nonanalytic
-known walls. W and genuine wall nonanalyticity remain explicit
-hypotheses; no density, genericity, frequency-uniform, or general-CB
-conclusion follows without them.
+Here is the entire 509-line stage11b8 PROOF.md as preserved within
+a19 and recovered identically from GM 6805d74715ec3663. Its SHA-256 is
+e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57.
+It is included verbatim. No step relies on an unverified sibling
+conclusion instead of this internal proof.
+
+Inside this bounded block, STATEMENT.md means the complete b8
+statement preserved at sources/b8/STATEMENT.md; its exact C0–C4
+are reproduced in the present statement. \(K=A_0\),
+\(U=U_K\), and \(O=O_K\) at the application interface.
+Its TASK.md and execution/status sentences are historical local
+references, not present instructions. Its holomorphic \(W\) is not
+the weak condition (W). The exact reviewed compact-cut and local
+complex-surface analytic-set statements are in C §1; their
+original source file and bindings are in sources/C142/.
+The old sub56 readings remain advice at their original byte scopes,
+not acceptance of this proof or the current integrated theorem.
+
+<!-- BEGIN COMPLETE VERBATIM STAGE11B8 PROOF -->
+# Proof: the weak zero-set interface for the exact C142 criterion
+
+Execution backend: PHAROS. Author: stage11b, continuation round 8.
+Status: **AUTHOR_UNVERIFIED**. All new steps below form one integrated
+candidate. No internal step is asserted to be an accepted fact.
+
+Throughout, the physical objects and C0–C4 are exactly those in
+STATEMENT.md. Write \(G=G_K\), \(U=U_K\), \(Z=Z_K\), and \(O=O_K\).
+The new argument uses no competitor obstacle.
+
+## 1. The exact external analytic input and its legitimate slices
+
+The external reference is the reviewed C142
+TRANSFERABLE_CRITERION.md, §2 and §3 through its sliced-germ conclusion
+(original lines 55–81). Its fixed identity is:
+
+    Commit: f4788f132341cad3e94de5e98ab789add29b72bb
+    Path:
+    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
+    SHA-256:
+    80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7
+    paper_id: local-C142
+    theorem_id: T_reference_criterion, carrying compact-cut and slice input
+    arXiv_id: not applicable
+    Original review run: 20261015T183053Z_461eca6eceb8
+    Original verdict: correct; critical_errors=[]; gaps=[]
+
+The complete compact-cut statement carried there is the following.
+If \(C\) is a closed connected pure one-dimensional complex analytic
+subset of
+\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)-coordinate
+is bounded over every bounded \(\mu\)-disk, and
+\[
+ |\operatorname{Im}(q_*(\mu-1)z)|\le L(1+|\mu|),\qquad
+ q_*>0,\quad r_0\ge4,\quad L\ge q_*r_0,                    \tag{1}
+\]
+then the presence of a point with real \(z>1\) forces \(z\) to be
+constant on \(C\). No proper projection, finite global sheet count,
+removable cut endpoint, radial graph, or trace on the cut is required.
+The same source carries the local analytic-set input: a proper common
+holomorphic zero set in a complex surface has a closed pure curve part,
+finitely many local parametrized branches, and closed analytic connected
+curve components. These are statements about complex surfaces, of
+complex dimension two.
+
+The source identifies the carrying proof as C140_PROOF.md,
+Lemmas 5.1–5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f,
+SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0,
+and the local construction as C139_PROOF.md §2.2,
+commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
+SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
+These earlier long carrying arguments are imported through the exact
+reviewed C142 input, rather than claimed as newly proved or newly read.
+
+Here is its specialization, with the hypotheses checked for the actual
+field. At a common zero \(W=W^\sharp=0\), put \(g_0=\Phi-qz\). The
+definitions in C2, with reflection taken on the entire product first, give
+\[
+ A=e^{ig_0},\qquad A^\sharp=e^{-ig_0}.
+\]
+Consequently, when \(|z|\ge Z_{\rm C2}\), where \(Z_{\rm C2}\) denotes
+the constant called \(Z\) in C2,
+\[
+ |z|e^{|\operatorname{Im}g_0|}
+       \le C e^{B(1+\|\omega\|)}.                         \tag{2}
+\]
+This bounds \(|z|\) on the common-zero set over every bounded angular
+subset, including the part \(|z|<Z_{\rm C2}\). Since
+\(Z_{\rm C2}\ge1\), taking logarithms and using C2b yields on the
+large-\(|z|\) part
+\[
+ |\operatorname{Im}(qz(v\cdot\omega-1))|
+ \le \log C+(B+C_\Phi)(1+\|\omega\|).
+\]
+On the remaining part, the direct bound is
+\(qZ_{\rm C2}(1+\|\omega\|)\). Thus a finite constant \(L_0\) gives
+\[
+ |\operatorname{Im}(qz(v\cdot\omega-1))|
+       \le L_0(1+\|\omega\|)                              \tag{3}
+\]
+on the whole common-zero set.
+
+Fix a real \(\omega_0\ne\pm v\), and take either full line of C3.
+Its points satisfy \(v\cdot\omega_\pm(\mu)=\mu\) and
+\(\|\omega_\pm(\mu)\|\le a_{\rm line}+b_{\rm line}|\mu|\).
+Equations (2)–(3) give the bounded-radius and phase conditions of
+(1) on that same-line common-zero set.
+
+This common-zero set is proper in
+\(\Omega_\sigma\times\mathbb C_\mu\).
+Indeed at \(\mu_0=v\cdot\omega_0\) and sufficiently large positive real
+\(z\), \(|e^{i\Phi(z,\omega_0)}|=1\), whereas
+\[
+ |S(z,\omega_0)|=|A(z,\omega_0)|
+       \le C e^{2B}/z<1.
+\]
+So \(W(z,\omega_0)\ne0\). Holomorphic identity on the connected
+complex surface excludes an open common-zero subset.
+
+If \(\sigma>0\), rescale \(z\) by \(\sigma\) in (1), use
+\(q_*=q\sigma\), and enlarge \(L\) to meet its displayed lower
+bound. If \(\sigma=0\) and the germ starts at a real \(b>0\), choose
+\(0<h<b\), restrict to
+\(\mathbb C_\mu\times(\mathbb C_z\setminus[-h,h])\), take the curve
+component containing the germ, and rescale by \(h\). This uses no
+trace on the artificial cut. The quoted local analytic-set input
+places each nonconstant common-zero germ in a closed connected pure
+curve component to which (1) applies.
+
+We have therefore obtained exactly the following sliced consequence:
+on either C3 line through a real \(\omega_0\ne\pm v\), every
+nonconstant holomorphic common-zero disk germ of \(W,W^\sharp\)
+through a point \((b,\omega_0)\), \(b>\sigma\) real, has constant
+\(z\)-coordinate. This is a statement on those two-dimensional
+complex slices. No assertion about arbitrary common curves in the
+three-dimensional complex product \(\Omega_\sigma\times Q\) is used.
+
+## 2. Excluding a regular real zero surface in the physical exterior
+
+Define the coordinate-axis set
+\[
+ \mathcal L=X\big((\sigma,\infty)\times\{v,-v\}\big).
+                                                               \tag{4}
+\]
+It is a union of two real analytic embedded curves. They may be
+noncompact; compact parameter intervals give a countable \(C^1\)
+curve cover of all of \(\mathcal L\).
+
+Suppose there were a nonempty embedded real analytic surface patch
+\(P\subset G\setminus\mathcal L\) on which \(U=0\), and with
+\(dU\ne0\) throughout after shrinking. We show a contradiction.
+No closed surface, separating property, Neumann trace, or physical
+competitor is assumed.
+
+Take any \(x_0\in P\) and use the real coordinates
+\((z,\omega)=X^{-1}(x)\). C0–C3 provide local biholomorphic
+complexifications. Since \(U=e^{i\theta_0}W\) on these real points,
+\(dW\ne0\) at the coordinate image of \(x_0\).
+
+A real analytic parametrization of \(P\) by two real variables has
+a holomorphic complexification with complex rank two. The
+restrictions of both \(W\) and \(W^\sharp\) to this complexification
+vanish identically: on the real parameter patch \(W=0\), and
+\(W^\sharp=\overline W=0\); applying the one-variable identity
+theorem successively to the two parameters gives the claimed
+holomorphic identities. The holomorphic implicit function theorem
+makes \(\{W=0\}\) a smooth complex hypersurface near the point.
+The rank-two parametrization is locally open in that hypersurface
+by the inverse function theorem. After shrinking, \(W^\sharp\)
+therefore vanishes on the whole local hypersurface \(\{W=0\}\).
+
+Write \(\omega_0=\omega(x_0)\) and \(b=z(x_0)>\sigma\).
+If \(W_z(b,\omega_0)=0\), then \(dW\ne0\) and the spanning property
+of the two C3 directions imply that one of
+\(d_\omega W(\ell_+),d_\omega W(\ell_-)\) is nonzero. On that same
+line, \(\partial_\mu W\ne0\), since \(v\cdot\ell_\pm\ne0\).
+The implicit function theorem gives a curve
+\(\mu=\psi(z)\) in \(\{W=0\}\), with \(z\) itself the parameter.
+It lies in the local common hypersurface just established, hence
+is also zero for \(W^\sharp\). This nonconstant-\(z\) germ
+contradicts §1. Thus \(W_z(b,\omega_0)\ne0\).
+
+Each of the two lines now gives a holomorphic graph
+\(z=\psi_\pm(\mu)\) in the common hypersurface. By §1 each graph
+has constant \(z\). Differentiating its defining equation gives
+\(d_\omega W(\ell_+)=d_\omega W(\ell_-)=0\).
+Those directions span the complex angular tangent plane, so
+\[
+ d_\omega W=0,\qquad dW=W_z\,dz,\qquad W_z\ne0            \tag{5}
+\]
+at the point. This reasoning applies at every point of a sufficiently
+small connected patch of \(P\). Since \(dW\) annihilates its real
+tangent plane, (5) makes \(dz\) vanish on that plane. Integration
+along paths in a connected parameter disk shows that \(z=b\) is
+constant on the patch.
+
+The angular projection of this patch is open in \(\mathbb S^2\).
+Indeed the tangent derivative of the coordinate map is injective,
+its \(z\)-component vanishes, and both the patch and the angular
+space have real dimension two. The real inverse function theorem
+therefore applies to the angular projection. Hence
+\(W(b,\omega)=0\) on an open real angular patch. Its real analytic
+restriction to the connected sphere is identically zero:
+\[
+ \int_{\mathbb S^2}|W(b,\omega)|^2\,d\Omega=0.
+\]
+C4 forces \(b=b_0\). C0 then puts every point of the patch on
+\(\partial K=X(\{b_0\}\times\mathbb S^2)\), contrary to \(P\subset G\).
+
+We have proved that no such regular real analytic zero surface
+exists in \(G\setminus\mathcal L\). Only \(b>\sigma\) and
+\(b\ne b_0\) were needed for an exterior point; no assumption that
+the physical exterior equals the side \(z>b_0\) was inserted.
+The two slices were used only after a whole common hypersurface
+had been obtained from two real surface parameters.
+
+## 3. A fixed real phase and its entire critical nodal subset
+
+The physical asymptotic \(U=p+O(|x|^{-1})\), \(|p|=1\), supplies
+a point \(x_*\in G\) with \(U(x_*)\ne0\). Choose a constant real
+\(\alpha\) so that \(e^{-i\alpha}U(x_*)=|U(x_*)|>0\), and set
+\[
+ f=\operatorname{Re}(e^{-i\alpha}U),\qquad
+ h=\operatorname{Im}(e^{-i\alpha}U).                       \tag{6}
+\]
+Both are real analytic on \(G\), and both solve the real Helmholtz
+equation there. This follows from C1 and the real coefficients of
+\(\Delta+k^2\). In particular \(f\) is not identically zero.
+The operation (6) is an analysis of the same measured field,
+not another incident field.
+
+No point of connected \(G\) can be an infinite-order zero of \(f\).
+If all Taylor coefficients vanished, analyticity would give zero
+on a neighborhood, and real analytic identity on connected \(G\)
+would contradict \(f(x_*)>0\).
+
+We prove directly that
+\[
+ E=\{x\in G:f(x)=0,\ \nabla f(x)=0\}                       \tag{7}
+\]
+has a countable \(C^1\) curve cover. In particular this covers the
+full complex critical nodal set
+\(\{U=0,\nabla U=0\}\). All complex critical zeros are retained,
+even though \(E\) can be larger than that set.
+
+For each integer \(m\ge2\), let \(E_m\) consist of the points where
+all derivatives of \(f\) of total order less than \(m\) vanish,
+and at least one derivative of order \(m\) does not vanish.
+Then \(E=\bigcup_{m\ge2}E_m\).
+
+Fix \(a\in E_m\). In \(y=x-a\), let \(P_m(y)\) be the nonzero
+homogeneous degree-\(m\) term of the Taylor expansion of \(f\).
+The degree-\(m-2\) term of
+\((\Delta+k^2)f=0\) is just \(\Delta P_m\):
+terms of degree less than \(m\) in \(f\) are absent, and \(k^2f\)
+has degree at least \(m\). Hence
+\[
+ \Delta P_m=0.                                           \tag{8}
+\]
+
+Consider the real vectors
+\(\nabla(\partial^\beta f)(a)\) with \(|\beta|=m-1\).
+They span a space of dimension at least two. To prove this,
+they cannot all be zero, because some order-\(m\) derivative
+is nonzero. If their span were a line, choose orthonormal
+coordinates in which that line is the first coordinate axis.
+The same rank statement holds for directional derivatives
+in the rotated coordinates: the order-\(m\) derivative tensor
+transforms multilinearly. Its symmetry implies that every
+component containing an index \(2\) or \(3\) vanishes. Indeed
+place that index last, so that it is a transverse component
+of one of the displayed gradient vectors. Therefore
+\(P_m(y)=c\,y_1^m\), with \(c\ne0\). But
+\(\Delta P_m=c\,m(m-1)y_1^{m-2}\ne0\), contradicting (8).
+
+Select two multiindices \(\beta,\gamma\) of order \(m-1\) whose
+gradients are independent at \(a\). On a sufficiently small
+neighborhood \(V_a\subset G\), the simultaneous zero set
+\[
+ \{\partial^\beta f=0,\ \partial^\gamma f=0\}\cap V_a
+                                                               \tag{9}
+\]
+is an embedded real analytic curve, by the rank-two implicit
+function theorem. Every point of \(E_m\cap V_a\) lies in (9),
+since its order-\((m-1)\) derivatives vanish. This is a cover
+of the order-\(m\) stratum; it does not assert that (9) covers
+all orders near \(a\).
+
+The neighborhoods \(V_a\), \(a\in E_m\), form an open cover of
+the subspace \(E_m\) of \(\mathbb R^3\). A second-countable space
+and each of its subspaces are Lindelöf: from a countable base,
+select for each basis element contained in a member of an
+open cover one such member. The resulting countable selection
+covers. Thus countably many \(V_a\) suffice for each \(m\).
+Each curve (9) is locally a graph over an open real interval;
+exhausting its parameter interval by countably many compact
+subintervals gives a countable cover by \(C^1\) images of compact
+intervals. Taking the countable union over \(m\) proves the claim
+for \(E\), with every finite multiplicity retained.
+
+This argument supplies the required critical-nodal-set estimate
+internally. No real-analytic stratification or external nodal
+dimension theorem is being assumed.
+
+## 4. The regular phase surfaces and rank-one common zeros
+
+Consider the regular zero set of the chosen real phase away
+from the coordinate axes,
+\[
+ R_f=\{x\in G\setminus\mathcal L:f(x)=0,\ \nabla f(x)\ne0\}.
+                                                               \tag{10}
+\]
+The implicit function theorem gives it a countable atlas of real
+analytic surface graph charts
+\(\varphi:V\longrightarrow R_f\), where each \(V\subset\mathbb R^2\)
+is a connected open disk. Countability follows by the same
+second-countable cover argument used in §3. Shrink each graph
+chart inside \(G\setminus\mathcal L\); this is possible because
+the inverse coordinate map is continuous and
+\(\{v,-v\}\) is closed in the sphere.
+
+On one such chart put \(H=h\circ\varphi\). This is real analytic
+on the connected disk \(V\), and it is not identically zero.
+If it were, \(f=h=0\) on the whole surface graph, so \(U=0\)
+there; moreover \(df\ne0\) gives \(dU\ne0\) there. This would
+be the surface patch excluded by §2.
+
+Here is an elementary countable curve cover of \(\{H=0\}\).
+Every zero has a finite order \(j\ge1\), by real analyticity and
+nontriviality on connected \(V\). Fix the order-\(j\) stratum.
+At one of its points \(t\), choose a multiindex \(\delta\) of
+length \(j\) with \(\partial^\delta H(t)\ne0\), choose an index
+\(i\) with \(\delta_i>0\), and put \(\eta=\delta-e_i\).
+Then
+\[
+ \partial^\eta H(t)=0,\qquad
+ \partial_i(\partial^\eta H)(t)=\partial^\delta H(t)\ne0.
+                                                               \tag{11}
+\]
+The zero set of \(\partial^\eta H\) near \(t\) is therefore a
+real analytic curve in the parameter plane. It contains all
+nearby points of the order-\(j\) stratum, because derivatives
+of order \(j-1\) vanish at those points. Use a countable
+subcover for this stratum, then take the union over \(j\).
+Compact interval exhaustions of the resulting curves and
+composition with \(\varphi\) yield a countable \(C^1\) curve
+cover of \(\varphi(\{H=0\})\) in physical space.
+
+This includes the rank-one common-zero points at which the
+tangential first derivative of \(H\) is zero: equation (11)
+uses the first nonzero derivative of whatever finite order
+is required. It also covers rank-two common zeros. Points
+where \(\nabla f=0\), even if \(\nabla U\ne0\), already lie
+in \(E\) and were covered in §3.
+
+Every point of the physical complex zero set \(Z\) is now covered.
+If it lies on \(\mathcal L\), use §2's two axis curves. Otherwise,
+if \(\nabla f=0\), use §3. In the remaining case it belongs to
+a chart in (10) and has \(H=0\), so §4 applies. Thus there
+are \(C^1\) maps \(\gamma_\ell:[0,1]\to\mathbb R^3\),
+\(\ell\in\mathbb N\), such that
+\[
+ Z\subset\bigcup_{\ell=1}^{\infty}\gamma_\ell([0,1]).
+                                                               \tag{12}
+\]
+Affine reparametrization of compact intervals gives the displayed
+common parameter domain; a singleton may use a constant map.
+
+A \(C^1\) map on a compact interval is Lipschitz. Subdividing
+\([0,1]\) into \(N\) equal intervals covers its image by \(N\)
+sets of diameter at most \(L/N\), where \(L\) is a fixed Lipschitz
+constant. The sum of squared diameters is at most \(L^2/N\).
+Taking \(N\to\infty\) proves that each image has zero
+two-dimensional Hausdorff measure. Countable subadditivity in
+(12) gives \(\mathcal H^2(Z)=0\), and the same covering with
+cubes proves zero three-dimensional Lebesgue measure.
+Continuity of \(U\) makes \(Z\) relatively closed in \(G\).
+
+There is no assertion that the cover (12) is locally finite,
+that its curves lie in \(Z\), or that they have uniformly
+bounded lengths. No such assertion will be needed.
+
+## 5. Direct polygonal nonseparation for a countable curve cover
+
+We give the needed topological implication in full. Let
+\(B\subset G\) be an open Euclidean ball, and take
+\(a,b\in B\setminus Z\). For a fixed \(a\), call \(c\in B\)
+bad if the segment \([a,c]\) meets \(Z\). If \(q\) is such an
+intersection, then \(q\ne a\) and, by (12),
+\(q=\gamma_\ell(t)\) for some \(\ell,t\). Since \(q\) lies on
+the segment, there exists a finite \(\lambda\ge1\) such that
+\[
+ c=a+\lambda(\gamma_\ell(t)-a).                            \tag{13}
+\]
+For each integer \(n\ge2\), the map
+\[
+ F_{a,\ell,n}:[0,1]\times[1,n]\longrightarrow\mathbb R^3,
+ \qquad F_{a,\ell,n}(t,\lambda)
+       =a+\lambda(\gamma_\ell(t)-a)                       \tag{14}
+\]
+is Lipschitz on its compact rectangle. Its image has zero
+three-dimensional Lebesgue measure. For completeness, divide
+the rectangle into at most \(C_nN^2\) squares of diameter
+at most \(C_n/N\). Lipschitz continuity puts each image
+inside a ball of radius at most \(C'_{a,\ell,n}/N\).
+The sum of the ball volumes is at most
+\(C''_{a,\ell,n}/N\), which tends to zero. This proves
+the claimed measure-zero image without a dimension theorem.
+
+Equations (13)–(14) place all bad \(c\) for \(a\) in a countable
+union of zero-volume sets. The same is true for \(b\).
+Choose \(c\in B\) outside these two unions, possible because
+\(B\) has positive volume. Then both \([a,c]\) and \([c,b]\)
+avoid \(Z\), and they stay in \(B\) by convexity. Thus any
+two points of \(B\setminus Z\) are joined there by a path
+of at most two straight segments.
+
+We pass from balls to the arbitrary connected open exterior \(G\).
+First, any connected open subset of Euclidean space is polygonally
+connected: the points reachable from a fixed point by finite
+polygonal paths form a relatively open subset, and its complement
+is relatively open too, since a small ball is convex. Connectedness
+makes the reachable subset the whole domain.
+
+Take a polygonal path in \(G\) from any \(a\in O\) to any
+\(b\in O\). Compactness of its image provides an ordered finite
+chain of balls \(B_1,\ldots,B_N\subset G\), containing the
+successive path pieces, with \(a\in B_1\), \(b\in B_N\), and
+nonempty open consecutive intersections. One can obtain the
+chain by a finite subdivision of the parameter interval
+subordinate to the pullback of a ball cover; a common subdivision
+point belongs to the two consecutive balls.
+
+Because \(Z\) has zero volume, choose
+\(a_i\in(B_i\cap B_{i+1})\setminus Z\) for \(1\le i<N\).
+Put \(a_0=a\), \(a_N=b\). The local two-segment result joins
+\(a_{i-1}\) to \(a_i\) inside \(B_i\setminus Z\).
+Concatenating these finitely many paths gives a polygonal path
+in \(O\) from \(a\) to \(b\). Thus \(O\) is polygonally path
+connected. It is open because \(U\) is continuous and \(G\)
+is open.
+
+This proof permits infinitely many curve pieces, unbounded curve
+pieces before compact exhaustion, and arbitrarily complicated
+accumulation within the cover. The sum of the exceptional
+sets in (14) stays countable. No finite number of crossings,
+positive lower bound on separations, or compactness of \(Z\)
+was assumed. All balls lie inside \(G\); accumulation at the
+excluded \(\partial K\) or at \(\Sigma\subset K\) is never
+adjoined to \(Z\). This also explains why no limit at the
+reference wall, or extra smoothness of a separator, is needed.
+
+Sections 2–5 in particular prove the route formulated in TASK.md
+by contraposition: for a nontrivial analytic Helmholtz field,
+if its zero set separated this connected three-dimensional
+domain, it could not be confined to the critical phase set,
+the two coordinate curves, and the zero subsets of nontrivial
+analytic restrictions on regular phase surfaces. Hence one
+such restriction would have to vanish on a surface patch.
+That patch has \(dU\ne0\) and lies off the axes, exactly the
+local object consumed by C142.
+
+## 6. Unboundedness and the full compact-\(H^1\) consumer
+
+The actual outgoing asymptotic provides constants \(C_\infty,R_0\)
+such that \(K\subset B_{R_0}\) and
+\[
+ |s_K(x)|\le C_\infty/|x|\quad (|x|\ge R_0).
+\]
+Choose \(R_1\) large enough that \(R_1\ge R_0\) and
+\(C_\infty/R_1\le1/2\). Since the incident coefficient is one,
+\[
+ |U(x)|\ge |p(x)|-|s_K(x)|\ge\tfrac12
+       \quad (|x|\ge R_1).                               \tag{15}
+\]
+Thus \(O\) contains the entire far exterior. Combined with
+§5, it has one connected component, and that component is
+unbounded.
+
+Now let \(M,w\) have exactly the properties in part 3 of the
+statement, including both full-exterior identities (F).
+As \(M\) is a union of complete components of the nonempty
+connected \(O\), either \(M=\varnothing\) or \(M=O\).
+If \(M=O\), compact essential support gives a radius \(R_2\)
+such that \(w=0\) almost everywhere outside \(B_{R_2}\).
+The field identity in (F) and (15) instead give
+\(|w|\ge1/2\) almost everywhere on, for example, any positive
+volume annulus outside \(B_{\max(R_1,R_2)}\).
+This is a contradiction. Hence \(M=\varnothing\) and (F)
+gives \(w=0\) almost everywhere on all of \(G\).
+
+By hypothesis \(w=0\) almost everywhere in \(K\).
+The compact smooth boundary \(\partial K\) has zero
+three-dimensional measure: finitely many smooth graph charts
+cover it, and each such graph has zero volume. Therefore
+\(w=0\) almost everywhere on \(\mathbb R^3\), so it is the
+zero \(H^1\) element, with zero weak gradient as well.
+The zero extension of an \(H_0^1(B_R)\) element has precisely
+the required global \(H^1\) meaning, so the stated variant
+follows.
+
+Both field and gradient identities have remained on the full
+\(G\), and material-side zero and compact support were explicit
+hypotheses. The proof does not obtain these identities from a
+weak limit, derive component selection from a formal mask, or
+erase a distributional interface source. Those are obligations
+of a separate application. No capacity estimate, convergence
+argument, or competitor classification occurs in this proof.
+
+## 7. Scope of the result
+
+This completes the author proof of the single conditional
+proposition under the exact C0–C4 reference conditions and the
+reviewed C142 analytic carrying input. The new content is the
+interface from arbitrary actual complex zeros to a regular
+patch or a countable curve cover, followed by nonseparation
+and the complete compact-fragment conclusion.
+
+It preserves the full complex extension, both full reflections,
+all-angle growth, both legitimate rulings, and the independent
+C4 certificate. It proves no such input for references outside
+the criterion, and does not alter the accepted quartic
+small-cut-product-extension obstruction. The original
+sphere bridge is not a predecessor and has not been changed.
+The general N, X, and CB conclusions remain open.
+
+No fact_submit was called. The original correct review
+identifies the imported analytic input; it does not verify
+the new argument above.
+<!-- END COMPLETE VERBATIM STAGE11B8 PROOF -->
+
+## Part A. Applications to the actual neighborhoods
+
+### A.1 The C1 neighborhood under an independent weak reference
+
+Fix a legal CB reference \(A_0\) satisfying (W) and fixed
+\(R<S<L\). Part R has produced \(\varepsilon_H,\varepsilon_V>0\)
+depending only on \(A_0,k,d,R,L\). Apply Part F with those two
+tolerances. It gives \(\delta_*>0\), depending only on the data in
+statement part 2, for all maps in \(\mathfrak D_S\) with
+\(t(\Phi)<\delta_*\). Their images are legal CB and lie in \(B_R\),
+and their actual zero extensions satisfy (R1).
+For every legal CB \(B\) with the same complete FF4 data, Part R
+then gives \(O_D=\varnothing\) and, if \(B\ne D\),
+\(\overline B\Subset D\).
+
+This composition uses Part F exactly as a forward continuity theorem;
+(W) enters through Part R alone. There is no additional condition on
+the size, norm, topology, geometry, or location of \(B\).
+Only the known \(D\) is an image of the reference. No step asserts
+that these maps give small capacity of the closed symmetric difference.
+
+### A.2 The distinct accepted capacity alternative
+
+Fix any admissible \(A_0,k,d,R\) satisfying (W). Apply exactly
+part 1 (T1) of native fact 788781237016f43a. Its hypotheses are
+the same fixed coefficient-one \(p\), admissible reference with
+(W), fixed enclosing \(B_R\), legal known \(D\), and
+\[
+ \operatorname{cap}_N(\overline{D\triangle A_0})
+           <\varepsilon_{\rm out}(A_0,k,d,R).
+\]
+They are precisely (C2). Its conclusion is (R2), for every
+matching legal CB \(B\), with no initial budget on \(B\).
+The closure in this capacity premise is retained.
+No capacity proof is repeated, and neither response closeness
+nor a thin wall layer is substituted for that premise.
+This establishes the second alternative in part 2.
+
+### A.3 One NA-point gives the full fiber at either radius
+
+The accepted assertion used in R.5 is the first assertion of
+conclusion 1 of fact 9777c4cd61c4e2fd: whenever
+\(D_-\Subset D_+\) is an original legal strictly nested CB pair
+for the same fixed \(k,d\), coefficient-one \(p\), actual outgoing
+sound-soft fields, and equal complete complex FF4 data, the entire
+original outer wall \(\partial D_+\) is a real analytic embedded
+hypersurface. Its hypotheses include no nonvanishing-gradient
+condition on that wall. Critical zeros are included.
+Later lifting, divisibility, jet-source, and radiation conclusions
+are not invoked.
+
+Take any \(D\) in (R1), its C1 realization, or (C2), and any
+\(B\in\mathcal F_{k,d}(D)\). If \(B\ne D\), Part R or A.2 has
+already given the original strict pair \(\overline B\Subset D\).
+Set \(D_-=B,D_+=D\). Both materials, complete smooth embedded
+one-sided walls, and own exteriors have the connectedness required
+by the native assertion; material path connectedness is part of
+legal CB. The same \(k,d,p\), outgoing fields, and complete FF4
+normalization are exactly the native ones. Its entire-outer-wall
+conclusion contradicts (NA) on the actual known \(D\).
+Thus the fiber is \(\{D\}\).
+
+The point in (NA) need not be fixed in advance, and its location
+does not enter any neighborhood threshold. This is the inherited
+a19 NA-point interface in the correct inner/outer order.
+No HNS, Malgrange proof, unknown-inner response estimate, extra
+illumination, or uniform collar has been substituted for the
+accepted assertion. Without (NA), R.5 leaves precisely the smaller
+branch; it does not close the analytic-known-wall case.
+
+### A.4 C142 pays W and hence both neighborhood conclusions
+
+Fix exactly the legal reference \(K\) and independently certified
+C0–C4 in the statement, with the stated reviewed C142 analytic input.
+The internal Part C proves the countable compact-curve cover and
+\(\mathcal H^2(Z_K)=0\), polygonal path connectedness of \(O_K\),
+and the full compact-fragment conclusion (CF). Its outgoing
+estimate C (15) shows that \(O_K\) contains a whole far exterior.
+Its only connected component is consequently unbounded. This is
+precisely (W) for \(A_0=K\), without asserting that the physical
+field has no zeros.
+
+Choose any \(R\) with \(\overline K\subset B_R\), any \(L>R\),
+and any \(S\in(R,L)\). Apply Part R with \(A_0=K\) to obtain
+the response thresholds and conclusion (R2). Apply A.1 to obtain
+the ordinary C1 neighborhood with the same conclusion, since \(K\)
+is legal CB. Separately apply A.2 with \(A_0=K\) to obtain the
+capacity neighborhood. In each of them A.3 proves singleton fiber
+for the known members satisfying (NA). These are the quantifiers
+of statement part 4, and the radii are chosen before either actual
+\(D\) or arbitrary competitor \(B\).
+
+The derivative-stratum, rank-one restriction, axes, and polygonal
+steps are fully internal in Part C; its new weak bridge has no
+native fact_id. The holomorphic continuation is the actual same-p
+field on its complete product; its full reflection is formed before
+either ruling restriction; all complex angles, finite
+multiplicities, and the independent whole-layer C4 are retained.
+No new reference geometry, no weakened product domain, and no
+conclusion for a reference lacking these certificates is supplied.
+The C142 quartic small-cut whole-product obstruction keeps its
+existing precise scope.
+
+### A.5 Sphere supplies W only through accepted part 3
+
+Fix \(k,a>0,c,d,R\) and the entire P1/P2 stated above.
+Part 3 of native fact 788781237016f43a states that the actual
+sphere's full complex nonzero exterior is path connected,
+unbounded, and contains a complete far exterior. It also retains
+the critical/ramified meridional zeros and both axes under exactly
+P1/P2. This supplies (W) for \(A_0=B_a(c)\).
+
+For every \(L>R\), Part R now gives (R1)–(R2). For every
+\(S\in(R,L)\), Part F and A.1 give their C1 realization.
+A.2 supplies the separate accepted capacity alternative
+(equivalently its sphere T3 corollary), and A.3 supplies the
+NA-point exit at those same thresholds.
+No sphere-series or meridional-zero proof is repeated.
+The reference sphere is analytic; (NA) is imposed on the actual
+known \(D\). All choices are fixed-\(k,a,c,d\) choices, with no
+frequency/radius uniformity. The exact-ball all-frequency
+C139 result remains its existing historical result.
+
+### A.6 The spectral alternative stays at capacity scope
+
+If additionally \(\lambda_2(A_0)>k^2\), invoke only
+part 2 (T2) of native fact 788781237016f43a, with its possibly
+smaller \(\varepsilon_{\rm full}(A_0,k,d,R)\).
+Its original hypotheses and closed-symmetric-difference capacity
+condition are the ones in statement part 6. The native conclusion
+is the full singleton fiber without (NA). No new spectral
+stability or two-real-directions proof is needed or supplied.
+
+Although Parts F and R provide a different geometric entry,
+they have not been used to weaken the spectral theorem's premise.
+In particular no \(\lambda_2\)-based singleton assertion is made
+for every \(D\) satisfying only (R1), nor for every C1-small image.
+For a C142 or sphere reference this spectral alternative requires
+the same independently supplied second-eigenvalue condition and
+the accepted capacity threshold.
+
+## Status, source credit, and exact remaining scope
+
+This completes the one author-level conditional theorem. The pure
+forward part needs no W; the inverse response consumer does.
+The new weak-reference and topology interfaces do not claim new
+ownership of C043's original-amplitude mass, full binary mask,
+entire-gradient or complete-component mechanisms; C137's fixed
+single-body outgoing weak-form budget and the standard pullback
+method also retain their original credit. C029 already supplied a
+particular \(C^3\)-near-\(B_{4/k}\) arbitrary-competitor class.
+No first-ever nonball/nonanalytic-neighborhood claim is made.
+
+The separate response and capacity alternatives retain the actual
+unit input and the complete hidden/source accounting. General W
+for an arbitrary reference, analytic-known-wall closure without an
+independent exit, density/genericity, uniform radii, and the full
+all-CB/SC target remain outside the assertion. Independent n19 and
+b8 reviews apply only to their exact versions and are advice;
+none is a verdict on this integration. A later whole native
+verification, if allocated by main, must read this complete object.
```

### RESULT.md

```diff
--- a19/RESULT.md
+++ integrated/RESULT.md
@@ -1,90 +1,106 @@
-# Result: the NA-point revision of the complete reference consumer
+# Result: one complete reference-to-response neighborhood consumer
 
-Worker stage11a, continuation round19. Execution backend: PHAROS.
-**AUTHOR_UNVERIFIED — complete revised integrated candidate.**
-Native fact_submit calls in this round: **0**.
-
-The finite revision is complete. For a fixed admissible reference
-\(A_0,k,d,R\) satisfying the independent weak-reference condition
-(W), the same positive radius
-\(\varepsilon_{\rm out}(A_0,k,d,R)\) from accepted
-788781237016f43a gives a singleton complete FF4 fiber for every
-legal known \(D\) with
-\[
- \overline D\subset B_R,\qquad
- \operatorname{cap}_N(\overline{D\triangle A_0})
-      <\varepsilon_{\rm out},
-\]
-provided the actual full embedded wall of \(D\) is not a real
-analytic hypersurface germ at at least one point. The competitors
-are **all** legal CB obstacles for the original fixed unit plane.
-No second-eigenvalue hypothesis or unknown-inner norm is required
-for this NA-point alternative.
-
-The stronger exit is inherited. T1 of 788781237016f43a forces every
-different matching \(B\) to satisfy \(\overline B\Subset D\).
-Conclusion 1 of accepted **9777c4cd61c4e2fd**, applied with inner
-\(B\) and outer \(D\), then makes the entire \(\partial D\)
-real analytic, including critical zeros. This contradicts the
-embedded-wall NA-point hypothesis. No bad parametrization, HNS
-regular-point selection, or new Malgrange proof is involved.
-
-The complete 509-line stage11b8 C142 weak-reference bridge remains
-verbatim internal mathematics. Its exact 45-line C0–C4 block,
-actual complex domains, all-angle estimates, both rulings, C4,
-critical multiplicities and full compact-\(H^1\) consumer are intact.
-This bridge and the new integrated application remain
-**AUTHOR_UNVERIFIED until one whole native gate**.
-The accepted status of either predecessor does not accept them.
-
-Without a wall condition, the original pure smaller-\(B\)
-conclusion remains. The independent
-\(\lambda_2(A_0)>k^2\) alternative retains its own possibly smaller
-radius. The fixed-sphere consequence retains complete P1/P2
-byte for byte and uses the original
-\(\varepsilon_{\rm sph}(k,a,c,d,R)\); the actual \(D\), rather than
-the analytic reference sphere, supplies NA-point. No radius
-uniform in frequency/size is claimed.
-
-## Dependencies and reading status
-
-The complete direct predecessor list is
-**788781237016f43a, 9777c4cd61c4e2fd**.
-e069ec44db95bf21 remains a predecessor of the capacity fact and
-is not a separate premise here. Both native statements were
-retrieved; the whole capacity statement and the complete
-assumptions/first conclusion of 9777 were read. Historical
-author-candidate headers do not override their accepted graph status.
-
-Sub56's completed independent integration report was read before
-publication. It found no carrying gap in the exact old NA-patch
-packet and explains the same fact-supported replacement. Its
-approval scope remains those old bytes; it is ADVICE_ONLY and
-does not purport to review this new version. Sub58's completed
-source note and main's direction were read. Source history is
-attributed to Malgrange and the native 9777 result; HNS remains
-historical comparison for the weaker preserved argument.
-
-## Preservation, checks and handoff
-
-The old NA-patch directory and GM 4c9cf63b1dd80c8e remain unchanged.
-EXACT_DIFF.md records full old/new hashes and unified text
-differences; SHA256SUMS binds this new complete packet.
-The author checked the assembled S/P, the direct native hypothesis
-map, the unchanged radii and competitor quantifiers, the entire b8
-proof, C0–C4 and sphere P1/P2 byte comparisons, exact native statement
-snapshots, and preservation of the old manifest. These checks are
-not a native mathematical verdict.
-
-C043/C029/C084/C137/C139/C142 and stage11b8 keep their original
-mechanism attribution. No general analytic-known-wall conclusion,
-arbitrary-reference (W), new geometry certification, density,
-genericity, added data or original all-CB theorem is asserted.
-No n19 response/\(C^1\)-topology hypothesis is introduced.
-
-Route worth continuing: **yes**.
-Recommended next step: main's whole reading and, at its later
-choice, one whole native gate for this complete C142/application
-packet with the two direct predecessors above. No accepted capacity
-or outer-wall proof needs replay, and no fragment gate or new reader
-was launched here. The bounded assignment finishes naturally.
+Worker stage11a, continuation round20. Execution backend: PHAROS.
+**AUTHOR_UNVERIFIED — complete integrated author theorem.**
+Native fact submissions: **0**. Route worth continuing: **yes**.
+
+The assignment is completed as one theorem, with its assumptions
+separated and all required author-level mathematics internal.
+
+For every fixed smooth admissible reference, the pure forward
+part proves actual same-p zero-extension continuity in full
+\(H^1(B_L)\) and material-volume continuity under smooth ambient
+diffeomorphisms sufficiently small in C1 and fixed outside
+\(B_S\), \(R<S<L\). This part has **no W or nonzero-set hypothesis**.
+The full outgoing load and inverse are retained. Fixed-function
+strong continuity of composition returns the pullback estimate
+to physical coordinates; neither higher map derivative bounds
+nor an Eulerian linear rate is asserted.
+
+Under the independent W condition, a sufficiently small joint
+actual response/material-volume neighborhood of the known legal
+\(D\) forces every distinct same-FF4 legal CB competitor \(B\)
+strictly inside \(D\), with the complete \(O_D\) empty.
+The competitor has no initial budget. The proof propagates error
+from the prescribed input ball before confining competitors,
+then retains the full hidden restriction, original-amplitude
+mass, material error, binary mask, all gradient components, and
+quotients on complete nonzero components.
+
+The forward part realizes that criterion in an ordinary C1
+neighborhood when the reference is itself legal CB.
+The accepted 788781 capacity neighborhood remains a separate
+alternative, with its exact closed-symmetric-difference condition.
+No inference from a thin or C1-small wall layer to small capacity
+is made.
+
+In either neighborhood, one genuinely nonanalytic point of the
+actual known embedded wall yields singleton full FF4 fiber by
+the first whole-outer-wall conclusion of accepted 9777, with
+inner \(B\), outer \(D\). Critical zeros are included. Without
+that condition the smaller competitor remains a logical
+possibility. The independent lambda2 alternative is stated
+only at its already accepted capacity scope.
+
+The complete 509-line b8 C142 proof and exact C0–C4 are included
+unchanged. That internal argument supplies W and hence the
+response, C1, and capacity applications. The sphere application
+supplies W only through accepted 788781 part 3 under its exact
+P1/P2. Neither input is automatic for arbitrary references.
+
+## What is new in this integration
+
+The new explicit interface is a pure forward continuity theorem
+without W, together with its full proof and a hypothesis audit,
+followed by the independently W-based inverse consumer.
+C142 is then connected to the actual ordinary shape neighborhood
+as well as the separate capacity neighborhood.
+The n19 and b8 propositions remain internal author arguments,
+not invented accepted predecessors.
+
+The full direct native list is:
+4cd51a75ed22d09d, e069ec44db95bf21,
+9777c4cd61c4e2fd, 788781237016f43a.
+C043 owns the mass/mask/gradient/component mechanism; C137 and
+standard forward analysis own the weak-form pullback method;
+the NA-point exit is inherited. C029 already had a specific
+C3-near-\(B_{4/k}\) arbitrary-competitor class. No world-first
+nonball/nonanalytic-neighborhood assertion is made.
+
+## Audit and independent status
+
+The author self-audit found no unresolved carrying gap in the
+assembled theorem. This is not a verifier verdict.
+The complete sub58 n19 review was read after it became available;
+it found no carrying gap at its exact five-file scope.
+Its two wording clarifications are implemented explicitly:
+the annulus estimate controls the full ambient gradient,
+and the difference identity is derived from equality on E and
+the complete hidden decomposition.
+Sub56's completed b8 and old a18 integration reviews were also
+read and retain only their exact earlier scopes.
+No independent review of this new assembled packet is claimed.
+
+The completed primary prior-scope report was read before
+publication. Its limited literature search supplies no worldwide
+novelty claim. It preserves the positive C029/C043/C137/C139
+cases and distinguishes the two-controlled-candidate
+Stefanov–Uhlmann and HNS comparison classes from the present
+arbitrary-competitor quantifier. Those papers are not new
+logical premises of this proof.
+
+All required files are under
+results/launch-20261021/N_INTEGRATED_REFERENCE_RESPONSE_CONSUMER/.
+SOURCE_SCOPE.md distinguishes direct facts, internal author
+arguments, historical inputs, and advisory reviews.
+CHANGE_NOTE.md explains every substantive integration change.
+EXACT_DIFF.md provides unabridged literal differences, and the
+source bindings and SHA256SUMS record exact recovery and reuse.
+The original GMs and available original files are unchanged.
+
+General analytic-known-wall closure, arbitrary-reference W,
+density/genericity, frequency-uniform radii, new physical
+constructions, and the all-CB/SC target are not established.
+No fact_submit or separate fragment submission is made.
+Main's next step is one whole reading and, only if later allocated,
+one whole native gate of this integrated object.
```

### SOURCE_SCOPE.md

```diff
--- a19/SOURCE_SCOPE.md
+++ integrated/SOURCE_SCOPE.md
@@ -1,247 +1,240 @@
-# Source scope and direct dependency boundary
+# Source scope, internal proof obligations, and review boundary
 
-Worker stage11a, continuation round19. Execution backend: PHAROS.
-**AUTHOR_UNVERIFIED — complete revised consumer.**
-Project-relative paths begin results/, control/, or literature/;
-sources/ paths are relative to this packet. This is a finite revision
-of round18 GM 4c9cf63b1dd80c8e, not a new outer-wall theorem.
-
-## What changed and what remains unverified
-
-The additional known-wall condition is now (NA-point): at least one
-point of the actual embedded complete wall of \(D\) has no real
-analytic hypersurface germ. A badly chosen smooth parametrization
-does not establish this property. The stronger geometric exit is
-inherited from accepted fact 9777c4cd61c4e2fd, conclusion 1. It covers
-critical zeros and is applied only after the accepted capacity
-reduction gives the original strict pair with inner \(B\), outer \(D\).
-
-The complete stage11b8 C142 weak-reference proof remains internal
-author mathematics, reproduced verbatim in PROOF Part I. The new
-integrated candidate remains AUTHOR_UNVERIFIED until one whole native
-gate. Neither the inherited wall result, the accepted capacity result,
-nor a completed independent reader's opinion accepts this candidate.
-
-The old packet
-results/launch-20261021/N_ANALYTIC_REFERENCE_NONANALYTIC_WALL_CONSUMER/
-and its GM 4c9cf63b1dd80c8e are unchanged. Its 20-file SHA256SUMS
-manifest was checked before this revision and is checked again at
-completion. That packet retains the complete HNS NA-patch proof and
-its source excerpts.
-
-## Complete direct native predecessor list
-
-1. **788781237016f43a**, *One-body capacity exclusion from a reference
-   with no bounded nonzero component*. Its complete native statement
-   was retrieved and read this round. T1 supplies the original
-   \(\varepsilon_{\rm out}(A_0,k,d,R)>0\), for the independently
-   supplied (W), a fixed ball containing only the known \(D\), and
-   Newton capacity of the **closed** symmetric difference. Every
-   distinct legal full-FF4 matching \(B\) must satisfy
-   \(\overline B\Subset D\); no initial ball, geometry, proximity,
-   topology or size restriction on \(B\) is added. The whole known-side
-   filled region, including hidden common fluid, belongs to the
-   accepted capacity argument. T2 remains the independent
-   \(\lambda_2(A_0)>k^2\) alternative at a possibly smaller radius.
-   T3 remains conditional on the complete C139 P1/P2 and is quantified
-   separately for each fixed \(k,a,c,d,R\).
-
-2. **9777c4cd61c4e2fd**, *Actual-source analytic lifting and the
-   radiation of its jet tests*. Its native statement was retrieved;
-   the complete original physical assumptions and the entire first
-   conclusion were read. Only the first assertion of conclusion 1,
-   analyticity of the entire original outer wall, is consumed.
-   Its hypotheses are the same fixed \(k,d\), coefficient-one plane,
-   strictly nested original CB obstacles, actual outgoing sound-soft
-   fields, and equality of complete complex FF4 data. PROOF Part III
-   maps them explicitly with \(D_-=B,D_+=D\). No regular-gradient
-   restriction or new source estimate is introduced. The later
-   lifting, finite-jet, divisor and radiation conclusions are not used.
-   No fresh reading or reconstruction of that fact's proof is claimed.
-
-These are the **only direct native predecessors**. The capacity fact
-has predecessors 4cd51a75ed22d09d and e069ec44db95bf21; the outer-wall
-fact has predecessor ccec61f8b1a236b2. Those remain inside their accepted
-nodes. In particular **e069 is not separately invoked here**: the old
-domain/trace argument was replaced by the accepted whole-wall
-application, so e069 is not kept as a decorative direct dependency.
-
-Both nodes were obtained from the verified-fact API. Their frozen
-submitted statements still contain historical candidate headers;
-those headers do not override actual accepted graph status.
-sources/native/788781237016f43a.json and
-sources/native/9777c4cd61c4e2fd.json preserve the returned statements
-as exact JSON string values, including their original terminal-newline
-behavior, and the actual predecessor lists. They are evidence copies,
-not hand edits to the fact graph.
-
-The capacity receipt b4478ed8f36a6f9f, dated
-2026-10-21T18:09:37.067209+00:00, was read in full in round18 and
-recorded correct with no critical errors, gaps or write error.
-This round reread its preserved CAPACITY_DEPENDENCY.json and
-recovered the node directly; no claim is made to a second full receipt
-read. Neither accepted proof was copied, reproved or resubmitted.
-
-## Capacity and sphere source scope preserved
-
-The completed a16 packet is
-results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER/.
-Its original S/P identities, previously read and recorded, are:
+Worker stage11a, continuation round20. Execution backend: PHAROS.
+**AUTHOR_UNVERIFIED.** The deliverable is one complete conditional
+reference-to-neighborhood theorem, not an accepted fact or a general
+CB theorem. No fact_submit is authorized or performed.
+
+Paths beginning sources/ are relative to this packet. Other paths
+named below are project-relative. Historical status sentences in
+verbatim source snapshots describe their own original versions.
+They do not describe current authorization or make an author
+module a native predecessor.
+
+## Exact direct native inputs
+
+| Fact | Use here | Scope retained |
+| --- | --- | --- |
+| 4cd51a75ed22d09d | Part 1 gives the complete nonempty known-side \(H^1_0(O_D)\) restriction, nonzero actual field, and variational identity. Part 6 supplies the full hidden-fluid decomposition. | Rough or infinitely disconnected filled regions are allowed. No unknown-response bound, source deletion, or nonresonance is added. The identity \(u_D-u_B=w_D-w_B\) is derived explicitly in R.2 from this decomposition and equality on \(E\); it is not called a verbatim native displayed formula. |
+| e069ec44db95bf21 | Parts 1–3 give equality on the common unbounded exterior, the exposed X sector, and original CB strict N/X exhaustion. | No equality is extended to hidden fluid. No fourth contact branch or replaced obstacle is introduced. |
+| 9777c4cd61c4e2fd | Only the first whole-outer-wall assertion of conclusion 1, applied with inner \(B\), outer \(D\). | Entire-wall analyticity includes critical zeros. Later lifting, divisor, jet-source and radiation results are unused. No new HNS or Malgrange proof. |
+| 788781237016f43a | T1 is the separate exact closed-symmetric-difference capacity alternative; T2 is the independent capacity-only spectral alternative; T3 supplies sphere W at exact P1/P2. Its proof §1.2 also supplies historical context for the fully reconstructed static outgoing form. | Its capacity premise is never replaced by the response criterion or by C1 smallness. The sphere premises and fixed-\(k,a\) quantifiers are unchanged. Its Mosco argument is not used in Part F. |
+
+The complete native statements were retrieved. The full statements
+of 4cd, e069 and 788781, and the complete assumptions and first
+conclusion of 9777, were read at the needed scopes. Some initial
+combined output was truncated; the needed statement portions were
+then read separately before use. Exact JSON string snapshots,
+including predecessor lists, are preserved in sources/native/.
+The old candidate headers in frozen accepted statements do not
+override their fact-graph identity.
+
+Only proof §1.2 was read from the accepted 788781 proof in this
+round; its complete excerpt is saved separately. Fetching its full
+proof object does not imply a new reading of its remaining capacity,
+spectral, sphere, or source-appendix proof. The complete static form,
+positive imaginary multipliers, connected-exterior inverse, and
+original load appear in that excerpt. All steps needed for the
+new C1 implication are written internally in Part F.
+
+## Author-level inputs actually incorporated
+
+**n19.** The full five files STATEMENT/PROOF/RESULT/SOURCE_SCOPE/
+CHANGE_NOTE and the complete 20261021T183341Z report were read.
+All five original files are copied unchanged in sources/n19/.
+The fixed identities are:
 
 | File | SHA-256 |
 | --- | --- |
-| STATEMENT.md | 55542e3f24bad57b96b92d2f2f8b97c4b8ace01efb41d23e380997010f4b537a |
-| PROOF.md | d35d22198ea716179de5ce330cc51d435d9a277034c645e17bc9f851919e3ff9 |
+| STATEMENT.md | ed4ed3cc92592778a10db9613a356a4e3ee63e92245fbb046fb2cfbaca6e6cbf |
+| PROOF.md | 3b87b530be19786cf03fba96d5bc24b97ee044516dec96079f1e6879f8592423 |
+| RESULT.md | 32c55f3b6d8cb6483a5f96b0d2fcaab459c2aa25f397ffeeed59ce591c4b27b1 |
+| SOURCE_SCOPE.md | 95a64fefed4d90937813d48c3f02e9a81227a78cdcf2d2537bb74155f7cec8ab |
+| CHANGE_NOTE.md | 93a6fb80f26a5603e4dc191d4397959f946ff1b7ef6ed4799a742ee2e4a12b88 |
+
+Its GM is 0980325b7ca3aa84. This remains AUTHOR_UNVERIFIED.
+Part F contains the complete form/pullback/composition/volume proof
+of its §6, now independently stated without W. Part R contains
+its complete §§1–5 argument under the exact response/volume inputs.
+Part A supplies the map consumer and sphere application that
+completed n19's §6–7, and integrates C142 and the capacity alternative.
+Nothing is cited as a native result merely because n19 wrote it.
+
+The precise changes within those proof blocks are exposed in
+EXACT_DIFF.md: local heading/reference scoping; a full ambient
+gradient trace in R (5); and an explicit derivation/attribution
+clarification of R (15). No response, volume, or competitor
+hypothesis has been silently weakened. The major logical extraction
+is the separately quantified W-free forward part. Its proof F.5
+checks every hypothesis used. No step of F.1–F.4 uses W or a
+nonzero-set condition, although n19's original statement put that
+module in a W-based theorem context.
+
+**a19.** The complete saved statement, proof, result, source scope
+and change note were read. The old directory named in the local
+notes was absent in this workspace snapshot. Rather than alter or
+invent an old packet, the complete evidence from GM bc8c93b4005bab39
+was retrieved and copied into sources/a19/. Delimiter and terminal
+newline recovery was checked against the recorded hashes:
+
+- STATEMENT.md: 7c32b11382fd5c176929c8cc9f01f3c16052e27bf6a32d9a1d3bbaef03dbebdc
+- PROOF.md: d9ad9d89dabab21f638a1603e25efd0a9e147b83e5f575e47f7841934b2afd2f
+- EXACT_DIFF.md: 6dc254a52876b1972d850ab05653a9c914ff6db532fd443ac9385fcbc8574a25
+
+The old GM and all existing old packets are unchanged. This is
+source recovery into the new packet, not an edit to their originals.
+The a19 direct NA-point argument is retained in R.5/A.3 with exactly
+the same physical assumptions and correct inner/outer labels.
+
+**b8.** GM 6805d74715ec3663 supplies all four original author files.
+The entire 509-line PROOF.md also appears inside a19; those two
+recoveries match exactly. Part C embeds it byte for byte.
+The original S/P/RESULT/SOURCE_SCOPE copies have the independent
+sub56 review's hashes:
 
-This round does not reopen that proof. The direct accepted native
-statement, rather than a pending module or historical review, is the
-capacity premise. CHHMB continuity, internal sphere nonseparation and
-the two-real-directions spectral proof remain within that node.
-
-The complete P1/P2 section and full all-mode sphere series in the old
-round18 statement are retained byte for byte in this statement.
-They include the full \(\mathbb C^*\times\mathbb C\) realization,
-actual-field identity, every finite derivative, far behavior,
-full reflected function, every positive radius, ramified nonconstant
-common germs and both real axes through the accepted T3 scope.
-
-C139's fixed commit is 7cc51ec9ce79bf19e49b0514fa8bfce5756096df,
-with prefix
-research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/.
-Original PROOF.md lines 26–36 state P1/P2 and lines 40–166 carry
-their reconstruction; original run 20261015T093527Z_1fc153a9c375.
-Their original copies/bindings remain under a16 sources/C139/.
-No new C139 proof or review reading is claimed. C139's exact-ball
-all-frequency theorem retains its historical attribution.
-
-## Complete internal C142 bridge and exact original input
-
-The stage11b8 source is
-results/launch-20261021/N_C142_WEAK_NONSEPARATION/,
-GM 6805d74715ec3663. The complete 509-line proof is reproduced
-verbatim as PROOF Part I, and all four original S/P/RESULT/SOURCE_SCOPE
-files are preserved in sources/b8/. They were fully read in round18;
-the reproduced entire proof was reread this round. Its local section,
-statement, execution and status references remain explicitly scoped
-to the reproduced text. The b8 result is not cited as an accepted fact.
-
-The full 45-line C0–C4 block is retained byte for byte. Its exact
-original criterion and four review/binding records are preserved in
-sources/C142/, unchanged from the old packet. The original immutable
-identity is:
+| File | SHA-256 |
+| --- | --- |
+| STATEMENT.md | 874f8a993053894d55ba5ebff00a4e5b1304a973ca98ec3f685a0e36f0ed4ccf |
+| PROOF.md | e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57 |
+| RESULT.md | 967a466008be1f1be0fb0c9eaf73efc59b5e399ed0469eb87b5afbed8a0c465f |
+| SOURCE_SCOPE.md | d084f2da8ab0dfc103c19ef7a31471b753df73dc54a359bd45fdf41952436688 |
+
+The full b8 proof and statement were reread, including the exact
+analytic input, two-parameter complexification, both legitimate
+rulings, critical derivative ranks, rank-one restrictions, axes,
+countable compact-curve cover, polygonal argument, and complete
+compact-fragment consumer. Its own notation and numbering are
+explicitly local. In particular its \(W\) is a holomorphic
+function; the weak-reference condition (W) is a separate proposition.
+This internal bridge has no accepted native fact_id.
+
+## Original C142 analytic source and exact sphere scope
+
+The C142 input is the original reviewed TRANSFERABLE_CRITERION.md,
+not an inferred consequence of a title or of smooth forward
+solvability. Its fixed identity is:
 
     commit: f4788f132341cad3e94de5e98ab789add29b72bb
     archive:
     research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/
     criterion:
     extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
-    review: final_001/files/math/extension/review_001/
+    original review:
+    final_001/files/math/extension/review_001/
     paper_id: local-C142
-    theorem_id: T_reference_criterion; compact-cut/sliced-common-germ input
+    theorem_id: T_reference_criterion, §2 compact-cut and local
+                complex-surface analytic-set input; §3 sliced-germ use
     arXiv: not applicable
-    criterion SHA-256:
-    80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7
 
-Original review run 20261015T183053Z_461eca6eceb8 and return binding
-2026-10-15T18:38:34.356751+00:00 record correct, no critical errors
-or gaps, at the original input scope. All 151 criterion lines and
-all four review/binding files were read in round18. This round
-checks their identities and reuses that reading; it does not claim
-a new reading of the older long C140/C139 or ellipsoid proofs.
-
-Part I §1 states the exact compact-cut theorem and local complex
-surface analytic-set input, with carrying C140/C139 commit/hash
-identities. The new bridge retains arbitrary critical multiplicities,
-rank-one restrictions, both axes, countable compact-curve covers,
-the full exterior path argument and the complete compact-\(H^1\)
-fragment hypotheses. Actual full-product continuation, real Helmholtz
-equation on its whole real domain, original incident phase, certified
-all-\(Q\) growth, reflection before both rulings, and independent
-whole-layer C4 are unchanged.
-
-No new geometry is certified. The original quartic failure concerns
-the specified small-cut whole-quadric product continuation; it does
-not decide quartic uniqueness or every other coordinate domain.
-
-## Completed independent reading and classical-source attribution
-
-The completed report
-control/launch-20261021/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md
-was read in full **before publication**. Its snapshot is
-sources/reading/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md,
-SHA-256 8563f96faace071293e27edc08fba3fd2e44ef2d8330d81b47576957ecdc759e.
-It found no carrying error or gap in the exact old NA-patch packet
-and describes this already-fact-supported NA-point replacement.
-It is ADVICE_ONLY and does not claim to have read this new packet.
-
-The report reuses sub56's completed independent reading of the entire
-b8 proof; that original report was fully read by this author in
-round18. The current review binds old S/P/RESULT/SOURCE_SCOPE to
-693055444c9170f0e5252631f516829ade9bfd3b10395f557d4055cffe22b83b,
-ab6740ffaf543046b8c15392e21363fe8d656b0bdb28ee35ee527d4f4a38327a,
-c503d6226b202831925410f88f2e0ea6b23c594dc907033aee89f9c1eb2c3050,
-and d1941337f01b4ebe950b088537340da7d1bd2bff7b73ddc24863a4f59ec63970.
-They are preserved, so its exact reading remains valid.
-Its concrete issue for subsequent reporting is addressed:
-the old HNS-only limitation is no longer described as the absence
-of a usable accepted whole-wall result. EXACT_DIFF.md exposes the
-replacement, dependency changes and removed obsolete limitation.
-
-The completed recovery note
-literature/notes/N_smooth_nodal_hypersurface_analyticity_20261021.md
-was read in full; its snapshot is in sources/reading/ with SHA-256
-b66cfb024120e865cb2e6cdf6682c1b7ea2eae1b82585bfdc878a22f9991aa4a.
-GM direction d0d13149966ebd8a was also read in full. The note identifies
-Malgrange, *Ideals of Differentiable Functions* (1966), VI Proposition
-3.11 / Example 3.11.2, as the classical source behind the accepted
-whole-wall assertion, with Lebl arXiv:0710.3801v3 Theorem 2.1 as a
-source comparison. The actual primary-source reading belongs to
-sub58 and the existing accepted proof. This author did not reread,
-reprove or submit those theorems in round19, and the source card is
-not itself a correctness premise.
-
-HNS2013, DOI:10.1007/s00208-012-0786-0, remains the source of the
-round18 weaker NA-patch route. Its explicit local regular-wall
-conclusions are not credited with the present NA-point assertion.
-The HNS proof, complete source excerpts and original reading ledger
-remain in the unmodified old packet. HNS is absent from the new
-logical external-reference list. Malgrange and Lebl are also not
-new direct external premises: the accepted 9777 node is consumed.
+Its 151 lines were reread from an exact copy recovered from that
+fixed commit in the project's read-only historical mirror.
+All four original review/binding files were recovered without
+changing their bytes and read. Their original return run is
+20261015T183053Z_461eca6eceb8, with correct, no critical errors
+or gaps. Their scope is the original conditional criterion and
+specified quartic product-extension result, not the new weak bridge
+or present integrated theorem.
+
+Criterion SHA-256:
+80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
+Original ACTUAL_RESPONSE SHA-256:
+f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3.
+Original NATIVE_VERIFICATION SHA-256:
+e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde.
+
+The complete 45-line C0–C4 block is byte-identical to criterion
+lines 7–51. The full compact-cut and local complex-surface
+analytic-set statements are retained in the new statement and,
+without alteration, in Part C §1. That proof spells out their
+actual same-line applicability and rescaling. The C140/C139
+carrying identities remain in that block; their long proofs were
+not reread in this round and are imported only through the
+declared reviewed C142 input. No new reference certificate is
+manufactured, and the original quartic obstruction is not widened.
+
+The sphere definitions, complete all-mode series, and P1/P2
+analytic premises are copied exactly from a19. Their native
+consumer is solely 788781 part 3: path connectedness/unboundedness
+of the full complex nonzero exterior and hence W. The positive-radius
+germ law retains ramification and both axes; no center-location,
+competitor-wall, or frequency-uniform restriction is inserted.
+C139's exact-ball all-frequency uniqueness retains its original
+attribution. No fresh sphere-series, meridional-zero, or physical
+reference construction was undertaken.
+
+EXTERNAL_REFS.json retains the existing C142 logical external
+metadata. Kirsch, HNS, and Malgrange are attribution/context here,
+not new unverified black-box premises. No external mathematical
+result was newly found or used from an internet search in this round.
+
+## Independent readings actually available before publication
+
+All the following complete reports were read and copied into
+sources/reading/. Their advisory scope is kept separate from
+native correctness.
+
+| Report | Completed scope and effect |
+| --- | --- |
+| control/launch-20261021/N_RESPONSE_TOPOLOGY_INDEPENDENT_REVIEW.md | sub58 read all five exact n19 files, including all 730 proof lines and the full report, with matching before/after hashes. No carrying gap found. Its two optional wording clarifications are incorporated. It expressly did not review this new integration. |
+| control/launch-20261021/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md | sub56's completed entire b8 review, with exact 509-line proof and source bindings. No carrying gap found under precisely C0–C4. The current unchanged internal block preserves its byte scope. |
+| control/launch-20261021/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md | sub56's complete old a18 NA-patch integration reading and exact reuse of the full b8 proof. Its recovery of the 9777 NA-point interface is reflected in the preserved a19 revision. It is not a review of a19's later bytes or the present theorem. |
+| control/launch-20261021/N_CAPACITY_VS_SHAPE_TOPOLOGY_SCOPE.md | sub58's completed scope card: the closed-difference capacity premise does not automatically follow from ordinary C1 perturbation; C137's weak-form coefficients use first derivatives, but the Eulerian zero-extension step needs its own proof. This card predates its later full n19 review. |
+| literature/notes/N_one_known_shape_neighborhood_prior_scope_20261021.md | sub56's completed primary prior-scope comparison was read before final publication. Its finite search did not verify a public theorem with all of the proposed mixed quantifiers. This is not a worldwide novelty or absence claim. The older positive cases below must be deducted. |
+
+The n19 independent review was absent at the first read, then became
+available and was read in full before publication; its status is
+therefore completed, not pending. The separate prior-scope note was
+also found and fully read before publication. Neither one's source
+reading credit transfers to this worker as a fresh primary-paper
+reading. There is no independent review of the newly assembled
+theorem, only the author self-audit and the listed prior scopes.
+
+The prior-scope note compares the actual Stefanov–Uhlmann 2004
+common-envelope theorem, which controls both candidates, and HNS2013's
+two nowhere-analytic-wall comparison class. Those scoped source
+statements are not used as premises of this theorem and do not
+supply its one-known-body/arbitrary-competitor quantifier.
+This worker did not duplicate that literature search or reread
+those papers.
 
-## Attribution, limits and execution
+## Attribution and deductions from older positive results
 
-| Source | Attribution retained |
+| Source | Existing contribution retained |
 | --- | --- |
-| C043 phase031/032 | Original-plane mass/response architecture; full binary-mask gradient and component compactness mechanism. |
-| C029 | Independent spectral criterion and two-real-directions argument. |
-| C084 | Complete filled geometry and hidden-fluid preservation. |
-| C137 | Full-source/reference-budget architecture; no unknown-inner upper estimate is supplied here. |
-| C139 | Complete sphere P1/P2 and the existing exact-ball all-frequency result. |
-| C142 | Exact analytic reference criterion, whole-domain/angle control, both reflections/rulings and independent C4. |
-| stage11b8 | New complete curve-cover/nonseparation/fragment bridge, reproduced internally and still unverified. |
-| 788781237016f43a | Accepted weak-reference capacity consumer with its independent alternatives. |
-| 9777c4cd61c4e2fd, conclusion 1 | Inherited entire outer-wall analyticity and consequent NA-point exit, including critical zeros. |
-| HNS2013 | Historical weaker NA-patch argument, preserved in the old packet. |
-
-The independent (W) assumption and capacity neighborhood remain
-essential. Without the known-wall condition, only the pure
-smaller-\(B\) statement is asserted unless the separate spectral
-alternative applies. The general analytic-known-wall branch and
-arbitrary-reference (W) remain open. No n19 response/\(C^1\)-topology
-result is inserted. Original all-CB scope is not declared solved.
-
-This round used query-memory, own local memory, narrow gm_search and
-fact_search, and targeted fact_get/gm_get. An initial combined output
-was truncated; relevant local/source/native reads were then repeated
-in bounded outputs. No complete reading of unrelated search hits is
-claimed. No new literature search was needed to consume the accepted
-wall fact.
-
-The six required documents, exact source/native snapshots, one
-complete AUTHOR_UNVERIFIED gm_add proof_attempt, and the timestamped
-worker_report/stage11a report form the handoff. Hashes, text diffs
-and byte comparisons are document integrity checks, not mathematical
-computations. No fact_submit, actor, Goal, private sibling memory,
-new physical/source construction, root-control edit, model/account
-change or outward publication occurred. The protected b11 gate
-authorization is unchanged; main may choose a later whole gate.
+| C043 phase031/032 | Known-side confinement, original-amplitude mass, binary mask, complete gradient and complete nonzero-component mechanism. Its absolute-capacity and monotone-limit scopes are not relabeled as new. |
+| C084 and accepted 4cd | Complete filled geometry and all hidden-fluid accounting. |
+| C137 packet002 | Single-body complete outgoing inverse, fixed unit-p load, and first-derivative weak-form pullback. Its complete two-controlled-wall/shell-source theorem keeps its original C4 conditions, full kernel, and both source errors. |
+| C029 | Whole-exterior nonvanishing/second-spectrum criterion and a specific C3-near-\(B_{4/k}\) class against arbitrary competitors, including nonball and possibly nonanalytic walls. |
+| C139 | Exact-ball all-frequency result and the full P1/P2 source. |
+| C142 | Exact independently certified analytic reference criterion; no automatic openness under smooth shape perturbation. |
+| stage11b8 | Internal full-zero-set to weak-reference bridge, still author-unverified. |
+| stage11n19 | Internal complete response/material criterion and independent C1 forward proof, still author-unverified. |
+| stage11a19 and native 9777 | Correctly scoped inherited NA-point exit; not a new outer-wall theorem. |
+
+The positive increment claimed here is the complete conditional
+interface from reference data to actual response/ordinary C1
+neighborhoods, with the pure forward part explicitly independent
+of W and with arbitrary legal competitors in the inverse part.
+It is not a first nonball, nonanalytic, near-ball, or arbitrary-
+competitor result. General analytic-known-wall closure and
+arbitrary-reference W remain outside the statement. No radius
+uniform in frequency/size, density/genericity assertion, or
+all-CB/SC result is claimed.
+
+## Execution and preservation
+
+Only this new result directory, own local memory, the one authorized
+complete shared proof_attempt, and the mandatory timestamped
+worker_report/stage11a report are written. No old source or GM is
+changed. No new actor, Goal, mathematical computation/certificate,
+physical construction, source/donor/tori/root/material modification,
+private sibling memory, active manuscript, root-control record,
+fact graph, model/account, or outward publication is touched.
+
+Shell text recovery, exact hash/diff checks and source copying are
+document operations, not mathematical computation. The attempted
+single oversized heredoc failed at process creation and was safely
+split; no partial old-file edit occurred. No new gate permission is
+inferred from b11's accepted result. Main may later allocate one
+whole gate for this complete packet; none is requested or launched
+as a fragment here.
```

### CHANGE_NOTE.md

```diff
--- a19/CHANGE_NOTE.md
+++ integrated/CHANGE_NOTE.md
@@ -1,72 +1,105 @@
-# Change note: NA-patch to the inherited NA-point exit
+# Change note: integrate the independent reference and response interfaces
 
-Worker stage11a, round19. **AUTHOR_UNVERIFIED.**
-Baseline: round18 GM 4c9cf63b1dd80c8e and
-../N_ANALYTIC_REFERENCE_NONANALYTIC_WALL_CONSUMER/.
-The baseline remains unchanged in its original directory.
-Full old/new hashes and exact unified changes are in EXACT_DIFF.md.
-
-1. The known-\(D\) condition is weakened from a nonempty relatively
-   open wall patch containing no analytic open subpatch to one point
-   with no real analytic **embedded hypersurface germ**. This is a
-   geometric property of the full wall, not of a chosen parametrization.
-
-2. The old HNS local-zero argument is replaced by a direct application
-   of accepted 9777c4cd61c4e2fd, first assertion of conclusion 1.
-   After accepted T1 gives \(\overline B\Subset D\), the proof sets
-   \(D_-=B,D_+=D\), checks the original CB/unit-plane/full-FF4
-   assumptions, and contradicts NA-point using the entire-wall
-   analyticity conclusion. Critical zeros are included. No Malgrange
-   or zero-hypersurface theorem is reproved, and no later conclusion
-   of 9777 is used.
-
-3. The complete direct predecessor list changes from
-   [788781237016f43a, e069ec44db95bf21] to
-   [788781237016f43a, 9777c4cd61c4e2fd].
-   The old separate domain/trace argument using e069 is no longer
-   needed. e069 remains inside 788781's predecessor DAG and is not
-   cited decoratively as an additional input.
-
-4. All three original positive radii retain their exact meanings:
-   the NA-point route takes \(\varepsilon_{\rm NA}=\varepsilon_{\rm out}\);
-   the fixed-sphere route takes
-   \(\varepsilon_{\rm sph,NA}=\varepsilon_{\rm sph}\);
-   the independent spectral route may use its smaller
-   \(\varepsilon_{\rm full}\). Only \(D\) is confined to the fixed
-   ball, the capacity uses the closed symmetric difference, and
-   all legal CB competitors are still quantified. No unknown-inner
-   norm or \(\lambda_2\) hypothesis enters the NA-point route.
-
-5. The full C0–C4 block, complete 509-line b8 internal proof and
-   whole sphere P1/P2 section are byte-identical to the baseline.
-   The C142 source/review files and all four b8 source files are
-   copied unchanged. Their scope and original attribution are
-   retained. The bridge is still AUTHOR_UNVERIFIED, to be included
-   in one later whole C142/application gate.
-
-6. The old actual-domain HNS proof and primary excerpts remain in
-   the baseline. HNS is removed from the new logical external_refs,
-   since it is not needed for the stronger exit. The completed
-   source-recovery note attributes the classical theorem to
-   Malgrange; the new proof relies on the accepted 9777 node.
-   This is inherited strength, not a new nodal or outer-wall result.
-
-7. Sub56's completed integration review is now available and was
-   read before publication. It found no carrying gap in the exact
-   old packet. Its proposed replacement and the obsolete HNS-only
-   single-point limitation are addressed explicitly in the new
-   statement, proof and ledgers. The review has not read the new
-   bytes, so no new independent approval is claimed.
-
-8. Both native statement snapshots, the completed review and the
-   completed source note are saved with exact content. New source
-   and result ledgers distinguish this round's reads from the
-   prior round's primary-source work. General analytic-known-wall
-   uniqueness and arbitrary-reference (W) remain open. The pure
-   smaller-\(B\) and independent spectral alternatives remain stated.
-
-The revision does not change any physical obstacle or source,
-material topology, reference certificate, data or model. It performs
-no fact_submit, starts no new reader and does not consume the
-protected b11 gate. Main may choose a later whole gate after reading
-the complete revised packet.
+Worker stage11a, continuation round20. **AUTHOR_UNVERIFIED.**
+Baselines: a19 GM bc8c93b4005bab39, n19 GM 0980325b7ca3aa84,
+and the complete b8 source within a19, GM 6805d74715ec3663.
+Their original texts and GMs remain unchanged. Exact source
+snapshots and full literal diffs accompany this note.
+
+1. **Separate the pure forward result from W.**
+   In n19 the geometric module appeared under a global W assumption.
+   The new statement part 0 quantifies over every smooth admissible
+   reference, every fixed \(R<S<L\), every pair of positive
+   tolerances, and every sufficiently C1-small smooth ambient map
+   fixed outside \(B_S\). Part F contains the complete fixed-space
+   outgoing form, original-p load, invertibility, coefficient
+   perturbation, physical composition and material-volume proof.
+   F.5 audits every step and confirms it never uses W or a reference
+   nonzero-set condition. This is an explicit new statement/proof
+   interface, not a claim that the earlier W-based theorem was an
+   already accepted W-free theorem.
+
+2. **Keep the response consumer's exact separate hypotheses.**
+   Part 1 retains W, actual full material-zero-extension H1 error
+   on an arbitrary prescribed \(B_L\), material symmetric-difference
+   volume error, and confinement of only \(D\) in \(B_R\).
+   The complete n19 proof is included internally in Part R.
+   Outgoing error propagation pays the possibly larger confinement
+   ball before all hidden restrictions, original mass, masks,
+   full gradients and complete component quotients are used.
+   No unknown-inner field norm or initial competitor budget is added.
+
+3. **Connect to ordinary C1 geometry independently.**
+   Part 0 is applied with the two response thresholds only after
+   part 1 is proved. A legal CB reference gives legal CB images
+   with the same ambient diffeomorphism type. The arbitrary
+   competitor has no such topology restriction. The coordinate
+   argument keeps the same physical incident wave and full outer
+   load. It asserts fixed-function strong H1 composition continuity,
+   not operator-norm convergence of composition or a physical
+   H1 Lipschitz rate. Only first derivatives of the map are bounded.
+
+4. **Leave capacity as its exact accepted alternative.**
+   The statement separately invokes 788781 T1 with capacity of the
+   closed symmetric difference and its original fixed-data radius.
+   Ordinary C1 smallness is not claimed to imply that capacity
+   premise. The spectral T2 alternative is left at its existing
+   capacity scope; there is no new spectral derivation or statement
+   about every merely response-close or C1-close obstacle.
+
+5. **Retain the inherited NA-point exit and extend only its use.**
+   From either established reduction, every distinct matched pair
+   has inner \(B\), outer \(D\). The first conclusion of accepted
+   9777 makes the entire outer embedded wall analytic, contradicting
+   the same actual-D NA-point condition used in a19.
+   No threshold is decreased for this qualitative exit.
+   No HNS/Malgrange proof, regular-zero assumption, lambda2 input,
+   or uniform unknown-inner estimate is introduced.
+
+6. **Insert the whole C142 bridge, without promoting it to a fact.**
+   All 509 b8 proof lines are byte-identical to a19's internal block
+   and the recovered b8 original. C0–C4 and the complete analytic
+   source statements retain their original domains and quantifiers.
+   This internal proof supplies W to both exact neighborhood
+   alternatives and to the response criterion. The statement and
+   proof explicitly scope C142's holomorphic W, phase Phi, growth B
+   and local numbering separately from the consumer notation.
+   No new reference or automatic certificate is claimed.
+
+7. **Keep sphere premises exact.**
+   The whole sphere series and P1/P2 formulas are unchanged from
+   a19. W comes solely from accepted 788781 part 3; the new use is
+   its consumption by the response/C1 theorem as well as the old
+   capacity alternative. No new sphere-series proof, uniform
+   \(k,a\) radius, or extension to all analytic known walls occurs.
+
+8. **Implement the completed n19 reader's two clarity suggestions.**
+   R (5) now displays the C0 norm of the field plus the C0 norm
+   of its full ambient gradient on the fixed sphere; the same
+   internal elliptic estimate supplies both. R (15) is now
+   explicitly derived by partition into E, exclusive material,
+   hidden common fluid, and common material. It is attributed
+   to the accepted decomposition, not to a nonexistent verbatim
+   displayed equation in the native statement.
+   These are clarifications of existing valid steps, not a new
+   estimate or a change of hypotheses. Both literal edits are shown.
+
+9. **Update native and historical scope.**
+   The direct native list now includes 4cd and e069 again because
+   the new response proof directly uses their restrictions and
+   branch exhaustion; in a19 they were only inside the accepted
+   capacity node. Both 788781 and 9777 keep their previous scope.
+   C043/C137 mechanisms and C029's existing specific C3 class are
+   credited. The completed primary prior-scope note gives no
+   worldwide novelty claim and is not a mathematical predecessor.
+
+10. **Preserve exact earlier bytes and review statuses.**
+    n19's five files are copied unchanged. The absent local a19
+    directory and b8 source files are recovered into the new
+    sources directory from complete GM evidence, with recorded
+    hashes and terminal newlines checked. C142 original files
+    are recovered from their fixed archived commit and match
+    their original source/review hashes. No prior packet is edited.
+    sub58's n19 review and sub56's b8/old-a18 reviews remain advice
+    for exactly those versions. They do not review this newly
+    assembled theorem. No gate or separate fragment is submitted.
```

### NATIVE_DEPENDENCIES.json

```diff
--- a19/NATIVE_DEPENDENCIES.json
+++ integrated/NATIVE_DEPENDENCIES.json
@@ -1,45 +1,56 @@
 {
   "execution_backend": "PHAROS",
   "worker": "stage11a",
-  "round": 19,
-  "consumer_status": "AUTHOR_UNVERIFIED",
-  "direct_native_predecessors": [
-    "788781237016f43a",
-    "9777c4cd61c4e2fd"
+  "round": 20,
+  "status": "AUTHOR_UNVERIFIED",
+  "native_predecessors": [
+    {
+      "fact_id": "4cd51a75ed22d09d",
+      "scope": "Part 1 full H1_0 restriction and part 6 complete hidden decomposition; difference identity explicitly derived internally."
+    },
+    {
+      "fact_id": "e069ec44db95bf21",
+      "scope": "Parts 1-3 common-E equality, exposed X sector, original strict N/X exhaustion."
+    },
+    {
+      "fact_id": "9777c4cd61c4e2fd",
+      "scope": "Only first whole-outer-wall assertion of conclusion 1, inner B outer D."
+    },
+    {
+      "fact_id": "788781237016f43a",
+      "scope": "Exact capacity T1, capacity-only spectral T2, P1/P2 sphere W T3; static outgoing proof section 1.2 method reconstructed internally."
+    }
   ],
-  "capacity": {
-    "fact_id": "788781237016f43a",
-    "status": "accepted native fact retrieved this round",
-    "read_scope": "complete native statement",
-    "used_scope": [
-      "T1 unchanged fixed-ball closed-symmetric-difference capacity radius and every legal CB competitor",
-      "T2 independent second-eigenvalue alternative",
-      "T3 fixed-sphere consequence with full P1/P2"
-    ],
-    "predecessors": [
-      "4cd51a75ed22d09d",
-      "e069ec44db95bf21"
+  "internal_author_inputs": [
+    "0980325b7ca3aa84",
+    "6805d74715ec3663",
+    "bc8c93b4005bab39"
+  ],
+  "pure_forward_part": {
+    "reference": "Every fixed smooth admissible A0 with connected complete exterior",
+    "W_required": false,
+    "other_nonzero_set_hypotheses": false,
+    "physical_field": "Actual same coefficient-one p and whole material-zero extension",
+    "proof": "PROOF.md Part F"
+  },
+  "inverse_part": {
+    "W_required": true,
+    "inputs": [
+      "full actual H1(B_L) response closeness",
+      "material symmetric-difference volume smallness",
+      "known D contained in B_R, R<L"
     ],
-    "verification_entry_id": "b4478ed8f36a6f9f",
-    "verification_read_scope": "full receipt read in round18; preserved dependency record reread in round19; not freshly fetched here"
+    "competitor": "arbitrary legal CB same complete complex FF4",
+    "proof": "PROOF.md Part R"
   },
-  "outer_wall": {
-    "fact_id": "9777c4cd61c4e2fd",
-    "status": "accepted native fact retrieved this round",
-    "read_scope": "complete assumptions and complete first conclusion; no fresh proof reading",
-    "used_scope": "first assertion of conclusion 1: entire original strictly nested equal-complete-FF4 same-unit-plane CB outer wall real analytic, including critical zeros",
-    "substitution": {
-      "inner": "B",
-      "outer": "D"
-    },
-    "predecessors": [
-      "ccec61f8b1a236b2"
-    ]
+  "spectral_scope": "Only exact accepted capacity alternative; no response/C1 extension asserted.",
+  "reviews": {
+    "n19": "Completed sub58 exact-version independent reading; ADVICE_ONLY, not this integration.",
+    "b8": "Completed sub56 exact byte-scope; ADVICE_ONLY.",
+    "old_a18": "Completed sub56 old NA-patch integration; ADVICE_ONLY, not a19 or current theorem.",
+    "prior_scope": "Completed sub56 primary note read; no world novelty claim.",
+    "current_integrated": "No independent review and no native verdict."
   },
-  "e069_role": "transitive inside accepted capacity fact; not separately invoked",
-  "historical_headers": "Frozen author-candidate text does not override native fact-graph status",
-  "new_bridge": "Entire stage11b8 proof internal, unchanged and AUTHOR_UNVERIFIED",
-  "independent_reader": "Completed sub56 old-packet review read; ADVICE_ONLY and not a new-version approval",
   "fact_submit_calls": 0,
-  "next_gate": "Only main may choose one later whole C142/application gate"
+  "gate_authorization": "None; later whole allocation belongs to main."
 }
```


---

## Complete SELF_AUDIT.md

# Whole author self-audit

Worker stage11a, round20. **AUTHOR_UNVERIFIED.**
This is an author check of the full assembled theorem. It is
not a native verifier verdict or an independent review.

The statement and 1430-line proof were checked together, including
their hypotheses, reference substitutions, all internal reuse,
and every conclusion's scope. Exact disk readback matches the
assembled author text for S/P/RESULT/SOURCE_SCOPE/CHANGE_NOTE.

| Obligation | Check and location |
| --- | --- |
| Forward theorem has no W or nonzero-set premise | Statement part 0 and PROOF F.1–F.5. Fixed invertibility uses only the connected own exterior; no reference zero geometry or matched competitor occurs. |
| Actual original input and zero extension | F (30), (32), (34)–(35), (40). The original outer load stays fixed because the whole outer collar is fixed. The return to physical coordinates includes both materials. |
| Only C1 map size is controlled | F (33), (36)–(40). No derivative of a coefficient is taken. The second derivatives in the smooth comparison are those of one fixed approximant, never a moving map. |
| Quantitative pullback versus qualitative physical convergence | F (37) is a pullback estimate. F (39) gives strong continuity for the fixed reference, with approximation chosen before the map threshold. No operator-norm or Eulerian linear-rate assertion is used. |
| Independent material error | F (41)–(42) proves volume continuity. R (19) separately bounds the reference-material contribution. Field closeness is not used to erase that input. |
| Prescribed ball may be too small for the competitor | R (5)–(11) first controls full Cauchy data in a fixed annulus, propagates actual outgoing error, and then confines the arbitrary competitor and every filled component. No circular ball selection or unknown-field bound. |
| Complete known-side restriction and hidden source | R (12)–(15) invokes native 4cd on the full region, retains its distributional residual for unrestricted tests, and derives the difference identity by the actual domain partition. |
| Original-amplitude mass | R (18)–(20) cancels the norm only to get the support-volume scale, then uses the fixed reference sublevel set and volume error to obtain positive unnormalized exterior mass. |
| Entire gradient and complex zeros | R (21)–(27) controls all three derivatives, includes the reference material, and uses volume-zero only for integration. There is no claim of removability or zero capacity of a source set. |
| Complete components and support | R.4 forms the quotient only on the full nonzero exterior, with a zero outer collar. W applies to complete components; compact support kills each constant. |
| All original CB branches | R.5 uses native e069's strict N/X exhaustion and real exposed X sector. The full \(O_D\) is nonempty in the two excluded branches. |
| Correct NA-point direction | R.5/A.3 uses 9777 with inner B, outer D. The entire original outer wall is analytic, including critical zeros; no unknown-inner estimate is needed. |
| Capacity kept separate | A.2 consumes exact native T1, including the closure of the symmetric difference. It is not the proof of R under weakened premises. |
| C142 full bridge | C0–C4 are exactly 45 original lines; Part C is exactly the original 509-line proof. All source statements, axes, critical multiplicities, full fragment identities and local numbering remain. |
| Reference application | A.4 derives W internally before invoking R/A.1 or accepted capacity. The arbitrary reference case has no automatic C142 assertion. |
| Sphere application | A.5 uses only accepted part 3 at the full P1/P2 scope. No new physical sphere argument or uniform \(ka\) radius. |
| Spectral alternative | A.6 invokes only accepted T2 at its original capacity scope. No response/C1 extension of that alternative is claimed. |
| Historical credit and review scope | Source ledgers retain C029/C043/C084/C137/C139/C142 credit. Completed n19/b8/old-a18 reviews are advice at their exact byte scopes; the present integration has no independent or native verdict. |

No unresolved carrying gap was found in this author audit.
The independently required W and actual-known-wall NA-point remain
visible conditions, and without NA the analytic smaller-B branch
is not excluded by the new response/C1 conclusion.
The all-CB target remains open.

All 23 pre-recorded source hashes match, all four native JSON
snapshots equal the actual returned objects, all five n19 files
compare identically to the completed original directory, and
the C0–C4/b8/sphere internal block comparisons pass.
These are identity checks, not a substitute for mathematical
verification. The next mathematical correctness gate is one
whole review if main later allocates it.

---

## Complete NATIVE_DEPENDENCIES.json

{
  "execution_backend": "PHAROS",
  "worker": "stage11a",
  "round": 20,
  "status": "AUTHOR_UNVERIFIED",
  "native_predecessors": [
    {
      "fact_id": "4cd51a75ed22d09d",
      "scope": "Part 1 full H1_0 restriction and part 6 complete hidden decomposition; difference identity explicitly derived internally."
    },
    {
      "fact_id": "e069ec44db95bf21",
      "scope": "Parts 1-3 common-E equality, exposed X sector, original strict N/X exhaustion."
    },
    {
      "fact_id": "9777c4cd61c4e2fd",
      "scope": "Only first whole-outer-wall assertion of conclusion 1, inner B outer D."
    },
    {
      "fact_id": "788781237016f43a",
      "scope": "Exact capacity T1, capacity-only spectral T2, P1/P2 sphere W T3; static outgoing proof section 1.2 method reconstructed internally."
    }
  ],
  "internal_author_inputs": [
    "0980325b7ca3aa84",
    "6805d74715ec3663",
    "bc8c93b4005bab39"
  ],
  "pure_forward_part": {
    "reference": "Every fixed smooth admissible A0 with connected complete exterior",
    "W_required": false,
    "other_nonzero_set_hypotheses": false,
    "physical_field": "Actual same coefficient-one p and whole material-zero extension",
    "proof": "PROOF.md Part F"
  },
  "inverse_part": {
    "W_required": true,
    "inputs": [
      "full actual H1(B_L) response closeness",
      "material symmetric-difference volume smallness",
      "known D contained in B_R, R<L"
    ],
    "competitor": "arbitrary legal CB same complete complex FF4",
    "proof": "PROOF.md Part R"
  },
  "spectral_scope": "Only exact accepted capacity alternative; no response/C1 extension asserted.",
  "reviews": {
    "n19": "Completed sub58 exact-version independent reading; ADVICE_ONLY, not this integration.",
    "b8": "Completed sub56 exact byte-scope; ADVICE_ONLY.",
    "old_a18": "Completed sub56 old NA-patch integration; ADVICE_ONLY, not a19 or current theorem.",
    "prior_scope": "Completed sub56 primary note read; no world novelty claim.",
    "current_integrated": "No independent review and no native verdict."
  },
  "fact_submit_calls": 0,
  "gate_authorization": "None; later whole allocation belongs to main."
}

---

## Complete EXTERNAL_REFS.json

[
  {
    "key": "C142_reviewed_analytic_input",
    "authors": [
      "Historical C142 project manuscript; fixed source and review identity"
    ],
    "title": "Reference-field identifiability criterion extracted from C142",
    "year": 2026,
    "arxiv": null,
    "paper_id": "local-C142",
    "theorem_id": "TRANSFERABLE_CRITERION.md §2 compact-cut theorem and local complex-surface analytic-set input; §3 sliced-germ consequence",
    "cited_for": "Exact reviewed analytic input to the entire internal stage11b8 proof. C0–C4, whole-product holomorphy, full-angle estimates, both legitimate rulings, and independent C4 retained.",
    "commit": "f4788f132341cad3e94de5e98ab789add29b72bb",
    "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md",
    "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
    "original_review_run": "20261015T183053Z_461eca6eceb8",
    "status_boundary": "Original reviewed external input; not a native acceptance of the new b8 bridge or the present integrated consumer."
  }
]

---

## Complete SOURCE_BINDINGS.json

{
  "status": "SOURCE_IDENTITY_ONLY_NOT_MATHEMATICAL_ACCEPTANCE",
  "worker": "stage11a",
  "round": 20,
  "source_gms": {
    "a19": "bc8c93b4005bab39",
    "n19": "0980325b7ca3aa84",
    "b8": "6805d74715ec3663"
  },
  "recovery": {
    "a19": "Complete GM evidence recovered into new sources/a19; originals absent here, never edited.",
    "b8": "Complete GM evidence; P also equals a19 embedded block. Original recorded S/P/R/SS hashes matched.",
    "n19": "Complete finished public files copied unchanged; diff -rq exit 0.",
    "C142": "Exact fixed commit paths in SOURCE_SCOPE; complete criterion/review bytes retained."
  },
  "pre_recorded_source_hashes": {
    "sources/a19/STATEMENT.md": "7c32b11382fd5c176929c8cc9f01f3c16052e27bf6a32d9a1d3bbaef03dbebdc",
    "sources/a19/PROOF.md": "d9ad9d89dabab21f638a1603e25efd0a9e147b83e5f575e47f7841934b2afd2f",
    "sources/a19/RESULT.md": "9a26ae0fb1b256fefa9f47cd6be0f4c588c2f833b011fe727f76071d3be4501e",
    "sources/a19/SOURCE_SCOPE.md": "ef4a59543dbaa7ea74447ad5486705d0d422999abd0a21a6f1f4947cdf6f84ea",
    "sources/a19/CHANGE_NOTE.md": "22ff0d3cc7847c828b7d173ab31d68cc2ce6480aa3dc27bc897b0c597c8027a3",
    "sources/a19/EXACT_DIFF.md": "6dc254a52876b1972d850ab05653a9c914ff6db532fd443ac9385fcbc8574a25",
    "sources/a19/EXTERNAL_REFS.json": "d368ee81668e87ad10cc8ef1f6b241737355e21f28b204045b297ee7cccae8e1",
    "sources/a19/NATIVE_DEPENDENCIES.json": "c68efd73de0721ca649df6ea4caff28038671e47d209e569b8e5c8204367c1b4",
    "sources/n19/STATEMENT.md": "ed4ed3cc92592778a10db9613a356a4e3ee63e92245fbb046fb2cfbaca6e6cbf",
    "sources/n19/PROOF.md": "3b87b530be19786cf03fba96d5bc24b97ee044516dec96079f1e6879f8592423",
    "sources/n19/RESULT.md": "32c55f3b6d8cb6483a5f96b0d2fcaab459c2aa25f397ffeeed59ce591c4b27b1",
    "sources/n19/SOURCE_SCOPE.md": "95a64fefed4d90937813d48c3f02e9a81227a78cdcf2d2537bb74155f7cec8ab",
    "sources/n19/CHANGE_NOTE.md": "93a6fb80f26a5603e4dc191d4397959f946ff1b7ef6ed4799a742ee2e4a12b88",
    "sources/b8/STATEMENT.md": "874f8a993053894d55ba5ebff00a4e5b1304a973ca98ec3f685a0e36f0ed4ccf",
    "sources/b8/PROOF.md": "e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57",
    "sources/b8/RESULT.md": "967a466008be1f1be0fb0c9eaf73efc59b5e399ed0469eb87b5afbed8a0c465f",
    "sources/b8/SOURCE_SCOPE.md": "d084f2da8ab0dfc103c19ef7a31471b753df73dc54a359bd45fdf41952436688",
    "sources/C142/TRANSFERABLE_CRITERION.md": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
    "sources/C142/review_001/ACTUAL_RESPONSE.json": "f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3",
    "sources/C142/review_001/NATIVE_VERIFICATION.json": "e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde",
    "sources/reading/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md": "2815700ffe0d29f7b57a47d0b6296857669e347fd3a8f58ba117c1d972d711b5",
    "sources/reading/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md": "8563f96faace071293e27edc08fba3fd2e44ef2d8330d81b47576957ecdc759e",
    "sources/reading/N_CAPACITY_VS_SHAPE_TOPOLOGY_SCOPE.md": "a6d80b0481bb23cf03fdeed02f13374a025dd8afa221af0e617c65a0d3a738a6"
  },
  "checks": {
    "original_source_count": 23,
    "all_original_hashes_match": true,
    "exact_native_snapshots": true,
    "n19_copy_byte_equal": true
  },
  "internal_reuse": {
    "status": "DOCUMENT_IDENTITY_CHECKS_ONLY_NOT_MATHEMATICAL_VERIFICATION",
    "b8": {
      "exact": true,
      "start_line": 759,
      "line_count": 509,
      "chars": 23685,
      "found": true,
      "expected_sha256": "e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57"
    },
    "C0_C4": {
      "exact": true,
      "start_line": 136,
      "line_count": 45,
      "chars": 5069,
      "found": true,
      "original_lines": "7-51"
    },
    "sphere_input": {
      "exact": true,
      "start_line": 225,
      "line_count": 35,
      "chars": 1512,
      "found": true,
      "baseline": "a19 actual sphere definitions + all-mode series + P1/P2"
    },
    "n19_forward_source": {
      "start_line": 425,
      "line_count": 258,
      "chars": 11044,
      "found": true
    },
    "current_forward": {
      "start_line": 48,
      "line_count": 258,
      "chars": 11047,
      "found": true
    },
    "n19_response_source": {
      "start_line": 36,
      "line_count": 379,
      "chars": 16338,
      "found": true
    },
    "current_response": {
      "start_line": 347,
      "line_count": 390,
      "chars": 17046,
      "found": true
    },
    "entire_n19_read": true,
    "entire_b8_internal_proof_read": true,
    "forward_W_free_audit": "PROOF Part F.5",
    "independent_new_packet_review": false
  },
  "completed_review_hashes": {
    "N_RESPONSE_TOPOLOGY_INDEPENDENT_REVIEW.md": "5b93703920176ef8394e887ce3fb895bada1723fc372c8e96b0a9693cd19ec8a",
    "N_one_known_shape_neighborhood_prior_scope_20261021.md": "5b6dd3443b9a94d06dc1c063070670d1774618118e56a1b42d2056702353215d"
  },
  "new_integrated_independent_review": "Not performed; all prior reading scopes explicitly limited.",
  "native_fact_submit_calls": 0
}

---

## Complete REUSE_MAP.json

{
  "status": "DOCUMENT_IDENTITY_CHECKS_ONLY_NOT_MATHEMATICAL_VERIFICATION",
  "b8": {
    "exact": true,
    "start_line": 759,
    "line_count": 509,
    "chars": 23685,
    "found": true,
    "expected_sha256": "e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57"
  },
  "C0_C4": {
    "exact": true,
    "start_line": 136,
    "line_count": 45,
    "chars": 5069,
    "found": true,
    "original_lines": "7-51"
  },
  "sphere_input": {
    "exact": true,
    "start_line": 225,
    "line_count": 35,
    "chars": 1512,
    "found": true,
    "baseline": "a19 actual sphere definitions + all-mode series + P1/P2"
  },
  "n19_forward_source": {
    "start_line": 425,
    "line_count": 258,
    "chars": 11044,
    "found": true
  },
  "current_forward": {
    "start_line": 48,
    "line_count": 258,
    "chars": 11047,
    "found": true
  },
  "n19_response_source": {
    "start_line": 36,
    "line_count": 379,
    "chars": 16338,
    "found": true
  },
  "current_response": {
    "start_line": 347,
    "line_count": 390,
    "chars": 17046,
    "found": true
  },
  "entire_n19_read": true,
  "entire_b8_internal_proof_read": true,
  "forward_W_free_audit": "PROOF Part F.5",
  "independent_new_packet_review": false
}
