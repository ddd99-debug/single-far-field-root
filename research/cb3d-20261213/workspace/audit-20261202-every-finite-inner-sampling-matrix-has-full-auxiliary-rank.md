# Full auxiliary incident rank for every finite local sample of the open inner collar

In the real analytic scalar graph-perturbation chart of [the interior evaluation proof](./audit-20261202-infinite-shape-rank-at-a-blind-interior-point.md), a residual set of embeddings has the following simultaneous property. For every real \(k>0\), any \(m\ge1\) distinct interior receiver points \(x_1,\ldots,x_m\) in one sufficiently small protected graph neighborhood have linearly independent complex incident response functions
\[
                   \omega\longmapsto U_D^{\rm cont}(x_i;k,\omega).
\]
Here all points are strictly before the inner edge and their local optical transports fit inside one protected complex rectangle with a positive margin. In particular, every relatively open regular two-dimensional sheet in the open collar of this graph has **infinite** auxiliary trace rank. In fact this last conclusion holds on any subset having arbitrarily many distinct points in one such window. Individual unit real planes, evaluated separately, suffice to witness the rank. No planar reflection, aperture separation between different points, or information from a second incident experiment of the unknown body is used.

**A fixed relation and its variation.** Suppose at one configuration there are fixed complex coefficients \(c=(c_1,\ldots,c_m)\ne0\) satisfying
\[
                    \sum_i c_i U_D^{\rm cont}(x_i;k,\omega)=0
                         \quad\text{for every }\omega\in S^2.
 \tag{1}
\]
For any boundary value \(g\) analytic on the common protected rectangle define
\[
                   T(g)=\sum_i c_i P_D[g]^{\rm cont}(x_i).
 \tag{2}
\]
At (1), \(T\) depends only on the boundary value in that rectangle. Indeed its remote-source adjoint is \(\sum_i c_i H_{x_i}\), with zero outgoing far coefficient by (1). All the receiver reparametrizations can have supports in one common enlarged, shallow, boundary-attached real patch. Outside it the adjoint is homogeneous, outgoing and has zero remote wall value, and the remote fluid is connected. Thus its remote conormal is zero by Rellich and unique continuation. Cut off the datum on the real wall as in the single-point construction. Adding the finitely many bounded optical continuations gives \(|T(g)|\le C\sup_K|g|\) on a closed convex product \(K\) with a slightly larger open product available. The points need not have equal optical depth: choose a complex meridian width strictly between their greatest depth and the actual edge. Sufficiently small neighborhoods of any given strictly interior point admit one such common product for all nearby receivers.

At fixed \(k,x_i,c\), variation by a global real polynomial vertical displacement \(h\) on the base gives, for every auxiliary incident,
\[
       D_h\!\left(\sum_i c_i U_D^{\rm cont}(x_i;k,\omega)\right)
                         =-T(h m_0 q_\omega),\qquad m_0=e_3\cdot\nu_D .
 \tag{3}
\]
The physical receiver coordinates are held fixed. The wall multiplier \(m_0\) is nonzero on the protected complex rectangle. If (3) had finite real rank as \(h\) varies, its complexification would produce a finite-codimension space \(W\) of incident plane combinations with \(T(hm_0q_f)=0\) for every \(f\in W\) and every complex polynomial \(h\).

For clarity, the finite-ideal argument uses no condition on the number or mutual separation of receivers in (2). At each one complex wall point the jets of the physical continued conormals \(q_f\) for arbitrary plane combinations span all finite jet spaces, by the deformed true Dirichlet Poisson-kernel argument. The images of \(W\) in all finite jet spaces have codimension at most \(r=\operatorname{codim}W\). The local ideal \((m_0q_f:f\in W)\) therefore contains the \(r\)-th power of the local maximal ideal, by stabilization of lengths and Nakayama. Finite generation near the compact \(K\) and Cartan theorem B on a slightly larger convex open product express every holomorphic function with the indicated finite vanishing jets at finitely many wall nodes as \(\sum b_j m_0 q_{f_j}\), \(f_j\in W\). Approximation of each \(b_j\) on \(K\) by polynomials gives zero under \(T\). Thus the alleged finite-rank \(T\) would be a linear combination of a finite number of jets supported at complex wall points. The complex wall-point argument, continuity of the outgoing local Poisson solution, and the finite-dimensional algebra are proved in [the single-point argument](./audit-20261202-infinite-shape-rank-at-a-blind-interior-point.md).

Use as real full-wall data the outgoing point potential from any source \(u\) in a single small, deep, remote material ball disjoint from all the receiving transports. Its actual exterior Poisson solution is the point potential, and its continued value is \(\Phi_k(x_i-u)\) at every receiver. The finite-jet formula would therefore express
\[
                       \sum_i c_i\Phi_k(x_i-u)
 \tag{4}
\]
as a finite combination of jets of \(\Phi_k(Y(z_j)-u)\) at complex wall points, for \(u\) in this real open ball. Choose \(i\) with \(c_i\ne0\). Each \(Q_P(u)=(u-P)\cdot(u-P)\) is an irreducible quadric in three **complex** source coordinates. The quadric for \(x_i\) is distinct from those for all the other real receivers and those for all complex wall nodes, since \(x_i\) is strictly inside the material and the local graph has no additional real points on its complexification. Around a generic smooth part of \(Q_{x_i}\) all other roots and all their jets have trivial sign monodromy. Continuation of (4) from the initial real ball into the complement of the finitely many quadrics and around this part changes the sign of its \(c_i\cos(k\sqrt{Q_{x_i}})/(4\pi\sqrt{Q_{x_i}})\) summand alone. It is nonzero. This proves that the differential in (3) actually has infinite real rank.

**Elimination of all such relations.** Use physical real receiver coordinates in the product and homogeneous coefficients \([c]\in\mathbb CP^{m-1}\). In each affine projective chart fix one nonzero coefficient equal to one. There are \(3m+1+2m-2=5m-1\) real configuration parameters. At a relation, the infinite real rank just proved supplies \(5m\) real auxiliary observations (each a real or imaginary part of evaluation in one angle) and \(5m\) real polynomial controls giving an invertible derivative matrix. Real angular continuity allows a fixed countable dense selection of possible directions. Away from relations one nonzero auxiliary real observation persists on a neighborhood. On each fixed compact configuration test choose a finite cover by these two types and one finite span of all selected polynomial velocities. On the neighborhoods with nonsingular derivative, the zero set of the selected \(5m\) observables has codimension \(5m\) in the finite shape/configuration product. Its projection to the shape parameters therefore has measure zero. The other neighborhoods contain no relation. Arbitrarily small shape changes remove all the relations on that test, and compactness and continuity give openness.

One may exhaust the compact tests by positive frequency bands, rational Cartesian receiver boxes inside common-depth optical windows, pairwise positive separation bounds for the distinct points, and compact projective charts. Equivalent tests in optical coordinates use a slightly enlarged compact and the regular coordinate inverse. Products of open neighborhoods in the joint shape/configuration space, with closures of the configuration boxes retained in admissible windows, give the same countable cover by separability; an open dense condition relative to each participating shape neighborhood yields a global residual condition there. Finally intersect over \(m\). Within any given regular open inner sheet one can choose arbitrarily many distinct points sufficiently close to one fixed interior point to share a product, and the linear independence means some finite selection of real incident directions gives a nonsingular square sampling matrix. The result makes no claim about a closed inner edge where the guaranteed regularity is only finite.
