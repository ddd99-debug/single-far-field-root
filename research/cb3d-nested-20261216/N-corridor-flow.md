# N275. A positive lower bound for relative capacity of the full lifted corridor

In the conditional toroidal pair setting of N274, take the deep corridor with both the ordinary path to an $x$ circle about zero and the **full** high end $|q|\to\infty$. The result here is:

> There is a finite measure of positive mass on paths in this corridor which start in a fixed compact subset of the normalization, leave every compact subset, tend uniformly on individual tails to $b=0$, and whose expected arclength measure has square-integrable density in the conformal metric specified below. In particular no continuous locally Lipschitz function tending to infinity at this end can have finite Dirichlet integral on the corridor. The assertion is relative to the corridor, with no zero condition on its lateral sides.

Equivalently, if a family of nonnegative metric densities has integral at least one on each such path, the squared area integrals have a positive lower bound. The proof below is a flow construction. The paths are allowed to touch and ramified projection to the coordinate plane is allowed. We do not pull back a putative full two-dimensional array of inverse branches. The non-return used in the angular averaging is N274, which depends on both signs of the unit physical incident wave, not just on analytic continuation.

## 1. The corridor and its estimates

Fix an exterior section $|q|=R$ sufficiently far out that $|q|\ge R$ in $\mathcal C$ forces $|b|<\rho/8$ by N152, where $\rho$ is as in N274. On this half-cylinder put
\[
             t=\log(|q|/R),\quad \theta=\arg q,\qquad
             ds^2=dt^2+d\theta^2.
\]
Use equivalent smooth planar metrics on the fixed finite tube leading from this circle to the ordinary $x$ circle band, and on the latter band itself. Take the tube in $|q|\ge R_*$ and $K$ of N274 with compact margins. We stop paths in the ordinary part at $|b|=\rho/2$. All definitions can use slightly wider strips in the region where the metric choice changes. Metrics are pulled back by $q$, and the countable ramification set may be omitted.

On the deep corridor use the logarithm of $x$ from N274, choosing one determination per connected component. On the whole high cylinder the difference from the branch at infinity divided by $2\pi i$ is an integer $j$ constant on every lifted path there. One ordinary trip along a fixed tube, around $x=0$ exactly $d$ times, and back on the same projected tube changes $j$ by $d$. The log choice is local to the deep corridor throughout.

Use the compactly enlarged derivative price $T$ of N274, floored further at a fixed number $\ge R$, and set
\[
                           L=\log(T/R)\ge0.
\]
On the high part $|dL|\le C_1 |db|$ wherever $L\ge t$. Indeed the true root is then within the integration plateau for the active tests in NTW40-barrier §2. On fixed ordinary charts of the trip the same inequality holds everywhere by increasing the floor once. Along such trips reset the price by the actual normalized angular profile on a fixed chart system after each complete turn. Each reset adds at most a fixed constant to $L$, by adding a bounded short multiple in the derivative tests. A finite collection of chart changes in the tube has the same property; on the high cylinder no reset is necessary. The actual normalized complementary column there is single-valued along the marked motion on the normalization since $x$ has its fixed exterior branch for testing. We take the control constant of N274 greater than $\exp(2)$.

We use two area estimates. For $H\ge 2$,
\[
 \begin{split}
   &\int_{\{L\le 5H\}} |db|^2 \le C H,\\
   &\int_{\{t\ {\rm sufficiently\ large},\ L\le t+1\}} |db|^2 \le C .
 \end{split}                                                        \tag{1}
\]
Here and below a squared holomorphic differential denotes pullback of planar area. The second estimate is N272. For the first, the capped count of NTW40-capacity (1) applies on fixed compact charts including all simultaneous short zeros. In the exterior cylinder $t\le 5H$, the same proof allows arbitrarily large starting heights below $R e^{5H}$. In detail the initial derivative comparison at the fixed exterior anchor gives $\log(1+|\chi_j|)\le C R e^{5H}$ regardless of the location of these roots. Take $S=C' R e^{5H}$ in NTW40-price §§1–3, increasing the constant for the floor. All heights start below $S$. The same harmonic functions $g(q)$ start with a uniform positive lower bound in the exterior. The price stopping, strip and angular estimates there require only the bound on the initial heights, the uniform coefficient comparison just given and that the active range remain outside the small holes. Thus the expected terminal sum, equivalently the sum at the start on each finite sublist, is at most $C(1+\log S+\log(1+n))$ for a list of length $n$ by the proof of NTW40-price §3. This bounds $n\le C(1+H)$. The remaining $t>5H$ have $L<t$ and contribute at most one at each fiber for large $H$. The area formula proves (1). All fixed choices for the tube can be made in the basic domain of the comparison or handled separately by the fixed compact charts reducing to NTW40-capacity. Only regular fibers are needed here.

## 2. Following bands, and initial points

On a bounded family of projected transverse paths in a fixed compact $q$ range, with bounded length and finitely many smooth rectangular flow coordinates with bounded distortion, paths from almost every transversal point have lifts from every inverse point up to stipulated earlier stops. Use this in the corridor, stopping at the ordinary cutoff. Countable critical values cost null sets of transverse parameters. Rectangles transport transverse length disjointly up to bounded factors by uniqueness of reversal on unramified disks. On bounded $t$ ranges, (1) by dyadic summation gives finite area integral of
\[
                  |db|^2/(1+L)^2.
\]
Thus almost every path on such a rectangle has finite length in $|db|/(1+L)$ up to any failure, by Fubini. So $L$ stays bounded, by clipping above the largest $t$ and integrating the logarithmic derivative of $1+L$. Finite chart changes do not affect this. On bounded-price parts of these rectangles, the capped fiber count gives finite area integral also for
\[
              |db|^2/(|b|^2\log^2(1/|b|))
\]
near zero. Finite length in this metric prohibits approach to zero even along a subsequence. Compactness and local inversion give continuation. Exhaust by countably many bounded ranges and caps. This works also along almost all angular circles with level as transverse coordinate, for all finite numbers of turns: one can take rectangles shorter than a full period starting at countably many sections and cover initial points in regular disks. It works for every inverse from the chosen transversal outside a null set by countability of the inverse charts.

Use this trip from $t=0$. Align the angle to a fixed small interval $I$ by splitting the section into finitely many equal intervals and translating the angle on each to $I$. To avoid concentrating length on one level, use a uniformly random auxiliary level $0<t<1$ for this rotation, ascending and descending radially the bounded distance. Join $I$ at the main section by a fixed smooth strip to a radial interval on the ordinary $x$ circle band. Take a thin rectangle about a simple compact arc with transverse end sections, shrinking $I$ if needed; the end parametrizations have bounded distortion. Follow $d$ complete turns on the $x$ band, then return on the reverse strip to $I$. For each fixed integer $d$ the full trip has bounded arclength distortion and bounded multiplicity independent of $d$, by reversal, including with killing. The alignment has zero net $x$ winding relative to the exterior branch. Repeated passages through a strip may be counted separately.

We can start on the $t=0$ section with total mass one, transverse density $\le C/K$ per point and total mass $\le C/K$ for each integer $j$, on a compact subset depending on the large integer $K$. Use almost all radii in the $x$ band of the strip. An infinite orbit of NTW40-returns exists there with a tail on which $b\to0$ and all turns are in the deep corridor. They give different $j$ when transported on the fixed reverse tube to the exterior branch. For almost all parameters the finite transport is available as just proved. Only finitely many of these starting points can hit the ordinary cutoff: over a fixed projected compact path avoiding critical values a compact stopping set meets only finitely many lifted paths. Indeed take inverse disks with a uniform positive radius at these stopping points by compactness, then subdivide the time interval by uniform continuity so a stop in each subinterval gives a lift at its left endpoint inside a fixed compact enlargement. Use finite fibers there and uniqueness backwards. Hence infinitely many distinct $j$ occur at almost every angle of $I$. Select $K$ different ones there by enumerating countably many local inverses and taking the first new integers. Distribute mass by normalized length and equal weights, then restrict to a compact subset of mass at least half and renormalize. The initial price is now bounded, with no specified uniform bound in $K$.

## 3. An angular spreading step

Use a subprobability law at the section with transverse density at most $D$ per point and mass at most $C/K$ for each integer $j$. All probabilities below are unnormalized. Let $H$ be large with starting $L\le H/4$. The letter $C$ in inequalities denotes fixed constants, not the specific control constant. Random choices inside this step are independent of the incoming point. We may discard mass at each indicated failure.

Ascend at fixed $\theta$ to a level $s$ chosen uniformly in $[H,2H]$. Discard an ascent at $L=3H$, and also discard if $L>s$ on arrival. Total loss is $\le C\sqrt D$. To see this, run first the radial lifts up to $2H$ with the price stop, before sampling $s$. Their expected length density has supremum $\le D$ by reversal and total integral $\le 2H$, so its squared area integral is $\le2HD$. Thus by (1) the expected integral of $|db|$ is $\le CH\sqrt D$. Before the stop let $w=(L-t)_+$. Almost everywhere on the vertical line,
\[
                 w'\le {\bf1}_{L>t}(C|db/dt|-1).
\]
A stop therefore costs variation at least $cH$. When the variation integral of $|db|$ is less than $H/(4C)$, one has $w=0$ somewhere before $H$ since initially $w\le H/4$. From there the total length with $w>0$ is at most $C\int |db|$. This proves both loss bounds by averaging over $s$.

At that level move in the increasing angular direction a uniform distance in $[0,H]$, killing at $L=s+1$. Before killing, the expected density of arclength has supremum $\le D$: at each elapsed angle it is bounded by $D/H$ by the uniform level choice and reversal of the angular translation; integrate up to $H$. Its squared integral is $\le HD$, but to bound the loss one can improve the estimate. The mass for each $j$ is $\le C/K$, and until the stop no angular interval can revisit a point by N274. At fixed good level, a whole period of a closed component entirely under this cutoff is impossible. Thus each starting point traverses each angular target at most once. Integrating the starting law conditionally on the proposed level shows that the expected arclength density is at most $C/(K H)$. Conditional laws here are before conditioning on survival, so the mass per $j$ is still at most $C/K$. By the second estimate of (1), the expected integral of $|db|$ on these paths is $\le C/\sqrt K$. To hit $L=s+1$ from $L\le s$ requires an integral bounded below by a fixed positive constant on the part $s\le L\le s+1$. This bounds the loss by $C/\sqrt K$.

Also, at each fixed good level the endpoint density in the angular variable on the normalization is at most $C/(K H)$, since a uniform elapsed angle gives at most $1/H$ per starting point with that same integer. Reverse radial descent from the endpoints to $t=0$ preserves this bound, also after averaging over the chosen level. The descending expected length density has supremum $\le C/(K H)$ and squared integral $\le C/K$. Kill on reaching $L=3H$. The probability loss is at most $C/\sqrt{K H}$, since (1) gives expected integral of $|db|$ at most $C\sqrt{H/K}$ and on the part $2H+1\le L\le3H$ the active gradient bound applies. We have proved, with no bound on the degree of the $q$ projection, that the returning section law has density at most $C/(K H)$ and the same mass bound per integer. The constant for the density here depends only on the incoming **mass** bound per integer.

## 4. Horizontal step and escape

Perform the ordinary trip of §2 with $d$ uniform among $K,K+1,\ldots,2K-1$. Kill on reaching $|b|=\rho/2$ or $L=4H$. Fix $H$ sufficiently large relative to $K^2$. The new losses total at most
\[
                        C\sqrt{K/H}+C\sqrt K/H .
\]
Indeed the expected length density has supremum $\le C/H$ by the section bound and $O(K)$ passages, and total integral $\le CK$. The squared area integral is thus $\le C K/H$. To reach the radial cutoff costs at least a fixed variation of $b$ in the compact layer $\rho/4\le |b|\le\rho/2$, where the integral of $|db|^2$ is bounded by compactness on the fixed ordinary charts. To reach the price cutoff costs variation of $b$ at least $cH$ by the active estimate, since all fixed chart changes and resets together cost only $O(K)$. Use (1) for this bound. The estimates also hold for alignment and joining segments by bounded distortion, including the randomly displaced rotation.

The final density per point is at most $C/(K H)$, by the uniform multiplicity of each fixed trip, and each target integer has mass at most $1/K$. Indeed before any killing, for each initial integer only one chosen $d$ can give that target, and killing only decreases its contribution. Constants in these bounds do not multiply on iteration: use $C/K$ for the incoming mass bound with $C$ the larger of the initial constant and 2, and the angular step regenerates the needed density bound.

Now use $K_n=2^n K_0,\ H_n=16^n H_0$, taking $K_0$ large first and $H_0\ge C K_0^2$ sufficiently large for the initial compact set. We have $4H_n=H_{n+1}/4$. With $D_0\le C/K_0$ and $D_n\le C/(K_{n-1}H_{n-1})$ for $n\ge1$, the total sum of all loss bounds is less than $1/2$ for appropriate initial choices. Use the product law of all proposed choices and restrict to paths never killed. For this positive measure the sum of the $L^2$ norms of expected arclength densities is bounded by
\[
     C\sum_{n\ge0}\left(\sqrt{H_n D_n}+K_n^{-1/2}
                                          +\sqrt{K_n/H_n}\right)<\infty .
\]
The first ascent term may be large but is finite. Restriction to paths surviving all stages decreases each density. All constructions are measurable by local regular continuation on countable disks, first passage on continuous arcs and the finitely reset chart rules.

The integer on the successive sections tends to $+\infty$, and on the intervening trips the continuous imaginary part of the chosen logarithm of $x$ is bounded below by $2\pi$ times the starting integer minus a fixed constant. This follows from the bounded test paths in the tube, the fixed exterior branch and only positive $x$ turns. Thus the paths escape every compact subset of the corridor, and $b\to0$ on each path. For this last assertion, fixed $|b|\ge\epsilon$ in the used closed subcorridor forces compactness by NMQ-3 and N152 with margins to the slit cut, the ordinary edges, and the outer radius. The chosen logarithm is bounded there by continuity, taking its determinations on open components. A compact subset in their union is covered by finitely many such neighborhoods.

Finally for a nonnegative metric density the expected path integral is its area pairing with the expected arclength density. Cauchy–Schwarz proves the asserted lower bound. In particular a finite-energy locally Lipschitz exhaustion would give a finite expected integral of its gradient, contradicting unbounded increase along each surviving path. One may use local Lipschitz majorants, or use ordinary almost everywhere differentiability and the absolute continuity of expected arclength with respect to area.

## Limitation

The lower bound uses the ordinary winding tube **and** full unbounded heights. NTW40-capacity only gives an upper bound on fixed ordinary bands where $x$ has a logarithm in the base. The active part of (1) gives a cost to cross a strip in $L-t$, not a bound for $dL$ below this strip. There is no contradiction without treating the full corridor.
