# NAP36-1. Two independent inexpensive real disks, or a lower growth restriction on the genuine height maximum

This is in the physical one-axial-puncture alternative of N201, NRA30-planar and N239. Keep the two true signs and the strengthened cone price $\lambda^\circ$ of NRA30-access. The full height maximum $M_*(r)$ of N119 uses the entire symmetric incidence containing the two genuine continuations. Write
\[
          G(t)=\log M_*(e^t),\qquad
          L(P)=\inf\{\log(1/|x|): (A,x)\ {\rm marked},\ |A|\ge P\}.
\]
By N119, $G$ is eventually increasing, convex and unbounded, and $G(t)/t\to\infty$. By physical escape and eventual monotonicity,
\[
                             L(P)=G^{-1}(\log P)
\]
for sufficiently large $P$. One may also use the eventual radial supremum in this formula. In particular $L(P)\to+\infty$.

Take two arbitrary prescribed marked germs with starting moduli both comparable with $S\to\infty$ and $\lambda^\circ\le C S$ at both starts, as in N239. For fixed $\varepsilon>0$, $T>110$, seek continuations, **independent** on the two sides, to
\[
             A=su,\quad C=sv,\qquad |u-100|<3,\quad |v-100|<3,
                        \qquad s\ge S .                              \tag{1}
\]
Require both inverse disks to be univalent and nonzero in the low coordinate, with low coordinates tending uniformly to zero, and at each real center require
\[
 \log^+\sup_{\sigma,\ 1/2\le |t|\le Ts,\ {\rm marks}}
       \left|\partial_t\left(\sqrt{t-x}\,s_\sigma(t,x)\right)\right|
                           \le\varepsilon s,                         \tag{2}
\]
with $y$ replacing $x$ at the other end. Here $s_\sigma$ denotes the actual scattered wave as in NRA30. We use $C$ also for harmless bounds when it cannot be a height.

**Claim.** If the two continuations cannot be obtained for all sufficiently late starts, then
\[
         \lim_{t\to\infty}\frac{\log G(t)}{t}=+\infty,
           \qquad
         \limsup_{t\to\infty}\frac{\log\log G(t)}{t}=+\infty.          \tag{3}
\]
In particular if either growth condition fails, there are simultaneous independent disks with cost $o(s)$ on every fixed inner-to-outer cone by diagonal selection. The scale $s/S$ need not be bounded. With the entrance data of NRA30-access the same assertion allows short separate access paths of length $O(1+\log s)$ and both initial short-test log costs $\le\varepsilon s$. We give the needed entrance formulation below.

This is a statement about independent height maps, not a continuation of a low middle edge. Coincidence of the two selected projected sheets is not excluded.

## 1. The unrestricted graph of price-controlled moves

Use the drawing of NRA30-planar §2 with one fixed even $q$ so large that $p=q/2$ satisfies
\[
                            \eta=2\sqrt{18/p}<1.
\]
For example $q=1024$ works. Use $q$ ordered paths and $q-1$ modifications. Denote its scale multiplier by $M=200r_{q-1}$ and the levels by $S_j=M^j S$, $j\ge0$. The $r_i$ will be chosen with all successive ratios, and $r_1$, sufficiently large depending on the fixed data. Use one fixed sufficiently small parameter disk $\mathcal D$ about $1$ as in that drawing. Its points are denoted by $z$. Both projections use the same target drawing. The target vertices are $S_j z$. A branch at such a vertex is allowed to take any of the $q$ paths to $S_{j+1}z$.

We explain carefully why all finite horizons are available without a cumulative length restriction. Increase the initial clipping constants of NRA30-planar if necessary to cover the given initial annular ratios. Both projections are graphs over their low coordinates on the open bands
\[
                 |A|>cS,\qquad \lambda^\circ<B|A|
\]
and the corresponding bands for $C$, with $c>0$ sufficiently small, $B$ sufficiently large and fixed, by N201. Their areas in the metric $\rho(x)=1/(|x|\log(1/|x|))$ are $o(1)$ by NRA30-planar (2), in view of $|x|<\delta_S=o(1)$ uniformly there. We use the height cutoff, regular projection and energy argument of §§1–3 of that note. For a set of $z$ with complement of area $o(1)$, the countable drawing misses all critical values and the sum of squared $\rho$-lengths of distinct lifts, including partial paths up to the price stop, is $o(1)$, over **all** stages in each projection. This is (4) there with bounded overlap of the target annuli. It is a bound on all the edges at once, irrespective of their accessibility.

Choose a common $z$ admitting the initial controlled entrances of N239, with each initial vertex of price $\le C_0 S$ for fixed $C_0$. At a vertex of stage $j$ with price $\le C_0 S_j$, every one of the $q$ outgoing paths stays below $2 M C_0 S_j$ and ends below $C_0 S_{j+1}$. Indeed **this edge alone** has $\rho$-length $o(1)$ up to the price cutoff. The two lower clips and the local Lipschitz bound of NRA30-planar §1 with NRA30-access §1 exclude the cutoff and restore the price at the next vertex. Compactness of each finite length path in the punctured disk and the regular target paths give the continuation. The constants are uniform in $j$. Induction gives every finite stage, with finitely many reachable vertices at each stage. We do not assert a bounded total $\rho$-length, or finiteness of the union of all the stages.

We shall use a measurable subset of admissible $z$ of positive area with both starting vertices in a fixed compact punctured region depending on $S$. Here are details. Run the two entrance procedures separately. On the fixed scaled target annulus the killed heat kernel at time one is bounded below on $\overline{\mathcal D}$ from the compact set of initial heights. The probability loss at the price stop is $o(1)$ by the shrinking-disk estimate of NRA30-planar §3. The event of an entrance with the low endpoint closer to zero than a chosen $a(S)>0$ has arbitrarily small probability on taking $a(S)$ small at fixed $S$, because the lifted endpoint is nonzero almost surely on success. Each entrance endpoint subprobability has a density on $\mathcal D$, being dominated by the unrestricted height motion. Thus after these deletions, for all sufficiently large $S$ both admit entrances with $|x|,|y|\ge a(S)$ on a common set of positive area, with a uniform positive lower bound on this area if desired. Disintegration at the target endpoint suffices for selecting the entrances at almost every such $z$. Intersect also with the preceding energy and regularity set, and call the resulting set $D$. Write $\Lambda_0=\log(1/a(S))$, increasing it to be positive. The number $\Lambda_0$ need not have any bound as $S\to\infty$. We will fix $S$ before taking the stage limit.

## 2. What a repeated lifted endpoint gives

Fix one of the two projections and a stage $j$. Work over all $z\in D$ for which the preceding choices are available. Call a label $i\in\{1,\ldots,q-1\}$ available at this stage in this projection if some reachable vertex gives the inexpensive inverse disk from the $i$th modification of the drawing, with center $100s$ and $s=r_i S_j$. This disk and its price refer to (1)–(2); the center and scale use the prescribed real $r_i$, **independent of $z$**. More precisely it is enough to count the disks obtained from the following digons.

At a reachable vertex group parallel outgoing edges by their final vertex. Take a sublist ending at a common vertex and order it by increasing labels. Consecutive pairs in this sublist bound disjoint open digons on the sphere in their subdrawing. All but at most two such faces avoid $0,\infty$; these are the only exclusions required. Each remaining pair with lower label $i$ gives a univalent inverse on the entire target lens by NRA30-planar §§4–5. To recall the essential points, the cyclic order is preserved at the starting vertex by the regular holomorphic projection. In the chosen bounded region the fixed-test maximum principle extends the price bound from the contour. The graph projection remains single valued above a lower fixed height cutoff by N201. The total flux of $\log |A|$ at the original boundary is zero by zero winding; each inner regular low-modulus boundary would contribute strictly negatively. There are therefore no such internal holes. Degree one on the target lens gives the asserted inverse with its actual mark. It contains the unrotated disk $|A-100r_i S_j|<4r_i S_j$ for all $z$ of our drawing.

The center approach uses only the initial part of the lower edge through the earlier modifications and an interior transverse entrance as in NRA30-planar §6. In the height plane its imaginary part is bounded by $(15r_{i-1}+5)S_j$, $r_0=1$. The initial vertex price is $\le C_0 S_j$, so the same true two-sign anchor and mixed derivative equations there give
\[
  \log^+\|H\|_{\rm center}
    \le \max\{K C_0,(k/2)(15r_{i-1}+5)\} S_j+o(S_j).
\]
Here $H$ denotes the derivative in (2). The cone may be enlarged by any fixed factors, with the stronger inner bound from NRA30-access §1. Choose all the ratios and $r_1$ sufficiently large for (2) with slack. The $o(S_j)$ is uniform in the stage and all reachable vertices for sufficiently late starts, by the single-edge energy bound, uniform shrinking in the low coordinate and the finite list of cone ratios. No earlier length is added to the derivative price since the clipped price was restored at that stage's starting vertex. The estimates apply to both signs of the prescribed plane, without adding any auxiliary incident field.

Under the short entrance hypothesis one includes the short access requirement in availability. The preceding construction still gives such a path. Append the $j$ preceding low edges to the prescribed initial approach and then the partial edge and center entrance just used. Each earlier edge has ordinary length $o(1)$, so the total additional length is $O(j+1)=O(1+\log s)$. Along the entire earlier stages $\nu<j$ the true short-test log cost is at most $C_2 M S_\nu\le C_2 S_j$ for $C_2$ independent of $M$, by the two-turn integration of $H$ from the actual marked anchor on the price plateau as in NRA30-access §2. The last stage and center entrance have the preceding center bound on every initial portion, with at most logarithmic errors for the short tests. Increasing the fixed ratios absorbs all these costs into $\varepsilon s$. The short entrance hypothesis used here is that each side admits entrance vertices on a common positive-area set $D$ as above, with a path from its fixed test point, avoiding zero, of length $O(1+\log S)$ and both short-test log costs $O(S)$. In the sampling setting of NRA30-access §2 one obtains this for a subset of starting pairs of relative probability tending to one, when the starting heights are comparable with the common scale. Indeed the bad-path probability in the two entrance procedures there tends to zero by the same deterministic dyadic cover and marginal argument. By conditioning on the initial data, outside a set of vanishing relative probability the two conditional losses are $o(1)$, and the area argument of §1 applies. This asserts separate access only.

An immediate consequence of the digon argument is the following uniform property:

* At any reachable source, edges with **unavailable** labels have multiplicity at most three between it and any one successor.

Otherwise four such labels at the same endpoint would give at least three intervening faces, one of them good. Its lower label would be available. The property applies even if a parallel group also contains many other available labels.

## 3. Assigning a projection at each stage

Suppose for one fixed sufficiently late pair of starts the inexpensive disks cannot be obtained simultaneously by the preceding construction. The two sets of available labels must be disjoint at **every** stage. This is why we took the union over admissible entrance parameters independently. If they intersected, we could use the two possibly different entrance parameters leading to the same real disk.

For each $j$ assign one of the two projections with at least $p=q/2$ unavailable labels, breaking ties arbitrarily. Fix $p$ such labels there. The assignments depend on the fixed pair of starts and the construction, but not on which $z\in D$ will be used to estimate lengths. Write
\[
 N_i(j)=\#\{0\le l<j:\text{projection }i\text{ was assigned at }l\},
 \qquad W_i(j)=\sum_{l=0}^{j-1}\eta^{2N_i(l)},\qquad i=1,2.
\]
In particular $N_1(j)+N_2(j)=j$.

On either projection start at an admissible entrance vertex and use equal probabilities on its $p$ retained labels when assigned, and a fixed single label otherwise. Each target label lifts as an injection between regular vertices by reversing the path. The single-label transition thus has counting $\ell^2$ norm at most one. The retained transition has norm at most $\eta$ by NRA30-synchronization §2: the underlying finite bipartite graph is planar with edge multiplicities at most three, so orient by successive deletion of a vertex of degree at most 18 and split into two matrices with one degree bound $18/p$ and both normalized degrees at most one. These estimates apply to reachable vertices since all required outgoing edges exist and are planar. The law $p_l$ of the source at stage $l$ in projection $i$ consequently has
\[
                               \|p_l\|_2\le\eta^{N_i(l)}.              \tag{4}
\]
This probability is over choices of the graph edges and uses no new incident wave or physical conditioning.

## 4. A radial metric truncated at the required height

Keep $S$ fixed and let $j$ be arbitrary and large. Put
\[
                     L_j=L(S_j/2).
\]
Every reached vertex of stage $j$ has $\log(1/|x|)\ge L_j$ by the definition, since $|z|>1/2$. For this horizon measure each low lifted edge by the length
\[
                      l_j(e)=\int_e \mathbf1_{\{|x|>e^{-L_j}\}}
                                                      \frac{|dx|}{|x|}.
\]
The symbol $x$ here serves either projection. A path to stage $j$ has total such length at least $L_j-\Lambda_0$, by variation of $\min(\log(1/|x|),L_j)$. The argument does not require monotone radial progress.

There is a $z\in D$, which can depend on $j$, for which
\[
                          \sum_e l_j(e)^2\le C_3 L_j                  \tag{5}
\]
over all distinct lifts in the two graphs through that horizon. In fact repeat the change-of-variables argument in NRA30-planar (4) with $\rho$ replaced by $\mathbf1_{|x|>e^{-L_j}}/|x|$. The area of the relevant low annulus in this squared metric is at most $2\pi L_j$ in each projection. Planarity over the low variable in the whole band, summable over the bounded overlap of target annuli, gives the integrated energy bound $C L_j$. Cauchy–Schwarz along each path gives the bound for the sum of squared lengths in mean, since the drawing has fixed parametrization and distinct lifts of one oriented path cannot meet away from endpoints. One may integrate the energy of **all** inverse pieces before making any selections of reachable vertices. The fixed positive area of $D$ proves (5). Uniform choice of $z$ for all horizons is unnecessary because the unavailable labels were determined over the whole set $D$.

Take expectations of total length under (4). If $\pi_l(e\mid v)$ is the edge probability at $v$, the sum over all stage-$l$ edges of $p_l(v)^2\pi_l(e\mid v)^2$ is at most $\|p_l\|_2^2$. Cauchy–Schwarz over all stages and edges thus gives
\[
                    (L_j-\Lambda_0)_+^2\le C_3 L_j W_i(j)
                            \qquad (i=1,2).                           \tag{6}
\]
In particular
\[
                         L_j\le 2\Lambda_0+4 C_3\min_i W_i(j).        \tag{7}
\]
The essential point is linear dependence on the sum of squared source masses. The finite-area complete metric alone does not give this radial relation.

## 5. The growth consequence, including changes of assignment

Since $L_j\to\infty$, both $W_i(j)$ diverge. Both assignments occur infinitely often; otherwise one of the two $W_i$ remains bounded by a geometric series. In particular $N_i(j)\to\infty$ and $W_i(j)=o(j)$ for both. Put $a=-2\log\eta>0$. For each large $j$ take
\[
                  t=\left\lceil(4/a)\log(j+1)\right\rceil .
\]
At least one $i$ has $N_i(t)\ge t/2$. For that $i$,
\[
                  W_i(j)\le W_i(t)+j e^{-a t/2}=o(\log j).
\]
The little-oh is uniform between the two choices since there are only two sequences. Consequently $L_j=o(\log j)$. By monotonicity and $\log(S_j/2)=j\log M+O_S(1)$ this gives $G^{-1}(u)=o(\log u)$ for **all** large $u$, proving the first limit of (3).

In fact $N_1(j)=N_2(j)=j/2$ for infinitely many $j$. Otherwise one of the integers $N_i(j)$ eventually stays above $j/2$, since the difference changes by one per step. This would make the corresponding $W_i$ bounded. At any such equality let $J=\lfloor e^{a j/4}\rfloor$. For both sides,
\[
                       W_i(J)\le W_i(j)+Je^{-a j/2}
                                  = W_i(j)+o(1).
\]
It follows that $L_J=o(\log j)=o(\log\log J)$ along this sequence. As $G(L_J)=\log(S_J/2)$, the second assertion in (3) follows.

There is a related constraint on alternation. Each $i$ must have
\[
                    \liminf_{j\to\infty}\frac{N_i(j)}{\log j}
                                    \le 1/a,                          \tag{8}
\]
or its $W_i$ would converge by comparison with a summable power. In particular each assignment has upper asymptotic density one along a subsequence and lower density zero. Between equalities and later indices witnessing (8) there must be extremely long intervals with one-sided prevalence. This combinatorial restriction is not by itself a contradiction.

All the estimates used for the stage limit were made at one fixed sufficiently late pair of starts. If the requested disks fail for arbitrarily late starts, fix such a pair. The conclusions (3) are about the actual global height maximum, independent of that choice. This proves the claim. The two-sign price and the small derivative estimate both use the true plane through N201 and the actual large-root anchor. No counterpart for the mixed R998 examples is assumed. Nothing proved here supplies the low-incidence identification or the separation of the two enlarged path sets needed in N221.