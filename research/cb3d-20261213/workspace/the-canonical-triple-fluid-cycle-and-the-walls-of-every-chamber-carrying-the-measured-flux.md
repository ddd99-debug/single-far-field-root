# A canonical triple-fluid cycle, a source made of actual differences, and the three wall patches of each contributing chamber

## Statement

Fix any prescribed \(k>0\), \(d\in S^2\), coefficient one and full complex far field.
For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Suppose three original bodies \(D_1,D_2,D_3\) give the same column \(F\). Below \(K_i=\overline D_i,\ G_i=\mathbb R^3\setminus K_i,\ \Gamma_i=\partial D_i\). Write \(G_{ij}=G_i\cap G_j,\ G=G_1\cap G_2\cap G_3\), and \(E\) for the unbounded component of \(G\). Call \(i\) exposed here if \(\Gamma_i\cap\partial E\ne\varnothing\). Impose the single additional condition
\[
                         K_1\cap K_2\cap K_3=\varnothing.             \tag{1}
\]
We obtain the following restrictions on any such triple.

**Geometric selection.** The \(K_i\) meet pairwise. With integral singular homology, the kernel
\[
 \ker\left[H_1(G)\longrightarrow
                 H_1(G_{12})\oplus H_1(G_{23})\oplus H_1(G_{31})\right]        \tag{2}
\]
is infinite cyclic with a distinguished generator \(c\) for the given cyclic ordering. A component \(V\) of \(G\) is selected if \(c_V\ne0\) in \(H_1(V)\), using the direct sum over components. Just finitely many are selected. This construction once the pairwise contacts and (1) are given uses only geometry.

For **each selected \(V\) and each index \(l\)**, denoting the other indices by \(i,j\), there is a connected relatively open patch of
\[
                     \Gamma_l\cap G_{ij}\cap\partial V
\]
whose closure meets both \(K_i\) and \(K_j\), necessarily on the respective walls. The two terminal sets on \(\Gamma_l\) are separated by positive distance. The patch is on the very same chamber \(V\) for all three choices of wall. There is no smoothness assumption on the edges or connectivity assumption on the patch union.

**Exact source.** Choose any cycle \(\gamma\) representing \(c\) with terms only in selected components. Choose fillings \(T_{ij}\subset G_{ij}\) with \(\partial T_{ij}=\gamma\) in cyclic order \(12,23,31\), using terms only in components containing selected components. Chains can always be taken finite piecewise smooth. Set \(W_i=aU_i+b\overline{U_i}\), for arbitrary complex \(a,b\), and put \(JF(\theta)=\overline{F(-\theta)}\). Then on the real sphere
\[
 aF(\theta)+bJF(\theta)=
       \sum_{ij=12,23,31}\int_{T_{ij}}\omega_\theta(W_i-W_j),
 \qquad
 \omega_\theta(u)=-e^{-ik\theta\cdot x}(\nabla u+ik\theta u)\cdot n\,dS .     \tag{3}
\]
Here and below the oriented flux is the two-form obtained by contraction with Euclidean volume. Terms in pair components on which the indicated germs agree may be discarded. Thus the column itself, or any chosen antipodal combination, has a compact distributional source of order at most one **inside the union of finitely many bounded pair-fluid components** containing selected triple-fluid chambers with different indicated germs. Only the true solutions on those open sets enter the densities.

**Which disagreements are compulsory.** At least two indices are exposed. For every exposed \(l\), with the other indices \(i,j\), one has the exact kernel identity
\[
 \{(a,b): aF+bJF=0\}=
 \{(a,b): W_i=W_j\text{ on every selected bounded }V\}.                 \tag{4}
\]
In particular for each exposed wall there must be a selected bounded chamber, with all three wall patches above, on which the **other** two true totals disagree. If \(F,JF\) are complex linearly independent, the real and imaginary differences on these chambers taken jointly have real rank two. If all three walls are exposed and only one bounded component has nonzero \(H_1\), that one component has three pairwise different true germs. If every bounded component has zero \(H_1\), or every bounded component misses the indicated wall-patch condition on even one wall, (1) is impossible.

These conclusions are for the prescribed single plane. They do not presume that the three germs in a bounded component are determined by a sign model. They leave the two-body uniqueness problem open.

## Proof

### Periods and pairwise contact

A large outward sphere has period \(F\) for \(U_i\) by exterior Green representation with the indicated normalization. The incident plane gives zero by Stokes. Conjugating the identity at \(-\theta\) gives the period \(JF\) for \(\overline{U_i}\). The form is closed for every solution, by the equation. The common \(F\) cannot be zero, by Rellich and the nonvanishing incident trace. The true fields agree on each unbounded pair overlap by Rellich and unique continuation.

We recall an elementary consequence of compact Alexander duality. Two disjoint compact sets in real three-space, each with connected complement, have connected joint complement. Indeed their second Čech cohomology groups are zero by duality in the three-sphere, and the same holds for the disjoint union. Removing infinity from a connected open three-manifold preserves connectivity. Thus disjoint \(K_i,K_j\) would give a globally glued outgoing scattered solution, necessarily zero, a contradiction. Every \(K_i\cap K_j\) is nonempty.

At least two walls meet \(\partial E\). Otherwise all boundary points of \(E\) would lie on one \(K_l\), since every boundary point is on at least one of the walls. Then \(E\) would be open and closed in the connected \(G_l\), hence \(E=G_l\). Both other \(K_i,K_j\) would be subsets of \(K_l\), contrary to pairwise contact and (1).

### A generator and its normalization

Let \(\gamma\) represent any class in (2), and choose the three fillings. The two-cycles
\[
              Z_1=T_{12}-T_{31},\qquad Z_2=T_{23}-T_{12},\qquad
              Z_3=T_{31}-T_{23}
\]
are in the three respective open sets. Each \(H_2(G_i;\mathbb Z)=\mathbb Z\) with generator an outward large sphere, by Alexander duality applied to \(K_i\) together with infinity, or by the index about a point of the connected compact material. Let \(n_i\) be the corresponding indices. The map
\[
                            [\gamma]\longmapsto n_1+n_2+n_3          \tag{5}
\]
is well defined. Changing a filling adds to two indices with opposite signs the same integer, since a two-cycle in \(G_{ij}\) has constant index on the connected \(K_i\cup K_j\). Changing \(\gamma\) by a boundary in \(G\) permits adding the same chain to all three fillings.

For injectivity suppose the sum vanishes. Add integer multiples of a common large sphere separately to the fillings to make all three \(n_i\) zero. Thus \(Z_i=\partial R_i\) for three-chains in \(G_i\). We detail the chain argument, including why it does not require a good cover. Their sum is a three-cycle in \(\mathbb R^3\), hence bounds a four-chain. Since the \(G_i\) cover all of space by (1), after enough common barycentric subdivisions that four-chain can be split as a sum of chains carried by \(G_i\). Subdivide the original identities too and subtract those four-chain boundaries from the respective \(R_i\). We now have \(\sum R_i=0\). By collecting identical singular simplices,
\[
                  R_1=B_{12}-B_{31},\quad R_2=B_{23}-B_{12},
                     \quad R_3=B_{31}-B_{23}
\]
with \(B_{ij}\) in \(G_{ij}\). Indeed at a simplex the zero-sum coefficient vector on the indices using it is a sum of pair differences on those indices. It follows that the three \(T_{ij}-\partial B_{ij}\) are identical. They are therefore one chain in \(G\) bounding the subdivided \(\gamma\), proving injectivity. We use the ordinary equivalence of smooth and singular homology on open manifolds when integrating chains.

Here is a geometric representative mapping to \(+1\). Use wall 3 first. Enlarge \(K_3\) slightly by its smooth outer collar to a solid \(Q\) disjoint from \(K_1\cap K_2\), and orient \(\Sigma=\partial Q\) outward. On a neighborhood of \(Q\) take a smooth function \(f\) equal to 0 near \(K_2\) there and 1 near \(K_1\) there. It is enough to separate the disjoint compact portions in a slightly larger collar enlargement. For a common regular value \(0<t<1\) in \(Q\) and on \(\Sigma\), put \(P_1=\Sigma\cap\{f\le t\}, P_2=\Sigma\cap\{f\ge t\}\). Take
\[
                   T_{31}=P_1,\qquad T_{23}=-P_2,\qquad
                   \gamma=\partial P_1.
\]
Use the level surface in \(Q\) as \(T_{12}\), oriented with boundary \(\gamma\), for instance with the negative of its boundary orientation as a face of \(Q\cap\{f\le t\}\). These chains are in the asserted open sets, and can be triangulated compatibly at the common edge. Now \(Z_3=\Sigma\), while \(Z_1,Z_2\) are in \(Q\), so have index zero at a point of \(K_1\cap K_2\) outside this small enlargement and on its unbounded exterior side. In fact the exterior of \(Q\) is connected by the tubular collar isotopy and connectedness of \(G_3\). This gives the generator claimed. Cyclically starting with any wall gives the same class by injectivity. A cycle is a finite chain, so only finitely many components can be selected.

### The three wall patches for an individual component

Fix a selected \(V\) and use wall 3 as before. On the compact surface \(M=\Gamma_3\) put \(L_i=M\cap K_i\) for \(i=1,2\). They are disjoint. Every point of \(M\setminus(L_1\cup L_2)\) has a local one-sided fluid collar in a single component of \(G\). This component is locally constant there. Denote the part with label \(V\) by \(Y\). Put \(C=\bar Y\) in \(M\). Then \(C\setminus(L_1\cup L_2)=Y\).

If no connected component of \(C\) met both \(L_1,L_2\), we could split \(C\) into two disjoint compact sets respectively avoiding \(L_1,L_2\). Indeed on a compact Hausdorff space components are quasi-components. Intersect finitely many clopen neighborhoods to separate each point of \(C\cap L_1\) from the compact \(C\cap L_2\), then use a finite union to cover \(C\cap L_1\). The empty cases are immediate. In the preceding construction of \(f\), prescribe also the values 0 and 1 on neighborhoods of the compact parts avoiding \(L_1,L_2\), respectively. These prescriptions are disjoint from the opposite prescribed sets in a fixed sufficiently small closed collar enlargement of \(K_3\). Choose a smooth separator there **before** choosing the final outer collar width. The intermediate levels with \(1/3\le t\le2/3\) on \(M\) are away from the terminals and \(C\). For all sufficiently small positive collar widths all these levels on \(\Sigma\) miss \(V\). Otherwise by compactness there would be a limiting point on \(M\) at an intermediate value with collar label \(V\), a contradiction. Choose a regular value in that interval. This gives a representative of \(c\) missing \(V\), impossible.

Hence a connected component of \(C\) meets both terminals. In fact one open connected component of \(Y\) has closure meeting both. To see this, use a continuous function \(g\) on \(M\) equal to 0 on \(L_1\), 1 on \(L_2\). Only finitely many components of \(Y\) can touch the middle level \(g=1/2\), since \(C\cap\{g=1/2\}\) is compact inside the open surface set \(Y\) whose components are open. If none of these finitely many has both terminals in its closure, assign each to a side avoiding the opposite terminal in its closure. Assign all remaining components by their strict side of \(1/2\). Adding each terminal in \(C\) to its own side gives a disjoint closed separation there. Indeed limits inside \(Y\) stay on the same side by openness of components, and on the terminals this follows from finiteness for the middle components and continuity for the others. This contradicts connectedness of the component joining the terminals. The closure of the resulting open patch can only hit the boundaries of the other materials since it is approached in their fluids. Repeating the argument by cyclic permutation proves the wall assertion.

### Localization and the forced opposite disagreements

Choose the representative with no terms on unselected components by omitting the null classes there. Every pair filling can be confined to the components of \(G_{ij}\) containing the chosen cycles by discarding unrelated terms. For any such choice, summing the periods on \(Z_i\) gives (3) by (5). The right side represents an actual far coefficient of a compact source, since testing value and first derivatives of the plane on a finite smooth chain with the indicated smooth weights is a compact distribution of order at most one. Contributions on unbounded pair components vanish. In a pair component the difference is zero throughout as soon as it is zero on one open subregion. This proves the source assertion.

For clarity about general \(a,b\), there are outgoing solutions on each \(G_i\) with pattern \(aF+bJF\) given by \(W_i\) minus the same entire solution on every side. Subtract the incident combination and remove the entire part of \(a s_i+b\bar s_i\) on the common end. To do the latter, multiply the common end solution by a smooth cutoff to zero inside a large sphere and subtract the outgoing potential of \((-\Delta-k^2)\) applied to this cutoff extension. The result is entire, and has zero sphere periods. This gives exactly the claimed decomposition by the flux calculation. In particular if the pattern is zero, Rellich and connectedness of each \(G_i\) make all the indicated \(W_i\) equal to the same entire solution. This proves one inclusion in (4).

Conversely suppose \(l\) is exposed and the other two \(W_i,W_j\) agree on every selected bounded component. Their term in (3) is then zero, also for any part belonging to an unbounded pair component. The remaining source is supported on a compact \(S\subset G_l\) disjoint from \(E\), since only bounded pair components involving \(l\) remain. The unbounded exterior \(O\) of \(S\) contains \(E\) and all of \(K_l\). Indeed a point of \(K_l\cap\partial E\) lies in the open complement of \(S\) and is reached in its same component as \(E\); use connectedness of \(K_l\). The filled compact \(\mathbb R^3\setminus O\) and \(K_l\) are disjoint and each has connected complement. Thus \(O\cap G_l\) is connected by the duality observation above. The outgoing solution of the compact source in \(O\) and the indicated outgoing solution on \(G_l\) agree there by Rellich and continuation. Gluing gives an entire outgoing solution, zero. This proves (4).

Taking \(a=1,b=0\) gives the necessary discrepancies. Real quadratures correspond to \(a=\zeta/2,b=\bar\zeta/2\); if the two patterns are independent, no nonzero quadrature of the differences vanishes on all the indicated chambers. The remaining consequences follow immediately.

