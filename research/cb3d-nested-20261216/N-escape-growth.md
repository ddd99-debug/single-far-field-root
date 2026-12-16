# N119. A sharp scale comparison in the escaping characteristic projection

Research proof on the actual end alternative of NRS-9. This is not an assumption on the problem. It pertains to the case of a genuine single-valued physical continuation away from one axial point. Retain the notation and scalar multiplier formulas (N1)–(N5) of R2243, proved there for one prescribed unit plane and its conjugate. Take a simultaneous complex curve $D$ carrying a regular actual wall arc. We may include its image by $y\mapsto1/y$ to have radial reflection symmetry. Take
\[
 X=y/t,\qquad a=ty,\qquad b=t/y=1/X,\quad y^2=aX,\quad t^2=a/X .
\]
Here $a,b$ are *complex heights*. In particular $z=(a+b)/2$. The two planes are $\exp(\pm ik(a+b)/2)$. These are opposite phases, not two incident experiments. Use the axial null series $A(X)=\sum a_n C_n X^n$ and $L(r)=\log\max(e,\max_{|X|=r}|A(X)|)$ of R2243. Set
\[
 M(r)=\sup\{ |a|:\ |X|=r,\ (t,y)\in D\},\quad
 G(s)=\log M(e^s),
\]
with the usual zero and negative infinity conventions on empty fibers.

In a putative distinct pair in this end alternative, $G$ must eventually be finite convex of unbounded positive slope and $G(s)/s\to\infty$. The following estimates are **not** conditional on any finite or regular growth order at the puncture. Outside a set of finite length in the large $s$ variable,
\[
             \frac{k M(r)}{2}\le (1+o(1))L(r),\qquad r=e^s .             \tag{1}
\]
There is a sharp pointwise alternative, using these same radii. At **every** maximum point $X_*$ of $|A|$ on that circle either all common points over it satisfy $|y|\le 1+o(1)$, or there is a root with
\[
          \Im a=-(2/k+o(1))L(r),\qquad M(r)=(2/k+o(1))L(r).
                                                                         \tag{2}
\]
In fact (2) holds for each such root with $|y|\ge1+\epsilon$ for any fixed $\epsilon>0$. For a maximum of the coefficient-reflected null series the sign is reversed. The alternative concerns the actual curve including its arbitrarily small roots, without a valence hypothesis.

### The largest root and its normal scales

The uniform estimate $|t|=o(\max(|y|,1/|y|))$ on the curves, as the maximum tends to infinity, is the first part of R2243 using its Appendix II. In particular on compact $X$ ranges away from zero, $|a|$ is locally uniformly bounded: divergent $|a|$ would imply $|y|\to\infty$ but $t/y=1/X$ stays away from zero. Positive maxima are attained by closedness. Locally any root with $a\ne0$ lies on a normalized branch finite over a disk about $X$. Vertical components are excluded by the same upper bound. The upper envelope of $\log|a|$ is upper semicontinuous, since points disappearing at $a=0$ do not affect this property. The branch through a maximizing point gives the submean inequality by a local power parameter. Thus the envelope is subharmonic. Circular maxima are finite and convex in $s$. A bounded slope at $+\infty$ would give $|a|\le C|X|^P$ for $|X|\ge1$ with some $P>1$. At $|y|\to\infty$, $|X|\to\infty$ and $|t|^{P+1}\le C |y|^{P-1}$. Use reflection for $|y|\to0$. This would give the power saving of R2243 and hence uniqueness by its returned physical theorem. This proves the growth assertion in the unresolved case.

Write $\beta(s)=G'_+(s)$. For each fixed $J$, outside a single set of finite length that works for all fixed $J$,
\[
  G(s+v/\beta(s))-G(s)=v+o(1)\qquad (|v|\le J).
\]
For a proof put $\beta$ in dyadic bands $[2^m,2^{m+1})$. Subdivide a band into intervals of slope width at most $2^m/m$, of which $m$ suffice. Exclude the neighborhoods of radius $2m/2^m$ about each finite endpoint of each nonempty preimage interval. The sum of lengths is finite. At the remaining points of the band the derivative varies relatively by $O(1/m)$ over the required interval, proving the formula.

Let a maximizing root over $X_0$ on $|X|=r$ be $a_0$, $|a_0|=M(r)$. In $u$ coordinates $X=X_0\exp(u/\beta(s))$, every root satisfies
\[
            |(a/a_0)e^{-u}|\le 1+o(1)
\]
uniformly on each fixed disk. The upper envelope of $\max(0,\Re((a/a_0)e^{-u}))$ is subharmonic by the same local finite-branch argument, using zero for missing points. It is 1 at the center. The area submean inequality therefore shows that on every fixed bounded open subdisk the set where a root has $(a/a_0)e^{-u}$ arbitrarily close to 1 has asymptotically full relative area. More explicitly the integral of the nonnegative deficit from the uniform upper bound on the whole disk is $o(1)$, and a complex number of modulus $\le1+o(1)$ with real part $\to1$ tends to 1. No holomorphic selection of the largest root or assumption about its multiplicity is required.

### Control by the true growing plane

On $|X|\le r$ write $A^\#(X)=\overline{A(\bar X)}$. Both series have norm at most $\exp L(r)$. In the equality (N5) and its reflected mate the angular and radial multipliers are
\[
 M_n(y)=\sum_{j=0}^n C_j\frac{C_{n-j}}{C_n} y^{-2j},\qquad
 Z_n(q)=e^{iq}\sum_{j=0}^n\frac{2^j(n)_j}{(2n)_j}\frac{(-iq)^j}{j!},
 \qquad q=kt.
\]
The mate uses $Z_n(-q)$. Here $(n)_j$ is falling and $C_n=4^{-n}\binom{2n}n$. Freeze the two multipliers at the point of evaluation. The angular one has bounded operator norm on the disk for $|y|\ge2$ by the inverse-degree integrals of R2243. For the radial one, on degrees $n\ge j$ the product is $\prod_{h=0}^{j-1}(1-h/(2n-h))$. Its norm is at most $2^j$ by integrating inverse-degree factors against powers on $(0,1)$, and the preceding projection onto $n\ge j$ costs at most $1+j$ by Cauchy. Thus the radial multiplier costs at most $(1+2|q|)e^{3|q|}$. This is an infinite-series bound without an angular cutoff assumption.

Choose roots as close as desired to $a_0 e^u$ in relative error with $\Re u<0$ arbitrarily close to 0 and $\arg(a_0)+\Im u$ close to $\pi/2$ modulo $\pi$. This uses the preceding area result in a fixed disk, for instance by passing to converging arguments along any subsequence. They have $|X|\le r$, $|X|\sim r$, $|a|\asymp M(r)$ and $|t|=O(\sqrt{M(r)/r})$. Their $|y|$ tends to infinity. For one of the two entries the root identity gives
\[
 \log |t| +\tfrac{k}{2}|\Im(a+1/X)|
      \le L(r)+3k|t|+\log(1+2k|t|)+O(1).
\]
The last three terms are $o(M(r))$. Taking subsequences and allowing the chosen disk of $u$ values to be as close as desired to the indicated imaginary point proves (1).

### At a null-series maximum

Fix $\epsilon>0$ and use any root above a maximum point of $|A|$ with $|y|\ge1+\epsilon$. Now $|q|^2\le k^2 M(r)/r\le C L(r)/r$. Set $N=\lfloor L(r)/(4\log r)\rfloor$, so $|q|^2/N=o(1)$. The part of $A$ below degree $N$ costs at most $\exp(L(r)/3)$ at large radii by boundedness of the coefficients. Its image under both multipliers is $o(e^{L(r)})$ by the same operator bounds, the angular one now with a constant depending on $\epsilon$.

On the remaining degrees $Z_n(q)=1+o(1)$ in disk multiplier norm. For clarity the radial Taylor polynomial through degree $2\lfloor n/4\rfloor$ is
\[
       \sum_{j=0}^{\lfloor n/4\rfloor}
       \frac{q^{2j}}{2^j j!\prod_{h=1}^j(2n-2h+1)}
\]
by the radial ODE as in R2243. For $1\le j\le N/4$ the nonconstant terms sum in norm to at most $\exp(C |q|^2/N)-1$. For $j>N/4$ their projections to $n\ge4j$ give the summable tail bounded termwise by $(1+4j)(C |q|^2/j)^j/j!$. The remaining coefficient errors sum to $o(1)$ by Cauchy on radius $n$ from $|Z_n(q')|\le e^{2|q'|}$ there, giving a bound $2e^{2n}(|q|/n)^{2\lfloor n/4\rfloor+1}$ per degree.

On the same high degrees $M_n(y)=(1-y^{-2})^{-1/2}+o(1)$ in disk multiplier norm with the branch 1 at infinity. For fixed $j$, the factor $C_{n-j}/C_n=\prod_{h=0}^{j-1}(1+1/(2(n-h)-1))$ tends in that norm to 1. For general $j$ after cutoff to $n\ge\max(N,j)$ its product with $C_j$ has norm at most $1+j$ including cutoff, since the positive product before cutoff cost is maximal at $n=j$. Dominated summation proves the claim uniformly for $|y|\ge1+\epsilon$. The resulting scalar multiplier has modulus bounded below by $1/\sqrt2$.

Consequently the log modulus of the first left side in (N5) is $L(r)+O_\epsilon(1)$, since the high-degree remainder has norm at most $2e^{L(r)}$ and the series attains modulus $e^{L(r)}$ at this point. Here $|\log|t||=o(L(r))$ by $|y|\ge1+\epsilon$, $|t|\le\sqrt{M(r)/r}$, (1) and the growth assertion. Taking the modulus of the prescribed plane in (N5) gives (2). In particular a purported sequence with $(k/2)M(r)\le(1-\delta)L(r)$ for some fixed $\delta>0$ on these normal radii must suppress **all** roots with $|y|\ge1+\epsilon$ over both types of maximum. With no such suppression, a pair of wall components may in principle attain the same leading extreme, even at the same point. This argument does not distinguish two nearby determinations having asymptotically equal $a$.

The radial multiplier estimate and the maximum principle for analytic fibers use only the real punctured continuation. The estimate with the growing plane and the conclusion at its matching maximum require (N5) without an added angular density. A smooth Herglotz correction can have exponential growth at the complex points of evaluation, and its smallness relative to the plane is not included in the estimates. This proof supplies no lower bound on $|y|$ at $X_*$, no separation of two possible sheets in (2), and no construction of finite angular order for a general physical singularity.
