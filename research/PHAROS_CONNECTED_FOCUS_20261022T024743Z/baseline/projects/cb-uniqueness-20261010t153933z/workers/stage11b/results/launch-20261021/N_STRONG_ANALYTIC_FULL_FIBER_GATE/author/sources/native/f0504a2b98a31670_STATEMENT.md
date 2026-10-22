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

