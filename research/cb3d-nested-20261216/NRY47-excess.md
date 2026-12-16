# NRY47-5. In the single-mark alternative a finite, fully priced block has at least twice as many edges as vertices

Use N361 and NRY47-4 with two true ovals. Suppose $m=\infty$ in the folded graph, so almost every component at finite reach of an ordinary mark has exactly one such marked vertex. All measures on angles below are unnormalized length. Then on a positive measure of reached components, some finite nonempty set of $n$ folded vertices spans $e\ge 2n$ joint edges, **all with both prices positive**. There is no mark count in the inequality. In particular some such finite diagram has minimum degree at least three after deletion of vertices of degree at most two.

## 1. Cutting the zero-price bridges

Let $E$ denote the angular representative of finite reach of marks as in N361. It is of positive measure. On these components delete the bridges with a zero price. By NRY47-4 these are all and only the edges failing positivity in both directions, and each has a positive price at its child on the side away from the unique mark. After deletion each remaining connected block has a unique root: the original mark if present, otherwise the child of the last deleted bridge on the way from the original mark. There is at most one such incoming bridge per block by the bridge property, and finite paths from the mark give existence. The root predicate is a measurable shortening-invariant test by N361. Write $R\subset E$ for its angular representative.

Inside a block each incident edge has a positive price at either end on a suitable symmetric compact restriction. By NLT43-2 and its finite-list occupation formula these lists are countable, and the entire list of angular endpoint and price pairs is a function of the input angle a.e. Use positive thresholds and a countable symmetric exhaustion, then the terminal test of NLT43-1 §2. Each listed endpoint corresponds to a unique genuine opposite germ over an actual terminal path; equality of terminal angles for distinct such germs is excluded by difference polarity. The same tests hold along finite walks by N361. Hence one can use the countable angular lists to enumerate the block of each root. A repeated angular vertex on two finite paths is the same vertex almost surely by common-future polarity. This argument does not enumerate the removed edges over a zero-price parent.

For $i$ in the block of a root $o$, put
\[
                    h_i=\lim s_i/s_o,\qquad h_o=1 .
\]
The limit exists, is finite and strictly positive, and is the product of successive limiting ratios along any finite connecting path, by NRY47-4 and NLT43-2. These ratios agree around all actual returns by common time changes. Adjacent weights are unequal by NLT43-2.

The angular masses obey
\[
                         |E|=\int_R\sum_{i\in B(o)}h_i\,do .          \tag{1}
\]
To verify the change of variables, partition oriented edges into countably many partial one-to-one angular maps by the two list indices and a common compact restriction with both prices positive. The inverse is the listing from the other endpoint. The same lifted terminal law on a graph of such a restricted map has densities $\alpha_i\,d\theta_i$ and $\alpha_j\,d\theta_j$ in the two projections, with $\alpha_i=\lim v_e/s_i$, $\alpha_j=\lim v_e/s_j$ by NLT43-2. Thus the pullback of target length is $(h_j/h_i)\,d\theta_i$. This uses no differentiability of a boundary extension. Compose the partial bijections along finite words from roots. Keep a first word in a fixed enumeration for each output over a root. Outputs from different roots cannot coincide except on the discarded null set: from the same target terminal path the inverse words would give two roots in a single block. The images cover $E$ up to null sets since each vertex is a finite walk from its root. These operations are measurable using the described lists and countable comparisons, and changes on null sets do not affect any of the partial bijections. Summation gives (1).

## 2. The two true oval costs

By symmetry of the actual reduced correspondence, ordinary contributions to $Q_E/2$ are counted once per dying angle, while joint contributions are counted once per unordered edge. This can be read on each symmetric compact restriction: ordinary losses with a prescribed dying slot have half the total ordinary mass, and selecting exactly one of the two exchanged orders on every joint edge gives half the joint mass. Distinct angular endpoints ensure there is no diagonal exception. The indicators used below are shortening invariant.

At ordinary marks and deleted bridges charge respectively the sole dying marked slot and the child. There is at most one of these charges per root, with price at most one by the finite-list occupation bound. For edges within blocks orient once by the angular order. At $i$ the price of an oriented edge to $j$ for any compact restriction is at most $\min(1,h_j/h_i)$ since its potential is bounded by both heights. Counting the list via NLT43-2 and (1), and exhausting the compact restrictions, gives
\[
  2|E|\ \le\ Q_E/2\ \le\
   \int_R\left(1+\sum_{\{i,j\}\in B(o)}\min(h_i,h_j)\right)\,do .    \tag{2}
\]
The first inequality is precisely the two-oval jump of N361. No omitted charge of a zero-price incidence at a parent is bounded by zero here; the **whole** contribution of its edge is measured at its unique child instead.

By (1), almost every block in this integral has $\sum h_i<\infty$. For $t>0$ take the finite vertex set $I_t=\{i:h_i>t\}$ and its internal edge count $e_t$. The integrand on the right of (2) is
\[
                      \int_0^\infty(1_{\{t<1\}}+e_t)\,dt .
\]
If no finite nonempty set spanned $2n$ edges, then for each such block this integrand would be at most $2\int_0^\infty |I_t|\,dt=2\sum_i h_i$. It is strictly smaller. Indeed the finite maximum weight is attained, and on an interval just below it only equal-maximum vertices remain. They have no edges between them by strict adjacent inequality, and one unit is less than twice the nonzero cardinality. Since $|R|>0$ by (1), this contradicts (2). Removing a vertex of degree at most two from a finite witness preserves $e\ge2n$ and cannot reduce the witness to the empty set, since a singleton would not satisfy it.

The result still requires an obstruction to the actual high-incidence analytic diagrams. The N256 independence hypotheses have not been inferred from the price comparison. The argument is restricted to $m=\infty$, with no deduction about components with infinitely many reachable marks in the other alternative.
