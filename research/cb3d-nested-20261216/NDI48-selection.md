# NDI48-3. No finite selection for the priced motion of a no-loss oval, and existence of a finite marked return

In the one-sheet two-oval setting of N361, with a nondegenerate full continuum $L$ strictly inside the signed material, there is a positive-measure family of projected paths supporting a finite simple path of positive length between two **distinct** ordinary marked low vertices. In particular $m<\infty$ in NRY47-4. Arbitrarily small positive ties and unbounded total charge are allowed. This removes the single-mark dense-block alternative of NRY47-5 without classifying its through pairs.

## 1. A measured obstruction on a no-loss component

Use a connected normalized component $C$ as in NDI48-2. On a measurable shortening-invariant set $E'$ of projected terminal paths of positive length suppose the following.

* Membership is invariant under every genuine terminal edge from $C$ or its exchange.
* On $E'$ these edges have positive compact-source prices in **both** slots, in the sense of NLT43-2 with the countable exhaustion of NLT43-6.

Consider any subgraph of the full terminal graph on $E'$ consisting of doubly priced edges and containing those of $C$ and its exchanges. Use measurable shortening-invariant edge tests. There cannot be an invariant measurable choice of a nonempty finite set of vertices in almost every one of its connected components, with the same choice upon rerooting within the component.

Indeed such a set would select a single root by the least terminal angle in the set in a fixed circular coordinate cut. Distinct projected vertices have distinct terminal angles almost surely by common-future polarity. Use the folded graph as in NRY47-5. Write $R$ for the set of the chosen root angles. The measurable tests invariant under shortening are angular representatives by N361 §1 and the ordinary projected tail argument. For each vertex $i$ of the component of a root $o$, write $h_i=\lim s_i/s_o$, using $s_i=-\log|X_i|$ along the actual common motion. The ratio exists and belongs to $(0,\infty)$, by multiplication along the finite path of doubly priced edges and the two price limits. It is independent of the path by the common final interval. In particular $h_o=1$.

Exactly the angular mass identity of NRY47-5 §1 holds:
\[
                  |E'|=\int_R\sum_{i\in B(o)} h_i\,do .              \tag{1}
\]
For clarity, positive-price lists at each endpoint are countable unions of bounded lists per compact source and price cutoff. They are measurable functions of the initial angle, with no duplicate opposite terminal angle for different lifted germs. On a fixed compact restriction partition such a two-sided list by the two indices in the opposite lists, giving partial angular bijections. The same terminal law has densities $\alpha_i=\lim v_e/s_i$ at the source vertex and $\alpha_j=\lim v_e/s_j$ at the other, by the positive-list identity of NLT43-2. The pullback of output length is thus $(h_j/h_i)$ times the initial length. Choose one common compact restriction per edge in a countable partition, compose finitely many partial bijections and count each reached vertex by its first successful word. Different roots cannot reach the same vertex, and all vertices in the chosen graph are thus covered. This proves (1) and the measurability of $h_i$ as a function $h$ of the terminal angle on $E'$. The use of two positive lists is essential. There is no assertion of a countable angular list at a zero-price incidence.

It follows that almost every such block has at most finitely many vertices with $h_i\ge\eta$ for each $\eta>0$. The exceptional blocks are null also as viewed from the reached vertices, by (1). In particular $h>0$ at almost every angle of $E'$ and
\[
                      |\{\xi\in E':h(\xi)<\eta\}|\to0
                            \qquad(\eta\downarrow0).                \tag{2}
\]

Run NDI48-2 **without conditioning**. Denote the angular ends of its selected slots by $\xi_q$. The event $D_0=\{\xi_0\in E'\}$ has positive probability by the interior Poisson law. On it all the countably many selections lie in that same block almost surely. In fact every attachment is an actual edge from $C$ with a common future. Any exceptional test null for the actual terminal law on $C$ has probability zero at every ordinary start on it by the nonnegative harmonic minimum principle. The projected exceptions are null at every disk start by the harmonic tail test. Thus the graph and positivity assertions apply successively at the adaptive attachment times by the conditional Brownian laws in NDI48-2. One can equivalently apply the simultaneous finite-walk null comparison of N361 and take a countable union. Neither argument selects an inverse germ on the basis of an angular atom at an unpriced end.

By (1) and finite repetitions in NDI48-2, $h(\xi_q)\to0$ on $D_0$. On the other hand for each $\eta>0$,
\[
 \Pr(D_0)
   \le\liminf_{q\to\infty}\Pr(\xi_q\in E',\ h(\xi_q)<\eta)
   \le C_0\,|\{\xi\in E':h(\xi)<\eta\}|.
\]
The final bound is the **unconditional** compact Poisson bound of NDI48-2. Equation (2) gives a contradiction. This establishes the measured obstruction even when there are other unpriced edges that are not used as steps of this chosen graph.

## 2. Elimination of $m=\infty$

Suppose $m=\infty$ and write $E$ for finite reach of ordinary marks, with $|E|\ge |M|>0$ by N291 and the ordinary list theorem. Almost every folded component on $E$ has exactly one marked vertex. A genuine finite simple cycle must occur. For example NRY47-5 forces a finite subgraph with $e\ge2n$, which contains a cycle. Only existence is needed here. Alternatively use N361: a folded tree lifts to two trees in the two colors, each with one mark and no incidence excess, and there are at most two colored marks over a single folded mark. The cycle-free alternative would violate that theorem.

Take one component $C$ carrying a cycle edge. By NDI48-1 it has no ordinary loss and almost every terminal edge belongs to a finite cycle. By definition of the retained set in N287 it carries an open real arc; under the present interior hypothesis it therefore has the real oval of NDI48-2. By NRY47-4 all its edges over $E$ have both prices positive, including the exchanges. These assertions concern every actual terminal incidence up to the null comparisons of N361, not just the originally observed cycle.

Use $E'=E$ in §1 and take the graph of **all** doubly priced edges there. As in NRY47-5 §1 it has a canonical root in each block. Indeed every discarded edge is a bridge, since all finite cycles are doubly priced by NRY47-4. In the connected graph before deletion the unique marked vertex determines the root of each retained block. It is the mark itself if present, otherwise the child endpoint of the last discarded bridge on a finite path from that mark. Every connecting path into the block from the mark must enter by that bridge, by deletion of a bridge. Thus this root is well defined, measurable by the finite reach and bridge tests of N361, and invariant under rerooting within the block. This construction needs no disintegration of the potentially infinite zero-price incidence list at a parent. It contradicts §1. Hence $m<\infty$.

## Scope

The argument uses the physical continuation to full analytic real ovals and the no-ordinary consequence of a short cycle, together with the price theorem NRY47-4. In particular the NRY47-1 full-profile test and its pure large-end estimates have not been substituted by generic finite-dimensional rank. NRY47-6 §2 gives the explicit forward-belt R998 check on those estimates. The present result alone does not eliminate a genuinely finite first marked return. It does not assert that a no-loss component cannot exist on an orbit with no finite selection, or if the two-sided price hypothesis of §1 fails.
