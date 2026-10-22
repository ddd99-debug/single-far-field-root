started_at_utc: 2026-10-21T20:05:26.174071+00:00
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
session id: 01a16011-93e3-7710-93b2-b574f2d4d4dd
--------
user
Run_id: 20261021T200526Z_0e0e770428e0. Statement: # A strong analytic neighborhood of every fixed sphere has a singleton full CB fiber

execution_backend: PHAROS. Author: stage11a, continuation round22.
Status: AUTHOR_UNVERIFIED, one complete integration proof; no fact_submit.
The two new source modules are reproduced internally in P.md and are not
asserted to be accepted predecessors. The direct native predecessor is
f0504a2b98a31670, used only at its accepted parts 2 and 5.
The frozen status prose in its saved statement predates its acceptance.

## Physical class and analytic norm

Fix \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and \(c\in\mathbb R^3\).
The original incident field is \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. A legal CB obstacle \(C\) is a nonempty bounded open
subset of \(\mathbb R^3\) with path-connected material, complete compact
connected embedded one-sided \(C^\infty\) boundary, and connected complete
exterior \(G_C=\mathbb R^3\setminus\overline C\). Handles are allowed.

Its actual sound-soft total field \(U_C=p+s_C\) solves
\[
 (\Delta+k^2)U_C=0\ \text{on all of }G_C,\qquad
 U_C|_{\partial C}=0,
\]
where \(s_C\) is outgoing. The complete complex FF4 convention is
\[
 s_C(R\theta)=\frac{e^{ikR}}{4\pi R}F_C(\theta;d,k)+O(R^{-2}).
\]
Define its full same-experiment fiber by
\[
 \mathcal F_{k,d}(C)=
 \{B:B\text{ is any legal CB obstacle},\
       F_B(\theta;d,k)=F_C(\theta;d,k)\ 
                         \text{for every }\theta\in\mathbb S^2\}.
\]
No a priori geometric, analytic, spectral, size, response, or proximity
condition is imposed on \(B\) beyond this original class.

On complex vectors the dot product is bilinear and the norm is Hermitian.
For \(\sigma>0\) put
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\}.
\]
For \(f\) holomorphic on an open neighborhood in \(Q\) of
\(\overline{Q_\sigma}\), real on the real sphere, put
\[
 \|f\|_\sigma=\sup_{\overline{Q_\sigma}}|f|,\qquad
 D_f=\{c+r\omega:\omega\in\mathbb S^2,\ 0\le r<a+f(\omega)\}.
\]
The positive radial function includes a neighborhood of \(c\) in this
material. The closure of \(Q_\sigma\) is compact: if \(\omega=u+iv\in Q\),
then \(u\cdot v=0\) and \(|u|^2=1+|v|^2\).

For any fixed \(0<\rho<a/4\) and \(L_{\rm ann}>a\), write
\[
 K_{\rho,L_{\rm ann}}=\{x\in\mathbb R^3:\rho\le|x-c|\le L_{\rm ann}\},
 \quad
 T_\tau=\{z\in\mathbb C^3:\operatorname{dist}(z,K_{\rho,L_{\rm ann}})<\tau\}.
\]

## Scoped external results and accepted native input

The following historical results are used as explicit external results,
with their original proofs, exact immutable bindings, and actual original
reviews preserved in sources/ and SOURCE_ACCESS.md. Their original
correct returns do not verify this new integration. They are not new
hypotheses on \(f\) or on a competitor.

**C043 phase031(B), absolute capacity uniqueness.**
For compact \(K\subset\mathbb R^3\), define
\[
 \operatorname{cap}_N(K)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K}}\int_{\mathbb R^3}|\nabla\eta|^2.
\]
For every \(k,R>0\) there is \(\epsilon_{043}(k,R)>0\), uniform in
the center and the real unit incident direction, such that any bounded
open one-sided smooth reference \(C\), with connected complete exterior,
\(\overline C\subset B_R(c)\), and
\(\operatorname{cap}_N(\overline C)<\epsilon_{043}(k,R)\), is uniquely
determined among all obstacles of that admissible class by the complete
complex far field for the same coefficient-one plane. That historical
class also allows multiple material components and the empty obstacle;
only its legal-CB subcase is needed here. The competitor has no
containment, capacity, or nesting premise.
Source: local-C043-phase031, theorem B, commit
5afeef3da02a27edf671e3b35f90083fd504ec03. The complete S/P and actual
review are saved. This is absolute capacity, not the capacity of a
symmetric difference.

**C137, fixed complete outgoing inverse and physical load.**
For the fixed real annulus \(\mathcal A=\{x:a<|x|<b\}\), \(b>a\),
let \(V=\{v\in H^1(\mathcal A;\mathbb C):\operatorname{Tr}_{|x|=a}v=0\}\)
with its full \(H^1\) norm and anti-dual \(V'\). The full outgoing
DtN \(\Lambda_b\), whose degree-\(\ell\) multiplier is
\(k(h_\ell^{(1)})'(kb)/h_\ell^{(1)}(kb)\), is bounded
\(H^{1/2}(S_b)\to H^{-1/2}(S_b)\), with norm at most \(1+1/b+k\)
in the area-normalized spectral sphere norms. The operator
\[
 \langle B_0w,v\rangle
 =\int_{\mathcal A}(\nabla w\cdot\nabla\bar v-k^2w\bar v)
       -\langle\Lambda_b\operatorname{Tr}_bw,\operatorname{Tr}_bv\rangle
\]
has a finite inverse \(V'\to V\) for every \(k>0\).
All outgoing angular modes are retained; the complete radial extension
of trace \(g=\sum g_{\ell m}Y_{\ell m}\) is
\(\sum g_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}/h_\ell^{(1)}(kb)\).
The actual total-field load is
\(\langle(\partial_r-\Lambda_b)p,\operatorname{Tr}_bv\rangle\).
Source: local-C137-packet002, Lemma 2 and Lemma 6 equation (6.1)
and its gluing proof, commit 99e34bc1c748dda09f0130ed9220dc87be4813da.
Only this fixed inverse, full radial representation, and original-load
scope is used. The new complex coefficients and their holomorphic
inverse family are proved internally.

**C139, complete sphere continuation and positive-radius common-germ law.**
Put \(A=ka\), \(h_\ell^{(1)}=j_\ell+i y_\ell\), where \(j_\ell,y_\ell\)
are the spherical Bessel functions, and let \(P_\ell\) be the Legendre
polynomial with \(P_\ell(1)=1\). The complete series is
\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
                     h_\ell^{(1)}(t)\right]P_\ell(\mu).
\]
P1 gives its holomorphic realization on \(\mathbb C^*\times\mathbb C\),
full finite-derivative convergence on compact punctured real sets, and
the actual homogeneous sphere continuation
\[
 \widetilde U_0(x)=e^{ikd\cdot c}
 W_A\left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c.
\]
It solves Helmholtz, equals the actual ball field outside \(B_a(c)\),
is invariant under rotations about \(c+\mathbb Rd\), and equals
\(p+O(|x-c|^{-1})\) uniformly at real infinity.
Set \(W_A^\sharp(t,\mu)=\overline{W_A(\bar t,\bar\mu)}\).
P2 says that every nonconstant holomorphic disk germ \(\gamma\)
into \(\mathbb C^*\times\mathbb C\) with
\(W_A\circ\gamma=W_A^\sharp\circ\gamma=0\) and positive real
initial radial coordinate \(b>0\) has \(b=A\).
This includes ramified germs and all positive radii. It assumes
no obstacle, center position, simple zero, or unramified projection.
Source: local-C139, PROOF P1/P2 and §§2.1–2.6, commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df.
Those sections reconstruct both inputs in the stated range, including
the full outgoing tail and arbitrary center ends; the original review
explicitly checks them. Thus the spherical application below does not
silently erase a conditional premise of the native fact.

**Native reduction, fact_id f0504a2b98a31670, parts 2 and 5.**
For \(A_0=B_a(c)\), the preceding P1/P2 certify condition (W):
every connected component of
\(G_{A_0}\setminus\{U_{A_0}=0\}\) is unbounded.
For any fixed origin-centered \(0<R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\)
with \(\overline{A_0}\subset B_{R_{\rm amb}}(0)\), there is
\(\delta_{\rm red}>0\), depending only on these fixed data and \(k,d\),
such that every smooth ambient diffeomorphism \(\Psi\), equal to the
identity outside \(B_{S_{\rm amb}}(0)\), with
\[
 t(\Psi):=\sup_{\mathbb R^3}|\Psi-I|
            +\sup_{\mathbb R^3}\|D\Psi-I\|_{\rm op}<\delta_{\rm red},
\]
has legal \(D=\Psi(A_0)\), closure inside \(B_{R_{\rm amb}}(0)\),
and every distinct \(B\in\mathcal F_{k,d}(D)\) satisfies
\(\overline B\Subset D\). In its full conclusion,
\(O_D=G_D\setminus\overline{E(D,B)}=\varnothing\), where \(E(D,B)\)
is the unbounded common exterior. All hidden fluid was included in
\(O_D\) before that conclusion. No initial ball or topology bound
is imposed on \(B\). We do not replace this accepted reduction by
a statement about the difference of two fields in hidden fluid.

## Complete theorem

For EVERY fixed \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and
\(c\in\mathbb R^3\), there are finite \(\sigma>0\) and
\(\varepsilon>0\), chosen before \(f\) and \(B\), such that every
\(f\) holomorphic near \(\overline{Q_\sigma}\), real on \(\mathbb S^2\),
and satisfying \(\|f\|_\sigma<\varepsilon\), defines a legal \(D_f\)
and obeys
\[
                  \mathcal F_{k,d}(D_f)=\{D_f\}.
\]
The competitor ranges over ALL original legal CB obstacles, without
closeness, analyticity, radial form, size, topology, norm, capacity,
or spectral premises beyond the original class.

A choice of the constants is supplied in P.md: first choose
\(\rho\) from the C043 absolute-capacity threshold at \(R=a\);
then take \(L_{\rm ann}=2a\) and the FC values
\(\tau_+=\rho/16\), \(b=(a+L_{\rm ann})/2\), and finite \(\sigma\).
The final \(\varepsilon\) is one positive minimum paying the FC
construction, the consumer's strict tolerances, legality, and the
native global \(C^1\) reduction. It contains no \(B\)-dependent quantity.

This is a fixed strong analytic neighborhood about each fixed sphere.
It does not claim every \(C^1\)-small analytic wall, a radius uniform in
frequency, arbitrary known-body topology, or general CB/SC uniqueness.
C029 already gives a particular \(C^3\) near-\(B_{4/k}\) class against
arbitrary competitors. The present scope overlaps it and proposes a
different, stronger analytic norm neighborhood for every fixed sphere;
no worldwide novelty claim is made.

. Proof:
# One complete strong-analytic full-fiber proof

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
The source modules below are internal parts of this one proof, not native
predecessors. Their original source/status prose is retained verbatim for
provenance. A statement there that FC or the consumer has a limited scope
describes that frozen module, not the final integration in Part E.

The direct native citation is fact_id f0504a2b98a31670, parts 2 and 5,
at the exact scope stated in S.md. The complete accepted statement is
saved in sources/native/. C043, C137 and C139 are explicit reviewed
historical results with source-access text in SOURCE_ACCESS.md; none has
been assigned an invented fact_id. The historical premises are discharged
at their original reviewed scope, not merely by their status labels.

Every symbol in a frozen block is local to that block. In particular its
\(L\) is the annulus radius \(L_{\rm ann}\), not the origin-centered
\(L_{\rm amb}\) used in Part C. Its FC \(A\in SO(3)\), dimensionless
\(A=ka\), and reference \(A_0\) have different locally declared meanings.
In the final application both blocks use the SAME
\(k,d,a,c,\rho,L_{\rm ann},\sigma,\tau_+=\rho/16\), the SAME original
\(p\), and the SAME exact sphere continuation.

The four frozen source blocks are reproduced in full, including the
entire 642-line FC argument and the entire 569-line consumer argument.
The few escaped closing dollar signs in the FC source are unchanged
source typography; the formulas retain their displayed meanings.
The new mathematics connecting the modules and the native reduction is
in Parts C–E. No mathematical step in either source block is omitted.

# Part A. Full internal fixed-analytic continuation construction

<!-- BEGIN EXACT FC S.md -->
# Fixed analytic known-side inner extension

execution_backend: PHAROS. Author: stage11a, continuation round 21.
Status: AUTHOR_UNVERIFIED; complete affirmative candidate for the assigned FC
question. No fact_submit is authorized or made. Historical inputs retain
their exact original scopes; their reviews do not verify this new argument.

Fix $k>0$, $d\in\mathbb S^2$, $a>0$, $c\in\mathbb R^3$, $L>a$, and
$0<\rho<a/2$, all before the shapes. Retain the one original incident field

\[
 p(x)=e^{ikd\cdot x}
\]

with coefficient exactly one. The dot product on complex vectors is
bilinear; vector norms and distances are Hermitian Euclidean norms. Set

\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\},
\]
\[
 K_{\rho,L}=\{x\in\mathbb R^3:\rho\le |x-c|\le L\},\qquad
 T_\tau=\{z\in\mathbb C^3:\operatorname{dist}(z,K_{\rho,L})<\tau\}.
\]

For a function $f$ holomorphic on a neighborhood in $Q$ of
$\overline{Q_\sigma}$, real on the real sphere, write

\[
 \|f\|_\sigma=\sup_{\overline{Q_\sigma}}|f|,\qquad
 D_f=\{c+r\omega:\omega\in\mathbb S^2, 0\le r<a+f(\omega)\}.
\]

Let $U_f=p+s_f$ be the actual complete sound-soft total field of $D_f$:
it solves $(\Delta+k^2)U_f=0$ on
$G_f=\mathbb R^3\setminus\overline{D_f}$, has zero trace on the whole
wall, and $s_f$ is outgoing. The far field, when named, has the unchanged
FF4 convention $s_f(r\theta)=e^{ikr}F_f(\theta)/(4\pi r)+O(r^{-2})$.
Let $U_0$ be the field of $B_a(c)$.

The exact C139 sphere continuation is denoted $\widetilde U_0$. More
explicitly, let $j_\ell,y_\ell$ be spherical Bessel functions,
$h_\ell^{(1)}=j_\ell+i y_\ell$, and $P_\ell(1)=1$ the Legendre
polynomial. With $A=ka$, C139 P1 supplies the full holomorphic realization
on $\mathbb C^*\times\mathbb C$ of

\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
 h_\ell^{(1)}(t)\right]P_\ell(\mu).
\]

On the branch specified below,

\[
 \widetilde U_0(z)=e^{ikd\cdot c}
 W_A\left(kr(z),d\cdot\frac{z-c}{r(z)}\right),\qquad
 r(z)=\sqrt{(z-c)\cdot(z-c)}.
\]

This uses only C139 P1. Its P2 common-zero law and its competitor theorem
are not premises of the present argument.

**Affirmative FC theorem, author candidate.** There are finite
$\sigma>0$, $0<\tau<\rho/4$, $\varepsilon_0>0$, and $C<\infty$,
depending only on the fixed data and the fixed choices made from them,
such that every $f$ above with $\|f\|_\sigma<\varepsilon_0$ defines a
smooth legal CB body and has a single-valued function

\[
 H_f\in\mathcal O(T_\tau),\qquad
 (\Delta_z+k^2)H_f=0,
\]

which agrees with the actual $U_f$ on the entire real exterior portion
$T_\tau\cap\mathbb R^3\cap G_f$, and satisfies

\[
 \|H_f-\widetilde U_0\|_{L^\infty(T_\tau)}
       \le C\|f\|_\sigma.                                      \tag{FC+}
\]

Thus the requested modulus can be chosen as $\varpi(t)=Ct$.
No existence or unknown norm of $H_f$ is a premise.

Here is the complete coefficient interface used to construct it. Choose

\[
 b=(a+L)/2,\quad \tau=\rho/16,\quad r_*=\rho/2,\quad M=L+\tau,
 \quad \Gamma=\sqrt2 M/r_*,
\]
\[
 T=\log(b\Gamma/r_*)+2,\qquad \sigma=e^{T+2}.                    \tag{1}
\]

For any area-orthonormal complex spherical-harmonic basis
$Y_{\ell m}$, $-\ell\le m\le\ell$, on $\mathbb S^2$, let

\[
 g(\omega)=U_f(c+b\omega)-U_0(c+b\omega),\quad
 g_{\ell m}=\int_{\mathbb S^2}g\overline{Y_{\ell m}}\,d\omega,
 \quad g_\ell=\sum_{m=-\ell}^{\ell}g_{\ell m}Y_{\ell m}.
\]

There is a fixed finite $C_b$ such that, for every degree,

\[
 \|g_\ell\|_{L^2(\mathbb S^2)}
 \le C_b\sqrt{2\ell+1}\,e^{-\ell T}\|f\|_\sigma,\qquad \ell\ge0. \tag{2}
\]

The constructed continuation is the full series

\[
 H_f(z)=\widetilde U_0(z)+
 \sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}
 g_{\ell m}\frac{h_\ell^{(1)}(kr(z))}{h_\ell^{(1)}(kb)}
 Y_{\ell m}\left(\frac{z-c}{r(z)}\right).                       \tag{3}
\]

The series is absolutely and uniformly convergent on $T_\tau$, locally
with all holomorphic derivatives. The square root is the principal one;
its argument has positive real part throughout this fixed tube.
The proof gives $C_b,\varepsilon_0,C$ using a fixed complete outgoing
inverse and explicit finite bounds, with no shape-dependent constants.

The role of complex rotations in the proof is to analytically continue
the same coordinate pullback $p(c+Rx)$ of the one prescribed plane.
For real rotations, the computed solution is exactly the same physical
$U_f$ in rotated coordinates. No response for an additional incidence
on the original body is supplied, assumed, measured, or substituted.

This is a known-side theorem for a deliberately strong, fixed analytic
neighborhood of the sphere. It contains no competitor, matching-data
hypothesis, free wall density, field normalization, spectral exclusion,
or finite-mode truncation. It does not assert the later common-zero
hypersurface stability, an accessible-inner-wall comparison, a full-fiber
neighborhood theorem, or general CB/SC uniqueness.

<!-- END EXACT FC S.md -->

<!-- BEGIN EXACT FC P.md -->
# Proof of the fixed analytic inner-extension candidate

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is one whole proof,
not a sequence of separately accepted lemmas. Its historical inputs are
the scoped C137 fixed outgoing inverse/full radial representation and
C139 P1. Exact source identities and original review scopes are recorded
in SOURCE_SCOPE.md. No part of a20 is used or reproduced.

## 1. Fixed domains, branch, and parameters

Use all definitions in S.md. Put

\[
 b=(a+L)/2,\quad \tau=\rho/16,\quad r_*=\rho/2,\quad
 M=L+\tau,\quad \Gamma=\sqrt2 M/r_*,
\]
\[
 T=\log(b\Gamma/r_*)+2,\qquad \sigma=e^{T+2}.                  \tag{1.1}
\]

These numbers precede every $f$. In particular $T>0$, and

\[
 q:=e^{-T}b\Gamma/r_*=e^{-2}<1.                              \tag{1.2}
\]

For $z\in T_\tau$, choose $x_0\in K_{\rho,L}$ with
$|z-x_0|<\tau$, and write $z-c=x+iy$ with $x,y$ real. Then

\[
 |x|\ge\rho-\tau,\qquad |y|<\tau,\qquad |z-c|<M,
\]
\[
 \operatorname{Re}((z-c)\cdot(z-c))
   =|x|^2-|y|^2>\rho^2-2\rho\tau>0.                         \tag{1.3}
\]

Consequently the principal square root (r(z)) is single-valued and
holomorphic, and

\[
 r_*<|r(z)|<M,\qquad
 \omega(z):=(z-c)/r(z)\in Q,\qquad |\omega(z)|<M/r_* .         \tag{1.4}
\]

C139 P1, with $t=kr(z)$ and $\mu=d\cdot\omega(z)$, therefore
defines the specified $\widetilde U_0$ on this entire tube, using the
same branch as on the real annulus. Its homogeneous Helmholtz equation
there follows from its real equation and holomorphic uniqueness.
The tube is connected: it is the union of open balls of radius $\tau$
with centers in the connected real annulus $K_{\rho,L}$.
No sphere zero-set assertion is used.

Choose once and for all a real $\chi\in C^\infty([a,b])$, equal to
one near $a$, zero near $b$, and with $0\le\chi\le1$. Define

\[
 D_\chi=\|\chi'\|_\infty+7\|\chi\|_\infty/a.                 \tag{1.5}
\]

The reference real annulus is
$\mathcal A=\{x\in\mathbb R^3:a<|x|<b\}$, and

\[
 V=\{v\in H^1(\mathcal A;\mathbb C):\operatorname{Tr}_{|x|=a}v=0\}
\]

has its ordinary full $H^1$ norm. Its anti-dual is denoted (V').

## 2. The fixed complete outgoing inverse being reused

Let $\Lambda_b:H^{1/2}(S_b)\to H^{-1/2}(S_b)$ be the complete
outgoing Helmholtz DtN on $S_b=\{|x|=b\}$. On degree $\ell$ its
eigenvalue is

\[
 \lambda_\ell=k\frac{(h_\ell^{(1)})'(kb)}{h_\ell^{(1)}(kb)}.
\]

The spectral sphere norms include surface area: if
$v(b\omega)=\sum v_{\ell m}Y_{\ell m}(\omega)$, their squared
norms are $b^2\sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|v_{\ell m}|^2$.
Fix

\[
 C_\Lambda=1+1/b+k,\qquad
 C_S=\|\operatorname{Tr}_b\|_{V\to H^{1/2}(S_b)}<\infty.
\]

Define the reference form, linear in $w$, conjugate-linear in $v$,

\[
 \langle B_0w,v\rangle=
 \int_{\mathcal A}(\nabla w\cdot\nabla\bar v-k^2w\bar v)
 -\langle\Lambda_b\operatorname{Tr}_b w,\operatorname{Tr}_b v\rangle.
                                                                  \tag{2.1}
\]

The precise C137 Lemma 2 input is that $B_0:V\to V'$ is invertible
for this fixed smooth annulus and every $k>0$, with

\[
 M_0=\|B_0^{-1}\|_{V'\to V}<\infty.                            \tag{2.2}
\]

Its proof uses the full outgoing DtN, a coercive shift, compact mass
form, and zero imaginary flux implying zero *entire* outer trace. It
requires no material or shell nonresonance. The original fixed-domain
argument applies to the sphere as inner body. C137 Lemma 6 also gives
the total-field load $(\partial_r-\Lambda_b)p$ and the physical
identification by gluing its full outgoing extension. We use these
already established fixed-domain inputs, not a new ordinary forward
continuity claim from a20.

The exact complete outgoing representation in this input is: if an
outgoing field has trace $v(b\omega)=\sum v_{\ell m}Y_{\ell m}$,
then, for $r>b$, it equals

\[
 \sum_{\ell,m}v_{\ell m}
 \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kb)}Y_{\ell m}(\omega).
                                                                  \tag{2.3}
\]

The whole-series trace, local $H^1$ convergence, smooth convergence
off $S_b$, and radiation of (2.3) are part of C137 Lemma 2. No
pointwise-in-degree asymptotic is substituted for that full statement.

## 3. Complex angular pullbacks with a uniform first-derivative bound

Let $R_z(t)$ be the usual rotation about the third coordinate axis,
with entries $\cos t,\sin t$, for complex $t$. It satisfies

\[
 R_z(t)^TR_z(t)=I,\quad \det R_z(t)=1,\quad
 \|R_z(t)\|_{\rm op}=e^{|\operatorname{Im}t|}.
\]

For $A\in SO(3;\mathbb R)$ and $|\operatorname{Im}t|<T+1$, put

\[
 R=A R_z(t),\qquad h_R(\theta)=f(R\theta),\quad\theta\in\mathbb S^2.
                                                                  \tag{3.1}
\]

Write $\epsilon=\|f\|_\sigma$. Each $R\theta\$ lies in
$Q_\sigma$. If $R_j(s)$ denotes rotation about the $j$-th real
coordinate axis, then for $|s|\le1/2$,

\[
 \|R R_j(s)\|_{\rm op}
 \le e^{T+1+|\operatorname{Im}s|}
 \le e^{T+3/2}<\sigma.
\]

Its image of a real unit vector remains in $Q$ and has imaginary part
of norm smaller than $\sigma$. Cauchy's estimate, on the circle
$|s|=1/2$, therefore gives

\[
 |h_R|\le\epsilon,\qquad |X_jh_R|\le2\epsilon,\quad j=1,2,3, \tag{3.2}
\]

where $X_j\$ is the real rotation vector field
$(e_j\times\theta)\cdot\nabla_{\mathbb S^2}$. The identity
$\sum_j(e_j\times\theta)\otimes(e_j\times\theta)=I-\theta\otimes\theta$
implies $|\nabla_{\mathbb S^2}h_R|\le\sum_j|X_jh_R|\le6\epsilon$.
These bounds hold uniformly in all $A,t$ in the stated set.

For each fixed $A$, $t\mapsto h_R$ is holomorphic with values in
$C^1(\mathbb S^2)$. Indeed the compositions and their first rotational
derivatives are holomorphic in $t$; the displayed extra margin in
$Q_\sigma$ gives uniform Cauchy estimates on every closed smaller
strip, so the difference quotients converge in that Banach norm.

For any of these complex functions define, on the *real* annulus,

\[
 \Phi_h(x)=x+\chi(r)h(\theta)\theta,\qquad r=|x|,\quad\theta=x/r.
                                                                  \tag{3.3}
\]

No complex spatial value of the smooth cutoff $\chi$ is needed. This
map is a coefficient prescription on a real domain when $h$ is
complex; a geometric image domain is not asserted. For a complex vector
$v=v_r\theta+v_T$, the complex-linear extension of the derivative gives

\[
 (D\Phi_h-I)v=\chi' h v_r\theta
  +\frac\chi r\big[(\nabla_{\mathbb S^2}h\cdot v_T)\theta+h v_T\big].
\]

Thus, with $D_h=D\Phi_h$,

\[
 \|D_h-I\|_{L^\infty({\mathcal A}),\rm op}
   \le D_\chi\epsilon=:\delta.                              \tag{3.4}
\]

## 4. Holomorphic complex-coefficient inversion and the original load

If $\delta<1/2$, set

\[
 J_h=\det D_h,\qquad A_h=J_hD_h^{-1}D_h^{-T}.
\]

The inverse transpose is essential: no Hermitian adjoint or complex
conjugate of the shape occurs. These coefficients agree with the real
change-of-variables formula and are its holomorphic continuation.
The matrix Neumann series and determinant expansion give

\[
 \|D_h^{-1}\|\le2,\quad
 \|D_h^{-1}-I\|\le2\delta,\quad
 |J_h-1|\le3\delta+3\delta^2+\delta^3\le5\delta,
\]
\[
 \|D_h^{-1}D_h^{-T}-I\|\le6\delta,\qquad
 \|A_h-I\|\le26\delta.                                    \tag{4.1}
\]

These are complex matrix inequalities. Their proofs do not use an
ordering or positivity of $J_h$. For example the last bound is
$5\delta\cdot4+6\delta$.

On the same $V$, define

\[
 \langle B_hw,v\rangle=
 \int_{\mathcal A}(A_h\nabla w\cdot\nabla\bar v-k^2J_hw\bar v)
 -\langle\Lambda_b\operatorname{Tr}_b w,\operatorname{Tr}_b v\rangle.
\]

The outer operator stays fixed because $\chi=0$ near $b$. With
$C_E=26+5k^2$, (4.1) gives

\[
 \|B_h-B_0\|_{V\to V'}\le C_E D_\chi\epsilon.                \tag{4.2}
\]

Choose once and for all

\[
 \varepsilon_0=\min\left\{
 \frac a4,\frac{b-a}{4},\frac1{4D_\chi},
 \frac1{4M_0C_E D_\chi}\right\}>0.                         \tag{4.3}
\]

For $\epsilon<\varepsilon_0$, (3.4) has $\delta<1/4$, and
$\|B_0^{-1}(B_h-B_0)\|<1/4$. The norm-convergent inverse series
therefore defines $B_h^{-1}$ on all of (V') and gives the safe bound

\[
 \|B_h^{-1}\|_{V'\to V}\le2M_0.                            \tag{4.4}
\]

For fixed $A$ it is holomorphic in $t$, since the coefficients,
the multiplication operators and their convergent inverse series are
holomorphic in the indicated Banach norms.

The load is not freely chosen. It is the fixed original plane evaluated
in the same rotating coordinate system:

\[
 P_R(x)=p(c+Rx)=e^{ikd\cdot c}e^{ikd\cdot Rx},\qquad
 \ell_R(v)=\langle(\partial_r-\Lambda_b)P_R,
                         \operatorname{Tr}_b v\rangle.      \tag{4.5}
\]

The equality $R^TR=I$ implies $(\Delta_x+k^2)P_R=0$.
Put $K_T=e^{T+1}$ and $E_T=e^{kbK_T}$. On $S_b$,

\[
 |P_R|\le E_T,\quad |\partial_rP_R|\le kK_TE_T,\quad
 |\nabla_{S_b}P_R|\le kK_TE_T.
\]

Since $H^{1/2}\$ is bounded by $H^1$ and $H^{-1/2}\$ by $L^2$
in the specified spectral norms,

\[
 \|\ell_R\|_{V'}\le L_T:=C_S\sqrt{4\pi b^2}\,E_T
       \left[kK_T+C_\Lambda\sqrt{1+k^2K_T^2}\right]<\infty. \tag{4.6}
\]

This may be large, but it depends only on the preselected data. There
is no unknown response norm and no renormalization of the plane.

Define two exact weak solutions on the fixed annulus,

\[
 w^f_{A,t}=B_{h_R}^{-1}\ell_R,\qquad
 w^0_{A,t}=B_0^{-1}\ell_R.                                  \tag{4.7}
\]

Their difference obeys the resolvent identity

\[
 w^f_{A,t}-w^0_{A,t}
    =B_{h_R}^{-1}(B_0-B_{h_R})B_0^{-1}\ell_R.
\]

Consequently

\[
 \|w^f_{A,t}-w^0_{A,t}\|_V
      \le2M_0^2 C_E D_\chi L_T\epsilon.                    \tag{4.8}
\]

Their trace difference, now measured on the unit sphere, is

\[
 G_A(t)(\theta)=
 (\operatorname{Tr}_b(w^f_{A,t}-w^0_{A,t}))(b\theta).
\]

It is a holomorphic $L^2(\mathbb S^2)$-valued function of $t$ in
the entire strip $|\operatorname{Im}t|<T+1$, with

\[
 \|G_A(t)\|_2\le C_b\epsilon,\qquad
 C_b=\frac{C_S}{b}\,2M_0^2 C_E D_\chi L_T.                 \tag{4.9}
\]

The factor (1/b) converts the surface-area $L^2(S_b)$ norm to the
unit-sphere norm. The same bound holds for every real $A\in SO(3)$.

## 5. Exact identification for real rotations; no new incidence data

If $t$ is real, $R=A R_z(t)$ is real, and $h_R=f(R\theta)$ is
real. The function $r\mapsto r+\chi(r)h_R(\theta)$ is strictly
increasing, since its derivative is at least $1-\delta>0$.
Its endpoint values are $a+h_R(\theta)$ and $b$. Therefore (3.3)
is a smooth diffeomorphism from the reference annulus to

\[
 \{r\theta:a+f(R\theta)<r<b\}.
\]

After $y=c+Rx$, this is exactly $G_f\cap B_b(c)$. On the inner
wall the pullback of the actual $U_f$ has zero trace. Near the outer
sphere the pullback is $U_f(c+Rx)$. Its outgoing part is the
pullback of the *same* $s_f$, and thus its total-field boundary load
is exactly (4.5). Real changes of coordinates give the weak form
$B_{h_R}$; uniqueness (4.4), or the C137 physical gluing argument,
now identifies

\[
 w^f_{A,t}(x)=U_f(c+R\Phi_{h_R}(x)),\qquad
 w^0_{A,t}(x)=U_0(c+Rx),\quad t\in\mathbb R.                \tag{5.1}
\]

In particular, if $g(\theta)=U_f(c+b\theta)-U_0(c+b\theta)$,

\[
 G_A(t)(\theta)=g(A R_z(t)\theta),\qquad t\in\mathbb R.     \tag{5.2}
\]

Equation (5.1) fixes the physical meaning before any complex
continuation is used. Although the coordinate expression of the plane
changes with $R$, it is always the explicit $p(c+Rx)$ from one
unchanged $p$. Both the body and the coordinates change together.
There is no assumed response at a second incident direction on the
original $D_f$, and no measured multi-incidence operator. For complex
$t$, (4.7) is solely the holomorphic continuation of this coordinate
problem, not a new physical experiment.

## 6. Every angular degree is exponentially controlled

Choose the usual complex spherical harmonics with

\[
 Y_{\ell m}(R_z(t)\theta)=e^{imt}Y_{\ell m}(\theta)
\]

for real $t$. Write

\[
 c_{\ell m}(A)=\int_{\mathbb S^2}g(A\theta)
                              \overline{Y_{\ell m}(\theta)}\,d\theta.
\]

For real $t$, (5.2) and rotation invariance of surface area show

\[
 \int G_A(t)\overline{Y_{\ell m}}=e^{imt}c_{\ell m}(A).
\]

The left side is holomorphic in $t$ by (4.9); the right side is
entire. The one-variable identity theorem extends this equality to the
strip. Evaluate at $t=iT$ and take $m=-\ell$. Cauchy--Schwarz and
(4.9) give, for every $A\in SO(3)$,

\[
 |c_{\ell,-\ell}(A)|\le C_b\epsilon e^{-\ell T}.            \tag{6.1}
\]

Here is the complete finite-dimensional averaging step, so no
holomorphic extension of $g$ on the complex sphere is assumed. Let
$\mathcal H_\ell$ be the degree-$\ell$ harmonic space, of complex
dimension $2\ell+1$, with its unitary real rotation action. Here is an
algebraic verification of irreducibility. Put $J_j=-iX_j$ and
$J_\pm=J_1\pm iJ_2$. Direct differentiation of the rotation vector fields
gives $[J_1,J_2]=iJ_3$ and its cyclic companions,
$[J_3,J_\pm]=\pm J_\pm$, and
$J_-J_+=J_1^2+J_2^2+J_3^2-J_3^2-J_3$. On this harmonic space,
$J_1^2+J_2^2+J_3^2=-\Delta_{\mathbb S^2}=\ell(\ell+1)I$.
The $J_3$ weights are $-\ell,\ldots,\ell$, each of multiplicity one.
For example, count the degree-$\ell$ monomials of weight $m$ in
$x+iy,x-iy,z$ and subtract the degree-$(\ell-2)$ count using the harmonic
decomposition of homogeneous polynomials: the difference is one for
$|m|\le\ell$ and zero otherwise. The operators $J_j$ are self-adjoint
on this finite-dimensional space, because the real rotation vector
fields are skew-adjoint in surface area. Hence a unit weight vector
$v_m$ satisfies
\[
 \|J_+v_m\|^2=(\ell-m)(\ell+m+1),\qquad
 \|J_-v_m\|^2=(\ell+m)(\ell-m+1).
\]
Thus each adjacent weight is reached with a nonzero factor whenever
that target weight exists.
An invariant subspace is invariant under the weight projections and
these derivatives. A nonzero weight vector in it therefore generates
all the weight vectors. This proves irreducibility, including the
one-dimensional case $\ell=0$.

Let $P_-$ be orthogonal projection onto the unit vector
$Y_{\ell,-\ell}$. Average its conjugates by rotations against
normalized Haar measure. The resulting positive operator commutes
with every rotation. Each of its eigenspaces is invariant, so
irreducibility makes it a scalar multiple of the identity. Its trace
is one, whence the scalar is $1/(2\ell+1)$. Applied to $g_\ell$,
this says exactly

\[
 \int_{SO(3)}|c_{\ell,-\ell}(A)|^2\,dA
       =\frac{\|g_\ell\|_2^2}{2\ell+1}.                    \tag{6.2}
\]

Integrating (6.1) and using (6.2) proves

\[
 \|g_\ell\|_2\le C_b\epsilon\sqrt{2\ell+1}\,e^{-\ell T}
                    \quad\hbox{for all }\ell\ge0.         \tag{6.3}
\]

This is the new all-mode estimate on the actual trace. The harmonic
analysis principle is classical (complex rotations and compact-group
orthogonality, as in Laurent/Gutzmer theory). The single-weight proof
above has been supplied because our only initial continuation is the
$L^2$-valued family $G_A(t)$, not a previously constructed function
on an invariant domain in the complex sphere.

## 7. Uniform inward radial and complex angular bounds

Write $h_\ell=h_\ell^{(1)}$. The exact finite formula, valid for
every integer $\ell\ge0$ and $w\ne0$, is

\[
 h_\ell(w)=(-i)^{\ell+1}\frac{e^{iw}}w
 \sum_{j=0}^{\ell}\frac{(\ell+j)!}{j!(\ell-j)!}
                         \left(\frac{i}{2w}\right)^j.     \tag{7.1}
\]

It is the formula used in C137 Lemma 2 and agrees with DLMF 10.49.6
and 10.49.1. Let $A_\ell=(2\ell-1)!!$, with $A_0=1$.
Compare its $j=\ell-q$ term to the absolute top term
$A_\ell|w|^{-\ell}$. The ratio is

\[
 \frac{|w|^q}{q!}
 \prod_{j=0}^{q-1}\frac{2(\ell-j)}{2\ell-j}
 \le\frac{|w|^q}{q!},\qquad 0\le q\le\ell.                \tag{7.2}
\]

The empty product is one. Thus, for complex $w\ne0$,

\[
 |h_\ell(w)|\le A_\ell|w|^{-\ell-1}e^{2|w|}.              \tag{7.3}
\]

For real $u>0$, the exact positive square identity is

\[
 |h_\ell(u)|^2=
 \sum_{j=0}^{\ell}
 \frac{(2j)!(\ell+j)!}{2^{2j}(j!)^2(\ell-j)!}\,u^{-2j-2}.
                                                                  \tag{7.4}
\]

C137 P(2.2) proves it directly from the radial equation: for
$S=|u h_\ell(u)|^2=\sum c_j u^{-2j}$, the constant term is one,
and its differentiated equation gives
$c_{j+1}=(2j+1)(\ell-j)(\ell+j+1)c_j/[2(j+1)]$, which gives exactly
the positive coefficients in (7.4). The last term of (7.4) is
$A_\ell^2u^{-2\ell-2}$. In particular there is no zero denominator,
and (7.3)--(7.4), with (1.4), give the all-degree bound

\[
 \left|\frac{h_\ell(kr(z))}{h_\ell(kb)}\right|
 \le e^{2kM}\left(\frac b{|r(z)|}\right)^{\ell+1}
 \le e^{2kM}(b/r_*)^{\ell+1}.                              \tag{7.5}
\]

No limiting estimate in degree, omitted low modes, or mode-dependent
constant occurs here.

Each $Y_{\ell m}$ is the restriction of its homogeneous harmonic
polynomial, which defines its holomorphic value on $Q$. On the real
sphere the kernel $\sum_mY_{\ell m}(\theta)\overline{Y_{\ell m}(\eta)}$
is rotation invariant and is a degree-$\ell$ zonal harmonic in its first
variable. Its zonal equation is the Legendre equation, so it is a
constant times $P_\ell(\theta\cdot\eta)$. Its diagonal is constant;
integrating the diagonal gives the rank $2\ell+1$, so that constant is
$(2\ell+1)/(4\pi)$. Polynomial holomorphic continuation in the two
independent arguments then gives

\[
 \sum_{m=-\ell}^{\ell}|Y_{\ell m}(\omega)|^2
 =\frac{2\ell+1}{4\pi}P_\ell(\omega\cdot\bar\omega)
 =\frac{2\ell+1}{4\pi}P_\ell(|\omega|^2),\quad\omega\in Q. \tag{7.6}
\]

For $\omega=u+iv\in Q$, $u\perp v$ and $|u|^2-|v|^2=1$,
so $|\omega|^2\ge1$. For a real $s\ge1$,

\[
 P_\ell(s)=\frac1\pi\int_0^\pi
         (s+\sqrt{s^2-1}\cos\phi)^\ell\,d\phi
 \le(s+\sqrt{s^2-1})^\ell\le(2s)^\ell.                    \tag{7.7}
\]

The integral formula follows, for example, by integrating its
geometric generating series and obtaining
$(1-2su+u^2)^{-1/2}$, the Legendre generating function, near $u=0$.
The integrand base is positive for $s\ge1$. Therefore (1.4),
(7.6), and (7.7) imply

\[
 \left(\sum_m|Y_{\ell m}(\omega(z))|^2\right)^{1/2}
 \le\sqrt{\frac{2\ell+1}{4\pi}}\,\Gamma^\ell.             \tag{7.8}
\]

## 8. Construction, fixed norm estimate, and Helmholtz equation

Define $E_f$ by the double sum in S(3), so $H_f=\widetilde U_0+E_f$.
For each degree, Cauchy--Schwarz in $m$, (6.3), (7.5), and (7.8)
bound the sum of the absolute values of its terms on all $T_\tau$ by

\[
 \frac{C_b\epsilon}{\sqrt{4\pi}}\,e^{2kM}\frac b{r_*}
 (2\ell+1)\left(e^{-T}\frac{b\Gamma}{r_*}\right)^\ell
 =\frac{C_b\epsilon}{\sqrt{4\pi}}\,e^{2kM}\frac b{r_*}
 (2\ell+1)q^\ell.                                          \tag{8.1}
\]

As $q=e^{-2}<1$, this proves absolute uniform convergence on the
whole prescribed tube. It also proves

\[
 \|E_f\|_{L^\infty(T_\tau)}\le C\epsilon,\qquad
 C=\frac{C_b e^{2kM}}{\sqrt{4\pi}}\frac b{r_*}
                     \frac{1+q}{(1-q)^2}<\infty.          \tag{8.2}
\]

Each term is single-valued and holomorphic there: the angular factor
is a polynomial evaluated at $\omega(z)$, (7.1) is an exponential
times a rational function away from zero, and (r(z)) has the fixed
branch from (1.3). Normal convergence proves holomorphy of the sum and
convergence of all holomorphic derivatives on compact subsets.
The polar Laplacian identity and the radial equation for $h_\ell$
give $(\Delta_z+k^2)[h_\ell(kr)Y_{\ell m}(\omega)]=0$.
The identity can either be computed in the complex polar charts or
continued from its real identity. Passing derivatives through the
locally normally convergent sum proves the same equation for $E_f$,
and hence for $H_f$.

This is the first point where a spatial continuation of the perturbed
physical field has been defined. Earlier sections solved only weak
problems on a real annulus with a complex parameter. They did not
assume the desired spatial domain or a norm of its continued field.

## 9. Agreement with the entire actual exterior portion

By (4.3), $a+f<b$ on the real sphere. The physical difference
$U_f-U_0=s_f-s_0$ is outgoing for $r>b$, with trace $g$ at $b$.
The full physical representation (2.3) identifies it with $E_f$
for $b<r<L$. There is a nonempty open such annulus because $b<L$.
C139 P1 identifies $\widetilde U_0$ with $U_0$ there, so

\[
 H_f=U_f\quad\hbox{on }\{x:b<|x-c|<L\}.                   \tag{9.1}
\]

The real part of $T_\tau$ is
$\{x:\rho-\tau<|x-c|<L+\tau\}$. By $\rho<a/2$ and
$\epsilon<a/4$, its intersection with $G_f$ is exactly

\[
 \{c+r\theta:\theta\in\mathbb S^2,\quad
                   a+f(\theta)<r<L+\tau\}.               \tag{9.2}
\]

It is connected: every point joins radially to a common sphere of
radius in $(b,L)$, and that sphere is connected. Both $H_f$ and
the actual $U_f$ solve the real homogeneous Helmholtz equation on
(9.2). Real analyticity/unique continuation propagates (9.1) to its
whole connected domain. This proves exactly the exterior agreement
in FC, including exterior points that might lie inside the reference
ball when $f<0$.

For completeness, $a+f>3a/4$ makes the radial graph a compact smooth
embedded one-sided surface diffeomorphic to a sphere. Its bounded
material is path connected, and its exterior is radially connected
to infinity. Thus every admitted $D_f$ is a legal CB body. The
definition of its material includes the center in the usual radial
description; the positive radius gives a whole ball about it.

Equations (8.2) and (9.2) finish FC+ with $\varpi(t)=Ct$. All
domains and constants were selected before $f$. The continuation
inside material solves a homogeneous equation and is not the zero
extension of the physical field.

## 10. Scope of the conclusion

Only one known-side technical question has been answered at author
level. There is no competitor $B$, no equality-of-data premise, no
unknown interior response norm, no extra incidence data, and no
normalization of the actual field. All angular degrees and the
complete outgoing weak inverse occur. The reference may have any
fixed $ka>0$; no uniformity in frequency, ρ tending to zero, or
σ tending to infinity is claimed. The analytic norm required in
this proof becomes stronger when the target inner radius is smaller.

The argument supplies neither stability of common complex zero
hypersurfaces after division by the known wall nor the independent
geometric comparison with arbitrary accessible inner walls. It does
not imply a general uniqueness neighborhood or remove the existing
C142 global complex-domain obstruction. The latter concerns a much
larger domain; the present construction is confined to one fixed
finite tube.

<!-- END EXACT FC P.md -->

# Part B. Full internal fixed-tube strict-inner consumer

The following conditional statement is proved here by its entire source
argument. Its continuation premise will be supplied by Part A, using
the same tube and constants in Part D. It is not invoked as an
unverified black box.

<!-- BEGIN EXACT CONSUMER STATEMENT.md -->
# Fixed complex tube implies conditional strict-inner exclusion

Worker stage11r2b. execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED, one complete conditional consumer.
No native fact submission is authorized or made. The historical reviews below
do not verify this new theorem.

Fix $k>0$, $d\in\mathbb S^2$, $a>0$, and $c\in\mathbb R^3$, with
the original incident plane $p(x)=e^{ikd\cdot x}$, coefficient exactly one.
A legal CB obstacle is a nonempty bounded open set with path-connected
material, complete compact connected embedded one-sided $C^\infty$
boundary, and connected own exterior $G_D=\mathbb R^3\setminus\overline D$.
Its actual total field is $U_D=p+s_D$, with
\[
 (\Delta+k^2)U_D=0\quad\hbox{on }G_D,\qquad
 U_D|_{\partial D}=0,
\]
and $s_D$ outgoing. The complete complex FF4 data are defined by
\[
 s_D(R\theta)=\frac{e^{ikR}}{4\pi R}F_D(\theta;d,k)+O(R^{-2}).
\]
No additional incidence or measurement is introduced.

The following two historical inputs are retained at their exact reviewed
scopes, with their original proof and actual review identities in
SOURCE_SCOPE.md. Neither is assigned an invented native fact identifier.

**Sphere input C139 P1/P2.** Set $A=ka$. Let $j_\ell,y_\ell$ be the
spherical Bessel functions, $h_\ell=j_\ell+i y_\ell$, and let $P_\ell$
be the Legendre polynomial normalized by $P_\ell(1)=1$. Retain the entire
series
\[
 W_A(t,\mu)=\sum_{\ell\geq0}(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell(A)}h_\ell(t)\right]P_\ell(\mu).
 \tag{1}
\]
P1 supplies its holomorphic realization on
$\mathbb C^*\times\mathbb C$, full derivative convergence on compact
punctured real sets, and the real-analytic homogeneous continuation
\[
 \widetilde U_0(x)=e^{ikd\cdot c}
 W_A\left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c,
 \tag{2}
\]
of the actual ball field. It solves Helmholtz away from $c$, equals the
actual $U_{B_a(c)}$ outside the ball, and has its complete outgoing
response. The accompanying full holomorphic realization and convergence
are those reconstructed in C139 PROOF §§1–2.1, not a truncated series.
Put
\[
 W_A^\sharp(t,\mu)=\overline{W_A(\overline t,\overline\mu)}.
\]
P2 says that every nonconstant holomorphic common-zero curve germ of
$W_A,W_A^\sharp$ starting at a positive real radial coordinate $b>0$
has $b=A$. The germ may be ramified or critical; every positive radius
and every complex angular coordinate is included. No wall assumption
occurs in P2.

**Absolute-capacity input C043 phase031(B).** Define
\[
 \operatorname{cap}_N(K)=\inf\left\{\int_{\mathbb R^3}|\nabla\eta|^2:
 \eta\in C_c^\infty(\mathbb R^3;\mathbb R),\quad
 \eta\geq1\text{ on a neighborhood of }K\right\}.
 \tag{3}
\]
For every $k,R>0$, there is $\epsilon_{043}(k,R)>0$ such that,
for every center and real unit direction, any bounded open one-sided
smooth reference with connected full exterior, closure in $B_R(c)$,
and absolute capacity below this threshold is uniquely determined among
all obstacles of that admissible class by its complete complex far field
for the same coefficient-one plane. The historical admissible class
allows multiple material components and the empty obstacle. Its unknown
competitor has no given size, curvature, capacity, or nesting restriction.
Only its subcase containing legal CB obstacles is used here.

Choose once a real $\chi\in C_c^\infty(\mathbb R^3)$ equal to one near
$\overline{B_1(0)}$, and write
$J_\chi=\int|\nabla\chi|^2>0$. Choose and fix
\[
 0<\rho<\min\left\{\frac a4,
                  \frac{\epsilon_{043}(k,a)}{2J_\chi}\right\}.
 \tag{4}
\]
This choice precedes every perturbed known body and every competitor.

Now fix any $L>a$, any finite $\sigma>0$, and any
$0<\tau_+<\rho/8$. The consumer works in particular with the sufficiently
large finite $\sigma$ and a sufficiently thin tube chosen by an
independent FC theorem, if such a theorem is eventually supplied. Set
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\},
\]
\[
 K_{\rho,L}=\{x\in\mathbb R^3:\rho\leq|x-c|\leq L\},\qquad
 T_\tau=\{z\in\mathbb C^3:
                 \operatorname{dist}_{\mathrm H}(z,K_{\rho,L})<\tau\}.
 \tag{5}
\]
The dot product is complex bilinear; distances and absolute vector norms
are Hermitian Euclidean norms. On $T_{\tau_+}$ use the unique branch
\[
 r(z)=\sqrt{(z-c)\cdot(z-c)}
\]
that is positive on the real annulus, and
$\omega(z)=(z-c)/r(z)$. Formula (2), with these holomorphic coordinates,
defines the fixed sphere continuation $H_0$ on this tube.

**Conditional strict-inner exclusion.** There exist constants
$\epsilon_*>0$, $\delta_*>0$, and $0<\tau_-<\tau_+$, all depending
only on the fixed data and chosen domains above, such that the following
holds. Let $f$ be holomorphic on a neighborhood of
$\overline{Q_\sigma}$, real on $\mathbb S^2$, and satisfy
\[
 \|f\|_\sigma:=\sup_{\overline{Q_\sigma}}|f|<\epsilon_*.
\]
Define the actual known body
\[
 D_f=\{c+r\omega:\omega\in\mathbb S^2, 0\leq r<a+f(\omega)\}.
 \tag{6}
\]
The thresholds guarantee that this is a smooth legal CB obstacle with
$\overline{D_f}\subset B_L(c)$.

Assume that an independently supplied **single-valued** function
$H_f\in\mathcal O(T_{\tau_+})$ satisfies
\[
 (\Delta_z+k^2)H_f=0,\qquad
 H_f=U_{D_f}\quad\text{on }T_{\tau_+}\cap G_{D_f}\cap\mathbb R^3,
 \qquad
 \|H_f-H_0\|_{L^\infty(T_{\tau_+})}<\delta_*.
 \tag{7}
\]
Existence and this bound are conditional inputs, containing no competitor,
matching hypothesis, unknown-wall norm, or unknown-wall geometry bound.
Then there is **no** legal CB obstacle $B$ such that
\[
 \overline B\Subset D_f,\qquad
 F_B(\theta;d,k)=F_{D_f}(\theta;d,k)\quad
                         \text{for every }\theta\in\mathbb S^2.
 \tag{8}
\]
Here $\overline B\Subset D_f$ means compact containment with positive
distance from the complete known wall.

The proof establishes, internally, the fixed-annulus assertion that the
common-zero set of the two known-wall quotients of $H_f,H_f^\sharp$ has
complex dimension at most one on the smaller full tube $T_{\tau_-}$,
where $H_f^\sharp(z)=\overline{H_f(\bar z)}$. An accessible actual inner
wall there would give a complex hypersurface and is excluded. The other
branch, $\overline B\subset\overline{B_\rho(c)}$, is excluded by the
actual C043 theorem with $B$ as its small reference and $D_f$ as its
arbitrary competitor.

All domains, side-boundary margins, and thresholds are fixed before
$f,H_f,B$. Local comparison patches may depend on $B$, but their size
does not occur in any threshold. There is no normal-derivative lower
bound on $B$, no removal of critical or multiple zeros, no spectrum
restriction, and no frequency-uniform neighborhood radius.

This is only the conditional consumer of (7). It proves neither FC nor
the reduction of arbitrary matching competitors to (8), and it does not
establish general N, X, CB, or SC uniqueness.

<!-- END EXACT CONSUMER STATEMENT.md -->

<!-- BEGIN EXACT CONSUMER PROOF.md -->
# Complete author proof of the fixed-tube strict-inner consumer

AUTHOR_UNVERIFIED. All steps below belong to the one theorem in
STATEMENT.md; none is represented as a separately accepted lemma.
The proof consumes the exact historical C139 P1/P2 and C043 phase031(B)
identified there. No new fact graph verdict is claimed.

## 1. Fix the center radius and the domains before any shape

Use C043 phase031(B) with the fixed containing-ball radius $R=a$, and
choose $\rho$ by (4) of the statement. This fixes the center branch
before $f$ and $B$; it does not assume either one's capacity is small.
The cutoff in (4) will be used only after deriving a containment for $B$.

Fix $L,\sigma,\tau_+$ as in the statement. Write $z=c+u+iv$, with
$u,v\in\mathbb R^3$. If $z\in T_{\tau_+}$, comparison with a point of
$K_{\rho,L}$ gives $ |u|>\rho-\tau_+$ and $ |v|<\tau_+$. Consequently
\[
 \operatorname{Re}((z-c)\cdot(z-c))
       =|u|^2-|v|^2>\rho^2-2\rho\tau_+>0.
 \tag{9}
\]
The principal square root is therefore a single-valued holomorphic
function (r(z)), never zero, positive on the real annulus, and obeying
$r(\bar z)=\overline{r(z)}$. The same conjugation relation holds for
$\omega(z)=(z-c)/r(z)$. P1 gives the asserted $H_0$ on this tube.
Its Helmholtz equation on the real annulus extends holomorphically;
the tube is connected, being the union of intersecting balls along the
connected real annulus. No continuation through $c$ is used.

We next specify a bounded polar product inside the supplied larger tube.
For $b>0$, let
\[
 \mathcal R_b=\{r\in\mathbb C:
                    \operatorname{dist}(r,[\rho,L])<b\}.
\]
It is a convex open stadium. Choose fixed $s,t>0$ so small that
\[
 4s<\rho/4,\quad 4t<\sigma,\quad
 4s\sqrt{1+32t^2}+L(4t+8t^2)<\tau_+/2.
 \tag{10}
\]
Such choices exist. Define
\[
 \Phi(r,\omega)=c+r\omega,\qquad
 \Omega_j=\Phi(\mathcal R_{js}\times Q_{jt}),\quad j=2,3,4.
 \tag{11}
\]
For $\omega=u+iv\in Q_{4t}$, the bilinear equation gives
$u\cdot v=0$, $|u|^2=1+|v|^2$, and
$|\omega|^2=1+2|v|^2$. Put $e=u/|u|\in\mathbb S^2$. Then
\[
 |\omega|\leq\sqrt{1+32t^2},\qquad
 |\omega-e|\leq4t+8t^2.
\]
For $r\in\mathcal R_{4s}$, choose $r_0\in[\rho,L]$ with
$|r-r_0|<4s$. The last inequality in (10) bounds
$|r\omega-r_0e|<\tau_+/2$. The corresponding non-strict estimates
hold on the closures. Thus
\[
 \overline{\Omega_4}\Subset T_{\tau_+}.
 \tag{12}
\]
These closures are compact: $r$ is bounded and the displayed formula
for $|\omega|^2$ bounds every $Q_{jt}$.

The map $\Phi$ is biholomorphic on each displayed product. Indeed
$\operatorname{Re}r>3\rho/4$, $|\operatorname{Im}r|<\rho/4$, so
the principal square root of $r^2$ is $r$. Its inverse is precisely
$z\mapsto(r(z),\omega(z))$. The differential is invertible: dotting
$\delta r\,\omega+r\,\delta\omega=0$ with $\omega$, using
$\omega\cdot\delta\omega=0$, first gives $\delta r=0$ and then
$\delta\omega=0$. In particular $\Omega_j$ are open neighborhoods
of the entire real compact annulus, with
$\overline{\Omega_2}\Subset\Omega_3$ and
$\overline{\Omega_3}\Subset\Omega_4$.

All these domains are invariant under conjugation. Each $Q_b$ is
connected: the path
\[
 \lambda\longmapsto
 \sqrt{1+\lambda^2|v|^2}\,e+i\lambda v,\quad 0\leq\lambda\leq1,
\]
joins $u+iv$ to $e\in\mathbb S^2$ inside $Q_b$, and the real sphere
is connected. No full unbounded complex quadric domain is asserted for
the perturbed field: (11) is a fixed **bounded** product inside (12).

## 2. The exact sphere quotient has no common hypersurface

By P1 and the complete zero trace at $t=A$, both $W_A(A,\mu)$ and
$W_A^\sharp(A,\mu)$ vanish for all complex $\mu$. One may first
use the full series on the real interval and then the one-variable
identity theorem. Therefore
\[
 R_A(t,\mu)=\frac{W_A(t,\mu)}{t-A},\qquad
 R_A^\sharp(t,\mu)=\frac{W_A^\sharp(t,\mu)}{t-A}
 \tag{13}
\]
extend holomorphically across $t=A$ on $\mathbb C^*\times\mathbb C$.

We must check the multiplicity along this divisor. The full radial
Wronskian supplied with P1 is
$j_\ell y_\ell'-j_\ell'y_\ell=A^{-2}$; it also gives
$h_\ell(A)\ne0$. Direct differentiation, for every degree, gives
\[
 \left.\frac d{dt}
 \left(j_\ell(t)-\frac{j_\ell(A)}{h_\ell(A)}h_\ell(t)\right)
 \right|_{t=A}=-\frac{i}{A^2h_\ell(A)}.
 \tag{14}
\]
Full derivative convergence from P1 permits integration of the complete
Legendre expansion over $\mu\in[-1,1]$. Orthogonality gives
\[
 \frac12\int_{-1}^1 R_A(A,\mu)\,d\mu
   =\frac12\int_{-1}^1\partial_tW_A(A,\mu)\,d\mu
   =-\frac{i}{A^2h_0(A)}\ne0.
 \tag{15}
\]
Thus $R_A(A,\cdot)$ is not identically zero. The same assertion follows
for its sharp. This is generic multiplicity one along the wall divisor,
not a pointwise nonzero-gradient statement.

For every $b>0$ and $\eta\in\mathbb C$, the common-zero germ of the
two functions in (13) at $(b,\eta)$ is empty or zero dimensional.
Here is the full use of P2. A nonisolated common zero in two complex
variables supplies a nonconstant holomorphic common-zero curve germ,
allowing a finite power reparametrization. The local construction is
the one explicitly recorded in the reviewed C139 PROOF §2.2: prepare a
nonzero defining function as a finite monic polynomial in one variable,
separate its finitely many local branches after a power substitution,
and restrict the other defining function to each disk. On each disk
that restriction either vanishes identically or has an isolated zero.
Finitely many isolated restrictions cannot account for a nonisolated
common zero. A defining function here is not identically zero, by (15)
and holomorphic identity. This argument retains singular and multiple
branches.

Such a curve is also a common-zero curve of $W_A,W_A^\sharp$.
If $b\ne A$, P2 excludes it. If $b=A$ and its $t$-coordinate is
nonconstant, the open mapping theorem applied to that holomorphic
coordinate shows that its image contains a positive real
$b'\ne A$ close to $A$. At a preimage of $b'$, the same curve,
restricted and recentered, is a nonconstant common-zero germ prohibited
by P2. A nonconstant analytic map cannot be constant on a neighborhood
of this new point. If instead $t\equiv A$, its angular coordinate
is nonconstant. Then $R_A(A,\mu)$ vanishes on an open angular set,
contradicting (15) by identity. This proves the assertion at every
positive $b$, including $b=A$.

Let $g_0(z)=r(z)-a$. The quotients
\[
 P_0=H_0/g_0=e^{ikd\cdot c}k R_A(kr,\omega\cdot d),
 \qquad
 Q_0=H_0^\sharp/g_0=e^{-ikd\cdot c}k R_A^\sharp(kr,\omega\cdot d)
 \tag{16}
\]
are holomorphic on $\Omega_4$, with removable values at the known wall.
At a real point $x\in K_{\rho,L}$, put
$(b,\eta)=(k|x-c|,(x-c)\cdot d/|x-c|)$.
If the meridional pair is nonzero there, its pullback has empty zero germ.
Otherwise its zero is isolated in a complex two-variable neighborhood
by the preceding paragraph. Shrink a spatial neighborhood so its
coordinate image remains there. The common-zero set in that spatial
neighborhood is then contained in the single fiber $(kr,\omega\cdot d)
=(b,\eta)$.

To check the dimension of that fiber, translate by $c$ and make a real
orthogonal change taking $d$ to the third coordinate vector. With
the new spatial coordinates denoted $z_1,z_2,z_3$, it is given by
\[
 z_3=b\eta/k,\qquad
 z_1^2+z_2^2=(b/k)^2(1-\eta^2).
 \tag{17}
\]
This is a plane conic of complex dimension one, not a surface: its
second polynomial is nonconstant in its two remaining coordinates.
When $\eta=1$ or $-1$, it is the union of the lines
$z_1+i z_2=0$ and $z_1-i z_2=0$ in that plane. Both branches at the
axis are retained. Since $b\ne0$, no exceptional center fiber occurs.
It follows that
\[
 \dim_{\mathbb C}(\{P_0=Q_0=0\},x)\leq1
              \quad(x\in K_{\rho,L}).
 \tag{18}
\]
This is a three-variable absence of common hypersurfaces. It does not
assert absence of common complex curves.

## 3. Fixed side-boundary margins preserve (18)

We give the needed stability argument, rather than invoking a
parameter-family theorem with unverified parameter hypotheses.
Its primary source is Demailly, *Complex Analytic and Differential
Geometry*, version 2012-06-21, Chapter II, the proof of Proposition 8.2
and Lemma 8.1(a), pp.116–117, using Theorem 5.9 on p.104.
In that source an analytic set is locally a common holomorphic zero set,
a finite holomorphic map means a proper map with finite fibers, and
dimension is complex analytic dimension, including at singular points.
The source results used are: a compact analytic subset of a complex
space whose holomorphic functions separate points is finite; and a
finite holomorphic map $X\to Y$ has $\dim X\leq\dim Y$.
The proof of Proposition 8.2 constructs the side boundary below by
linear slicing. We apply that proof to a perturbed pair of functions,
not merely its statement about the fibers of one fixed map.

At a point $x\in K_{\rho,L}$ where the pair $P_0,Q_0$ is nonzero,
choose a sufficiently small ball with compact closure in $\Omega_2$
on which its joint modulus has positive minimum. A perturbation smaller
than half that minimum has no common zero there.

At a common zero $x$, use (18). There are finitely many irreducible
germ components. Choose a complex linear form $w$, centered at $x$,
which is not identically zero on any one-dimensional component.
The slicing argument in Demailly II-8.2 then gives an isolated
intersection with $w=0$; if the germ is zero dimensional this holds
for any suitable coordinate. Complete $w$ to coordinates
$(w,\zeta)\in\mathbb C\times\mathbb C^2$. Choose a fiber ball
$B_\beta\subset\mathbb C^2$ so small that the baseline zero set on
$\{0\}\times\overline{B_\beta}$ consists only of the central point,
and that a neighborhood of this closed fiber is in $\Omega_2$.
Continuity on its compact boundary permits a disk $\Delta_\alpha$
with
\[
 \overline{\Delta_\alpha}\times\overline{B_\beta}\Subset\Omega_2,
 \qquad
 m_x:=\min_{\overline{\Delta_\alpha}\times\partial B_\beta}
                  (|P_0|^2+|Q_0|^2)^{1/2}>0.
 \tag{19}
\]
The coordinate transformations in (19) are understood; all are fixed
baseline choices. The slice may be singular and $d(P_0,Q_0)$ may have
any rank.

Suppose $P,Q$ are holomorphic on $\Omega_2$ and
$\sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<m_x/2$.
Their joint zero set $Z$ misses the fixed side boundary in (19).
The projection
\[
 Z\cap(\Delta_\alpha\times B_\beta)\longrightarrow\Delta_\alpha
 \tag{20}
\]
is proper. For a compact subset $C\Subset\Delta_\alpha$, its inverse
image is closed in $C\times\overline{B_\beta}$, compact there, and
disjoint from the fiber boundary, which proves properness in the open
product. Each fiber is a compact analytic subset of $B_\beta$.
Coordinate functions separate its points, so Demailly II-5.9 makes
the fiber finite. Lemma II-8.1(a) gives complex dimension at most one
for the whole zero set in this product. Equivalently, at a regular
point of any component of dimension at least two, maximal rank of
the projection is at most one, and the constant-rank theorem would
give a positive-dimensional fiber, contradicting finiteness. This
explains why critical and multiple zeros do not invalidate the step.

Choose smaller open chart neighborhoods of the respective center
points with closures in the products or balls just used. Finitely many
cover the compact $K_{\rho,L}$. Their union is an open set $V$ with
$K_{\rho,L}\subset V\Subset\Omega_2$. Taking the minimum of the
finitely many positive boundary tolerances produces a fixed
$\eta_*>0$ such that
\[
 \sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<\eta_*
 \quad\Longrightarrow\quad
 \dim_{\mathbb C}(\{P=Q=0\},z)\leq1\quad(z\in V).
 \tag{21}
\]
There is a fixed $\tau_->0$, smaller than $\tau_+$, with
$\overline{T_{\tau_-}}\subset V$, by compactness and positive
distance of $K_{\rho,L}$ from the closed complement of $V$.
This preserves the entire real annulus, not a shape-dependent collar.

## 4. Exact known-wall division and the uniform quotient estimate

Write $\epsilon=\|f\|_\sigma$ and
$\delta=\|H_f-H_0\|_{L^\infty(T_{\tau_+})}$, and initially require
\[
 \epsilon<\min\{s/2,a/4,(L-a)/4\}.
 \tag{22}
\]
Since $f$ is real analytic on the real sphere and $a+f>3a/4$,
its positive radial graph is embedded and smooth: its derivative on
a tangent vector $v$ is $(a+f)v+(df(v))\omega$, whose tangential
component vanishes only for $v=0$. The resulting body is open and
star shaped, with connected material and boundary. Its exterior is
connected by radial paths to a sufficiently large sphere. Its maximum
radius is at most $a+\epsilon<L$. Thus it is legal CB.

Reality of $f$ extends to $f(\bar\omega)=\overline{f(\omega)}$
on $Q_\sigma$. To justify this identity, the difference of these two
holomorphic functions vanishes on the real sphere. Around any real
point, a real orthogonal chart is
$(y_1,y_2)\mapsto(y_1,y_2,\sqrt{1-y_1^2-y_2^2})$, with its specified
local square-root branch. A holomorphic function vanishing for real
$(y_1,y_2)$ in a rectangle vanishes in a complex polydisk, by applying
the one-variable identity theorem successively. It vanishes throughout
the connected $Q_\sigma$. This also proves every maximally real
identity step used below, without an additional uniqueness assumption.

On the fixed polar product for $\Omega_4$, put
\[
 h_f(r,\omega)=H_f(c+r\omega),\qquad
 h_0(r,\omega)=H_0(c+r\omega).
\]
The function $\omega\mapsto h_f(a+f(\omega),\omega)$ is holomorphic
on $Q_{4t}$: by (22) its radial argument lies in
$\mathcal R_s$, and (12) supplies the required domain for $H_f$.
For real $\omega$, approach the actual known wall from
$r>a+f(\omega)$. The assumed agreement (7), the actual zero
Dirichlet trace, and continuity of $H_f$ give
\[
 h_f(a+f(\omega),\omega)=0\quad(\omega\in\mathbb S^2).
\]
The chart identity just proved and connectedness of $Q_{4t}$ give
this equality on the whole $Q_{4t}$. The identical argument gives
it for $H_f^\sharp$, since on real points this is the conjugate
of the same actual zero field, not an independent illumination.

Define on $\Omega_4$
\[
 g_f(z)=r(z)-a-f(\omega(z)).
 \tag{23}
\]
It is real under sharp, and in the product coordinates its radial
derivative is one. Thus its zero set is a smooth complex wall. On
$\mathcal R_{2s}\times Q_{2t}$, the following **exact** division
formula holds:
\[
 \begin{split}
 P_f(\Phi(r,\omega))
 &=\int_0^1\partial_r h_f\bigl(a+f(\omega)
              +u(r-a-f(\omega)),\omega\bigr)\,du,\\
 H_f&=g_fP_f.
 \end{split}
 \tag{24}
\]
Convexity of the radial stadium keeps every integration segment in
$\mathcal R_{2s}$. Differentiating under this finite integral on
compact subdomains shows it defines a holomorphic quotient, including
where $g_f=0$. The same formula defines a holomorphic $Q_f$ with
$H_f^\sharp=g_fQ_f$; its sphere version is (16).
This is the elementary Hadamard division method, also recorded in
Denkowski, *A c-holomorphic effective Nullstellensatz with parameter*,
arXiv:1406.5310v1, Lemma 2.1, p.5. We have written the proof and bounds
for the present fixed domains, and do not apply that paper's
parameter-space theorem. In local angular charts (24) is exactly
division by the moving graph $r-a-f(y)$. Transition functions of
other wall defining factors are holomorphic units; neither these nor
zeros of the physical normal derivative affect the common-zero claim.

Here is a quantitative estimate before any unknown $B$ is chosen.
The supremum of $|h_f-h_0|$ on the product for $\Omega_4$ is at
most $\delta$, by (12). At every radial point of
$\mathcal R_{2s}$, a disk of radius $s$ remains inside
$\mathcal R_{3s}$. Cauchy's derivative estimate therefore gives
\[
 |\partial_r(h_f-h_0)|\leq\delta/s
                  \quad\hbox{on }\mathcal R_{2s}\times Q_{2t}.
\]
Let
\[
 M_2=\sup_{\overline{\mathcal R_{3s}}\times\overline{Q_{2t}}}
                       |\partial_r^2h_0|<\infty.
\]
Finiteness follows from compact containment in the holomorphic product
for $\Omega_4$. Subtract (24) from its sphere version. The first
derivative error is at most $\delta/s$. The two baseline integration
points differ by $(1-u)f(\omega)$; their connecting segment lies in
the same convex stadium. Integrating the second derivative estimate
over $u\in[0,1]$ gives
\[
 \sup_{\Omega_2}|P_f-P_0|
       \leq\delta/s+(M_2/2)\epsilon.
 \tag{25}
\]
All domains are conjugation symmetric, so the identical bound holds
for $Q_f-Q_0$. No lower bound for $|g_f|$ or for a physical normal
derivative was used, even on the known wall.

For example, now choose the fixed thresholds
\[
 \epsilon_*=
 \min\left\{s/2,a/4,(L-a)/4,
                     \frac{\eta_*}{4(M_2+1)}\right\},
 \qquad \delta_*=\eta_*s/8.
 \tag{26}
\]
If the strict bounds in the statement hold, the sum of the two bounds
in (25) is less than $\eta_*$. Apply (21) to obtain
\[
 \dim_{\mathbb C}(\{P_f=Q_f=0\},z)\leq1
                      \quad(z\in T_{\tau_-}).
 \tag{27}
\]
This proves the entire fixed-domain stability and division portion.

## 5. Actual field equality and the accessible farthest wall patch

Suppose, toward contradiction, that a legal $B$ satisfies (8).
Set $R_B=\max_{x\in\overline B}|x-c|$, which exists by compactness
and is positive because $B$ is nonempty and open. Since
$\overline B\Subset D_f$, we have $R_B<a+\epsilon<L$.
Strict containment gives $G_{D_f}\subset G_B$, so their unbounded
common exterior is exactly the connected $G_{D_f}$.

Equal complete FF4 data give equality of the actual fields on
$G_{D_f}$. More explicitly, outside a common enclosing ball the
outgoing difference has zero far field. In the complete spherical
harmonic expansion each outgoing radial coefficient is a nonzero
fixed multiple of its far-field coefficient, hence all vanish.
The difference is zero there, and interior real analyticity of
Helmholtz solutions continues this equality through connected
$G_{D_f}$. This is the Rellich/unique-continuation mechanism recorded
in the exact C043 foundation F and C139 PROOF §3; no equality in an
unexamined bounded common-fluid component is being asserted.

The supplied $H_f$ also glues to actual $U_{D_f}$ on
\[
 \mathcal E=G_{D_f}\cup(T_{\tau_+}\cap\mathbb R^3):
\]
on the intersection the two functions agree by (7). Thus this union
carries one real-analytic homogeneous Helmholtz continuation, equal
to the actual outgoing total field outside the tube. This gluing
does not declare the physical zero extension across material to be
homogeneous. We use the glued continuation only on actual $B$-fluid
patches reached next.

Assume first $R_B>\rho$. Choose $x_*\in\overline B$ attaining
the maximum. It lies on the complete boundary: if it were in the open
material, a sufficiently short outward radial displacement would still
belong to $B$ and increase the radius. The connected spherical shell
\[
 S_B=\{x:R_B<|x-c|<L\}
 \tag{28}
\]
is contained in $G_B\cap T_{\tau_+}\cap\mathbb R^3$. Both $U_B$
and $H_f$ solve Helmholtz there. The subannulus
$\max\{R_B,a+\epsilon\}<|x-c|<L$ is nonempty and belongs to
$G_{D_f}$, where their equality is already established. Unique
continuation in (28) yields $U_B=H_f$ throughout (28).

Choose a sufficiently small original smooth boundary coordinate box
$C$ about $x_*$ whose closure lies in
\[
 D_f\cap\{\rho<|x-c|<L\}\cap V\cap\mathbb R^3.
\]
In this box the actual one-sided boundary is a smooth graph separating
material from its connected fluid side $C_+$. We can shrink such
a graph box while preserving these properties. The short ray
$x_*+u(x_*-c)/R_B$, $u>0$, lies outside the closed ball of radius
$R_B$ and hence outside $\overline B$. Its initial segment lies
in $C_+\cap S_B$, which contains an open subset of the fluid box.
Unique continuation on the connected $C_+$ gives
\[
 H_f=U_B\quad\hbox{on }C_+.
 \tag{29}
\]
The full one-sided smooth trace of $U_B$ is zero. Taking its value
and first derivative limits in (29) gives, on the relatively open
wall patch $M=\partial B\cap C$,
\[
 H_f=0,\qquad \nabla H_f=q_B\nu_B,\qquad
             q_B=\partial_{\nu_B}U_B.
 \tag{30}
\]
Here $\nu_B$ points out of the material. The tangential derivatives
vanish because the actual Dirichlet trace is identically zero.
All regularity in this paragraph concerns the single original smooth
obstacle $B$; no uniform chart, reach, or norm is inferred. In
particular no connectivity of $G_B\setminus\overline{B_\rho(c)}$
has been assumed.

## 6. A genuine Cauchy point supplies a common complex hypersurface

The actual $q_B$ cannot vanish identically on $M$. If it did,
extend $U_B$ by zero to the material side in a smaller box. The zero
Dirichlet trace makes this an $H^1$ function. Green's formula
against a compactly supported smooth test shows that its distributional
$(\Delta+k^2)$ is zero: both possible interface terms are the zero
Dirichlet and zero normal traces. If the extension is denoted $w$,
then $e^{kv}w(x)$, with one extra real variable $v$, is distributionally
harmonic. The local Weyl lemma and harmonic analyticity make $w$
real analytic. Since $w$ is zero on a nonempty open material side,
it vanishes in a whole smaller neighborhood. Continuation in connected
$G_B$ would force $U_B\equiv0$. This contradicts
$U_B=e^{ikd\cdot x}+O(|x|^{-1})$ at infinity. This is the complete
local Cauchy argument, as in reviewed C139 PROOF §4, with the actual
one-sided field retained.

Thus choose $y\in M$ with $q_B(y)\ne0$. A fixed unit complex
number $\alpha$ can be chosen so that
$\operatorname{Re}(\alpha q_B(y))\ne0$. Define the real-analytic
function $h(x)=\operatorname{Re}(\alpha H_f(x))$. By (30),
\[
 \nabla h(y)=\operatorname{Re}(\alpha q_B(y))\nu_B(y)\ne0.
\]
The real analytic implicit function theorem represents $\{h=0\}$
near $y$ as an analytic graph over its tangent plane. The actual
smooth wall lies in this graph and has the same tangent plane there.
Projection of the smooth wall onto that plane is a local diffeomorphism,
so the wall is also a graph on an open real set. Uniqueness in the
implicit-function representation makes these two graphs coincide
after shrinking. We have obtained a genuine real-analytic patch of
the original $B$-wall, rather than assuming its analyticity.

Its complexification can be exhibited directly. The holomorphic
function
\[
 A_h(z)=\frac{\alpha H_f(z)+\overline\alpha H_f^\sharp(z)}2
\]
has nonzero differential at $y$, and is real under sharp. A real
orthogonal coordinate change followed by the holomorphic implicit
function theorem gives a smooth complex hypersurface
$\mathcal H=\{A_h=0\}$ near $y$, written as a holomorphic graph
of one coordinate over the other two. Its defining graph is real on
the real two-dimensional open base, by uniqueness and conjugation.
That real graph is exactly the actual wall patch just obtained.
Both $H_f$ and $H_f^\sharp$ vanish on that real patch by (30).
Restricting them to the graph and applying the successive
one-variable identity theorem in the two base coordinates makes
both vanish identically on $\mathcal H$ near $y$.

Finally the known-wall factor is nonzero at $y$. Indeed $y\in D_f$,
$r(y)>\rho>0$, and the defining radial inequality says exactly
\[
 g_f(y)=|y-c|-a-f((y-c)/|y-c|)<0.
\]
It stays nonzero in a complex neighborhood of $y$. Dividing the
last two vanishing identities there by $g_f$ puts the complex
hypersurface $\mathcal H$ inside $\{P_f=Q_f=0\}$.
But $y\in K_{\rho,L}\subset T_{\tau_-}$, so (27) forbids a
two-dimensional complex zero germ at $y$. This contradiction
excludes the entire branch $R_B>\rho$.

The selected regular point and all boxes in §§5–6 can become arbitrarily
small as $B$ varies. They are used only to exhibit one prohibited
germ at a point of the already fixed tube. None contributes to
$\rho,s,t,\tau_-,\eta_*,\epsilon_*,\delta_*$.

## 7. The actual small-center branch

Only $R_B\leq\rho$ remains. This implies
$\overline B\subset\overline{B_\rho(c)}\subset B_a(c)$.
The scaled real cutoff
$\chi_\rho(x)=\chi((x-c)/\rho)$ equals one on a neighborhood of
$\overline{B_\rho(c)}$, and a change of variables gives
\[
 \int_{\mathbb R^3}|\nabla\chi_\rho|^2
       =\rho J_\chi<\epsilon_{043}(k,a).
\]
By the definition (3), or by capacity monotonicity followed by this
test,
\[
 \operatorname{cap}_N(\overline B)<\epsilon_{043}(k,a).
 \tag{31}
\]
Apply the exact historical C043 phase031(B) with **reference $B$**,
fixed containing radius $a$, center $c$, original $k,d,p$, and
arbitrary competitor $D_f$. Both are legal CB and hence in the
historical admissible class. Equality in (8) is precisely its
complete complex same-plane far-field premise; FF4 is a common
nonzero normalization and leaves equality unchanged. C043 gives
$B=D_f$, contradicting strict compact containment. No estimate
for the unknown inner response, and no new small-body theorem, is
inserted here.

Both possibilities for $R_B$ have been excluded. This completes
the stated conditional strict-inner consumer. All constants were
chosen in §§1–4 before $f,H_f,B$. The source of the continuation
and norm in (7) remains the separate FC problem; its existence has
not been proved, inspected, or inferred in this argument.

<!-- END EXACT CONSUMER PROOF.md -->

# Part C. A global ambient diffeomorphism from the prescribed analytic norm

We supply the connection needed by accepted f0504 part 2; the FC map on
a truncated annulus is not itself that global ambient map.

Fix a real \(\psi\in C_c^\infty((a/2,3a/2))\), \(0\le\psi\le1\),
equal to one on a neighborhood of \(a\). Extend it by zero to
\([0,\infty)\), and set
\[
 C_{\rm amb}=1+\|\psi'\|_\infty+14/a,\qquad
 R_{\rm amb}=|c|+2a,\quad S_{\rm amb}=|c|+3a,\quad
 L_{\rm amb}=|c|+4a.                                      \tag{C1}
\]
These are fixed independently of any shape or competitor. In particular
\(0<R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\) and
\(\overline{B_a(c)}\subset B_{R_{\rm amb}}(0)\).
They are origin-centered radii; they need not equal \(L_{\rm ann}\).

The FC choice of \(\sigma\) below satisfies \(\sigma>e^{1/2}\).
For \(\omega\in\mathbb S^2\), let \(R_j(z)\) be the complex rotation
about the \(j\)-th real coordinate axis. For \(|z|\le1/2\),
\(\|R_j(z)\|_{\rm op}\le e^{1/2}<\sigma\), so
\(R_j(z)\omega\in Q_\sigma\).
Cauchy's integral estimate applied to
\(z\mapsto f(R_j(z)\omega)\), with \(e=\|f\|_\sigma\), gives
\[
 |X_j f(\omega)|\le2e,\qquad
 |\nabla_{\mathbb S^2}f(\omega)|\le6e.                      \tag{C2}
\]
For the second inequality use
\(\sum_j(e_j\times\omega)\otimes(e_j\times\omega)=I-\omega\otimes\omega\).
This is an estimate inside the preassigned input domain, not an
unpaid change of analytic width.

Define for \(r=|x-c|>0\), \(\omega=(x-c)/r\),
\[
 \Psi_f(x)=c+\bigl(r+\psi(r)f(\omega)\bigr)\omega,\qquad
 \Psi_f(c)=c.                                             \tag{C3}
\]
It equals the identity in a whole ball about \(c\), so the angular
expression extends smoothly there. Holomorphy of \(f\) near the real
sphere gives its \(C^\infty\) real restriction. Thus (C3) is a smooth
map on all of \(\mathbb R^3\), also across both ends of the cutoff.
It equals the identity for \(|x-c|\ge3a/2\), hence in particular
outside the single origin-centered ball \(B_{S_{\rm amb}}(0)\).

Suppose
\[
 e< a/4,\qquad
 e<\bigl(2(\|\psi'\|_\infty+1)\bigr)^{-1}.                  \tag{C4}
\]
For each fixed \(\omega\) the radial map
\(\phi_\omega(r)=r+\psi(r)f(\omega)\) has
\(\phi_\omega'(r)=1+\psi'(r)f(\omega)>1/2\).
It equals \(r\) near zero and for \(r\ge3a/2\).
It is therefore a bijection of \([0,\infty)\) onto itself, taking
positive radii to positive radii. Two noncentral points with the same
image must have the same direction and then the same radius.
The center has no other preimage. This proves global injectivity and
surjectivity without appealing only to a local Jacobian estimate.

In polar coordinates the map is
\((r,\omega)\mapsto(\phi_\omega(r),\omega)\).
Its derivative is invertible because \(\partial_r\phi_\omega>0\).
Equivalently the Cartesian determinant is
\((\phi_\omega(r)/r)^2\partial_r\phi_\omega(r)>0\).
The smooth inverse theorem gives a smooth inverse off \(c\);
near \(c\) the inverse is the identity. The displacement is bounded
by \(e\), so \(|\Psi_f(x)|\ge|x|-e\); preimages of compact sets are
closed and bounded. This also verifies properness explicitly.
Consequently \(\Psi_f\) is a global smooth ambient diffeomorphism.

Since \(\psi(a)=1\) and each radial map is strictly increasing,
it carries \(0\le r<a\) exactly onto \(0\le r<a+f(\omega)\).
Thus
\[
                  \Psi_f(B_a(c))=D_f.                    \tag{C5}
\]
This proves legality, including path-connected material, the complete
one-sided smooth connected wall, and connected complete exterior.
Moreover \(a+f<5a/4\), so
\(\overline{D_f}\subset B_{|c|+5a/4}(0)\subset B_{R_{\rm amb}}(0)\).

For a unit vector \(v=v_r\omega+v_T\) at \(x\ne c\), differentiation gives
\[
 (D\Psi_f-I)v
 =\psi'(r)f(\omega)v_r\omega+
  \frac{\psi(r)}r\bigl[(\nabla_{\mathbb S^2}f\cdot v_T)\omega
                                      +f(\omega)v_T\bigr].
\]
Where the second term is nonzero \(r>a/2\). Thus (C2) gives
\[
 \sup|\Psi_f-I|\le e,\qquad
 \sup\|D\Psi_f-I\|_{\rm op}
       \le(\|\psi'\|_\infty+14/a)e,\qquad
 t(\Psi_f)\le C_{\rm amb}e.                               \tag{C6}
\]
This is the required \(C_\sigma\|f\|_\sigma\) estimate; the chosen
\(C_\sigma=C_{\rm amb}\) is even independent of further increases of
\(\sigma\) once the displayed margin holds. No uniform higher derivative
bound is used by the native reduction.

# Part D. Compatible branches, full domains, and the order of constants

All choices in this part precede \(f\) and \(B\).

1. Use the historical C043 phase031(B) threshold
\(\epsilon_{043}(k,a)>0\). Fix a real
\(\chi_{\rm cap}\in C_c^\infty(\mathbb R^3)\) equal to one near
\(\overline{B_1(0)}\), and set
\(J_{\rm cap}=\int|\nabla\chi_{\rm cap}|^2>0\). For definiteness take
\[
 \rho=\frac12\min\{a/4,\epsilon_{043}(k,a)/(2J_{\rm cap})\}>0.
                                                               \tag{D1}
\]
This satisfies every strict central-radius requirement in Part B.
The \(\chi_{\rm cap}\) here is its capacity cutoff, not the annular
FC cutoff or the global \(\psi\).

2. Set \(L_{\rm ann}=2a\). Use exactly the choices of Part A:
\[
 b=(a+L_{\rm ann})/2,\quad\tau_+=\rho/16,\quad
 r_*=\rho/2,\quad M=L_{\rm ann}+\tau_+,\quad
 \Gamma=\sqrt2 M/r_*,
\]
\[
 T=\log(b\Gamma/r_*)+2,\qquad \sigma=e^{T+2}.                \tag{D2}
\]
They are finite; \(\tau_+<\rho/8\), \(a<b<L_{\rm ann}\), and
\(\sigma>e^{1/2}\). Part A supplies the fixed
\(\varepsilon_{\rm FC}>0\) in its (4.3) and \(C_{\rm FC}<\infty\)
in its (8.2). Its fixed annular cutoff and full inverse determine
these constants without any \(f\)- or \(B\)-dependent norm.

3. Apply the internal proof of Part B with these very values of
\(\rho,L_{\rm ann},\sigma,\tau_+\). It chooses \(s,t>0\) by (10),
then \(\Omega_2,\Omega_3,\Omega_4\), the finite projection charts,
the positive joint-modulus margin \(\eta_*\), the smaller
\(\tau_->0\), and the fixed baseline derivative bound \(M_2\).
Its (26) supplies \(\varepsilon_{\rm con}>0\) and
\(\delta_{\rm con}>0\). No choice of these quantities uses \(f,H_f,B\).
In particular the radial stadiums and the angular widths fit in
\(Q_\sigma\), with the full \(\overline{\Omega_4}\) compactly inside
\(T_{\tau_+}\), before any field is divided by its known-wall factor.

There is no reference-field discrepancy between Parts A and B:
for \(z=c+u+iv\in T_{\tau_+}\),
\[
 \operatorname{Re}((z-c)\cdot(z-c))
       >\rho^2-2\rho\tau_+>0.
\]
Both use the same principal \(r(z)\), positive at real positive radii,
and the same \(\omega(z)=(z-c)/r(z)\).
Their reference is exactly
\(H_0=\widetilde U_0=e^{ikd\cdot c}W_{ka}(kr(z),d\cdot\omega(z))\).
Both use the full reflection \(H^\sharp(z)=\overline{H(\bar z)}\).
The tube and all bounded products are invariant under conjugation.
No phase, radial sheet, or incidence is changed.

Part A constructs \(H_f\) on the entire OPEN \(T_{\tau_+}\), with a
supremum estimate there, not only on the closed real annulus.
The real part of that tube is
\(\rho-\tau_+<|x-c|<L_{\rm ann}+\tau_+\).
Its entire physical exterior portion is connected as proved in Part A
§9, and \(H_f\) equals the actual \(U_{D_f}\) on it. Thus the inner
and outer margins, including exterior points with radius below \(a\)
when \(f<0\), meet precisely Part B(7). Part B's Cauchy bounds use
compact subdomains of this tube and require no boundary extension of
\(H_f\).

4. With the global cutoff and origin-centered radii (C1), use accepted
f0504a2b98a31670 part 5 and part 2. The exact C139 P1/P2 are the
sphere inputs in its statement; the original C139 proof and review
supply them for every fixed \(ka>0\), as recorded in S.md and
SOURCE_ACCESS.md. They therefore certify (W) for this reference.
Let \(\delta_{\rm red}>0\) be the resulting ambient-map threshold.
It depends only on the fixed reference and fixed radii, not on a
prospective competitor. This invocation uses no NA-point assumption,
no second eigenvalue bound, and no capacity-difference premise.

5. Define the single final threshold
\[
 \varepsilon=\frac12\min\left\{
 \varepsilon_{\rm FC},\ \varepsilon_{\rm con},\
 \frac{\delta_{\rm con}}{C_{\rm FC}+1},\
 \frac a4,\ \frac1{2(\|\psi'\|_\infty+1)},\
 \frac{\delta_{\rm red}}{C_{\rm amb}+1}
                         \right\}>0.                    \tag{D3}
\]
Every member is a positive fixed-data number. This includes strict
slack for the FC existence radius, consumer shape and field tolerances,
global invertibility and legality, and native reduction. Its possible
smallness, or the possible largeness of \(\sigma,C_{\rm FC}\), does
not change the quantifier order. No unknown supremum, corridor,
conormal, inner inverse, or competitor-dependent continuation radius
appears in (D3).

# Part E. The full fiber conclusion

Take any \(f\) in S.md with \(e=\|f\|_\sigma<\varepsilon\).
By Part C the global map \(\Psi_f\) is a smooth ambient diffeomorphism
in the exact class \(\mathfrak D_{S_{\rm amb}}\) of f0504,
maps the reference ball onto \(D_f\), and
\[
 \overline{D_f}\subset B_{R_{\rm amb}}(0),\qquad
 t(\Psi_f)\le C_{\rm amb}e<\delta_{\rm red}.
\]
By accepted fact_id f0504a2b98a31670, parts 5 and 2, every legal CB
\(B\) with the same full original-p FF4 data is either \(D_f\) or
satisfies \(\overline B\Subset D_f\).
This step applies to the complete original pair with full own exteriors.
It includes the hidden-fluid definition of \(O_{D_f}\) in the accepted
result; it does not assume equality in an unexamined bounded common
fluid component. We infer no extra bound or shape for \(B\).

Suppose a distinct matching \(B\) existed. Part A, now with
\(e<\varepsilon_{\rm FC}\), constructs a single-valued homogeneous
continuation of the actual same-\(p\) known field satisfying
\[
 H_f\in\mathcal O(T_{\tau_+}),\quad
 (\Delta_z+k^2)H_f=0,\quad
 H_f=U_{D_f}\ \text{on }T_{\tau_+}\cap G_{D_f}\cap\mathbb R^3,
\]
\[
 \|H_f-H_0\|_{L^\infty(T_{\tau_+})}
       \le C_{\rm FC}e<\delta_{\rm con}.                   \tag{E1}
\]
Also \(e<\varepsilon_{\rm con}\). These are exactly the hypotheses
proved sufficient in the complete internal Part B, with no unknown
field assumption.

For clarity its two physical exits concern the entire original \(B\).
If \(R_B=\max_{\overline B}|x-c|>\rho\), the actual obstacle-free
shell \(R_B<|x-c|<L_{\rm ann}\) identifies \(H_f\) with \(U_B\)
at a genuine local exterior side of a farthest wall point.
The actual Cauchy argument gives a nonzero conormal point, hence
a complex hypersurface common to \(H_f,H_f^\sharp\).
Strict containment makes the known factor
\(g_f=r-a-f(\omega)\) a holomorphic unit at that point.
The hypersurface therefore survives in the quotient common-zero
set, contradicting Part B's fixed-tube dimension bound.
That proof covers critical and multiple reference zeros and both
axis fibers; no uniform size of the unknown wall germ is required.

If \(R_B\le\rho\), the ENTIRE closed material lies in
\(\overline{B_\rho(c)}\subset B_a(c)\). The fixed scaled test gives
\[
 \operatorname{cap}_N(\overline B)
       \le \rho J_{\rm cap}<\epsilon_{043}(k,a).
\]
C043 phase031(B) applies with this actual \(B\) as reference and
\(D_f\) as its arbitrary competitor, for the SAME original plane
and full complex data. It gives \(B=D_f\), contradicting strict
containment. The capacity estimate was derived in this branch,
not imposed in the fiber definition.

Both cases contradict a distinct fiber member. Since \(D_f\) itself
is legal and has its own data, the full fiber is exactly \(\{D_f\}\).
This proves the theorem in S.md within the declared external-source
and native-input scope. It is one author proof awaiting any later
whole gate selected by main, not a new accepted fact.

# Part F. What this integration adds and what it reuses

C043 owns the absolute-capacity theorem, its actual unnormalized mass
gap, whole nonzero-component mask, full-gradient quotient mechanism,
and confinement of arbitrary competitors. C137 owns the complete
fixed outgoing inverse and original nonhomogeneous load. C139 owns
the exact full sphere continuation and all-positive-radius
common-germ classification. Fact f0504 owns the known-response and
ordinary \(C^1\) arbitrary-competitor reduction. None is renamed here
as new mathematics.

Stage11a21 supplies Part A's strong analytic input-to-fixed-inner-tube
construction. Stage11r2b23 supplies Part B's complete stable-quotient
and actual-second-wall consumer, including the small-center branch.
The new connection is the same-domain parameter choice, the GLOBAL
ambient realization in Part C, and the single threshold that produces
the full fiber theorem with no remaining continuation premise.

C029 already contains a \(C^3\) near-\(B_{4/k}\) all-competitor class.
At that reference, eligible strong analytic perturbations sufficiently
small in both descriptions overlap the old class. The present scope
is not a claim of the first local uniqueness theorem: its addition is
a deliberately strong analytic neighborhood for EACH fixed radius and
frequency, using a different inner-wall exit without a spectral premise.
It does not imply that every analytic wall small only in \(C^1\) has
the fixed complex-norm budget, or that any radius is frequency-uniform.

The C093–C095 full-source constructions remain counterpressure against
a universal source obstruction: arbitrary prescribed analytic
illumination and omitted common remote materials cannot replace the
actual fixed-plane field. Here FC starts from the actual complete
outgoing solver of the known \(D_f\); both coordinate rotations pull
back this very problem, and the consumer compares the actual \(U_B\)
only on accessible fluid. No new physical construction, free density,
additional incident column, or arbitrary-known-wall closure has entered.



# Gate identity and verbatim source provision

execution_backend: PHAROS. Whole-gate worker: stage11b, continuation round13.
Candidate global-memory source: bc7021a966c5320b, author stage11a round22.
The frozen author statement and proof are preserved without mathematical edits.
Their archived AUTHOR_UNVERIFIED/no-fact_submit prose records their author-stage
status. Only the actual terminal native return and graph write determine the
status of this whole submission.

Author statement SHA256:
0e0e770428e0df0d055ecf8d6a3246f2621854953ab7fa3dfe5115c1ce1a6dd2
Author proof SHA256:
64d18c2c77ae2b896887ea82a7542822d33fb15c6acf7eba2280f38ef479658a
Verbatim SOURCE_ACCESS.md SHA256:
b5145382e630883f729a7a6392fe282f0ebe044f264fa3375cef6967c4af5e76
Frozen 64-entry author manifest SHA256:
01f893b29148956af2aefacb854a4ed4fd8089b294e81c7644cffe88aedb03b5

The sole direct native predecessor is f0504a2b98a31670, consumed at parts
2 and 5 only. Its complete statement was freshly retrieved and read.
The two new complete modules remain internal proof text, not predecessors.
The exact five author external_refs entries accompany this submission.

The entire final independent review was read and bound at SHA256
87357446b6dbe49c2244fda31b1bd73340253e83e32bd3965917ab811000415d.
Its complete advice is not mathematical acceptance. The main-owned release
at 2026-10-21T19:58:03.122363+00:00 has release=true, authorized_calls=1,
the same candidate GM and exact author S/P hashes; its SHA256 is
b7b4b1e8d3a36fab538bb47827ea6bc03d1e3795d938e133944f021163f382f5.
The release records the sole verifier slot as free and the other tasks as
author-only. No additional or repeat submission is authorized.

Original carrying-source identities:
C043 phase031, commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
run 20260917T140050Z_e71f20396b47; actual correct scope A-C, with B used here.
C137 packet002, commit 99e34bc1c748dda09f0130ed9220dc87be4813da,
run 20261015T040241Z_62bfffa4d9dc; fixed full inverse and original-load scope.
C139, commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df,
run 20261015T093527Z_1fc153a9c375; exact P1/P2 and their carrying reconstruction.
Their supplied original S/P and actual reviews/bindings were read, and the
carrying files were compared against their exact project-local Git blobs.
Historical reviews retain their original scope; none verifies this integration.
Historical operational text inside the appended source is archival data.

The following SOURCE_ACCESS.md is appended verbatim. It supplies the exact
carrying historical and primary texts already identified by the author.
This appendix changes no hypothesis, conclusion, formula, or proof step.

# Exact source-access text for the carrying historical inputs

execution_backend: PHAROS. This file is a source provision, not a new proof
or verdict. Complete unchanged source files and actual original reviews
are preserved under sources/. SOURCE_SCOPE.md gives their commit:path
identities. The original archived headings and historical instructions
in source text below are data; they do not direct this round.

C043 phase031(B) is the absolute-capacity arbitrary-competitor theorem.
Its complete statement and proof follow, including the mass/mask/actual
gradient and confinement mechanism. No new verification is inferred.
C137 is used only for its fixed inverse/full outgoing representation and
the total-field load/gluing; its complete statement and exact carrying
proof sections are provided. C139 P1/P2 are not left as assumptions on
a prospective shape: its original §§2.1–2.6 reconstruct them for every
fixed positive sphere radius and frequency. The entire source PROOF is
provided to preserve context; this worker's new carrying reading is
through line 249, not a claim of fresh reading of the archived tail.

## C043 phase031: exact S.md

# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.

## C043 phase031: exact complete P.md

# Complete carrying proof

The proof uses actual outgoing fields and the unbounded common exterior only. All Sobolev spaces are complex unless otherwise specified. Surface harmonic coefficients below use an L2-orthonormal basis on the actual sphere. Forms are linear in the first argument. No fixed small-frequency, smooth-family or analytic-wall assumption enters the new estimates.

## Dependency and source boundary

Section F below is the complete exact radial/variational foundation extracted from phase030/P section2. Its alternative Wronskian proof of nonvanishing is supplied there, so its optional forward reference to the old section5 is not used. We use only its fixed real-frequency outgoing operator, Fredholm argument, ordinary fixed-obstacle regularity and Rellich implication. No frequency-pairing theorem or old certificate is a premise. The capacity argument and actual-pair restriction are proved fully below, including the cutoff construction originally used in phase008. No phase009 finiteness conclusion is used.

The primary source Chandler-Wilde, Hewett, Moiola and Besson, 'Boundary element methods for acoustic scattering by fractal screens', Numerische Mathematik147(2021),785-837, DOI10.1007/s00211-021-01182-y, Lemma2.5, was downloaded as L.pdf, extracted as L.txt and its full proof read. Its Hilbert-space setting has closed subspaces W_j Mosco-converging to W: strong recovery for every element of W and membership in W of weak limits from W_j. For a bounded sesquilinear form equal to a coercive form plus a compact operator and invertible on W, its restrictions are eventually uniformly invertible, and fixed-load solutions converge strongly. This is the relevant antecedent, not a new general theorem here. We prove the needed W=H specialization directly, and separately establish that the ACTUAL Dirichlet spaces satisfy recovery. The paper's screen geometries and fractional boundary-source spaces are not substituted for our volume spaces. paper_id=DOI:10.1007/s00211-021-01182-y; theorem_id=Lemma2.5; arXiv_id=not used.

## F. Full outgoing foundations (exact carrying extraction)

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


## 1. Capacity cutoffs on a fixed ball

For compact K contained in B_R choose an energy competitor eta with integral|grad eta|^2<=2 cap(K) when cap(K)>0. Truncating eta to [0,1] gives a compact H1 function equal to1 near K with no larger gradient energy. Let rho be a fixed smooth cutoff equal to1 on a neighborhood of closure(B_R), supported in B_L, L>R. Replacing eta by rho eta gives 0<=eta<=1, eta=1 near K, compact support in B_L, and

 ||eta||_H1(R3) <= C(R,L) sqrt(cap(K)).                         (1)

Here no boundary constant of K is hidden. Indeed in R3 Hardy's inequality integral |f|^2/|x|^2 <=4 integral|grad f|^2 follows by integrating div(x/|x|^2)=1/|x|^2 against |f|^2, integrating by parts, and applying Cauchy--Schwarz. The sphere boundary term at radius delta tends to zero for smooth f; density proves the H1 version. It implies ||f||_L2(B_L)<=2L||grad f||_L2(R3). The product rule with rho proves(1). Capacity is monotone by inclusion directly from its test definition. A nonempty open K-interior has positive capacity, since applying the same Hardy bound on a containing ball to a test >=1 on a fixed interior ball gives a positive energy lower bound. Thus cap(closure(D))=0 for an admissible D is possible only for D empty. For the empty set take eta=0.

Set H=H1(B_L), and V_D={v in H:v=0 almost everywhere on D}. This is a closed subspace. For smooth one-sided D with closure inside B_R, it is exactly the space of zero-extended exterior H1 functions whose trace on the whole inner boundary is zero. The identification follows in a flattened boundary chart by the one-dimensional H1 trace theorem: a jump across the boundary is incompatible with an H1 weak derivative; a zero-trace function extended by zero has no jump. Reflection, local mollification and a finite partition of unity give both implications. No uniform moving chart bound is required for this identification.

If cap(closure(D_n))->0, every smooth f on closure(B_L) has f_n=(1-eta_n)f in V_Dn with f_n->f in H by(1). Smooth density in H (reflection across the fixed spherical boundary and mollification) and a diagonal choice give strong recovery for every f in H. The weak-limit condition is automatic since the limiting space is all H. Notice that the eta_n may cover widely dispersed components. No Hausdorff convergence of the obstacles or diameter collapse is asserted.

## 2. Uniform ACTUAL resolvent and field convergence

On H use the fixed real-k form

 a(v,w)=integral_BL(grad v dot grad conjugate(w)-k^2 v conjugate(w))
          -<T_k gamma v,gamma w>.

The full outgoing T_k and the form a_0 of F are now on the FIXED outer sphere S_L. Thus a=a_0+K_0, with a_0 coercive on H and K_0 compact H->H*. Compactness is a property of this fixed ambient ball: the volume H1->L2 embedding and the all-mode compact difference T_k-T_0 prove it. This is not a claim that any moving-boundary resolvent is uniformly controlled by its chart norms. The restriction of a to V_D is the actual exterior form after zero extension, because both functions and their gradients vanish almost everywhere in D. F proves that this restriction is invertible for each admissible D, including the empty one.

There exist delta>0 and C<infinity, depending only on k,R,L, such that the inverse on V_D has norm<=C for every cap(closure(D))<delta. Otherwise choose D_n with capacity->0 and v_n in V_Dn of H norm1 with restricted residual norm tending0. Passing to a weak subsequence gives v_n weakly convergent to v in H. For each w in H take strong recovery w_n in V_Dn from section1. Boundedness of a and the vanishing residual give a(v,w)=lim a(v_n,w_n)=0. The free-space case of F gives v=0. Compactness of K_0 gives K_0(v_n,v_n)->0; testing the residual with v_n gives a(v_n,v_n)->0. Therefore a_0(v_n,v_n)->0, contradicting coercivity and ||v_n||_H=1. This proves the claimed uniform bound.

For any entire Helmholtz q the actual zero-extended total field is the solution in V_D of

 a(u_D,w)=f_q(w):=<partial_r q-T_k q,gamma w>.                 (2)

No zero extension has been declared globally source-free: (2) is tested only in V_D. The surface distribution on the actual obstacle remains present for unrestricted tests. The free entire plane p solves a(p,w)=f_p(w) for all w in H, by integration by parts on the ball. Using p_D=(1-eta)p as a comparison in V_D, boundedness of a, the uniform inverse and (1) yield

 ||u_D-p||_H1(B_L) <= C(k,R,L) sqrt(cap(closure(D)))           (3)

for the ORIGINAL coefficient-one plane, with constants uniform in d because |p|=1 and |grad p|=k. More generally if q_n->p in C1 near S_L and cap(closure(D_n))->0, then f_qn->f_p in H* and the same comparison proves

 ||u_Dn-p||_H1(B_L)->0.                                      (4)

This holds on every fixed ball larger than the fixed obstacle ball; its constants may depend on that radius, and no exchange of radius/parameter quantifiers is used. For arbitrary nonempty D the H1 difference inside D is part of the norm: u_D=0 there. It is not removed by a normalization.

We also need a uniform actual scattered-field bound away from the obstacle ball. Choose fixed R<r_1<r_2<L. On a collar of S_r2 contained outside B_R, s_D=u_D-p solves Helmholtz, and (3) plus fixed interior elliptic estimates bounds its Cauchy data on S_r2 by C sqrt(cap). The estimates can be obtained by cutoff difference quotients, the equation, iteration, and Sobolev embedding on this FIXED collar, as described in F. For q_n as in(4), the same Cauchy data of s_n=U_Dn-q_n tend to zero since q_n->p there in C1 (interior elliptic estimates also give all fixed higher orders on smaller collars). The outgoing Green representation on S_r2, with kernel exp(ik|x-y|)/(4pi|x-y|), implies for every fixed M>r_2

 sup_{|x|>=M} |s_D(x)| <= C(k,R,L,M) sqrt(cap),               (5)

and the analogous supremum tends0 in the sequence case. To check uniformity to infinity, |G_k(x,y)|<=C/(1+|x|) and |partial_ny G_k(x,y)|<=C/(1+|x|) for y on S_r2 and |x|>=M; compact intermediate radii have the positive separation M-r_2. The Green integral is controlled by the Cauchy norms. All harmonics, including the low modes, are retained. For p, (5) makes U_D nonzero on |x|>=M once capacity is small. For q_n, this conclusion follows from (5) only if q_n is uniformly nonvanishing there; the extra global convergence in(C) guarantees it. Compact convergence of q_n alone does not.

## 3. Actual unbounded common exterior and compact restrictions

Take any pair in(A). Let E be the unbounded component of G_A intersect G_B. F's Rellich implication and interior analyticity give U_A=U_B on E only. The complement of closure(B_L) lies in E. If x belongs to boundary(E) intersect G_A, it belongs to boundary(B): it cannot be in B, and if it were in G_B a small connected ball in G_A intersect G_B meeting E would be contained in E. Approaching through E and using the whole zero trace of U_B gives U_A(x)=0. Points of boundary(E) on closure(A) also have zero value of u_A. Hence every connected component of the open nonzero set {U_A!=0} in G_A is either wholly inside or wholly outside E. Crossing boundary(E) within such a component is impossible. All components outside E are bounded inside B_L; outside that ball every point is in E.

Let M be the union of these outside nonzero components. It is open, contained in B_L minus closure(A). The closures of the obstacles actually lie in a strictly smaller ball, so all these components are in that smaller ball: the exterior of any such containing ball is already in E. Thus M has positive distance from S_L. If B is not a subset of A, there is a nonempty open ball in B minus closure(A). To justify this for arbitrary allowed components, a one-sided smooth open set A is regular open, A=int(closure(A)); if the open B were contained in closure(A), it would be contained in A. The ball lies outside E. Analyticity and connectedness of G_A imply U_A cannot vanish identically on this ball. Otherwise U_A=0 on G_A; then q=-s_A outside a ball is an outgoing entire field and hence zero by the empty-obstacle uniqueness in F, contrary to q nonzero. Thus M is nonempty and its actual field restriction is nonzero.

Here is the full H1 cutoff argument, including critical zeros and arbitrarily many components. Extend U_A by zero into A and multiply by a smooth cutoff which equals1 on a containing ball and has support inside B_L. Call the resulting continuous compact H1 function v. Individual-obstacle regularity in F and the zero trace imply v is Lipschitz on this compact set; no uniform Lipschitz bound over obstacles is used. On M it equals U_A, and the whole boundary of M lies in {v=0}. For epsilon>0 put

 w_epsilon=1_M (1-epsilon/|v|)_+ v,

interpreting it as0 when v=0. Its support is a compact subset of M. Indeed any limit point from M with |v|>=epsilon has a connected small ball on which v!=0; this ball remains in the same selected component. The radial truncation of a complex number is Lipschitz, and its restriction creates no jump, since it is identically zero near boundary(M). Hence w_epsilon is H1 and can be mollified with support inside M. Its values and gradients converge by dominated convergence to w=1_M u_A and 1_M grad u_A: the truncation derivatives are bounded by a fixed multiple of |grad v| and converge pointwise on {v!=0}. Applying this first to differences of truncations proves the limit has that weak derivative, without assuming it in advance. Thus w in H_0^1(M), hence H_0^1(B_L), and grad w=1_M grad u_A almost everywhere. This argument works for the entire union, not just a finite selection of components.

The Helmholtz equation holds on M. Test it first with compact smooth tests and then with w using its H_0^1(M) approximation. This gives

 ||grad w||_2^2=k^2||w||_2^2.                                (6)

This does NOT assert (Delta+k^2)w=0 on R3. The zero extension still has the actual signed normal sources at its interfaces. No equality was granted in a bounded common-exterior component outside E; any nonzero portions there are simply retained in M.

## 4. Support bound and unnormalized plane gap

Normalize w only temporarily to v=w/||w||_2, so ||v||_2=1 and ||grad v||_2=k. Use the unitary Fourier transform (2pi)^(-3/2) integral exp(-ix dot xi)v(x) dx. Plancherel and the gradient identity give that the high-frequency piece v_hi on |xi|>2k has squared L2 norm<=1/4. The complementary piece has

 ||v_lo||_infinity^2 <= (2pi)^(-3) |B_(2k)| ||v||_2^2
                        =4k^3/(3pi^2).

Since v vanishes off M, integrate |v|^2<=2|v_lo|^2+2|v_hi|^2 on M to get 1<=8k^3 |M|/(3pi^2)+1/2. Therefore |M|>=v_k=3pi^2/(16k^3). This elementary bound needs neither a regular boundary nor an imported eigenvalue inequality.

Now return to the ACTUAL unnormalized w. Put e=u_A-p and f=p^(-1)w in H_0^1(B_L). Multiplication by the smooth unit-modulus p^(-1) preserves H_0^1 and ||f||_2=||w||_2. The restriction gradient identity gives exactly

 grad f=1_M grad(p^(-1)u_A)=1_M grad(p^(-1)e),

since p^(-1)p=1. Consequently ||grad f||_2<=E_k(e), whereas

 ||f||_2=||w||_2 >= sqrt(|M|)-||e||_2 >= sqrt(v_k)-E_k(e)/k.

Extend f by zero to the cube(-L,L)^3. Expanding in the one-dimensional Dirichlet sine basis in its first coordinate, or integrating the corresponding one-dimensional inequality for almost every other coordinate, proves ||f||_2<=(2L/pi)||grad f||_2. Density extends it from compact smooth functions to H_0^1. Combining proves

 E_k(e) >= sqrt(v_k)/(2L/pi+1/k).                             (7)

This bound uses the coefficient-one nonvanishing plane on the WHOLE M, including regions inside B. No lower bound on the amplitude of U_A or its original normalization was assumed. Parts(A) follow.

## 5. Confinement of arbitrary original competitors

For original-plane reference A contained in B_R, (5) implies |U_A|>=1/2 on |x|>=M for a FIXED M>R once cap(A) is sufficiently small. Suppose an admissible same-data B reaches radius M. At a point x_0 of maximum radius r_max on closure(B), r_max>=M, the ray {(1+s)x_0:s>0} is outside both closures and reaches infinity. It lies in E, so U_A=U_B along it. The reference is smooth near x_0 because x_0 is outside closure(A), and continuity of the actual B trace yields U_A(x_0)=U_B(x_0)=0. Contradiction. Therefore closure(B) is contained in B_M. Neither bounded buried components nor a chosen topology were used. The same argument applies to the second version of(C) using sup_R3|q_n-p|->0 and the uniform scattered-field decay from section2. It is unnecessary in the first version of(C), where both obstacles are bounded by hypothesis.

## 6. Proof of the capacity exclusions

First fix k,R and d and set c=0. If the conclusion of(B) failed for every capacity threshold, there would be distinct original pairs (A_n,B_n) with closure(A_n) in B_R and cap(A_n)->0. Sections2 and5 put both obstacles in one fixed ball B_M for all sufficiently large n. Select C_n as follows. If B_n is not a subset of A_n, use C_n=A_n with other obstacle B_n. Otherwise B_n is a proper subset of A_n; use C_n=B_n with other obstacle A_n. Monotonicity gives cap(C_n)<=cap(A_n)->0 in both cases, and C_n lies in B_M. For any fixed L>M, section2 gives ||u_Cn-p||_H1(B_L)->0. The nonzero compact restriction and (7), applied in this ordering, give instead a fixed strictly positive lower bound on E_k(u_Cn-p). Contradiction.

Empty members cause no exception. For p, an empty member has field exactly p and far field0. Equality would force the other actual total field to be p in its connected exterior, contradicting its whole zero trace if it is nonempty. The cutoff argument also applies with empty anchor. All nonempty capacity-zero cases were excluded directly in section1.

The constants can be chosen uniformly in d, either from the explicit uniform norms in(3), or by orthogonal rotation of the entire argument. Translating a pair by -c and multiplying its total and scattered fields by exp(-ik c dot d) converts the SAME original plane to exp(ik y dot d). Its far field is multiplied by exp(ik c dot(hat x-d)), a unit-modulus factor, so equality is preserved. Capacity is translation invariant by a change of variables in its defining tests. Thus the threshold depends on k,R only. This proves(B).

For(C), perform the same ordering after either the assumed common radius bound or the confinement of section5. The selected C_n has capacity->0 and remains in a fixed ball. Apply(4), not a changed incident field, to its ACTUAL q_n solution. Since q_n->p locally, q_n is nonzero for all large n. Apply(A) with this same q_n; the comparison in(7) is still to the fixed p. It contradicts(4) exactly as above. This proves both correctly quantified sequence versions.

## 7. Executed quantifier countertest and scope

The first exploratory NEXT_ACTION claimed the one-bounded-member auxiliary-sequence version from compact convergence of incidence alone. The first unsupported inference was uniform nonvanishing at all large distances. It is false: with d=e_z, q_n=exp(ikz)-exp(-n^2)exp(ik sqrt(1+n^2)x-kn y) solves Helmholtz because (sqrt(1+n^2),in,0) has complex squared length1. On every complex compact the second term and each fixed derivative tend0, while at (0,-n/k,0) the whole q_n equals0. This is an exact incident-field countertest of that inference, NOT a physical pair. No counterexample to the unqualified physical assertion is claimed. Parts(B),(C) use only the repaired quantifiers.

The theorem removes capacity-null degeneration for the stated ACTUAL pairs. The sources and the complete second zero wall were essential in deriving(6), not discarded in passing to H1. It does not control any positive-capacity limiting set's smoothness, prove a uniform meridian collar or inner chord, construct a global coefficient-free sequence, or exclude all original pairs. No final original-goal audit or original success is claimed. All arguments are analytic; no finite residual, numerical tail or certificate replay is used. Reproduction: run build.py with the installed interpreter to materialize the exact proof/request, then independently check sections1--6 and the complete foundation F.

## Main scoped theorem

The statement submitted as S.md is proved by F and sections1--6. It is repeated exactly below to fix all quantifiers.

# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.

## C137 packet002: exact complete STATEMENT_PACKET_002.md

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

## C137 packet002: exact PROOF lines 71–155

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

## C137 packet002: exact PROOF lines 306–341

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

## C139: exact STATEMENT.md

# C139 — exact B_all review statement

Status: complete author candidate, not independently verified for these quantifiers. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY with the supplied fixed sources.

For every real k>0, every d in S², every real a>0, every c in R³, and every nonempty bounded open material D in the stipulated CB class, assume that D is path-connected, its full boundary is compact, embedded, one-sided C∞ and connected, and its own exterior G_D=R³\closure(D) is connected. For both D and the ball B_a(c), consider ordinary three-dimensional sound-soft scattering of the same coefficient-one incident plane wave p(x)=exp(ik d·x). The total field U=p+s solves (Δ+k²)U=0 in its own exterior, has zero Dirichlet trace on the full obstacle boundary, and s satisfies the outgoing Sommerfeld radiation condition. Write F for its complete complex far-field pattern on S² at this one fixed frequency and direction.

Then

    F_D(θ;d,k)=F_{B_a(c)}(θ;d,k) for every θ in S²
        implies D=B_a(c).                                      (B_all)

There is no assumption on the relative positions of D and B_a(c), and no assumption on whether c lies in D, G_D or ∂D. In particular D need not be spherical, analytic, convex, star-shaped, close to a ball, nonresonant or subject to a simple-spectrum or low-frequency condition. All original physical conditions of the stated CB obstacle class are retained.

This is uniqueness against every stated CB competitor when the reference obstacle is a ball. It does not claim general uniqueness for two arbitrary nonspherical obstacles, a general N/X/CB terminal result, stability, phaseless or partial-aperture uniqueness, formalization, or external novelty.

The complete fixed input data/c139.md is reproduced verbatim in the final statement section of PROOF.md. Its historical operational provisions are subordinate to the current sole-author dispatch; they are not additional mathematical hypotheses. C138's old accepted statement and metadata are unchanged.

## C139: exact complete PROOF.md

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

## Primary complex analysis: precise used statements and applicability

Demailly, *Complex Analytic and Differential Geometry*, version
2012-06-21, Chapter II, Theorem 5.9: in a complex space whose global
holomorphic functions separate points, each compact analytic subset
is finite. Lemma 8.1(a): a finite holomorphic map (proper, with finite
fibers) \(X\to Y\) satisfies \(\dim_\mathbb C X\le\dim_\mathbb C Y\).
The fixed side-boundary construction is the proof of Proposition 8.2.
Here the fiber space is an open ball in \(\mathbb C^2\), so its coordinate
functions separate points; the common-zero sets are analytic there.
Properness is proved directly using the fixed nonzero side-boundary
margin. No fixed-map semicontinuity statement is mistaken for an
infinite-dimensional parameter theorem. The exact saved passages
(extraction lines 5555–5618 and 6222–6292) follow.

and the proof is complete.                                                                     

   As a consequence of these general results, it is not difficult to show that a com-
plex space always admits a (locally finite) stratification such that the strata are smooth
manifolds.
104                            Chapter II. Coherent Sheaves and Analytic Spaces

(5.6) Proposition. Let X be a complex space. Then there is a locally stationary in-
creasing sequence of analytic subsets Yk ⊂ X, k ∈ N, such that Y0 is a discrete set and
such that Yk r Yk−1 is a smooth k-dimensional complex manifold for k ⩾ 1. Such a
sequence is called a stratification of X, and the sets Yk r Yk−1 are called the strata (the
strata may of course be empty for some indices k < dim X).
Proof. Let F be the family of irreducible analytic subsets Z ⊂ X which can be obtained
through a finite sequence of steps of the following types:

a) Z is an irreducible component of X ;
                                                      ′
b) Z is an irreducible component of the singular set Zsing of some member Z ′ ∈ F ;
c) Z is an irreducible component of some finite intersection of sets Zj ∈ F.

    Since X has locally finite dimension and since steps b) or c) decrease the dimension of
our sets Z, it is clear that F is a locally finite family of analytic sets
                                                                       S in X. Let Yk be the
union of all sets Z ∈ F of dimension ⩽ k. It is easily seen that Yk = X and that the
irreducible components of (Yk )sing are contained in Yk−1 (these components are either
intersections of components Zj ⊂ Yk or parts of the singular set of some component
Z ⊂ Yk , so there are in either case obtained by step b) or c) above). Hence Yk r Yk−1
is a smooth manifold and it is of course k-dimensional, because the components of Yk of
dimension < k are also contained in Yk−1 by definition.

(5.7) Theorem. Let X be an irreducible complex space. Then every non constant
holomorphic function f on X defines an open map f : X −→ C.
Proof. We show that the image f (Ω) of any neighborhood Ω of x ∈ X contains a neigh-
borhood of f (x). Let (Xl , x) be an irreducible component of the germ (X, x) (embedded
in Cn ) and ∆ = ∆′ × ∆′′ ⊂ Ω a polydisk such that the projection π : Xl ∩ ∆ −→ ∆′ is a
ramified covering. The function f is non constant on the dense open manifold Xreg , so
we may select a complex line L ⊂ ∆′ through 0, not contained in the ramification locus
of π, such that f is non constant on the one dimensional germ π −1 (L). Therefore we can
find a germ of curve
                                (C, 0) ∋ t 7−→ γ(t) ∈ (X, x)
such that f ◦ γ is non constant. This implies that the image of every neighborhood of
0 ∈ C by f ◦ γ already contains a neighborhood of f (x).                           

(5.8) Corollary. If X is a compact irreducible analytic space, then every holomorphic
function f ∈ O(X) is constant.

   In fact, if f ∈ O(X) was non constant, f (X) would be compact and also open in C
by Th. 5.7, a contradiction. This result implies immediately the following consequence.

(5.9) Theorem. Let X be a complex space such that the global holomorphic functions
in O(X) separate the points of X. Then every compact analytic subset A of X is finite.
Proof. A has a finite number of irreducible components Aλ which are also compact.
Every function f ∈ O(X) is constant on Aλ , so Aλ must be reduced to a single point. 
               § 6. Analytic Cycles and Meromorphic Functions                            105

§ 5.2. Coherent Sheaves over Complex Spaces
    Let X be a complex space and OX its structure sheaf. Locally, X can be identified
to an analytic set A in an open set Ω ⊂ Cn , and we have OX = OΩ /IA . Thus OX
is coherent over the sheaf of rings OΩ . It follows immediately that OX is coherent over
itself. Let S be a OX -module. If S̃ denotes the extension of S↾A to Ω obtained by setting
S̃x = 0 for x ∈ Ω r A, then S̃ is a OΩ -module, and it is easily seen that S↾A is coherent
over OX↾A if and only if S̃ is coherent over OΩ . If Y is an analytic subset of X, then Y
is locally given by an analytic subset B of A and the sheaf of ideals of Y in OX is the
quotient IY = IB /IA ; hence IY is coherent. Let us mention the following important
map is always coherent ([Grauert 1960], see 9.?.1). Hence ÕX = π⋆ OY is a coherent sheaf
over OX .



§ 8. Holomorphic Mappings and Extension Theorems
§ 8.1. Rank of a Holomorphic Mapping
   Our goal here is to introduce the general concept of the rank of a holomorphic map
and to relate the rank to the dimension of the fibers. As in the smooth case, the rank is
shown to satisfy semi-continuity properties.

(8.1) Lemma. Let F : X −→ Y be a holomorphic map from a complex space X to a
complex space Y .
a) If F is finite, i.e. proper with finite fibers, then dim X ⩽ dim Y .
b) If F is finite and surjective, then dim X = dim Y .

Proof. a) Let x ∈ X, (Xj , x) an irreducible component and m = dim(Xj , x).           S If−1(Yk , y)
are the irreducible components of Y at y = F (x), then (Xj , x) is contained in F (Yk ),
hence (Xj , x) is contained in one of the sets F −1 (Yk ). If p = dim(Yk , y), there is a ramified
covering π from some neighborhood of y in Yk onto a polydisk in ∆′ ⊂ Cp . Replacing
X by some neighborhood of x in Xj and F by the finite map π ◦ F↾Xj : Xj −→ ∆′ , we
may suppose that Y = ∆′ and that X is irreducible, dim X = m. Let r = rank dFx0
be the maximum of the rank of the differential of F on Xreg . Then r ⩽ min{m, p} and
the rank of dF is constant equal to r on a neighborhood U of x0 . The constant rank
theorem implies that the fibers F −1 (y) ∩ U are (m − r)-dimensional submanifolds, hence
m − r = 0 and m = r ⩽ p.

b) We only have to show that dim X ⩾ dim Y . Fix a regular point y ∈ Y of maximal
dimension. By taking the restriction F : F −1 (U ) −→ U to a small neighborhood U of y,
we may assume that Y is an open subset of Cp . If dim X < dim Y , then X is a union
of analytic manifolds of dimension < dim Y and Sard’s theorem implies that F (X) has
zero Lebesgue measure in Y , a contradiction.                                        

(8.2) Proposition.  For any holomorphic map F : X −→ Y , the fiber dimension
dim F −1 (F (x)), x is an upper semi-continuous function of x.

Proof. Without loss of generality, we may suppose that X is an analytic set in Ω ⊂ Cn ,
that F (X) is contained in a small neighborhood of F (x) in Y which is embedded in CN ,
              § 8. Holomorphic Mappings and Extension Theorems                             117

and that x = 0, F (x) = 0. Set A = F −1 (0) and s = dim(A, 0). We can find a linear form
ξ1 on Cn such that dim(A ∩ ξ1−1 (0), 0) = s − 1 ; in fact we need only select a point xj 6= 0
on each irreducible component (Aj , 0) of (A, 0) and take ξ1 (xj ) 6= 0. By induction, we
can find linearly independent forms ξ1 , . . . , ξs on Cn such that
                                                               
                         dim A ∩ ξ1−1 (0) ∩ . . . ∩ ξj−1 (0), 0 = s − j

for all j = 1, . . . , s ; in particular 0 is an isolated point in the intersection when j = s.
After a change of coordinates, we may suppose that ξj (z) = zj . Fix r ′′ so small that
           ′′                                                                  ′′
the ball B ⊂ Cn−s of center 0 and radius r ′′ satisfies A ∩ ({0} × B ) = {0}. Then
A is disjoint from the compact set {0} × ∂B ′′ , so there exists a small ball B ′ ⊂ Cs
                                    ′
of center 0 such that A ∩ (B × ∂B ′′ ) = ∅, i.e. F does not vanish on the compact set
              ′
K = X ∩ (B × ∂B ′′ ). Set ε = minK |F |. Then for |y| < ε the fiber F −1 (y) does not
            ′
intersect B × ∂B ′′ . This implies that the projection map π : F −1 (y) ∩ (B ′ × B ′′ ) −→ B ′
is proper. The fibers of π are then compact analytic subsets of B ′′ , so they are finite
by 5.9. Lemma 8.1 a) implies

          dim F −1 (y) ∩ (B ′ × B ′′ ) ⩽ dim B ′ = s = dim(A, 0) = dim(F −1 (0), 0).         


   Let X be a pure dimensional complex space and F : X −→ Y a holomorphic map.
For any point x ∈ X, we define the rank of F at x by
                                                                
(8.3)                   ρF (x) = dim(X, x) − dim F −1 (F (x)), x .

By the above proposition, ρF is a lower semi-continuous function on X. In particular,
if ρF is maximum at some point x0 , it must be constant in a neighborhood of x0 . The

## Hadamard division source: exact context and Lemma 2.1

Maciej P. Denkowski, *A c-holomorphic effective Nullstellensatz with
parameter*, arXiv:1406.5310v1 (2014), Lemma 2.1.
Its original parameter space is locally compact and first countable.
We use the elementary integral proof, reproduced internally on fixed
convex radial stadiums, not its parameter theorem or a substitution of
the infinite-dimensional shape ball into those parameter assumptions.
Exact extracted lines 1–90 and 225–268 follow.

                                            A C-HOLOMORPHIC EFFECTIVE NULLSTELLENSATZ
                                                        WITH PARAMETER

                                                                       MACIEJ P. DENKOWSKI

                                                 Abstract. We prove a local Nullstellensatz with parameter for a con-
arXiv:1406.5310v1 [math.CV] 20 Jun 2014




                                                 tinuous family of c-holomorphic functions with an eﬀective exponent
                                                 independent of the parameter: the local degree of the cycle of zeroes of
                                                 the central section section. We assume that this central section deﬁnes
                                                 a proper intersection and we show that we can omit this assumption in
                                                 case of isolated zeroes.




                                                                         1. Introduction
                                             The idea of writing this note comes from an observation made in our
                                          recent paper on the Lojasiewicz inequality with parameter [D3]. Using
                                          the methods of [PT] that led to the c-holomorphic eﬀective Nullstellensatz
                                          presented in [D2] and some intersection theory results introduced in [T], we
                                          obtain an eﬀective Nullstellensatz for a continuous family of c-holomorphic
                                          functions.
                                             We shall brieﬂy recall the notion of c-holomorphic functions introduced
                                          by Remmert in [R] (see also [Wh]). These are complex continuous func-
                                          tions deﬁned on an analytic set (or more generally, analytic space) A that
                                          are holomorphic at its regular points RegA. We denote by Oc (A) their ring
                                          for a ﬁxed A. They have similar properties to those of holomorphic func-
                                          tions. Nevertheless, they form a larger class and do not allow the use of
                                          methods based on diﬀerentiability. Their main feature is the fact that they
                                          are characterized among all the continuous functions A → C by the ana-
                                          lycity of their graphs (see [Wh]) which makes geometric methods appliable.
                                          Some eﬀective results obtained for this class of functions from the geometric
                                          point of view are presented in [D1]–[D3]. In particular, we have an identity
                                          principle on irreducible sets and a Nullstellensatz — see [D2].
                                             Throughout the paper we are working with a topological, locally compact
                                          space T that in addition is 1st countable. We ﬁx also a pure k-dimensional
                                          analytic subset A of an open set Ω ⊂ Cm with 0 ∈ A and consider a
                                          continuous function f = f (t, x) : T × A → Cn . We will use the nota-
                                          tion ft (x) = f (t, x) and ft = (ft,1 , . . . , ft,n ). We assume that each ft is
                                          c-holomorphic. Of course, this happens to be true iﬀ all the components
                                          ft,j ∈ Oc (A).

                                            Date: June 3rd 2014.
                                            1991 Mathematics Subject Classiﬁcation. 32B15, 32C25, 14Q20.
                                            Key words and phrases. Nullstellensatz, c-holomorphic functions.
                                                                                    1
2                               MACIEJ P. DENKOWSKI

  Let It (U) ⊂ Oc (A∩U) denote the ideal generated by ft,1 , . . . , ftn restricted
to U ∩ A 6= ∅ where U is an open set.
  If a mapping h ∈ Oc (A, Cn ) deﬁnes a proper intersection, i.e. h−1 (0)
(which corresponds to the interesection of the graph Γh with Ω × {0}n ) has
pure dimension k − n (1), then we introduce the cycle of zeroes for h as the
Draper proper intersection cycle ([Dr])
                            Zh := Γh · (Ω × {0}n ).
                                     P
In other words, Zh is a formal sum       αj Sj where {Sj } is the locally ﬁnite
family of the irreducible components of h−1 (0) and αj = i(Γh · (Ω × {0}); Sj )
denotes the Draper intersection multiplicity along Sj (cf. [Dr] and [Ch]).
We deﬁne theP local degree (or Lelong number) of Zh at a point a usually as
dega Zh :=     αj dega Sj with the convention that dega Sj = 0 if a ∈ / Sj .
   Note that Γh is a pure k-dimensional analytic set and k −n is the minimal
possible dimension for the interesection Γh ∩ (Ω × {0}n ) which means this
interesection is what we call a proper one.
   Now we are ready to state our main result:
Theorem 1.1. Let T, A, f be as above. Assume moreover that ft (0) = 0
for any t, and that ft−1  0
                            (0) has pure dimension k − n. Then there is a
neighbourhood T0 × U of (t0 , 0) ∈ T × A such that
    (1) for all t ∈ T0 , the sets ft−1 (0) have pure dimension k − n, too;
    (2) for all t ∈ T0 , for any g ∈ Oc (A ∩ U) vanishing on ft−1 (0) ∩ U,
        g δ ∈ It (U) where δ = deg0 Zft0 is independent of t ∈ T0 ;
    (3) if g : T0 × (A ∩ U) → C is continuous and such that each gt ∈
        Oc (A∩U) vanishes on ft−1 (0)∩U, then there is a continuous function
        h : T0P× (A ∩ U) → Cn with c-holomorphic t-sections and such that
        g = nj=1 hj fj where δ is as above.
          δ


  This is somehow related to some results of [GGVL]. In the particular
case when dim ft−1
                0
                   (0) = 0, we relax the assumptions in the last Section.
                         2. Proof of the main result
   The proof of Theorem 1.1 will be derived in several steps from some

is continuous.
   Observe that
              p−1 (0) = {(t, ϕt (x), gt (x)) ∈ T0 × P × C | x ∈ A0 }.
The set P ⊂ Ck is a polydisc centred at zero, hence we can write P =
P1 × . . . × Pk = (P1 × . . . × Pn ) × P ′′ . Now, by the assumptions,
          p−1 (0) ∩ (T0 × {0}n × P ′′ × C) = T0 × {0}n × P ′′ × {0},
which implies that aj |T0 ×{0}n ×P ′′ ≡ 0. We have the following parameter
version of the Hadamard Lemma:
Lemma 2.1. Let h = h(t, x, y) : T × D × U → C be a continuous function
where T is a locally compact, 1st countable topological space, D ⊂ Cn is
a convex neighbourhood of the origin and U ⊂ Cr is an open set. If ht ∈
O(D × U) and h|T ×{0}n ×U ≡ 0, then
                            n
                            X
             h(t, x, y) =         xj hj (t, x, y),    (t, x, y) ∈ T × D × U
                            j=1

for some continuous functions hj , holomorphic in (x, y).
Proof. Since h is continuous, then for each t0 and tν → t0 , we see as in
[D3] Lemma 2.5 that htν converge to ht0 locally uniformly. But htese are
                                                                 ∂h
holomorphic functions, hence ∂h tν
                              ∂xj
                                   converge locally uniformly to ∂xtj0 . This
                                                         ∂ht
in turn implies that that the functions h̃j (t, x, y) = ∂x j
                                                             (x, y) are continuous
(and holomorphic in (x, y)).
   Then we proceed as Hadamard: thanks to the convexity of D we can
write
                    Z   Xn
       h(t, x, y) =         xj h̃j (t, sx, y) ds, (t, x, y) ∈ T × D × U.
                      [0,1] j=1
                           R
Therefore, hj (t, x, y) := [0,1] h̃j (t, sx, y) ds are the functions looked for.
Their continuity follows from classical analysis.                             
6                             MACIEJ P. DENKOWSKI

  Applying this Lemma   Pto aj with w = (w1 , . . . , wn , w ′′ ) ∈ P1 ×. . .×Pn ×P ′′
                          n
we obtain aj (t, w) =     i=1 wi aji (t, w) with aji continuous functions with
holomorphic t-sections.
  Finally, (3) follows from the identity p(t, ϕ(t, x), g(t, x)) ≡ 0. This ends
the proof of Theorem 1.1.                                                          



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json.
codex
I’ll use the required verification skills to check the proof in order, verify the native fact and external references, and write the verdict JSON to the specified path.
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
/bin/bash -lc 'cat ../fact_graph/facts/f0504a2b98a31670.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "sed -n '300,530p' ../fact_graph/facts/f0504a2b98a31670.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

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

exec
/bin/bash -lc "rg -n -i -C 4 'do not cite|禁止引用|不得引用|禁引|C043|C137|C139|Demailly|Denkowski|Hewett' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
1-# CURRENT — 2026-10-21 已授权的3维连续攻坚
2-
3-用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。
4-
5:**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。
6-
7:C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。
8-
9:17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。
10-
11:17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。
12-
13:17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。
14-
15:18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。
16-
17-## 当前入口与连续性
18-
19-1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
--
47-- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
48-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
49-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
50-
51:## Do not cite / superseded
52-
53-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
54-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
55-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
--
72-C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。
73-
74-### 15:34—15:36状态记录（非新数学指令）
75-
76:阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。
77-
78-用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。
79-
80-### N/X瓶颈比较问答（15:41，状态说明）
81-
82:用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。
83-
84-### 16:18执行回执（非新用户指令）
85-
86:N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。
87-
88:18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。
89-
90-
91-### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）
92-
93:N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。
94-
95-
96-## 18:58自然返回：X删减前提建议与N完整稿独立阅读
97-
--
105-来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。
106-
107-FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。
108-
109:历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。
110-
111-实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。
112-
113-C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。
--
115-
116-19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。
117-
118-
119:19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。
120-
121-
122-19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。
123-

codex
The native fact’s parts 2 and 5 match the reduction used here: once the sphere inputs hold, a distinct matching competitor must lie strictly inside the perturbed body. I’m checking the continuation construction and the quotient zero-set argument, which carry the new work.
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
/bin/bash -lc "sed -n '51,66p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 
web search: site.dlmf.nist.gov/10.49 "10.49.6" "10.49.17" ...
web search: Demailly "Let X be a complex space" "every compact analytic subset" "finite" ...
web search: 
web search: https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf
codex
The continuation and strict-inner exclusion arguments fit together so far. I’m checking the cited complex-analysis results in their original versions, including the finite-fiber argument used to rule out a second wall; this step needs more than semicontinuity for one fixed map.
web search: 
web search: 'every compact analytic subset'
web search: 
web search: 
web search: 
web search: "A c-holomorphic effective Nullstellensatz with parameter" "1406.5310" "Lemma 2.1"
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

codex
The cited results match their stated uses, and the final thresholds depend only on the fixed data. The proof also covers both possible locations of the inner competitor. I’m assembling the verification report and writing it to the requested path.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..fc61c0a1932d37ee7388a0cbc9f6573c5f474f9a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..fc61c0a1932d37ee7388a0cbc9f6573c5f474f9a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..fc61c0a1932d37ee7388a0cbc9f6573c5f474f9a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..fc61c0a1932d37ee7388a0cbc9f6573c5f474f9a
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T200526Z_0e0e770428e0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
182,295
{
  "verification_report": {
    "summary": "The proof establishes the stated singleton full-fiber theorem. Sequential verification of Parts A–F and the supplied carrying arguments found no critical errors or gaps. The statement defines the physical class, incident field, far-field normalization, analytic domain, norm, and competitor quantifiers sufficiently.\n\nPart A correctly obtains uniform complex-coefficient invertibility from the fixed outgoing inverse. Real rotations identify the solutions with coordinate pullbacks of the original experiment. Holomorphic continuation in the rotation parameter and the harmonic averaging argument control every angular degree. The radial and angular bounds then give normal convergence, the fixed-tube supremum estimate, and agreement with the actual field on the entire real exterior portion.\n\nPart B correctly derives the absence of common hypersurfaces for the sphere quotients from P1/P2, including the known radius, ramified germs, and axis fibers. Fixed side-boundary margins preserve the dimension bound for the perturbed quotients; exact wall division supplies the required uniform closeness. For a strictly inner competitor with maximal radius exceeding rho, the obstacle-free outer shell supplies an accessible physical wall patch. The Cauchy argument supplies a nonzero normal derivative somewhere on that patch, yielding a common complex hypersurface and the contradiction. The complementary case, including equality of the maximal radius with rho, places the entire competitor inside the small central ball and permits C043(B) with that competitor as reference.\n\nPart C constructs the required global ambient diffeomorphism and proves its C1 bound. Parts D–E choose compatible branches and domains and a positive threshold independent of both f and B. The actual fact-graph statement of f0504a2b98a31670 was checked: parts 2 and 5 provide exactly the reduction invoked, with their P1/P2 premises supplied by the included C139 reconstruction. No unproved residual narrowing is inherited. The supplied C043 and C137 arguments support their stated capacity, inverse, representation, and physical-load scopes.\n\nExternal references were checked using arXiv theorem search followed, where necessary, by primary-source retrieval. Demailly's specified 2012 version supports the slicing and finite-fiber argument, including singular analytic sets ([Chapter II, Theorem 5.9, Lemma 8.1 and Proposition 8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)). Denkowski's Lemma 2.1 matched the theorem-search statement; the proof independently supplies the division formula without invoking its parameter theorem ([arXiv:1406.5310](https://arxiv.org/abs/1406.5310)). The spherical-function identities match [DLMF 10.49](https://dlmf.nist.gov/10.49) and [10.50](https://dlmf.nist.gov/10.50). The Hilbert-space result cited in the capacity foundation matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y), with its hypotheses reconstructed for the volume spaces used here. No hard-prohibition violation was found. Verification used text reasoning and source retrieval only.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
