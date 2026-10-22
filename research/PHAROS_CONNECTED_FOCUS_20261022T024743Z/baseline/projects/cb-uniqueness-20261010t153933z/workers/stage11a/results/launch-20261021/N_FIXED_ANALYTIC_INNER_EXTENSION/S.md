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
