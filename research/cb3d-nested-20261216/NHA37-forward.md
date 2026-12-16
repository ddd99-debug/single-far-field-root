# NHA37-04. Full one-sign forward record transfer up to a preceding low record

Let $q$ be a **free** short winning threshold in $[N,2N]$ and $\theta_q$ its first attainment on the $X$ projection as in NHA37-displacement. The apparent competition with the other sign may kill the path earlier. Keep the initial law from the two actual ovals and any such earlier stop $\tau$ as in NHA37-reverse. For any fixed $r>0$ put
\[
 \mathcal D_q(r)=\left(q-\max\left\{N,\
 \sup_{s\le\theta_q}(-\sigma k\Im Y_s/2+\tfrac12\log N),\
 \sup_{s\le\theta_q,\ |Y_s|<r} a_\sigma(X_s)
 \right\}\right)_+.
\]
On arbitrarily large dyadic blocks, simultaneously with NHA37-01, one has
\[
 \boxed{\displaystyle
 \frac1N\int_N^{2N}
       \mathbf E\,\mathbf1_{\theta_q\le\tau}\mathcal D_q(r)\,dq=o(1).
 }                                                                     \tag{1}
\]
There is no truncation of the shortfall, no exclusion of the horizontal tails, and no premise on how long $Y$ has stayed large. The credit in the last supremum concerns the record at $X$ while $Y$ was small. It must not be replaced without proof by a record at $Y$.

## 1. Layer budget with variable cone radii

First use $r=1$. For each dyadic $T$ with $T_0\le T\le N$ take the cone $1/4<|t|<10M$ on both turns, and $P=\log^+(N^{1/2}\|H_\sigma\|_4)$ on that cone. Here
\[
 M=C_0 N V,\qquad
 V=\begin{cases}
 \log(e T), &T<(\log N)^{40},\\
 \log N, &T\ge(\log N)^{40}.
 \end{cases}
\]
Use $C_0$ large fixed. By the strip estimate the probability of reaching $|Y|\ge M$ before the global stop is at most $CT^{-10}$ on the first range and $CN^{-10}$ on the second. The estimate NHA37-01 (2) gives
\[
             P\le q+C(1+V^{16})+U_q-c q g_q^\sigma/D_q.
\]
Take $T_0$ so large that $C(1+V^{16})\le T/2$ throughout the two ranges for large $N$. The events $\sup U_q>T$ cost $o(1)$ in the sum with weights $T$ after averaging $q$ as in NHA37-02. On the rest, up to the short hit $P\le q+2T$.

Let $A_{q,T}$ be the real $X$ bracket up to $\theta_q\wedge\tau$ restricted to the small base disk, $U_q\le T$, and
\[
             q-T/3\le P\le q+2T .
\]
The same restriction defines $B'_{q,T}$ with $d[Y]$ in place of $d[X]$. The $Y$ estimate (5) of NHA37-02 still holds since $P$ at each fixed $T$ is fixed throughout the block. The $X$ estimate needed here is
\[
 \frac1N\int_N^{2N}\sum_{T_0\le T\le N}
         w_{N,T}\frac{N^2}{T^2}\mathbf E A_{q,T}\,dq=o(1),
 \quad
 w_{N,T}=\begin{cases}
 V^2,&T<(\log N)^{40},\\
 1,&T\ge(\log N)^{40}.
 \end{cases}                                                         \tag{2}
\]
To see this apply the Green argument of NHA37-02 §2, retaining the current $q$ window and ignoring $g_q^\sigma<e^{-N}$ at exponentially small cost. For each $T$ the $q$ window still has length at most $3T$ for each physical point. The sum of the weights over dyadic $T$ is $O(\log N)$ because the smaller range contributes only $O((1+\log\log N)^3)$. The bounded overlap in $N$ still holds for the union over these $T$. From any retained occurrence, radial propagation at that occurrence to a future cone at most $C N'\log N'$ gives cost
$2N+C\sqrt{N'\log N'}+C\log(N'+N)$, below $2N'/3$ if $N'\ge8N$ and $N$ is large. The second radial argument there is unchanged since all the present cones have the same sublinear propagation error in logarithms. Thus $D_{2N}\le C(1+\log(1/|b|))$ on the physical integration sets. The resulting sum of block costs with weights $1/j$ for $N=2^j$ is finite, as claimed.

## 2. Large and smaller growth costs

Write $D_q=\mathcal D_q(1)$ on the event $\theta_q\le\tau$, and zero otherwise. On $D_q>T$ and the retained events above the final interval $I$ of NHA37-03 lies in the bracket layer, also on the smaller range with its own $M$. In fact $|Y|\ge1$ at the short hit. The terminal cone integration gives $P\ge q-C-\tfrac12\log V$ since the path to the actual anchor has length cost bounded by $C \sqrt{M}\|H\|_4$. All true anchors with $|Y|\ge1$ cost at most $C\sqrt V\,e^{q-T}$, and at $|Y|<1$ the short anchor is at most $e^{q-T}+O(1)$ by the definition of $D_q$. No simultaneous root assumption is imposed at small $Y$.

For $T\ge(\log N)^{40}$ use the projected displacement (1) of NHA37-03. The two components of the stochastic integral of the layer indicator against $dX$ include this displacement as an increment. Therefore the probability of the retained event is at most
\[
 C\frac{N^2(\log N)^{20}}{T^2\min(T,\sqrt N)^2}
                  \mathbf E A_{q,T}+O(N^{-6}).
\]
For $T>\sqrt N(\log N)^{11}$ the required displacement exceeds the small disk diameter for large $N$, so the first term can be omitted. On the remaining large range
$T(\log N)^{20}/\min(T,\sqrt N)^2$ is bounded. Thus summing the preceding probabilities with weight $T$ costs $o(1)$ on averaging by (2).

For $T<(\log N)^{40}$ use $\eta=\delta T/M$ with a sufficiently small fixed $\delta$ and the smoothed moving-center weight of NHA37-03 §2. Use the actual $Y$ as center, with the weight made independent of the center near zero as in that section. This avoids a lower band stop, even during visits to $|Y|<1$. In the latter range the anchor at $1$ is allowed since its distance from the center is bounded. The smoothing has uniform first derivatives of size $O(1)$ and second derivatives $O(\eta)$ for the distance, including in the transition region by differentiation of the radial cutoff. All logarithmic norm estimates of NHA37-02 §3 now apply with
\[
 N^{1/2}\|VG\|_{4,w}\le C\eta^{-1}\left(E^{1/4}
                 +\sqrt{\eta N V}\, e^{q-T}\right)
      \le C'\eta^{-1}(E+D_0)^{1/4},
\]
where $E=N^2\int |H|^4 e^{-4\eta\mathscr D}$ and $D_0=e^{4(q-T/2)}$. In this expression $VG$ denotes the true mixed coefficient $(-k^2/4+1/(4(t-X)^2))G$, while $V=M/(C_0 N)$ in the numerical bound. The terminal weight loss is at most $C\eta M$ and the additional terminal logarithm $C+\tfrac12\log V$ is absorbed by $T/10$ for large $T_0$. Integrate the indicated drift bound and use the maximal inequality on the whole adapted layer with the anchor cutoffs, exactly as in NHA37-02. The retained probability is bounded by
\[
 C\frac{N^2 V^2}{T^3}\mathbf E A_{q,T}
           +C\frac{T}{N^2 V^2}\mathbf E B'_{q,T}.
\]
After weighting by $T$, summing and averaging, (2) handles the first cost. The second is $O((\log N)^{120}/N)$ by the $Y$ clock bound. The excluded large horizontal tails contribute at most $C\sum_{T\ge T_0}T^{-9}+o(1)$.

For bounded positive shortages note that $|Y|\ge1$ at the short hit. If also $|Y|\le cN$ for $c>0$ sufficiently small, the prescribed weighted value is at most $e^{q/2}$ for large $N$. This contradicts the short maximum by integration of $H$ outside a set of vanishing averaged probability, by NHA37-01 (4). The remaining larger heights cost $o(1)$ probability by the Green martingale up to $K^\sigma_{2N}$ in the $Y$ coordinate. This proves (1) by dyadic summation followed by increasing $T_0$.

For $0<r<1$ repeat with the cone inner radius $r/4$, a sufficiently small base disk and cutoff, and replace the low-state cutoff 1 by $r$ in (2) of NHA37-03 (use overlapping limits $r/2$ and $2r$). The anchor in the lower regime remains the short test $t=1$, and in the upper regime the actual $|Y|\ge r$ has the same upper bound. The bounded-shortage argument uses $r\le |Y|\le cN$ with the indicated inner radius. All constants may depend on this fixed $r$. For larger $r$ the comparison follows by monotonicity. Diagonal selection allows any countable list of fixed choices.

## Scope

The profile reset and the two-state Green comparison are needed because knowing just the probability of reaching a strip bank would not control a gap of order $N$. Formula (1) compares records only. It does not assert instantaneous closeness of the final $Y$, and does not allow evaluation at the random last winner under an opposing threshold. The remaining credit for low reentry in $\mathcal D_q(r)$ may transfer the required discrepancy to an earlier low pair. Neither (1) nor its reverse in NHA37-01 proves that an actual double wall is impossible.
