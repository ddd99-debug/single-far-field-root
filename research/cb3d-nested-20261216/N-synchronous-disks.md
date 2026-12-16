# N237. Simultaneous selection from finite planar projections of arbitrary degrees

This is a conditional result for the actual single-puncture alternative, using N201 and N221. The two outside height maps themselves may have arbitrarily high degrees, even with ramification over the real heights of interest. The intermediate correspondence need not be planar or have a bounded degree over either end.

Here is an excluded configuration. All parameters except $s\to\infty$ are fixed. Write $D_j=\{u:|u-R|<jr\}$ with $R>100r>0$. Have two regions $X,Y$ in the punctured plane of low coordinates, with holomorphic marked actual high incidences
\[
          (s\,u(x),x),\qquad (s\,v(y),y).
\]
Suppose the maps $u:X\to D_{10}$ and $v:Y\to D_{10}$ are proper and nonconstant. The coordinates are the physical heights of N221. The planarity here is over $x,y$ separately. N201 gives it on the bands of bounded relative price in NRA30-planar. The properness is a further hypothesis.

Suppose there is a closed pure one-dimensional analytic correspondence $\mathcal R$ in the product of the open preimages of $D_8$ consisting of genuine middle incidences $(x,y)$ with
\[
              |v(y)-u(x)|\le\epsilon_s\longrightarrow0               \tag{1}
\]
and a point over $D_1\times D_1$. Marks can be kept on the normalization, with locally finite multiplicity. Take the reduced set if the projected middle relation has more than one choice of mark. All projections are nonconstant on components by discrete fibers.

Use 32 fixed real centers $R_i$ in $(R-r,R+r)$ with disjoint disks of radius $32a$ about them, $a>0$ fixed, $R_i>32a$ and $32a<r$. Restrict $X,Y$ over $D_6$ and call the resulting connected components $X_j,Y_l$. At each center, mark as exceptional at most $1/8$ of the projection multiplicity in **each component**. For remaining elements belonging to univalent sheets over the center disk, require the two-sided profile, initial path and separation assumptions of N221 with scale $s$, center $R_i$, radius parameter $a$, for each pair of these sheets. Only the $24a$ subdisks enter those assumptions. The low coordinates there are automatically uniformly $o(1)$ by the true escape bound. We do not stipulate any middle incidence between good sheets.

Under these hypotheses the configuration is impossible.

## Counting when the middle correspondence is not planar

For each $X_j$ the number $b_j$ of middle elements above a point $x\in X_j$ is constant with projection multiplicity. Indeed this projection is proper over $X_j$ by (1), closedness and properness of the height maps. A nonconstant finite map has constant degree, with zero allowed if there is no component above $X_j$. Define $c_l$ similarly for each $Y_l$. Write $d_j,e_l$ for the degrees of $u,v$ on these pieces. Then
\[
                     M=\sum_j b_j d_j=\sum_l c_l e_l>0.              \tag{2}
\]
The two sums count the multiplicities over $u=R$ and $v=R$ respectively. For their equality restrict the middle normalization over $D_5\times D_5$. Each of the functions $(1-t)u+t v$ for $0\le t\le1$ avoids $R$ near this boundary by (1). All such preimages are in one compact subset. The argument principle on a fixed relatively compact subregion with smooth boundary around this subset gives equality. Positivity follows by projection from the given point to its $X_j$. This also proves conservation of degree over each $R_i$.

On $X_j$ there are at most $2d_j-2$ critical points of $u$ counted with ramification order. To verify this, work over a smaller concentric disk with regular boundary containing the target disks. The preimage there has finitely many planar smooth bordered components. On a component of degree $d$ and $l$ boundary circles the total branching is $d+l-2$ by triangulating the target disk with all branch values as vertices, lifting the triangulation and using Euler characteristic $2-l$. Here $l\le d$ by the boundary degrees. Exhaust by regular radii. The same estimate holds on the other side. For each target disk count every connected inverse piece of degree at least two as bad, with its entire degree. Across the 32 disks their total bad degree on $X_j$ is at most $4d_j$. Indeed an inverse piece of degree $d\ge2$ has at least $d-1$ branching by the same count, or by generating the transitive monodromy by branch permutations on the disk. The disks are disjoint. Count also the exceptions from the access hypothesis.

Count now over $u=R_i$. For any inverse piece of the $i$th disk on the $Y_l$ side, the degree of this list **in that piece** equals the corresponding degree over $v=R_i$, by the same homotopy of target values as in (2). In fact along it $v$ stays within $\epsilon_s$ of $R_i$, strictly away from the boundary of the disk. Thus the number of marked points over $u=R_i$ with a bad second piece is exactly the sum of its bad degrees weighted by $c_l$. An exceptional center element in a univalent piece excludes that piece. There is no need to bound the number of middle components crossing a given first or second lift. Across all centers the number of bad choices in the first slot is at most
\[
             \sum_j b_j(4+32/8)d_j=8M,
\]
and the second slot excludes at most another $8M$ out of $32M$. Thus some choice gives two univalent good inverse charts, and an actual middle incidence with $u=R_i$, $v=R_i+o(1)$. Pass to a subsequence with fixed center. The charts restricted to the smaller disks satisfy N221, which rules out this incidence. The proof keeps both real incident signs via that result.

## On the strength of the hypotheses

Neither many-to-one projection at isolated critical values nor a loss in the unweighted number of sheets on the full correspondence causes a synchronization problem under these assumptions. What remains unproved is that the actual simultaneous starts give such a proper pair of neighborhoods, with small relative displacement throughout the required correspondence and sufficient access. A typical-path estimate, even for each starting point, need not control a counting average over the connected inverse pieces. The bounds above are with the actual local covering degrees, not probabilities. No completeness of high-root occupancy or exclusion for arbitrary strict nesting follows.
