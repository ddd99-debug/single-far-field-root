# One-body capacity uniqueness with an independent reference and a nonanalytic wall point

Worker stage11a, continuation round19. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated consumer.**

The direct accepted predecessors are **788781237016f43a** (the exact
T1/T2/T3 capacity interfaces, including sphere P1/P2) and
**9777c4cd61c4e2fd** (the first assertion of conclusion 1: the entire
outer wall of the original strictly nested matched CB pair is real
analytic). Their native statements were retrieved; all of the former
and the complete assumptions and first conclusion of the latter were
read. The stronger wall exit is inherited. This packet reproduces the
complete new C142 weak-reference bridge internally and remains
author-unverified until one whole native gate. Neither accepted proof
is copied, reproved, modified, or resubmitted.

## Fixed physical data and comparison class

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacles and put
\(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. Write
\(B_a(c)=\{x\in\mathbb R^3:|x-c|<a\}\) for \(a>0\), \(c\in\mathbb R^3\),
\(B_R=B_R(0)\), and
\(C\triangle A=(C\setminus A)\cup(A\setminus C)\).
An admissible reference is a nonempty bounded open set
\(A_0\subset\mathbb R^3\) with complete compact embedded one-sided
\(C^\infty\) boundary and connected complete exterior
\(G_0=\mathbb R^3\setminus\overline{A_0}\).
A legal CB obstacle has these properties and additionally has
path-connected material and connected complete boundary. Handles are
allowed.

For any such obstacle \(C\), its actual total field \(U_C=p+s_C\) on
its entire own exterior \(G_C=\mathbb R^3\setminus\overline C\) satisfies
\[
 (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,\qquad
 (\partial_r-ik)s_C(r\omega)=o(r^{-1})
\]
uniformly in \(\omega\in\mathbb S^2\). The full complex FF4 data are
\[
 s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
\]
The fields are locally \(H^1\) up to their own smooth boundaries.
Write \(\nu_C\) for the normal from the material \(C\) into \(G_C\).
For a legal known obstacle \(D\), define its full fiber by
\[
 \mathcal F_{k,d}(D)=
 \{B:\ B\text{ is any legal CB obstacle and }
       F_B(\omega;d,k)=F_D(\omega;d,k)\ \forall\omega\in\mathbb S^2\}.
\]
There is no enclosing-ball, proximity, symmetry, analyticity, size,
topology, or nesting restriction on a member \(B\) of this fiber.

For a compact set \(K_*\subset\mathbb R^3\) use the fixed normalization
\[
 \operatorname{cap}_N(K_*)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K_*}}
       \int_{\mathbb R^3}|\nabla\eta|^2.
\]
Fix \(R>0\) with \(\overline{A_0}\subset B_R\). Set
\[
 U_0=U_{A_0},\quad
 Z_0=\{x\in G_0:U_0(x)=0\},\quad
 \mathcal O_0=G_0\setminus Z_0.
\]
The independent weak reference condition is
\[
 \text{every connected component of }\mathcal O_0
       \text{ is unbounded}. \tag{W}
\]
No regularity or simplicity condition on the complex zeros is added.

The full wall \(\partial D\) has a *real analytic embedded hypersurface
germ* at \(x_0\in\partial D\) if there are an ambient open neighborhood
\(V\) of \(x_0\) and a real-valued real analytic function \(f\) on \(V\)
with \(df(x_0)\ne0\) such that
\(\partial D\cap V=\{x\in V:f(x)=0\}\).
Define
\[
 \exists\,x_0\in\partial D:\quad
 \partial D\text{ does not have a real analytic embedded
 hypersurface germ at }x_0. \tag{NA-point}
\]
This is a property of the actual known \(D\)'s embedded full wall.
It is not a condition on \(A_0\) or \(B\), and a nonanalytic choice
of parametrization does not establish it. No assumption is made
that a specified point is a regular zero of the physical field.

## Precise interfaces of accepted capacity fact 788781237016f43a

The preserved complete packet is
../N_WEAK_REFERENCE_CAPACITY_CONSUMER/STATEMENT.md and PROOF.md
(GM 53471789832f313b). Its statement SHA-256 is
55542e3f24bad57b96b92d2f2f8b97c4b8ace01efb41d23e380997010f4b537a;
its proof SHA-256 is
d35d22198ea716179de5ce330cc51d435d9a277034c645e17bc9f851919e3ff9.
The whole native gate by stage11n round18 accepted the capacity
theorem as **788781237016f43a**. Its complete native statement,
including the explicit sphere premises, was read. The following
interfaces are invoked only at that accepted scope:

* **T1.** For each fixed admissible \(A_0,k,d,R\) satisfying (W),
  there is \(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every
  legal \(D\) with \(\overline D\subset B_R\) and
  \(\operatorname{cap}_N(\overline{D\triangle A_0})
       <\varepsilon_{\rm out}\) satisfies
  \[
    B\in\mathcal F_{k,d}(D),\ B\ne D
          \ \Longrightarrow\ \overline B\Subset D.
  \]
  Here \(\overline B\Subset D\) means compact containment.
  The full known-side filled region
  \(G_D\setminus\overline{E(D,B)}\) is empty, where \(E(D,B)\) is the
  unbounded component of \(G_D\cap G_B\). The module retains all hidden
  fluid before reaching this conclusion.
* **T2.** If also \(\lambda_2(A_0)>k^2\), a possibly smaller
  \(\varepsilon_{\rm full}(A_0,k,d,R)>0\) makes
  \(\mathcal F_{k,d}(D)=\{D\}\) for every such \(D\), without
  (NA-point). Here \(\lambda_2\) is the second real Dirichlet
  eigenvalue, counted with multiplicity.
* **T3.** Under exactly the C139 P1/P2 below, every fixed ball
  \(A_0=B_a(c)\), with \(k,a>0\), satisfies (W); its full complex
  nonzero exterior is path connected and contains a whole far
  exterior. Its a16 capacity corollary therefore supplies a positive
  \(\varepsilon_{\rm sph}(k,a,c,d,R)\) with precisely the T1 conclusion.
  No uniformity in \(k,a\) is part of T3.

The native verification entry b4478ed8f36a6f9f records a correct
verdict, no critical errors or gaps, and no write error. This
acceptance covers the capacity theorem; it does not verify this
new integrated consumer or the internal new C142 bridge.

## Independently supplied C142 reference data, exactly C0–C4

For this application put \(K=A_0\) and require it to be a legal CB
reference. The following full block is copied verbatim from the
reviewed C142 criterion §1. All auxiliary notation in the block is
local to that reference input; in particular its constant \(B\) is
a growth constant, not the competitor \(B\) quantified above.
Its references to sections 3 or 4 mean sections of the original
TRANSFERABLE_CRITERION.md, supplied in sources/C142/.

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

The exact reviewed compact-cut theorem and local complex-surface
analytic-set input carried by C142 §2 are fully stated in PROOF.md
Part I §1. Their role as external historical inputs remains explicit.
Neither this packet nor the new b8 proof certifies C0–C4 for a new
shape.

Under these data the complete internal reference bridge has the
following conclusion. The actual physical complex zero set
\[
 Z_K=\{x\in G_K:U_K(x)=0\}
\]
has a countable cover by images of \(C^1\) maps from compact real
intervals; \(\mathcal H^2(Z_K)=0\). The entire
\(O_K=G_K\setminus Z_K\) is polygonally path connected and contains
a sufficiently far exterior, so (W) holds. No local finiteness,
simple-zero, or regular-gradient assumption is made.
The internal proof also retains the following full fragment statement:
if \(M\) is a union of complete connected components of \(O_K\) and
\(w\in H^1(\mathbb R^3;\mathbb C)\) has compact essential support,
vanishes almost everywhere in \(K\), and on all of \(G_K\) obeys
\[
 w=\mathbf1_MU_K,\qquad
 \nabla w=\mathbf1_M\nabla U_K\quad\text{almost everywhere},
\]
then \(w=0\). Here \(\mathcal H^2\) denotes two-dimensional Hausdorff
measure, and \(H^1\) is the space of square-integrable functions
with square-integrable first weak derivatives.

## Exact retained sphere inputs for the separate T3 application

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

These are the unchanged historical C139 inputs, fixed commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df, PROOF.md lines 26–36
and carrying lines 40–166, supplied with the a16 packet. The new
sphere conclusion below consumes a16 T3, including its complete
internal sphere bridge. It is not a new sphere proof.

## Geometric exit and integrated theorem

The geometric exit is inherited from native fact
**9777c4cd61c4e2fd**, conclusion 1, applied with inner obstacle
\(D_-=B\) and outer obstacle \(D_+=D\): for any legal CB \(D\)
satisfying (NA-point), no legal CB \(B\) with
\(\overline B\Subset D\) belongs to \(\mathcal F_{k,d}(D)\).
The accepted conclusion makes the entire original outer wall
real analytic, including critical zeros, contradicting (NA-point).
This exit needs neither a reference nor a capacity assumption.
It uses no later source-lifting or radiation conclusion of that fact.

**Main theorem with independent reference inputs.** Retain the physical
data and invoke accepted facts 788781237016f43a and
9777c4cd61c4e2fd at exactly the interfaces stated above.

1. **General independent weak reference.** For every fixed admissible
   \(A_0,k,d,R\) satisfying (W), there is
   \(\varepsilon_{\rm NA}(A_0,k,d,R)>0\) such that every legal CB \(D\)
   with
   \[
      \overline D\subset B_R,\qquad
      \operatorname{cap}_N(\overline{D\triangle A_0})
            <\varepsilon_{\rm NA},\qquad D\text{ satisfies (NA-point)}
   \]
   has \(\mathcal F_{k,d}(D)=\{D\}\).
   One may take \(\varepsilon_{\rm NA}=\varepsilon_{\rm out}\)
   from T1, independent of the location of the nonanalytic point.
   There is no hypothesis \(\lambda_2(A_0)>k^2\).

2. **C142 reference-input corollary.** For every fixed legal CB
   reference \(K\) satisfying the entire C0–C4 block and the
   declared reviewed C142 analytic inputs, the complete internal
   bridge proves (W) for the actual original-\(p\) field \(U_K\).
   Thus for every enclosing \(R\), a positive
   \(\varepsilon_{\rm out}(K,k,d,R)\) gives the T1 conclusion for
   every legal \(D\) in that closed-symmetric-difference capacity
   neighborhood. Without (NA-point) this leaves precisely the
   possibility \(\overline B\Subset D\). With (NA-point), the full
   fiber is singleton at the same radius. Alternatively, if
   \(\lambda_2(K)>k^2\), T2 gives the singleton fiber at its possibly
   smaller radius without (NA-point).

3. **Fixed-sphere consequence.** Under exactly P1/P2 and T3, for each
   fixed \(k,a>0\), \(d\in\mathbb S^2\), \(c\in\mathbb R^3\), and
   \(R\) with \(\overline{B_a(c)}\subset B_R\), there is
   \(\varepsilon_{\rm sph,NA}(k,a,c,d,R)>0\) such that every legal
   CB \(D\) with \(\overline D\subset B_R\),
   \[
      \operatorname{cap}_N(\overline{D\triangle B_a(c)})
                    <\varepsilon_{\rm sph,NA},
      \qquad D\text{ satisfies (NA-point)},
   \]
   has \(\mathcal F_{k,d}(D)=\{D\}\).
   One may take the same \(\varepsilon_{\rm sph}\) supplied by T3.
   The reference sphere is analytic; (NA-point) belongs to the actual
   \(D\). No spectral condition or uniformity across \(k,a\) is added.

All competitor quantifiers range over the original smooth legal CB
class with the same fixed unit plane and full FF4 data. No density,
genericity, existence of a deformed family, new reference certificate,
unknown-inner response estimate, or uniqueness for arbitrary smooth
\(D\) lacking the stated hypotheses is asserted. The C142 quartic
small-cut product-extension failure remains exactly in its original
scope. C139's exact-ball all-frequency theorem is an existing baseline.
This author packet is not a verified proof of the general CB goal.
