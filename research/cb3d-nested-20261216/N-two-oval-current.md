# N241. A signed current from both real walls and the unscaled imaginary height

This is a conditional obstruction in the genuine one-axial-puncture setting, with **two complete signed meridians** of the hypothetical match on the symmetric reduced normalization as in N207. Denote these meridians by $\Gamma_1,\Gamma_2$ in order of strict inclusion. Both are smooth Jordan curves surrounding the puncture 0 and symmetric about the real line in $x=z+i\rho$. Conjugate coordinates $(x,\bar x)$ on them have their genuine marks. The imaginary coordinate here is the signed radius. The plane is longitudinal.

Use the actual short tests $J_\pm$, $J=\max J_\pm$ on $1\le|t|\le2$ and the complete joint labels. Write $K_n,\ell_n,d_n,\Phi_n$ for the filled compactum, outer radius, capacity and exterior disk parameter as in NDT28-area, and $Z_n=\Phi_n^{-1}$. Use the simultaneous levels of NHF29-envelope and N217. No inward continuation of a general matched pair to this alternative is assumed.

## 1. A current with zero terminal marginals

There is a fixed finite signed starting measure $\sigma$ on the two physical meridians such that
\[
 \int h(x)\,d\sigma(x)=\int h(\bar x)\,d\sigma(x)=0,\qquad
 \int\Im(x-\bar x)\,d\sigma(x)=\mathcal M>0.                       \tag{1}
\]
Here $h$ is arbitrary harmonic on and outside $\Gamma_1$, including infinity. Let $H$ be the exterior harmonic extension, regular at infinity, of $\Im x$ on $\Gamma_1$. The odd function $P(x)=\Im x-H(x)$ is not identically zero on $\Gamma_2$, by uniqueness on the annulus and analytic continuation to infinity. Take $P\,ds$ on $\Gamma_2$ and subtract its harmonic sweep onto $\Gamma_1$ for that exterior problem. The measure is odd by reflection and has total mass zero. Then $\mathcal M=2\int_{\Gamma_2}P^2\,ds$. Both parts have bounded densities on their curves by smoothness and positive clearance. Singular points of the joint normalization or individual critical points on starting arcs can be omitted by discreteness.

From each start $(x,\bar x)$ continue the marked pair $(X,Y)$ by conformal Brownian motion on the normalization until either coordinate hits $K_n$. Insert a temporary stop at either modulus $n^{1.04}$ as detailed below. Parameters of the stopped points in the disk are completed independently to angles $\zeta,\xi$ by the respective Poisson laws, preserving a contacting angle. The completion is only for testing harmonic functions. Call the resulting signed law $J_n^{\rm s}$ after weighting starts by $\sigma$, and let $J_n^+$ denote the dominating positive law using $|\sigma|$. These laws can include extra coordinates and the stop type. By (1), both marginals of $J_n^{\rm s}$ on the angle circle vanish exactly, and hence
\[
              \int (b(\zeta)-b(\xi))\,dJ_n^{\rm s}=0                         \tag{2}
\]
for every bounded measurable $b$. Indeed apply the disk harmonic extension to each projection, with ordinary completion to the circle. The positive marginals have bounded densities by the Poisson bound at fixed compact starts, uniformly as $\ell_n\to0$. In particular the hitting measure of the contacting coordinate on any event is dominated by a constant times angular measure, counting either choice at a tie. Call the first-contact events with the other modulus $\le1$ and $>1$ respectively $L$ and $H_*$, and write $\Lambda_n$ for the projection of $J_n^+|_L$ to the two completed angles. The modulus stop is in neither event.

## 2. A high label can be read in absolute first moment

At a boundary angle $\theta$, use the actual contact $b=\Phi_n(e^{i\theta})$ whenever ordinary, and the actual joint fiber used in the motion. Set $a_n(e^{i\theta})=\Im A$, where $A$ is a largest-modulus label above 1 over $b$. Use zero on empty fibers above 1. Clip the imaginary part to $[-C_* n,C_* n]$ with $C_*$ a sufficiently large fixed constant, and take zero in case of distinct tied maxima and at null exceptional angles. This gives a measurable odd function under conjugation. Indeed the labels on compact nonzero ranges admit countably many local descriptions and both signs and conjugate marks are included.

On $H_*$ with $X$ contacting, one has
\[
 \int_{H_*,\, X\ {\rm contacts}} |\Im Y-a_n(\zeta)|\,dJ_n^+=o(1),
 \quad
 \int_{H_*,\, X\ {\rm contacts}}
         \big|{\bf E}(a_n(\xi)\mid X,Y,\text{history})\big|\,dJ_n^+=o(1).       \tag{3}
\]
These also hold with the roles exchanged. The second estimate holds for every odd function bounded by $C_* n$. It is essential that the first estimate is on the unscaled imaginary height. Power-small probability alone is insufficient.

First, the truncated clock construction of N185 works on the two marked projections. The probability of the modulus stop is $O(n^{-6})$. In fact the history estimate of NOC35-records §1, with square-mean slack $n^{10}(1+j)^2$ at dyadic test index $j$ in place of the original polynomial slack, gives log cost
\[
 n+C\sqrt{|t|}+O(\sqrt n+\log(n|t|))
\]
on the small parameter portion up to first contact, for the scattered profiles on both signs and marks at $|t|\ge1/2$, with failure $O(n^{-8})$. The $O(1+\log(1/\ell_n))$ occupation estimate used there holds for each compact start outside the smaller disk: the planar Green density there follows from the disk Green function with pole $Z_n(x)$, using $|Z_n(x)|=O(\ell_n)$ and keeping the physical small disk a fixed distance from the starting annulus. Equivalently one may first hit a smaller fixed circle, with bounded density relative to the rotational law. The two projections can be separately completed when needed for this marginal estimate. At every sufficiently large height of either projection, the other is small by R2243. The exact two plane terms now bound both imaginary coordinates by $C n$ before the modulus stop. A Brownian coordinate from the fixed compact set reaches modulus $n^{1.04}$ inside this strip with exponentially small probability by the strip exit bound. This proves the assertion and justifies optional sampling of the coordinate difference at this cutoff, with negligible first moment there.

We need two full-fiber refinements. With an angular exception of size $O(n^{-8})$, all the labels $a$ over the contacting coordinate satisfy
\[
 \frac{n}{|a|}\le C(1+R_n)\quad (|a|\ge1),\qquad
 |a_1a_2|\le C n\quad (|a_1|,|a_2|>1\ \text{distinct}),           \tag{4}
\]
where $\int R_n^{8/5}\,d\theta=o(1)$. For the second bound of (4) use NPA27-product (3) with $q<1$ fixed so small that $Cq<1/2$, and $T_q=O(n)$ at contact. If the larger modulus is below the fixed threshold the product is bounded anyway. The price estimate follows from NMA26-price (4) for both radial marks, using a fixed radius $<q/4$ in its proof and Cauchy estimates as in NPA27-product. Delete angular points with $A(\theta)>n^{20}$ in the notation of NMA26-price, costing $O(n^{-20})$. Beyond the plateau the $|t|^{3/4}$ term in the price absorbs $C_q\sqrt{|t|}$.

For the first bound use $R_n=R$ of NHF29-envelope (2). When $2\le S\le c n/(1+R_n)$, no label in $1\le|a|\le S$ is possible, for small fixed $c>0$. Indeed apply the propagation in NDT28-area §3 to an outer test radius $4S+8$. The homogeneous term and the part with short-test deficit $\ge c' n^{3/4}$ contribute $o(e^n)$ even after integration in the test variable by a length $O(S)$, using the preceding polynomial length cutoff. Each remaining dyadic deficit $j$ costs, after division by $e^n$, at most
\[
 C(SR_n/n)j^{5/4}\exp(-j/2+C\sqrt{S R_n/n}\,j^{5/8})
\]
with a fixed change for $j=1$. This is the two-order integration estimate on a physical terminal segment of length at most $R_n j^{5/4}/n$ from NHF29-envelope. Summation gives a bound less than $1/4$ for $c$ small. The prescribed weighted planes themselves cost $o(e^n)$ on this band. Thus the sign attaining modulus $e^n$ at some test point cannot vanish on either determination there. When the allowed upper radius is less than 2 the stated inequality follows directly by enlargement of its constant. This proves (4).

When two labels exceed 1 their smaller modulus $m$ satisfies $m\le C\sqrt n$, hence $1+R_n\ge c\sqrt n$. Even the larger modulus is at most $C n/m\le C'(1+R_n)$ there. Its contribution, without a multiplicity factor because the stopped pair uses just one label, is $o(1)$ in mean. On a single high the reading is exact outside the clipping exception already handled by the pathwise bound. All removed sets cost $o(1)$ even with the modulus cutoff. Finally a bounded odd function of size $C_*n$ has Poisson mean $O(n d_n/|Y|)$ from $Z_n(Y)$ for $|Y|>1$, by oddness and the conformal expansion at infinity. This is $o(1)$ in mean by (4). This proves (3).

## 3. Mandatory low transport

For **every** odd real $b_n$ bounded by $C_*n$ agreeing with $a_n$ wherever there is a high, there is the identity
\[
 \int_L [b_n(\zeta)-b_n(\xi)]\,dJ_n^{\rm s}=\mathcal M+o(1).         \tag{5}
\]
Indeed the stopped signed integral of $\Im(X-Y)$ is $\mathcal M$. The modulus stop has negligible contribution. The low part costs $o(1)$ because the contacting coordinate tends uniformly to zero and for each fixed $0<r<1$ the count of labels between $r$ and 1 has angular expectation $o(1)$ by N187. On the high part, if $X$ contacts, the signed imaginary difference is $-\Im Y+o(1)$ and if $Y$ contacts it is $\Im X+o(1)$. Thus the high part of (2) equals $-\mathcal M+o(1)$ by (3). All errors are uniform over the stated choices of $b_n$.

Consequently,
\[
     \inf_{b_n}\int |b_n(\zeta)-b_n(\xi)|\,d\Lambda_n
                          \ge\mathcal M-o(1).                       \tag{6}
\]
The lower bound holds even without oddness by replacing $b_n$ by its odd part. The absolute-start laws are invariant under simultaneous conjugation by the real symmetries and the meridian starts. Taking $b_n=a_n$ in (5) forces mass at least $c/n$ of low pairs with at least one completed angle having a high. Situations where just one endpoint carries a high cannot be deleted.

## 4. Paths between high angles

In fact (5) carries a nonzero first moment between two high angles through chains of at most $C n$ coupled low steps. Here the number counts **terminal angular pairs in the support of a measure**, not genuine simultaneous marks on a single analytic curve. The distinction matters.

Let $\nu=J_n^{\rm s}|_L$ on pairs and put $\partial\nu=\nu_1-\nu_2$ for its marginal difference. If $E_n$ denotes the high angles, then
\[
   \|\partial\nu|_{E_n^c}\|_{\rm TV}=o(1/n),\qquad
   \|\partial\nu\|_{\rm TV}=O((1+\log(1/\ell_n))/\log n)=o(1).
                                                                    \tag{7}
\]
Indeed the divergence cancels that on the high part and the modulus stop. The contribution of the noncontacting high coordinate after angular completion is within $o(1/n)$ in total variation of its signed mass times uniform law, by the same bound as (3) with a bounded test. This signed mass is zero separately for each orientation of the contact by the oddness of the start and conjugation symmetry. The contacting coordinate is itself in $E_n$. For the second estimate of (7), by (4) a high below $\sqrt n$ occurs with probability $O(n^{-4/5})$. Either coordinate of the fixed compact start reaches $\sqrt n$ before $K_n$ with probability $O((1+\log(1/\ell_n))/\log n)$ by the Green martingale, as in N183.

Make the flow positive by reversing the negative part of $\nu$. This does not change $\partial\nu$, and its mass is at most $|\sigma|(\Gamma_1\cup\Gamma_2)$. Write the resulting edge law as $D(dx,dy)=D_1(dx)P(x,dy)$ by disintegration, $\alpha=(\partial\nu)_+$ and $\beta=(\partial\nu)_-$. Start mass $\alpha$ at vertices, add the incoming mass on successive steps and at each visit exit at that vertex with fraction $d\beta/d(\beta+D_1)$, otherwise traverse a $P$ edge. The total expected occupation measure is at most $\beta+D_1$ because that measure solves the renewal equation with source $\alpha$, by $D_1+\beta=D_2+\alpha$. Iterate the equation from zero to see domination. The total expected number of edges is at most the mass of $D$, so paths terminate almost surely. The final measure is dominated by $\beta$ and has the same mass, hence equals $\beta$.

The integral of $a_n(\text{start})-a_n(\text{end})$ over these paths is $\mathcal M+o(1)$. Discard any path with a nonhigh endpoint, at cost $o(1)$ by (7). No path need pass through another high in its interior for the following weaker, useful conclusion: split the remaining paths at all high vertices into subpaths, retaining the bound on total edge use and the telescoping first moment. Alternatively, to keep the mass bound in (7), leave the paths unsplit. On the unsplit paths remove all lengths exceeding $C n$. Their mass is at most $|\sigma|(\Gamma_1\cup\Gamma_2)/(C n)$, so choosing $C$ sufficiently large preserves a signed first moment of at least $\mathcal M/2$. By (7) we can also delete all such unsplit paths whose endpoint difference is less than $c\log n/(1+\log(1/\ell_n))$ with a sufficiently small fixed $c>0$, at cost at most $\mathcal M/4$. The remaining positive-difference paths have mass at least $c'/n$.

There is no replacement of the high coordinates by strip weak limits here. The endpoint difference is in the actual imaginary heights, up to the single-label conventions above. This argument does not require a choice of global signs for an unweighted radial square root. Both the product restriction and the strong bounds on the physical heights use the original pure plane, with its two complex continuations. They have not been proved under a nonzero mixed correction.

## Open step

A family of bounded-by-$C_*n$ extensions of the observed high values with $o(1)$ total low variation in (6) would contradict the two real walls. Assigning the sign of the dominating short test times $2n/k$ only gives a macroscopic approximation. On singular or close contacts even sign agreement can require a separate estimate. Likewise all angular paths above are constructed by composition of conditional laws at a completed angle. An adjacent low incidence on the resulting path can belong to a different vertex before completion. There is no conclusion of simultaneous physical chains or analytic continuation across a word of order $n$.
