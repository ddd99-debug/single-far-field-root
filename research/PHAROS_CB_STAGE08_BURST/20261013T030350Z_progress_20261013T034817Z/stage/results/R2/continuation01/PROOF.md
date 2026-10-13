# R2 continuation01: all-angle coefficient and whole-wall reconstruction

Exposed nonauthor advice, not a native verdict or accepted fact. The original R2 body remains untouched. The latest direct human override and both named control records were actually read; the old 03:33:50 stop is cancelled without a replacement wallclock. Same Stage08/main/Goal/account/model. No submission, descendants or mathematical computation.

## 1. Independent starting identities (saved before reopening B1 final coefficients)

Use the periodic wall-adapted smooth frame along the exposed closed curve. Let alpha=p*pi/q in (0,pi), gcd(p,q)=1, h=1-rho, rho=kappa.y, J=partial_theta and D=partial_s-tau J. The actual-side smooth common jet satisfies, degree by degree,

\[
\Delta=\Delta_y-h^{-1}\kappa\cdot\nabla_y+h^{-2}D^2+h^{-3}(D\rho)D.
\tag{1.1}
\]

This is a finite jet identity obtained from the true common-fluid side; no field in material is used. Write P_n=A H_n, H_n=r^n sin(n theta), q|n, with n the least degree nonidentically zero on the closed curve. Pointwise vanishing order may rise. Both complete wall graphs are retained in every lower-order recurrence.

If q=2r, the only term at excess 2j with A^(2j) is

\[
P_{n+2j}|_{A^{(2j)}}=a_j r^{2j}H_n,
\qquad a_j=\frac{(-1)^j}{4^j j!(n+1)_j}.
\tag{1.2}
\]

Indeed Delta_y(r^{2j}H_n)=4j(n+j)r^{2j-2}H_n. All factors causing positive extra transverse degree lower the maximum derivative order, and each polynomial in (1.2) vanishes on both rays. The degree-n+q compatibility therefore has zero A^(q) coefficient for even q. For every q its order is at most q-1.

The next coefficient must be derived with the full angular Dirichlet inverses: simply replacing every D by d_s gives an incorrect even-q subprincipal term. With G_j=partial_theta^2+(n+2j)^2, the A^(2j-1) coefficient T_j(theta) in P_(n+2j) obeys

\[
G_j T_j=-T_{j-1}+2n\tau a_{j-1}\cos(n\theta),\qquad
T_j(0)=T_j(\alpha)=0,
\tag{1.3}
\]

for 1<=j<r, with T_0=0. Here derivatives of tau multiply at most A^(2j-2), so (1.3) isolates the exact requested coefficient. At j=r only its resonant source pairing survives. Odd q needs one transverse degree of geometric or wall insertion in addition to these principal chains; that calculation follows below.

The first actual wall-density contribution of a later resonant origin B H_(n+q), with leading A H_n, remains

\[
\operatorname{Im}(\bar Q\,\partial_t Q)|_{\bar A B}
=nq(n+q)\operatorname{Im}(\bar A B)t^{2n+q-3}.
\tag{1.4}
\]

This is only the term involving that new origin. It prevents identifying leading-phase locking with flatness of the whole source current.

## 2. Independent all-q highest coefficients

Normalization: m=n+q, epsilon=(-1)^p, and

\[
\mathcal L_n A=\int_0^\alpha\sin(m\theta)F_{m-2}(\theta)\,d\theta
-m(B_{1m}-\cos(m\alpha)B_{2m}).
\tag{2.1}
\]

The calculations in this section were saved before reopening the final all-q coefficient section of B1. They start from section1 and elementary integration by parts, with no symbolic script.

### 2.1 Even q=2r

Set delta_j=m^2-(n+2j)^2=4(r-j)(n+r+j). Pair (1.3) against psi=sin(m theta). For j<r the zero endpoint values give

\[
I_j=\frac{I_{j-1}-2n\tau a_{j-1}H}{\delta_j},\quad I_0=0,
\qquad H=\int_0^\alpha\sin(m\theta)\cos(n\theta)d\theta
=\frac{m}{2r(n+r)}.
\tag{2.2}
\]

The last equality uses p odd (forced by gcd(p,2r)=1). The final resonant coefficient is therefore

\[
[\partial_s^{2r-1}]\mathcal L_n
=2n\tau H\sum_{j=0}^{r-1}
\frac{a_j}{\prod_{l=j+1}^{r-1}\delta_l}
=\boxed{\frac{(-1)^{r-1}n(n+2r)}{4^{r-1}(n+1)_{2r-1}}\tau}.
\tag{2.3}
\]

Empty products equal one. To verify the finite sum, express its j-th denominator as
4^(r-1) j!(r-1-j)!(n+1)_j (n+r+j+1)_(r-1-j). Then

\[
\sum_{j=0}^{r-1}\frac{a_j}{\prod_{l=j+1}^{r-1}\delta_l}
=\frac{(-1)^{r-1}r}{4^{r-1}(n+1)_{r-1}(n+r+1)_{r-1}}.
\tag{2.4}
\]

The only finite-sum identity used is
sum_{j=0}^N (-1)^j binom(N,j)(a)_j/(c)_j=(c-a)_N/(c)_N.
It follows by expanding (1-t)^N against t^(a-1)(1-t)^(c-a-1) when c>a>0, evaluating the resulting beta integrals, and then clearing denominators to obtain a polynomial identity for all parameters where the original rational expression is defined. Here c=n+1>0, so every actual denominator is nonzero. No asymptotic or convergence argument enters.

### 2.2 Odd q=2r+1

Use W=h^(1/2)U solely on the smooth jet. Its transverse drift vanishes exactly. The transformed operator has principal longitudinal part h^(-2)D^2, first-order term 2(D rho)h^(-3)D, and real zeroth-order terms. The latter two terms cannot contribute A^(2r) at excess 2r+1: their degree/derivative deficit is too large. Keeping every term with sufficient degree leaves the flat longitudinal chain plus exactly one 2rho insertion, and the wall quadratic coefficients b_i=f_i,2.

Let V_j(theta) be the A^(2j) coefficient of W_(n+2j+1) on the unit circle. Then

\[
(\partial_\theta^2+(n+2j+1)^2)V_j
=-V_{j-1}-2a_{j-1}(\kappa_1\cos\theta+\kappa_2\sin\theta)\sin(n\theta),
\tag{2.5}
\]

for j>=1, with V_0 harmonic of frequency n+1, and

\[
V_j(0)=-nb_1a_j,\qquad V_j(\alpha)=-n\cos(n\alpha)b_2a_j.
\tag{2.6}
\]

Terms containing higher wall coefficients cannot carry A^(2j) at this degree. Multiplication back by h^(-1/2) changes the intermediate representatives, but at the final obstruction changes only already-zero lower-degree equations. Thus the residual normalization (2.1) is preserved.

Put b=b_1-epsilon b_2, delta_j=m^2-(n+2j+1)^2=4(r-j)(n+r+j+1), and

\[
K=\int_0^\alpha\sin(m\theta)(\kappa_1\cos\theta+\kappa_2\sin\theta)\sin(n\theta)d\theta.
\]

Green's formula gives I_0=-mn b/delta_0 and
I_j=(I_(j-1)+2a_(j-1)K-mn b a_j)/delta_j for 1<=j<r.
At j=r the residual is -I_(r-1)-2a_(r-1)K+mn b a_r. The required sums are

\[
\sum_{j=0}^r\frac{a_j}{\prod_{l=j}^{r-1}\delta_l}
=\frac{(-1)^r}{4^r(n+1)_{2r}},
\tag{2.7}
\]

\[
\sum_{j=0}^{r-1}\frac{a_j}{\prod_{l=j+1}^{r-1}\delta_l}
=\frac{(-1)^{r-1}r(r+1)}{2\,4^{r-1}(n+1)_{r-1}(n+r+2)_{r-1}}.
\tag{2.8}
\]

They follow from exactly the same finite identity proved after (2.4). Direct sine/cosine integration gives

\[
K=-\frac{mn[\epsilon\kappa_1\sin\alpha+\kappa_2(1-\epsilon\cos\alpha)]}
{8r(r+1)(n+r)(n+r+1)}.
\tag{2.9}
\]

Combining (2.7)--(2.9), the result is

\[
\boxed{[\partial_s^{2r}]\mathcal L_n=
\frac{(-1)^r n(n+2r+1)}{4^r(n+1)_{2r}}
\left[b_1-\epsilon b_2-
\frac{\epsilon\kappa_1\sin\alpha+\kappa_2(1-\epsilon\cos\alpha)}2\right].}
\tag{2.10}
\]

Thus all actual geometric degeneracies remain visible: in even denominator the leading coefficient vanishes where tau does; in odd denominator it vanishes where the bracket does. None may be divided out at its zeros. The coefficient of the next actual lower derivative, A^(q-2), is not asserted in this section; the preceding independent subprincipal calculation means the coefficient immediately below the nominal even-q A^(q) term.
