# NST35-1. A simultaneous high star with no loss in the number of tested leaves

This is a result on the genuine one-axial-puncture alternative of R2243 and N119, with the two physical signs, actual radial determinations, the complete reduced symmetric incidence, and the fixed short test of N187. All continuations and clocks below are on the physical marked normalization. The finite graph argument N185 alone has a loss when the graph is large. Here we obtain a bound growing linearly with the number of tested leaves, using only estimates on individual edges.

Write
\[
 v=\log n,\qquad s_j=-\log\operatorname{cap} K_j,\qquad
 \ell_j=\max_{K_j}|x|,\qquad
 f_j=f_j(1),\qquad \alpha_j=\mu_j\{|a|>1\}
\]
as in NMA26-reciprocal, NMA26-price and NFA28-gap. Thus $s_n\sim D_n$, $s_n=o(f_n)$, $f_n\sim\alpha_n v$, $\alpha_n\le1+O(n^{-c})$. Use arbitrarily large levels from N213, N217 and NHJ27-lines, taking $s_n-s_{n/2}=o(1)$ as well. The same selection proof allows this extra fixed ratio. Put $h=n^{3/4}$. In N217 we use $16h$ in place of $h$, which changes only fixed factors in the proof, including the dyadic translates in its clock estimate.

## Statement

Take any ordinary starting center $b$ on $|b|=1$ and any finite list of distinct initial leaf values $x_i$ on genuine nonconstant marked joint curves over $b$, with
\[
                   C_0\ell_n\le |x_i|\le1/4 .                       \tag{1}
\]
Choose $C_0$ a sufficiently large absolute constant. The list and the starting point may vary with $n$. Mark either available lift if more than one lies over the same pair. Write $P$ for the number of leaves. No pairwise leaf separation is assumed.

There is an outcome on the genuine common projection with at least
\[
                             c\alpha_n P                             \tag{2}
\]
successful leaves. More precisely the expected number of selectable successes has this lower bound, and the probability of obtaining at least half the bound is $\ge c'\alpha_n$ for a nonempty list. At **one and the same point of the projected motion**, putting $m=n-2h$, the selected leaves and the center (denoted by their current values) satisfy:

* For every selected leaf there is an actual chain $b\longleftrightarrow x_i\longleftrightarrow A_i$, with distinct $x_i$ and each $|A_i|\le C n$. The $A_i$ may initially be sought in any prescribed pair of bounded horizontal windows, one on each limiting bank, each with nonempty interior. More precisely the scaled endpoints $A_i/n$ are within $o(1)$ of those windows. There was no fixed choice of high mark at the start.
* All low vertices are exterior to or on $K_m$, some vertex is in contact and each has $g_m\le C m^{-1/2}$, $J/e^m=1+O(n^{-c_1})$. The separation on **every actual middle edge** satisfies $|x_i-b|\ge n^{-o(1)}$. For both signs,
\[
              Z_\sigma(x_i,1)^2+Z_\sigma(b,1)^2
                               =O(e^{2m} n^{-c_1}).                \tag{3}
\]
Here the squared comparison uses the allowed radial choices of N185. One common sign $\sigma$ has anchored modulus $(1+O(n^{-c_1}))e^m$ throughout the star. Every high satisfies
\[
                   -\sigma k\,\Im A_i/2=n+O(n^{0.94}).             \tag{4}
\]
* For each edge of the low star there are the two initial paths of N203, with opposite tests $1,-1$, ending at these low coordinates. They avoid zero, have lengths and reciprocal mutual distance $\le n^{o(1)}$, and both fixed-test signs on them cost at most $m+O(1)$ in upper log modulus. At every leaf the two true scattered derivatives on $1/2\le|t|\le L n$ have upper log cost $m+o(n)$ for each fixed $L$, on both turns.

There is no assertion of mutual separation between different leaves, of distinctness of the final $A_i$, or of a common high chart in a neighborhood. No independence of labels is used.

## 1. Uniform input for one edge

Run ordinary Brownian motion from $b$ to the first contact with $K_n$. Lift all the chosen leaves over this same motion. They can be continued up to that contact almost surely by the argument of N213 §2: the projected path is in a random compact punctured annulus, the corresponding leaves remain bounded by R2243, an infinite planar clock while bounded is impossible, and the puncture and countable critical values are polar. The same reasoning gives all required joint subedges of the incident graph. Distinct leaf germs cannot coalesce on the motion: any coincidences of unequal germs away from critical values are isolated locally and project into a countable set by second countability. If an $x_i$ path has not reached $K_n$ by the end of the common $b$ path, complete its own Brownian projection to that contact. The auxiliary completions are used only to choose successes. The common point asserted in the statement always precedes them. A finite collection of such completions can be chosen on a product extension, without requiring any independence before their starts.

Denote by $\tau_a(j)$ the first hit of $K_j$ for projection $a$ in common motion, allowing the indicated completion only for comparisons within that leaf. Regular projections are conformal time changes of planar Brownian motion. All thresholds used below are in $[n-16h,n]$. The capacities there are comparable to $\operatorname{cap}K_n$ by monotonicity and the selection; hence $\ell_j\le C\ell_n$ by N183 (4). By (1) both initial coordinates lie at disk parameters of modulus $\le1/2$ in each of these exterior maps. For example $|\Phi_j(z)|\le C\ell_j/|z|$ by (4) there. Thus each first-contact law is bounded above and below by absolute positive multiples of its harmonic measure at infinity.

For a single leaf the chance that its own $K_n$ contact has a high in either of the prescribed windows is at least $c\alpha_n$. Indeed NHJ27-lines gives a positive limiting fraction of the normalized count, the excess count in NFA28-gap is power-small and $1/\alpha_n=O(\log n)$. On that event retain the unique high using N217. Its mark exists throughout
\[
                     [\tau_{x_i}(n-16h),\tau_{x_i}(n)],             \tag{5}
\]
staying within $n^{0.94}$ of the endpoint, satisfying the absolute height bound (4) up to the choice of sign, and suppressing the opposite short-test sign to $\le e^{n-8h}$ over the whole interval. The exceptional probability is power-small uniformly for these starts. In detail N217 only uses the joint law of the projected path from $\tau_{x_i}(n-16h)$ onwards and the full list of true heights there. This path law is dominated by a constant times that from its fixed annulus start, by the contact-law comparison and the Markov property. Its conclusions concern every terminal high and the entire previous list, not an inherited enumeration depending on a particular past.

## 2. Prices charged only to the individual edge

For this edge run the two-coordinate first-stop comparison of N183, N185 and NHJ27-synced at levels $j=m,n-3h$ separately. Choose $\eta_n\to0$ with
\[
                  \eta_n\gg s_n/f_n,\qquad
                  \eta_n\gg(\log v)/v .
\]
Here $\gg$ denotes a ratio tending to infinity. In both comparisons require that until and including the **earlier** first contact the coordinates stay below $j^{1/100}/2$ in modulus and have distance at least $\ell_j n^{-\eta_n}$. These extras together cost $o(\alpha_n)$, uniformly in the leaf.

For the modulus bound use the positive harmonic tests $g_j$ on the two coordinates stopped at the earlier contact or the indicated modulus threshold. Their initial values are $O(1+s_n)$, hence the price is $O((1+s_n)/v)=o(\alpha_n)$. For separation also stop at the first violation of the new distance. The expected positive part of $\log|x_i-b|$ is $O(1+s_n)$ there by $\log^+|x_i-b|\le C+g_j(x_i)+g_j(b)$ and the same nonnegative harmonic tests. Its initial value is bounded below by $\log(3/4)$. Subharmonic optional stopping as in N185 thus bounds the price by $O((1+s_n)/(\eta_n v))=o(\alpha_n)$. These bounds hold for the entire interval up to the first hit, not merely at its endpoint.

Use also the good visited angular cells of N183 for that edge through the same two first stops, with the fixed-short-test implementation of NHJ27-synced. These cost only $O(n^{-c})$, uniformly since both disk starts have modulus $\le1/2$. We may require the terminal length estimates also at depths up to $4n^{-8\eta_n}$ for the $m$ comparison. The same dyadic area proof as in N183 costs at most $C n^{-4\eta_n}=o(\alpha_n)$. In particular at that depth the two terminal lengths are bounded by $C\ell_m n^{-2\eta_n}$. All estimates are on the *visited points*, including points preceding the edge's first stop.

At either earlier contact the N185 comparison now applies on the edge, since the required distance is eventually larger than $\ell_j j^{-1/2000}$. In particular the other coordinate already has $J\ge e^j(1-O(n^{-c}))$. To reach this point from its initial position it must have hit $K_{j-h}$, since it is then in the superlevel defining that filled compactum. Therefore
\[
 \tau_b(n-3h)\le \tau_{x_i}(m),\qquad
 \tau_{x_i}(n-4h)\le \tau_b(n-3h).                                 \tag{6}
\]
In the first relation use the comparison at $m$ when $x_i$ contacts first and monotonicity otherwise. In the second use level $n-3h$ if $b$ is first.

Call a leaf successful when its high and the above single-edge controls hold. Its success probability is at least $c\alpha_n$ after reducing $c$. These are unconditional estimates with uniform constants for **each** leaf of the original list. Summing expectations gives (2), without paying a total failure probability proportional to the list size. Since the count is at most $P$, obtaining at least half that bound has probability $\ge c'\alpha_n$.

## 3. A common point after selection

On a realization with a nonempty success list take the earliest time
\[
             \tau=\min\left(\tau_b(m),\
                     \min_{i\ {\rm successful}}\tau_{x_i}(m)\right).
\]
This is a pathwise selection after looking at the successes; no optional sampling at the selected time is used. By (6),
\[
             \tau_{x_i}(n-4h)\le \tau_b(n-3h)\le \tau
                        \le \tau_{x_i}(m)\le\tau_{x_i}(n)
\]
for every success. Thus (5) applies at $\tau$ for all selected leaves, and $\tau$ is in the genuine common motion before the stop on **each** selected edge.

At least one selected vertex is in contact at $m$. If it is a leaf, apply the first comparison of N185 along that edge to obtain the near-contact and saturated sign at the center. If it is the center this step is unnecessary. On each remaining edge run the next-edge comparison of N185 at the same point, with the actual controls of §2. Those are precisely its two good angular approaches, separation and modulus requirements for every edge before the earlier edge stop. The center has depth at most $C m^{-1/2}$. The two-step proof of N185 and NHJ27-synced permits this noncontacting center by its $4m^{-1/2}$ truncation estimate (one can raise the fixed factor if needed). This gives (3) and the asserted near-contact bounds. Although the number of leaves can grow, every comparison involves at most two hops. No error has been summed over the degree. In particular a single saturated sign of the center is saturated at every leaf. Since the opposite-to-high sign at each leaf costs at most $e^{n-8h}=o(e^m)$, the common saturated sign is its high sign, proving (4). Heights at the point lie on genuine incident edges by (5).

## 4. Paths and logarithmic costs

At the selected time, construct each pair of paths by the oppositely bent disk arcs of N183 at level $m$. Each endpoint has depth at most $C m^{-1/2}$. On the portions where at least one depth exceeds $n^{-8\eta_n}$ the parameter separation from that proof holds up to a fixed factor, since the sum of the two terminal depths is negligible compared to that larger depth. Distortion as in (4),(7) of N183 gives physical separation at least $c\ell_m n^{-48\eta_n}$ there. On the two remaining portions §2 bounds the terminal lengths by $C\ell_m n^{-2\eta_n}$ and the endpoints are separated by at least $\ell_m n^{-\eta_n}$. Thus the entire pair has reciprocal distance at most $n^{o(1)}$. Its lengths from a fixed small annulus are $O(1+\ell_m\log n)$ by N183, using the terminal length estimate below the cutoff. From the tests $1,-1$ one may connect to the two arcs in a fixed small outer collar with bounded length and uniform positive separation. Explicitly begin the two bent arcs at their last passage through a small fixed circle. The angular separation there is bounded below by the fixed bending angle and the expansion $\Phi_m(z)=d_m/z+O(\ell_m)$ at their parameter radii comparable to $d_m$. Interpolate angles on the fixed annulus to the two test directions with a common continuous ordering and angular separation bounded below, using linear interpolation in a lift with difference in $(0,2\pi)$. The connecting pieces are uniformly separated from the deeper arcs as well, by the same expansion on a collar of the initial circle and by the radial gap outside that collar. The two tests can be assigned either way.

All the approach values of the anchored totals use $J\le e^m$ on the exterior part, and fixed bounds on the outer collar. On the terminal small-coordinate leg, propagation of the two scattered derivatives on $1/2\le|t|\le L n$ along this path costs $m+O_L(\sqrt n+\log n)$ in upper log modulus as in (6) of NHJ27-mass: the ordered $t$ integrations and straight-segment homogeneous propagation give the square-root exponential, with the actual path used for the bounded source at $1$. This uses the true plane for the subtraction and the initial compact-annulus estimates of R2243. The selected paths may be chosen separately for each edge, as in N203. The claims are estimates at the real selected point. No disk family of paths or inverse charts follows from them.

## 5. Supply of initial leaves and a sufficient regime for an unbounded simultaneous star

Choose $b$ using the circular reciprocal formula NTH-02, with $c=1$, $R=(C_0\ell_n)^{-1}$, and the maximum $M$ in N119 for the full symmetric union. The mean of
\[
              \sum_{x\text{ over } b} \log^+(R|x|)
\]
is at least $\tfrac13\log^+ M(R/2)$ by the subharmonic maximum-to-mean bound. Over $|b|=1$ every $|x|$ is bounded by a fixed constant by escape, and the number with $|x|\ge1/4$ is uniformly bounded by local finiteness on compact ranges. Hence only $O(s_n)$ of the mean is charged to those omitted leaves, and each remaining leaf costs at most $s_n+O(1)$. The initial circle is ordinary outside a countable set. At an ordinary start there are at most two marks for each distinct projected value, by the radial double cover and reducedness. Thus one can choose a start with at least
\[
                      P\ge c\,\frac{\log M(1/(2 C_0\ell_n))}{s_n}   \tag{7}
\]
leaves for all sufficiently large selected levels. The right side tends to infinity by N119. In particular an **unbounded simultaneous star** with the above estimates is forced along any subsequence of the selected levels satisfying
\[
                \alpha_n\,\frac{\log M(1/(2 C_0\ell_n))}{s_n}
                                    \longrightarrow\infty .        \tag{8}
\]
This includes a positive lower bound for the angular probability $\alpha_n$. It also covers some regimes with $\alpha_n\to0$.

The argument does not prove (8) for all physical puncture alternatives. The bound $f_n\ge c\log M(1/(2 C_0\ell_n))$ has the wrong direction for that inference. No contradiction from an unbounded simultaneous star is asserted here: the path between its high ends has an even number of low edges, the issue in N205. A shared high end could also give an even returning diagram. The proof supplies the actual common marked incidences whenever the count is sufficient, with both low signs selected by the pure plane, not an auxiliary distribution of independent bank events.
