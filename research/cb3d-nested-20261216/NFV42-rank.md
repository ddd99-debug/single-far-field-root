# NFV42-1. Exact generic rank of the axial cycle matrix on graphs of arbitrary girth

Let $G$ be a finite bipartite graph in the through setting of NBC41-06 §2, with $n$ vertices, $e$ edges and $c$ components. Use $z_i=\epsilon_i x_i$, with the two colors assigned $\epsilon_i=\pm1$. Put $h(s)=s^{-1}-k^2 s$ for the fixed $k>0$. Use one row per edge of the matrix $M$ acting on two scalar assignments $v,p$ by
\[
                    p_i-p_j-h(z_i+z_j)(v_i-v_j).
\]
An orientation of each row is arbitrary. After multiplying the potentials by a constant this is precisely the lift of the cycle matrix of N266 to vertex potentials. For actual through coordinates, NBC41-06 gives $v_i=z_i'$ as an allowed assignment. A nonconstant-height edge has $v_i-v_j\ne0$ as a germ.

**Generic rank.** For a simple graph and independent indeterminates $z_i$, the independent row sets are exactly the sets $F$ satisfying
\[
       |F(U)|\le 2|U|-2\qquad(\varnothing\ne U\subseteq V),             \tag{1}
\]
where $F(U)$ counts the edges with both ends in $U$. In particular if a connected graph has a spanning set of $2n-2$ edges satisfying (1), its cycle matrix in N266 has generic rank $n-1$. There is no restriction on girth or maximum degree. This relies on the actual $h$, not on assigning independent slopes to all edges.

We prove the rank result with the following stronger induction. A graph may have parallel edges, of two kinds. At most one edge per pair is of prescribed kind with slope $h(z_i+z_j)$. Other edges have individual independent indeterminate slopes, independent also of all positions. The graph in this induction need not be bipartite. All matrices are over the corresponding rational function fields. Necessity of (1) follows from the two constant assignments on each nonempty induced set.

## Degree-three calculation

For three distinct parameters $u_1,u_2,u_3$ and fixed scalar data $v_i,p_i$ write $H_i=h(w+u_i)$. A proposed extra vertex with position $w$ can have all three constraints only if
\[
                     \sum_{\rm cyc}(H_i v_i-p_i)(H_j-H_l)=0 .         \tag{2}
\]
If this is an identity in the independent variable $w$, then $v_1=v_2=v_3$ and $p_1=p_2=p_3$. To check it, put $d_i=u_l-u_j$, $A_i=w+u_i$, $D=\prod A_i$, $\kappa=k^2$ and multiply by $D$. The polynomial in (2) becomes
\[
 \sum_i d_i\{v_i(1-\kappa A_i^2+\kappa A_jA_l)-p_i A_i\}
       -\kappa D\sum_i d_i(\kappa A_i v_i+p_i).
\]
The first sum has degree at most one. The two parts therefore vanish individually. The second gives $\sum d_i v_i=0$ and $\sum d_i p_i=-\kappa\sum d_i u_i v_i$. The linear term of the first then gives $-2\kappa\sum d_i u_i v_i=0$. Since the $u_i$ are distinct, these two equations on $v$ make it constant. The constant term similarly gives $\sum d_i u_i p_i=0$, hence $p$ is constant.

If at least one of the three incident slopes is a free indeterminate, the same conclusion holds, including when a neighbor is repeated. For precision, fix the first two rows so their slopes are distinct as rational functions, and use the free slope as the third. The first two rows determine the new $(v,p)$. The third, for all values of its free slope, forces the new pair to equal the pair at its neighbor. When this is substituted into the first two equations the differences of the fixed data must be zero, since each of their slopes is either free or nonconstant in the new $w$. Fixed data here are taken over the field excluding the new $w$ and **all** slopes incident to the new vertex. The two first slopes are distinct since a repeated prescribed edge is forbidden. This argument also allows additional free edges in the first two positions.

## Induction

If (1) holds some vertex has degree at most three. Delete one such vertex. For degree zero, one or two, the rows for the incident edges have the required additional rank on the two new columns alone. For two rows this uses the distinctness of their slopes as rational functions.

For degree three there exists a pair of distinct neighbors such that adding a free edge between them to the deleted graph preserves (1), with parallel edges allowed. If not, each pair of distinct neighbors is contained in a tight vertex set of the deleted graph. There are at least two different neighbors by (1). The union of intersecting tight sets is tight, since their edge counts add with at most the induced intersection count lost, and the upper bound in (1) for intersecting sets is modular. A tight set then contains all neighbors. Restoring the deleted vertex with three incident edges violates (1) on its union with that set.

By induction independence holds after that free edge is added. Therefore in the deleted graph there is a kernel assignment whose $(v,p)$ at those two neighbors differ. In fact if every kernel assignment over its original field had equal values there, the added row would vanish on the kernel even over the enlarged field. Use one such assignment as fixed data. If the three original incident rows added fewer than three independent constraints, they would permit extension of every kernel assignment on the deleted graph: two of their rows already determine the new pair uniquely, and the remaining scalar compatibility condition would be zero on that kernel. This contradicts the degree-three calculation. This completes the induction.

The rank of the original cycle matrix equals $\operatorname{rank}M-(n-c)$ by solving for vertex potentials on a spanning forest and retaining the other cycle equations.

## Consequence and precise limitation

In a genuine nonconstant-height through diagram every vertex subset carrying a $(2,2)$-tight spanning subgraph must satisfy a nontrivial polynomial identity in its projected coordinates. One may use any nonzero maximal minor of the lifted matrix on that subgraph, clearing the off-diagonal denominators. A violation of the desired unmarked count necessarily supplies such a set. Indeed take a smallest set $U$ with at least $2|U|-1$ induced edges. Every proper subset satisfies (1), and one may keep any $2|U|-2$ edges in $U$. These satisfy (1) and are connected by counting.

This excludes all configurations with algebraically independent projected coordinates at the necessary tight subsets. It does **not** exclude actual algebraic motions of several variables or even justify a generic-rank assertion at a true terminal. For example the static four by four interpolation in NPC41-2 has a nontrivial kernel at special distinct positions. The higher Volterra constraints are separate. No conclusion is made for coincident projected edges with multiplicity or for unproved through continuation.
