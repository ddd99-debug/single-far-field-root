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

## 3. The next actual coefficient, including the derivative needed by Liouville's formula

After saving section2, B1's complete final sections were reopened. Its two highest-coefficient formulas agree exactly with (2.3) and (2.10), including the residual normalization. B1 does not print a closed general formula for c_(q-2). The following independent extension supplies a finite explicit formula for that coefficient, and a closed formula for every odd q when tau=0. This is new candidate work in this continuation, not a claim of additional native review.

All functions in the next recurrences are angular restrictions of homogeneous polynomials. Write J=partial_theta, theta_1=0, theta_2=alpha,
rho=kappa_1 cos(theta)+kappa_2 sin(theta), and
beta=(kappa_1'-tau kappa_2)cos(theta)+(kappa_2'+tau kappa_1)sin(theta).
Set E_j=a_j sin(n theta), a_j as in (1.2), and E_j=0 for j<0.
Define Q_0=0 and, at each nonresonant even degree,

\[
G_jQ_j=-Q_{j-1}+2JE_{j-1},\quad Q_j(0)=Q_j(\alpha)=0,
\qquad G_j=J^2+(n+2j)^2.
\tag{3.1}
\]

Thus tau Q_j is precisely the coefficient of A^(2j-1) at degree n+2j.
Define V_-1=0 and

\[
\widetilde G_jV_j=-V_{j-1}-2\rho E_{j-1},\qquad
V_j(\theta_i)=-b_i JE_j(\theta_i),
\quad \widetilde G_j=J^2+(n+2j+1)^2.
\tag{3.2}
\]

For j=0 the source is zero. In particular
V_0=-n b_1 cos((n+1)theta)+n(b_1 cos(alpha)-b_2)sin((n+1)theta)/sin(alpha).
These inverses are elementary and unique before the first resonance: solve the polynomial Poisson equation and the two endpoint values. No infinite-dimensional inverse estimate is used.

### 3.1 Odd q=2r+1, arbitrary twist

Let Z_0=0. For 1<=j<r determine Z_j from

\[
\begin{split}
\widetilde G_jZ_j={}&-Z_{j-1}-2\partial_sV_{j-1}+2\tau JV_{j-1}
-2\rho\tau Q_{j-1}+4\tau\rho JE_{j-1}-2\beta E_{j-1},\\
Z_j(\theta_i)={}&-b_i\tau JQ_j(\theta_i).
\end{split}\tag{3.3}
\]

Here Q_j is available for j<=r, because n+2r is still nonresonant. Denote the right side of (3.3) at j=r by F_sub and the two displayed endpoint values at j=r by B_sub,i. Then the COMPLETE coefficient immediately below (2.10) is

\[
c_{q-2}=\int_0^\alpha\sin(m\theta)F_{\rm sub}\,d\theta
-m(B_{{\rm sub},1}-\cos(m\alpha)B_{{\rm sub},2}).
\tag{3.4}
\]

This is an explicit finite formula with r-1 inversions, not an unspecified lower load. To prove it, write the transformed degree-(n+2j-1) section as V_(j-1) A^(2j-2)+Z_(j-1) A^(2j-3)+lower derivatives. In -D^2 its order-(2j-1) coefficient is -Z_(j-1)-2 V_(j-1)'+2tau J V_(j-1). The term -2rho D^2 acting on the earlier even section contributes -2rho tau Q_(j-1)+4tau rho J E_(j-1), and -2beta D contributes -2beta E_(j-1). Every omitted operator term has strictly insufficient derivative degree. In the wall substitution only b_i times the subprincipal even coefficient has this derivative degree. This proves (3.3)--(3.4), including all curvature-derivative and twist terms.

### 3.2 A closed odd-q formula when tau=0

This subsection has the ADDITIONAL geometric hypothesis tau identically zero along the loop, not merely at one point. Put

\[
\begin{gathered}
C_0=\frac{(-1)^r n(n+q)}{4^r(n+1)_{2r}},\quad
b=b_1-\epsilon b_2,\quad
g=\epsilon\sin\alpha\,\kappa_1+(1-\epsilon\cos\alpha)\kappa_2,\quad P=b-g/2,\\
R_r=2r-1-\frac{2(r-1)(n+r+2)}3.
\end{gathered}
\]

Then the highest TWO coefficients are

\[
\boxed{c_{2r}=C_0P,\qquad
c_{2r-1}=C_0\left[-2r(n+r)b'-\frac{R_r}{2}g'\right].}
\tag{3.5}
\]

Proof with all insertion positions retained: a quadratic wall insertion at level n+2j+1 is differentiated another 2(r-j) times before the last residual. Its principal weight is
w_j=a_j/product_(l=j)^(r-1) delta_l from (2.7). Hence its b' coefficient is mn sum 2(r-j)w_j. Applying the finite identity after (2.4), or differentiating its finite polynomial in the summation variable, gives
sum j w_j=r(n+r+1)sum w_j. The wall contribution is therefore -2r(n+r) times its principal b coefficient.

For curvature, the insertion is the entire divergence expression
-2rho partial_s^2-2rho' partial_s. It is followed by 2(r-1-j) derivatives. Its g' coefficient is consequently weighted by 2r-1-2j relative to its g coefficient. For the curvature weights v_j from (2.8),
sum j v_j=(r-1)(n+r+2)sum v_j/3. This gives R_r. The derivative-weight identities can also be obtained by replacing j binom(N,j) with N binom(N-1,j-1) and applying the same proved finite sum; no analytic hypergeometric result is required.

If P is nowhere zero on the closed loop, c_(2r) is the actual top coefficient and

\[
\boxed{\int_0^L\frac{c_{2r-1}}{c_{2r}}\,ds
=-\frac{q(2n+q)}6\int_0^L\frac{g'}P\,ds.}
\tag{3.6}
\]

Indeed b'=P'+g'/2, integral P'/P=0, and
r(n+r)+R_r/2=q(2n+q)/6. This explicitly computes the determinant of the regular monodromy:

\[
\det M_n=\exp\left(\frac{q(2n+q)}6\int_0^L\frac{g'}P\,ds\right).
\tag{3.7}
\]

This determinant alone does not bound the fixed space across all n. For q>=5 it does not even prevent two fixed vectors at one n. For q=3 its nonunit value excludes two independent leading profiles at that same degree, while a later degree may still carry the second phase. The q=3 planar check gives the accepted drift period (2n+3) integral delta'/(K-delta), with the conventions g=-epsilon sin(alpha)K and P=epsilon sin(alpha)(K-delta)/2.

### 3.3 Even q=2r: the complete next coefficient

Set R_0=0. For 1<=j<r define R_j by

\[
\begin{split}
G_jR_j={}&-R_{j-1}-2\tau'Q_{j-1}+2\tau^2JQ_{j-1}
+\tau'JE_{j-1}-\tau^2J^2E_{j-1}\\
&-2\rho V_{j-2}-3\rho^2E_{j-2}
-(k^2+|\kappa|^2/4)E_{j-1},\\
R_j(\theta_i)={}&-b_iJV_{j-1}(\theta_i)-f_{i,3}JE_{j-1}(\theta_i).
\end{split}\tag{3.8}
\]

Here V_j from (3.2) is available through j=r-1. Let F_sub and B_sub,i be the right side and endpoints of (3.8) at j=r. The same final pairing (3.4) gives c_(2r-2). All indices below zero denote zero.

To verify completeness, the only longitudinal metric insertions with the needed derivative order are 1, 2rho and 3rho^2 in h^(-2)D^2. Differentiating the earlier tau Q coefficient gives the -2tau'Q term. The constant potential is k^2+|kappa|^2/4; its higher transverse terms, and 2beta h^(-3)D, have insufficient derivative degree here. On the walls the possible quadratic shift of E_(j-1) contributes zero: its second Cartesian derivative in w_i is E_(j-1)''+(n+2j-2)E_(j-1), which is zero at both endpoint rays. The b_i and f_i,3 terms displayed in (3.8) are all the remaining terms of sufficient degree. Higher wall coefficients remain present in lower coefficients of the full operator; none is discarded from its equation.

As an exact low-order check, q=2 gives

\[
\mathcal L_n A=\frac{n(n+2)}{2(n+1)}
\big[2\tau A'+\tau'A+2(n+1)(f_{1,3}+f_{2,3})A\big].
\tag{3.9}
\]

The curvature and b_1 b_2 terms cancel, as does the k^2 term. This follows directly from (3.8), not from deleting them beforehand.

For every even q, the tau' portion of c_(q-2) is also explicit. If C_tau=(-1)^(r-1)n(n+2r)/[4^(r-1)(n+1)_(2r-1)], it is

\[
C_\tau\,[2r-3/2-(r-1)(n+r+1)]\,\tau'.
\tag{3.10}
\]

Each twist insertion carries 2tau J partial_s+tau'J. Its remaining principal differentiations give the weight 1+4(r-1-j) for tau' against weight 2 for tau. The sum (2.4) has mean index (r-1)(n+r+1)/2, proving (3.10). The tau^2 contribution is zero: reflection theta -> alpha-theta assigns opposite parities to the final resonant sine and the entire pure-tau^2 source, including every intermediate Dirichlet inversion. The constant k^2 and |kappa|^2/4 insertion likewise has zero residual. Formula (3.8) retains the actual quadratic geometric and cubic-wall contributions without asserting that they vanish.
