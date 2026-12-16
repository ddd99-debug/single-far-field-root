# NHA37-03. A large shortage forces a large displacement of the short projection

Keep the actual normalization, one-sign records, clocks and absolute starts of NHA37-reverse and N243. All constants are for the fixed physical experiment. This argument is local to the one-puncture alternative. It permits arbitrarily many low marks over a point and small complementary holes.

Fix $N=2^j$, $q\in[N,2N]$, and a dyadic shortage $(\log N)^{40}\le T\le N$. Write $M=C_0 N\log N$ with $C_0$ sufficiently large, and use the derivative profile $P=\log^+ S$ of NHA37-clocks on the cone $1/4<|t|<10 M$, with $S=N^{1/2}\|H\|_4$. Let $\theta_q$ be the first same-sign short hit by $X$. Stop no later than the common stop of N243. In addition to the prior same-sign distant record of $Y$, credit all earlier same-sign **short** records of $X$ at times $|Y|<1$. The remaining shortage is
\[
 D_q=\left(q-\max\{N,\ \sup_{s\le\theta_q}(-\sigma k\Im Y_s/2+\tfrac12\log N),
            \ \sup_{s\le\theta_q:\ |Y_s|<1}a_\sigma(X_s)\}\right)_+.
\]
We use it only at genuine short hits before stopping. In particular $D_q>T$ implies $|Y_{\theta_q}|\ge1$.

Except for probability $O(N^{-6})$ the following holds. Suppose $D_q>T$, both projections have stayed in the strip of the common stop, and
\[
       P(X_s)\le q+2T\quad\text{whenever }|X_s|\le r_*,\ s\le\theta_q .
\]
On the interval $I$ from the last $P=q-T/4$ in this small disk to $\theta_q$, one has a pair of points of the $X$ path at distance at least
\[
 \boxed{\displaystyle \frac{c\,T\min(T,\sqrt N)}{N(\log N)^{10}}.}       \tag{1}
\]
The constants do not depend on the free level $q$ or the earlier stops. This assertion is unconditional in probability at each $q$ and $T$.

## 1. The true anchors and a two-state description on a planar base

By the strip exit estimate, the event that $|Y|\ge M$ before the stop can be deleted at cost $O(N^{-10})$. Fix a small cutoff $q_0<1$ in NPA27-product (3) and a small physical radius $r_*$ inside the domain of that estimate. Use the derivative price there, denoted here by $\lambda$, which includes both physical signs and marks. With failure probability $O(N^{-9})$ it is at most $C_1N$ along the entire path in this disk. Indeed the proof of NOC35-records §1 with the amplitude of the square-mean slack enlarged to $N^{10}(1+j)^2$ at dyadic test index $j$ uses the marginal $X$ clock stopped at the short union threshold $2N$, with the compact-start occupation bound from N241. The cost in logarithm is $2N+C\sqrt{|t|}+O(\sqrt N+\log(N|t|))$ on the enlarged cone, which implies the stated price by the plateau argument in NPA27. The same bound holds on first entering the disk by the compact parameter estimate.

In the open base $|b|<r_*$, $b\ne0,\lambda<2C_1N$, there is at most one marked label of modulus $>K\sqrt N$, including projection multiplicity, for fixed sufficiently large $K$. This follows from NPA27-product (3) with the fixed cutoff $q_0$, applying the product estimate to the larger and smaller labels. The latter is at most $C q_0\max(1,2C_1 N/\text{larger})$. This bound is incompatible with both exceeding $K\sqrt N$. Thus on the open part where that large label exists it is a single holomorphic function $A(b)$, on the actual determination, by local properness and simple projection. At internal edges of that part the modulus tends to $K\sqrt N$ by compactness on finite punctured coordinate bands and escape. No global inverse in the other projection is used.

Consider the open portion $W$ of the marked surface with this price and base restriction,
$|Y|<M$, $q-T/3<P(X)<q+3T$, and at least one of the conditions
\[
 \begin{array}{ll}
 |Y|>1/2,& |G_\sigma(Y,X)|<e^{q-T/2}\quad\text{on its actual mark},\\
 |Y|<2,& \max_{\rm marks}|G_\sigma(1,X)|<e^{q-T/2}.
 \end{array}                                                          \tag{2}
\]
Except for the stated deletions the whole interval $I$ lies in $W$. Indeed for $|Y|\ge1$ the actual value equals the negative prescribed weighted plane and is at most $C\sqrt{M/N}e^{q-T}$ in modulus. For smaller $Y$ use the credited low short records. At the terminal point an actual short maximum of size $e^q$ and the anchor at $Y$ give $P\ge q-C\log\log N$, by integrating $H$ as in NHA37-clocks with path radii bounded by $M$. At the fixed entry circle $P=O(\sqrt M+\log N)$. This proves existence of the indicated interval and its net gain at least $T/5$.

## 2. A weighted price for each state

Put
\[
              \eta=\frac{\min(T,\sqrt N)}{N(\log N)^6}.
\]
For center $a$ use a weight $\exp(-4\eta\mathscr D(a,t))$ on the cone. Take the smoothed intrinsic distance of N135 when $|a|\ge 5/\eta$, take $|t|$ when $|a|\le 3/\eta$, and interpolate by a smooth cutoff of $\eta|a|$ between them. In the overlap the two distances differ by $O(1/\eta)$ by the paths through the inner circle. All first center derivatives are bounded. The weight when $|a|\le 5/\eta$ is comparable with that for the primitive in N135 from any anchor of modulus $\le5/\eta$, since their distances differ by $O(1/\eta)$. The primitive bound of N135 (3) remains valid in this range by the same path proof: use any anchor of modulus $6/\eta$ in the inner comparison, then integrate back to the given anchor inside $|t|<7/\eta$ using the area-mean bound $C |t|^{-1/2}\|H\|_4$ on radii above $1/2$. The weight there is bounded above and below uniformly, and the weighted norm of a constant is $O(\eta^{-1/2})$. The smoothing at $6/\eta$ fits even with the fixed inner radius. At large centers the smoothing and the N135 estimates have uniform margins because $|a|<M$ and the outer radius is $10M$.

Let
\[
 F_a(b)=\tfrac14\log\left(N^2\int |H(t,b)|^4
                                    e^{-4\eta\mathscr D(a,t)}\,dA(t)\right).
\]
The price $P$ on $W$ has no positive-part clipping. On that set,
\[
 |F_a-P|\le C\eta M,\quad |\nabla_a F_a|\le C\eta,\quad
 |\nabla_b F_a|_{\text{fixed center}}\le C/\eta                       \tag{3}
\]
for $a=0$ on the low state $|Y|\le K\sqrt N$, and for $a=A$ on the high state. For the last bound use the actual mixed equation $\partial_b H=VG$ and integrate from the appropriate small anchor in (2). On either state
\[
 N^{1/2}\|VG\|_{4,w}\le C\eta^{-1}
             (e^{F_a}+\sqrt{\eta N}\,e^{q-T/2}).
\]
Here $F_a\ge q-T/3-C\eta M$ and $\eta M\le C T/(\log N)^5$. Thus the second term in the parentheses is absorbed, proving the derivative bound. Without any weight the same primitive argument gives the cruder $|\nabla P|\le C M$ at every projected point of $W$. The two prices coincide exactly for $|A|\le 3/\eta$.

## 3. Good circles without graph clearance

Start at any actual state in $W$ with base $b$. Suppose ordinary projected motion from this state reaches distance $r$ in the $X$ coordinate before leaving $W$ with probability at least $1-p_0$, where $p_0>0$ is a sufficiently small absolute constant. At every radius $s\le r$ the same is true. For the motion killed on leaving $W$ or reaching distance $s$, let $G$ be its occupation Green density in $X$ and $G_h$ the part in the high state. Normalize Green functions so the centered disk density is $\log(s/|z-b|)$, suppressing the common factor of $\pi$. Then
\[
  0\le G_h\le G\le \log(s/|z-b|),\qquad
  G(z)=\log(s/|z-b|)-\int G_{B(b,s)}(z,v)\,d\gamma(v),\quad
           \gamma(B(b,s))\le p_0 .                                    \tag{4}
\]
Indeed $\gamma$ is the law of an interior death projectively. Stop first on compact exhaustions if necessary. A nonconstant projection is ordinary Brownian in its own clock. Bounded coordinates allow continuation to a stop except for polar points. In particular the Green formula follows by completing the planar motion to the outer circle. It also follows from Itô's formula with test functions in the base disk.

Away from $b$, $G$ is subharmonic, and $G_h$ is subharmonic **locally on the open part with $A$**. For the latter assertion use the test function on the high graph lifted from a compactly supported nonnegative test in that part and zero on all other states. It is smooth on the normalization there because the unique high sheet is a simple open and locally closed graph. The killed end gives a nonnegative boundary evaluation in Dynkin's identity, so $\Delta G_h\ge0$ away from the starting projection. This requires no subharmonicity across the threshold of the high sheet. Also
\[
                  \int G_h |\nabla A|^2\,dA_{\rm plane}\le C M^2      \tag{5}
\]
by the bounded $Y$ clock and the change of bracket on that sheet.

On any closed subannulus of $0<|z-b|<s$ with radii fixed multiples of $s$, the local Dirichlet integral of $G$ is bounded by a constant. For $G_h$ we have on such annuli
\[
                 \int \psi^2 |\nabla G_h|^2\le C M^2,                 \tag{6}
\]
where $\psi$ is a Lipschitz cutoff in $|A|$ equal to $|A|$ on $3/\eta\le |A|\le M$ and vanishing for $|A|\le 2/\eta$ or $|A|\ge2M$, with uniformly bounded slope. The thresholds exceed $K\sqrt N$ for large $N$. To justify (6) near edges of the price domain, one can work in the open projected domain of $\lambda<2C_1 N$, $0<|b|<r_*$. At its exit the entire motion is killed. Equivalently first kill in relatively compact subdomains of this base, also keeping compact cutoffs of the marked open set $W$. The killed high Green density on the graph is zero extended through these Dirichlet boundaries as a nonnegative subharmonic function away from the start, by the same test with a possible nonnegative end term on the boundary. At each finite exhaustion the portions on which the cutoff is active have compact closure in the original high graph apart from the artificial base boundary, across which that extension is available. Test the subharmonic inequality by the nonnegative product of $G_h$, $\psi^2$ and a squared annular cutoff. The resulting Caccioppoli estimate bounds the left by
$C\int G_h^2(\psi^2/s^2+|\nabla\psi|^2)$ on a slightly larger annulus. This is $O(M^2)$ by (4), (5). These inequalities for bounded subharmonic functions follow also by convolution and weak lower semicontinuity. In particular the products with $\psi$ have bounded local Sobolev norms after extension by zero. Monotone exhaustion gives the corresponding estimates and weak product derivatives for the actual occupation densities. The same proof without a high cutoff works for $G$.

On portions where $G\ge c_0>0$ form the comparison function
\[
                 F=F_0+\frac{G_h}{G}(F_A-F_0).
\]
It is immaterial whether a low and high label agree as germs. The price $F_0$ is common to all low states, while the high state is unique. Outside the active graph the correction is zero. For weak differentiation on annuli use the denominator $\max(G,c_0)$ and a cutoff of the correction beyond $M$, where $G_h=0$ a.e. The differences vanish below $3/\eta$ and are bounded by $C\eta|A|$ on the active part. Formulae (3)–(6) yield
\[
 \int_{\{G\ge c_0\}}\!|\nabla F|^2\,dA_{\rm plane}
                   \le C(s^2/\eta^2+\eta^2 M^2)                     \tag{7}
\]
on the chosen annulus. More explicitly the fixed-center derivative combines with nonnegative weights $G_h/G$ and $(G-G_h)/G$. A bound for each state is needed only where its occupation density is positive. The moving derivative costs $C\eta G_h|\nabla A|$, and the quotient terms cost $C\eta(\psi|\nabla G_h|+M|\nabla G|)$, with constants depending on $c_0$. All state inequalities hold on the supporting regions a.e. by disintegration. For the unweighted price $P$ one has $|\nabla P|\le CM$ there.

Here is an alternative precise trace convention for (7). In the region $G\ge c_0$, $P$ is bounded below by $q-T/3$, and $F_0,F_A$ by $q-T/3-C\eta M$. In defining the ambient Sobolev functions one may clip the logarithmic norms from below at $q-T/3-2C\eta M-1$, and use the same smooth upper radius cutoff for $F_A-F_0$. Work away from the one puncture. All unclipped coefficients on a compact region of definition are then locally smooth, and the derivative bounds used in (7) concern only $G\ge c_0$. For zero extension of the high correction the compact exhaustion above bounds its derivatives also near the price boundary: the terms with $G_h$ use (3) where positive, the low-price derivative multiplied by $G_h$ is locally bounded by smoothness on the fixed compact set for this fixed $N$. The estimate for the combined function is taken only after cancellation with $F_0$ as in (7). Thus ordinary almost-everywhere circular Sobolev traces suffice. The point $0$ of the base is omitted from all selected circles.

We now find a circle centered at $b$ of radius between $.42r$ and $.44r$ on which the variation from $P(b)$ is at most
\[
 \begin{cases}
 C M r,& r<N^{-10},\\
 C(r/\eta+\eta M\log N+ M N^{-10}),&r\ge N^{-10}.
 \end{cases}                                                       \tag{8}
\]
To do so use the annulus $.09s<|z-b|<.85s$ in (7). At scale $s=r$ use centered circles of the indicated radii, and at $s=r2^{-l}$, $l\ge0$, use circles centered at $b+.48s$ with radii in $[.19s,.21s]$. In either family a positive fraction of radii have $G\ge c_0$ along the circle. In fact the disk kernel is bounded by $\log(2s/|z-v|)$, and for a variable radius $u$ about a fixed center $c$ the supremum of this latter bound over the circle costs at most $\log(2s/|u-|c-v||)$. Its mean in the indicated interval is bounded by an absolute constant. By (4), choosing $p_0$ sufficiently small proves the assertion. Select traces with the lower bound holding a.e. and by polar integration in (7) with total variation of $F$ bounded by $C(s/\eta+\eta M)$. The variation of $P$ on the same circles is at most $CMs$. The circle Sobolev representatives are continuous. Adjacent circles intersect transversely, including the initial centered and first offset circles. The estimates for $F$ refer to the motion killed at radius $s$, so the comparison function can change with the scale. This causes no ambiguity: on each selected circle $|F-P|\le C\eta M$ a.e. and then everywhere by continuity. Thus the oscillation of the actual continuous $P$ there is at most $C(s/\eta+\eta M)$.

Add these variations down to scale $N^{-10}$ and use the unweighted bound thereafter. There are $O(\log N)$ larger scales since the base is bounded. Continuity at the starting point gives (8), including its first case by using the unweighted bound throughout. This proof needs no lower bound on Euclidean distance to a hole.

## 4. Counting path segments, including the last unplanned stop

Work with the $X$ Brownian clock from the initial meridian, stopped at the global gates, and extended as an ordinary Brownian path when needed. For each dyadic $r\le1$ partition this motion by successive displacements $\epsilon r$ with a fixed $\epsilon=10^{-3}$. With probability $1-O(N^{-9})$ the total number of such grid steps before the global stop is at most $N^{14}r^{-4}$ simultaneously. Indeed by the strip the total expected clock is $O(N^2)$, and the isometry on the grid intervals bounds the expected completed count by $CN^2/(\epsilon r)^2$. Sum the Markov bounds.

The following two path properties hold simultaneously at all dyadic $r$ with additional exceptional probability $O(N^{-8})$, for $L_r=C(\log N+\log(1/r)+1)$ and sufficiently large constants.

* Any subpath confined to distance $4r$ of its start has at most $L_r$ disjoint displacements $\ge .4r$. In fact after the first grid point, staying in a disk of radius $6r$ about that grid point for $m$ grid steps costs $C e^{-c m}$. The successive projected displacements are independent uniform directions of fixed length. A fixed sufficiently large number all lying in one specified cone gives a uniform positive probability of leaving that disk. Union bound over the possible starting indices and scales proves this property.
* Any interval of motion in $W$ has at most $C L_r$ disjoint displacements $\ge .4r$ starting at states from which the probability to leave $W$ before moving $2r$ is at least $p_0$. To see this, scan the grid for visits of the continuous path to the open set of states in $W$ for which the probability to leave $W$ before moving $3r$ is strictly greater than $p_0/2$, or use the compact-set argument below. At such a visit with that probability bound, conditionally there is probability at least $p_0/4$ to leave $W$ within a fixed number $m_0$ of further grid steps. This follows since on the event of killing within distance $3r$ the motion that has not yet died is confined there, and the preceding displacement estimate with no union bound makes confinement for $m_0$ steps cost less than $p_0/4$. The possible unfinished current step is harmless. Thus visits separated by $m_0+2$ grid intervals, all within one stretch in $W$, have an exponential count tail by strong Markov. Each selected displacement uses at least one grid interval and starts in a different grid interval. Passing to a separated subcollection loses only a fixed factor. Union bound over grid starting indices and scales proves the property.

Here are stopping details not requiring any continuity of exit probabilities at irregular boundary points. Use the Borel set of states where the probability to be killed before moving $2r$ is at least $p_0$, with exit tested by keeping the supremum of displacement up to killing at most $2r$. This probability is measurable by the stopped path kernel. One may use the optional section theorem for the progressively observed states, or the following regularity argument. On a relatively compact neighborhood of each state use a fixed planar disk centered at a nearby rational point, of radius between $2.2r$ and $2.8r$, containing its $2r$ disk and contained in its $3r$ disk. The probability to leave $W$ before leaving that **fixed** disk is harmonic on the interior state region projecting into the disk by the Markov property in local charts. Thus open subsets with probability greater than $p_0/2$ cover the required states there. Their countable union is open, every point in it has the needed $3r$ bound, and an increasing compact exhaustion allows scanning by ordinary hitting times. The exponential estimate is uniform for these compact sets, and every finite list of selected visits to the open set lies in one compact member. To avoid a nonadapted beginning of the stretch in $W$, take the first grid boundary after its beginning as a possible starting index, losing at most one displacement. From each such index stop scanning on leaving $W$, and take the union over the allowed indices. One may carry out the conditional estimates on the local motion continued to exit from $W$ before imposing any earlier stop in the original experiment. An earlier stop can only shorten the count required. Only paths in a single stretch of $W$ are being counted.

Starting at the earlier endpoint of $I$, at each current state consider all dyadic $r\le1$ for which the probability of reaching radius $r$ before leaving $W$ is at least $1-p_0$. Small enough scales qualify by local continuity and nonconstant projection. For each such scale (8) provides an eligible centered circle. Take the largest eligible dyadic scale whose chosen circle is reached along the **remaining realized path** of $I$, and advance to its first reach. This is a deterministic decomposition of a path on which both properties above hold, not a sequence of stopping times. If the next larger scale is ineligible, the second property bounds the count at scale $r$ since being unable to survive to radius $2r$ means exiting within that displacement. If it is eligible, the remainder of the path stays within $r$ of the current point, since otherwise its circle would have been reached. From the first such step the first property bounds the remaining count at that scale. The largest allowed scale is immaterial because the base is contained in a disk of radius $r_*<1/10$. In sum the count at $r$ is $O(\log N+\log(1/r)+1)$. If infinitely many steps are used their endpoints converge in time and scale tends to zero. At a limit strictly before the end of the interval, local compactness in $W$ would give a uniform positive survival radius near the limiting state, and a nonconstant future projected subpath would reach a fixed smaller circle, a contradiction. The Brownian projection is a.s. nonconstant on every nontrivial subinterval. Thus the decomposition reaches the desired endpoint in the limit.

There are $O((\log N)^2)$ steps at $r\ge N^{-10}$. Below this cutoff the sum of the unweighted errors of (8) is $O(M N^{-10}\log N)$. Writing $r_{\max}$ for the maximal step scale, the net increase of $P$ is consequently at most
\[
 C(\log N)^2 r_{\max}/\eta+
 C(\log N)^3\eta M + o(1).
\]
The second term is $O(T/(\log N)^2)$ by the choices of parameters. Since the net increase is at least $T/5$, some displacement is at least $.42 r_{\max}\ge c T\eta/(\log N)^2$. This gives (1) with room in the logarithms.

All use of the two-state description concerns a **single moving real germ** lifted on the true complex curve. The second state in the auxiliary planar calculation is the projection of actual occupied high sheets, not a supplementary incident field. The two-mark small-anchor test in (2) for $|Y|<1$ comes from the previous short record at $X$, not from evaluating a formal continuation across the inner endpoint.
