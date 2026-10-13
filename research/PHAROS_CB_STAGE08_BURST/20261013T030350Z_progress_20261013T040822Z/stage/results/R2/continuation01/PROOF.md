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

## 4. Complete regular and singular periodic consumer

Let L_n=sum_(j=0)^d c_j(s)partial_s^j be the FULL first-resonance operator, computed by finite PDE and both-wall elimination, including coefficients below those isolated above. All c_j are real smooth periodic functions. Remove only identically zero top coefficients.

If d>=1 and c_d is nowhere zero, set Y=(A,A',...,A^(d-1))^T. Then L_n A=0 is equivalent on the entire loop to Y'=B_nY, where the upper adjacent diagonal of B_n is one and its last row is -(c_0,...,c_(d-1))/c_d. A fundamental matrix Phi_n with Phi_n(0)=I exists by the uniformly convergent iterated-integral series for this smooth finite matrix. Solving the inverse matrix equation makes it invertible. Its monodromy M_n=Phi_n(L) gives an exact real-linear identification

\[
\ker_{C^\infty_{\rm per}}L_n\simeq\ker_{\mathbb R^d}(M_n-I),\qquad
\det M_n=\exp\left(-\int_0^L\frac{c_{d-1}}{c_d}\,ds\right).
\tag{4.1}
\]

A fixed initial vector produces a periodic solution because uniqueness identifies the shifted solution with the original one; all higher derivatives are then periodic by the equation. Differentiating the determinant gives the second identity. For d=1, a nonzero periodic solution exists exactly when integral c_0/c_1=0, and every complex amplitude is a constant complex multiple of one nonvanishing real amplitude. For d>=2 the determinant alone is not the fixed-space condition.

If c_d has zeros, the division used in (4.1) is confined to each open regular component. The general kernel means the smooth periodic functions satisfying the UNDIVIDED differential identity at every s. Their complete matching jets at every singular point must agree with one smooth function, and all subsequent transverse equations must still hold for an actual field. No finiteness, isolation or finite order of the zero set is available for arbitrary smooth geometry. Thus a finite collection of transfer matrices is not asserted. If d=0, retain c_0 A=0; if L_n is identically zero, this first equation permits all smooth periodic A. For d=0 with zero set having empty interior, its smooth kernel is zero, since a nonzero smooth A is nonzero on an open interval. This last observation does not dispose of zero sets with intervals.

The periodic wall frame is essential for the interpretation of (4.1). Under a normal-frame rotation chi(s), the connection becomes tau+chi', while the angular variable changes by theta_old=theta_new+chi. Choosing chi'=-tau generally produces a NONPERIODIC frame. In a finite transported state Y_new=G(s)Y_old, monodromy and required endpoint relation both change:

\[
M_{\rm new}=G(L)M_{\rm old}G(0)^{-1},\qquad
Y_{\rm new}(L)=G(L)G(0)^{-1}Y_{\rm new}(0).
\tag{4.2}
\]

Hence the physical fixed-space condition is unchanged. An additional requirement exp(i n integral tau)=1 would double-count the coordinate transition.

Now let V be the real span of the two actual components Re U and Im U in a true-fluid neighborhood. Its dimension is two: a nonzero real combination has a nonzero sinusoidal incident part on the ray x=rd and an O(r^-1) scattered remainder. If it vanished on an open fluid set, interior continuation in the connected own exterior would contradict a sequence of radii on that ray. This is the original single measured incidence, decomposed into real components, not new incident data.

Filter V by V_j={v: every transverse coefficient of degree <j vanishes identically along the ENTIRE closed curve}. At any first degree n, both ray traces and the harmonic leading PDE imply q|n and P_n=A H_n. The finite-boundary-order argument in Appendix A forbids a nonzero element flat in every transverse degree along the curve. Since V is finite dimensional, V_j eventually becomes zero. Its leading-section maps are injective on the successive quotients, and give

\[
2=\sum_n\dim(V_n/V_{n+1})
\leq\sum_{n\in q\mathbb N}\dim_{\mathbb R}\ker_{C^\infty_{\rm per}}L_n.
\tag{4.3}
\]

This includes the singular kernels just specified. If the two leading real profiles at one degree are dependent, a CONSTANT real combination removes that degree and may reveal a later one. Pointwise ratios do not provide this cancellation. A proved upper bound one for the complete right side would exclude the actual pair; regularity or one-dimensionality at only one degree does not give it.

Nor may later resonant amplitudes be replaced by homogeneous solutions. In a regular companion formulation Y'=BY+f, the phase determinant matrix W=Im(conj(Y)Y^T) satisfies

\[
W'=BW+WB^T+\operatorname{Im}(\bar fY^T+\bar Yf^T).
\tag{4.4}
\]

For an order-two scalar equation c_2 A''+c_1A'+c_0A=F this reduces to

\[
[\operatorname{Im}(\bar A A')]'=-\frac{c_1}{c_2}\operatorname{Im}(\bar A A')
+\frac{\operatorname{Im}(\bar A F)}{c_2}.
\tag{4.5}
\]

These are product-rule identities. A higher origin B generally has a forcing assembled from earlier complete sections. Only the newly leading degree of a real linear combination whose ENTIRE lower jet vanished has a homogeneous leading equation. Formulas (4.4)--(4.5) retain the distinction needed for the physical consumer.

## 5. Full reconstruction of B2's original-source rank and current

Here Q denotes the actual normal density partial_nu U on one COMPLETE original wall Gamma; the capital letter avoids confusing it with the angle denominator q. The normal points from material into its own connected fluid exterior. For every phase theta, w_theta=Im(e^(-i theta)U) is nontrivial on every open subset of that fluid, by the incident-ray argument in section4.

In the actual fluid collar t>=0, the real Helmholtz equation is

\[
U_{tt}+H_tU_t+\Delta_{\Gamma_t}U+k^2U=0,
\qquad U|_{t=0}=0,\quad U_t|_{t=0}=Q.
\tag{5.1}
\]

If all tangential jets of Im(e^(-i theta)Q) vanished at one wall point, differentiate (5.1) in t and arbitrarily in wall coordinates. Induction on normal differentiation expresses every next normal derivative through lower normal derivatives and their tangential derivatives. The coefficient of U_tt is one. Thus the complete jet of w_theta would vanish there, contradicting Appendix A. Therefore at every wall point the complex tangential Q-jets span C over R. In particular two finite derivatives have nonzero imaginary determinant.

Using all covariant derivatives through order N, form the real 2x2 Gram matrix of (Re Q,Im Q). At each point it is positive definite for some N. Positivity persists on a neighborhood; a finite cover and increasing N make it positive definite on all of compact Gamma. Its least eigenvalue has a positive minimum. Thus for this ACTUAL field there exist N and c>0 such that

\[
\sum_{r=0}^N|\nabla_\Gamma^r\operatorname{Im}(e^{-i\theta}Q)(y)|^2\geq c
\quad\text{for all }(y,\theta)\in\Gamma\times\mathbb S^1.
\tag{5.2}
\]

No constant or order here is uniform over arbitrary obstacles or sources.

Set the intrinsic current one-form K_Q=Im(conj(Q)d_Gamma Q). It is nonflat at every original wall point, including Q=0 points. Here is the complete polynomial argument. Let P_a be the first nonzero homogeneous Taylor term of Q in real wall coordinates. If Im(conj(P_a)dP_a) is nonzero, it is already the first current term. Otherwise write P_a=A+iB. On a small open ball where A is nonzero, d(B/A)=0, and a polynomial identity gives B=cA globally. If A vanishes identically, rotate by pi/2 first. One constant phase rotation therefore makes P_a real.

By the rank-two conclusion, the imaginary part of the rotated full jet has a first nonzero homogeneous term B_b with b>a. Its first current term is

\[
A_a\,dB_b-B_b\,dA_a,qquad
\iota_{z\cdot\partial_z}(A_a\,dB_b-B_b\,dA_a)
=(b-a)A_aB_b\ne0.
\tag{5.3}
\]

This also covers a=0. The product is nonzero in the real polynomial ring. The argument uses finite Taylor expansions with remainders, not convergence. The same compactness argument gives M,c_K>0 such that sum_(r=0)^M |nabla^r K_Q|^2>=c_K on all of Gamma.

For its actual fluid interpretation, if S=dnu and H=tr S, then H_t=tr(S(I+tS)^(-1)) and partial_t H_t|_0=-|S|^2. Differentiating (5.1) gives

\[
U=tQ-\tfrac12Ht^2Q+	frac16t^3[(H^2+|S|^2-k^2)Q-\Delta_\Gamma Q]+O(t^4).
\tag{5.4}
\]

Consequently, with J_U=Im(conj(U)grad U),

\[
\operatorname{Im}(\bar U,d_yU)=t^2K_Q+O(t^3),\qquad
J_U\cdot\nu=-\tfrac13t^3\operatorname{div}_\Gamma(K_Q^\sharp)+O(t^4).
\tag{5.5}
\]

The cubic sign follows from twice the imaginary part of conj(Q) times the cubic U coefficient. The order-t^2 terms of div J_U cancel. No material-side Helmholtz field, hidden-fluid equality or sign of div K_Q has been introduced.

## 6. Whole-wall sublevel estimate, with all quantifiers and a precise consequence

For the fixed actual (D,U), there are C,epsilon_0>0 and finite integers N_0,M_0>=1 such that for EVERY real phase theta and 0<epsilon<=epsilon_0,

\[
\operatorname{area}\{|\operatorname{Im}(e^{-i\theta}Q)|\leq\epsilon\}
\leq C\epsilon^{1/N_0},\qquad
\operatorname{area}\{|K_Q|\leq\epsilon\}\leq C\epsilon^{1/M_0}.
\tag{6.1}
\]

An elementary one-dimensional proof pays the estimate. If f is real C^r on an interval and |f^(r)|>=a>0, let S={|f|<=epsilon} have measure ell>0. Choose r+1 points in its closure at the measure quantiles (j+1/2)ell/(r+1), j=0,...,r. The cumulative measure is 1-Lipschitz, so consecutive points have separation at least ell/(r+1). Their divided difference obeys

\[
|[x_0,\ldots,x_r]f|
\leq\epsilon\left(\frac{r+1}{\ell}\right)^r\frac{2^r}{r!},
\quad
[x_0,\ldots,x_r]f=\frac{f^{(r)}(\xi)}{r!}.
\]

The equality follows by subtracting the interpolation polynomial and applying Rolle's theorem r times. Therefore

\[
\operatorname{length}\{|f|\leq\epsilon\}
\leq2(r+1)(\epsilon/a)^{1/r}.
\tag{6.2}
\]

Approximation by interior quantiles handles any endpoint choices. No analyticity, monotonicity of f, or assumption on the number of components of S is needed.

At each (y,theta), (5.2) supplies a nonzero finite coordinate derivative of f_theta=Im(e^(-i theta)Q). A nonzero order-r symmetric derivative tensor is detected by some fixed direction v because its homogeneous polynomial v -> partial_v^r f_theta is not identically zero. Continuity gives a product neighborhood, a wall rectangle whose first coordinate has that direction, and a phase interval on which its modulus is bounded below. If r=0 the function is already bounded away from zero. Finitely many smaller product patches cover Gamma times the phase circle. Take N_0 to be the maximum positive order, at least one, and choose epsilon_0 below all zero-order thresholds.

For each fixed theta, integrate (6.2) on the relevant rectangles along v and use Fubini in the other wall coordinate. Their smooth area Jacobians are uniformly bounded. Summation over this finite cover and epsilon^(1/r)<=epsilon^(1/N_0) for epsilon<=1 proves the first bound. The constants do not depend on theta.

For the second bound, use nonflatness of K_Q to choose a component with a nonzero finite directional derivative in a wall chart. On each smaller patch, |K_Q|<=epsilon forces that component to have absolute value <=C_patch epsilon. The same slicing proof, with a finite cover of Gamma, proves the second estimate. Its norm is the actual smooth wall metric norm; equivalence to chart components only changes constants.

Sending epsilon to zero shows: Q lies in no fixed complex phase line on a positive-area subset, and K_Q is nonzero at almost every wall point. The source zero set itself also has area zero. These claims permit an entire exposed curve of zeros, whose surface area is zero.

One exact additional consequence is a weak inverse weight, not a source budget. Write a=1/N_0 and b=1/M_0. For 0<s<a, uniformly in theta,

\[
\int_\Gamma|\operatorname{Im}(e^{-i\theta}Q)|^{-s}\,dS
\leq |\Gamma|\epsilon_0^{-s}
+\frac{sC}{a-s}\epsilon_0^{a-s}<\infty.
\tag{6.3}
\]

The same formula holds for |K_Q| with a replaced by b and 0<s<b. To prove it, use x^(-s)=epsilon_0^(-s)+s integral_x^epsilon_0 t^(-s-1)dt on 0<x<epsilon_0 and apply (6.1) and Tonelli. The zero sets have measure zero. These small exponents and constants still depend on the entire actual field. They do not authorize division by arbitrary powers, a geometry-uniform inverse, or removal of any resonant or hidden-fluid source.

## 7. Exact original-pair bridge remaining after both complete statements

At an exposed transverse curve, equality in the genuine common-fluid quadrant makes the entire boundary gradients agree. Each gradient is Q_j nu_j on its own zero wall. Distinct real normals force both gradients and both Q_j to vanish on the curve. Consequently K_(Q_j)|_C=0 automatically. This does not contradict sections5--6: a nonflat current can vanish on a curve and be nonzero almost everywhere on the wall.

The full wall coefficient formulas make the missing phase explicit. In a wall chart (s,t), write Q~sum a_l(s)t^l, with a_l actual smooth coefficients. Then

\[
(K_Q)_t\sim\sum_{i<j}(j-i)\operatorname{Im}(\bar a_i a_j)t^{i+j-1},\qquad
(K_Q)_s\sim\sum_{i,j}\operatorname{Im}(\bar a_i a_j')t^{i+j}.
\tag{7.1}
\]

These are identities of every finite jet. For a leading A H_n and a later origin B H_(n+q), the first B-dependent part is exactly (1.4). Real metric and normal-density factors have constant leading term one and cannot alter that first B contribution. Other contributions at the same degree remain present. Later compatibility constrains B, but the first-resonance equation alone does not erase it.

The read original C055/P sections7--10 provide a legitimate LOCAL logical check: its full field on the union of the two actual local fluid sides is U=e^(iks)(xy+h), with h transversely flat and harmonic wherever either local field is physically defined. Its first wall density is e^(iks)(t+flat(t)), including the real normal factor. Thus at the edge

\[
\operatorname{Im}(\overline{\partial_tQ}\,\partial_s\partial_tQ)=k,
\qquad (K_Q)_s=k(t+\mathrm{flat})^2,\quad (K_Q)_t=0.
\tag{7.2}
\]

This is a source audit of an existing supplied local model, not a new physical counterpair or search. The model is not a bounded outgoing scattering pair and its edge is not the required closed curve. It shows only that local smooth two-wall PDE and jet identities alone do not force whole-source rank one.

The complete B1 formulas reduce general X to explicit necessary finite differential conditions for every possible leading degree, with exact regular monodromy and undivided singular matching. The complete B2 theorem reduces a sufficient source contradiction to flatness of the full two-dimensional current jet at even ONE original wall point. To connect them still requires one of the following genuinely unpaid conclusions from the complete original pair:

1. An all-degree bound sum dim_R ker_per(L_n)<=1, or a stronger full-tower restriction ruling out the two actual independent phase components even when the separate first-resonance kernels are larger.
2. A full-source relation forcing every finite mixed tangential derivative of K_Q to vanish at one original wall point.

Neither a leading phase condition, a nonunit determinant at one degree, source-current vanishing on C, nor (6.1) implies either conclusion. Equations (3.6)--(3.7) compute a new exact part of the regular consumer but leave this source bridge unpaid. Actual propagation must remain in the original connected exterior; common-field equality is only available on the unbounded common component. No formal jet is upgraded to a convergent tube, and no hidden common-fluid field or later phase origin is removed.

## Appendix A. Full finite-boundary-order proof and precise source use

The full local argument below was checked against native fact_get(f240adcc527d81d1, with_proof=true), proof section1, which was read in full in this continuation. Its lemma applies to any real nontrivial smooth one-sided Helmholtz solution with zero smooth wall trace. The planar third-angle hypotheses of that fact's MAIN STATEMENT are not used to assert this general lemma. Carrying the actual proof here pays the precise dependency; the source was read, not merely acquired. B2's Appendix A agrees with it.

First consider a real harmonic v, smooth to and zero on the graph bounding Omega={x_N>f(x')}, with f(0)=Df(0)=0 and |D^2f|<=M. Assume v is nonzero on every interior open subset. All balls below remain in this local chart. For an interior center y and X=x-y, let w=t^2-|X|^2 and define, over Omega intersect B_t(y),

\[
H_y=\int v^2w,\qquad I_y=\int|\nabla v|^2w^2,\qquad
J_y=\int(X\cdot\nabla v)^2w.
\]

Zero graph trace and the vanishing spherical weight remove the corresponding boundary terms. Integrating div(v grad(v)w^2) gives I_y=4 integral v(X.grad v)w. Integrating div(Xv^2w) and differentiating H_y give

\[
tH_y'=(N+2)H_y+I_y/2.
\tag{A.1}
\]

For the Rellich field F=|grad v|^2X-2(X.grad v)grad v, direct differentiation gives div F=(N-2)|grad v|^2. On the graph grad v=(partial_nu v)nu for the outward fluid normal, so F.nu=-(X.nu)|grad v|^2. Weighted integration yields

\[
tI_y'=(N+2)I_y+8J_y+B_y,\qquad
B_y=\int_{\partial\Omega\cap B_t(y)}(X\cdot\nu)|\nabla v|^2w^2.
\tag{A.2}
\]

The PLUS sign before B_y follows from the negative graph flux just displayed. Cauchy--Schwarz gives I_y^2<=16H_yJ_y. H_y is positive by nontriviality. Thus whenever X.nu>=0 on the relevant graph,

\[
\left(\frac{I_y}{H_y}\right)'=
\frac{B_y+8J_y}{tH_y}-\frac{I_y^2}{2tH_y^2}\geq0.
\tag{A.3}
\]

Together with (A.1) this makes log H_y convex in log t. Weighted integrals are absolutely continuous; the identities can be proved at regular radii and then integrated.

Fix A>M+1. For small r, put a=Ar^2 and y=a e_N. For graph points |x|<=r,

\[
(x-y)\cdot\nu=
\frac{x'\cdot Df(x')-f(x')+a}{\sqrt{1+|Df|^2}}\geq0,
\]

since |x'.Df-f|<=M|x'|^2/2. This gives (A.3) for this center through t=r-a. Define G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|x|^2). The pointwise positive-weight comparison
(t^2-|x-y|^2)_+<=((t+a)^2-|x|^2)_+, and the comparison with centers interchanged, imply

\[
H_y(r/4-a)\leq G(r/4),\quad
H_y(r/2+a)\geq G(r/2),\quad
H_y(r-a)\leq G(r).
\]

For completeness, on the support of the left weight |x|<=t+a, and the difference of the right untruncated weight from the left is 2ta+2a^2-2x.y>=0. Hence no false global inequality of untruncated weights is used. All three radii are ordered and positive for sufficiently small r.

Logarithmic convexity gives

\[
\log\frac{G(r/2)}{G(r/4)}\leq
\frac{\log[(1/2+Ar)/(1/4-Ar)]}{\log[(1-Ar)/(1/2+Ar)]}
\log\frac{G(r)}{G(r/2)}.
\tag{A.4}
\]

The ratio of logarithms is 1+O(Ar). On r_j=2^(-j)r_0 the nonnegative successive logarithmic ratios F_j=log(G(r_j)/G(r_(j+1))) obey F_(j+1)<=(1+CAr_j)F_j. Their multiplicative accumulation is finite because sum r_j<infinity. Hence F_j is bounded and G(r_j)>=G(r_0)exp(-C_*j). Monotonicity of G interpolates a fixed lower bound G(r)>=c r^M_* for all sufficiently small r.

If the full smooth Taylor jet of v vanished at zero, then |v(x)|<=C_l|x|^l for every finite l on the actual side, giving G(r)=O(r^(2l+N+2)) for every l. This contradicts the fixed lower power. Thus the boundary order is finite.

Finally, if w solves (Delta+k^2)w=0 in three dimensions, v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product graph domain. Smoothness and zero wall trace persist; a zero full jet of w would give a zero full jet of v. The harmonic argument applies. Interior analyticity/continuation is only used to ensure the real physical phases are nontrivial on every actual fluid open set, already paid by the original incident asymptotic. No analytic wall, extension through material, nonresonance or simple spectrum has entered.
