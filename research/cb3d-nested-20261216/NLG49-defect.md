# NLG49-6. At most one unit of pressure-transfer loss in the divergent alternative

Suppose instead that the equivalent first moments of NLG49-4 diverge. Keep the same finite active degree $d$ and use
\[
 A_L=\sum_{n\le L}p_n(0),\qquad
          H=\lim_L A_L^{-1}\sum_{n\le L}p_n=P\mu,\quad H(0)=1
\]
on a compactly convergent subsequence as in §2 there. The probability $\mu$ comes from **unbounded expected short maximum**, not the original first-shooting measure, already zero in NLS45-10.

On a common ordinary $X$ motion through the collar, follow all the actual $d$ labels $Y_j$ until the common stopping time $\tau$ of NLG49-3. At any ordinary start put
\[
 h_X=H(X)-{\bf E}[1_I H(X_\tau)],\qquad
 h_j=H(Y_j)-{\bf E}[1_{\{|Y_{j,\tau}|<1\}}H(Y_{j,\tau})] .
\]
Use the actual ordered-label covering to remove permutation ambiguity. For every subset $S\subset\{1,\ldots,d\}$,
\[
                          (|S|-1)h_X\le\sum_{j\in S} h_j.           \tag{1}
\]
In path measure terms, in the $h_X$ transform the absolutely continuous parts of the $h_j$ transforms have terminal likelihoods $R_j$, and
\[
                          \sum_j (1-R_j)_+\le1                     \tag{2}
\]
almost surely. Thus at least $d-1$ lifts have positive overlap and actually approach their disk circles there with the $H$-tilted output law in the sense of absolute continuity. The total one-unit allowance does not assume a pole output exists.

## 1. Excluding two high alternatives at the first actual short hit

At a hit of $n$ by $x$ before the collar exit let $Q_1\ge Q_2$ be the largest two physical moduli $|y_j|$. The following event has summable ordinary probabilities, for **each** fixed $c>0$:
\[
                     Q_2\ge c n.                                   \tag{3}
\]
Indeed use the whole radial leg of $\Omega_n$ to that $x$ from modulus 2. By the angular density and uniform area estimate of NLG49-3 §2 its length is at most $n^{7/12}$ off events of probability $O(n^{-7/6})$. Along it the genuine two-sign anchors cost at most $C e^n$. Use the rectangle estimate of N353 §1 with this path in place of the radial leg in $D$. Starting from a fixed remote test has the same bound: along each prefix, move from the original short anchor to the required remote one on a path avoiding the low leg by a uniform distance. Such a path is available by the small-radius sector choice of NLG49-4 §3, including either turn. The bounded multiplier and ordered series give log cost $\le n+C(1+n^{7/24})$. Initial remote values in the large variable cost $O(1+\sqrt{|q|})$ in log by N287. Thus with the actual weighted cosine and the area-free sup test $\mathcal P_R$ of N351 one has
\[
       \log(2+\mathcal P_R(x))\le
                   C(1+n+(1+n^{7/12})R^{1/3})\le C_0R,\quad R\ge n .
\]
Explicitly the extra rectangular factor has log $C\sqrt{(1+n^{7/12})(1+|q|)}$; maximize it with $-R^{-1/3}|q|$ and use Cauchy on a fixed exterior buffer. The rotated coordinate convention changes no modulus. With $R=\max(n,Q_1)$, NLS45-09 (1) gives $Q_1 Q_2\le C R$. If $R=n$ then $Q_2\le C'\sqrt n$, and otherwise $Q_2\le C$. This proves (3).

## 2. Path-price transfer

If $X$ first hits $n$ before the stop, every $Y_j$ except at most one must have reached $(1-\varepsilon)n$ before or at that contact, up to summable exceptions. This is NLG49-3 summed over the fixed $d$ choices and (3) with $c=c_*$. Thus any subset $S$ contributes at least $|S|-1$ successful short histories. Apply the ordinary probability comparison of NLG49-4 §2 to that count, including subtraction of **all interior output stops**. The summable exceptional sequence divides out because $A_L\to\infty$. On sending $\varepsilon$ to zero one obtains (1) for every ordinary start, also for each ordering after an ordinary restart.

For precision about (2), the $h$ functions are the restrictions of the corresponding $H$-tilted laws to circle arrivals in the designated slot before loss. This follows by disintegration on compact prefixes and subtraction of interior endings exactly as in N293 §3. The finite active correspondence permits the common ordered lifts up to their inner or outer departure; branch values on ordinary compact charts are polar. Where $h_X>0$, the compact-prefix likelihoods are ratios $h_j/h_X$ with the usual starting masses retained. The limits exist by nonnegative martingale convergence on exhaustive prefixes, and are the derivatives of the absolutely continuous parts of the respective finite measures, by the increasing-field likelihood theorem. Equivalently this last fact follows by martingale convergence on the absolutely continuous part and by approximating a carrier of the singular part by finite-prefix tests. Apply (1) on those prefixes and pass to the limits for all finitely many subsets. Choosing the subset with $R_j<1$ proves (2). In particular on $\{R_j>0\}$ the input path law there is absolutely continuous relative to the $j$th circle transform, so true terminal facts for that law hold.

## 3. A strict defect is necessary somewhere

If for every ordinary start all $R_j\ge1$ in the $h_X$ law, then $h_X\le h_j$ for every individual start and label. N293 §§3–4 with zero pole coefficient gives the contradiction of NLG49-4 §2. Hence at least one ordinary starting chart sees a positive part with strict deficit. For a label with $h_X>h_j$ the high alternative in (1) of NLG49-3 is essential in a quantitative way. Indeed the proof of (3) in NLG49-4, before discarding misses, gives for sufficiently small fixed $\varepsilon$
\[
 \liminf_{L\to\infty}\frac1{A_L}
       \sum_{n\le L}\Pr(E_n,\ |y_{j,\mathrm{hit}}|>c_* n)>0
\]
at that start and along the selected subsequence. The possible extra cost in the upper bound for a reduced threshold is at most $\varepsilon H(Y_j)/(1-\varepsilon)$. The other misses are summable. Such a chart exists by contradiction as above, since direct pointwise domination of each $h_X$ by every $h_j$ would already be impossible.

The positive weight at growing finite contacts in this last statement does **not** prove a limiting pole under $\mu$. Terminal time is not a fixed compact prefix. Weak limits of laws concentrating on larger and larger ordinary spikes need not carry those spikes in their own limiting trajectories. In particular applying the lattice comparison for genuine paired pole arrivals of NLS45-10 would require another argument. No second incidence or replacement radiation law is used.
