# NPC41-4. Through diagrams exclude even a four by four rectangle missing one corner

This is a consequence of the actual through-transfer theorem NBC41-06 and the interpolation in NPC41-2 and NPC41-3. No free control, finite memory limit or generic rank hypothesis is needed here. Use the single-input regular through-graph and genuine terminal nonextension hypotheses of NBC41-06, distinct projected opposite arguments, nonconstant coordinates, and actual edges with $x_i+x_j$ nonconstant. The latter is automatic on a projected branch continued back to a genuine analytic real arc of the complete outer wall, where the affine graph would otherwise have constant height. It is a hypothesis on any other branch.

The following subgraphs are impossible on the indicated terminal events.

* A full $K_{3,5}$, in either coloring.
* A $K_{4,4}$ with at most one absent edge.

In particular any such unmarked through graph on $n\le9$ vertices satisfies $e\le 2n-1$.

## Actual derivative and interpolation

Take a common analytic parameter on the through diagram as in NBC41-06. The complete identity of each Volterra transfer implies by its first diagonal coefficient that the actual velocity vector is in the kernel of the cycle matrix of N266. In particular, with $z_i=x_i$ on one side and $t_j=-x_j$ on the other, there are potential values $p_i,q_j$ such that on every present edge
\[
      (p_i-q_j)(z_i+t_j)=(1-k^2(z_i+t_j)^2)(z_i'-t_j').
\]
Here the prime denotes actual differentiation, and the potential comes from summing the exact edge values on a tree and the zero cycle sums. This is the point at which genuine singular traces and full through motion are used. The interpolation in NPC41-3 §3 forces $z_i'=t_j'$ throughout a complete $K_{3,5}$, already a contradiction on each edge.

On the second subgraph interpolate all four lists $p_i,q_j,z_i',t_j'$ separately by cubics in their own arguments as in NPC41-2 §4. Each pair on the same side has a common neighbor, so the interpolation nodes on that side are distinct. Reduce the polynomial difference of the two sides modulo the respective grid quartics. Its coefficient at $z^3 t^3$ is zero, because every monomial has degree at most two in at least one variable and reduction never increases either degree. If one corner equation is missing, the reduced polynomial is a multiple of the product of its two Lagrange cardinal cubics. Their leading coefficients are nonzero. Hence that multiple is zero as well. We have proved the polynomial relation at the missing corner **without dividing by its possibly vanishing $z_i+t_j$**. No zero field or edge is postulated there.

Now apply (4) of NPC41-2 to the actual velocities. If the common quadratic coefficient $A$ vanishes as a germ, the same equations give the alternating solution and every present edge has constant height. Otherwise work locally with $A\ne0$. The sums of the two coordinate quadruples are opposite and their second symmetric functions agree. With $m=\sum z_i/4=-\sum t_j/4$, put $u_i=z_i-m$, $w_j=t_j+m$. The centered sums and square sums agree. The centered velocities have the form
\[
               u_i'=A u_i^2+b u_i+d,\qquad w_j'=A w_j^2+b w_j+d.
\]
In fact comparison of the pure cubic coefficients after centering gives the same linear coefficient, and zero sums of the centered velocities force equal constants since the square sums agree. Differentiate equality of the square sums and then of the cube sums. Because $A\ne0$, this gives equality of the cube and fourth sums successively. Thus the centered quadruples coincide after permutation. In the centered interpolation of the **uncentered** velocities, (4) of NPC41-2 now gives the same constants as well because the fourth elementary symmetric functions are equal. Hence $m'=0$, and the matched pairs $u_i=w_j$ give four edges of constant $x_i+x_j=2m$. At least three of these edges are present, a contradiction.

## Finite count and limitation

For $n\le7$ the simple bipartite maximum is below $2n$. For $n=8$ a violation requires a full $K_{4,4}$. For $n=9$ it requires a full $K_{3,6}$ or a four by five grid missing at most two edges. Delete a column containing a missing edge in the latter case, or an arbitrary column if the grid is full. The surviving four by four grid has at most one missing edge. This proves the count. The argument makes no assertion that arbitrary Green terminal diagrams have through relations or only one effective input.

For a combinatorial countertest, $K_{5,5}$ with the five matching edges removed has twenty edges on ten vertices. Its degrees are four, so it has no $K_{3,5}$, and deleting one vertex of each color still leaves at least three missing corners in the resulting four by four grid. Thus the exclusions above alone do not imply the desired bound in general. This is a graph only, with no claim of an actual matching Helmholtz realization.
