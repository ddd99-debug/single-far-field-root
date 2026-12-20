# A real pressure comparison with arbitrary finite pole order at a tangent sphere

HM author theorem. This is the limiting calculation for the affine test (8)–(10). The field compared to the pressure may contain an arbitrary finite outgoing multipole, and the actual driven pressure may itself have an independent distribution concentrated at the contact in its boundary data. Neither is silently discarded.

## 1. Statement

Use $k=1$, $p=e^{iz}$, $D=B_b(b e_x)$, so the origin is the negative $x$ pole on its boundary. Let $U$ be the Dirichlet total for the unit plane in the exterior of $D$, plus an outgoing Dirichlet solution with boundary value any distribution supported at the pole. Solutions with distributional values here and below are the Poisson solutions, by spherical harmonics or transposition with the outgoing Dirichlet Green kernel. Let $q=\partial_\nu U$ off the pole, $\nu$ pointing out of $D$. Let
$$
                  Y=\lambda p+v,\qquad \lambda\in\mathbb R ,
$$
where $v$ is an outgoing finite sum of multipoles centered at the origin.

**Theorem.** Outside a countable exceptional set of radii $b>0$, the law
$$
               \Im(\bar Y q)=0\quad\text{on }\partial D\setminus\{0\}
                         \tag{L1}
$$
forces $Y=0$ and $\lambda=0$. The same choice of radius works for all the orders and all pole coefficients in this statement. The pressure at the sphere is always that for the specified plane with the indicated extra pole data.

## 2. An angular independence statement

Write $t=z/b$ on the sphere. Let $Q_b(t)$ be the pressure for the plane alone. In the Legendre normalization $P_l(1)=1$ the series coefficients are
$$
 Q_b(t)=\sum_{l\ge0} (2l+1)i^l\frac{-i}{b^2 h_l^{(1)}(b)}P_l(t).
 \tag{L2}
$$
Indeed the incident radial function is $j_l$, the outgoing correction has coefficient $-j_l(b)/h_l^{(1)}(b)$, and the Wronskian is $i/b^2$. There is no extra plane phase at the translated center. Write $Q_b^\sharp(t)$ for the series with conjugated coefficients at real $b$, continued in $b$ by using $(-i)^l,i,h_l^{(2)}$ respectively. These formulas define entire functions of $t$, meromorphic in $b\ne0$ with locally normal convergence away from poles. To see this use the finite Hankel sum and bounded-argument large-order estimate of oblique.md §2, also with reversed signs. On a fixed compact $b$ set off zero, the inverse Hankel magnitudes for large $l$ are bounded by $C^{l+1}/(2l-1)!!$, whereas the Legendre polynomials on each compact grow at most exponentially, by their three-term recurrence.

We claim independence over complex polynomials in $t$ of
$$
                 Q_b,\quad Q_b^\sharp,\quad e^{ibt},\quad e^{-ibt},\quad 1
                          \tag{L3}
$$
for all positive $b$ outside a countable set.

Fix a degree bound $N$. Use the infinite matrix of Legendre coefficients of these five columns multiplied by $1,t,\dots,t^N$. Every entry is rational in $b,e^{ib}$: multiplication by $t$ uses just neighboring indices, and the exponential columns use the finite sine and cosine formulas for $j_l$. If there is no maximal full-column-rank minor which is nonzero as a meromorphic function, there is a nonzero null vector over this rational function field, interpreted as functions of $b$. Indeed choose a maximal independent finite set of rows and perform ordinary elimination. Clear denominators and negative powers to take entries that are finite sums of polynomials in $b$ times $e^{ijb}$ for integers $j$. This gives an entire-in-$t$ relation with such polynomial coefficients, meromorphic in $b$. Each nonzero coefficient of this kind is nonzero for all sufficiently large positive and negative imaginary $b$, by dominance of an extreme exponential and its leading polynomial.

There are infinitely many poles of $Q_b$ at $b=-iy$ with $y>0$ unbounded. For every odd $l$ the terminating sum for $h_l^{(1)}(-iy)$ after removing the nonvanishing prefactor is a real polynomial in $1/y$ with constant term 1 and negative highest coefficient. It has a positive root. These roots escape bounded sets for large $l$ by the same normalized large-order formula, which after removing the monomial extends through zero with nonvanishing limit. At any such pole only finitely many orders are singular. The highest principal Laurent coefficient of $Q_b$ as a function of $t$ is a nonzero polynomial by independence of the corresponding Legendre polynomials. No $h_l^{(2)}$ vanishes there, by conjugacy and the nonvanishing of $h_l^{(1)}(iy)$ from the positive-term formula. Thus the coefficient polynomial of $Q_b$ in the relation must vanish identically: otherwise it is nonzero at all sufficiently distant such poles and cannot kill the highest principal part. The other imaginary axis similarly removes $Q_b^\sharp$. The two exponentials and 1 alone are polynomially independent at each real $b>0$ by growth on the two imaginary $t$ rays. This contradicts a nonzero null vector.

For each $N$ keep one nonzero minor. Its zeros on the positive real line are discrete. Taking the countable union proves (L3), with no selection of the order in advance. The radius may for instance be chosen by successively nesting positive-length closed intervals of length tending to zero within any fixed open interval of radii, avoiding each selected minor's zero set in turn.

## 3. Separating the two pole corrections

Use latitudes at fixed $0<x<2b$, with $y^2=2bx-x^2-b^2t^2$. At each latitude the restrictions have the form
$$
       Y=\lambda e^{ibt}+A_0(x,t)+y A_1(x,t),\qquad
       q=Q_b(t)+B_0(x,t)+y B_1(x,t),
$$
with polynomials in $t$ at each fixed $x$. For $Y$ this follows since $s=|X|=\sqrt{2bx}$ is constant on the latitude. For the pressure correction it follows from rotations about $x$. A pole distribution is a finite jet, whose rotation span uses only finitely many azimuthal orders. The sphere solution and pressure commute with these rotations. At a positive latitude radius each such harmonic is a polynomial in $z,y$ with latitude-dependent coefficients. No finite-order assertion is made for the driven pressure (L2).

Write (L1) as $\bar Y q-Y\bar q=0$. Subtract the identities at the two signs of $y$, dividing by $2y$ in the open latitude. The result is a polynomial relation of type (L3), since the products of two pole corrections reduce to polynomials after this operation. Its coefficients on $Q_b,Q_b^\sharp$ are $\bar A_1,-A_1$ (conjugation on coefficients). Hence $A_1=0$, and if $\lambda\ne0$ also $B_1=0$ from the exponentials. Now take the even part at each of two arbitrary latitudes and subtract the results on the common interval about $t=0$. The single term involving products of the incident exponential and the driven pressure cancels exactly because it is independent of $x$. Again (L3) applies. Thus $A_0$ is independent of the latitude, and when $\lambda\ne0$ so is $B_0$. Polynomial identities on a nonempty interval suffice by analyticity.

In particular $v$ on the sphere agrees with one polynomial in $t$. For $0<|t|<1$ fixed and $s$ varying in the open range permitted by the latitude, the even part of the finite multipole is $e^{is}$ times a rational function of $s$, since $x=s^2/(2b)$ and $y^2=s^2-s^4/(4b^2)-b^2t^2$. This cannot be a nonzero constant on any interval by analytic continuation and exponential growth. Hence the polynomial is zero. Also $v$ itself is zero. Indeed on the sphere along $X=s\omega$ the nonzero intersection is $s=2b\omega_x$. Expand $v$ in the finite outgoing harmonics about the pole, using polar axis $x$. At each fixed azimuthal order $j$, divide the zero trace by $(1-\omega_x^2)^{|j|/2}e^{is}/s$. The degree $l$ term is a nonzero constant times the coefficient times a polynomial of degree $l-|j|$ in $s/(2b)$ times a polynomial in $1/s$ with nonzero constant term. The largest degree present has a unique highest power of $s$, impossible for a zero Laurent polynomial. This holds at every order.

## 4. The pressure correction cannot be polynomial

Suppose $\lambda\ne0$. The extra pressure off the pole is then a polynomial in $t$. Subtracting it leaves only a point distribution in the full distributional pressure correction. On a spherical harmonic of degree $l$ the pressure map multiplies a Dirichlet datum by
$$
                  h_l^{(1)\prime}(b)/h_l^{(1)}(b)=-(l+1)/b+O(1).
$$
Both the Dirichlet correction and the remaining point distribution have, at any fixed azimuth $j$, harmonic coefficients equal to polynomials in $l(l+1)$ times the **same** nonzero factor for $l\ge |j|$. Indeed near the pole a normalized harmonic with angular character $j$ has leading transverse monomial of degree $|j|$, times a nonzero constant depending on $l,j$. After this division its subsequent Taylor coefficients are polynomials in $l(l+1)$. In geodesic polar distance $\theta$ use
$$
 a''+\cot\theta\,a'+(l(l+1)-j^2/\sin^2\theta)a=0
$$
on the unit sphere, substitute $\theta^{|j|}$ times an even series and divide at step $n\ge1$ by $(|j|+2n)^2-j^2$. Evaluation of any fixed jet gives the assertion. The nonzero leading term follows from this recurrence and nontriviality. The smooth polynomial pressure removed above has finite harmonic support. Hence for large $l$ the two coefficient polynomials must be proportional by the displayed multiplier. An even degree in $l$ cannot become another even degree by that multiplier. Both vanish, so all Dirichlet correction coefficients vanish. The extra field is zero.

Then (L1) would imply $\Im(\bar p Q_b)=0$ everywhere. The outgoing far field of this physical sphere at $e_3$ is $-\int_{\partial D}\bar p Q_b$, by the zero-wall representation. Its imaginary part cannot be zero by the optical identity, since the incident plane has no zero anywhere and hence the scattering is nontrivial. This rules out $\lambda\ne0$ and proves the theorem.
