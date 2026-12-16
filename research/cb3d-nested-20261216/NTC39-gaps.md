# NTC39. What the common projected gates do not yet imply

## A check on the order of limits

The proof in NTC39-tracts obtains arbitrarily many disjoint projected open sets, after choosing a sufficiently late cutoff depending on the finite list. Each has an initial point from which the lower probability of crossing to radius $\exp(-d(n))$ is at least $c_i(\log n)^{-C}$, with fixed $C$. These conclusions alone cannot be sharpened to rule out all divergent $d(n)$.

For example, use the log cylinder with disjoint angular intervals of widths $w_i=2^{-i}$, $i=1,2,\ldots$, and take the straight strips $t>0$ over those intervals. Start each motion at $(1,w_i/2)$ in local strip coordinates. For $d>1$ the probability of reaching $t=d$ before leaving its strip is at least
\[
          \frac{\sinh(\pi/w_i)}{\sinh(\pi d/w_i)} .
\]
Indeed on the rectangle the harmonic function
\[
 \frac{\sinh(\pi t/w_i)}{\sinh(\pi d/w_i)}\sin(\pi\theta/w_i)
\]
is zero on the other three sides and at most one on the target. If $d(n)=\sqrt{\log\log n}$ for large $n$, each fixed $i$ therefore has a lower bound $c_i/\log n$ for all sufficiently large $n$. The same is true for any increasing unbounded $d(n)=o(\log\log n)$ after adjusting constants. This example already has the same starting log radius for every strip; the angular widths and constants need not be uniform. It is a test of the crossing argument only. It has no assigned Helmholtz pair, no actual intercepted angular labels and no sound-soft walls.

## Recorded failed inferences

1. The large modulus $s$ can be prescribed simultaneously for several components by lifting a common motion in $a$, with the NTC39-pair §7 derivative cost. This does not give a common opposite value $c$. One can stop instead on a prescribed common $c$ gate but before each stopped lift loses its high section, its projected law is only a submeasure. Two such submeasures need not overlap, even if both are nonzero. The cylinder example illustrates why counting the number of fixed components does not by itself justify an overlap.
2. Applying N195 with the original penalty to admissible pairs would regroup two large labels from different histories, potentially with one angular intersection and different logarithms. The block height gate and unpenalized score in NTC39-pair §§3–5 avoid this inference. In the large graph argument the forbidden second candidate is in the **same logarithm chart**. The result does not bound the number of other translates of the same cusp.
3. In the equal-intersection, different-shear case, logarithmic comparison in the growing rectangle can have integer zero. The two scalar equations differ by a nonzero multiple of the short column, so the argument using the exact common scalar derivative in N171 no longer applies. One cannot infer a positive lower bound for the separation from distinct labels. Propagation of exponential smallness of a regular column along a varying high graph would need a lower bound on that graph, not a bound at an arbitrary unrelated anchor.
4. The stronger NTC39-tracts limit has no uniform rate in the list size. The first remaining missing step on this route is to force an actual common controlled high fiber for the indicated distinct intersections, or a new upper restriction on the physical angular columns incompatible with (1) of that note. Neither a finite-order ansatz nor a compact-source estimate at an ordinary opposite point supplies such a restriction.

The two-plane comparison uses the prescribed unit incident term in its two genuine physical determinations. The strip model above cannot be used to certify an experiment with or without mixed incidence. The actual mixed R998 experiment also cannot be substituted in the estimates at large complex heights, since its extra entire contribution is not covered by the sine-layer estimate. No independent verification of these conditional arguments has been sought.

Status **INCOMPLETE — OPEN** for the original strict nesting task.
