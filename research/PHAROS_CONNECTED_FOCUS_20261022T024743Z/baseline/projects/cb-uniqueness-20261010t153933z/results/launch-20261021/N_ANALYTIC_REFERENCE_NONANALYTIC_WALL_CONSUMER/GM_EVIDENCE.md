# Integrated AUTHOR_UNVERIFIED reference and nonanalytic-wall consumer

Execution backend: PHAROS. Worker stage11a round18.
Capacity dependency accepted as 788781237016f43a; the new consumer has no native verdict.

---

## Complete STATEMENT.md

# One-body capacity uniqueness with an independent reference and a nonanalytic wall patch

Worker stage11a, continuation round18. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated consumer.**

The complete native capacity statement was retrieved during this round:
**fact_id 788781237016f43a**, with its exact T1/T2/T3 and retained
P1/P2 premises. This packet supplies the complete new reference bridge
internally and the actual-domain geometric exit. Its new conclusions
remain author-unverified; the accepted capacity proof is not copied,
reproved, modified, or resubmitted.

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

A relatively open part of a smooth embedded wall is *real analytic*
when locally it equals a regular level set of a real-valued real
analytic function on an ambient open neighborhood. Define
\[
 \exists\,\varnothing\ne\Pi\subset\partial D
 \text{ relatively open such that no nonempty relatively open }
 \Pi'\subset\Pi\text{ is a real analytic hypersurface patch}.
 \tag{NA-patch}
\]
This condition concerns the actual known \(D\), not \(A_0\) or \(B\).
It is stronger than the presence of a single nonanalytic point.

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
  (NA-patch). Here \(\lambda_2\) is the second real Dirichlet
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

The geometric step proved here, using native fact
e069ec44db95bf21 and HNS2013 Theorem 2.2/Corollary 2.3, is:
for any legal CB \(D\) satisfying (NA-patch), no legal CB \(B\)
with \(\overline B\Subset D\) belongs to \(\mathcal F_{k,d}(D)\).
It needs neither a reference nor a capacity assumption.

**Main theorem with independent reference inputs.** Retain the physical
data and invoke accepted fact 788781237016f43a at exactly the
interfaces stated above.

1. **General independent weak reference.** For every fixed admissible
   \(A_0,k,d,R\) satisfying (W), there is
   \(\varepsilon_{\rm NA}(A_0,k,d,R)>0\) such that every legal CB \(D\)
   with
   \[
      \overline D\subset B_R,\qquad
      \operatorname{cap}_N(\overline{D\triangle A_0})
            <\varepsilon_{\rm NA},\qquad D\text{ satisfies (NA-patch)}
   \]
   has \(\mathcal F_{k,d}(D)=\{D\}\).
   One may take \(\varepsilon_{\rm NA}=\varepsilon_{\rm out}\)
   from T1, independent of the choice or size of the patch.
   There is no hypothesis \(\lambda_2(A_0)>k^2\).

2. **C142 reference-input corollary.** For every fixed legal CB
   reference \(K\) satisfying the entire C0–C4 block and the
   declared reviewed C142 analytic inputs, the complete internal
   bridge proves (W) for the actual original-\(p\) field \(U_K\).
   Thus for every enclosing \(R\), a positive
   \(\varepsilon_{\rm out}(K,k,d,R)\) gives the T1 conclusion for
   every legal \(D\) in that closed-symmetric-difference capacity
   neighborhood. Without (NA-patch) this leaves precisely the
   possibility \(\overline B\Subset D\). With (NA-patch), the full
   fiber is singleton at the same radius. Alternatively, if
   \(\lambda_2(K)>k^2\), T2 gives the singleton fiber at its possibly
   smaller radius without (NA-patch).

3. **Fixed-sphere consequence.** Under exactly P1/P2 and T3, for each
   fixed \(k,a>0\), \(d\in\mathbb S^2\), \(c\in\mathbb R^3\), and
   \(R\) with \(\overline{B_a(c)}\subset B_R\), there is
   \(\varepsilon_{\rm sph,NA}(k,a,c,d,R)>0\) such that every legal
   CB \(D\) with \(\overline D\subset B_R\),
   \[
      \operatorname{cap}_N(\overline{D\triangle B_a(c)})
                    <\varepsilon_{\rm sph,NA},
      \qquad D\text{ satisfies (NA-patch)},
   \]
   has \(\mathcal F_{k,d}(D)=\{D\}\).
   One may take the same \(\varepsilon_{\rm sph}\) supplied by T3.
   The reference sphere is analytic; (NA-patch) belongs to the actual
   \(D\). No spectral condition or uniformity across \(k,a\) is added.

All competitor quantifiers range over the original smooth legal CB
class with the same fixed unit plane and full FF4 data. No density,
genericity, existence of a deformed family, new reference certificate,
unknown-inner response estimate, or uniqueness for arbitrary smooth
\(D\) lacking the stated hypotheses is asserted. The C142 quartic
small-cut product-extension failure remains exactly in its original
scope. C139's exact-ball all-frequency theorem is an existing baseline.
This author packet is not a verified proof of the general CB goal.

---

## Complete PROOF.md

# Proof of the reference-and-wall consumer

Worker stage11a, round18. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** Native fact 788781237016f43a supplies the
exact T1/T2/T3 capacity interfaces, with the sphere's explicit
P1/P2 retained. Native fact e069ec44db95bf21 supplies actual
field equality on the common unbounded exterior. Both complete
native statements were read. The new consumer has no native verdict.

The argument is ordered as follows. Part I supplies the entire new
C142 reference bridge as internal mathematics. Part II records the
published local analytic-zero theorem with its full definitions and
actual source. Part III proves its applicability to the original
strictly smaller matched competitor. Part IV consumes the precise
accepted capacity interfaces.

## Part I. Complete internal C142 reference bridge, attributed to stage11b8

The following is the **entire 509-line** PROOF.md from
../N_C142_WEAK_NONSEPARATION/, author stage11b round8,
GM 6805d74715ec3663, SHA-256
e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57.
It is included verbatim, not cited as an accepted predecessor.

Within this bounded reproduced text, sections/equations are its own;
"STATEMENT.md" means its complete statement preserved in
sources/b8/STATEMENT.md. Its C0–C4 block is also copied verbatim into
this packet's statement. \(K=A_0\), \(U=U_K\), and \(O=O_K\) at
the application interface. Its external input is the exact reviewed
C142 compact-cut and local complex-surface analytic-set result stated
in its §1, not an unverified new bridge.

The completed independent report
control/launch-20261021/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md was
read in full. It reports no carrying gap under exactly C0–C4; it is
ADVICE_ONLY. No mathematical step below relies on that opinion.
The original proof's execution/status sentences retain their original
local scope and do not purport to describe this larger consumer.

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

## Part II. Published analytic-zero input, with definitions and source

The external paper is N. Honda, G. Nakamura, M. Sini,
*Analytic extension and reconstruction of obstacles from few
measurements for elliptic second order operators*,
Mathematische Annalen **355** (2013), 401–427.
The primary identifier is DOI:10.1007/s00208-012-0786-0;
paper_id = DOI:10.1007/s00208-012-0786-0;
theorem_id = Theorem 2.2 and Corollary 2.3;
arXiv id = not supplied or assumed.
The publication was received 2009-08-18, revised 2011-10-06,
and published online 2012-02-04.
The [official publication record](https://link.springer.com/article/10.1007/s00208-012-0786-0)
identifies this version.

The full literal original context, Theorem 2.2, Corollary 2.3,
and **both complete proofs** on printed pp.405–407 are accessible in
sources/HNS/PUBLISHED_PP405_407.txt. This is an exact extraction of
lines 239–363 of the already supplied
literature/papers/Honda_Nakamura_Sini_2013.txt.
The complete primary publication remains at
literature/papers/Honda_Nakamura_Sini_2013.pdf.
No source-card paraphrase substitutes for these original pages.

Here is the complete mathematical input in notation avoiding the
C142 quadric \(Q\). Let \(\mathcal V\subset\mathbb R^n\) be an open
ambient set, and \(Q_{\rm ell}(x,\partial_x)\) a second-order elliptic
linear differential operator with real analytic coefficients there.
The source permits complex-valued analytic functions and solutions.
For a nonzero solution \(u\) of \(Q_{\rm ell}u=0\) define
\[
 Z=\{x\in\mathcal V:u(x)=0\},\qquad
 Z^{\rm irr}=\{x\in\mathcal V:u(x)=0,\ \nabla u(x)=0\}.
 \tag{H1}
\]
HNS Theorem 2.2 states that the real analytic-set dimension of
\(Z^{\rm irr}\) is at most \(n-2\).
HNS Corollary 2.3 states that if \(S\) is a closed topological
submanifold in \(\mathcal V\), of dimension \(n-1\), contained in \(Z\),
then \(S\cap Z^{\rm irr}\) is nowhere dense in \(S\) and
\(S\setminus Z^{\rm irr}\) is real analytic smooth.
We apply these statements on a **connected** \(\mathcal V\) with
\(u\not\equiv0\), so no zero component of an ambient open set is
silently included.

The source's Definition 2.1 uses the embedded meaning of analyticity:
near a point of \(S\), there is a real analytic defining function
with nonvanishing differential whose zero set equals \(S\).
Its term "non-analytic" for a whole boundary means failure of this
property at **every** boundary point. An arbitrary smooth
parametrization that happens not to be analytic says nothing about
this embedded property.

For clarity about the proof being imported, Theorem 2.2 stratifies
the analytic critical set locally finitely into analytic submanifolds.
An \((n-1)\)-dimensional stratum would be noncharacteristic for the
elliptic equation and would carry both zero solution and zero normal
derivative. Analytic Cauchy uniqueness and connectedness would
force the solution to vanish identically. Corollary 2.3 excludes an
open part of the topological hypersurface from the lower-dimensional
critical set, then uses a real component with nonzero gradient
and the implicit-function/invariance-of-domain argument to identify
the hypersurface with an analytic zero surface. These proofs were
actually read from the publication; their stratification references
are not asserted to have been independently reread here.

The set (H1) uses the **entire complex gradient**. It is not the
set where the real Jacobian of
\((\operatorname{Re}u,\operatorname{Im}u)\) has rank less than two.
Rank-one regular zero surfaces are allowed by HNS. This distinction
is also why Part I needed the C142 regular-surface exclusion in
addition to its independent derivative-rank argument.

HNS Corollary 2.4 on p.407 is the resulting nonextension statement
for a nowhere-analytic zero boundary. The global Theorem 2.12 on
p.420 assumes **both** complete candidate boundaries are nowhere
analytic and Lipschitz, with connected complete exteriors and the
paper's common-background hypotheses. Its original statement is
available in sources/HNS/PUBLISHED_GLOBAL_SCOPE_P420.txt and the
project's existing page image. It is not applied here to arbitrary
smooth \(B\). Only the local ambient-solution input just stated is
used.

## Part III. The actual strictly smaller competitor is excluded

Fix any legal CB \(D\) satisfying (NA-patch). Suppose for
contradiction that a legal CB \(B\) obeys
\[
 \overline B\Subset D,\qquad
 F_B(\omega;d,k)=F_D(\omega;d,k)\quad
                    \text{for every }\omega\in\mathbb S^2.
 \tag{G1}
\]
At this stage neither a reference nor a capacity estimate is used.
Both fields are the actual fields for the same original unit plane.

### III.1. Exact domains and equality of the actual fields

Since \(\overline B\subset D\), every point of
\(G_D=\mathbb R^3\setminus\overline D\) belongs to \(G_B\), so
\[
 G_D\cap G_B=G_D.
\]
The legal CB definition makes \(G_D\) connected and unbounded.
Consequently the unbounded common-fluid component is exactly
\(E(D,B)=G_D\). Native fact **e069ec44db95bf21**, Part 1,
applied with original obstacles \(D,B\), the fixed \(p,k,d\), and
the equal complete complex FF4 data in (G1), gives
\[
 U_B=U_D\quad\text{on }G_D. \tag{G2}
\]
Part 3 of that same native statement explicitly records this
domain identification in the strict-N case. No comparison on a
hidden fluid component is being inferred.

The sets \(\partial D\) and \(\overline B\) are disjoint compact
sets, and
\[
 \delta_B=\operatorname{dist}(\partial D,\overline B)>0.
 \tag{G3}
\]
Thus the open set
\(\{x:\operatorname{dist}(x,\partial D)<\delta_B/2\}\)
is contained in \(G_B\). In particular the **entire** known wall
\(\partial D\) is an interior hypersurface in the domain of the
actual \(U_B\).

The constant-coefficient Helmholtz equation makes \(U_B\) real
analytic on \(G_B\). One can see the analytic regularity locally
by the harmonic lift
\(V(x,t)=e^{kt}U_B(x)\):
\((\Delta_x+\partial_t^2)V=0\). Interior harmonic regularity gives
analytic real and imaginary components; restricting to \(t=0\)
gives the assertion. There is no extension of \(U_D\) through
its material here. \(U_B\) already exists on both sides of
\(\partial D\).

For every \(y\in\partial D\), choose a smooth exterior normal
segment \(y+t\nu_D(y)\in G_D\) for sufficiently small \(t>0\).
Smooth boundary regularity for the actual zero-Dirichlet field
gives \(U_D(y+t\nu_D(y))\to0\). On this segment (G2) applies,
and \(U_B\) is continuous at \(y\) by its interior analyticity.
Therefore
\[
 U_B(y)=0\quad\text{for every }y\in\partial D. \tag{G4}
\]
Equivalently one may take the smooth exterior trace in (G2).
The trace vanishes on the complete known wall, not just on an
unproved accessible subset.

### III.2. Nontriviality, regular zeros, and the contradiction

The actual outgoing asymptotic for this fixed \(B\) gives a
constant \(C_B<\infty\) and a far radius such that
\(|s_B(x)|\le C_B/|x|\) there. Since \(|p(x)|=1\), sufficiently
far points satisfy
\[
 |U_B(x)|\ge1-|s_B(x)|\ge\tfrac12. \tag{G5}
\]
In particular \(U_B\not\equiv0\) on the connected domain \(G_B\).
This estimate uses only this individual actual field, with no
uniform bound over unknown competitors.

Apply HNS with
\[
 n=3,\quad \mathcal V=G_B,\quad
 Q_{\rm ell}=\Delta+k^2,\quad u=U_B,\quad S=\partial D.
\]
Every hypothesis is now paid. \(G_B\) is open and connected;
the equation is elliptic with real analytic coefficients;
the solution is analytic and nonzero by (G5).
The complete \(\partial D\) is a compact embedded smooth
two-dimensional manifold without boundary. Since it lies in
\(G_B\), it is closed relative to that ambient open domain.
Its inclusion in the zero set is (G4). The source's condition is
on this hypersurface in the ambient domain; it does not require
the full material \(D\) to be contained in \(G_B\).

HNS Corollary 2.3 implies that
\[
 \partial D\cap\{U_B=0,\nabla U_B=0\}
       \text{ is nowhere dense in }\partial D. \tag{G6}
\]
Let \(\Pi\) be the nonempty relatively open patch in (NA-patch).
It cannot be contained in the nowhere-dense set (G6), so
choose \(y_0\in\Pi\) with \(\nabla U_B(y_0)\ne0\).
At least one of the real analytic functions
\(f=\operatorname{Re}U_B\) and \(f=\operatorname{Im}U_B\)
has \(\nabla f(y_0)\ne0\); fix such an \(f\).

Here the regular-zero conclusion can be checked directly with
the actual smooth wall. Because \(f=0\) on \(\partial D\),
all its tangential derivatives vanish there. Thus
\(\nabla f(y_0)\) is a nonzero normal to \(\partial D\).
Translate and rotate real coordinates so that \(y_0=0\),
the tangent plane is \(\{x_3=0\}\), and
\(\partial_{x_3}f(0)\ne0\). Near zero the known smooth wall is a
graph \(x_3=\psi(x_1,x_2)\). The analytic implicit function theorem
makes the nearby zero set of \(f\) the unique real analytic graph
\(x_3=\phi(x_1,x_2)\). Substituting the smooth wall into \(f=0\)
and uniqueness of this graph give \(\psi=\phi\) on a smaller
disk. Shrinking the ambient neighborhood also keeps the wall
piece inside the relatively open \(\Pi\).

We have obtained a nonempty real analytic open subpatch of
\(\Pi\), contradicting (NA-patch). This proves the geometric
exit for every actual pair (G1).

The argument chooses a regular point somewhere in an open patch;
it does not assume that a specified nonanalytic point is regular.
It does not promote HNS's critical-set conclusion to a theorem
that the entire smooth zero wall is analytic. The stronger
classical question assigned elsewhere is not used.

## Part IV. Consumption of the independent references and the capacity module

### IV.1. General weak reference

Fix \(A_0,k,d,R\) as in the statement and assume (W).
Invoke precisely T1 of native fact **788781237016f43a** for these fixed data
and set
\[
 \varepsilon_{\rm NA}=\varepsilon_{\rm out}(A_0,k,d,R)>0.
\]
Let \(D\) be any legal CB obstacle with \(\overline D\subset B_R\),
capacity of the **closed** symmetric difference below this
radius, and (NA-patch). Let \(B\) be any element of
\(\mathcal F_{k,d}(D)\). If \(B\ne D\), T1 gives
\(\overline B\Subset D\). Part III excludes precisely that
actual pair. Hence \(B=D\).

The radius was chosen before \(D,B\) and before any of the
patch-specific neighborhoods in Part III. No further reduction
of it is needed to make the geometric argument work. This proves
part 1 of the theorem without a second-eigenvalue
condition.

### IV.2. Exact C142 reference input

Fix a legal reference \(K\) satisfying the complete C0–C4 data
and the stated reviewed C142 analytic input. Part I is a full
internal proof that
\(\{U_K\ne0\}\subset G_K\) is polygonally path connected and
contains the exterior of a sufficiently large ball. It is
therefore nonempty and its only component is unbounded. This
is exactly (W), not an everywhere-nonvanishing assertion.

Put \(A_0=K\) and choose any fixed \(R\) enclosing its closure.
T1 of native fact **788781237016f43a** supplies a single
\(\varepsilon_{\rm out}(K,k,d,R)>0\) for all legal \(D\) in
the stated capacity neighborhood and all legal matching \(B\).
Without (NA-patch), it leaves only
\(\overline B\Subset D\) among distinct competitors.
When \(D\) satisfies (NA-patch), IV.1 excludes that final
alternative at the same radius. When instead the separate
condition \(\lambda_2(K)>k^2\) is supplied, T2 of that same native
fact has its own complete spectral proof and gives uniqueness
at its possibly smaller radius. That spectral alternative is
not reproved here and is not mixed into the NA-patch route.

Every transition concerns the actual original-\(p\) field of
\(K\) or of the matched obstacles. The complex reflections in
C142 are equations for that same field, not extra illuminations.
Full-product holomorphy, all-\(Q\) growth, both legal rulings,
and independent whole-layer C4 are unchanged. No new reference
geometry has been certified.

### IV.3. Sphere as the already supplied T3 consequence

Fix \(k,a>0,c,d,R\) exactly as in statement part 3. Under the
unchanged P1/P2, invoke precisely Part 3 (T3) of native fact
**788781237016f43a** and its
\(\varepsilon_{\rm sph}(k,a,c,d,R)>0\). Its internal b7 bridge
and existing sphere proof supply the T1 conclusion for every
legal \(D\) in this neighborhood. For a \(D\) that also satisfies
(NA-patch), any different legal matching \(B\) must be strictly
smaller, and Part III excludes it. Thus
\(\varepsilon_{\rm sph,NA}=\varepsilon_{\rm sph}\) suffices.

The analytic reference sphere need not satisfy (NA-patch).
The actual known \(D\) does. The statement is separately
quantified for each fixed positive \(k,a\); it gives no uniform
radius, density/genericity assertion, or construction of such
nearby obstacles. C139 already owns exact-ball all-frequency
uniqueness; nothing in this step re-proves that result.

### IV.4. Logical status and retained limits

Parts II–III are the fully written local geometric exit. Part I
contains the entire new C142 weak-reference mathematics. The
capacity dependency is now accepted as **788781237016f43a**;
its complete statement and actual verification entry were read.
Its historical pre-submission header does not override its native
fact-graph status. No capacity proof is copied or reproved here.
The external HNS and reviewed C142 inputs are explicitly retained.
The integrated new consumer, including the new C142 bridge, still
has no native verdict and does not inherit the capacity acceptance.

The new use of (NA-patch) avoids a need for an unknown-inner
response estimate in this specified subcase; it does not establish
such an estimate. It preserves the original full walls and actual
exteriors. The capacity stage retains the full known-side filled
region; the geometric stage starts only after strict nesting.
There is no replacement by an arbitrary surface density, no hidden
fluid equality, and no physical donor/material construction.
General N, X, and the original all-CB target remain open.

---

## Complete RESULT.md

# Result: weak-reference capacity uniqueness with an actual nonanalytic wall patch

Worker stage11a, continuation round18. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated theorem candidate.**
Native fact_submit calls in this round: **0**.
No native acceptance is claimed for this new packet.

The requested integration is complete at author level.
For each fixed \(k>0,d,R\) and smooth nonempty reference \(A_0\)
with connected full exterior, assume that every component of
the actual original-unit-plane complex nonzero exterior is unbounded.
Then a positive closed-symmetric-difference capacity neighborhood
has the following conclusion: every legal known \(D\) in the fixed
ball that has a nonempty open wall patch containing no analytic
open subpatch has a singleton full FF4 fiber among **all** legal
CB competitors. No \(\lambda_2(A_0)>k^2\) condition is needed.

The complete domain argument is in PROOF Parts II–III.
For a strictly smaller matched \(B\), the common unbounded
exterior is exactly \(G_D\), and native e069ec44db95bf21 gives
\(U_B=U_D\) there. The actual \(U_B\) is analytic around the
entire known wall and has zero trace there. It is nontrivial
on connected \(G_B\) by its original-plane far behavior.
HNS2013 Corollary 2.3 supplies a regular zero in the open patch;
the analytic implicit graph is an analytic wall subpatch,
contradicting (NA-patch). The source concerns the full complex
critical set, not the rank-one locus.

The complete C142 reference-input corollary includes all 509
lines of stage11b8's new proof as attributed internal text.
Its derivative-rank cover, regular-phase restrictions, both axes,
all finite multiplicities, curve-cone path argument and full
compact-\(H^1\) fragment conclusion remain intact. The 45-line
C0–C4 block matches the original criterion exactly. Hence
C0–C4 supplies (W); without (NA-patch) only the smaller branch
remains, while with (NA-patch) the full fiber is singleton.
The independent spectral addition remains a separate alternative.

The fixed-sphere consequence invokes the existing T3 with its
exact C139 P1/P2 for each fixed \(k,a,c,d,R\). The reference
sphere may be analytic; (NA-patch) is imposed on the actual \(D\).
There is no new sphere proof, uniform radius across frequency
or size, density/genericity assertion, or family construction.

## Native dependency resolved during this round

At natural completion, the narrow exact native lookup returned
**fact_id 788781237016f43a**. Its complete statement was retrieved
and read. The actual verification entry
**b4478ed8f36a6f9f**, timestamp
2026-10-21T18:09:37.067209+00:00, records
**correct**, critical_errors=[], gaps=[], write_error=null.
The fact's predecessors are 4cd51a75ed22d09d and
e069ec44db95bf21. Its T1/T2/T3 scope is exactly the scope consumed
in PROOF Part IV, including the explicit sphere P1/P2 premises.

The initial pending dependency labels were therefore replaced
before this packet's publication. No missing public gate
directory was treated as a negative verification result.
The fact graph and actual native verification control status.
The capacity proof was not copied, rederived, altered, or submitted.
The preserved a16 S/P hashes remain unchanged.

**What remains unverified is this integrated new consumer,
including the internally reproduced C142 weak-reference bridge.**
Its completed independent reader found no carrying gap under
the exact inputs, but that report is ADVICE_ONLY. Neither that
opinion nor the newly accepted capacity fact verifies this packet.

## Validation, boundaries, and next step

The author read the assembled statement and new proof through,
checked the domain/equality/trace/nontriviality/regular-point
transitions, and compared the full internal b8 proof and C0–C4
to their originals byte for byte. The primary published HNS
local statements and complete proofs were read, copied as exact
source excerpts, and checked for complex-solution and global-scope
differences. The accepted capacity statement was read in full.
These are author and source checks, not a new verifier result.

No unknown-inner response upper bound is proved. The local
geometric obstruction applies separately to each strict pair
and needs no uniform collar. It is not weakened to a single
nonanalytic point. C020's flat-join patch is not automatically
an NA-patch. HNS's global theorem requiring both entire walls
nowhere analytic is not applied to the arbitrary smooth competitor.
C142's all-domain/all-angle/C4 hypotheses and quartic failure
scope remain unchanged.

Source attribution remains with C043, C029, C084, C137, C139,
C142, stage11b8, and HNS as detailed in SOURCE_SCOPE.md.
The complete walls, original source amplitude, and hidden-fluid
boundaries are retained. No arbitrary density, additional data,
new reference geometry, or physical construction is introduced.
General N, X, and the original all-CB theorem remain open.

Route worth continuing: **yes**.
Recommended next step: main's whole reading and choice of a
later single native gate for this complete consumer, citing
788781237016f43a and e069ec44db95bf21 and supplying the exact
external HNS/C142 inputs. There is no unresolved capacity
dependency to replay, and no automatic additional round begins.

---

## Complete SOURCE_SCOPE.md

# Sources, applicability, and dependency boundary

Worker stage11a, continuation round18. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated consumer.**
Paths beginning results/, control/, literature/, or materials/ are
project-relative; sources/ paths are relative to this result packet.

## What is and is not established in this packet

The packet contains one theorem with independent reference inputs. The new
actual-domain application of the published local analytic-zero
obstruction excludes every strictly smaller matched competitor when
the actual known \(D\) has a nonempty relatively open wall patch
containing no real analytic open subpatch. The complete new C142
weak-reference bridge is included as internal text with its author's
attribution. The capacity part is consumed only through the explicitly
declared, accepted native fact 788781237016f43a.

At the initial dependency check, the public
results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER_GATE/RESULT.md
was not available. The initial narrow native fact_search did not return
an exact accepted a16 weak-reference statement, so development began
with T1/T2/T3 explicitly pending. At the natural-completion check,
native fact_search returned **788781237016f43a**. Its **complete
native statement** was retrieved with fact_get and read, including
all reference, capacity, competitor, T1/T2/T3, and sphere P1/P2 scope.
The actual verification entry **b4478ed8f36a6f9f** was then fetched
with gm_get: timestamp 2026-10-21T18:09:37.067209+00:00,
verdict correct, critical_errors=[], gaps=[], write_error=null.
Thus the capacity dependency is resolved. The new packet cites
that fact and has no native acceptance of its own.
There is no fact_submit in this round; stage11n/n18 performed the gate.

## Native facts actually used

**e069ec44db95bf21**, Complete exposed-contact and N/X entrance for
the original CB pair. Its complete native statement was read.
Part 1 gives equality of actual fields only on the unbounded common
fluid component \(E\). Part 3 gives the exact original strict-N order
and \(E=G_+\). In the new geometric argument, the already supplied
\(\overline B\Subset D\) makes \(E=G_D\), so \(U_B=U_D\) there.
The whole known wall is an interior hypersurface in \(G_B\).
No hidden-component equality is extracted.

**788781237016f43a**, One-body capacity exclusion from a reference
with no bounded nonzero component. The complete native statement
was read at natural completion; its exact T1, T2 and Part 3 (T3)
are invoked in PROOF Part IV. The spherical part remains conditional
on its explicit P1/P2. The actual correct verification has no gaps
and no write error; the node exists in the fact graph. The frozen
statement's pre-submission candidate header is provenance, not its
current acceptance status. CAPACITY_DEPENDENCY.json records the
actual receipt fields without duplicating the capacity proof.

No other native fact is a new logical predecessor of this packet.
The accepted capacity fact's own dependencies, including
4cd51a75ed22d09d, remain inside that fact. Accepted
0ba9435267191a4a has stronger reference/spectral hypotheses and is
not used under (W). Search hits are not additional premises.

## Preserved a16 capacity module

The exact completed source is
results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER/.
Its full STATEMENT.md, RESULT.md, SOURCE_SCOPE.md, and CHANGE_NOTE.md
were read in this round. The 1141-line proof was neither rederived
nor copied into this packet. Only its identity was checked:

| File | SHA-256 |
| --- | --- |
| STATEMENT.md | 55542e3f24bad57b96b92d2f2f8b97c4b8ace01efb41d23e380997010f4b537a |
| PROOF.md | d35d22198ea716179de5ce330cc51d435d9a277034c645e17bc9f851919e3ff9 |

T1's exact input is an independently supplied smooth nonempty
reference with connected entire exterior, the actual unit-plane
field satisfying (W), and one fixed enclosing ball for \(D\).
It uses capacity of the **closed** symmetric difference. Its
arbitrary-competitor conclusion leaves precisely
\(\overline B\Subset D\). T2 additionally requires
\(\lambda_2(A_0)>k^2\). T3 uses the complete historical C139
P1/P2 and the sphere bridge already included internally in a16.
The present geometric step does not change any of those inputs.

The complete mathematical C139 P1/P2 premises are retained in the new
statement. Their original copies and bindings remain in
results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER/sources/C139/.
The fixed historical commit is
7cc51ec9ce79bf19e49b0514fa8bfce5756096df, with prefix
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/.
Original PROOF.md lines 26–36 state P1/P2; lines 40–166 carry
their reconstruction. The recorded original run is
20261015T093527Z_1fc153a9c375. This round uses the fully read a16
interface and its source ledger; it does not claim a fresh reading
of those original C139 proofs or reviews.

T3 is consumed as a special consequence of 788781237016f43a,
not re-proved from the series. Its entire b7 bridge remains in
the accepted capacity proof. P1/P2's old review is not what
verifies that fact and does not verify this new packet.
The CHHMB continuity theorem and spectral proof stay within a16;
their primary text was not reread or invoked separately here.

## Complete C142 bridge and original reviewed input

The finished source is
results/launch-20261021/N_C142_WEAK_NONSEPARATION/,
author stage11b round8, GM 6805d74715ec3663.
Its full S (129 lines), P (509 lines), RESULT, and SOURCE_SCOPE
were personally read. The entire P is reproduced verbatim in
PROOF.md Part I. Exact copies of all four files are in sources/b8/.
This is internal mathematics, not an unverified predecessor citation.
The complete b8 C0–C4 block is reproduced verbatim in the statement.

The completed public independent review
control/launch-20261021/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md
was read in full. It reports no carrying gap under the exact
declared C142 inputs. It is ADVICE_ONLY; neither the review nor
the source GM entry is a native verdict. No new reader was spawned.

The original C142 criterion and the actual original review records
were read in full from b8's saved public copies and preserved here:

| Object | Scope actually read |
| --- | --- |
| TRANSFERABLE_CRITERION.md | All 151 lines: C0–C4, compact-cut theorem/local complex-surface input, two-ruling use, actual reference-identifiability consumer, certification and quartic limits. |
| review_001/ACTUAL_RESPONSE.json | Entire mathematical review and its explicit scope restrictions. |
| review_001/NATIVE_VERIFICATION.json | Entire native mathematical return, separately from ACTUAL_RESPONSE bytes. |
| review_001/FINAL_PACKET_BINDING.json | Entire binding; listed files other than the criterion are not thereby counted as read. |
| review_001/NATIVE_RETURN_BINDING.json | Entire original run/return binding. |

The immutable source identity is:

    commit: f4788f132341cad3e94de5e98ab789add29b72bb
    archive:
    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/
    criterion: extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
    review: final_001/files/math/extension/review_001/
    paper_id: local-C142
    theorem_id: T_reference_criterion; compact-cut/sliced-common-germ input
    arXiv: not applicable

The original run is 20261015T183053Z_461eca6eceb8; its return
binding is dated 2026-10-15T18:38:34.356751+00:00 and records
correct with no critical errors or gaps. The criterion's SHA-256 is
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
The complete carrying analytic theorem and its C140/C139
commit/hash identities are retained in the reproduced Part I §1.
The earlier long C140/C139 carrying proofs and the 1300-line
ellipsoid proof were not reread or replayed in this round.

The independently supplied hypotheses still require the actual
full-field continuation on the entire product, the real equation
on the entire real continuation domain, original-plane phase,
full-angle estimates with certified constants, reflection before
both legal line restrictions, and separate whole-layer C4.
The derivative-rank and curve-cone proof is complete internal text.
No finite-mode substitute or arbitrary density is used.

The original quartic result only obstructs the specified small-cut
whole-quadric product extension of the actual equal-axis quartic
field. It does not prove quartic uniqueness/nonuniqueness or rule
out every alternative coordinate or continuation domain.
The original review expressly retains these limits. This consumer
does not turn that quartic example into a C0–C4 certificate.

## HNS published primary source and precise mathematical use

N. Honda, G. Nakamura, M. Sini, *Analytic extension and reconstruction
of obstacles from few measurements for elliptic second order
operators*, Mathematische Annalen 355 (2013), 401–427,
DOI:10.1007/s00208-012-0786-0.
The [official publication record](https://link.springer.com/article/10.1007/s00208-012-0786-0)
was opened. It gives online publication 2012-02-04, revised
2011-10-06, and the 2013 volume/pages. No arXiv identifier is
invented. The older 2008 preprint is not used.

The project already supplied the published PDF and extracted text:

    literature/papers/Honda_Nakamura_Sini_2013.pdf
    literature/papers/Honda_Nakamura_Sini_2013.txt
    text SHA-256:
    08cca08b874435bd0532c41b272d0a3517a1d91acbf4d1cbb966f26229857804

This round read text lines 1–363 completely (printed pp.401–407,
including physical normalization, Definition 2.1, Theorem 2.2,
Corollary 2.3, both complete proofs, and Corollary 2.4), plus
1103–1177 (the p.420 global theorem and its immediate context).
The already supplied image
literature/papers/HNS_2013_nonanalytic_scope_p420.png was viewed
to check the closure bars in the global statement.
No extraction, full-paper rereading, or algorithmic audit is claimed.

The exact literal local original is reproduced in
sources/HNS/PUBLISHED_PP405_407.txt (source lines 239–363);
sources/HNS/PUBLISHED_GLOBAL_SCOPE_P420.txt preserves 1103–1177.
These are source copies, not paraphrase cards. PROOF Part II
also states every hypothesis and conclusion actually used.

The relevant solution is complex and nonzero on a connected
ambient domain. The critical set is
\(\{u=0,\nabla u=0\}\), not the rank-less-than-two locus.
The complete smooth \(\partial D\) is a closed topological
hypersurface **inside** \(G_B\), and the actual \(U_B\) vanishes
there. The source corollary therefore finds a regular point in
every nonempty open wall patch. The real analytic implicit
function argument is expanded again for the smooth actual wall.

HNS Theorem 2.12 requires both entire walls nowhere analytic;
that global comparison class is not the present arbitrary-smooth-\(B\)
class. The local geometric exit is credited to HNS, not advertised
as a new nodal theorem. We make no claim of worldwide novelty.
The full FF4 equality agrees with the source's far-field equality,
since in three dimensions \(F=4\pi u^\infty\).

The new proof obtains its analytic neighborhood separately for
each strict pair. There is no uniform unknown-inner collar,
response norm, or field budget. Merely one nonanalytic point,
or an unspecified nonanalytic wall, is not substituted for
(NA-patch). The stronger classical issue assigned to sub58 is
not used or investigated here.

## Retrieval, reading limits, and attribution

Native gm_search recovered the assigned b8/a16/HNS findings and
the C142 scope direction. Native fact_search was used before
proof, including a narrow weak-reference query and a nonanalytic
wall query. The complete relevant e069 statement was retrieved
with fact_get. A first overly long combined retrieval truncated;
no complete reading is claimed for the omitted unrelated facts.
The relevant source reads were subsequently made in bounded
segments.

One search_arxiv_theorems query asked for the complex critical
nodal theorem and hypersurface consequence. It returned three
nonmatching results (combustion free boundary, thin obstacle,
and a complex hypersurface statement); none was used. A public
exact-title correction/erratum search returned no identified
correction to HNS. The direct DOI open failed; the official
Springer article URL succeeded. This is a limited correction
check, not an exhaustive absence claim. No private manuscript
was sent to search.

The full current TASK, PROBLEM, expert_guidance/GUIDANCE, and
the two launch/history START_HERE files were read. Main-role
Goal/delegation actions were not adopted by this bounded worker.
The full completed HNS consumer source note was read, as were
the completed C142 independent review and exact original
criterion; they were navigation and advice, not correctness sources.
Only this worker's own local-memory tail was read.

| Existing source | Attribution retained |
| --- | --- |
| C043 phase031/phase032 | Original-plane mass and response architecture; binary mask, entire gradient, component selection, compactness mechanism. |
| C029 | Independent reference spectral criterion and the two-real-directions argument. |
| C084 | Complete filled geometry and preservation of hidden fluid. |
| C137 | Full-source/reference-budget architecture; no unknown-inner upper budget is supplied by the new wall argument. |
| C139 | Exact sphere P1/P2 and prior all-frequency exact-ball uniqueness. |
| C142 | Entire analytic reference criterion, both full reflections/rulings, and independent whole-layer certificate. |
| stage11b8 | Complete new derivative-rank/curve-cover/nonseparation bridge, reproduced internally with attribution. |
| HNS2013 | Local analytic-zero-wall obstruction used for the smaller competitor. |

These historical mechanisms were recalled through the named
complete current packets and task direction, not all personally
re-read from their original proofs this round. C020's flat-join
patch may contain analytic subpatches, so it is not automatically
an NA-patch. R019/C093–95 remain the full-original-source and
self-consistency counterpressure: no universal source-impossibility
claim or physical construction is introduced here.

## Execution and deliverable

The sole mathematical publication is one AUTHOR_UNVERIFIED
gm_add proof_attempt carrying the complete statement/proof and
scope. No manual global-memory or fact-graph writes occur.
The packet and the required native timestamped
worker_report/stage11a report are the public handoff.

No actor/helper, Goal, fact_submit, mathematical computation,
certificate replay, new geometry, physical donor/tori/material
construction, account/model change, root-control edit, or outward
publication is performed. The source-byte comparisons and hashes
are document integrity checks only. Natural completion of the
specified consumer is the requested graceful boundary, not a
claim that the general CB theorem is proved.

---

## Complete CHANGE_NOTE.md

# Change note: the geometric exit and the C142 reference consumer

Worker stage11a, round18. Status **AUTHOR_UNVERIFIED**.
This is a new, separate consumer with independent reference inputs. The original a16,
b8, C142 and C139 packets and GM entries are preserved.

1. The general reference hypothesis is exactly a16 (W): every
   connected component of the actual complex nonzero exterior
   is unbounded. The capacity metric remains the closed symmetric
   difference, with only the known \(D\) in a fixed enclosing ball.
   Every legal CB competitor is still quantified.

2. The actual \(D\) receives the additional (NA-patch) condition:
   one nonempty relatively open wall patch contains no real
   analytic open subpatch. It is not an assumption on the
   reference or competitor and is not reduced to a single point.

3. PROOF Parts II–III add the complete actual-domain geometric
   argument. After strict nesting, \(E=G_D\), the actual \(U_B\)
   is analytic around the whole \(\partial D\), and equality on
   \(E\) gives its zero trace there. HNS supplies a regular point
   in the specified patch; the analytic implicit graph contradicts
   (NA-patch). The full complex critical set is used correctly.
   No unknown-inner uniform estimate or second spectrum is needed.

4. The entire new 509-line stage11b8 proof is included verbatim
   as PROOF Part I. Its full C0–C4 block is reproduced in
   STATEMENT.md, with original criterion and review copies.
   The internal bridge supplies (W) without treating an
   unverified sibling result as an accepted predecessor.
   Its independent reader's no-gap conclusion is advice only.

5. The a16 capacity proof is not copied, rederived, changed,
   or submitted. At the natural-completion check, its native
   acceptance **788781237016f43a** was found; the complete
   statement and actual correct verification entry were read.
   T1/T2/T3 now cite that fact at exactly its accepted scope.
   The initial pending labels were removed before publication.

6. The main new conclusion under (W) and (NA-patch) uses the same T1 radius
   to give a singleton full fiber for every eligible \(D\) with
   (NA-patch). The C142 corollary states both the residual smaller
   branch without that condition and its full exclusion with it.
   The separate T2 spectral alternative remains separate.

7. The sphere consequence consumes existing a16 T3 under its
   exact C139 P1/P2. It adds (NA-patch) only to the actual \(D\);
   the reference sphere may be analytic. No new sphere proof,
   all-frequency uniform radius, density, genericity, or family
   construction is supplied.

8. The published HNS original context, complete local theorem
   and corollary with proofs, and global-scope excerpt are
   accessible as exact supplied-source excerpts. Its global
   both-walls-nowhere-analytic theorem is not misapplied.
   C142's full-product/full-angle/C4 requirements and quartic
   failure boundary remain unchanged.

This increment is an integration of independently supplied
reference input with a declared geometric exit. C043, C029,
C084, C137, C139, C142, stage11b8, and HNS keep their respective
mechanism attribution. No stronger general-CB or source-budget
claim is made.

