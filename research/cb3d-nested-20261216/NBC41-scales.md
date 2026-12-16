# NBC41-02. Thick final portions and small analytic moments at a density of scales

Use the one-sheet Green domain of NBC41-01. Consider Brownian motion in $D=\mathbb C\setminus L$ with $L$ a nondegenerate compact continuum. Work in a final planar clock after an ordinary restart, and on paths dying at $\xi\in L$ in finite planar time $\tau$. The test $F$ is a fixed holomorphic scalar or finite vector along the lifted path, permitted sign continuation as in NBC41-01. Restrict the **conclusion**, not the process used for estimates, to paths with finite limit $F_*$. For $r_j=2^{-j}$ let $t_j$ be the first time after the restart with distance to $L$ at most $r_j$. For all sufficiently large $j$ the distance at $t_j$ equals $r_j$.

For any $\epsilon>0$ one can take a finite $C$ independent of $m\ge1$ so that for every integer $m\ge1$, on a set of indices $j$ of lower density at least $1-\epsilon$,
\[
 \begin{split}
  &\sup_{[t_j,\tau)}|B-\xi|\le C r_j,\qquad
                   \sup_{[t_j,\tau)}|F-F_*|\le 1/m,\\
  &\sup_{t_j\le t<\tau}
    \left|\int_{\xi}^{B_t} (s-\xi)^l(F(s)-F_*)\,ds\right|
                            \le m^{-1}(C r_j)^{l+1}
                                    \qquad(l\ge0).                 \tag{1}
 \end{split}
\]
The integrals are along the **actual path**, starting at the terminal center by taking a limit of primitives in reverse order. The chart and $m$ may change the good indices. The constant $C$ can be chosen for a fixed prior localization. All assertions hold almost surely. No angular differentiability, nontangential limit or regularity of the continuum is used.

## 1. Uniform tails between successive scales

Stop also at the first exit of a fixed large ball and a fixed finite time. On the paths of interest remove these stops by countable exhaustion. For the estimates cap all $t_j$ by these stops, and use zero increments on degenerate intervals. Work at scales below a fixed small fraction of $\operatorname{diam} L$.

There are constants $c,\theta>0$ such that, conditionally at $t_j$,
\[
 \Pr\{\sup_{[t_j,t_{j+1}]}|B-B_{t_j}|>A r_j
         \ \text{or}\ \sqrt{t_{j+1}-t_j}>A r_j\}\le c A^{-\theta},
                         \qquad A\ge2.                               \tag{2}
\]
Here is a direct proof. Let $b\in L$ be nearest at the start. At every scale $R$ from $r_j$ to $\operatorname{diam}L/3$ there are points $w_s\in L$ with $|w_s-b|=s$ for $0\le s\le R$, by connectedness. A Borel choice is given by the smallest angle in $[0,2\pi]$ at each radius, since the graph in these compact variables is closed. The potential
\[
                     u(z)=\frac1R\int_0^R\log\frac{5R}{|z-w_s|}\,ds
\]
is harmonic off $L$, bounded above by an absolute constant by $|z-w_s|\ge||z-b|-s|$, and nonpositive at distance $6R$ from $b$. At distance at most $R$ it is at least $\log(5/2)$. Optional stopping before reaching the $r_{j+1}$ neighborhood of $L$ or the outer circle therefore gives a fixed positive chance of reaching the neighborhood first. The estimate is for unrestricted Brownian increments before the extra localization stops, which can only shorten the displacement test. Iterating at consecutive scales $6^h r_j$ gives the displacement tail up to diameter size. Beyond that size the displacement is cut off at a fixed bound by the outer localization, so changing the constant proves the same power tail. For the time bound use the displacement estimate at $\sqrt A r_j$ and the mean exit time from a disk of that radius divided by $A^2 r_j^2$.

Fix $a=1/m$. Write $F_j=F(B_{t_j})$, $B_j=B_{t_j}$ and use the adapted integrand $H_j=(F-F_j)/a$ stopped by setting it to zero after its modulus first reaches one on this interval. Include in a random variable $M_j(a)\ge1$ the two normalized quantities in (2) and the supremum over $l\ge0$ of
\[
 \frac1{r_j}
   \left(\sup_{t_j\le t\le t_{j+1}}
     \left|\int_{t_j}^t H_j(s)(B_s-B_j)^l\,dB_s\right|\right)^{1/(l+1)} .
\]
Use the maximum of these quantities and one. The convention is complex Itô integration in the planar Brownian coordinate. On the stopped interval of displacement at most $A r_j$ and duration at most $A^2r_j^2$, the conditional expected squared supremum of the integral is at most $C_0(A r_j)^{2l+2}$ by the square isometry and maximal inequality. Test at $(A^2 r_j)^{l+1}$, sum in $l$, and add (2). Thus for some $p>0$
\[
              \mathbb E[M_j(a)^{2p}\mid\mathcal F_{t_j}]\le C_1
\]
uniformly in $j,a$. The finitely many chart or localization constants can be retained. Taking martingale differences of $M_j^p$ and their conditional expectations gives
\[
               \limsup_{N\to\infty} N^{-1}\sum_{j\le N}M_j(a)^p
                             \le C_2\quad\text{almost surely}.        \tag{3}
\]
Indeed the series of the differences divided by $j$ has summable second moments and orthogonal increments, so it converges and the averaged differences tend to zero. Use the countable intersection over $m$.

## 2. Whole remaining path

For a constant $A_0$ to be chosen take indices $j$ satisfying
\[
                   M_{j+h}(a)\le A_0\,2^{h/2}\qquad(h\ge0).
\]
The upper density of the discarded indices is at most $C_3 A_0^{-p}$, independently of $m$. To see this sum $A_0^{-p}\sum_{h\ge0}2^{-hp/2}M_{j+h}^p$ over $j\le N$. For $j+h\le2N$ use (3) and the geometric sum, while for larger indices the geometric tail is negligible by $M_i^p=O(i)$ from (3). Choose $A_0$ for the desired density. The time intervals converge to the terminal time on the event under consideration since the path stays in the domain on proper compact initial intervals.

On a good index, displacement from $B_{j+h}$ to any later point or the terminal point is at most $C_4 A_0 2^{-h/2}r_j$ by summation. For sufficiently late $j$ on the finite-limit event all the integrand stops for the given $a$ are inactive, and all $|F_i-F_*|$ after $t_j$ are at most $a$. Expand $(s-\xi)^l$ about $B_{j+h}$ on each interval. For the term with $F-F_{j+h}$ use the integral bound included in $M_{j+h}$ and the binomial theorem. For the remaining constant $F_{j+h}-F_*$ use the elementary primitive of $(s-\xi)^l$. For a partial interval the difference of two initial integrals incurs at most a factor two. The result on that interval is at most
\[
                         a(C_5 A_0 2^{-h/2}r_j)^{l+1}.
\]
Summation in $h$ gives (1). The stochastic integrals agree with analytic primitive differences on compact path portions by the holomorphic Itô formula, first in local charts, then by continuation. The random terminal constants are used only in algebraic combinations of these primitives, not as adapted integrands. The estimates imply convergence at the terminal point and also apply term by term to any analytic kernel with geometric coefficient bounds at a sufficiently larger radius.

More generally, whenever $F$ is bounded along a terminal tail, integrals against a bounded analytic family of kernels on separated fixed polydisks have finite analytic limits there on smaller polydisks. This follows by stopping $F$ at fixed bounds, using the square isometry on the finite clock for Taylor coefficients with their Cauchy bounds, and summing the expected suprema on smaller polydisks. This last assertion is also the finite-clock convention of N161 and N258.
