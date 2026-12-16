# N434. A sign switch with nonlattice displacements must consume disk depth

Use the divergent case of NHI50-2..7 on the true finite expanding one-sheet alternative. Take the initial low parent $a$ of the selected nonlattice pair and let $X$ be its disk coordinate. The initial parent may itself be downstream. Write
\[
                 B(t)=\log\frac1{1-|X(t)|^2}.
\]
Let $S^w$ be the earlier fixed weak hit in NHI50-7, and $[T,S_n]$ the final continuous strong band. Geometry, launches and both bands have the retained positive normalized mass of those results. The following strengthening applies on these events:
\[
 \lim_{\eta\downarrow0}\limsup_{L\to\infty}
  \frac1{A_L}\int_1^L
       \Pr\{ \text{retained},\ B(S_n)\le B(S^w)+\eta n\}\,dn=0.       \tag{1}
\]
In particular this refers to the actual intermediate growth since the earlier hit. It does not follow just from a linear lower bound at the final contact. No uniform bound on the initial or final depth is needed. The two ends cannot execute a full switch in an angular burst of depth increment $o(n)$ on positive normalized mass. We give the proof using a family of traced holomorphic differentials. This avoids locating a large derivative at a random regular level or assuming that different lifted critical points are separated.

## 1. Lists on a stopped interval

Use the $a,t$ convention of N404, signed coefficient $\kappa=\pm k$ for the final sign. Let $A$ be the high argument over $a$. At $S^w$ retain all low paths of the selected length $m$ from $a$ ending in a parent with a high child. Denote the resulting low endpoints by $c_i$ and their high arguments by $C_i$, $1\le i\le l$, counting ordered multiplicities. Include the selected pair. All choices at this time are among bounded lists with the prescribed compact-launch counting. On the retained events low paths remain exponentially close to their initial physical positions and their disk depths $t=-\log|X_j|$ stay exponentially small (NHI50-5 and the depth gambler bound). All highs may be kept in
\[
                         \epsilon n< |A|,|C_i| <K n                \tag{2}
\]
throughout $[S^w,S_n]$, with arbitrarily small normalized loss by N410, summed on the finite lists. For other high children in the tree take the same restriction. Use relaxed stops on these conditions and the compact physical low collars before testing any subsequent success. All other descendants through this depth are included to specify the full partition. In particular (2) can be tested continuously, with earlier loss allowed. A fixed $K$ as in the retained mass and a sufficiently small $\epsilon$ suffice. The integrated price of reaching $S^w$ before testing any further requirement is $O(A_L)$ since it implies the absolute hit at the fixed fraction $\alpha_0 n$.

On this interval define
\[
 D_i=\frac{A-C_i}{n},\qquad
 H_i=\kappa(A+a-C_i-c_i)+\log(A-a)-\log(C_i-c_i)
\]
using continuously followed logarithms. Only $dH_i$ matters for the analytic traces. At $S^w$ all $\Re D_i=O(\log n/n)$ by the earlier single-sign transmission. During the final band each $H_i$ stays within $e^{-c n}$ of some single element of the appropriate lattice, for a fixed $c>0$. Indeed use NHI50-4..5 with a small fixed $\chi$ for all leaves and apply the strong comparison of NHI50-6 or N416 §3. For clarity, one may instead use NEE51-4 §2 on the whole band for the low-to-low transmission with error $O(e^{(1-\kappa_1)n})$ in amplitude for fixed $\kappa_1>0$. NHI50-1 §4 gives the same high-plane comparison at any stop of the band, since all the short histories cost at most $(1+\zeta)n$ and all positions have the motion and separation bounds there. The terminal-segment and earlier-leg errors use the full two-sign ceiling, choosing $\zeta$ small as in that proof. Test these estimates at a first violation at a slightly larger error. The high arguments stay above $(1-\chi)n$ in the signed plane exponent, so choosing $\chi<\kappa_1/4$ gives exponential relative accuracy. Multiply the squared comparisons along each word, with signs $(-1)^m$, to get the assertion for $H_i$. The true entire terms have log price $o(n)$ in the bounded low and linear high tests. Continuity forbids a change of lattice element. The estimates require only a sufficiently short final band of fixed positive width as permitted in the selection of NHI50-5.

On the other hand for arbitrarily small normalized loss, at some time between $S^w$ and $T$,
\[
                            \max_i|\Re D_i|>\gamma                 \tag{3}
\]
with $\gamma>0$ small fixed. This is the estimate in NHI50-7 §2: use the nonlattice pair, the earlier measurable lower bound $\exp(-o(n))$ for the other comparison, and the upper bound $O(\gamma n+\log n)$ for its log until (3). The cost for the required exponentially small final value without (3) is at most $C\gamma+o(1)$ after integration and normalization. The low freezes there can be undone at exponential accuracy. Thus one may take $\epsilon,\gamma$ fixed throughout the proof of a bound and send them down after the depth test.

## 2. A differential independent of branch cuts

For $0\le p<l$ use the actual analytic differentials
\[
                       J_p\,dX=\sum_i D_i^p\,dH_i .                \tag{4}
\]
Locally these are traces over the indicated finite words, with multiplicities. They are holomorphic in the base neighborhood even across ramification. Indeed no bare logarithm occurs in $dH$, and on a normalized ramified disk the trace of a holomorphic differential is holomorphic below by expansion in the local root coordinate. The initial high leaf is uniquely large over its input. The high versus low partitions on the other lifted slots are stable in
\[
                 |X'-X|< n^{-q}(1-|X|),                            \tag{5}
\]
with $q$ fixed sufficiently large, using enlarged buffers. To see this, apply NEE51-5 §1 successively to the finite projections as in N428. At each step the pseudohyperbolic variation exponent $1/d^2$ is available up to constants and cluster sizes. After the fixed number of steps all movements can be made $o(1/n)$ in this metric. This last precaution keeps the high coordinates in their enlarged buffers by the simple pole of $\psi$. The full partition, the large root at the base and (4) are continuous on the stopped path. Only local analyticity is required.

Uniformly at each stopped point,
\[
                        |J_p|\le C n^{q+1} e^{B}.                  \tag{6}
\]
Rescale (5) to a unit disk and take a smooth cutoff supported on the disk, one through radius $3/4$. The Dirichlet integral of a holomorphic coordinate of modulus at most $M$ on the lifted smaller disk is bounded by $C l M^2$: integrate $\Delta |F|^2=4|F'|^2$ against the pulled cutoff, moving the Laplacian onto the cutoff and using the finite degree in its integral. This computation is on the normalization, counting multiplicities, or in local coordinates with vanishing small-circle flux at branching. Apply to $A,C_i,a,c_i$ with bounds $O(n)$ or $O(1)$ and use (2) for the logarithmic denominators. By Cauchy–Schwarz over the finite lists the traced form in scaled coordinates has $L^2$ norm $O(n)$, so its coefficient at the center costs $O(n)$ by holomorphy. Undo the scaling to get (6).

## 3. Macroscopic displacement forces a large traced derivative

Write $B_0=B(S^w)$. Conditional on the start at $S^w$, the remaining disk clock of $X$ is at most $\exp(-2B_0+\zeta n)$ off exponentially small errors for any fixed $\zeta>0$. Indeed extend the ordinary projection to its own lifetime for this bound and use a supporting half-plane and the reflection principle in the normal coordinate. An earlier death is allowed. Up to any stopping under the buffers and until $T$, the difference
\[
 \int_{S^w}^t J_p\,dX-\frac{\kappa n}{p+1}
            \left[\sum_i D_i^{p+1}\right]_{S^w}^t
\]
is bounded in probability uniformly after the start. In fact it is a finite sum of analytic martingale integrals with bounded coefficients against the bounded low coordinates and the scaled highs $A/n,C_i/n$, by (2),(4). Each marginal has bounded expected remaining quadratic variation until the stopped end by the bounded martingale identity. The assertion for the whole interval follows by the maximal inequality. We may label continuously off polar branch values. The integrals have no Itô correction for products of holomorphic coordinates.

At (3) at least one of the power sums of orders $1$ through $l$ differs by a fixed positive amount from its initial value. Otherwise compactness and Newton's identities would identify an all-imaginary limit multiset with one having an entry of nonzero real part. Hence outside a conditional $o(1)$ loss, on the indicated successful event some $J_p$ attains
\[
             U=\log\max(1,\max_p|J_p|)\ \ge B_0-\zeta n              \tag{7}
\]
before or at $T$. Otherwise the integrals through the disk clock cap have second moments at most $C e^{-\zeta n}$ by stopping at (7). All stopped estimates may be made for each candidate ancestor, sign and length, integrating the losses against the price of reaching $S^w$. The test is not conditional on success.

## 4. The final band forces a fall in the same trace

On the event of (1) we can impose $B\le B_*=B_0+2\eta n$ throughout from $S^w$, off an exponentially small conditional loss. After first attaining $B_*$, retreat to $B_0+\eta n$ costs $O(e^{-\eta n})$ by the disk depth gambler estimate. With this upper cutoff the disk clock spent on $[T,S_n]$ is at least $\exp(-2B_*-\zeta n)$ off another exponentially small loss. Indeed $A$ is a single holomorphic branch on (5), so $|dA/dX|\le C n^{q+1} e^{B_*}$ throughout up to the cutoffs. Its displacement on the band is at least a fixed positive multiple of $n$. Use the martingale maximal inequality after $T$ stopped at the proposed small clock and the earlier cutoffs.

Throughout the same band the stochastic integrals $\int_T^t J_p\,dX$ are at most $e^{-c n/2}$ in modulus outside exponentially small losses, decreasing $c$ if needed. Use (4) and integrate by parts against $H_i-H_i(T)$, which stays within $2e^{-cn}$. The remaining integral is against $D_i^p$ on this segment, a bounded analytic martingale under the buffers with bounded expected quadratic variation. Stop at first loss of the phase bound with a factor of three slack. This proves the estimate before any realization of the final event is imposed. It follows that the bracket in the $X$ clock of each such integral (the bracket of a real part) is $\le e^{-c n/2}$ on the band outside negligible losses. Indeed a time-changed Brownian motion run to this bracket has probability $o(1)$ of remaining within the indicated exponentially smaller radius, independently of the actual filtration-dependent killing.

Summing the brackets, and comparing with the lower clock bound, at some time of the band one must have
\[
                           U\le B_*-c' n                          \tag{8}
\]
for fixed $c'>0$ independent of $\eta,\zeta$ small. Take $c'<c/8$ also smaller than half the uniform depth floor $B_0/n$ on the retained events, and $\zeta<c/8$. Otherwise at each time the sum of squared coefficients is at least $\exp(2B_*-2c'n)$, contradicting the upper bound on the integrated sum. These comparisons concern only observed intervals and allow $X$ to be a later vertex of the original launch.

## 5. Sampling after (7)

The function $U$ is subharmonic in $X$ on the continued charts. Start at the first attainment of (7) from $S^w$ with $B_0$ observed there. Until the relaxed cutoffs, including the depth cap, (6) bounds $U$ by $B_*+C\log n$. Stop on (8), or earlier at a cap, loss or terminal time. By nonnegative superharmonic sampling for the difference from the upper bound, the probability of the drop before the cutoffs is at most
\[
               \frac{(2\eta+\zeta)n+C\log n}{c'n+C\log n}.
\]
One can localize on finite interior times for this estimate. The random start cost is bounded above by that of reaching $S^w$, summed over the fixed choices. Thus first let $L\to\infty$, then let $\eta,\zeta$ decrease to zero and remove the auxiliary $\epsilon,\gamma$ losses of §1. This proves (1).

The logarithmic derivative of a single high root over the initial projection was used only under the actual low/high separation on the continued list, never on an inverse projection through its own critical values. The derivative trace precludes a rapid switch, but any prescribed positive *proportionate* advance in depth still allows a positive price. N432's drop of the opposite primitive is a different event and cannot be charged independently by multiplying the two upper bounds.
