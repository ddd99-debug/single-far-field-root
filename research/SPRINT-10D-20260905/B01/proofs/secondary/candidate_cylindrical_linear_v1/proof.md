# Complete auxiliary cylindrical first-variation calculation

This is an auxiliary theorem on a flat product, not an obstacle theorem in the original Euclidean three-dimensional setting. It audits an infinite-mode mechanism suggested by `toroidal_continuation_attempt.md`. No nonlinear continuation is claimed.

# definition def:cylinder-model

## statement

Fix the prescribed $k>0$, an integer $m\ge1$, and a sufficiently large $R$. Work on $M=\mathbb R^2\times(\mathbb R/2\pi\mathbb Z)$ with metric
\[
dr^2+r^2d\theta^2+R^2d\phi^2.
\]
Let $0<\alpha<\beta$ be consecutive positive zeros of $J_0$. Put
\[
\kappa_j=(k^2-j^2/R^2)^{1/2},\quad
a=\alpha/\kappa_m,\quad b=\beta/\kappa_m,
\quad q_0=e^{im\phi}J_0(\kappa_m r),\quad p=e^{ikr\cos\theta}.
\]
We only use longitudinal modes $j=0,m,2m$, for which $\kappa_j>0$. The two model obstacles are $\{r<a\}$ and $\{r<b\}$ times the periodic circle. In each such mode, outgoing means the transverse Hankel solution $H_\ell^{(1)}(\kappa_j r)$. Thus the model trace-transfer operator $T_j$, from $r=a$ to $r=b$, has multiplier
\[
\tau_{j,\ell}=\frac{H_{|\ell|}^{(1)}(\kappa_jb)}{H_{|\ell|}^{(1)}(\kappa_ja)},\qquad \ell\in\mathbb Z.
\tag{C1}
\]
Let $\gamma_a=\kappa_mJ_0'(\alpha)$ and $\gamma_b=\kappa_mJ_0'(\beta)$, both real and nonzero. Conjugation of an operator means $\overline T f=\overline{T\overline f}$.

## proof

Separation of variables in $\Delta_M+k^2$ gives Bessel's equation with effective wavenumber $\kappa_j$. The real Bessel functions have Wronskian $J_\ell Y_\ell'-J_\ell'Y_\ell=2/(\pi x)$, so $J_\ell$ and $Y_\ell$ do not vanish simultaneously on $x>0$; the denominator of (C1) is nonzero. The Wronskian follows by Abel's identity and the small-argument series stated below. Simplicity of the positive zeros of $J_0$ follows from uniqueness for its second-order ODE. Both model boundary traces of $q_0$ are zero. These statements concern the defined product metric and outgoing convention only.

# lemma lem:cylinder-all-multipliers

## statement

For all sufficiently large $R$ (depending on $k,m,\alpha,\beta$), every multiplier of
\[
A=T_{2m}-\overline T_0
\]
is nonzero. In addition, for some $c>0$ depending on these fixed parameters,
\[
|A_\ell|\ge c\,(a/b)^{|\ell|}/(1+|\ell|),\qquad \ell\in\mathbb Z.
\tag{C2}
\]
No estimate uniform as $R\to\infty$ is asserted.

## proof

Set
\[
\varepsilon=\frac{m^2}{k^2R^2-m^2},\qquad
t_0=\frac{\kappa_0}{\kappa_m}=\sqrt{1+\varepsilon},\quad
t_2=\frac{\kappa_{2m}}{\kappa_m}=\sqrt{1-3\varepsilon},
\]
and define $\tau_\ell(t)=H_\ell^{(1)}(t\beta)/H_\ell^{(1)}(t\alpha)$ for $\ell\ge0$. Thus $A_\ell=\tau_{|\ell|}(t_2)-\overline{\tau_{|\ell|}(t_0)}$.

First handle every order $\ell\ge1$ without an asymptotic exception. On $(\alpha,\beta)$, $J_0$ has one sign and is a radial Dirichlet eigenfunction of $-r^{-1}(r\partial_r)'$ with eigenvalue $1$. It is the ground state: writing a compactly supported test function as $J_0v$ and integrating its ODE gives
\[
\int_\alpha^\beta r\bigl(|(J_0v)'|^2-|J_0v|^2\bigr)dr
=\int_\alpha^\beta rJ_0^2|v'|^2dr\ge0.
\]
Density extends the lower bound to $H_0^1(\alpha,\beta)$, while $J_0$ attains it. The first radial Dirichlet eigenvalue in order $\ell$ is consequently at least $1+\ell^2/\beta^2$, by the extra potential $\ell^2/r^2$.

The imaginary part of the transfer is
\[
B_\ell(t):=\operatorname{Im}\tau_\ell(t)
=\frac{J_\ell(t\alpha)Y_\ell(t\beta)-Y_\ell(t\alpha)J_\ell(t\beta)}{|H_\ell^{(1)}(t\alpha)|^2}.
\tag{C3}
\]
The numerator vanishes exactly when $t^2$ is a radial Dirichlet eigenvalue on $(\alpha,\beta)$ in order $\ell$: its associated solution has a nonzero derivative at $\alpha$ by the Wronskian. For $\ell\ge1$, the small-$t$ leading terms give the positive numerator
\[
\frac1{\pi\ell}\bigl((\beta/\alpha)^\ell-(\alpha/\beta)^\ell\bigr)+o(1).
\]
It follows by continuity and the absence of zeros that $B_\ell(t)>0$ below the first radial eigenvalue. Choose $0<\varepsilon<\min(1/3,1/(2\beta^2))$. Both $t_0^2$ and $t_2^2$ are below $1+\ell^2/\beta^2$ for every $\ell\ge1$. Therefore
\[
\operatorname{Im}A_\ell=B_\ell(t_2)+B_\ell(t_0)>0,\qquad \ell\ge1.
\tag{C4}
\]

For $\ell=0$, $\tau_0(1)$ is real because both $J_0(\alpha)$ and $J_0(\beta)$ vanish. Moreover $B_0'(1)\ne0$. Here is a direct justification of simplicity in the parameter, not just simplicity of the zeros of $J_0$. Normalize the real radial solution $f_t$ by $f_t(\alpha)=0$, $f_t'(\alpha)=1$. It satisfies
\[
(rf_t')'+t^2rf_t=0,\qquad
f_t(\beta)=\frac{\pi\alpha}{2}\bigl[J_0(t\alpha)Y_0(t\beta)-Y_0(t\alpha)J_0(t\beta)\bigr].
\]
Differentiate in $t$ and use the Lagrange identity at $t=1$, where $f_1(\beta)=0$:
\[
-\beta f_1'(\beta)\,\partial_t f_t(\beta)|_{t=1}
=-2\int_\alpha^\beta r f_1(r)^2dr.
\]
The integral and $f_1'(\beta)$ are nonzero. Hence the determinant in (C3) has nonzero derivative, proving $B_0'(1)\ne0$. Taylor expansion now gives
\[
A_0=-\varepsilon\bigl[2\operatorname{Re}\tau_0'(1)+i\operatorname{Im}\tau_0'(1)\bigr]+O(\varepsilon^2)\ne0
\tag{C5}
\]
for all sufficiently small positive $\varepsilon$.

For completeness, we derive a uniform large-order bound instead of inferring an inverse estimate from nonvanishing. The external formulas used here are the following exact statements from the [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/10.8), `paper_id=NIST_DLMF_Chapter10`, `theorem_id=10.2.1, 10.2.2, 10.2.3, 10.8.1`, `arXiv id=not applicable`. For integer $n\ge0$ and real $x>0$,
\[
J_n(x)=(x/2)^n\sum_{j=0}^\infty\frac{(-x^2/4)^j}{j!(n+j)!},
\tag{C6}
\]
\[
\begin{split}
Y_n(x)={}&-\frac{(x/2)^{-n}}\pi\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}(x^2/4)^j
+\frac2\pi\log(x/2)J_n(x)\\
&-\frac{(x/2)^n}\pi\sum_{j=0}^\infty
\frac{[\psi(j+1)+\psi(n+j+1)](-x^2/4)^j}{j!(n+j)!}.
\end{split}
\tag{C7}
\]
The empty finite sum is zero. Here $\psi=\Gamma'/\Gamma$, with $\psi(n+1)=\sum_{j=1}^n1/j-\gamma$. These are the first and second real Bessel solutions of $x^2y''+xy'+(x^2-n^2)y=0$, and $H_n^{(1)}=J_n+iY_n$. The second-kind definition is the limit of $(\cos(\pi\nu)J_\nu-J_{-\nu})/\sin(\pi\nu)$ at $\nu=n$. Expanding the defining series in this limit gives (C7); hence its meaning and logarithm branch agree with the positive-real outgoing solution here. The useful information is this local Frobenius expansion, not any general assertion about inverse scattering.

For $x$ in a fixed positive compact interval, (C6) gives
\[
J_n(x)=\frac{(x/2)^n}{n!}\bigl(1+O(n^{-1})\bigr).
\]
In the finite sum of (C7), divide by $(n-1)!$. Its first two terms are $1+x^2/[4(n-1)]$. The remaining terms are $O(n^{-2})$ uniformly in that interval. Indeed, with $C$ bounding $x^2/4$, the terms with $2\le j\le n/2$ sum to at most $\sum_{j\ge2}(2C/n)^j/j!=O(n^{-2})$. For $j>n/2$, the factorial ratio $(n-j-1)!/(n-1)!$ is at most $1$, and the bound $\sum_{j>n/2}C^j/j!$ is smaller than every inverse power of $n$. The two remaining terms of (C7), relative to $(n-1)!(2/x)^n$, are bounded by a constant times
\[
\frac{C_1^n(1+\log(n+1))}{n!(n-1)!}.
\]
For the infinite sum this follows from $n!/(n+j)!\le1$, the factorial $j!$, and $|\psi(j+1)|+|\psi(n+j+1)|\le C_2[1+\log(n+1)+j]$. The logarithmic term is covered by the same bound. Thus
\[
Y_n(x)=-\frac{(n-1)!}{\pi}(2/x)^n
\left(1+\frac{x^2}{4(n-1)}+O(n^{-2})\right).
\tag{C8}
\]
The $J_n/Y_n$ ratio is factorially small. Taking the quotient at $x=t\beta$ and $x=t\alpha$ in the Hankel ratio consequently yields, uniformly for $t$ in a fixed positive compact interval,
\[
\tau_n(t)=(\alpha/\beta)^n\left(1+\frac{t^2(\beta^2-\alpha^2)}{4n}+O(n^{-2})\right)
+i\,o\bigl((\alpha/\beta)^n n^{-N}\bigr)
\tag{C9}
\]
for every fixed $N$. In particular, for the fixed positive $\varepsilon$ already chosen,
\[
A_n=(\alpha/\beta)^n
\left(-\frac{\varepsilon(\beta^2-\alpha^2)}n+O(n^{-2})\right).
\tag{C10}
\]
This gives (C2) for all sufficiently large $n$. Equations (C4)--(C5) and a minimum over the finitely many remaining orders give it for every order, including negative orders by (C1). The constants may deteriorate as $\varepsilon\downarrow0$.

# lemma lem:cylinder-real-shape-equation

## statement

Let $P=p|_{r=b}-T_0(p|_{r=a})$. There are real functions $h_a(\theta,\phi)$ and $h_b(\theta,\phi)$, with only longitudinal Fourier modes $\pm m$ and entire $2\pi$-periodic dependence on the complexified variable $\theta$, satisfying the exact first-variation trace equations for the illumination $q_t=q_0+t(p-q_0)$ and the two radial graph boundaries $r=a+th_a$, $r=b+th_b$. Equivalently, there is a common outgoing first scattered variation $w_1$, containing only longitudinal modes $0$ and $2m$, such that
\[
p+w_1=-e^{im\phi}\gamma_a h_a\quad(r=a),\qquad
p+w_1=-e^{im\phi}\gamma_b h_b\quad(r=b).
\tag{C11}
\]
The boundary value $-q_0$ in $\partial_tq_t$ vanishes on both reference surfaces, so (C11) is the full first shape boundary equation.

## proof

Write $h_a=h(\theta)e^{im\phi}+\overline{h(\theta)}e^{-im\phi}$ on real angles. After solving the inner trace equation for $w_1$, the outer one becomes
\[
P-T(\gamma_ae^{im\phi}h_a)=-\gamma_be^{im\phi}h_b.
\]
Dividing by $e^{im\phi}$, its being real is equivalent, by its two longitudinal coefficients, to
\[
(T_{2m}-\overline T_0)(\gamma_a h)=-\overline P.
\tag{C12}
\]
This also follows by directly comparing the coefficients of $e^{im\phi}$ and $e^{-im\phi}$, so no independent reality equation has been discarded.

The Fourier expansion of the plane wave is
\[
p(r,\theta)=\sum_{\ell\in\mathbb Z}i^\ell J_\ell(kr)e^{i\ell\theta}.
\tag{C13}
\]
For specificity this identity follows by multiplying the two exponential series in $\exp[(ikr/2)(e^{i\theta}+e^{-i\theta})]$ and collecting Fourier coefficients; thus it needs no additional external theorem. Formula (C6) gives a bound $C C_0^{|\ell|}/|\ell|!$ for the coefficients of each fixed-radius trace. The multipliers $\tau_{0,\ell}$ are bounded, as follows from (C9) and finitely many remaining orders. The same factorial bound therefore holds for $P_\ell$ and for the coefficients of $\overline P$.

Set
\[
h_\ell=-\frac{(\overline P)_\ell}{\gamma_a A_\ell}.
\tag{C14}
\]
Using (C2), these satisfy $|h_\ell|\le C(1+|\ell|)C_3^{|\ell|}/|\ell|!$. The full Fourier series and every derivative converge uniformly in every fixed complex strip $|\operatorname{Im}\theta|\le L$. Hence $h$ has the asserted entire periodic extension and solves (C12) exactly, with no truncation. This defines a real $h_a$ on real angles. The preceding outer identity defines a real $h_b$; its coefficients satisfy the same kind of bound because the transfer multipliers are bounded and $\gamma_b\ne0$.

The common scattered variation is the outgoing separated solution with inner trace $-p-e^{im\phi}\gamma_ah_a$. Its only longitudinal modes are $0$ and $2m$, and its transverse series converges smoothly on compact exterior sets, including the inner boundary. For example the Hankel ratios to a radius $r\ge a$ behave as $(a/r)^{|\ell|}(1+O(|\ell|^{-1}))$ on fixed radial compact sets. Differentiation introduces polynomial factors, which the factorial boundary decay absorbs. At infinity the same series defines the usual transverse outgoing solution in these two propagating modes. This proves (C11).

# theorem thm:cylinder-first-variation

## statement

For the flat product model in Definition def:cylinder-model and every fixed $k>0$ and integer $m\ge1$, sufficiently large $R$ gives an exact real analytic first-order deformation of both concentric model boundaries that preserves equality of their scattered variations while the auxiliary incident field $e^{im\phi}J_0(\kappa_mr)$ is perturbed toward the coefficient-one transverse plane wave $e^{ikr\cos\theta}$. The construction solves every transverse Fourier mode, and the coupled transfer inverse satisfies (C2). This is solely a first-variation theorem for the flat periodic product model: it does not assert a nonlinear family, a three-dimensional Euclidean torus transfer estimate, or either alternative of the original obstacle problem.

## proof

Lemma lem:cylinder-all-multipliers supplies nonvanishing and the required infinite-tail inverse estimate. Lemma lem:cylinder-real-shape-equation constructs the convergent real boundary velocities and their common outgoing first scattered variation. These establish exactly the stated first-order assertion. The ambient manifold, radiation condition and linearization are those in the definition; no substitution for the original terminal assumptions is made.
