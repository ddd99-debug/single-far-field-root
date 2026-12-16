# N317. Polynomial physical depth and a compressed price on a two-root excursion

Use N311–315, with the actual degree two. Suppose a sequence of ordinary starts has both high moduli between fixed positive multiples of $S$, $\Delta=o(S)$, and
\[
   S^{-1/4}\le\eta\to0,\qquad
   \log(2+{\cal N}_\eta)\le C_0 S,\qquad
                \max_{j,\sigma}|\sigma h\Re q_j|\le C_0 S .
\]
Take $C_0\ge h$. A fixed enlargement of $S$ in N315 is harmless. Until either tagged root leaves a fixed scaled radial band, with probability tending to one:
* $\sup |\Delta|/S=o(1)$ and $\log(2+{\cal N}_\eta)\le C_1 S$ with $C_1$ fixed;
* the physical depth $b$ is at most $K_1\log S$ with $K_1$ fixed;
* for each sign, on any fixed buffered scaled test annulus, at every time $u$,
\[
 \log(2+\sup(|Z_{\sigma h}|+|H_\sigma|))
   \le \max\left\{ C_0 S+o(S),\
                      \sup_{r\le u}\sigma h\Re q_1(r)\right\}
                            +O(S^{.65}).                            \tag{1}
\]
The initial $o(S)$ need only be fixed along the sequence, so (1) gives a power saving at a gate whose signed height exceeds the initial allowance by a fixed fraction of $S$. Either tag can be used alone. In this note and its applications $o(1)$ on high-probability events means uniform deterministic tolerances tending to zero after discarding negligible events.

## 1. Weighted norm

The initial norm gives N311 (1) by area mean and the primitive at a root. Thus N311 (2) applies. Section 2 of its proof gives the same $O(S)$ log bound on the test derivative and value throughout each fixed buffered scaled annulus during this motion, with a deterministic large constant, with probability tending to one. To propagate the global area norm, use the weight $\exp(-\eta ||t|-S|)$ on $|t|>t_0$ with the same $\eta$ as in the hypothesis, in particular
\[
                       \eta\ge S^{-1/4}.                            \tag{2}
\]
This additional restriction on the auxiliary norm will suffice for this note. The initial weighted norm costs at most the previous one times $e^{\eta S}$. Integrate the primitive in each direction from the circle $|t|=S$, where it has the preceding $O(S)$ log bound. With the new weight the radial integral operator has norm $\le C/\eta$: on the inner side $\sqrt{r/v}\le1$ for $r\le v$, and on the outer side $\sqrt{r/v}\le (1+(r-v)/S)^{1/2}$ for $r\ge v\ge S$. Thus in this space $\|V Z\|\le e^{C S}+C\eta^{-1}\|H\|$. Itô for $\log(e^{2CS}+\|H\|^2)$ as in N311 gives drift from above and martingale bracket at most $C\eta^{-2} d\langle a\rangle$, up to the earlier circle cutoff. By §1 of N311 and (2) the upper additional cost is $o_{\Pr}(S)$. Undoing the weight gives the first claim. All estimates can first be stopped on compact subsets of the ordinary low collar.

If the second claim failed along the retained outcomes with unbounded $b/\log S$, pick one violating ordinary point on each of a subsequence. The first claim and the band bounds give N315 at those points, with a fixed enlargement of $S$. This is impossible. In particular after restricting by deterministic tolerances in the first claim, we may use a single finite upper bound for $b/\log S$ on all these paths. No explicit value of this constant will be needed.

## 2. A short path in a four-dimensional chart

Use disks centered at the current $a$ with radius a small fixed multiple of $\mathrm{dist}(a,L_{\rm miss})$, ending each segment upon displacement by that radius or the prescribed final stop. Use buffers inside the half-distance disks. Up to $b\le K_1\log S$ the number of completed segments is at most a fixed power of $\log S$ with probability tending to one. Indeed the expected integral of $\mathrm{dist}^{-2}\,d\langle a\rangle$ up to this depth stop is $O(1+K_1\log S)$ by the distance-band argument in N315 §2. The expected count is bounded by a constant times this quantity by stopped isometry applied on each segment with position divided by the starting radius. One may first sum a fixed truncated list. For selection of arbitrary later gates the list is formed on the full band motion truncated at this depth cutoff, independently of the gate level.

Use a normalized coordinate $z$ on each disk, permitting a fixed buffer. The monic quadratic equation for the physical opposite roots has coefficients bounded by a fixed power of $S$ on the buffer by the harmonic sum and Harnack as in N315. Approximate it there on a smaller disk (still buffered) by a monic polynomial $P(z,Q)$, with $z$ degree $O(\log S)$, to error $S^{-B}$ at $|Q|\le C S$ for any required fixed $B$. Consider a segment or any prefix of it with the actual tag $Q=q_1$, signed price $\sigma h\Re Q\le A$, and $l S\le|Q|\le L S$. In the variables $z,Q/S$ the actual path lies in the compact semialgebraic set
\[
     |z|\le1,\quad l S\le|Q|\le L S,\quad \sigma h\Re Q\le A,\quad
                            |P(z,Q)|\le S^{-B}.
\]
We can join its endpoints **in all four real coordinates** by a rectifiable path in this set of length at most a fixed power of $\log S$ in the scaled coordinates. At each position at least one true opposite root differs from $Q$ by $O(S^{-B/2})$ by the monic equation. The selected nearby tag need not vary continuously.

For precision on the elementary complexity step, the fixed-dimensional cylindrical decomposition used in NCY43-05 §2 gives polynomially many cells in the degrees and number of tests, with defining formulas of polynomial size and degree in fixed dimension. The same one-variable projection argument gives polynomial complexity for boundedly many additional real variables and a fixed number of quantifier blocks in fixed dimension. In fact order the real roots of the projection families obtained by coefficients, discriminants and subresultants at each step (the number of levels is fixed); truth of the eliminated sign questions is constant on the base cells. To see the path consequence directly, points of a single cell can be joined inside by lifting a path in its base. For a graph use its continuous root; for an open band join to the midsection by vertical segments and lift there. Bounding boxes can be included, so infinite ends are unnecessary. Proceed by dimension, producing a fixed number of parametric arcs of polynomial description. Ordered roots can be specified with polynomially many tests by the univariate variation or Thom signs on the cell, allowing a common further sign subdivision by derivatives. To include arbitrary limit points in a closure take the cell intersected with a sphere of radius $r$ about that point and select one point by the same decomposition with $r$ first, using graph sections and midsections on a small positive interval at zero. Its limit is the specified point. This yields a bounded number of extra arcs for joining closures. A chain of intersecting closed cell closures in the compact set suffices because it is a finite closed cover and the original path is connected. All arcs have polynomial total length in the fixed box: decompose their graphs onto each parameter-coordinate plane and split into monotone pieces at derivative zeros of the square-free defining curves and their exceptional fibers as in NCY43-05. Each coordinate has bounded variation per monotone piece and the number is polynomial. This argument uses no lower bound for the distance to a discriminant.

## 3. Moving weight on the replacement paths

The physical length in $a$ per replacement is polylogarithmic, and the length in $Q$ is at most $S$ times a polylogarithm. Use a fixed scaled annulus containing the tags and all test radii in (1) with a fixed buffer. Move the test weight $\exp(-S^{-1/2}\,\mathrm{dist}(Q,t))$ with the replacement tag, using intrinsic test distance in this annulus, and take a sup for the derivative. The weight changes by at most an exponential of $S^{-1/2}$ times tag travel. The genuine nearby root gives the primitive bound
\[
 \sup w |Z_{\sigma h}|
       \le \exp\{\max(A,0)+O(\sqrt S+\log S)\}
                   +C\sqrt S \sup w |H_\sigma|.
\]
Use a short join to $Q$ and integration on a length-minimizing path to the test. The scalar equation $dH_\sigma=V Z_{\sigma h}\,da$ along the low replacement gives log Gronwall cost at most $C\sqrt S$ times low length plus the moving-weight cost, up to logarithmic terms. Removing the weight on a segment costs $O(\sqrt S)$. More explicitly at each step the previous norm and the exponential primitive bound are added before multiplication by the Gronwall factor, so the forcing is taken by a maximum in log up to a fixed additive constant and a log of the path length. Each replacement stays on one buffered low disk and the low endpoints are the true ones. The physical cosine sign is transported on that disk. Summing over all segments and treating a last prefix in the same manner gives (1), since the total cost $O(\sqrt S\,\mathrm{polylog}(S))$ is covered by $S^{.65}$. The initial price over each enlarged fixed annulus is $\le C_0 S+o(S)$ by the area norm. This proves the claims, subject to (2).
