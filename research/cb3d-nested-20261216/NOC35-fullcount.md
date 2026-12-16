# NOC35-06. Retaining the original count above one in the strengthened test

Here is a sharper version of NOC35-05 that **does** cover the threshold $|y|>1$. Use the same fixed divisor with $0<b<1/12$, for example $b=1/16$. Replace the second term of (1) in NOC35-04 by
\[
                            \exp(\exp((\Re w)_+/3)).
\]
Then the right barrier is $r=3\log L$, $L=\log n$. This puts it far enough to control the entire contact count on the right and still keeps the full low fiber inside the compactum on the left.

Indeed at right contacts with $|w|\le L^2$ one has $|h|=L^3/|w|\ge L\to\infty$, so all their roots are below one, by the uniform fixed-divisor limit. The tail beyond $L^2$ is exponentially small in $L$ even with count and weight by the strip and Jensen argument in NOC35-04 §2, since $r\le\sqrt L$ eventually. On left contacts with $|w|\le L^2$ one still has $\Re w\le-L+O(\log L)$ and $\log |w|\le2\log L$. The inequality forcing every distinct additional root into $\Re v>r$ in NOC35-05 now uses
\[
               |Q(w,v)|^2\le C L^{12 b}=o(L)
                        \quad(\Re v\le r).
\]
It is valid by the new choice of $b$. Thus the one-sided low-label conclusion holds uniformly off an exponentially small unconditional probability in $L$, with no mass in an intermediate fixed band on either side off that exception. The right-side low-label counterexample at $v=v_0+o(1)$ in the last paragraph of NOC35-05 works for this $r$ and $b$ unchanged, on a set of probability tending to at least $1/2$.

The elementary side comparison (4) of NOC35-04 holds for $b_L=r$ and $(1-\epsilon)r$ by the same two barriers $-L\pm C\log L$, since the error $O(e^{-c L})$ is $o(r/L)$. The early price divided by $n$ on the restricted side is again bounded by $\exp(L^{1-\epsilon}-L)$ from the second term. The subsequent normalized $Y$ annulus sees only the fixed value $e$ from this term. Thus the complete proof of NOC35-04 §§2–3 applies with
\[
           \ell_n=1/r,\qquad
           \alpha_n\sim\beta_n\sim r/L,\qquad
           f_n\sim r,\qquad D_n\sim\log r .
\]
In particular the threshold is the original $1$ and $f_n/D_n\to\infty$. The two-sign first-height record law and all bounded-factor comparisons in NOC35-01 hold. For any $q>0$,
\[
          \Pr\left\{ \log\log Q_s < q\log s\right\}
                          \longrightarrow\frac{3q}{1+3q},
\]
by using the right barrier $3q\log s$ for the second term up to the first height $s$, the other record being at most $s+O(1)$ there. Hence all fixed powers of $s$ are still surpassed in probability. The failure on the complementary side remains a direct violation of the full physical NPA27-model bound, as required for this purely analytic countertest.
