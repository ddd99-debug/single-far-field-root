# NBS46-3. Signed tests force analytic interpolation from the ordinary outputs

Use the two complete physical ovals, true ordinary uniqueness and notation of NBS46-2. The following argument concerns the full inaccessible set $I$ only. If $|I|>0$, put $d\ell_\xi=d\theta_\xi/(2\pi)$. For every $p\in O_A$ off the other wall, let $d(p)$ be the number of physical oval interiors containing $p$, either one or two. There is a real measurable weight $b_p$ on $M$, $|b_p|\le1$, such that
\[
 d(p)\, P_\eta(\bar p)=
       \int_M b_p(\xi)P_\xi(p)P_\eta(Y(\xi))\,d\ell_\xi
                                  \quad\text{for a.e. }\eta\in I.    \tag{1}
\]
The same weight works for every datum supported on $I$. The assertion is an equality with a bounded signed weight, stronger than the lower bound of NBS46-2.

## 1. Signed harmonic inequality

Take real signed bounded $f$ supported on $I$ and $u=P f$. Instead of the nonnegative test of NBS46-2 use
\[
                         U=\max(|u(\bar x)|,|u(y)|).
\]
It is nonnegative bounded subharmonic. On joint departures its limit is zero since both $I$ and its reflection are inaccessible. On the two ordinary lists the proof of NBS46-2 applies with terminal value $|u(Y)|$ or its reflected counterpart. Along a genuine oval put $v(z)=u(\bar z)$. The jump density of $\Delta U$ is $2|\partial_n v|$ wherever $v$ is nonzero: choose the common sign locally on the two branches and use the reflected normal derivatives. Zeros on an analytic oval are isolated unless $u\equiv0$, by the Dirichlet problem inside that oval and holomorphic uniqueness of the gradient. Thus discarding them does not affect the lower estimate. Since
\[
 \int_{\partial O_i}\!\big(|v|\,|\partial_n s_p|+
                 s_p|\partial_n v|\big)\,d\ell
 \ge \left|\int_{\partial O_i}
                  (s_p\,\partial_n v-v\,\partial_n s_p)\,d\ell\right|,
\]
the same computation gives
\[
         d(p)|u(\bar p)|
                    \le\int_M P_\xi(p)|u(Y(\xi))|\,d\ell_\xi .      \tag{2}
\]
In the real $L^1(M,P_\xi(p)d\ell_\xi)$ space, $u(Y)\mapsto d(p)u(\bar p)$ is therefore a well-defined bounded linear functional of norm at most one on the subspace of such traces. Hahn–Banach and $L^1$ duality give $b_p$. Fubini and the arbitrary datum on $I$ give (1).

## 2. Local support separation

Let $K$ be the closed essential range in the closed disk of the ordinary positions $Y(\xi)$, using length on $M$. Suppose an open arc $J$ of the unit circle is disjoint from $K$ and $|I\cap J|>0$. Then **no path avoiding $K$ can join this arc through the disk to any point of $O_A\setminus K$**. In particular the ordinary positions must separate any such arc from the full outer region in disk coordinates up to the inner obstacle.

Indeed replace the Poisson function $P_\eta(q)$ by the rational function
\[
                  R_q(z)=\frac{z(1-|q|^2)}
                                       {(z-q)(1-\bar q z)}
\]
in $z$, agreeing on the unit circle, with $R_0=1$. In the disk away from $K$, and through smaller neighborhoods of $J$, the right hand side of (1) extends holomorphically by the same integral. The reflected poles $1/\bar q$ stay away on smaller neighborhoods of $J$. The weighted measure is finite. By identity on a positive-length subset of $J$ this continuation must equal $d(p)R_{\bar p}$ throughout the adjacent component in the disk, omitting its possible pole. The set $K$ and the oval interiors are invariant under conjugation. For any nonzero $\bar p\in O_A\setminus K$ in that component and off the other wall, the pole at $\bar p$ has nonzero residue, impossible. The other points are excluded by openness, taking a nearby such nonzero regular pole. This argument does not require a common choice of $b_p$ at different poles.

## 3. An explicit exclusion when the ordinary marks cannot approach the circle too often

The inaccessible set is null if for some $c>0$
\[
     \int_M \exp\!\left(\exp\!\left(\frac c{1-|Y(\xi)|}\right)\right)
                                                    d\ell_\xi<\infty .  \tag{3}
\]
In particular it is null if the essential range is contained in any ordinary compact. This condition is not assumed in the original problem. It identifies a necessary shallow-output obstruction to inaccessibility.

Suppose $|I|>0$. Use (1) at $p=0$ with $d(p)=2$. The real function
\[
              a(\theta)=\int_M b_0(\xi)P_{e^{i\theta}}(Y(\xi))
                                               \,d\ell_\xi-2
\]
vanishes almost everywhere on $I$. For $d=1-|q|$ the Poisson kernel continued to angular imaginary parts of size $d/4$ has modulus $\le C/d$ by its two geometric denominators, since $(1-d)e^{d/4}\le1-d/2$. Hence its $n$-th angular derivative has norm at most $n!4^n C d^{-n-1}$. From (3), for $m\ge1$,
\[
 \int_M (1-|Y|)^{-m}\,d\ell\le C_0(C_1\log(m+2))^m.
\]
For example maximize $v^m e^{-\exp(cv)}$ for $v\ge1$: the maximizer has $cv e^{cv}=m$ or is the endpoint. Differentiating under the integral therefore gives a smooth $a$ with $\|a^{(n)}\|_\infty\le M_n=C_2 C_3^n n! (\log(n+3))^n$ after adjusting constants. Its derivatives vanish simultaneously at some point, since otherwise at an accumulation point of zeros the first nonzero derivative would give an isolated zero.

Here is the needed elementary uniqueness argument. The ratios $\mu_n=M_n/M_{n-1}$ are increasing because $s\log\log(s+3)$ is convex for $s\ge0$, and they are bounded above by $C n\log(n+3)$ by its first derivative. Thus $\sum1/\mu_n=\infty$. Define
\[
             B(x)=\sup_{j\ge0}\frac{|a^{(j)}(x)|}{e^j M_j}.
\]
It is continuous since the tails are bounded by $e^{-j}$. Taylor's formula up to derivative order $q$ gives
\[
            B(x+h)\le\max(B(x),e^{-q})\exp(e\mu_q|h|)
\]
for every integer $q\ge1$. In fact for $j<q$ use the derivative values at $x$ up to order $q-1$, then the bound $M_q$ for the remainder, and $M_{j+l}/M_j\le\mu_q^l$; for $j\ge q$ use the tail. On any finite interval from a zero of $B$ to a positive value, the first crossings of levels $e^{-q}$ and $e^{-q+1}$ would therefore be separated by at least $1/(e\mu_q)$. Summing over large $q$ gives a contradiction. Hence $a=0$ everywhere. Its angular mean, however, is $\int_M b_0\,d\ell-2<0$, impossible.

Equation (1) does not in general imply unrestricted analytic continuation in the boundary variable: ordinary positions can approach the circle, and their closed essential range can separate the test arcs. The argument gives no unconditional rate for the distribution in (3). Nor does it replace the nonzero joint probability on an invariant set with no ordinary departure but genuine joint traffic.
