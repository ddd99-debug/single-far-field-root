# NUP52-09. A scalar obstruction to inferring an open angular chart from high-accuracy real data

This tests only angular deductions. It is not a physical realization, has no two simultaneous true pressure entries, and does not model the independent test equations.

Fix $\lambda>1$ and $0<a<1/\lambda$. There are a holomorphic function $g$ on the upper half-plane, univalent there, and a positive-length set $E\subset[-1,1]$ such that at every $x\in E$ the following hold.

* The boundary value of $g$ is real with positive derivative and all real jets.
* In a cap $|y-x|<r$, except for slits thickened to boxes based on intervals of total length $\le e^{-B/r}$ for every fixed $B$ eventually, one has $0<c\Im y\le\Im g(y)\le\lambda^{-1}\Im y$. Except on intervals of that same total length, $g$ has real boundary values there.
* There is no analytic continuation across $x$.

In particular the near-complete real data and angular jet uniqueness of NUP52-02–03 cannot alone imply a real open transition interval.

Let $r_n=2^{-n}$, $\ell_n=e^{-1/r_n^3}$, $w_n=\sqrt{\ell_n}$ for $n\ge n_0$. Take a nonnegative smooth bump $\chi$ supported in $[-1,1]$ with $\chi(0)>0$. At the grid $t_{n,j}=j r_n$ in $[-2,2]$ put
\[
 b(t)=\sum_{n,j}\ell_n^n\chi((t-t_{n,j})/\ell_n),\qquad
 g(y)=a y-\frac1\pi\int_{\mathbb R}\frac{b(t)}{t-y}\,dt .
\]
Take $n_0$ sufficiently large. The density is smooth, since every fixed differentiated series converges uniformly. The upper Cauchy transform of each scaled bump has uniformly bounded derivatives of fixed order $k$ up to the real line, of size $C_k\ell_n^{n-k}$. This follows by integration by parts and scaling to the fixed test $\chi^{(k)}$, whose Cauchy transform is bounded: near any real projection subtract its central value on a symmetric unit interval and bound by the Lipschitz norm, integrating the constant part explicitly. Thus $g$ is smooth up to the real line, $\sup|g'-a|<a/4$, and integration on segments proves univalence. The boundary imaginary part is $-b$ by Poisson convergence.

Remove the open intervals of radius $r_n/n^2$ about the grid points from $[-1,1]$. For large $n_0$ the remainder has positive length. Keep as $E$ its density points inside $(-1,1)$. All jets of $b$ vanish on $E$ by the differentiated series, so the claimed boundary jet assertions follow. An analytic continuation of $g$ through $x\in E$ would give a real analytic imaginary part on a real interval about $x$ that vanishes on a set with accumulation there, hence identically. The positive bumps are centered on a dense grid, a contradiction.

For each grid point exclude a closed box of horizontal radius $w_n$ and height $2w_n$ there. Everywhere else,
\[
     0\le a-\frac{\Im g(y)}{\Im y}
          =\frac1\pi\int\frac{b(t)}{|t-y|^2}\,dt
          \le C\sum_{n,j}\ell_n^{n+1}/w_n^2<a/2 .
\]
If a box intersects $|y-x|<r$, then $r_n/n^2\le r+w_n$, so $r_n\le 2rn^2$. Let $n(r)$ be the least such index, tending to infinity. Then $1/r_{n(r)}^3$ grows faster than $1/r$, since $r\ge r_{n(r)}/(2n(r)^2)$. The total lengths of all possible intersecting boxes are bounded by $C\sum_{n\ge n(r)}2^n w_n\le e^{-B/r}$ for every fixed $B$ eventually. The nonreal boundary intervals are inside their bases. This proves the assertions. The real exceptional length, not merely the height cutoff, is included in this test.
