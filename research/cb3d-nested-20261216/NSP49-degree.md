# NSP49-07. A positive angular pole of the limiting primitive bounds the entire inner degree

Let $f:\mathbb D\to\mathbb H$ be nonconstant and inner, and suppose
\[
               H(f(z))=\sum_{i=1}^{q}P_i(z)                         \tag{1}
\]
with univalent $P_i$, incorporating nonzero coefficients. If the scalar holomorphic $H$ on $\mathbb H$ satisfies
\[
                      H(v)=c v+o(|v|),\qquad c\ne0                  \tag{2}
\]
in every nontangential sector at infinity, then $f$ is a rational Pick map of degree at most $q$ (its disk version is a finite Blaschke product). No univalence or global Pick property of $H$ is needed. The target chart may be changed by any fixed Möbius map. In particular this applies to the true nondegenerate tangents of NSP49-01 **if** a single target angular pole as in (2) can be shown for the intrinsic primitive.

Write
\[
 f(z)=b+i\int_{\partial\mathbb D}\frac{\xi+z}{\xi-z}\,d\mu(\xi),
                 \qquad b\in\mathbb R .
\]
Here $\mu$ is the finite positive measure of $\Im f$, singular by innerness. Each atom gives a simple angular pole with common phase. In fact at $z=(1-2e^{-s}+O(e^{-2s}))\xi$ approached radially, $e^{-s} f(z)\to i\mu\{\xi\}$ by dominated convergence, corresponding to an upper half-plane chart as in NSP49-06. By (2) and that theorem there are at most $q$ atoms. The issue is to exclude a diffuse singular measure in addition. The proof uses (2) only away from tangential approaches.

## 1. A uniform small number of concentration arcs in each logarithmic block

Let $\nu\le\mu$ be a nonatomic restriction; it suffices to rule out a nonzero such $\nu$. For an integer $j$ large write $r_j=e^{-j}$ and call a circle point $\zeta$ heavy at $j$ if
\[
                  \nu\{\xi:|\xi-\zeta|<r_j\}\ge e^{-j/2}.
\]
Denote the set by $E_j$. At a heavy point,
$Y_\zeta(r_j):=\Im f((1-r_j)\zeta)\ge c_1 e^{j/2}$. Choose $r\in[r_j,1/4]$ maximizing $r^{1/4}Y_\zeta(r)$. Then
\[
  Y_\zeta(r)\ge c_2 e^{j/4},\qquad
  Y_\zeta(s)\le(r/s)^{1/4}Y_\zeta(r) \quad(r\le s\le1/4).
\]
The explicit integral implies
\[
             |f((1-r)\zeta)|\le C Y_\zeta(r)                        \tag{3}
\]
with fixed $C$ for all sufficiently large $j$. Indeed the contribution from the ball of radius $r$ is bounded by $C\mu(B(\zeta,r))/r\le C Y_\zeta(r)$ and each dyadic annulus up to fixed size similarly by $C Y_\zeta(2^l r)$, a geometric sum. The remaining part and the real constant are bounded. Thus (2) applies uniformly at this possibly shifted height, even when the original heavy point was approached tangentially in the output. By (1) at least one of the logarithms $g_i=\log(P_i-d_i)$ of NSP49-06 satisfies
\[
                 \Re g_i((1-r)\zeta)\ge c_3 j,
                      \qquad r\ge e^{-j}                            \tag{4}
\]
for an absolute positive $c_3$ after increasing the threshold.

Fix any $D>1$. There is a sufficiently small $a>0$ independent of $D$, and a number $C_D<\infty$, such that the set $\bigcup_{n\le j\le Dn}E_j$ is covered by at most $C_D$ arcs of chord radius $e^{-a n}$. Here are details. The bound $(1-|z|^2)|g_i'(z)|\le4$ gives $|\Re g_i(z)|\le C_0+C_1\log(1/(1-|z|))$. Choose $a<c_3/(10C_1)$. If (4) holds with $n\le j\le Dn$, the real logarithm must rise by at least $c_3 n/2$ between radial depths $e^{-2a n}$ and $r\in[e^{-Dn},e^{-2a n}]$. In the tubes
\[
                 z=\zeta(1-e^{-x+iy}),\quad |y|\le1/4,\quad
                            2a n\le x\le Dn
\]
the same rise, up to $O(1)$, holds on each horizontal line by the derivative bound. Cauchy–Schwarz in $x$ and conformal energy invariance imply $\int_{\rm tube}|g_i'|^2\,dA\ge c_D n$. For centers separated by at least $e^{-a n}$ these tubes are disjoint for all large $n$. All tubes lie where $|\Re g_i|\le C_D'n$ by the same derivative bound, so their total energy, summed over the finitely many $i$, is at most $C_D'' n$ by the vertical slice estimate of NSP49-06. A maximal separated family proves the covering claim. In particular the $\nu$ mass of this union tends to zero by nonatomicity.

## 2. A nonatomic part would admit a power-bound submeasure

The preceding block conclusion by itself gives no summability. Set $l(j)=\lfloor a j/2\rfloor$, decreasing $a<1$ if needed. Cover $E_j$ by the preceding uniformly finite arcs for $n=j,D=2$. In each arc meeting $E_j\setminus E_{l(j)}$, choose one such point. Its ball of radius $e^{-l(j)}$ covers the arc and has mass below $e^{-l(j)/2}$. Thus
\[
                   \sum_j \nu(E_j\setminus E_{l(j)})<\infty .
\]
At $\nu$-a.e. point, membership for sufficiently large $j$ therefore forces membership at $l(j)$. If infinitely many $j$ occur, for every sufficiently large $n$ some $j$ in $[n,4n/a]$ occurs, by iteration until the next index would drop below $n$. This has zero mass by the block estimate with $D=4/a$ and Fatou. Consequently $\nu$-a.e. point is eventually never heavy.

If $\nu$ is nonzero, restrict to a positive subset where this last threshold is uniform and call the resulting nonzero measure $\sigma$. It satisfies
\[
                   \sigma(B(\xi,r))\le C r^{1/2}                     \tag{5}
\]
at every circle center and $0<r<1$, by using a point of the subset inside the ball and a ball of twice the radius, then rounding to a logarithmic scale. Let $u$ be its Poisson integral. We have $0<u\le\Im f$, $u(0)>0$, and $u(z)\le C(1-|z|)^{-1/2}$ by dyadic summation.

## 3. Tilted approach and the square obstruction

Use ordinary planar Brownian motion from zero tilted by the positive harmonic function $u$, consistently up to each centered exit $|z|=s<1$. Its density on that stopped path is $u(Z_{\tau_s})/u(0)$. Equivalently on compacta the generator is $\frac12\Delta+\nabla\log u\cdot\nabla$, by the product rule for the harmonic change of measure. Its occupation density up to disk exit is bounded by $C u(z)\log(1/|z|)$, directly by the stopped density and ordinary Green function. All the following expectations may first be taken up to $\tau_s$ with bounds independent of $s$.

On the annulus $2^{-j-1}<1-|z|\le2^{-j}$, the expected tilted quadratic clock of each $g_i$ is at most $C 2^{-j/2}(j+1)$. Indeed its unweighted derivative energy there is $O(j+1)$ by (2) of NSP49-06 and vertical slice area, while the occupation factor is $O(2^{-j/2})$. The expected tilted integral of $|\nabla\log u|^2$ over the same annulus is bounded by a constant independent of $j$: use $|\nabla\log u|\le C/(1-|z|)$, the occupation bound, and the constant circular mean of $u$. By Cauchy–Schwarz the expected total absolute drift of each $g_i$ on the annulus is at most $C 2^{-j/4}\sqrt{j+1}$. Both series converge. Compact inner regions have finite contributions by smoothness and the integrable Green pole. Thus the $g_i$ have bounded suprema in probability uniformly up to $\tau_s$ under this tilt, by the drift estimate and the martingale maximal inequality. Choose $M$ so that the tilted probability that all $|P_i|<M$ throughout the stopped trial is at least $1/2$ for every $s$.

In the region where all $|P_i|\le M$, (1)–(2) imply
\[
                      \Re(f^2)+C_M\ge c_4 |f|^2 .                  \tag{6}
\]
In fact $|H(f)|\le qM$. At sufficiently large $|f|$, (2) therefore forces $|\Im f|<|f|/3$, which gives (6); enlarge the constant on the remaining bounded values. Stop the **ordinary**, untilted trial at the first $|P_i|=M$ or $|z|=s$. The left side of (6) is harmonic, so
\[
                      \mathbf E[|f(Z_{\tau_s})|^2;\ \text{retained}]
                                                \le C_M'
\]
uniformly. Since $0<u\le\Im f$ and $u(s\xi)\to0$ for length-a.e. $\xi$ by singularity, $u(Z_{\tau_s})$ tends to zero in probability under the ordinary law by uniform angular exit. The displayed square estimate gives uniform integrability on the retained event. Hence the tilted probability of retaining the trial tends to zero, contradicting its lower bound. This excludes the nonatomic part.

Finally finitely many atoms give the stated degree directly by the integral representation, with every atom a simple noncancelling pole. The pole hypothesis (2) is a real additional condition on the limiting scalar, not a consequence of the original plane exponential at physical infinity. In particular bounded nonconstant scalar limits are not treated by this degree theorem. It does not by itself prove even the absence of a degree-two tangent.
