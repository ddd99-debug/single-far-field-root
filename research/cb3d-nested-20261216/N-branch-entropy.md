# N410. Many different logarithm branches are compulsory on the actual two-band event

In NHI50-7 label the two leaves by $A,C$ over positions frozen at $a,b$ at $S^w$. Set $v=A-a,\ u=C-b$ and use $\kappa=2h$ with the final winning sign. Put
\[
       H=\kappa(v-u+2a-2b)+\log v-\log u,\qquad
                 \mathcal T=\{i\pi j:\ (-1)^j=(-1)^m\}.
\]
Here $m$ is the low distance. Use the same half-plane logarithm for both initial values, continuing both logarithms until the final stop or earlier loss. Then the retained positive normalized mass can be restricted, for fixed $\epsilon>0$ arbitrarily small, to a positive part satisfying
\[
       \epsilon n<|v|,|u|< C_* n,\qquad |H|\le C_*'n
\]
throughout, with a loss tending to zero in normalized limsup as $\epsilon\downarrow0$ (and a large fixed choice for the upper moduli).

At $S^w$ we have $\operatorname{dist}(H,\mathcal T)\ge\exp(-o(n))$ after the usual diagonal selection of the separation exponent. At $S_n$ we have $|H-i\pi J|\le e^{-\gamma n}$ for some unique $i\pi J\in\mathcal T$ and $\gamma>0$ fixed. For **any** list of at most $l\le n$ integers measurable at $S^w$ the conditional cost of that final event with $J$ in the list, while retaining these bounds, is at most
\[
           C\frac{l}{n}\log\frac{C n}{l}+o(1) .                    \tag{1}
\]
For an empty list the cost is zero. All constants may depend on the fixed word depth and the retained slacks and cutoffs. The same bound applies to an intermediate stopping time replacing $S^w$, provided the distance lower bound is retained at that time. No probabilities are taken under conditioning on a subsequent contact.

## Proof

Use both continued high marginals after the earlier first weak hit, with low positions frozen. Their initial moduli are between $c_* n$ and $K' n$. Until hitting $2K'n$ the probability of entering $\epsilon n$ is at most $\log(2K'/c_*)/\log(2K'/\epsilon)$ by ordinary planar sampling, also with earlier killing. The probability for each continued log argument to depart by more than $n$ before these annular exits is exponentially small at fixed $\epsilon$, by sampling in a strip of fixed real width. Both estimates may be multiplied by the earlier hitting probability and summed over the finitely many labels. Its integral to $L$ is $O(A_L)$ by the change of threshold in NHI50-5. For the distance statements, the two tests are $u(e^H-(-1)^m)$ at the final stop, and with $\kappa$ replaced by $-\kappa$ initially. The lower bound for the first expression at the initial stop is NHI50-7 §2, using both high real parts then in the same half-plane. The upper bound at the final stop is the actual strong comparison there. The local inverse of the exponential near $\pm 1$ gives the indicated logarithm estimates.

Stop also before $|H|$ exceeds a larger fixed multiple $K'' n$, and keep only integers $|j|\le2 K''n$. For each such $j$ the nonnegative potential
\[
                  \log\frac{10 K''n}{|H-i\pi j|}
\]
is harmonic on the lift away from its pole and up to reaching the indicated target disk. The probability of such a hit is at most its starting value divided by $\gamma n$, by localization and nonnegativity. The nearest integer costs $o(n)$ in the starting log, uniformly on the retained lower bound (use deterministic separation exponents tending to zero sufficiently slowly). Ordering all the others by distance, the $r$-th costs at most $\log(C n/r)$. Summing and using $\log(l!)\ge l\log l-l$ gives (1). There is no factor for the unknown common logarithm determination. If one wants instead the index obtained by resetting the two logarithms in the final half-plane, permit a fixed number of turns in the annular cutoff with arbitrarily small loss by the same strip estimate, enlarging the list by that fixed factor.

## Implications

On a nonnegligible normalized piece no list of $o(n)$ branches proposed from the earlier histories works, even when the predictors may use all the earlier lifts. At the strong stop
\[
               \pi J=\Im\{\kappa(v-u+2a-2b)\}+O(1)
\]
after bounding the turns by an arbitrarily large fixed constant as above. Thus the scaled imaginary displacement at the final contact cannot concentrate at any one value predicted from the earlier stop, including its own initial value. This also holds on a positive normalized part simultaneously for any fixed finite collection of the indicated nonlattice pairs. The error for a predicted interval of width $\delta n$ is $O(\delta\log(C/\delta))+o(1)$ with fixed cutoffs. A bounded number of turns can be avoided for the interval assertion by requiring only $o(n)$ turns, with vanishing exceptional cost.

In fact for a fixed earlier event where the conditional probability of the retained final contact is bounded below by $p>0$, the logarithm index has conditional Shannon entropy at least $\log n-O_p(1)-o(\log n)$ on successful continuations. Indeed the bound for each single target apart from the nearest is $C\log(Cn/r)/n$ in distance order, and the nearest has mass $o(1)$. The normalized entropy deficit apart from that one term is bounded by the integral of $C_p\log(C_p/t)\log^+(C_p\log(C_p/t))$ on a fixed bounded interval with the constant enlarged as needed. This estimate does not demand $o(1/\log n)$ mass at the nearest index. A positive part of successful continuations comes from earlier events with such a fixed $p$, since the integrated cost of reaching the earlier contact is $O(A_L)$.

The dependence on the actual plane enters through the two distinct signed relations and the weighted logarithm. Brownian sampling alone does not make the right side of (1) small at $l\asymp n$. An arbitrary earlier choice of the future branch would suppress exactly the entropy still permitted by this argument.
