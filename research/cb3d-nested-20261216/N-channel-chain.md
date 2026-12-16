# N378. Angular confinement to all powers along entire shortest paths

Under N376 use the two-mark charts of N369. Put $r=\exp(-N)$, $N$ a large integer. Fix any $K\ge2$. From a point of the original simultaneous path at first hit of $s_0=r$ after a fixed restart, run a fresh ordinary trial. Stop at $|w_0|=r^{9/10}$, a genuine circle death, or fixed small state buffers. Then for some $\gamma>0$ depending on the finite length, except on an event of probability $\le\exp(-c_K N^K)$,
\[
 \max_i \sup |w_i|\le e^{-N^\gamma},\qquad
 \sup\|\mathcal Z-\mathcal Z_*\|\le e^{-N^\gamma}                  \tag{1}
\]
throughout, including limits. In particular no state buffer is lost, and at a circle death all low arguments die simultaneously with the two ordinary marks retained. The same assertion holds from the other end. This is for arbitrary intervening unmarked slots. It does not supply a deterministic joint graph through the cap.

## Proof

Take $M_0=9N/10$, recursively $n_j=\lfloor M_{j-1}^{1/20}\rfloor$, $M_j=-\log(2R_{n_j})$, $1\le j\le m$, where $R_n$ is from N376. All $M_j$ eventually exceed a fixed positive power of $N$. Stop additionally at the first violation of $|w_i|<e^{-M_i}$ in any slot. Initially the bounds are strict by N365 (1) and NRY47-2. Initially all state errors are $O(r^{1/2})$ by the remaining physical clock estimates of N365 §1 on each slot, the comparability and the bounded coefficient equation N347. Use the combined-clock Hölder bound there, with exponent strictly between $1/3$ and $1/2$.

For slot $i$ the physical image of its angular cap has area at most $C e^{-M_i}$ by N363 §3 at the typical angle. The clock before the stops exceeds $e^{-3M_i/4}$ with probability $\le C\exp(-c e^{M_i/4})$, by iteration of the plane heat kernel bound as in N365 §3. Apply the Hilbert martingale exponential estimate N367 §1. Outside probabilities smaller than $\exp(-N^{K+1})$ the position $a_i$ and all its independent evaluation memories change from their terminal values by at most $e^{-M_i/4}$. Indeed after removing the initial deviation each has bounded coefficients in the $a_i$ clock by (1) of NSC22-01. The whole state, including current free inputs $F_i$ and marks, remains within $e^{-M_m/4}$ by the combined clocks. There is no individual $e^{-M_i/4}$ assertion for changes of $F_i$. All these estimates are simultaneous up to the first stop and exclude state exit there. They hold on the original chart since the differential identities apply along every ordinary continuation up to the buffers.

Suppose slot $j\ge1$ causes an angular stop. Up to this stop put $f_i=F_i-F_{i,*}$ and $M=M_{j-1}$. At the initial mark and every edge internal to the prefix ending at $b=j-1$, subtract the true terminal equations from the trial equations. By the preceding bounds, at all these times
\[
 f_0=-P_*(A_{\rm current})+O(e^{-M/4}),\qquad
 \sigma_{i,e_i} f_i+\sigma_{i+1,e_i} f_{i+1}=O(e^{-M/4})\quad (i<b).
\]
On the edge from $b$ to $j$, **use the current $j$ data exactly**. With $t=a_j$ and $Q_*$ given by N376 (3), the equation is
\[
                       f_b=-Q_*(t)+O(e^{-M/4}).
\]
The uniform error follows by bounded evaluations on the buffered charts. The actual $j$ primitive equals the intrinsic one throughout the trial by the component condition in N376 §1. Eliminate the $f_i$. On (1) of N376 the current mark is within the regular inverse neighborhood. Applying its inverse to coordinate 1 yields
\[
                     |H_*(w_j)|\le C e^{-M/4} .                     \tag{2}
\]
There is no undetermined additive vector in the profile comparison.

Use $n=n_j$, $R=R_n$, $\delta=N^{-K}$ in N374. Choose $l$ fixed so large that $R n^{-l}$ lies below the cropped rectangle in that lemma, possible since $n$ exceeds a fixed positive power of $N$. Apply N374 to the terminal function of this slot, divided by its fixed upper bound. The test logarithm is at most $2 n^{14}$ by N376 (2), while the required sublevel exponent in (2) here is at least $M/5$. Thus the ratio tends to zero. The $j$ motion is ordinary in its own angular clock up to the stop, so this first violation costs at most $C\exp(-cN^K)$, even allowing arbitrary folding. This argument only uses (2) where the terminal function is defined on the cropped cap. All terminal data in the test are fixed before the fresh trial.

Summing over possible first stops proves (1) with smaller $\gamma$. True simultaneous death is N369 §1. In the shortest directed case, apply the same trial property in reverse order with the same orientation on the original edges. No positive reachability of two distinct marked vertices in every geometry is assumed.
