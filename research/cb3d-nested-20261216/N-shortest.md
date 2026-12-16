# N369. A shortest marked path cannot have just one dominant Green coordinate

Use the one-sheet charged true normalization in NBS46-6 with $L\Subset K^\circ$, two actual independent entries, arbitrary low ties, and terminal nonextension. A marked path is a finite simple joint path on common terminal germs as in N361, identifying the two color copies of each path germ for this shortest-path definition, with one genuine ordinary mark at either end. Use only actual retained edges, including the marks. Suppose a positive-measure set admits a path of positive length joining distinct marks. Let $m\ge1$ be the least such length (measure in either projected law). Write $x_0,\ldots,x_m$ for the low disk arguments in order, with $a_i=\psi(x_i)$, $s_i=-\log|x_i|$. Then, almost surely for every such shortest path,
\[
              \liminf\frac{\text{second largest of the }s_i}
                               {\max_i s_i}>0                       \tag{1}
\]
along its common terminal segment. There is no uniform constant claimed over all paths.

The same result holds using instead the least **forward** length in the finite active alternative NNT42-1, with each joint step in the expanding direction and ordinary marks in the active lists. Such a finite length exists in that alternative by N285 and N283 starting at an ordinary mark and taking a joint step before continuing up to a mark. In this case (1) gives $s_{m-1}\asymp s_m$. The first step already has $s_0\asymp s_1$ by NBS46-6 and expansion. In particular an entire shortest forward path of length two has comparable Green values throughout.

## 1. Which deaths are possible in a small simultaneous chart?

Fix a typical path of this type. Distinct low positions on it have distinct physical limits almost surely by difference polarity as in NBS46-5 and N285. In the forward case equality of germs is impossible by expansion. In the unrestricted case we use shortest paths between distinct projected marked germs in the folded graph, so there is no repeated projection. The reduced correspondence is symmetric under exchange, with the same marks in either color, so folding is legitimate for this particular assertion. No minimum over odd returns to the very same projected mark is used.

Take disjoint small physical buffers about the distinct low ends, also disjoint from the two compact ordinary mark buffers, and take corresponding disk angular caps. The analytic state including the actual $F_i$, memories on independent evaluation charts and both ordinary marks has a limit and satisfies, by N347,
\[
                   dZ=\sum_{i=0}^m V_i(Z)\,da_i                      \tag{2}
\]
in a regular buffered chart. Include the physical positions in the state. This is an identity on the actual simultaneous normalization with bounded analytic coefficients in a fixed state neighborhood. The identities continue from ordinary starts by analytic uniqueness until the stated stops. All testing slots and pivots can be given a buffer first as in N347. There is no rank hypothesis on the internal edges. In the forward case keep the caps entirely at Green values below the collar threshold. The forward order cannot switch inside those caps because there are no low ties.

Start ordinary motion on the simultaneous germ at a late ordinary point and stop on leaving the buffers or caps, reaching a prescribed positive height or at a true projection death. Equivalently lift any one projection, complete it after earlier stops when needed, and use conformal time changes. Critical values of the normalized finite tuple are polar. While the positions stay in ordinary compacta the analytic sets are locally closed and their normalization is locally proper. In more detail the finite fiber products of the specified edge germs have finite projections in sufficiently small coordinate boxes at ordinary limits since there are no constant slots, also using local finite maps at branch points. State increments in (2) have finite clocks on the buffered portion almost surely by boundedness of the projected physical motions. Failure to continue without a buffer stop therefore requires at least one low coordinate to reach the circle. The two mark positions are still in fixed ordinary compacta.

At a true death before buffer exits, **all** low coordinates reach the circle almost surely. Indeed take a consecutive block of dying indices $i,\ldots,j$. Each end has a genuine ordinary opposite outside that block, from its nondying neighboring position or its original mark. If $i=j$, the two positions are distinct by the buffers, which NRS-2–4 forbid. If $i<j$ and the block is proper, its two new marks at the ends give a shorter marked path. This event is null by minimality. To see that the null assertion applies here, use disk completion at a dying slot and N361 §1: existence of a shorter such path is a shortening-invariant disk event null from every interior start. All edges and new marks are on the actual continued normalization and lie on one common final segment. In the forward version every retained internal step is forward. A neighboring position giving a new ordinary mark is automatically active viewed from the dying input near death since it stays interior. This proves simultaneity. Applying it on the common future does not require recurrence of a Markov chain artificially restarted at an ordinary position.

## 2. A first-moment estimate at typical starts

For each projection, the expectation from its current disk position of the physical clock before stop is bounded by $C s_i$ at every sufficiently late time of the original path. Indeed the disk Green potential of the finite measure
\[
                1_{\{|x|>1/2\}}|\psi'(x)|^2\,d{\rm area}(x)
\]
is bounded by a path-dependent constant times $-\log|x|$ along this tail, by NLT43-1 §2 (5). The measure is finite by univalence and boundedness of the physical outer collar. Occupation for the completed projected motion gives the claim including any earlier killing. The same estimate holds for the disk clock, using ordinary area, or simply the disk exit time. These are estimates for the **unconditioned new trial** from the given state. They hold simultaneously for all projected positions on the original finite path after its last exceptional time by the path-null comparison.

Consequently the probability of any fixed state or cap buffer exit is at most $C\sum_i s_i$ by (2), the stopped isometry and the maximal inequality. The estimate also holds if the buffers are made smaller in advance and a fresh constant used. Only fixed physical state and angular buffers are being used, independent of the trial's starting depths.

## 3. At a dominant height the real driver would extend

Suppose along a sequence $S=s_j\to0$, with the index $j$ fixed and $\sum_{i\ne j}s_i=o(S)$. Use ordinary starts, perturbing to nearby starts along the actual tail to preserve the inequalities if necessary. As in N363, straighten the single $V_j$ flow at $a_{j,*}$ and shrink the fixed state buffers beforehand. For
\[
         W=\Phi_{a_{j,*}-a_j}Z,\qquad
         F^0(c)=[\Phi_{c-a_{j,*}}Z_*]_{F_j}
\]
the new differential has bounded coefficients multiplying only the $da_i$ with $i\ne j$. The analytic $F^0$ is defined on a fixed disk about $a_{j,*}$ with the buffered $a_j$ positions strictly inside. For each fixed error $\epsilon>0$, the chance before the stops of
\[
                        |F_j-F^0(a_j)|>\epsilon
\]
is $o(S)$, by §2 and the convergence of the starting state to $Z_*$. This uses the ordinary trial isometry after fixing the original limit, not stochastic integration against an anticipative terminal coefficient.

Stop additionally when $s_j$ reaches a small **fixed** height $\rho$. On the completed $j$ motion the probability to reach this height before circle exit is exactly $S/\rho$, by the disk logarithm. By simultaneity no true earlier death can lose such a hit. The fixed state and cap exits cost at most $C'S$ independently of $\rho$. Choose $\rho$ so small that $1/\rho>2C'$, and with the circle of this height meeting the small angular cap. Thus there is probability at least $S/(2\rho)$ of reaching this circle while still in the buffers.

The distribution there is dominated by $C_\rho S\,d\theta$. For example in log coordinates it is bounded by the exit distribution on the remote side of the strip $0<t<\rho$ with periodic horizontal coordinate. Fourier coefficients of the density relative to normalized length are $S/\rho$ for the constant, and bounded by $\sinh(nS)/\sinh(n\rho)$ at order $\pm n$ by harmonic separation. Their absolute sum is $O_\rho(S)$ for $S<\rho/2$. This bound concerns all output angles and uses no inverse labeling.

The determination of the true $F_j$ in its simply connected angular cap is fixed. On a compact subarc set of the interior circle with physical values in the buffer closure, $F_j(\psi(x))-F^0(\psi(x))$ must therefore vanish on a set of positive length. Indeed for each fixed $\epsilon$ the $\epsilon$-sublevel has length bounded below independently of $\epsilon$ by the last two comparisons and the $o(S)$ estimate. Intersect decreasing closed sublevels, using slightly larger fixed angular and physical buffers for analyticity. Use here only the component where the given terminal path eventually lies in the preimage of the larger physical disk intersected with the angular cap. Every successful motion remains in that component by continuity, and its closure on the test circle within the smaller buffers is relatively closed there. Identity continues the equality back on that component to the terminal segment. This is a through extension of the actual anchor at $a_{j,*}$, impossible by the first-inward property inside the material (NRS-4 and N347). This proves (1).

The proof freezes all but one **driving coordinate**. It would be false to argue that a small physical clock at one end alone makes that end's free anchor approximately constant: it can move with all other driving coordinates in (2). Also no shortest-path assertion is made for geometries without two distinct reachable marks of the indicated kind.
