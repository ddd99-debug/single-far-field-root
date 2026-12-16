# NCY43-17. Exclusion of two direct pole outputs under the tilted law, N299(i)

Assume the hypotheses of N297. At a single tilted low input, almost surely **at most one** of the actual outgoing lifts ends at the pole. This is the first of the two comparisons requested in N299. It does not by itself prove $\mu=0$ or the full strict nesting assertion.

Use NCY43-09 through NCY43-16. We finish the stochastic argument and specify its localization. Suppose a positive common event $E$ with $l\ge2$ high labels. Use the ordinary restarts and the tagged reference law in NCY43-14. If necessary take a positive part of the density to work on a set of positive reference probability. Work with the adapted filtration at the successive switches before drawing the new tests of the next switch, allowing the independent auxiliary numbers on the product space. The estimates of NCY43-15–16 give on $E$, eventually,
\[
 n_j\asymp j,\qquad D_j=d_j+2I_j\to\infty,\qquad
 D_{j+1}-D_j\le Z_j ,
\]
\[
 \mathbb E_j Z_j\le - I_j/2+C(e^{-L_j/4}+(\log n_j)^2/n_j)
                                +(1+L_j)p_j,\qquad
 \mathbb E_j Z_j^2\le C(1+(\log n_j)^2),
\]
where $d_j=\log W_j-\log b_j$, $L_j=\min(d_j/32,3\log n_j)$, $\sum p_j<\infty$ there. When $I_j=0$ one has also $\Pr_j(Z_j\le-c)\ge c'$ for fixed positive $c,c'$ there. On a failed switch define the next state to be a cemetery with $D_{j+1}=1$. For all large current $D_j$ the increment upper bound then holds also on a failed continuation, since $Z_j\ge-L_j-2$. On any continuation replace future $D$ smaller than 1 by 1 when testing the logarithm. This convention is allowed because $D_j+Z_j\ge D_j-L_j-2>1$ for sufficiently large current state. Conditional comparisons use no conditioning of the ordinary Laplace operator on the terminal event.

## 1. A sublinear upper envelope

On $E$, $D_j=O(j^{3/4})$ almost surely. For the martingale differences of $Z_j$ subtract their predictions. Their partial sums are $o(j^{3/4})$ on the event by the conditional second moment bound, the convergence of $\sum (\log j)^2/j^{3/2}$ and partial summation. More explicitly truncate by observable starting conditions if necessary: when the second moment exists and is bounded by $C_*(1+\log^2(2+j))$ use the ordinary martingale difference and otherwise use zero. A countable choice of $C_*$ suffices, since this modification eventually does nothing on $E$. Conditional expectations are then well defined without any global moment assertion on other starting charts.

Fix a sufficiently late start on the event. From the last time before $j$ at which $D_i\le K \log(2+i)$ for a large fixed $K$, or from this late start if none exists, sum the increment upper bounds. The first such step can contribute its martingale difference and a bounded upper mean plus the predictable loss. Thereafter $d_i\ge D_i-2$ so $L_i=3\log n_i$ for large $K$. The positive deterministic drift sum is $O(j^{1/4}+(\log j)^3)$, and the predictable losses are at most $C(1+\log j)\sum_{i\le j}p_i$. The martingale sums on every suffix have magnitude $o(j^{3/4})$ by the preceding bound on their partial sums. The single initial state on the suffix has size $O(\log j)$ or is fixed. This proves the assertion. The argument is a pathwise use of estimates at predictable starts, not optional stopping at a last passage.

## 2. The logarithmic test

Write $V_j=\log\max(1,D_j)$. For $D_j$ large the elementary inequality for $\log(1+t)$ with $t\ge-1/2$ yields
\[
 V_{j+1}-V_j
     \le Z_j/D_j-\frac{c^2}{2D_j^2}\,1_{\{Z_j\le-c\}} .
\]
Indeed for $t\le0$ one has $\log(1+t)\le t-t^2/2$ and for $t\ge0$ the tangent bound suffices. On $I_j=1$ only the tangent bound is needed, as the mean has the strict negative term. On $E$,
\[
      D_j\big(e^{-L_j/4}+(\log n_j)^2/n_j\big)\longrightarrow0 .
\]
In the branch $L_j=d_j/32$ the first term follows from $d_j\to\infty$. For $L_j=3\log n_j$ it is necessary here to use the little-oh refinement $D_j=o(j^{3/4})$ from the proof of §1, since $e^{-L_j/4}=n_j^{-3/4}$. That refinement follows exactly from the $o(j^{3/4})$ martingale bound and the smaller drift terms there. The other term follows from $n_j\asymp j$. Also $(1+L_j)/D_j$ stays bounded. Therefore
\[
                       \mathbb E_j V_{j+1}-V_j\le C p_j             \tag{1}
\]
eventually on $E$: when $I_j=0$ the negative term has at least the fixed probability in NCY43-16, and when $I_j=1$ the negative mean suffices. A mere vanishing drift without the interior fluctuation would not establish (1).

For completeness, a nonnegative adapted process cannot tend to infinity on a positive-probability event with summable positive conditional drift. Localize after a deterministic index where $V_j$ is bounded initially; use a countable choice of this index and bound. At each following step stop **before** the sum of positive conditional drifts would exceed a fixed integer, including stopping before a nonfinite conditional expectation. Conditional sampling then bounds all expectations of the stopped process by its initial bound plus that integer. Fatou excludes divergence on the event of no stop. Take the countable union. Estimate (1) implies that this argument applies on $E$, yet $V_j\to\infty$ there by NCY43-14. This is a contradiction.

Thus no such event $E$ exists. All random choices here test the observed true curves; they did not modify the PDE, the pole continuation, the linearly weighted radial coordinate, the full boundary conditions, or the incident wave. The proof depends on genuine high anchors in both signs at adaptive records and on absolute continuity in N297. It is a research derivation, not an independent audit. It leaves the comparison between pole leaves at **different** tilted low vertices in N299(ii).