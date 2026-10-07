# H01-SELF-001 — arbitrary-open-set constructive approximation

## Statement

Let `\(G\subset\mathbb R^3\)` be bounded and open.  Let
`\(W:\mathbb R^3\to\mathbb C\)` be globally Lipschitz and vanish pointwise
on `\(G^c\)`.  Then `\(\operatorname{supp}W\subset\overline G\)` is compact
and

\[
W|_G\in H_0^1(G;\mathbb C).
\tag{H1}
\]

No regularity, measure-zero property, or trace theorem is assumed for
`\(\partial G\)`.

## 1. Sobolev representative and the distance estimate

Let `\(L=\operatorname{Lip}(W)\)`.  A compactly supported globally
Lipschitz complex function belongs to `\(H^1(\mathbb R^3;\mathbb C)\)`:
apply Rademacher's theorem to its real and imaginary parts.  Each weak
partial derivative is represented by the corresponding almost-everywhere
derivative and is bounded in modulus by `\(L\)`.

Put

\[
\delta(x):=\operatorname{dist}(x,G^c).
\tag{H2}
\]

The nonempty closed set `\(G^c\)` has a nearest point to every
`\(x\in G\)`.  If `\(p_x\in G^c\)` realizes the distance, then
`\(W(p_x)=0\)` and hence

\[
|W(x)|=|W(x)-W(p_x)|
\le L|x-p_x|=L\delta(x),
\qquad x\in G.
\tag{H3}
\]

Also, the triangle inequality for distance gives

\[
|\delta(x)-\delta(y)|\le |x-y|,
\tag{H4}
\]

so `\(\delta\)` is globally `\(1\)`-Lipschitz and
`\(|\nabla\delta|\le1\)` almost everywhere.

## 2. One fixed smooth cutoff

For an explicit choice, define

\[
\vartheta(t)=
\begin{cases}
0,&t\le0,\\
e^{-1/t},&t>0,
\end{cases}
\qquad
\eta(s)=\frac{\vartheta(s-1)}
{\vartheta(s-1)+\vartheta(2-s)}.
\tag{H5}
\]

The denominator is everywhere positive.  Thus
`\(\eta\in C^\infty(\mathbb R)\)`, `\(0\le\eta\le1\)`, `\(\eta=0\)` on
`\(( -\infty,1]\)`, and
`\(\eta=1\)` on `\([2,\infty)\)`.  It is constant off `\([1,2]\)`, so

\[
C_\eta:=\|\eta'\|_{L^\infty(\mathbb R)}<\infty.
\tag{H6}
\]

For `\(\varepsilon>0\)` set

\[
\chi_\varepsilon(x)=\eta(\delta(x)/\varepsilon),
\qquad
V_\varepsilon=\chi_\varepsilon W.
\tag{H7}
\]

The a.e. chain rule for a Lipschitz function composed with a `\(C^1\)`
function having bounded derivative, followed by the Sobolev product rule,
gives

\[
\nabla\chi_\varepsilon
=\frac1\varepsilon\eta'(\delta/\varepsilon)\nabla\delta,
\qquad
\nabla V_\varepsilon
=\chi_\varepsilon\nabla W+W\nabla\chi_\varepsilon
\quad\text{a.e.}
\tag{H8}
\]

These formulas apply componentwise to the complex-valued `\(W\)`.

## 3. Boundary-layer convergence in `\(H^1(\mathbb R^3)\)`

Define the strictly interior layer

\[
A_\varepsilon
=\{x\in G:0<\delta(x)<2\varepsilon\}.
\tag{H9}
\]

As `\(\varepsilon\downarrow0\)`, these measurable sets decrease and

\[
\bigcap_{\varepsilon>0}A_\varepsilon=\varnothing:
\tag{H10}
\]

every fixed `\(x\in G\)` has `\(\delta(x)>0\)` and eventually lies outside
the layer.  Since `\(G\)` is bounded, one layer has finite measure.
Continuity from above of Lebesgue measure therefore yields

\[
|A_\varepsilon|\longrightarrow0.
\tag{H11}
\]

This argument does not use `\(|\partial G|=0\)`.  Even when the boundary has
positive measure, it consists of points with `\(\delta=0\)` and is not in
the strictly interior sets `\(A_\varepsilon\)`.

The difference `\(V_\varepsilon-W\)` vanishes off `\(A_\varepsilon\)`.
The locality of weak gradients gives zero weak gradient almost everywhere
on the measurable set where this Sobolev function is zero (equivalently,
use a.e. differentiability together with the density-point theorem).  In
particular, this remains true on a positive-measure subset of
`\(\partial G\)`.  Thus all gradient integrals below may also be restricted
to `\(A_\varepsilon\)`.
By (H3), throughout that layer `\(|W|\le2L\varepsilon\)`, and hence

\[
\|V_\varepsilon-W\|_{L^2(\mathbb R^3)}^2
\le4L^2\varepsilon^2|A_\varepsilon|
\longrightarrow0.
\tag{H12}
\]

Let `\(M=\|\nabla W\|_{L^\infty}\)`, using the Euclidean norm on the
three complex weak partial derivatives.  From (H8),
`\(\nabla\chi_\varepsilon\)` is zero off
`\(\{\varepsilon<\delta<2\varepsilon\}\)` and satisfies

\[
|W\nabla\chi_\varepsilon|
\le (L\delta)\frac{C_\eta}{\varepsilon}
\le2LC_\eta.
\tag{H13}
\]

Consequently, using `\(|a+b|^2\le2|a|^2+2|b|^2\)`,

\[
\begin{aligned}
\|\nabla(V_\varepsilon-W)\|_{L^2}^2
&\le
2\int_{A_\varepsilon}|(\chi_\varepsilon-1)\nabla W|^2
+2\int_{A_\varepsilon}|W\nabla\chi_\varepsilon|^2\\
&\le
\bigl(2M^2+8L^2C_\eta^2\bigr)|A_\varepsilon|
\longrightarrow0.
\end{aligned}
\tag{H14}
\]

Equations (H12)--(H14) prove

\[
\boxed{\ \|V_\varepsilon-W\|_{H^1(\mathbb R^3)}\to0.\ }
\tag{H15}
\]

The factor `\(\delta\)` in (H3) is exactly what cancels the
`\(\varepsilon^{-1}\)` from the cutoff gradient.

## 4. The cutoff has support compactly contained in `\(G\)`

Because `\(\eta=0\)` on `\(( -\infty,1]\)`,

\[
\operatorname{supp}V_\varepsilon
\subset \operatorname{supp}W\cap\{\delta\ge\varepsilon\}.
\tag{H16}
\]

The right-hand side is a closed subset of the compact set
`\(\operatorname{supp}W\)` and every one of its points has positive distance
at least `\(\varepsilon\)` from `\(G^c\)`.  Therefore

\[
\operatorname{supp}V_\varepsilon\Subset G,
\qquad
\operatorname{dist}(\operatorname{supp}V_\varepsilon,G^c)
\ge\varepsilon.
\tag{H17}
\]

## 5. Interior mollification without a density shortcut

Fix `\(\varepsilon>0\)`.  Choose a standard nonnegative
`\(\rho\in C_c^\infty(B_1)\)` with `\(\int\rho=1\)`, and set
`\(\rho_r(x)=r^{-3}\rho(x/r)\)`.  If `\(0<r<\varepsilon/2\)`, then

\[
\Phi_{\varepsilon,r}:=\rho_r*V_\varepsilon
\in C_c^\infty(G),
\tag{H18}
\]

because convolution enlarges the support by at most `\(r\)`, while (H17)
leaves distance at least `\(\varepsilon\)` to `\(G^c\)`.

For completeness, the approximate-identity convergence used here follows
from translation continuity rather than from the conclusion being proved.
For every `\(F\in L^2(\mathbb R^3;\mathbb C)\)`,

\[
\|F(\,\cdot-h)-F\|_2\longrightarrow0
\quad(h\to0).
\tag{H19}
\]

A short proof of (H19) is as follows.  Finite linear combinations of
indicators of bounded boxes are dense in `\(L^2\)` (truncate first, then use
simple functions and approximation of finite-measure sets by finite unions
of boxes).  For a box `\(Q\)`, the squared translation difference is
`\(|(Q+h)\mathbin\triangle Q|\to0\)`.  The result follows for box-simple
functions and then for arbitrary `\(F\)` by the translation isometry and a
three-term approximation estimate.  The same proof applies componentwise to
finite complex vectors.

Minkowski's integral inequality and (H19) now give

\[
\|\rho_r*F-F\|_2
\le\int_{B_1}\rho(z)
\|F(\,\cdot-rz)-F\|_2\,dz
\longrightarrow0.
\tag{H20}
\]

Distributional differentiation commutes with convolution by
`\(\rho_r\)`, so

\[
\partial_j(\rho_r*V_\varepsilon)
=\rho_r*(\partial_jV_\varepsilon).
\tag{H21}
\]

Apply (H20) once to `\(V_\varepsilon\)` and once to each weak derivative.
This proves, for every fixed `\(\varepsilon\)`,

\[
\|\Phi_{\varepsilon,r}-V_\varepsilon\|_{H^1(\mathbb R^3)}
\longrightarrow0
\quad(r\downarrow0),
\tag{H22}
\]

with every approximant in `\(C_c^\infty(G)\)`.  No mollifier crosses
`\(G^c\)`.

## 6. Diagonal sequence

Let `\(\varepsilon_n=1/n\)`.  For each `\(n\)`, choose
`\(0<r_n<\varepsilon_n/2\)` so small that

\[
\|\Phi_{\varepsilon_n,r_n}-V_{\varepsilon_n}\|_{H^1(\mathbb R^3)}
<\frac1n.
\tag{H23}
\]

Set `\(\phi_n=\Phi_{\varepsilon_n,r_n}\in C_c^\infty(G;\mathbb C)\)`.
The triangle inequality, (H15), and (H23) give

\[
\|\phi_n-W\|_{H^1(\mathbb R^3)}
\le\frac1n+
\|V_{\varepsilon_n}-W\|_{H^1(\mathbb R^3)}
\longrightarrow0.
\tag{H24}
\]

Restriction can only decrease the integrals in the `\(H^1\)` norm, so
`\(\phi_n|_G\to W|_G\)` in `\(H^1(G;\mathbb C)\)`.  By the defining closure
of `\(C_c^\infty(G;\mathbb C)\)`, (H1) follows.  This completes
H01-SELF-001.
