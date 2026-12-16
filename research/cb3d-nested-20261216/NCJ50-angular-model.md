# NCJ50-06. A positive-measure countertest to pricing from the angular survival bounds alone

This is a scalar angular model, **not** a physical pair and not an instance of the intrinsic two-entry pressure comparison. It tests the deductions one could make from a single fixed density, genuine Poisson representation, any fixed angular expansion, smooth real remainder jets, and almost linear bounds on both boundary height and real displacement. It shows why mere absolute continuity of the boundary mass does not remove the atom mechanisms in NCJ50-03–04.

Choose a nonnegative $C^\infty$ bump $b$ supported on $[-1,1]$ with integral $\pi$. For $n\ge10$ put
\[
 r_n=2^{-n^8},\qquad \delta_n=r_ne^{-n^2},\qquad
 A_n=r_n e^{2n^2},\qquad t_{nj}=(j+\tfrac12)r_n,\quad |t_{nj}|<1 .
\]
Let
\[
 h(t)=\sum_{n,j} A_n b\left(\frac{t-t_{nj}}{\delta_n}\right),
 \qquad W(z)=\Lambda z+\frac1\pi\int\frac{h(t)}{t-z}\,dt
\]
with any $\Lambda>1$. Thus $h$ is bounded, continuous, supported on $[-1,1]$, and $\Im W(z)\ge\Lambda\Im z$ throughout $\mathbb H$. Its harmonic height measure on the line is absolutely continuous. Take
\[
 E=[-1/4,1/4]\setminus
             \bigcup_{n,j}(t_{nj}-r_n/n^2,t_{nj}+r_n/n^2).
\]
This is a compact set of positive length, since at each level the removed length in the half-unit interval is at most $(1+4r_n)/n^2$ and the sum is below $1/2$. At every $x\in E$, $h(x)=0$ and
\[
                     \int\frac{h(t)}{(t-x)^2}\,dt=\infty             \tag{1}
\]
by the nearest bump at each level, of mass $\pi r_n^2 e^{n^2}$ within distance $r_n$. Fatou yields $\Im W(z)/\Im z\to\infty$ as $z\to x$ with no approach restriction.

## Uniform modulus including the full closed half-plane

For one level write $J_n$ for its Cauchy integral. A single bump contributes at most $C A_n$ on the entire closed upper half-plane: translate and scale and use the bounded Cauchy integral of the smooth compactly supported $b$. This last estimate follows by subtracting the central value on the centered real interval of radius one, bounding the difference by the Lipschitz constant and integrating the constant kernel there. Away from that interval the denominator is bounded below. Boundary continuity follows from the same proof or the Poisson integral of the continuous boundary values. Summing the bounded number of nearest bumps and estimating all others by their mass and inverse horizontal distance gives
\[
     \sup_{\Im z\ge0}|J_n(z)|
       \le C(A_n+r_n e^{n^2}\log(2/r_n))\le C' r_n e^{2n^2}.        \tag{2}
\]
Thus $W$ is continuous up to the line. For $x\in E$ the Cauchy integral at $x$ is even absolutely convergent by the gap $r_n/n^2$ and the same distant-bump sum.

For $|z-x|=d\le r_n/(2n^2)$ one has
\[
                |J_n(z)-J_n(x)|\le C d n^4 e^{n^2}                  \tag{3}
\]
by differentiating the kernels along the segment. Let $N$ be the first level with $d>r_N/(2N^2)$. Then $N\le C (1+\log(1/d))^{1/8}$ for small $d$, by the preceding level. Use (3) on earlier levels and (2) on the tail, whose sum is at most $C r_N e^{2N^2}\le C d N^2 e^{2N^2}$. Therefore
\[
                 |W(z)-W(x)|\le C d\exp(C(\log(1/d))^{1/4})          \tag{4}
\]
uniformly on $E$ in the closed half-plane. The real part of the boundary value at $x$ is the true value after the Cauchy subtraction. Its regular remainder is exactly linear with real coefficients. Thus even an unrestricted almost linear displacement of this quality does not force a finite price.

## Polar tangents and inversion recentering

Fix $x\in E$. Pass to a subsequence along which the shifted grid $(t_{nj}-x)/r_n$ converges locally to $\beta+\mathbb Z$. On compact subsets of the open half-plane,
\[
 \begin{split}
  \frac{\Im W(x+r_n\zeta)}{r_n e^{n^2}}
    &\longrightarrow\sum_{j\in\mathbb Z}\frac{\Im\zeta}{|j+\beta-\zeta|^2},\\
  e^{-n^2}W'(x+r_n\zeta)
    &\longrightarrow\sum_{j\in\mathbb Z}\frac1{(j+\beta-\zeta)^2}.
 \end{split}
\]
Indeed the earlier terms vanish by (3) and the derivative estimate there, using $\Im J_l(x)=0$ at every $l$. The tail vanishes by (2) and Cauchy estimates. At the current level approximate each translated bump by its mass on the scaled compacta and dominate both tails by $C/(1+j^2)$ after indexing from a nearest point. Subtracting the real center and normalizing the height gives a whole-plane limit whose real boundary measure is purely atomic. Recenter again above one of its atoms at decreasing positive heights to obtain the normalized inverse Möbius map. This is compatible with (1), the positive length set $E$, and the exceptionally strong access estimate (4).

No pressure or neighboring physical chart has been assigned in this example. In particular the analytic angular model cannot be used to assert the true physical possibility of a zero price. To exclude it one needs more than the fixed-density estimates and a polar carrier condition.
