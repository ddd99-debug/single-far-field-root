# NOC35-03. How expensive the still-uncontrolled first height histories would have to be

Use NOC35-01 and NOC35-02, with their actual two-sign profile, full symmetric incidence and unit plane. There is no selection of levels below. For the first true height circle put
\[
        Q_s=\sup_{u\le\theta_s,\ |X_u|\le1/4}\log^+ J(X_u).
\]
This is a record of the **log** profile, not the derivative price evaluated at the terminal point. It is almost surely finite for each fixed large $s$: the hitting time is finite by recurrence, and the continuous path on this finite interval misses zero. Put $d_n=\operatorname{cap}(K_n)$, $\beta_n$ the actual occupied probability of NOC35-02 and $f_n=\mathbb E H_0(X_{\tau_n})\sim\beta_n\log n$.

### A power comparison

Fix $0<\gamma<1$. Then
\[
             \Pr\{Q_{n^\gamma}<n\}
                  \le\Pr\{\theta_{n^\gamma}\le\tau_n\}
                  \le(1+o(1))\frac{\beta_n}{\gamma}.                  \tag{1}
\]
Moreover, along any levels with $\beta_n\le\beta_*<\gamma$,
\[
 \begin{split}
 \sup_{B_{n^\gamma}}g_n
    &\le 2\,\operatorname{arctanh}
                 \left(\tan(\pi\beta_n/2)
                           \{\cot(\pi\gamma/2)+o(1)\}\right),\\
 \log\frac{\operatorname{cap}(\operatorname{fill}(B_{n^\gamma}\cup K_n))}
                {d_n}
    &\le (1+o(1))\frac{\beta_n}{\gamma}\sup_{B_{n^\gamma}}g_n .       \tag{2}
 \end{split}
\]
In particular if $\beta_n\to0$, the first bound is $\le(\pi\cot(\pi\gamma/2)+o(1))\beta_n$, and the capacity increase is $O_\gamma(\beta_n^2)$.

Indeed the Poisson majorant of the whole $H_0=\sum\log^+|a|$ in N213 gives $\Pr\{\theta_s\le\tau_n\}\log s\le f_n$ for any fixed pair of sufficiently large levels, by stopping first at either set. This proves (1). For (2) at every attaining point over $\partial B_{n^\gamma}$ with depth at least $n^{-2}$ repeat the strip proof of NOC35-02 §1. The starting height $v=a/n$ now has modulus $n^{\gamma-1}$. The initial radial transport, uniform occupation bound and strip deviation probabilities there are unchanged since $a\to\infty$ and $|v|\le1$. The Green bound at the initial point is
\[
              G_{S_n}(v,0)=(1-\gamma)\log n+O(1)
\]
uniformly in its argument. With the same denominator $\log n-O(1)$, the probability of a blank contact is thus at most $1-\gamma+O(1/\log n)$. Poisson rearrangement as in (3) there gives the asserted arctanh bound, including the previously omitted depths since $\beta_n\log n\to\infty$. The strict margin $\beta_*<\gamma$ keeps the argument bounded below one. The maximum principle and the mean from infinity on the filled union prove (2) using (1).

### The invisible histories

If $\bar\beta=\limsup_n\beta_n<1$, then for every fixed $1<p<1/\bar\beta$, with no upper restriction on finite $p$ when $\bar\beta=0$,
\[
       \liminf_{s\to\infty}\Pr\{Q_s\ge s^p\}\ge1-p\bar\beta>0.         \tag{3}
\]
This is (1) with $n=s^p$. The levels are real as in the underlying short test. If instead the limsup is only taken over a subsequence of levels $n$, use the corresponding sequence $s=n^{1/p}$. In particular as $\beta_n\to0$, almost all unconditioned first height histories already incurred a log profile record exceeding every prescribed fixed power of that height, in probability. A bound at even **one** power $p>1$ in probability on those unconditioned prior records would force $\liminf_n\beta_n\ge1/p$.

The comparison is compatible with NOC35-01. On a selected sequence write $s=\gamma n$, with fixed $\gamma>0$. For every fixed $c>k\gamma/2$ and every larger fixed $C$, (8) in that note gives
\[
             \Pr\{Q_s<cn\}\sim\alpha_n,\qquad
             \Pr\{cn\le Q_s<Cn\}=o(\alpha_n).
\]
Indeed the Brownian circle is strictly inside the indicated strip. Thus the bounded-price part of the distribution has the limiting mass already specified at every sufficiently large fixed scale factor. A residual unbounded-price part, if present, cannot be recovered by simply enlarging that factor **after** taking the level limit.

None of these statements asserts that the terminal derivative price is large on every expensive history. The projected path may have crossed a much larger profile level while all its roots were tiny, and returned before acquiring a large label. The estimates in this note force an unusually expensive history if occupancy tends to zero. They do not exclude such histories for the actual two-wall equation.
