# NRY47-4. Pricing cycles, marked prefixes and arbitrary one-root components

Use the folded one-sheet graph with arbitrary low ties, genuine ordinary marks and all the hypotheses of NRY47-3. Work on paths at finite reach of a mark. Let $m$ be the least positive length of a simple path joining two distinct marked vertices on a set of positive terminal measure, with $m=\infty$ if there is none. The distinctness here concerns the marked low vertices. If two ordinary opposites are the same surviving vertex it is still a pair of marks at distinct low vertices.

Almost surely the following hold on all such graphs.

1. Every simple cycle of length $3\le l\le m+1$ has all edge prices positive on both sides. A finite connected union of these cycles and shortest marked paths likewise has comparable heights and positive prices on the included edges.
2. On **every** simple path of length $1\le k\le m$ starting at a marked vertex, the heights $s_i$ are $O(s_0)$ along the terminal motion. Either all steps have positive prices at both ends, or there is a first step failing this condition and every height from its target onward is $o(s_0)$. In particular any single edge from a mark with $\limsup s_1/s_0>0$ has both prices positive. These claims for prefixes do not require the final vertex to be marked.
3. If $m=\infty$, no reachable edge is invisible at both ends. Every edge that has a zero price is a bridge pointing from the unique marked side to the unmarked side, with zero price on the marked side and a strict limiting drop to zero of the unmarked-side Green height relative to the marked-side height. Here a side need not have a mark at the particular endpoint of the bridge.

This is a statement about actual terminal laws, not a claim of uniform constants across the component.

## 1. Trials with one designated survivor

For a fixed diagram choose a slot $j$ with the following two properties.

* Every true death on a trial in fixed small buffers requires the death of $j$, up to null sets.
* On any nonempty proper active subset of vertices containing $j$, there exists a simple path of **inactive** vertices, possibly one vertex, with an ordinary opposite at each end, where an opposite means an adjacent active vertex or a retained ordinary mark. At least one of the two must be active. In the one-vertex case the two opposites must be distinct.

Retain distinct physical buffers as in N369. Take any sequence of sufficiently late ordinary starts for which $s_j\ge\gamma S$, $S=\max_i s_i$, $\gamma>0$ fixed. Then
\[
                              \liminf \min_e v_e/S>0 .               \tag{1}
\]
Here the graph includes the indicated edges and $v_e$ are compact-source potentials as in NRY47-2.

To prove this use NRY47-3 with $\epsilon<\gamma/4$, first stopping at any height $\rho$, a buffer exit or genuine death. The bounded harmonic height $s_j$ has expectation its starting value at the stop. At any genuine death it vanishes. Consequently its expectation on height hits still in buffers is at least $\gamma S/2$ for late starts. The probability of a height hit is at most $nS/\rho$, $n$ the number of low slots, by the nonnegative sum of the heights. Thus with probability at least $\gamma S/(4\rho)$ we have a buffered hit with
\[
                              s_j\ge\gamma\rho/(4n) .               \tag{2}
\]
Use this smaller hit event as success throughout NRY47-2 §§1–2. Its probability is bounded below by a fixed multiple of $S$, which is all those arguments require. The limit set $I$ in (4) there contains $j$. In fact for every fixed $r$, if at $\tau_r$ the height $s_j<\epsilon'$, the unconditioned chance thereafter to reach the lower bound in (2) is at most $4n\epsilon'/(\gamma\rho)$. The chance of reaching $\tau_r$ at all is at most $nS/\rho_r$. This excludes zero limiting $s_j$ at each of those fixed times in the conditional limiting law.

If $I$ is proper, use the second property of $j$ with $I$ as active subset. Along the indicated inactive path repeat NRY47-2 §3: at the stopping times from (4) there, the active vertices are ordinary in the limit and have no interior atoms. The inactive vertices have frozen physical slots and frozen regular parts while their free inputs may move. Their two opposite equations give full-profile coincidence by subtracting the genuine joint equations. NRY47-1 contradicts interior non-atomicity. When the two active opposite positions are the same vertex but the inactive path has at least two vertices, NRY47-1 still applies, since its two profile slots differ and no disjoint test disks are required. If $I$ is full, the compact superharmonic estimate of NRY47-2 §2 rules out $\min_e v_e=o(S)$. This proves (1).

The argument for a chosen $j$ uses no independence of the partial derivatives of a low edge. In particular when there is only one actual mark, we use NRY47-3 rather than asserting the two-mark system of N347 for the trial.

## 2. Cycles and prefixes

On a simple cycle of length $l\le m+1$ any proper nonempty block of dying slots has at most $l-1$ vertices. A singleton gives two distinct ordinary opposites, impossible by NRS-2–4. A longer block gives a path of length at most $l-2<m$ between distinct marked vertices in the test of N369 §1. Hence all deaths are simultaneous. Every slot satisfies the first property. Any proper nonempty active coloring supplies a path as in the second property by taking a maximal inactive block along the cycle. If the active subset consists of a single vertex, both opposites are that same vertex, but the block has at least two slots. Thus (1) applies by choosing an initially maximal slot on a subsequence. Positive prices follow by NGP40-01 and all adjacent heights are comparable. The finite-union consequence follows by chaining comparisons and NRY47-2. No compact lift on an entire unbounded graph is used.

On a marked-start prefix $0,\ldots,k$ of length $k\le m$ choose $j=k$. If it survives at a genuine death, every block of dying indices has an ordinary opposite at both ends, from a survivor or the initial mark. It has at most $k$ vertices and is impossible by the same argument. In any active subset containing $k$, a maximal inactive block has an active right neighbor, with an active left neighbor or the initial mark. This proves both trial properties. So whenever $s_k$ is at least a fixed positive fraction of the maximum on any late subsequence, (1) applies. By NGP40-01 both incidence prices have limits, hence those limits are positive on each step of the prefix.

Apply this to all prefixes. If $\max_{i\le k}s_i/s_0$ were unbounded on a late sequence, choose a subsequence with a fixed maximizing index $j$. The prefix through $j$ would have positive prices and finite limiting ratio $s_j/s_0$, a contradiction. Hence every height is $O(s_0)$. At any index $j$ with positive limsup of $s_j/s_0$ the prefix to it is therefore fully priced. This proves item 2.

## 3. One-root components

If $m=\infty$, the component of any reachable path has exactly one marked projected vertex a.s. by the finite-walk null comparison in N361. Every nonbridge belongs to a finite simple cycle and has both prices positive. For bridges orient from the component of the deleted edge containing the unique mark to the other component. At any vertex there is at most one incoming bridge. Indeed any finite path from the mark to this vertex must use the bridge and its last edge must be that bridge if the path is simple. The test is invariant under shortening and measurable: test for alternative connections by the finite walk listings of N361, then test finite reach of the mark avoiding the specified edge. Since the incoming list has length at most one, the price at the child is positive by NGP40-01 §2 and the null comparison of NBS46-6 §1. If the price at the parent is zero, the ratio of child height to parent height tends to zero by division of the two price limits. This proves item 3. It does not assert that every bridge must be poorly priced.

These statements do not exclude an excess of finite edges of positive prices, nor do they rule out infinitely many reachable marks. Price comparisons use the full terminal motion. The trial argument fails in general for a long prefix when a shorter marked return can die with its opposite still ordinary. In particular one cannot reuse an unweighted probability estimate for a disappearing leaf as a replacement for the designated survival condition.
