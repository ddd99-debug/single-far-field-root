# NST35-3. An entire-fiber arrival argument and the true high-star bound

We work on exactly the actual single axial puncture alternative of NST35-1, with the full symmetric reduced marked incidence and the two genuine signs. Use $s_n=-\log\operatorname{cap} K_n$, $v=\log n$, $f_n=f_n(1)$ and $\alpha_n$ of NST35-1, with $s_n=o(f_n)$ and $f_n\sim\alpha_n v$. There is a strengthened sufficient regime for simultaneous stars of unbounded size:
\[
              \limsup_{n\to\infty}\frac{f_n^2}{s_n\log n}
                   =+\infty .                                          \tag{1}
\]
This uses the actual entire Green trace and is not restricted to the lower estimate from radial maximal height. Equivalently, absence of the unbounded stars in NST35-2 forces
\[
             f_n\le C\sqrt{s_n\log n},\qquad
             \alpha_n\le C\sqrt{\frac{s_n}{\log n}}
                 \quad\text{at every sufficiently large level}.       \tag{2}
\]
In particular by NST35-2 the latter bound is $O(\sqrt{\log\log n/\log n})$. Here a star has one common center, distinct adjacent low leaves and actual high marks on those leaves, with **all** the point, sign, path and price conclusions in NST35-2. High marks on different leaves are not required to be different.

## 1. Choosing the initial list

Take $n$ usable in the sense of NST35-2, let $h=n^{3/4}$, $L=n-16h$ and $m=n-2h$. Put $s=s_L\sim s_n$, by (3) in that note. Begin the center $b$ uniformly on $|b|=1$ and stop its planar Brownian motion at $\tau_b(n)$. Write $\rho=\tau_b(L)$, the first hit of $K_L$. For any real $j$ in $[L,n]$, the first $K_j$ hit from this starting law has measure $\omega_j$ by rotational averaging outside that compactum.

Over the initial $b$ all marked heights $x$ have a fixed upper bound by physical escape. Choose a larger fixed $R>4$ so large that $|x|=R$ on the true incidence implies $|b|<1/4$, again by escape. Set
\[
                F_L(b)=\sum_{x\ {\rm over}\ b}g_L(x).
\]
The reciprocal formula of NMA26 gives $\mathbb E F_L(b(0))=f_L$. Keep a finite list of marked normalized germs whose initial sum has mean at least $f_L/2$, including only points exterior to $K_L$. One can truncate to a fixed positive lower modulus and then use compact local finiteness and monotone convergence. The truncation can depend on $L$. At ordinary starts the list does not repeat any marked germ, and can be measurably enumerated by coordinate and mark. Two different radial marks with the same projected pair may be included. As in N213 §2, all the selected germs lift throughout this common path, including the contact points, outside a null event. The normalized germs remain distinct. Unequal projected germs can coincide only at an isolated intersection locally; the projected exceptional values are countable and polar. Distinct normalized points with identical projected germs have cardinality at most two for each projected pair by the true double cover and reducedness.

For each initial germ $x_i$ stop at its first $|x_i|=R$, first $x_i\in K_L$, or time $\rho$, whichever comes first. Call a first $R$ hit **before** $\rho$ and before its $K_L$ contact an arrival. We explain the following estimates, including an additional common stopping rule. There is a count $N$ of retained arrivals for which
\[
        c f_L/s\le\mathbb E N\le C f_L/s,\qquad
                  \mathbb E N^2\le C(v/s)\mathbb E N .                 \tag{3}
\]
Thus no pointwise estimate on the very numerous, arbitrarily shallow initial labels will be needed.

## 2. Green loss and the moment bound

First use no additional stop. The initial Green value of one label is its expected stopped Green value. Indeed $g_L(x_i)$ is harmonic along the lifted motion before hitting $K_L$, and bounded until $R$, so optional sampling applies including the final limit. The terminal $R$ price is $s+\log R+O(\ell_L)$ and the price on $K_L$ is zero. The sum of all the remaining prices at $\rho$ is bounded by the sum over **all** labels over $b(\rho)$ with $|x|\le R$. It has expectation $O(n^{-c_0})$ for some $c_0>0$: use N209 for $|x|<1/4$ and NFA28-gap on $[1/4,R]$, where the Green weight is $O(s+1)$. This includes possible ties with the $R$ circle. Injectivity on the marked normalization is essential in this estimate. It follows that the expected number of arrivals is between $c f_L/s$ and $C f_L/s$.

Write $F=F_L(b(\rho))$ including all marks. We claim
\[
                         \mathbb E(F-4v)_+=o(f_L).                    \tag{4}
\]
In addition to the preceding estimate for low labels, use $g_L(x)=s+\log|x|+O(\ell_L)$ for $|x|>1$. Up to a fixed cutoff $C_0 L$ the upper bound per label is less than $2v$ for large $n$. The mean excess count above one on this whole high set is power-small by NFA28-gap. For labels larger than the cutoff use the same bound plus $\log^+(|x|/(C_0 L))$; the sum of these additional costs has expectation $f_L(C_0 L)=O(\alpha_L)=o(f_L)$ by the outer contour bound in NST35-2 §1. These inequalities give (4).

For the center's Brownian filtration up to $\rho$ consider the uniformly integrable martingale
\[
                 Z_t=\mathbb E[(F-4v)_+\mid\mathcal F_t].
\]
At any stopping time $t\le \rho$, for any sublist of the selected lifts present at $t$,
\[
                  \sum_i g_L(x_i(t))\le 4v+Z_t                         \tag{5}
\]
where the sum is over that sublist. To see this use the unconstrained continuations to $\rho$. The continued $g_L$ is subharmonic with its zero extension, and for each mark its conditional optional sampling inequality holds by N213 §2. In detail $g_L(x_i)\le C_L+\log^+|x_i|$, and the full positive-log trace is bounded by its disk Poisson majorant as proved there. This gives uniform integrability at localizing stops; the starting point is a mixture of ordinary points on the unit circle and the same majorant is integrable under this mixture. The sublist can be chosen from the current history; the terminal marks charge $F$ at most once. Thus the sum is bounded by $\mathbb E[F\mid\mathcal F_t]$, proving (5). No unproved boundary maximum principle for arbitrary untruncated Green traces is needed.

Stop retaining arrivals at the first $Z_t\ge v$, excluding any simultaneous arrivals at that time. The filtration can be taken to be the usual Brownian filtration with independent initial point and continuous martingale version; the hitting-time bound also follows by the ordinary maximal inequality. At such a stop the conditional expected number of possible remaining arrivals, including ties, is at most $C(4v+Z_t)/s$, by (5) and the bounded stopped Green identity for still active labels. By optional sampling and (4) the expected loss is at most $C\,\mathbb E(F-4v)_+/s=o(f_L/s)$. This proves the first part of (3).

At each retained arrival time the conditional expected number of retained arrivals at that time or later is at most $C v/s$, by the same argument, now with $Z_t<v$. All labels making simultaneous arrivals are included in the sublist just before removing any at this time. Sum this conditional estimate over the finitely many indexed arrival events. Every pair is counted in at least one time ordering. Multiplication by two proves the second part of (3), with no assumption of independent arrivals.

## 3. Starting the individual high tests only at arrivals

Write $\alpha=\alpha_n$. We continue the common center up to $\tau_b(n)$ regardless of the stopping rule used only to select arrivals. At a retained arrival we have $|x_i|=R$, $|b|<1/4$ and $b$ is exterior to $K_L$. Its previous motion need not have a well distributed angular position conditionally on arrival. The new $x_i$ motion, in its own clock, is Brownian motion from $|x_i|=R$, conditional on the history. It may be completed after $\tau_b(n)$ exactly as in NST35-1, which does not depend on the bound for the initial radius there except for the harmonic-measure comparison and the initial prices. The start $R$ gives the same comparison and prices.

On this segment impose the $x_i$ high success at $n$ of NST35-2 §1, with the N217 history from its own first $L$ hit. Its conditional probability is at least $c\alpha$. Require also the edge estimates of NST35-1 §2 at $m,n-3h$, temporarily **excluding** the center's angular good-cell conditions. All the other failures cost $o(\alpha)$ conditionally at the arrival. Indeed the $x_i$ good-cell control is uniform from the fixed circle. Both initial Green prices are $\le C(1+s)$ and the distance at arrival exceeds $R-1/4$, so the two stopped positive harmonic tests and the logarithmic separation argument give exactly the prices in that section, regardless of the initial center depth. Choose $\eta_n\downarrow0$ with
\[
     \eta_n\gg s_n/f_n,\qquad \eta_n\gg\log(v)/v
\]
as there, where the ratios tend to infinity. We may choose the terminal lengths at scale $4n^{-8\eta_n}$ as in that proof. These statements are conditional on the **past** at arrival, not on any future path of the center. It follows by summing over the original finite list that the expected number passing so far is at least $c\alpha\,\mathbb E N$.

The two center good-cell requirements, including the added length control at the indicated scale, can be imposed on its whole motion from $|b|=1$ to its corresponding first contacts. These fail on a single event $D$ of probability $O(n^{-c_1}+n^{-4\eta_n})$ by NST35-1 §2. This is smaller than every negative power of $v$. Reinstating these requirements loses at most
\[
             \mathbb E[N\mathbf1_D]
               \le (C v\,\mathbb E N/s)^{1/2}\Pr(D)^{1/2}
                    =o(\alpha\,\mathbb E N)                          \tag{6}
\]
by (3), $f_L\to\infty$ and $1/\alpha=O(v)$. In particular multiple arrivals on the same exceptional center trajectory do not invalidate the estimate.

## 4. One real common point and all levels

For every retained successful arrival the order relations (6) of NST35-1 hold with the $x_i$ first contacts measured since its arrival and the $b$ first contacts measured from the original start. This is because every arrival is strictly before $\tau_b(L)$. Hence the first common $m$ contact selected in NST35-1 §3 is **after all those arrivals**. Its comparison applies to all these edges at once, with the retained true high marks, signs and price bounds. Repetitions of a projected leaf can reduce the count by at most a factor of two, as noted in §1. By (3) and (6) there exists a realization with at least
\[
                              c\,\alpha_n f_L/s_L                     \tag{7}
\]
distinct successful leaves at one point. All choices of a common time are made after testing the paths; the probabilistic estimates used only the individual genuine stopping times. The path and sign estimates at the common point are those of NST35-1 §§3–4.

Finally given any large real $q$ one may select a usable $n\ge q+32 q^{3/4}$ with $n/q=1+O(q^{-c_2})$ by NST35-2 (4), reducing $c_2>0$ if necessary. Then $L\ge q$, $s_L\asymp s_q$ by (3) of that note and capacity comparability, and $f_n\ge f_L\ge f_q$ by monotonicity of the reciprocal Green mean. Since $\alpha_n\sim f_n/\log n$, (7) is at least $c f_q^2/(s_q\log q)$. This proves (1) and (2).

Even this strengthened estimate does not show that unbounded stars must occur, that their high labels are distinct, or that a simultaneous point has the two-sign growing chart required by N203. Low signed-transmission and the pure high estimates enter through N209, NFA28-gap, N217 and NST35-1. No such input is postulated for a mixed Herglotz experiment.