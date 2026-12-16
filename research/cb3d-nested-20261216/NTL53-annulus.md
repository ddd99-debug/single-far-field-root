# NTL53-02. A small-probability forbidden set on a truncated output annulus

Use the eligible representative, notation and incidence choices of NTL53-01. Write $R=2^{-N}$. Fix any $0<\alpha<1/2$ and put $\delta=e^{-N^\alpha}$. In the log rectangle
\[
   w=2R e^v,\qquad -1<\Re v<2,\qquad
                      \delta/100<\Im v<\pi-\delta/100               \tag{1}
\]
consider the following bad set.

* Include points outside the fixed regular intrinsic component for the terminal frozen test at $c$, with the angular, physical, intrinsic memory and ordinary inverse clearances of N376, or where these clearances fail. The pointwise tests may use a fixed smaller safety margin.
* Include points with $|G^{(j)}|>\exp(D_3(N))$ for some $1\le j\le\ell-1$ on that component.
* Include points with $|J(w)|\le R\exp(-D_5(N))$.

For all large $N$ with a center $w_0$ as in NTL53-01, every compact subset of the bad set has Brownian hitting probability $o(1)$ before rectangle exit from one test point in a fixed compact interior portion of (1), uniformly in the subset. Consequently an ordinary $w$ Brownian motion started at $|w|\le 2R$ has probability at most
\[
                               C e^{-c/\delta}                     \tag{2}
\]
of crossing to $|w|=4R$ before the real edge while lying in the bad set whenever $0<\Re v<\log 2$ and $\min(\Im v,\pi-\Im v)>\delta/50$. The actual test motion may be stopped earlier. It need not be the motion that supplied the lower test, and need not retain any of its additional inverse supports.

## 1. A high-probability intrinsic upper test

At the original hit $w_0$ consider a fresh continuation of the **entire** supporting ordinary germ, in the last projection clock. With probability $1-o(1)$ it has the following properties until the projected motion leaves (1).

1. The selected continuations remain in the fixed charts, with the true agreement equations and no earlier loss.
2. The state displacement from the original terminal state is $\le R e^{C D_2(N)}$.
3. At points of (1) all the derivatives specified in the second bad test are at most $e^{C D_2(N)}$.

To justify this conditional assertion take the actual positive path events on fixed rational restarts and countably chosen finite supporting diagrams as in NPR47-03 and N361. Require the terminal simultaneous histories, the required regular pivots and all the late estimates of NTL53-01 §1 with fixed enlarged constants. Include the remaining-oscillation estimates at every sufficiently late point measured from the current value, which are consequences of the physical clock and state estimates there. The conditional probability of such an event from the current lifted motion tends to one on the event, by martingale convergence in the ordinary motion stopped at lifetime. The supporting histories here are fixed **before** the fresh trial. On the event the supports survive to the common projected endpoint, so an interior trial exit from (1) occurs before loss. The state from $w_0$ to the current point on this event differs by at most the remaining-oscillation bound from $w_0$. The initial state at $w_0$ differs from the original terminal state by the same order, giving 2. This does not require the fresh terminal state to equal the original one. For 3, heights in (1) are between $cR\delta$ and $C R$, so the logarithmic depth has magnitude $O(N)$ at all the tested points. Use the all-time bounds on the event. The prospective center's horizontal offset and rectangle may depend on the original final angle: the conditional event just used controls the remaining path for **all** points of the specified depth range, independently of the prospective horizontal cutoff. The fresh Markov probability is evaluated at the actual current state. This avoids conditioning a fresh Brownian motion on a specific terminal angle.

The frozen residual is intrinsic in $w$ by N376. The agreement $R_{\ell-1}=0$ holds on every genuine continuation used above (for $\ell=1$ it is the original equation). By the separated profile formula, the regular inverse and the bounds on intrinsic derivatives through $\ell-1$, the difference between the current and frozen evaluations has magnitude $\le R e^{C' D_2(N)}$. At $\ell=1$ only the undifferentiated entries are needed. At higher orders this follows from (5) of NTL53-01 and the graph polynomial for scalar implicit derivatives. No fourth derivative estimate is used in this upper comparison.

Thus for the projected motion alone from $w_0$, with probability $1-o(1)$ before rectangle exit, all intrinsic buffers and derivative tests persist and
\[
                           |J(w)|< R e^{D_3(N)} .                   \tag{3}
\]
This consequence is independent of whether a different fresh lift from a different support could die first. The version with all data on the prescribed physical component follows by continuing the original determinations throughout the successful trial. Use buffers with fixed strict margins.

## 2. A common point for the lower and upper tests

The disk of radius $R/8$ about $w_0$ is inside (1) for large $N$. Its physical position remains in the chart by ordinary univalent distortion and the typical hit estimates. The probability $1-o(1)$ statement, with the upper exponents still $C D_2(N)$ preceding (3), implies the enlarged upper bounds and continued clearance throughout the disk of radius $R/16$. Indeed first apply the scalar superlevel-crossing argument to the intrinsic entries on the ordinary component, then to their listed derivatives and the residual. A violation on the smaller disk would give a compact crossing to the larger disk boundary at a smaller threshold, hit with probability bounded below from $w_0$, as in N386 §1. For the marked inverse use its unshrunk regular target before imposing the smaller clearance. In particular a trial from any point of the disk of radius $R/32$ still has $o(1)$ probability of violating the intrinsic clearances, derivative bounds or (3) before rectangle exit. This is Harnack applied to the failure probability, which is harmonic on the disk of radius $R/16$. All thresholds may be made slightly strict first.

Use the point in this still smaller disk with
$|J(w)|\ge R e^{-C D_4(N)}$ from NTL53-01, decreasing the lower constant by a factor two if necessary. In the $v$ coordinate it belongs to a fixed compact interior portion. Up to the first just-described upper or clearance violation the logarithmic deficit
\[
                           \log(R e^{D_3(N)}/|J|)
\]
is nonnegative superharmonic. Its initial value is at most $D_3+C D_4$. To hit the low set costs deficit at least $D_5+D_3$. Optional comparison consequently bounds the hitting probability before upper failure by $o(1)$. Add the $o(1)$ probability of upper failure. This proves the asserted uniform hitting bound, including bad data rather than assuming a pointwise upper bound near every tangential angle.

## 3. A new trajectory cannot cross the bad set

Use the proof of N374 starting at its second proof paragraph. It requires only that every compact subset of the proposed crossing region in the cropped rectangle has small hitting probability from the fixed interior test, not that the bad set be a sublevel of a function bounded on the whole rectangle. For clarity, at the successive first hits of horizontal-coordinate grid lines in $1/5\le\Re v\le1/2$ with spacing $L\delta$, any hit at distance $h\ge\delta$ from the nearer full strip edge supplies a compact bad crossing to displacement $h/32$. The test point's hitting probability of each is at least $ch$ by the half-disk Green bound and a separating Brownian loop. Select by decreasing $h$ on either side with disjoint intervals of radius $h$. As in N374 the probability to hit the union is at least $c\sum h$ by bounding the expected number after first hit by the sum of Poisson kernels on the disjoint intervals. Therefore the selected sum is $o(1)$, giving $o(1/\delta)$ such high lines, including those removed by the greedy selection. At least half the grid lines must have a shallow first hit. From any shallow hit, reaching the next line before full strip exit costs at most $C/L$ by half-disk comparison. The strong Markov bound and union over at most $2^{O(1/(L\delta))}$ choices give (2) with $L$ fixed large. Test pieces are compact and fixed for the independent hitting argument. This uses no Markov property for a randomly selected subset of good time intervals of the original motion.

## 4. The good depths have logarithmic-size gaps

The first-hit offsets of N386 §1 obey a stronger elementary consequence of the same Cauchy increment representation. Almost surely, for every large integer $k$ there is a good index $N$ in $[k,k+C\log^2(k+2)]$ for an absolute sufficiently large $C$, with an eventual starting threshold depending on the path. Indeed the normalized horizontal offset at depth $2^{-N}$ is the sum of the future independent standard Cauchy variables with factors $2^{-j-1}$, $j\ge0$. Truncate to $p=\lceil 8\log_2(k+2)\rceil$ variables. The omitted tail has Cauchy scale $2^{-p}$, so its absolute size exceeds $1/2$ at any specified index with probability $O((k+2)^{-8})$. Choose $\lceil C_1\log(k+2)\rceil$ consecutive disjoint blocks of size $p$. Their truncated sums are independent and each has probability bounded below to have absolute size $\le1/2$. For large $C_1$ all failure bounds including the union of omitted tails are summable in $k$. Borel–Cantelli gives the claim. As in N386 the calculation is made in the completed half-plane projection with the ordinary tail null comparison to the actual histories. The argument works on each chosen supporting diagram, not with any uniform entrance threshold over all marks.
