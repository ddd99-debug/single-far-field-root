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

