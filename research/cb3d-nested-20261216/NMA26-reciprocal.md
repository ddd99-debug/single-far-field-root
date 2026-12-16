# NMA26. Reciprocity and the slope at a physical profile stop

Use the single-puncture setting of N183 and the fixed testing annulus $1\le |T|\le2$ of N187. This note does not reduce the general nested problem to that alternative. Write $x$ for the coordinate stopped on $K=K_n$, $y$ for the other coordinate, and $g=g_{K_n}$, $d=\operatorname{cap}(K_n)$, $\Phi=\Phi_n$, $\ell=\ell_n$, $\omega=\omega_n$. Thus $g(\Phi(z))=-\log|z|$ on the open disk off zero. Extend $g$ by zero on $K$. Count the actual reduced joint normalization with its radial labels and multiplicities in each projection. Neither projection is constant on a component. No finite number of labels over one coordinate is postulated.

Fix $n$ sufficiently large, initially with no limit in $n$. Put
\[
 F_n(y)=\sum_{x:\,(x,y)\ {\rm joint}}g(x),\qquad
 \mu_n(E)=\int\#\{y\in E:\,(x,y)\ {\rm joint}\}\,d\omega(x).
\]
At $x=0$ the latter count is not used. This point has harmonic measure zero. We prove local finiteness on the punctured plane, the distribution identity
\[
                 \frac1{2\pi}\Delta_y F_n=\mu_n,                    \tag{1}
\]
and the exact reciprocal formula for each $B>0$
\[
 \frac1{2\pi}\int_0^{2\pi} F_n(Be^{i\phi})\,d\phi
       =\int_{|y|>B}\log\frac{|y|}{B}\,d\mu_n(y).                  \tag{2}
\]
In particular the logarithmic value, as well as the slope, has no additional term carried by $|y|=\infty$. This last point requires an argument: mere control of the number of intermediate labels on the compact annuli of N187 does not show it.

## 1. Truncated Green traces

Set $g_\delta=(g-\delta)_+$ and replace $F_n$ by $F_{n,\delta}$ using this function. The compact level set $\{g\le\delta\}$ contains a neighborhood of zero by the boundary estimate in N183. Thus for $y$ in any compact punctured annulus all contributing $x$ belong to a compact subset of the punctured plane, by the physical escape bound of R2243. The same holds with $\delta$ decreased by half. Properness there, the finite radial cover, and nonconstant projections show that $F_{n,\delta}$ is a finite continuous subharmonic trace locally in $y$. Its distributional Laplacian divided by $2\pi$ is the pushforward under $y$ of
\[
         |d\arg \Phi^{-1}(x)|/(2\pi)
                 \quad\text{on }g(x)=\delta
\]
on the joint normalization. This follows by applying the local conjugate-coordinate formula to the positive part of $g-\delta$ and using the two projections, with local powers at isolated ramification points. Equivalently the measure is given by the same root counts as $\mu_n$ with $x=\Phi(e^{-\delta+i\theta})$ and normalized $d\theta$. Call it $\mu_{n,\delta}$. Since $|y|\to\infty$ forces $x\to0$ uniformly, $F_{n,\delta}$ vanishes for sufficiently large $|y|$. Jensen at zero in $1/y$ now gives (2) for the truncated traces.

## 2. Integrability and passage on compact annuli

Take a fixed compact punctured annulus of $y$ values. In the exterior $x=\Phi(r e^{i\theta})$ choose $r_0=C_*\ell$ as in N187 with $C_*$ sufficiently large. The initial $x$ circle stays in a compact punctured annulus. For $r\ge r_0$ one has $|x|\le d_*/2$, with $d_*$ smaller than the inner comparison radius in $y$ and smaller than $1/4$. The radial length
\[
                  L(\theta)=\int_{r_0}^1|\Phi'(re^{i\theta})|\,dr
\]
belongs to $L^2(d\theta)$ at each fixed $n$, by the area identity and Cauchy–Schwarz with $dr/r$. Use the gauge of N187 on a fixed enlarged logarithmic rectangle of test heights $y$ whose interior contains both comparison and testing annuli on both radial marks. Since $J(x)\le e^n$ along the path, integration of (2) of N187 and the anchor $T_0=1$ give
\[
       |Z_\sigma(y,x)|\le C_n(1+L(\theta))                          \tag{3}
\]
throughout the rectangle, for every $r_0\le r<1$ and both marks. This is the bound for the true total field, not just an upper bound at the final boundary.

There is also a lower anchor for at least one modulus on a fixed interior test rectangle, uniform for $|x|\le d_*/2$, after shrinking $d_*$ if necessary. Indeed the unweighted sum of the two radial determinations for one sign is $2\exp(\sigma ik(y+x)/2)$ plus an entire regular sine-layer term. This follows by summing the opposite spherical ranges in the fixed real sphere Green representation, as in N171. At $x=0$ the latter term has size at most a polynomial in $|y|$ times $\exp(C\sqrt{|y|})$: the squared range against a fixed real source is $O(1+|y|)$ there. Thus cancellation of the plane for all $y$ is impossible. Fix a nonzero test height with nonzero sum and use continuity there. Recover the weighted modulus on at least one of the two marks since $|y-x|$ is bounded below. Applying the rectangle Jensen argument of N187 with (3) bounds the number of comparison roots by
\[
                        C_n+C\log(1+L(\theta))                      \tag{4}
\]
for every such radius. It is essential that the number of roots be controlled also on the interior approximating circles. For a continuous compactly supported test in $y$, the finite labels meeting a slightly larger compact vary as local power branches at each nonzero limiting $x$. Their weighted sum with multiplicities is continuous in $x$ there. The angular domination (4) therefore gives vague convergence $\mu_{n,\delta}\to\mu_n$ on the punctured plane. At each fixed $n$ and each fixed comparison annulus one may decrease the initial $x$ cutoff further to suit its inner radius. If this places the indicated choice of $r_0$ beyond the unit disk, apply the estimate only on excursions into the smaller disk: initialize the gauge at the last crossing of $|x|=d_*/2$, where the two entries are bounded on the enlarged rectangle by compactness, and use the same upper bound on the remaining length. On the part $|x|\ge d_*/2$ one uses compactness of the comparison labels directly. This also treats arbitrarily small fixed comparison radii without a uniformity assumption in $n$.

To bound the full $F_n$ on compact $y$ annuli, use the single-valued holomorphic product $U_+(x,y)^{(1)}U_+(x,y)^{(2)}$ of the two unweighted radial marks in $x\ne0$. It is not identically zero at any fixed $y\ne0$: on large imaginary heights $x$ of the growing sign the scattered terms for fixed $y$ have at most $\exp(C_y\sqrt{|x|})$ times polynomial growth by R2243. In particular the two circles used to start annular Jensen have finite logarithmic means, bounded on compact $y$ sets. To check local uniformity, around each parameter isolate the finitely many zeros near these circles by small disks with zero-free boundaries, factor their finite polynomials locally, and use continuity of the logarithmic means of their linear factors. A finite parameter cover suffices. Near the terminal circle $r=1$, (3) bounds the upper logarithmic mean uniformly for all $r$ and compact $y$ in question; for the possible compact excursions just noted use the unweighted product directly there. Annular Jensen in $z$ therefore bounds the Green-weighted sum of all zeros outside a fixed initial circle in $z$. More explicitly, for inner circle radii $r_1<r_2<1$, the lower bound for the right slope of the logarithmic mean at $r_2$ in $\log r$ is its secant slope from $r_1$. Hence the outer means control the sum of $\log(r/|z_j|)$ for $r_2<|z_j|<r$. Take $r\uparrow1$. The omitted part is bounded by compactness of the relevant joint points, using again the height bound. Every reduced joint branch costs its projection multiplicity in this zero count by local divisibility and the radial product. Thus $F_n$ is locally bounded, and monotone convergence of the truncated traces gives (1).

## 3. No constant lost in a far-height tail

For fixed $n$, the mean of $F_n$ on a circle of radius $B$ is nonincreasing in $B$ and convex in $\log B$, by the truncated formulas. It thus has a finite nonnegative limit $c_n$ as $B\to\infty$. To show that $c_n=0$, we first obtain
\[
    \sup_{|y|=B,\ |\Im y|\ge B/3} F_n(y)\longrightarrow0 .
                                                                      \tag{5}
\]
The pure forcing enters the argument in this cone.

Here are details of the required long-test estimate. Take $r_0$ as above for a *fixed* small $x$ disk and the band $|y|\ge1$. Write $G(t,x)=\sqrt{t-x}\,s_\sigma(t,x)$ with $s_\sigma$ the scattered field, and $H=G_t$. In the gauge formula of N187 the source is now $G(1,x)$ bounded by $C e^n$ along the path by the definition of $J$ and subtraction of the plane at this anchor. On a finite lifted logarithmic strip in $t$, $1/2<|t|<2B+2$, one may take the evolution between any two points of the small $x$ disk along the straight segment for the homogeneous equation. In fact the analytic coefficient is
\[
             \mathcal L(x)f(t)=V(t-x)\int_1^t f(\zeta)d\zeta ,
\]
on the bounded analytic functions of the strip, with the integral using its selected lift. The coefficient is analytic across $x=0$; the actual source need not be continued there. The homogeneous operator is therefore path independent on the disk. Its norm is $\le C\exp(C\sqrt B)$ uniformly in the two $x$ endpoints. In the $j$-th iterate the ordered segment integrations in $x$ cost at most $C^j/j!$ and the successive integrals in $t$ can follow initial parts of a single path from 1 of length $\le C(B+1)$, costing $\{C(B+1)\}^j/j!$. This proves the bound by summation, with $V$ bounded on these ranges. The initial profile at $r_0$ has norm at most $C_n\exp(C_n\sqrt B)$ by the convergent physical expansion and Cauchy on a larger strip. Variation of constants along the actual $x$ path, then integration back from $t=1$, yields
\[
          |s_\sigma(y,x)|\le C_n\exp(C_n\sqrt B)(1+L(\theta)),
          \quad |y|=B,\quad r_0\le r<1                           \tag{6}
\]
on both determinations. Polynomial factors were absorbed by increasing the constants. Only fixed $n$ is asserted here.

In the cone of (5) choose the growing plane sign and divide the unweighted product of the two totals of that sign by the square of the plane. By (6) the positive part of its log modulus is bounded on every such circle by
\[
                 2\log(1+e^{-cB}(1+L(\theta)))
\]
for large $B$. The outer logarithmic mean is at most $o_n(1)$ uniformly in the cone by integrability. On the initial circle the normalized product tends to 1 uniformly, with winding zero. All joint labels for such $y$ satisfy $x\to0$ uniformly by the escape property, hence have $|z|>r_0$ when $x$ is in the exterior of $K$. Annular Jensen starting at $r_0$ now proves (5).

On passing to $X=1/y$ each $F_{n,\delta}$ is subharmonic even at $X=0$ and nonnegative. The Poisson majorant on the circle $|X|=M/B$, $M>1$, bounds its values on $|X|=1/B$ by $(M+1)/(M-1)$ times the larger circle mean. Pass to the increasing limit. The cone (5) has a fixed positive angular fraction $p$. Consequently
\[
                   c_n\le (1-p)\frac{M+1}{M-1}c_n ,
\]
which gives $c_n=0$ for sufficiently large $M$.

Finally the truncated means at $B_0$ uniformly bound the tail masses
$\mu_{n,\delta}(|y|>B)\le\langle F_n(B_0)\rangle/\log(B/B_0)$ for $B>B_0$. In the difference of two truncated means the two logarithmic kernels subtract to a bounded continuous function outside the smaller radius. The tail bound and vague convergence therefore give the exact same difference for $\mu_n$. Send the larger radius to infinity using $c_n=0$ and monotone convergence of the kernels. This proves (2).

## 4. The expected large-label count as a radial slope

Let $m_n(v)$ be the left side of (2) with $B=e^v$. The one-sided slopes are
\[
     -m'_{n,+}(v)=\mu_n(|y|>e^v),\qquad
     -m'_{n,-}(v)=\mu_n(|y|\ge e^v).                              \tag{7}
\]
These are averages of integer counts on the terminal $x$-boundary. On each compact real $v$-interval $I$, the oscillation of all these slopes together is bounded by the N187 quantity $\mu_n(e^{\min I}\le |y|\le e^{\max I})$. In particular it is $o(1/n)$, and its integral against $n\,dn/D_n$ is finite by N187. Thus one obtains an affine approximation there, with the very same error up to multiplication by the interval length. This is control of the slope variation, not integrality of its value.

There is a lower bound on the size of the logarithmic value of (2) that sees the entire multiplicity at a fixed starting circle. For almost every ordinary $y$ on such a circle, each fixed nonzero $x$ contributes
$g_{K_n}(x)=\log(1/\ell_n)+O_x(1)$ eventually, by the expansion of the exterior map. By Fatou,
\[
       \liminf_{n\to\infty}\frac{m_n(\log B)}{\log(1/\ell_n)}
                 \ \ge\ \frac1{2\pi}
                       \int_0^{2\pi}\#\{x:(x,Be^{i\phi})\ \text{joint}\}\,d\phi .
                                                                    \tag{8}
\]
The right-hand integral is infinite for a swap-invariant union with the unbounded-slope height maximum of N119. Indeed use the circular reciprocal formula NTH-02 with $c=B$ and variable $R\to\infty$. Its left side is at least $\frac13\log^+(M(R/2)/B)$ by the subharmonic Poisson estimate, whereas every single right-side term is at most $\log R+O_B(1)$ by the uniform upper height bound over $|y|=B$. This proves the assertion since $\log M(R/2)/\log R\to\infty$. No finite truncation of the set of analytic labels suffices in (8). The comparison is with the scale $\log(1/\ell_n)$, which can be much smaller than $\log n$.

All these conclusions use the actual plane in the physical puncture premises and the uniform dominance at large imaginary heights. The Green trace alone is a geometric operation. Nothing here infers impossibility of a smooth incident correction from that operation. The issue is still whether the one-sided means in (7) are constrained by one or more distinct complete physical walls beyond the estimates above.
