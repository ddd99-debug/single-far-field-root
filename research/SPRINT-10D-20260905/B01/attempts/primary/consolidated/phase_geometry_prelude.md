# Scope and elementary spherical prerequisites

This complete scoped argument establishes a physical failure of an entire-angular regularity inference and an exact quadratic phase cancellation. It proves no nonlinear two-obstacle family or terminal alternative. It is independent of the interval-certified parameter crossing: its spherical prerequisites are supplied here directly.

# definition def:outgoing-spherical-functions

## statement

At wavenumber1 define

\[
 h_\ell(r)=(-i)^{\ell+1}\frac{e^{ir}}r
 \sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!2^m}\frac{i^m}{r^m}.
\tag{P1}
\]

Direct differentiation verifies $h_\ell''+2h_\ell'/r+(1-\ell(\ell+1)/r^2)h_\ell=0$ and $h_\ell(r)\sim(-i)^{\ell+1}e^{ir}/r$ at positive infinity. These are the outgoing spherical radial functions. Write $P_\ell$ for the Legendre polynomials, orthogonal for $d\mu/2$ with squared norm $1/(2\ell+1)$ and satisfying $|P_\ell|\leq1$ on[-1,1]. Their three-term recurrence is $(\ell+1)P_{\ell+1}=(2\ell+1)\mu P_\ell-\ell P_{\ell-1}$.

# lemma lem:normalized-hankel-estimates

## statement

For every positive r, $h_\ell(r)\ne0$. Put $d_\ell=(2\ell-1)!!$, with $d_0=1$. There are entire functions z_l such that

\[
 h_\ell(r)=-i d_\ell r^{-\ell-1}z_\ell(r),\qquad
 z_\ell(r)\longrightarrow1
\tag{P2}
\]

uniformly on every complex compact set, with convergence also of each fixed derivative. Consequently for fixed r>0

\[
 \operatorname{Re}\frac{h_\ell'(r)}{h_\ell(r)}
 =-\frac{\ell+1}{r}+o(1),\qquad
 \operatorname{Im}\frac{h_\ell'(r)}{h_\ell(r)}
 =\frac1{r^2|h_\ell(r)|^2}>0.
\tag{P3}
\]

For any fixed a>0, all sufficiently large l and all real r>=a satisfy

\[
 r\left|\frac{h_\ell(r)}{h_\ell(a)}\right|\leq2ae^a,
 \quad
 r\left|(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
 \leq\frac{2ae^a(\ell+1)}r.
\tag{P4}
\]

## proof

Reverse the finite sum in(P1), putting j=l-m. Elementary cancellation gives

\[
 z_\ell(r)=e^{ir}\sum_{j=0}^{\ell}\alpha_{\ell j}\frac{(-ir)^j}{j!},
 \qquad
 \alpha_{\ell j}=\prod_{s=0}^{j-1}\frac{2(\ell-s)}{2\ell-s}.
\]

Every alpha lies in[0,1], and for each fixed j it tends to1 as l tends to infinity. On a complex disk, the absolute exponential series dominates uniformly. Splitting off a finite initial segment and then its uniformly small tail proves convergence to $e^{ir}e^{-ir}=1$. Cauchy estimates on a slightly larger disk give convergence of derivatives. Logarithmic differentiation proves the real-part asymptotic in(P3).

The radial ODE with real coefficients shows that $r^2\operatorname{Im}(\overline h_\ell h_\ell')$ is constant for real r>0. Its outgoing asymptotic makes the constant1. A zero of h_l would contradict this flux identity. Division gives the imaginary-part formula(P3). That formula and(P2) also show that the imaginary multipliers decay faster than every inverse polynomial in l.

For large l, (P2) gives $|h_\ell(a)|\geq(d_\ell/2)a^{-\ell-1}$. The positive absolute coefficients in(P1) imply, for r>=a,

\[
 r|h_\ell(r)|\leq\sum_{m=0}^\ell
 \frac{(\ell+m)!}{m!(\ell-m)!2^m}a^{-m}
 =d_\ell a^{-\ell}\sum_{j=0}^\ell\alpha_{\ell j}\frac{a^j}{j!}
 \leq d_\ell a^{-\ell}e^a.
\]

Applying $\partial_r-i$ to a summand removes the exponential derivative and contributes the factor -(m+1)/r. Bounding it by (l+1)/r gives the second estimate after division by the same denominator. Finitely many smaller l have their usual outgoing asymptotics and need no uniform-in-l bound.

# lemma lem:entire-angular-outgoing-extension

## statement

An entire function of mu has Legendre coefficients decreasing faster than every exponential in l; conversely such coefficients define an entire function. If $f(\mu)=\sum f_\ell P_\ell(\mu)$ is entire, then

\[
 E_a f(r,\mu)=\sum_{\ell\geq0}f_\ell\frac{h_\ell(r)}{h_\ell(a)}P_\ell(\mu)
\tag{P5}
\]

is a smooth Helmholtz field for every r>0, is outgoing at infinity, and has entire angular dependence at every positive radius, with the same property for fixed radial derivatives. It is the unique outgoing field with trace f on r=a. It is holomorphic in independent variables (r,mu) on $(\mathbb C\setminus\{0\})\times\mathbb C$.

## proof

For an entire f, truncate its Taylor series to degree l-1. Cauchy's coefficient estimate on any disk of radius A>1 bounds the error on[-1,1] by a constant times A^(-l). Orthogonality removes the polynomial from its degree-l Legendre coefficient, leaving at most the factor2l+1 times that bound. Since A is arbitrary, the decay is faster than every exponential. Conversely the three-term recurrence bounds P_l by C_K^l on any complex compact set K, so such a coefficient series converges locally uniformly and is entire.

On every complex compact radial set bounded away from zero, (P1)--(P2) show that the quotient in(P5) grows at most exponentially in l, uniformly on that set. The denominator estimate is at the fixed positive radius a; the numerator bound follows from the uniform boundedness of z_l on the compact set and its positive minimum radial modulus. The same property holds for fixed radial derivatives by Cauchy's estimate on a slightly larger compact neighborhood. Faster-than-exponential decay of f_l, together with the Legendre bound, therefore gives locally uniform holomorphic convergence in both variables and smooth convergence after restriction to real punctured space. Each summand solves Helmholtz.

The estimates(P4), absolute summability of polynomially weighted coefficients and the corresponding polynomial angular derivative bounds justify the Sommerfeld limit uniformly on the real sphere. Small finitely many degrees cause no issue. The trace is f. Uniqueness follows by projecting an outgoing solution onto spherical harmonics: each radial coefficient is a multiple of h_l, and the nonzero value h_l(a) determines that multiple. The same argument applies to nonaxisymmetric outgoing differences, since all harmonics of degree l have the same radial equation.
