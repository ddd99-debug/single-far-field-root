# NPR47-07. No forward step reachable from a mark has a large logarithmic gap, at any finite length

In the actual one-sheet finite expanding alternative of N371, let an arbitrary finite directed path of joint germs start at a genuine ordinary mark. There is no requirement that it return to a mark. At each step put $r=s_{i}$ and $S=s_{i+1}$, $N=\log(1/S)$. Then on almost every projected terminal path, for every such choice and every $\epsilon>0$, at all sufficiently late times
\[
     \lambda\le\frac Sr\le
        \exp\left(C_\epsilon
        \sqrt{N\log\log(N+10)}\,\log^{1+\epsilon}(N+10)\right).       \tag{1}
\]
One can also replace the last power of the logarithm by
$\log(N+10)(\log\log(N+10))^{1+\epsilon}$.
In particular $\log s_i/\log s_{i+1}\to1$, even on an unpriced edge. Constants and tail thresholds need not be uniform in the paths. This is an estimate for the **actual** pressure-controlled correspondence beyond the shortest return. It does not establish that the ratio itself has a finite limit.

## Proof

Use any rational $\epsilon>0$ and a fixed path length. Write $E(N)=\sqrt{N\log\log(N+10)}\,\log^{1+\epsilon}(N+10)$ as in NPR47-03. If the desired bound fails, impose on the incoming last edges over the common endpoint $c$ the test that a prefix of this length from a marked vertex exists and
\[
                     \limsup\frac{\log(S/r)}{E(N)}=\infty .
\]
The existence of the ratio limit by NLT43-1 forces zero price over $c$. All tests are invariant by shortening and use the common projected lifts of N361. Use the ordinary moving profile orders of NPR47-04, selecting the first nonzero disagreement order $m$ and regular chart choices from countable lists. This order is a property of the continued ordinary germ, not a derivative evaluated on a presumed smooth boundary.

If failure occurs with positive terminal mass, for a choice of length, order, and charts it gives a nonempty and hence infinite list of distinct last inverse edges on a projected $c$ path almost surely on the event. This is exactly the finite-list exclusion and reverse null transfer of N371, before the shortest-return trial there. To make clear the eligibility with extra prefix choices, count only distinct last edges admitting at least one tested prefix, not repeated presentations of a germ. If several prefixes test successfully, retain any of them for the actual finite diagrams, on which all projected assertions have already been imposed simultaneously. A fixed marked initial projected germ can supply at most $d^k$ last edges at the prescribed length $k$ by the finite forward degree. Thus an infinite sublist can have distinct initial marks. Within a prefix its earlier positions have depths at most its penultimate $r$, by the expansion. All positions on a simultaneous pair have depths $\le S$. The differential system of N347 applies exactly as in N371, including if nonadjacent vertices coincide.

Use NPR47-03 to bound $G'$ on this common motion. At $m=1$ the nonzero scalar $R_1$ gives the control (5) of that result by NPR47-04. Thus (6) there contradicts the failure test. For higher $m$, if two members have independent mark directions, the recursion in NPR47-05 gives $G^{(j)}$ regular for $j<m$ and an $e^{C D(N)}$ envelope at $j=m$. The scalar $R_m$ is therefore holomorphic on the ordinary motion and bounded by $e^{C D(N)}$ eventually, and the coefficients of (5) of NPR47-04 are bounded. If all directions are collinear, use the selected member of NPR47-05. At $m=2$ its bound suffices since the coefficients of (5) then involve at most $G'$ and are $O(e^{C D(N)})$. Order three is impossible by NPR47-04. Orders four through six give exactly the two requisite estimates by NPR47-06. For $m\ge7$ the direct bounded control of $dc$ in NPR47-04 applies, or the excluded moving coincidence results. As in those notes, a trivial terminal difference giving $dc=du$ already suffices.

In every remaining case on one **tested** member we have
\[
       R_m\,dc=\sum_{j=0}^{k-1} b_j\, da_j,\qquad
       |R_m|+\sum |b_j|\le e^{C D(N)} .
\]
The first disagreement is a nonzero scalar germ. The logarithmic martingale argument of NPR47-03 §2 uses only its holomorphy away from the ordinary polar exceptions and this positive envelope, so gives $|R_m|\ge e^{-C_\epsilon E(N)}$ on the full terminal portion. The same is true trivially with scalar 1 in the directly controlled cases. The clock estimate in §3 there, up to exit from the depth band $[S/2,2S]$, works with the additional factor $e^{C D(N)}$ for the coefficients, since $N$ changes only by a bounded amount in the band. Its right side includes only the previous positions of the **one** selected history. Thus the estimate contradicts that history's unbounded limsup. There is no need for two inverse lifts to have synchronized large gaps.

For the stated smaller factor repeat the logarithmic two-level argument at dyadic $N$ with multiplier $(j+2)\log^{1+\epsilon}(j+2)$ in place of $(j+1)^{1+\epsilon}$ for $2^j\le N\le2^{j+1}$. The exceptional probabilities are still summable. All fixed choices can be imposed simultaneously by countability.

This gives a stronger all-time conclusion than the two-supported liminf estimate of NPR47-02 and permits singleton marked components, so it does not use any unproved propagation of the ordinary marks. The remaining possibility $S/r\to\infty$ more slowly than the right side of (1) is not excluded. In particular one cannot conclude a whole relative inverse disk from (1). The pressure comparison used the two true entries and the anchored ordinary coincidence obstruction of NRY47-1 or N347. It is not a statement about mixed incident superpositions, whose remainders need not have the genuine opposite-plane growth at the end.
