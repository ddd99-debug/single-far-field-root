# N239. A common horizontal scale for two independent planar inverse problems

In the actual one-axial-puncture setting of N201 and NRA30-planar take any two marked high germs of heights $A,C$ comparable in modulus to $s\to\infty$, with low coordinates $x,y$ having price $\lambda^\circ\le Cs$ in the sense of NRA30-access (here and below a constant in a bound does not denote the height). We prove an inverse disk selection on one **fixed** scale for the two height maps. It does not use either a proper projection of the full high component or bounds on the number of sheets over a target point.

Each germ admits a continuation to a univalent inverse disk
\[
                    A=su,\quad |u-R_i|<a
       \quad\text{or}\quad C=sv,\quad |v-R_i|<a,
\]
respectively, with the **same** real center $R_i$ in a finite list in $(2,3)$ and the same fixed $a>0$. The low coordinates are uniformly $o(1)$ on these disks, with $\lambda^\circ=O(s)$. One can arrange both continuations by an initial motion to an identical base value, followed by a common word of closed height paths based there, and on the two sides by entering the inside of the same final loop. The intermediate heights stay in one fixed annulus after division by $s$. The spatial lengths of the paths do not have to be added for steps returning to the same lifted vertex. This last point permits synchronization of the two projections even in the presence of arbitrary finite trees as in NRA30-synchronization.

The assertions here do not require continuation of a middle low incidence. We state separately what a continuation covering the word would give, and what further costs are missing.

## The target paths and metric

Let $q$ be a sufficiently large fixed integer, e.g. $10^5$. Choose $q$ positively oriented simple piecewise smooth loops based at 1, disjoint except at their base, with disjoint insides, in a compact subannulus of the right half-plane. Arrange each to enclose a small closed disk about a distinct real center in $(2,3)$. For example draw the outgoing tubes to increasingly distant centers, the more distant tubes higher above the real segment, tapering with distinct slopes to the base. Widen around the target only within disjoint short real intervals, bringing the more distant tubes above each such widening. Take piecewise linear boundaries and choose $a>0$ small enough that the asserted disks remain strictly inside after any multiplication of this whole drawing by $z$ in a fixed sufficiently small disk about 1.

Use the high band where heights divided by $s$ stay in a fixed open annulus containing all these values and the given starting moduli with margin. Take the price cut at $C_1s$ for $C_1$ sufficiently large. In a neighborhood of the closed band up to the cut N201 makes the marked graph planar over the low coordinate. That coordinate has size $\le\delta_s\to0$ uniformly. With $\rho(w)=1/(|w|\log(1/|w|))$ its total squared metric area over the band is at most $2\pi/\log(1/\delta_s)$. Use NRA30-planar §1 with the lower clip at $(C_1/2)s$. The clip is high enough to cover every height here. Paths of $\rho$-length at most 2 from a base lift of price below $(C_1/2)s$ cannot reach the cut. They stay in a compact punctured region at each fixed $s$.

Use a uniform area parameter $z$ there, and sum over both projections. For each fixed curve $\gamma$ of the drawing, the integral of
\[
        \int\sum_{\rm lifts} \rho(x)^2 |dx/dw|^2 |s z\gamma'(\tau)|^2\,d\tau,
                  \qquad w=sz\gamma(\tau),
\]
including local inverse pieces anywhere inside the cut, is $o(1)$ by the area bound and the area change in $z$. The notation $x$ also denotes $y$ in the other projection. Cauchy-Schwarz bounds the sum of the squared lengths of all distinct lifts of the same oriented loop from its base, including partial lifts up to the cut, by this quantity times a fixed constant. Thus off a set of $z$ of area $o(1)$, the total squared lengths are $o(1)$. The countable set of critical values is missed by the entire drawing almost surely.

Each start can be taken to an admissible common base $s z$. In each projection use NRA30-planar §3 after scaling by $s$, with a fixed annulus containing the starting values and the base disk strictly inside. Take the initial price stop at $(C_1/2)s$. The lower clip can be taken at $(C_1/4)s$ with strict margins. The probability of the stop before time 1 and annular exit is $o(1)$ by the shrinking-disk Green estimate. The annulus heat kernel killed at its edges has a positive lower bound from the compact starting set to the closed smaller base disk at time 1. Therefore the omitted area in the base disk for each start is $o(1)$. This only arranges separate entrance paths.

## The planar graphs at one scale

Work independently in each low plane. Vertices are lifts of the common base. Include the vertices reachable within cumulative length $<1$ from the chosen initial vertex, and the endpoints of all their outgoing edges. Returning to the very same vertex costs zero for reachability. All the edges from the first set can be traversed by the estimates just proved. Each projection has finitely many such vertices by the compact punctured annulus, local properness, regularity over the base, and the strict cut margin. Use the oriented lifts of the $q$ loops as edges, counting each geometric lift once. Each label is a partial permutation, and open edges are embedded and pairwise disjoint, by planarity over the low variable.

We use the following filling fact for a lifted return or a simple digon formed by two distinct parallel edges with different endpoints. When its chosen interior on the sphere misses both $0$ and $\infty$, it bounds a Jordan region in the small low disk. The fixed-test maximum principle extends the price bound throughout, and for any fixed sufficiently small positive $b$ the projection of heights with modulus $>bs$ is single valued, by N201 with enlarged constant. Take a regular modulus cutoff $bs$ strictly below the minimum on the contour. On the region of this graph adjacent to the contour, the integral of the exterior normal derivative of the logarithm of the height modulus is zero over the original contour, because the target drawing has zero winding about zero along each loop. All other boundaries would have strictly negative integrals, being interior regular level curves. The finiteness and compactness argument of NRA30-planar §5 applies unchanged since the closure misses the puncture. There are no holes. The height therefore extends holomorphically through the whole chosen region.

For a return that misses $0,\infty$ on its left, the argument principle gives a single univalent inverse over the whole corresponding target interior. At most two returns per vertex need be discarded. Indeed the left sectors of returns at a vertex are disjoint by construction in the target. Since their contours meet each other only at the vertex, the left domains are disjoint on the sphere by the local sectors. Each of $0,\infty$ can therefore cause at most one exception.

For nonreturning edges ignore orientation in grouping parallel edges. In a group of at least three, consecutive arcs cut out disjoint open digons on the sphere. At most two contain $0$ or $\infty$. For any other digon the two labels must agree. Otherwise on the filled region the target winding around interior points of each petal is either $+1$ or $-1$, so must be $+1$ in each by the argument principle. The image of the open region would meet both disjoint petal interiors while missing the exterior of their closures. Openness forbids even a point of the contours in this image, including the base, by the sector gaps. This contradicts connectedness. Since the same label can occur at most twice, once in each direction, removal of at most two adjacencies from the cyclic list shows that the group has size at most four.

## Simultaneous returns

Let $M$ be the nonreturning directed adjacency matrix, counting labels, divided by $q$. Every induced subgraph on $p$ vertices has at most $12p$ nonreturning edges by planarity and the parallel bound, including orientations in the multiplicity. Orienting by successive deletion of a vertex of degree at most 24 splits the original matrix into two pieces, one with row sums at most $24/q$ and one with column sums at most $24/q$. All row and column sums are at most one. Consequently
\[
                     \|M\|_{2\to2}\le 2\sqrt{24/q}.
\]
The matrices may be taken separately for the two projections.

At every reachable pair of vertices stop successfully if a common acceptable return is available. Otherwise discard the at most four exceptional labels in the union. Partition the rest by which projections actually move to a different vertex. Choose a largest class, of size at least $q/4$, then choose a label uniformly in that class. Stop unsuccessfully when the cumulative length of moves in either projection reaches 1. Returns do not add to the cumulative length since all later steps start at exactly the old vertex there. They too can be traversed, as each has length $o(1)$.

For one projection let $p_j$ be the substochastic row law of the source of its $j$-th move (only paths making such a move contribute). It has Euclidean norm at most $(4\|M\|)^{j-1}$. Indeed the times of idling before that move preserve the vertex, and the decision that this projection will move precedes the uniform choice. Conditional on any such history, the transition from a given vertex is bounded entrywise by $4M$. The next source law is therefore dominated by $4p_j M$. No independence between the two projections is necessary. With $b(v)$ the sum of lengths of moving edges from $v$ divided by $q$, we have $\|b\|_2=o(1)$ by the summed squares bound. The expected total length of moves is bounded by
\[
                     4\sum_{j\ge1}\|p_j\|_2\|b\|_2=o(1).
\]
For each fixed scale the vertex sets are finite, so an infinite succession of moves in either projection has probability zero by the same norm decay. At least one projection moves on every nonterminal step. The probability of failure is thus $o(1)$ by Markov's inequality in both projections. A finite successful word exists. Filling the two returns gives the asserted disks with bounded price.

## Scope

If an actual analytic correspondence over the two starting germs persists along the common word, it reaches the two terminal vertices. To put a point of that correspondence inside the two disks near their real centers one additionally needs continuation inside the final petal, with control of the displacement of the two height parameters. The foregoing graph argument provides neither of these facts. Even on the separate disks the cost bound is $O(s)$, with no comparison to the small fixed disk radius. Moves may have visited imaginary heights as large as the final disk before this disk was reached. Separate low paths at power-scale separation, as required in N221, also have not been proved.
