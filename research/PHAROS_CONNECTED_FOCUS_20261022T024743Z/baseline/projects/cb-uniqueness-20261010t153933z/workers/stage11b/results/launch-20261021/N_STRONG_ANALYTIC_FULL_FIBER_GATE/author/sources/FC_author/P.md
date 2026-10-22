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
