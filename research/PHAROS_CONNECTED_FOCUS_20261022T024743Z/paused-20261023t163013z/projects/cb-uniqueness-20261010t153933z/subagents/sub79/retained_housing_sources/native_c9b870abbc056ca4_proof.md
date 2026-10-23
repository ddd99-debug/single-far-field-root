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
