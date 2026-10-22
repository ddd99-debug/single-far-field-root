# One complete AUTHOR_UNVERIFIED strong-analytic full-fiber theorem

Worker stage11a, continuation round22. execution_backend: PHAROS.
For every fixed k,d,a,c, a preassigned finite Q_sigma norm ball gives the singleton full original same-p FF4 CB fiber. This is one complete proof attempt, not a new fact or correctness verdict. No fact_submit was authorized or made. The entire FC and consumer arguments are internal; the only direct native predecessor is f0504a2b98a31670 at its exact parts 2/5. Exact scoped historical source access follows the new proof.


# BEGIN FILE S.md

# A strong analytic neighborhood of every fixed sphere has a singleton full CB fiber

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

# END FILE S.md

# BEGIN FILE P.md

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

# END FILE P.md

# BEGIN FILE RESULT.md

# Complete author integration: every fixed sphere, strong analytic norm, full CB fiber

execution_backend: PHAROS. Worker stage11a, round22.
Status: AUTHOR_UNVERIFIED_COMPLETE. No fact_submit or new fact_id.

The assigned theorem has one complete author proof in S.md/P.md:
for every fixed original \(k,d,a,c\), there are finite \(\sigma>0\)
and \(\varepsilon>0\), preceding every \(f\) and every competitor,
such that \(\|f\|_\sigma<\varepsilon\) gives
\(\mathcal F_{k,d}(D_f)=\{D_f\}\) among ALL original legal CB obstacles.

The continuation is constructed internally, not left as an assumption.
Part A contains all 642 lines of stage11a21's FC proof. Part B contains
all 569 lines of stage11r2b23's consumer proof. Their complete statements
are also embedded unchanged. The new connection in Parts C–E does three
things:

1. Chooses \(\rho\) from exact C043 phase031(B) before all shapes,
   sets \(L_{\rm ann}=2a\), and uses FC's finite \(\sigma\) and
   \(\tau_+=\rho/16\) in the consumer on the same principal sphere branch.
2. Constructs a GLOBAL smooth ambient diffeomorphism with radial cutoff
   away from \(c\), identity outside one fixed origin-centered ball,
   taking \(B_a(c)\) to \(D_f\), and satisfying
   \(t(\Psi_f)\le C_{\rm amb}\|f\|_\sigma\). Smooth extension at the center,
   global injectivity, surjectivity, properness, and the native
   \(R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\) requirements are proved.
3. Takes one positive minimum (D3). Accepted f0504a2b98a31670 parts 5/2
   forces every distinct matching legal CB competitor strictly inside
   \(D_f\); the supplied FC field satisfies the consumer's strict norm
   and domain hypotheses, excluding that remaining branch.

The consumer includes both the accessible wall outside the fixed central
ball and the entire small-center case. In the latter, C043 applies with
the actual small \(B\) as reference and \(D_f\) as its unrestricted
competitor. No assumption on \(B\)'s capacity, radius, continuation norm,
analyticity, topology, or conormal is introduced into the fiber.

The full independent FC card (sub56) and full independent conditional
consumer card (sub59) were read at their exact frozen hashes. Both report
no carrying gap at their respective scopes, as ADVICE_ONLY. Neither
reviews or accepts this new integration. They request no substantive
source correction; their original files and source authors' files were
preserved. This author self-audit also found no unpaid carrying interface.

Historical credit and limits are explicit. C043 owns absolute-capacity
uniqueness and the mass/mask mechanism; C137 owns the full outgoing inverse
and original load; C139 owns the exact sphere continuation/P1/P2; f0504
owns the arbitrary-competitor reduction. C029 already gives a particular
\(C^3\) near-\(B_{4/k}\) all-competitor class. The proposed increment is a
strong analytic neighborhood for each fixed sphere, with that overlap
acknowledged. There is no worldwide novelty claim.

The result does not cover all analytic walls small only in \(C^1\),
a uniform frequency radius, arbitrary topology of the known body, or
general N/CB/SC uniqueness. C093–C095 full original-source mechanisms and
the global C142 domain obstruction remain intact.

Route worth continuing: **yes**. Recommended next step: main's whole
integration reading and, only if separately allocated, one complete
native gate for S/P with the scoped source provision. Routine module
repetition or fragment gates are unnecessary.

The packet includes original-preserving module snapshots, full native
GM source entries, exact native f0504 statement, historical proofs/reviews,
primary complex-analysis text, SOURCE_ACCESS, CHANGE_REUSE_MAP,
source-identity checks, and hash manifests. A single complete proof_attempt
and its exact native readback accompany the timestamped round report.
Hash checks certify identity only, not correctness.

# END FILE RESULT.md

# BEGIN FILE SOURCE_SCOPE.md

# Source scope and actual reading for the complete integration

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Direct native predecessor: **f0504a2b98a31670**, parts 2 and 5 only.
No source module is represented as an accepted predecessor, and no
historical review is treated as verification of this new proof.

## Assignment, recall, and native input

Read current TASK.md first, fixed ../../PROBLEM.md, current
../../expert_guidance/GUIDANCE.md in full, and the current-user-instruction
portion of INSTRUCTIONS.md (including its 2026-10-21 entries).
The initial combined output was truncated; current GUIDANCE was separately
read in full. Old instructions visible in historical records remain data.

Used indexed gm_search/fact_search before proving. Retrieved the complete
native entries db2094ecc18027c5 and 0e7f63208c32edc0; every one of the five
source documents embedded in each evidence string exactly matches the
saved author file, including its terminal newline. Complete entries are
saved as sources/FC_GM_ENTRY.json and sources/CONSUMER_GM_ENTRY.json.
Both remain kind=proof_attempt, status=unverified, fact_id=null.

The complete accepted statement of f0504a2b98a31670 was obtained with
native fact_get and personally read, not inferred from its abstract or
the task. It is saved in sources/native/ as the exact structured result
and readable statement. The frozen AUTHOR_UNVERIFIED header is preserved;
native fact retrieval and the assigned accepted identity determine its
current accepted status. No native proof replay is made. Part 5 retains
explicit P1/P2; these are paid by the original C139 reviewed proof below.
Part 2 then gives the correct GLOBAL ambient-map criterion. Its response
and material-volume argument is already inside that accepted result.

The targeted graph search for a strong analytic near-sphere full-fiber
continuation theorem returned the existing weak-reference/capacity and
response results, not a matching accepted strong-analytic theorem.
No claim of an exhaustive literature novelty search is made.

## Complete frozen new modules

All paths below are relative to this new packet unless stated otherwise.
Both complete original directories were copied unchanged; no original
author file was edited. A recursive byte comparison of each snapshot
against its specific author directory showed no difference.

| Input | Original location and exact consumed object | SHA256 |
|---|---|---|
| FC statement | own results/launch-20261021/N_FIXED_ANALYTIC_INNER_EXTENSION/S.md; snapshot sources/FC_author/S.md | ac712d77ccd4cf86324563d51039167b61f9d0d4bd0e902e9fe1de596baa023e |
| FC whole proof | same directory P.md, all 642 lines; snapshot sources/FC_author/P.md | d94ced1ba020eeb80249a97094f3b74e04b2f5df2da86a64325c546fe8ba601a |
| Consumer statement | project workers/stage11r2b/results/launch-20261021/N_FIXED_TUBE_SECOND_WALL_CONSUMER/STATEMENT.md; snapshot sources/consumer_author/STATEMENT.md | b816224605b6c9e8eca71dc61cdb23cebcf71b2d3f5fe0f22b45ef121fa5f053 |
| Consumer whole proof | same directory PROOF.md, all 569 lines; snapshot sources/consumer_author/PROOF.md | 6cbc02c432424d445ed3d62c108f4f6bffe6005ac3c09f0110831d009e585c49 |

Actual personal reading this round: both complete statements, both complete
proofs, and all RESULT/SOURCE_SCOPE/SELF_AUDIT texts. The source proofs were
read in contiguous chunks (FC 1–260/261–642, consumer 1–289/290–569).
SOURCE_SCOPE portions hidden by a combined-output truncation were
subsequently displayed in full. Source author reports 20261021T192448Z
and 20261021T193308Z were read in full and copied unchanged as
sources/FC_AUTHOR_REPORT.md and sources/CONSUMER_AUTHOR_REPORT.md.
The original GM exact text was matched against every full source document,
not against summaries.

The two modules' statements and whole proofs occur verbatim in P Parts A/B.
The internal obligations therefore remain in the new proof; they are not
references to assumed unverified claims. No substantive source repair was
necessary. FC's four escaped closing-dollar typography artifacts are kept
in the exact blocks and identified in the new preface, rather than
silently changing frozen author bytes.

## Completed independent readings

Read the ENTIRE current completed cards and preserved exact copies:

| Card | Scope | SHA256 of copied card |
|---|---|---|
| control/launch-20261021/N_FIXED_ANALYTIC_EXTENSION_INDEPENDENT_REVIEW.md, sub56 | Full frozen FC statement/proof only; no consumer or integration review | e803041113779fa7a495abeed28a62dca9d5718f83585e346b5c0536024b6174 |
| control/launch-20261021/N_FIXED_TUBE_CONSUMER_INDEPENDENT_REVIEW.md, sub59 | Full frozen conditional consumer only; no FC or integration review | 4f37ff774c72846be2b278179ef7c9f4aa177df90bf640278efe6bb76e3fd511 |

The consumer card was initially absent and was consumed after it appeared.
Both say ADVICE_ONLY with no carrying gap found in their stated scopes.
Their positive advice does not create a fact or authorize a gate. Neither
identified a carrying change to incorporate. The independent cards'
original source snapshots were not read through sibling private memory;
only the specifically assigned shared completed cards and public source
modules were accessed.

## C043 absolute-capacity theorem

Read-only repository: project materials/rethlas-history-20261021/repository.git.
Commit: 5afeef3da02a27edf671e3b35f90083fd504ec03.
Prefix:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/

The native_phase_031/S.md, P.md, BIND.json, req1.json and resp1.json
are preserved under sources/consumer_author/sources/C043/.
The actual original review files are
verification/req1/results/20260917T140050Z_e71f20396b47/RESULT.md
and verification.json, saved under that same local directory as
REVIEW_RESULT.md and verification.json.

Read S in full and all 180 P lines, including the complete outgoing
foundation, fixed-space capacity recovery, actual full inverse/load,
nonzero-component mask and full-gradient identity, unnormalized plane gap,
arbitrary-competitor confinement, and correct ordering in the nested case.
A truncated middle display was explicitly reread at lines 85–145.
Read the complete 250-line/22-section original review, BIND, verification,
and resp1's complete structured statement/report.
The full S/P fields extracted from req1 compare byte-for-byte to S/P.
S/P, request, response and review were independently compared to their
exact commit:path blobs this round.

The actual historical verdict is correct for A–C, with empty errors/gaps.
Only theorem B is used here. Its threshold depends on k,R, is uniform in
center/direction, and imposes no competitor bound. The application uses
R=a, reference B only AFTER proving its whole-material containment, and
competitor D_f. It is not f0504's symmetric-difference capacity alternative.
The administrative backend=UNVERIFIED field in the old binding is preserved;
it does not erase the actual historical mathematical response or fabricate
a new native one.

Hashes: S e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893;
P cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5;
req1 d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491;
resp1 2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712;
review 469094415d635595f52e81770e126146185f3eaf1afec44e4b3bf6131356d141.

## C137 fixed inverse and original load

Commit: 99e34bc1c748dda09f0130ed9220dc87be4813da, same project repository.
Prefix:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/

Read complete STATEMENT_PACKET_002.md (171 lines), P71–155 and
P306–341, complete review_002/ACTUAL_RESPONSE.json and its original
REQUEST_BINDING, NATIVE_RETURN_BINDING, FINAL_PACKET_BINDING.
The statement and bindings were obtained directly from the named Git blobs;
proof and actual response were independently byte-compared to those blobs.

The annulus specialization is inside the original fixed geometry: set
alpha_i=0, take the inner sphere of radius a, choose any intermediate
outer reference radius between a and b, and take truncation radius R=b.
Lemma 2 then supplies exactly the full V-to-anti-dual inverse, full
outgoing series, positive square identity and trace bounds. Lemma 6's
first part supplies the nonhomogeneous total-field load and gluing.
Its old double-body source certificate, C4 perturbation hypotheses,
spectral family, and unknown-inner budget are not imported.
The complex transpose coefficients and complex-rotation load bound
belong to internal Part A, not to this historical statement.

Original review run: 20261015T040241Z_62bfffa4d9dc; correct with no
critical errors/gaps. Its scope is the bound packet002 only.
S hash 62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4;
P hash 143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38;
actual response f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121.
No personal rereading of C137 P156–305/P342–647 or its complete
original request/dependency text is claimed this round.

## C139 exact physical sphere and P1/P2

Commit: 7cc51ec9ce79bf19e49b0514fa8bfce5756096df, same repository.
Prefix:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/

Read the complete STATEMENT.md, PROOF 1–249 (including P1/P2 26–36,
all carrying reconstruction 40–166, physical comparison and actual
Cauchy wall argument through 249), ACTUAL_RESPONSE and all three saved
REQUEST/RESPONSE/FINAL_PACKET bindings. S/P/response were independently
compared with their exact Git blobs. The entire source proof is provided
unchanged, but P250–359, including appended old task text, was not newly
read as carrying mathematics. The older C138/C059 separate packets and
151235-byte request were not newly read. Their complete source provision
is documented by the original binding and scoped review, not attributed
as new personal reading here.

Original review run 20261015T093527Z_1fc153a9c375, response
2026-10-15T09:47:29.791943+00:00: correct, empty errors/gaps.
It explicitly verifies the full response, P1, and P2's all-positive-radius
reconstruction, including arbitrary center ends and ramified curves.
Thus f0504's explicit spherical premises are furnished by this exact
external source. We do not infer P1/P2 from admissibility or from an old
status label, nor silently replace P2 by the narrower final C138 theorem.
The new all-competitor perturbation theorem is not an openness claim
extracted from C139's exact-ball uniqueness statement alone.

S hash 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8;
P hash 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a;
response 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f.
Original request hash from its binding, not a new measurement:
6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651.

## Primary complex analysis and harmonic provenance

Demailly, Complex Analytic and Differential Geometry, version 2012-06-21:
personally read saved primary text 5555–5618 and 6222–6292,
II-5.7–5.9, II-8.1/8.2 with their complete relevant proofs.
The source's analytic-set, proper-map, finite-fiber and complex-dimension
meanings were checked against the new zero-set projection.
The entire text is copied unchanged as sources/primary/Demailly_2012.txt,
hash b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35.
The exact passages and full used statements are in SOURCE_ACCESS.
The paper's fixed-map upper semicontinuity is not used as a black-box
arbitrary-parameter theorem.

Denkowski, A c-holomorphic effective Nullstellensatz with parameter,
arXiv:1406.5310v1 (2014): personally read saved primary text 1–100 and
225–268, including definitions, Theorem 1.1 statement, Lemma 2.1 and proof.
The exact Lemma 2.1 source identifier is grounded in the preserved
consumer SEARCH_RECORD.json. The integral method is reproduced and
estimated in internal Part B; no infinite-dimensional shape ball is
substituted into the original locally compact parameter space.
The original Theorem 1.1 is not an input. Source text hash
dcafcdf27eb4a940276164e1ee7925ecc02cfba898b68632187b07d638e95786.

No new broad literature search or download was necessary: the task supplied
the exact carrying sources and their version/scope checks. This round
does not claim a fresh current-version search or personal rereading of
Thangavelu/Lassalle/Fang–Nicholls–Shen/Bruno–Reitich/Martin.
The FC author's original harmonic literature ledger is preserved.
Its new proof supplies the finite-dimensional weight/Haar argument,
harmonic addition identity and all-mode bounds internally. The finite
Hankel identity is also derived in the read C137 carrying proof.
No unknown-trace holomorphy premise of a Gutzmer theorem is assumed.

## Historical credit, overlap, and boundaries

C043's mass/mask/full-gradient and plane-gap mechanism remains historical.
C137 and C139 retain the roles specified above. The single native
arbitrary-competitor reduction is reused, not reproved or renamed.
C029's C3 near-B_(4/k) all-competitor result is acknowledged at the scope
already recorded in TASK and the accepted f0504 statement; no new
personal full-source reading of C029 is claimed. The added proposed scope
and overlap are stated in P Part F, without a novelty claim.

C093–C095 positive full original-source mechanisms remain counterpressure
against universal assertions based on prescribed local analytic fields
or omitted common far material. No such assertion or construction is
made. C142's larger global-complex-domain obstruction is untouched by a
finite fixed tube. The known body has spherical topology; the unknown
competitor has only the original CB topology requirements.

All new statements remain AUTHOR_UNVERIFIED. There were no fact_submit,
subagents, new actors/Goal, mathematical computations, private sibling
memory reads, model/account changes, root-record edits, or outward
publications. The specifically assigned public modules/cards and exact
shared historical sources were the only cross-worker reads.
File copying, JSON extraction, textual assembly and hashing are document
operations, not mathematical experiments. Backend PHAROS is actual;
no unsupported package-version string is invented.

# END FILE SOURCE_SCOPE.md

# BEGIN FILE SELF_AUDIT.md

# Whole integration self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is the author's audit,
not an independent review or a native verifier verdict.

| Carrying obligation | Payment in the complete proof |
|---|---|
| Every fixed positive k,a and real d,c | S quantifies these before all shapes; C137 has a finite full inverse at every fixed k; C139 P1/P2 is all-positive-radius. |
| Entire original competitor class | Only accepted f0504 parts 2/5 reduces B; B has no initial closeness, size, analyticity, radial or topological restriction beyond legal CB. |
| Unit original plane and FF4 | The same coefficient-one p occurs in native reduction, FC weak load, both actual fields, and C043's changed reference. |
| Internal proofs, no unverified predecessor | All FC S139/P642 and consumer S163/P569 are embedded byte-exact; their arguments are internal to this one integration. |
| Historical sphere premises not dropped | Complete C139 P1/P2 and all-radius reconstruction are read and provided; exact review/source bindings are retained. |
| C043 exact small-center scope | Absolute capacity at R=a; it applies to the derived small B as reference and allows arbitrary D_f as competitor. |
| Capacity radius before f/B | P(D1) uses only k,a and a fixed cutoff energy. No hypothetical B is used to choose rho. |
| FC versus consumer angular domain | Both use exactly the finite sigma of P(D2); consumer picks its smaller t after sigma and within it. |
| FC versus consumer tube | Same full K_(rho,L_ann), tau_plus=rho/16<rho/8, principal radius and reference phase; closure Omega4 has a positive margin inside the full supplied tube. |
| All tube endpoints | FC identifies the actual field on its entire real exterior intersection, including exterior r<a and the upper L_ann margin; the inward material extension is constructed homogeneously. |
| Complete outgoing inverse | FC uses determinant/inverse-transpose holomorphic coefficients, a fixed complete inverse and original load; resonant modes are not removed. |
| No new incidence | Real rotations are proved to pull back the same body and original plane; complex rotations are continuation of that coordinate family. |
| Every angular degree | Highest weight plus Haar averaging gives the factor sqrt(2ell+1); exact Hankel and angular bounds give the summable (2ell+1)e^(-2ell) tail. |
| Known-wall multiplicity | Consumer uses full Wronskian and nonzero zeroth coefficient, not a pointwise nonzero normal derivative assumption. |
| Axis and multiple zeros | Spatial fibers are conics, including both axis lines; projection uses a fixed joint side-boundary modulus, not rank two. |
| Actual known-wall division | Exact physical trace extends from the real sphere, then the radial integral divides through the moving factor without an infimum of its modulus. |
| Fixed quotient tolerance | Both quotient errors are bounded by delta/s+(M2/2)e on fixed domains; final delta is supplied by C_FC e, not imposed on an unknown field. |
| Global map smooth at c | A cutoff supported away from c makes Psi exactly the identity near the center, with all derivatives smooth. |
| Global injectivity and properness | Every radial map is strictly increasing onto [0,infinity); directions are preserved and positive radii stay positive; bounded displacement proves properness. |
| Ambient derivative norm | Cauchy inside preassigned Q_sigma yields angular first derivatives <=6e; the full Cartesian derivative gives t(Psi)<=C_amb e. |
| Exact native origin-centered radii | R_amb=|c|+2a<S_amb=|c|+3a<L_amb=|c|+4a; support, both closures and t-threshold are checked explicitly. These are not FC's centered annulus radius. |
| Native full hidden-fluid scope | We retain accepted O_D=G_D minus closure(E) before its empty conclusion, without redefining it as B minus D or assuming equality in hidden fluid. |
| Actual accessible inner patch | The farthest-radius shell lies in G_B and meets G_D; equality propagates only through the actual connected shell and one local fluid box. |
| Smooth inner wall to complex hypersurface | Zero Cauchy data on the whole accessible patch would force actual U_B=0; a nonzero Cauchy point gives the real and complex implicit graphs. |
| No B-dependent threshold | The patch, point and phase may depend on B, but no size or norm of them enters any prechosen constant. |
| Whole central branch | R_B<=rho bounds the entire closed material and its absolute capacity via one fixed scaled cutoff; no part of B is removed. |
| One strict final epsilon | (D3) jointly pays every shape, continuation, global-map and native tolerance with positive slack. |
| Complete full fiber | Native reduction plus the internally proved two-branch consumer excludes every distinct B; D_f itself is legal. |
| Independent advice precisely scoped | Both completed cards read in full; neither checked the new integration. No source carrying gap was reported and no silent repair was made. |
| No broadened conclusion | Strong analytic norm, each fixed sphere only; no claim of all C1-small analytic shapes, uniform frequency radius, arbitrary known topology or general CB/SC. |

Potential failure routes were checked in the written argument: substituting
the annular FC map for a global diffeomorphism would miss the native premise;
choosing rho after B would reverse quantifiers; real-only field closeness
would not control the consumer side boundary; dropping the known-wall
factor would leave a genuine common hypersurface; using P2 without the
multiplicity check would miss the reference wall; and treating the small
central branch as a premise would restrict the fiber. Parts A–E pay these
interfaces explicitly.

The author finds no remaining carrying mathematical gap in the stated
scope. This is a candidate conclusion, not correctness authority. The
next review should read the whole composition, particularly Part C and
the order/margins in Part D, with the source-access file and exact native
statement available. There is no reason to split routine pieces into
separate fact submissions; TASK forbids every gate in this round.

# END FILE SELF_AUDIT.md

# BEGIN FILE CHANGE_REUSE_MAP.md

# Exact change and reuse map

execution_backend: PHAROS. New packet only; all original author sources
and their hashes are preserved.

## Source identities

- FC GM db2094ecc18027c5: S sha ac712d77ccd4cf86324563d51039167b61f9d0d4bd0e902e9fe1de596baa023e; P sha d94ced1ba020eeb80249a97094f3b74e04b2f5df2da86a64325c546fe8ba601a.
- Consumer GM 0e7f63208c32edc0: S sha b816224605b6c9e8eca71dc61cdb23cebcf71b2d3f5fe0f22b45ef121fa5f053; P sha 6cbc02c432424d445ed3d62c108f4f6bffe6005ac3c09f0110831d009e585c49.
- Native predecessor: f0504a2b98a31670, unchanged complete statement.
- Actual original source/review identities: SOURCE_SCOPE and saved bindings.
- New file hashes: SHA256SUMS, computed only after final content assembly.

## Byte-level and mathematical mapping

| New location | Reuse/change |
|---|---|
| P Part A, EXACT FC S/P blocks | Entire frozen source statements/proofs verbatim, including all 642 proof lines. No source mathematical modification. |
| P Part B, EXACT CONSUMER S/P blocks | Entire frozen source statements/proofs verbatim, including all 569 proof lines. No source mathematical modification. |
| P preface | New notation/scope map: block-local L equals L_ann; ambient L_amb is different; archived status remarks are preserved as source history. |
| P Part C | NEW complete global ambient radial map; angular Cauchy bound; smooth center extension; monotone-ray bijection and positive Jacobian; properness; exact origin-centered support/containment and full C1 bound. |
| P Part D | NEW coherent parameter order, explicit rho from C043, L_ann=2a, common FC sigma/tau_plus, exact principal branch and full tube identification, native reduction threshold, and one positive epsilon. |
| P Part E | NEW whole composition: all original B reduce by native f0504 to strict compact containment; FC supplies the exact consumer premise; both genuine branches exclude B. |
| P Part F | New scope/credit integration, acknowledging C029 overlap and C093–C095 counterpressure. |
| S.md | New self-contained physical definitions, exact historical/native inputs and the full desired theorem; no continuation or unknown-B premise remains. |
| SOURCE_ACCESS.md | Exact original carrying texts and primary passages, with read-scope labels. This is source provision, not a repeated/new historical theorem. |
| sources/FC_author and sources/consumer_author | Unchanged complete directory snapshots; source reports, source GM entries and completed review cards saved separately. |
| INTEGRATION_ONLY.md | Exact new Parts C–F for easy reading. The authoritative complete proof remains P.md. |

No carrying gap in either completed independent source review required a
mathematical repair. The original FC's four escaped closing-dollar signs
remain unchanged inside exact source blocks; the preface identifies their
typographic status. The new integration uses proper formulas and does not
silently claim corrected source hashes.

The largest substantive connection is not merely a citation: the native
reduction needs a GLOBAL smooth ambient map with origin-centered support,
while FC had only a map on a centered truncated annulus. Part C proves the
missing map and all its conditions. Part D also pays the field-error
strict inequality by C_FC||f||, chooses rho before all competitors, and
distinguishes the two independent systems of enclosing radii.

No old packet, original source, root record, model/account or fact graph
has been changed. The source identity checks and exact GM/file matches
are recorded in SOURCE_CHECKS.json; they are administrative identity
checks, not mathematical verification.

# END FILE CHANGE_REUSE_MAP.md

# BEGIN FILE SOURCE_ACCESS.md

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

# END FILE SOURCE_ACCESS.md

# BEGIN FILE external_refs.json

[
  {
    "key": "C043-phase031-B",
    "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness",
    "year": 2026,
    "cited_for": "Theorem B; complete original proof and review, commit 5afeef3da02a27edf671e3b35f90083fd504ec03; exact prefix and hashes in SOURCE_SCOPE.md",
    "source_type": "reviewed historical project manuscript"
  },
  {
    "key": "C137-packet002",
    "title": "C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family",
    "year": 2026,
    "cited_for": "Lemma 2 and Lemma 6 original-load/gluing only; commit 99e34bc1c748dda09f0130ed9220dc87be4813da",
    "source_type": "reviewed historical project manuscript"
  },
  {
    "key": "C139-P1-P2",
    "title": "C139 — B_all: full physical closure and explicit predecessor interface",
    "year": 2026,
    "cited_for": "Exact P1/P2 and PROOF §§2.1–2.6, all positive starting radii; commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df",
    "source_type": "reviewed historical project manuscript"
  },
  {
    "key": "Demailly2012",
    "authors": [
      "Jean-Pierre Demailly"
    ],
    "title": "Complex Analytic and Differential Geometry",
    "year": 2012,
    "cited_for": "Chapter II Theorem 5.9, Lemma 8.1(a), proof of Proposition 8.2; exact saved 2012-06-21 primary text read",
    "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"
  },
  {
    "key": "Denkowski2014",
    "authors": [
      "Maciej P. Denkowski"
    ],
    "title": "A c-holomorphic effective Nullstellensatz with parameter",
    "arxiv": "1406.5310v1",
    "year": 2014,
    "cited_for": "Lemma 2.1 integral method only, directly reproduced; no use of Theorem 1.1 or infinite-dimensional parameter specialization",
    "theorem_id": "Lemma 2.1",
    "grounding": "sources/consumer_author/SEARCH_RECORD.json"
  }
]
# END FILE external_refs.json

# BEGIN FILE SHA256SUMS

b38bfdf87b85739aed01544de47e088df341b3b401f92511d764c947391ebd16  ./CHANGE_REUSE_MAP.md
dae43e259d6a4c69f6c81bd9279016ca88c0bf4f781c281bf3a678a777b213c3  ./INTEGRATION_ONLY.md
64d18c2c77ae2b896887ea82a7542822d33fb15c6acf7eba2280f38ef479658a  ./P.md
ebfe0d0902c4b0e245a1abafa0c68b56874a7c3bcd135eeb10d2567b9c343d57  ./RESULT.md
0e0e770428e0df0d055ecf8d6a3246f2621854953ab7fa3dfe5115c1ce1a6dd2  ./S.md
af4d4550c871873185bd1514c51f161570beb675f0c7d3819bb0aef1a20839ac  ./SEARCH_RECORD.json
21b3a66984dce8c01f2390b53fa363ecf2a75e877216e80b2f9bee9fcaa0b7be  ./SELF_AUDIT.md
b5145382e630883f729a7a6392fe282f0ebe044f264fa3375cef6967c4af5e76  ./SOURCE_ACCESS.md
6212450c5129a13b58a405b5cd8bfcea0152a852dbb7c67368434ed7747af853  ./SOURCE_CHECKS.json
99c5c978fd29e0e7eaa1bb714b30491a4e0e2fb84ed81dcd77430cab3a80768c  ./SOURCE_SCOPE.md
cb1207ac7fe31afa24229c0c762de824c937f42f19d2ccd3b1e4558a478e8e90  ./external_refs.json
f907e717ca4b7a4051d874c2aacc3ca8bc5f087e7e054f62ebd1f1dea84879d1  ./sources/C137/FINAL_PACKET_BINDING.json
ce45e53d96c56da68aa58da3d1f1d7e28485a4753b301a6f7adfbb10be2e7b5f  ./sources/C137/NATIVE_RETURN_BINDING.json
9a2b464932a75e4988e4e4fee35aeea4601b105afd32d66461325ae6d9c1312c  ./sources/C137/REQUEST_BINDING.json
62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4  ./sources/C137/STATEMENT_PACKET_002.md
39b9cefc50b19ae79b91f4bf5cfeb4ebc7cd2ce183cf9725d57efa49ec0e06b5  ./sources/CONSUMER_AUTHOR_REPORT.md
a9776098751036c0cc70e9cd6c920921d5924463ddb304f42e8af31726a105da  ./sources/CONSUMER_GM_ENTRY.json
0692d3fb7cc9f53c83603e674c3215aeda2b040fd1021e5b02af41c99d5d0314  ./sources/FC_AUTHOR_REPORT.md
59d486080b6b466e305f391926068ed368163bfc8024e7a6634da797dfbb2900  ./sources/FC_GM_ENTRY.json
d94ced1ba020eeb80249a97094f3b74e04b2f5df2da86a64325c546fe8ba601a  ./sources/FC_author/P.md
8711318d554af23375ebffb283f3ddaaae9a659191c461ba2754ed6734197533  ./sources/FC_author/RESULT.md
ac712d77ccd4cf86324563d51039167b61f9d0d4bd0e902e9fe1de596baa023e  ./sources/FC_author/S.md
7d7dcf914f9f25bad3f8b20c164835785f0d074baed9ad80a63560ce615de707  ./sources/FC_author/SELF_AUDIT.md
62f53637651a99e03d39487ceea632b2e6916bb711f2954347cfd9a7940fabe8  ./sources/FC_author/SHA256SUMS
462b229c779802625748cf079b88bebdc5820f5a3511268bdaf3c95c0dc7393d  ./sources/FC_author/SOURCE_SCOPE.md
f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121  ./sources/FC_author/sources/C137_ACTUAL_RESPONSE.json
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38  ./sources/FC_author/sources/C137_PROOF_PACKET_002.md
0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f  ./sources/FC_author/sources/C139_ACTUAL_RESPONSE.json
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a  ./sources/FC_author/sources/C139_PROOF.md
e471ce49491396ff97d93aa5a7e89c422ac8704790c46438a421e627ff844146  ./sources/FC_author/sources/FC_FRONTIER.md
204d5e6570c4ac0569eb576a458a225c91db0f09b708f5b1e1e32236b6d61e9c  ./sources/FC_author/sources/SUB58_SOURCE_SCOPE.md
ccff4a5ce703406cc80aac4f8aa4cf0f418f69646fe24285395bb2fdadca1dcc  ./sources/FC_author/sources/TASK_AT_ROUND.md
dd8948a7784f78dff18deeacb99314cbc2500644cd909481f6373f483e5779b2  ./sources/TASK_AT_ROUND.md
d16482b9145b70dcac9444d728e6fc4f454a3b4e888da87e333e869580fc7c4a  ./sources/consumer_author/BINDING_CHECKS.json
dd316895f65c289a4ab08d9afdbfa4a04e6b7f91a1f6a3dfb0b6f225ef8442f5  ./sources/consumer_author/GM_READBACK.json
68de03c987ba2c2976a264850a1ba53c7cd72d14bbb9ca1d4b5b416e825671af  ./sources/consumer_author/GM_RECEIPT.json
6cbc02c432424d445ed3d62c108f4f6bffe6005ac3c09f0110831d009e585c49  ./sources/consumer_author/PROOF.md
27edce036a1f096b3a17ca3d9a41619f5da49ed264b75bd7692334b38938a39c  ./sources/consumer_author/RESULT.md
c4c851571566814946ccdcf3b34a48d1bc67132362d136ea29a089998953eaca  ./sources/consumer_author/SEARCH_RECORD.json
1b081e912eac09e9a717532d9c77bbec94cffa9a863eca385c726ab4325e28fc  ./sources/consumer_author/SELF_AUDIT.md
2831f1e91379c356e131e61bf9a3b04ff2812f0e39124ff8f2e63590cf362eac  ./sources/consumer_author/SHA256SUMS
46e05a841a122456ad6c55c0806800e4cf3017eb881b0941a11395fa33910f04  ./sources/consumer_author/SOURCE_SCOPE.md
1846d90aa8ddd5ae20aaa899adb375976ce42b9b647a208ac972a526ec3c103b  ./sources/consumer_author/SOURCE_SHA256SUMS
b816224605b6c9e8eca71dc61cdb23cebcf71b2d3f5fe0f22b45ef121fa5f053  ./sources/consumer_author/STATEMENT.md
d20471e243acdb8971d69f83a118778aa487f1667c4d0c83b6f9921fa014064b  ./sources/consumer_author/external_refs.json
8d80e68505027b7d311ccc0caa7b4c69c1fb16b8078cc997917850bf980a6e77  ./sources/consumer_author/sources/C043/BIND.json
cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5  ./sources/consumer_author/sources/C043/P.md
469094415d635595f52e81770e126146185f3eaf1afec44e4b3bf6131356d141  ./sources/consumer_author/sources/C043/REVIEW_RESULT.md
e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893  ./sources/consumer_author/sources/C043/S.md
d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491  ./sources/consumer_author/sources/C043/req1.json
2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712  ./sources/consumer_author/sources/C043/resp1.json
cd1137551066e70a4fe98cd06ebb503fa77fcb00704592cc7240233caa9972af  ./sources/consumer_author/sources/C043/verification.json
0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f  ./sources/consumer_author/sources/C139/ACTUAL_RESPONSE.json
51e6c6bb399044f4981dea9cc9f327461d0ba2da02d0b7ef100bd9407bc30fd9  ./sources/consumer_author/sources/C139/FINAL_PACKET_BINDING.json
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a  ./sources/consumer_author/sources/C139/PROOF.md
0b7ee692981cdabcdd8cae4fa21c0ea089a1f4d960b30896ec56c6fa8b2fa979  ./sources/consumer_author/sources/C139/REQUEST_BINDING.json
42837658bc698369922697efd1654ea17fac6db68f9ced48bd166a2b7323a847  ./sources/consumer_author/sources/C139/RESPONSE_BINDING.json
1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8  ./sources/consumer_author/sources/C139/STATEMENT.md
52a13c09a4125948d366cf90b11c07baeec6e249e5fc19f4d1aeadcd5f89763d  ./sources/native/f0504a2b98a31670.json
09081ea002c0ae8caa71cd2cbaf9c14758ba5d1d1ea35bfc3b19774421ae6357  ./sources/native/f0504a2b98a31670_STATEMENT.md
b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35  ./sources/primary/Demailly_2012.txt
dcafcdf27eb4a940276164e1ee7925ecc02cfba898b68632187b07d638e95786  ./sources/primary/Denkowski_1406.5310v1.txt
4f37ff774c72846be2b278179ef7c9f4aa177df90bf640278efe6bb76e3fd511  ./sources/reviews/CONSUMER_INDEPENDENT_REVIEW.md
e803041113779fa7a495abeed28a62dca9d5718f83585e346b5c0536024b6174  ./sources/reviews/FC_INDEPENDENT_REVIEW.md
# END FILE SHA256SUMS

# BEGIN FILE sources/native/f0504a2b98a31670_STATEMENT.md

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

# END FILE sources/native/f0504a2b98a31670_STATEMENT.md

