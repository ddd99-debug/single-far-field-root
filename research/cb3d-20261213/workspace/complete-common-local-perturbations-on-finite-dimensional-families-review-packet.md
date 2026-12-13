# Simultaneous single-plane identification along finite-dimensional families of smooth obstacles

## Statement

Take original bounded, nonempty connected sound-soft solids in three dimensions, with their compact connected smooth embedded complete one-sided boundaries and connected own exteriors. The measurement at \((k,d)\) uses exactly \(e^{ikd\cdot x}\), \(k>0,\ d\in S^2\), and the full complex far amplitude in \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). Call a solid universally identifiable if at each such individual experiment its only original realizer is itself.

Let \(P\) be a compact finite-dimensional smooth parameter manifold, possibly with boundary. Consider any smooth family \(D_b,\ b\in P\), lying in a shape chart in which the same prescribed small patch of each wall is a Cartesian graph of height \(g_b\) over an open disk \(Y\). The rest of the wall can move with \(b\). A smooth family here is smooth in parameters and wall coordinates, up to the faces of the parameter domain. Choose a still smaller closed disk inside \(Y\), with nonempty interior, and let \(V\) be the Fréchet space of real smooth height changes supported there. A local graph chart is understood to give original embedded solids wherever the displacement remains in its open domain.

For every neighborhood of 0 in \(V\) there is a probability \(\mu\) with compact support in that neighborhood, and the following holds. Take any fixed displacement \(f\in V\) and any fixed smooth nonnegative cutoff \(\chi\) on \(P\). Draw a **single** displacement \(h\) from \(\mu\). With probability one, for **every** \(b\) with \(\chi(b)>0\) at which the displaced chart is admissible, the wall with graph
\[
                         g_b+\chi(b)(f+h)                              \tag{1}
\]
is universally identifiable. The realization \(h\) is common to the entire family and all experiments. Each competitor can have arbitrary size, genus and position. The distribution may depend on the specified family and disk. The same distribution works for every fixed translation \(f\) and cutoff; the exceptional realizations may depend on them.

For a single base, the set of displacements in a smooth graph chart that admit any distinct original rival at even one experiment is contained in a Borel Haar-null set in \(V\). Here this means a Borel superset with a compactly supported probability assigning measure zero to each translate. This definition concerns the geometry space; no probability distribution on the data or the incident plane is required. [Hunt, Sauer and Yorke](https://doi.org/10.1090/S0273-0979-1992-00328-2).

A relative version follows from (1). An arbitrarily small common local modification can preserve the whole parameter boundary and make every interior member of a given smooth family universally identifiable. In particular, in each ambient isotopy class any two original bodies are endpoints of a smooth path whose interior consists entirely of universally identifiable bodies. If both endpoints are identifiable at one specified experiment, the whole path is identifiable there. Consequently a compact finite-dimensional family of original walls cannot force the existence of a collision at some parameter robustly under all sufficiently small common changes on an open patch in this chart. The last assertion allows the competing wall, frequency and direction all to change.

## Proof

Choose disjoint smaller open disks \(Y_1,Y_2\) in the interior of the support disk. Shape variations in \(Y_1\) will control fluid observations. Choose a countable system \(u_j\) supported in the interior of \(Y_1\) whose finite real span is dense among all strictly interior smooth test functions there on each compact subdisk. For instance exhaust by slightly smaller closed disks, take countable dense subsets of the separable smooth spaces with fixed disk support, and unite them. All finite graph increments along these vectors are true shape displacements. Reparametrizing Cartesian displacements as normal velocities multiplies by a nonvanishing smooth function on a small graph and covers every interior smooth normal control.

Make a second countable system. In every member \(W_i\) of a countable disk basis of \(Y_2\), choose \(y_i\in W_i\) and a real \(w_i\in C_c^\infty(W_i)\) for which the derivatives \(\partial_1^n w_i(y_i)=A_{in}\) satisfy, for \(n\ge1\),
\[
 A_{in}= n!(n+1)^n \big(1+\max_{b\in P}|\partial_1^n g_b(y_i)|\big).
\]
One direct construction sums \(A_{in}(y_1-y_{i,1})^n/n!\) times cutoffs equal to one near \(y_i\) with radii tending to zero and supports inside \(W_i\). Choose the \(n\)th radius so the \(C^j\) norms of that term are at most \(2^{-n}\) for \(0\le j<n\), possible by the factor radius to the power \(n-j\). Each differentiated tail converges uniformly, and its prescribed Taylor coefficient at the center follows term by term. The coordinates in this formula are Cartesian coordinates of the planar base.

Interleave both lists as \(\varphi_j\). For independent real uniforms \(a_j\in[-1,1]\) put \(h=\sum_j r_j a_j\varphi_j\), with \(r_j>0\) sufficiently small that every \(C^n\) seminorm converges uniformly in the choices of coefficients and every sum belongs to the chosen neighborhood. This follows, for example, by summably bounding all seminorms through order \(j\) and the finitely many seminorms defining a smaller basic neighborhood of zero. The sum is a continuous map from the compact countable product of intervals into \(V\), giving the required compactly supported law. Multiplication by \(\chi(b)\) preserves the available variation directions at every \(b\) under consideration.

**Excluding complete analytic patches on \(Y_2\).** Fix \(f,\chi\). Condition on every coefficient except that of \(w_i\), writing \(h=h'+r a w_i\). If (1) is analytic on \(W_i\) for some \(b\) with \(\chi(b)>0\), the derivatives at \(y_i\) are bounded by \(C L^n n!\) for constants that may depend on that member. Division by \(A_{in}\) and by \(\chi(b)>0\) gives
\[
             r a=-\lim_{n\to\infty}
                  \frac{\partial_1^n(f+h')(y_i)}{A_{in}} .              \tag{2}
\]
The contribution of \(g_b/\chi(b)\) tends to zero by construction, for every such \(b\). The right side, when it exists, is independent of \(b\). The conditional exceptional set thus belongs to one point, even for existence of an unspecified member analytic on \(W_i\). Convergence and the value relation in (2) form a Borel event. Countably many disks prove that almost surely no member with positive cutoff has even one analytic open subpatch in \(Y_2\).

**Real fluid observations.** Fix an integer \(m>\dim P+3\). For one Cartesian unit axis \(e\) and \(m\) distinct rational planar bases \(b_i'\in e^\perp\), put \(x_i=b_i'+t_i e\), \(z=(k,d,t_1,\ldots,t_m)\), and \(F=(U(x_i;k,d))_{i=1}^m\in\mathbb C^m\) for the true total of the varied body. The \(x_i\) must all lie in its own exterior. This is an open condition in the parameters within an admissible chart. We use \(F\) for these point readings just within this proof. The smooth dependence on the finite shape variables, incident parameters, \(b\), and observation coordinates follows by straightening the boundary in the uniquely solvable outgoing equation and using interior elliptic regularity. The finite-dimensional deformations can be continued to open coefficient intervals when taking derivatives.

Here is the derivative fact needed from the full smooth genericity proof enclosed below. At every admissible configuration, for every unit real covector \(\ell\) on \(\mathbb C^m\), either \(\ell DF[v]\ne0\) for a smooth variation supported in \(Y_1\), or the real symmetric form \(\ell D^2F[v,w]\) on those controls has infinite rank. The derivatives here are in the height variable of the wall, at fixed physical \(x_i,k,d\). The proof for four readings applies verbatim to any finite number of distinct readings for the following reason. The adjoint is a finite sum of Dirichlet Green functions with coefficients given by \(\ell(z)=\Re\sum c_i z_i\). Some \(c_i\ne0\), so it has a nonremovable pole at the corresponding distinct observation. There are no other uses of the number of points in the normal derivative calculation. In the vanishing first-derivative case on a subdisk with \(q=\partial_\nu U\ne0\), the adjoint conormal is \(i b_0\bar q\) with \(b_0\) real. Neither \(b_0\) nor \(\arg q\) is constant on an open disk, by the pole and by phase nonconstancy of the true single plane. The principal symbol of the symmetric localized Hessian has a nonzero multiple of
\[
              |q|^2|\xi|^{-1}\,\partial_\tau b_0\,
                      \partial_\tau(\arg q),\qquad \tau\perp\xi^\sharp ,
\]
somewhere, hence infinite rank. The enclosed proof gives the full commutator calculation. A change from straight normal graphs to height coordinates adds a first derivative on a supported graph acceleration to the Hessian, which vanishes after applying the annihilating covector. The linear coordinate change is invertible on the interior supports. These arguments are local on \(Y_1\). Density of the list means that a nonzero first derivative or any required nonzero Hessian minor can be tested with finite rational combinations of the \(u_j\), by continuity.

We prove that almost surely **no** admissible \((b,z)\) with \(\chi(b)>0\) gives \(F=0\). Classify a configuration by the rank of the height derivative on the full smooth control space of \(Y_1\). In the full-rank case some finite block \(J\) of the \(u_j\) gives rank \(2m\) in the corresponding coefficients (the factors \(\chi(b)r_j\) are nonzero). Condition on all coefficients outside \(J\). In \((a_J,b,z)\) the incidence \(F=0\) on this open rank stratum is a smooth submanifold of codimension \(2m\), in local coordinates. Faces of \(P\) can be treated separately, decreasing dimension. Its projection to the coefficient block has measure zero, since the dimension of the source is at most
\[
                    |J|+\dim P+(3+m)-2m<|J|.
\]
A smooth image of smaller dimension has measure zero by a countable cover of compact coordinate pieces and the Lipschitz estimate there. Countably many finite blocks suffice.

If the rank is deficient, some \(\ell\in S^{2m-1}\) annihilates all the controls. Choose an integer \(M>\dim P+3+m+(2m-1)\). The infinite-rank Hessian has a nonsingular \(M\)-dimensional compression: choose a vector of nonzero square, remove its orthogonal hyperplane complement by splitting off that line, and iterate on the remaining infinite-rank form. Approximate the resulting directions by finite rational combinations \(v_1,\ldots,v_M\) of the \(u_j\), keeping a nonsingular compression. For the fixed tests
\[
                 J_i=\ell\,D_{\mathrm{height}} F[v_i]
\]
all \(M\) values vanish here. Their differentials with respect to a finite block of the random linear coefficients have rank \(M\), since that block includes the supports in the list of all the \(v_i\) and each column is scaled by \(\chi(b)r_j\ne0\). The \(J_i\) are smooth in \((a_J,b,z,\ell)\). On the open set of rank \(M\) their zero set has codimension \(M\). Its projection into the block again has measure zero by the choice of \(M\). This projection covers the indicated failures even without imposing \(F=0\). Countably many finite rational tests and blocks cover all rank-deficient configurations.

For precision in the conditioning argument the containing events can be taken Borel in the product of all coefficient intervals. Exhaust the finite-dimensional variables \(b,z,\ell\) by countably many compact chart pieces. Exhaust the open admissibility, exterior-point, positive-cutoff and nonzero-minor loci by closed subsets in the product of the compact coefficient cube and each compact parameter piece. For example take points at distance at least \(1/n\) from the relative complement of each open locus. Intersect with the closed zero equations inside that locus and project the compact subsets onto the coefficient cube. This gives a countable union of compact sets for each elementary incidence. Fubini now applies directly. Endpoints of any of the finite coefficient blocks have measure zero. Countably many choices of axes and rational line bases show almost surely, for all \(b,k,d\) under consideration, that the own exterior contains no open smooth zero sheet: such a sheet has a graph over one of the Cartesian planes, with \(m\) distinct rational bases in its open projection.

**The competing body.** Fix any such realized \(D\) and an arbitrary original \(B\) at the chosen experiment. If \(B\) protrudes outside \(\bar D\), a path in \(G_D\) from an interior point of \(B\cap G_D\) to infinity has a last contact with \(\bar B\) in \(G_D\). In a small smooth wall chart the fluid side is connected and meets the unbounded common fluid. The true equality from Rellich on that common component would force a whole zero patch of \(U_D\) there. Regular openness deals with a putative difference involving only a material boundary. Hence an equal-data competitor must be contained in \(D\). In the nested touching case the coincident outward normals at an exposed contact give agreement on a connected wall by the enclosed Pharos contact theorem, so the original bodies agree. In the remaining case \(\bar B\subset D\) with positive clearance. Its true total \(U_B\) is analytic across the entire chosen wall disk of \(D\) and vanishes there, by accessibility from \(G_D\). The conormal cannot vanish on any whole open piece by unique continuation. At some regular point in \(Y_2\) a real quadrature of \(U_B\) cuts out the wall as an analytic graph, contrary to (2). No equality was continued through a bounded joint-fluid component.

For the Borel superset assertion at a single base, include displacements with a simultaneous exact zero of the line test for any rational bases, on exhaustions of compact \(k,d,t\) sets and open chart/exterior conditions with positive margin. Projection over a compact parameter set of a closed set is closed, even for a noncompact displacement space; the open-domain restrictions can be exhausted by distance to their complements in the product. Include also displacements whose resulting graph obeys \(|\partial_1^n g(y_i)|\le C L^n n!\) for every \(n\) at one of the chosen centers, for some positive integers \(C,L\); here \(g\) denotes the resulting height. These are Borel. The arguments above exclude this whole superset with probability one at every fixed additive translation (take \(\chi=1\)). This proves the stated measure property. The probability of avoiding an uncountable intersection of translated exceptional sets was never used.

For the relative assertion choose a smooth cutoff positive in the interior and zero on the parameter boundary; take \(f=0\) and the support neighborhood of \(\mu\) small enough for every perturbed member to stay in the common chart. Compactness of the parameter family allows this choice. Smooth norms on any fixed finite list on the whole family can be made arbitrarily small because the parameter derivatives only introduce fixed derivatives of the cutoff. Within a convex shape-chart neighborhood, interpolate between endpoint heights and apply the relative assertion to the interval. Such charts may use a smooth transverse direction on the reference wall agreeing with the fixed Cartesian vertical on a smaller disk; this choice makes the local height addition exactly (1). Any smooth ambient isotopy is covered by finitely many such neighborhoods after subdivision of its parameter interval. In each overlap choose a universally identifiable intermediate shape, possible by the single-base assertion with arbitrarily small support neighborhood. Connect the successive endpoints within their convex charts by the just proved relative paths and use smooth time changes flat at each join. The intermediate vertices are themselves universally identifiable. This proves the path conclusion. For the robustness assertion take \(\chi=1,\ f=0\). A common arbitrarily small displacement whose every admissible member is universally identifiable defeats the proposed persistence, even if any parameter in the entire compact family could be chosen.

The earlier Baire-category theorem for a single wall supplied the derivative calculation and the exposed comparison. Its statement alone gives neither a common perturbation of a continuum of backgrounds nor a compact measure working for every translate. An exact pair at an exceptional shape would be consistent with all the conclusions here. The unrestricted conjecture remains open.





# Supporting full proof simultaneous-all-planes-generic.md

# A residual set of smooth obstacles identifiable for every frequency and every single plane direction at once

## Statement

In each smooth ambient-isotopy class of original three-dimensional CB materials there is a single residual subset \(\mathcal R\) with the following property. For every \(A\in\mathcal R\), **every** \(k>0\), **every** \(d\in S^2\), and **every** original CB competitor \(B\), equality of the full complex far field for just \(p=e^{ikd\cdot x}\) at that prescribed pair \((k,d)\) implies \(B=A\). The material, complete compact one-sided embedded wall and own exterior are connected; the allowed topology and the competitor's geometry are unrestricted. In fact \(\mathcal R\) is residual when only one arbitrarily prescribed open wall patch is allowed to move, in every sufficiently small \(C^\infty\) chart of such deformations. The residual set does not depend on \((k,d)\). In particular the set of smooth original bodies admitting a competitor at **at least one** frequency and direction is meagre in these localized charts. This does not decide its possible nonemptiness.

The full known earlier fixed-\((k,d)\) proof is smooth-generic-singletons.md. The proof below handles the uncountable parameter family by observations on four different parallel lines and an adjoint covector of a simultaneous four-point evaluation. Fixed-parameter residual sets by themselves cannot be intersected over this family.

## Proof

Use a Cartesian wall graph over a disk and let its graph displacements range in the Fréchet space of smooth real functions supported on a smaller closed disk inside that chart. Work in a small open neighborhood preserving the original embedding. At every base graph, smooth normal motions supported strictly inside the movable disk are available through an ordinary reparametrization. We use finite-dimensional straight normal graph families over each base before returning to this localized chart.

**Derivatives at four points.** For the moment fix \(k,d\) and four distinct points \(x_i\) in the true exterior of the base material. Write \(F=(U(x_i))_{i=1}^4\) for the eight-real-dimensional evaluation, using \(F\) in this proof for the point values. Write \(q=\partial_\nu U\) with material-outward normal, and \(P_i(y)=\partial_{\nu_y}G_D(x_i,y)\) for the outgoing Dirichlet Green function of the base exterior, with \((\Delta_y+k^2)G_D(x_i,y)=-\delta_{x_i}\). In straight normal graph coordinates, for any real normal control \(v\) supported in the movable open wall disk, the first and second derivatives are
\[
  DF_i[v]=-\int_\Gamma v q P_i,\qquad
  D^2 F_i[v,v]=\int_\Gamma P_i\,\{2v\Lambda(vq)+H v^2 q\}.
\]
Here \(\Lambda\) is the outgoing exterior Dirichlet-to-Neumann map, and \(H=\operatorname{div}\nu\). These identities follow by differentiating the actual zero trace on the moved wall, using \(\partial_\nu^2U=-Hq\) there, then applying the outgoing Poisson formula to the derivative fields. Dependence on the finite graph parameters, \((k,d)\) and fluid points away from the wall is smooth to every required order: pull the exterior weak problem back by a localized collar map and use smooth inversion of the uniquely solvable problem with the fixed outer sphere radiation operator (smooth in \(k>0\)), followed by interior and smooth wall regularity. Equivalently use combined-field layer equations on the smooth graphs.

Let \(l\) be a real unit covector on \(\mathbb C^4\), so that \(l(z)=\Re\sum c_i z_i\), and put \(P=\sum c_i P_i\). If \(lDF\) vanishes on all available controls, then \(\Re(qP)=0\) on the movable disk. Neither \(q\) nor \(P\) vanishes throughout an open subdisk: continuation of zero Cauchy data would contradict the genuine plane at infinity, respectively the nonzero pole at a point \(x_i\) with \(c_i\ne0\). The exterior with these finitely many points removed is connected. In a smaller disk where \(q\ne0\), write \(q=u+i v_0=r e^{i\theta}\), \(P=i b\bar q\), with smooth real \(b,\theta\) and \(r>0\). The function \(b\) cannot be constant on any open subdisk, for that would give zero Cauchy data to \(\sum c_i G_D(x_i,\cdot)-i b\,\bar U\) there, conflicting with its nonremovable pole after continuation. The argument \(\theta\) cannot be constant on an open subdisk either: a real quadrature of \(U\) would have zero Cauchy data there, vanish throughout the exterior, and conflict with the two independent real phases of the unit incident plane at infinity. Thus \(db\ne0\) and \(d\theta\ne0\) occur together somewhere, since each defines an open dense subset of the disk.

The real symmetric Hessian \(lD^2F\) has infinite algebraic rank on the real control space. Here are the symbol details to cover possible rank loss at any of the joint observations. Its curvature term vanishes on the disk just used. Polarize \(2\Re\int v\,i b\bar q\,\Lambda(vq)\). The real part \(L\) of the kernel of \(\Lambda\) is real symmetric of order one with principal symbol \(-|\xi|\); the imaginary kernel is smoothing. Indeed the outgoing and incoming maps have the same local elliptic symbol, differ by the smooth radiation term, and bilinear Green reciprocity gives symmetry. With multiplication \(M\), the symmetric operator modulo smoothing is
\[
 M_{v_0}[[M_b,L],M_u]-M_u[[M_b,L],M_{v_0}].
\]
This follows directly by expanding the two real components and taking the symmetric part. At a point in a geodesic wall frame, its order-minus-one symbol up to a fixed sign is
\[
    r^2|\xi|^{-1}\,db(\tau)\,d\theta(\tau),
\]
where \(\tau\) is a unit tangent orthogonal to \(\xi^\sharp\). This uses the second \(\xi\) derivative of the norm and \(u\,dv_0-v_0\,du=r^2d\theta\). Choose \(\tau\) for which both factors are nonzero and localize on both sides by cutoffs. A real symmetric finite-rank operator sending smooth controls to smooth functions would have smooth finite-sum kernel, by choosing a real orthonormal basis of its finite-dimensional smooth range and moving the operator to each basis vector. It cannot have this nonzero symbol. Thus the form has infinite rank. In particular, for each given integer \(M\) there are \(M\) smooth real controls, all available, on whose span its matrix is nonsingular. One can choose a nonzero-square vector and then continue in its orthogonal complement for this bilinear form, since removing finitely many dimensions leaves infinite rank. This proof works for each annihilating \(l\), even if the first differential has many missing real directions. The fixed-observation Hessian computation used here was independently checked in generic-review-01; no conclusion about an eight-dimensional evaluation is needed from that earlier result.

**A uniform avoidance property.** Fix a Cartesian axis \(e\) and four distinct rational transverse bases \(b_i\in e^\perp\) in its standard coordinates. Take \(x_i=b_i+t_i e\). The variables \(z=(k,d,t_1,\ldots,t_4)\) have dimension seven. Work initially over any compact family of such configurations at the base with \(k>0\) and all \(x_i\) staying in its exterior a positive distance from the body. Ambient parameter neighborhoods may be taken open in \((0,\infty)\times S^2\times\mathbb R^4\).

Include \(l\in S^7\) among the temporary variables. At any \((z,l)\) where \(lDF\) is nonzero, choose one control giving a nonzero evaluation. At any remaining \((z,l)\), choose \(M=15\) controls \(h_1,\ldots,h_{15}\) by the infinite-rank assertion. In a straight normal graph family with parameters \(a\) in the span of these and all subsequently chosen controls, use
\[
 J_i(a,z,l)=l\,D_aF(a,z)[h_i].
\]
At the base the fifteen-by-fifteen derivative matrix of these functions in the fifteen indicated control directions equals \(lD^2F[h_j,h_i]\) and is invertible. All the nonzero tests and minors persist on neighborhoods. Compactness in the fourteen variables \((z,l)\) permits finitely many choices. Use the span of all selected controls at once, of some finite dimension \(N\); enlarge it by available independent smooth controls if useful. Shrinking the parameter ball and the chosen neighborhoods ensures that the retained tests cover the compact configurations and their unit covectors throughout this ball. The base Hessians use the same straight normal graph in this combined parameterization. Ranks do not change on adding columns.

Where a nonsingular fifteen-row test was needed, the common zero locus of its \(J_i\) is smooth of codimension fifteen in the product of dimension \(N+14\). Its projection into the \(N\)-dimensional graph parameter space therefore has Lebesgue measure zero, using a countable smooth chart cover. Where a single nonzero test suffices, the corresponding \(l\) cannot annihilate the chosen family. Excluding the finitely many measure-zero projections precludes every annihilating covector at all configurations in the compact family. On the open subset of the product \((a,z)\) where \(D_aF\) has rank eight, \(F^{-1}(0)\) is smooth of dimension \(N+7-8=N-1\) if nonempty. Its projection into the parameters also has measure zero. Consequently arbitrarily small graph changes achieve \(F\ne0\) on the entire compact configuration family, meaning that these four fluid points are never all zeros for a single choice of \((k,d,t_1,\ldots,t_4)\) in it.

For the specified four bases and for integer \(j\ge1\) require this property when \(k\in[1/j,j]\), \(d\in S^2\), \(|t_i|\le j\), and \({\rm dist}(x_i,\bar D)\ge1/j\) at the currently tested body. This requirement is open by compactness and continuity under smooth shape convergence. It is dense by applying the preceding argument at each base to the enlarged compact with distances at least \(1/(2j)\) and choosing the deformation sufficiently small that the enlarged base compact includes all the configurations that must be tested at the new body. Empty compacts cause no difficulty. Intersect these open dense sets for the three axes, all ordered quadruples of distinct rational bases in the corresponding planes, and all integers \(j\). This is one residual set in the localized smooth shape chart.

For such a body there is **no open smooth common zero sheet in its fluid for any \(k,d\)**. Indeed at a point of a hypothetical sheet choose a Cartesian axis transverse to it, project a small graph patch to the corresponding open transverse disk, and choose four distinct rational bases in this disk. Their four sheet points are at positive distance from the wall. A sufficiently large \(j\) contains all the physical parameters, heights and distances in the relevant compact test, a contradiction.

**Comparison with all original bodies.** A further residual condition makes a fixed smaller open disk of the allowed graph have no analytic open subpatch. At each one of a countable dense set of centers exclude for each \(m\in\mathbb N\) the closed set where \(|\partial_1^n q_{\rm graph}|\le m^{n+1}n!\) at that center for all \(n\). This set has empty interior: given a neighborhood controlling through order \(s\), change one derivative of order \(n>s\) by a sufficiently large fixed multiple of \((y_1-y_{1,0})^n/n!\) times a cutoff supported in a sufficiently small disk, keeping all \(C^s\) changes arbitrarily small. An analytic subpatch would give one of the excluded bounds at a center inside it. Intersect with the preceding residual set.

Fix any \(k,d\) and any matching legal \(B\). If \(B\) has a material point outside \(\bar D\), take a path through \(G_D\) from there to infinity. Its last contact with \(\bar B\) has a whole open patch of the smooth \(B\)-wall inside \(G_D\) with its fluid side in the unbounded common exterior. Rellich equality and the true Dirichlet trace force precisely the excluded zero sheet. Thus \(B\subset D\), using regular openness. If two such nested bodies touch, the material-outward normals agree at an exposed contact (the whole \(G_D\) is the unbounded common fluid). By the historical exposed-contact theorem, full proof git blob ea6128eca8aca5a3e794922fabfc5f129869ebbc, assertions 1–2, they coincide on a whole oriented connected boundary component, hence agree by the original connected-boundary and one-sided material conditions. Otherwise \(\bar B\Subset D\). In that case the \(B\)-field is analytic through the fixed nowhere-analytic-patch disk of the \(D\)-wall and vanishes there. Its normal derivative cannot vanish on that entire disk by zero Cauchy extension and unique continuation. At a point where it is nonzero, some real quadrature has nonzero normal derivative, and its analytic implicit zero graph agrees with the \(D\)-wall on an open subdisk. This contradicts the residual disk condition. Thus \(B=D\), simultaneously for all \(k,d\).

The compact-test density uses controls in a prescribed subpatch at each base, so also applies in ordinary full smooth shape charts. Such shape spaces are second countable locally modeled by smooth graphs on compact surfaces (equivalently use separability and countable charts of smooth embeddings modulo graph reparametrization). The local residual conclusion therefore gives the claimed residual property in each full ambient-isotopy class.

# Supporting full proof smooth-generic-singletons.md

# Regular fluid zeros for a generic deformation of a prescribed wall patch

## Statement

Fix \(k>0,d\in S^2\) and the coefficient-one incident field \(p=e^{ikd\cdot x}\). For a bounded nonempty connected open sound-soft material \(D\) in \(\mathbb R^3\), assume its complete boundary is a compact connected one-sided embedded \(C^\infty\) surface and its exterior \(G_D=\mathbb R^3\setminus\bar D\) is connected. Write \(U_D=p+s_D\) for its actual Dirichlet total field, with \(s_D\) outgoing. Compare obstacles by the complete complex far field \(s_D(r\omega)=e^{ikr}F_D(\omega)/(4\pi r)+O(r^{-2})\). A competitor always satisfies all these conditions, of arbitrary topology.

At any such material choose any nonempty prescribed open patch on its wall. Inside it take a Cartesian graph chart \(z=q(y)\) over a disk in \(\mathbb R^2\), and a smaller closed disk \(K\) with nonempty interior compactly inside the graph chart. Vary \(q\) by functions in the Fréchet space \(C^\infty_K\) of smooth real functions supported in \(K\), taking any sufficiently small open chart neighborhood to keep the bodies embedded and isotopic. Outside the chart the bodies agree. The same assertions about residual sets hold in the full smooth shape space in each ambient-isotopy class.

1. For a residual subset of these materials, \(U_D:G_D\longrightarrow\mathbb C\simeq\mathbb R^2\) is transverse to zero throughout the open fluid. Thus its complex zero set is empty or a relatively closed smooth curve submanifold, and its nonzero fluid is path connected and unbounded.
2. For a residual subset of the same localized chart the resulting obstacle \(D\) is uniquely determined among **all** legal CB competitors by \(F_D\). In particular one can make the prescribed localized modification arbitrarily small in the smooth shape topology and keep the full ambient-isotopy type. The known original material itself is arbitrary. This statement concerns the generic changed material and does not decide its exceptional cases.

The geometric input to part 2 is the following established implication of the original-pair exposed-contact theorem (Pharos e069ec44db95bf21, §§2–8). If \(B,D\) are two distinct equal-data legal CB materials with \(B\subset D\), then \(\bar B\Subset D\). This implication is an explicit premise for part 2. In part 1 we use the usual outgoing exterior Dirichlet Green function, smooth shape differentiation, and the principal symbol of the exterior Dirichlet-to-Neumann operator. The actual point-source Hessian, its rank on the first-derivative kernel, and the finite-dimensional singular-parameter argument are proved below.

## Proof

### 1. A single fluid point as an observation

Fix a base body in the chart, an exterior point \(x\), and a nonempty relatively open wall disk \(\Xi\) compactly inside the movable patch. All controls \(h\) in this section are real and smooth with compact support in \(\Xi\). Use normal graphs over this base, extended to an ambient isotopy in a collar disjoint from \(x\). Smooth normal graphs supported compactly inside the interior of \(K\) are also localized graph changes in the prescribed Cartesian chart after reparametrizing. Let \(g=\partial_\nu U_D\), with \(\nu\) pointing into the fluid. Write \(P_x(y)=\partial_{\nu_y}G_D(x,y)\) for the outgoing Dirichlet Green function with \(L_yG_D(x,y)=-\delta_x\), \(L=\Delta+k^2\). The Poisson formula for outgoing fields with boundary value \(f\) is \(v(x)=\int_{\Gamma}P_x(y)f(y)\,dS_y\). It follows by bilinear Green's identity with the two outgoing far-sphere terms canceling. Near this wall \(G_D(x,\cdot)\) is smooth, zero on the wall and homogeneous. Neither \(g\) nor \(P_x\) can vanish on an open part of the wall. Zero Cauchy data imply zero in a fluid neighborhood by extending by zero across the smooth wall and using interior unique continuation, then throughout the connected fluid away from \(x\). This would contradict the unit incident term, respectively the point-source singularity. Removing one point from the connected three-dimensional fluid preserves connectivity.

In any finite-dimensional smooth family of such graphs, evaluation and its spatial derivatives are jointly smooth in parameters and in fluid points on compact sets staying away from the wall. One justification is to pull the outgoing variational problem on a large ball back by a smooth compactly supported collar diffeomorphism. The outer radiation operator is fixed, the weak form and plane load are smooth in parameters as bounded operators, and invertibility persists by the inverse-operator identity and uniqueness of the outgoing Dirichlet problem. Smooth elliptic estimates in a smaller fixed wall collar and on fluid compact sets give the differentiated boundary and point values to each finite order. For fluid points beyond the outer ball use the fixed spherical representation.

Let \(\Lambda\) be the full exterior outgoing Dirichlet-to-Neumann map. Differentiating \(U_t(y+t h(y)\nu(y))=0\) in a straight normal graph, the first Eulerian derivative \(w\) has trace \(-hg\). The second has trace \(2h\Lambda(hg)+Hh^2g\), where \(H=\operatorname{div}\nu\); here \(\partial_\nu^2U_D=-Hg\) follows by the equation and zero trace. Both derivatives are outgoing. Consequently, with \(T(h)=\partial_t U_t(x)|_0\),
\[
 T(h)=-\int_\Gamma h gP_x,\qquad
 D^2 U(x)[h,h]=\int_\Gamma P_x\{2h\Lambda(hg)+Hh^2g\}.
 \tag{1}
\]
The product \(gP_x\) is not identically zero on \(\Xi\), by the preceding open-set statements and continuity. The point-evaluation differential on the available controls has real rank at least one.

### 2. Infinite second-order rank at rank-one evaluation

Suppose \(T\) has rank one, and let \(l(z)=\operatorname{Re}(cz)\), \(c\ne0\), annihilate its range. Then \(\operatorname{Re}(cgP_x)=0\) throughout \(\Xi\). Take any disk in \(\Xi\) where \(g\ne0\), and write
\[
  g=u+iv=R e^{i\theta},\qquad cP_x=i b\bar g ,
\]
with \(b,\theta\) smooth and real in a sufficiently small disk. Neither \(b\) nor \(\theta\) is constant on any open subdisk. Constancy of \(b=b_0\) would give zero Cauchy data there to \(cG_D(x,\cdot)-i b_0\overline{U_D}\), in conflict with its nonremovable singularity at \(x\). Constancy of \(\theta=\theta_0\) would give zero Cauchy data to the real solution \(\operatorname{Im}(e^{-i\theta_0}U_D)\), whereas the fixed unit plane has both nonvanishing real phases at suitable points going to infinity and the scattered field decays. The sets \(db\ne0\) and \(d\theta\ne0\) are therefore both open dense in this disk and meet.

For controls in this disk the curvature term in (1) pairs to zero under \(l\). The remaining real symmetric quadratic form is
\[
  l(D^2 U(x)[h,h])=2\operatorname{Re}\int h\,i b\bar g\,\Lambda(hg).
 \tag{2}
\]
We verify that its polarized operator has infinite rank on real test functions. Write \(\Lambda=R_0+iI_0\) for its real and imaginary kernel parts. Bilinear Green symmetry makes these operators real symmetric. The exterior Helmholtz DtN on a smooth wall is classical of order one, with principal symbol \(-|\xi|\) for the indicated normal. The imaginary part is smoothing: the incoming conjugate DtN and outgoing DtN have the same full local symbol since the local elliptic construction uses the same real equation; equivalently the imaginary boundary flux factors through the smooth boundary-to-far-field operator and its adjoint by the outgoing Green identity. The leading symbol follows by flattening, where the decaying elliptic mode has normal factor \(e^{-|\xi|t}\). The global radiation correction stays in (2).

Denote multiplication by \(M\). Modulo the terms containing the smoothing \(I_0\), direct expansion and symmetrization of (2) gives
\[
 M_v[M_b,R_0]M_u-M_u[M_b,R_0]M_v
 =M_v[[M_b,R_0],M_u]-M_u[[M_b,R_0],M_v].
 \tag{3}
\]
This retains the diagonal of the operator. The principal commutator symbol of \([A,M_f]\) is \(i^{-1}\partial_\xi a\cdot df\) when \(a\) is the leading symbol of \(A\). In a geodesic frame the order-minus-one symbol of (3) is
\[
 \frac{R^2}{|\xi|}\,db(\tau)\,d\theta(\tau),
 \tag{4}
\]
where \(\tau\) is a unit tangent vector perpendicular to \(\xi^\sharp\). This uses \(u\,dv-v\,du=R^2d\theta\) and \(\partial^2_\xi|\xi|=(I-\widehat\xi\otimes\widehat\xi)/|\xi|\). The two-dimensional tangent plane lets us choose \(\tau\) nonorthogonal to both nonzero gradients, giving a nonzero symbol after inserting a smooth cutoff around that point on both sides. These are the same local commutator identities as C067(E), now with the true point-source adjoint; no boundary \(L^2\) observation is identified with a delta distribution.

A properly localized symmetric pseudodifferential operator with the nonzero symbol (4) cannot have finite rank on smooth real test functions: finite rank would make its image spanned by smooth functions, and symmetry then gives a smooth finite-sum kernel (choose a real \(L^2\)-orthonormal basis of its image and move the operator to each basis vector). Such an operator has zero principal symbol. The same conclusion holds for the bilinear form restricted to \(\ker T\), since deleting a finite-codimension subspace can lower the algebraic rank by at most twice that codimension (choose a finite-dimensional complement and split into four blocks). In particular choose \(h_0\) with \(T(h_0)\ne0\) and four real controls \(h_1,\ldots,h_4\in\ker T\) for which the symmetric matrix \(l(D^2U(x)[h_i,h_j])_{i,j=1}^4\) is nonsingular. A symmetric form of infinite rank admits such a restriction by taking a vector of nonzero square and iterating on its orthogonal complement. All five controls can be localized within \(\Xi\), with \(h_1,\ldots,h_4\) in the smaller disk just used.

### 3. Removing deficient evaluation at every fluid point on a compact set

Consider any compact \(C\Subset G_D\). For \(x\in C\) with \(U_D(x)\ne0\), nearby evaluations stay nonzero. At a zero where \(T\) has rank two, choose two available controls with independent outputs; they retain this rank near the base point. At any other zero use the five controls of §2. Take real linear coordinates \((F_1,F_2)\) on the complex value with \(F_2=l(U)\), so that \(\partial_0 F_1\ne0\) and \(\partial_0F_2=0\) at the base. Here \(\partial_i\) denotes differentiation in the fixed graph direction \(h_i\). Define four real functions of graph parameters and the fluid point by
\[
  J_i=\partial_0F_1\,\partial_iF_2-\partial_0F_2\,\partial_iF_1,
  \qquad 1\le i\le4 .
 \tag{5}
\]
At the base all the \(\partial_iF_a\) with \(i\ge1\) vanish. Thus \((\partial_j J_i)_{i,j=1}^4=(\partial_0F_1)(l(D^2U[h_j,h_i]))_{i,j=1}^4\) is invertible. In particular the four \(J_i\) have independent parameter differentials in a neighborhood. Additional control parameters do not change these nonzero base minors.

Choose finitely many such spatial neighborhoods covering \(C\), retaining the indicated nonvanishing tests at parameter zero after shrinking to smaller neighborhoods with compact closures. Use a single finite-dimensional normal graph family with control space the span of all their directions (directional derivatives in fixed vectors suffice even if different neighborhoods selected dependent vectors). By continuity there is a parameter ball about zero where the corresponding nonvanishing and minor conditions persist on each smaller neighborhood. Denote its dimension by \(N\). If no controls were needed \(U_D\) is already nonzero throughout a neighborhood of \(C\).

In any neighborhood of the rank-one type the locus \(J_1=\cdots=J_4=0\) is smooth of codimension four in the product of the parameter ball and the three-dimensional fluid neighborhood. Its projection has Lebesgue measure zero in \(\mathbb R^N\) because its dimension is \(N-1\). A countable atlas of the locus suffices, with smooth projection on each chart. Whenever the parameter differential of \(U\) fails to have full real rank there, all four determinants must vanish. In the rank-two neighborhoods this rank failure is absent. On the open product subset where the evaluation parameter differential has rank two, \(U^{-1}(0)\) is a smooth manifold of dimension \(N+1\). Sard's theorem for its projection to parameters says that for almost every parameter the spatial evaluation is transverse to zero wherever the pair lies in this subset. Indeed regularity of the projection is equivalent to surjectivity of the spatial differential on this zero locus, as follows from the tangent equation \(D_tU\,\dot t+D_xU\,\dot x=0\). We can exclude the finitely many null sets from (5) and this Sard null set simultaneously. Arbitrarily small real graph parameters therefore achieve fluid transversality on \(C\). Evaluations refer to the actual fields for those complete bodies at the same incident plane.

### 4. Exhaustion, the wall germ, and the full comparison

For integer \(j\ge1\) require transversality on the compact set of points \(|x|\le j\) whose distance from the closed material is at least \(1/j\). This is an open requirement on smooth shapes: for a sequence converging to a good shape, any bad points have a subsequence converging to one in its indicated compact set, and fields and first spatial derivatives converge there. Density follows by §3 on the enlarged compact \(\{|x|\le j+1,\ \operatorname{dist}(x,\bar D)\ge1/(2j)\}\) at each base shape, and sufficiently small graphs so the enlarged set contains the required new compact. Each base has room for an arbitrary subdisk of controls in the prescribed movable patch. Thus the intersection of these open dense sets is residual. The Fréchet space \(C^\infty_K\) and its open subsets are Baire. The same open-density proof works in the full shape topology; its local normal-graph charts are Baire. Every exterior point belongs to one of the compact sets. The resulting zero set is relatively closed, smooth of codimension two or empty. Two points in its complement in the connected exterior can be joined by a compact smooth path perturbed relative to neighborhoods of its endpoints to be transverse to the zero set. The path then misses it by dimension. The plane normalization ensures nonzero fluid all the way to infinity.

Independently, on a fixed smaller disk compactly in \(\operatorname{int}K\), a residual set of graph functions has no analytic subpatch there. In Cartesian graph coordinates take a countable dense set of centers. For each center exclude all sets, indexed by positive integers \(m\), on which
\[
    |\partial_1^n q_{\rm actual}(\text{center})|\le m^{\,n+1}n!
       \quad\text{for all }n\ge0 .
\]
Each set is closed with empty interior. Given a neighborhood controlling finitely many derivatives through \(s\), choose \(n>s\), and add a bump \(A(y_1-y_{1,0})^n/n!\) times a cutoff equal to one near the center, supported on a sufficiently small disk. First choose \(A\) large enough to violate the \(n\)-th bound; by shrinking its support, the \(C^s\) change is then arbitrarily small. An analytic germ satisfies one of the bounds, so no open analytic subpatch survives on the chosen disk. In the full shape space the same local chart property gives a residual set with at least one such disk: the shape space is second countable (parametrize compact surfaces by smooth embeddings, with countably many surface types and local graph charts), hence it suffices to take a countable chart cover. The property of an analytic subpatch is independent of the graph coordinates since the graph projection is a local analytic linear projection in the ambient space.

Intersect this residual set with part 1. For any equal-data mate \(B\) let \(E\) be the unbounded common-fluid component. Rellich and unique continuation give \(U_B=U_D\) on \(E\). Every point of \(\partial E\) in \(G_D\) lies on \(\partial B\): it is approached from the common fluid and cannot belong to the open common fluid itself, where a small connected ball meeting \(E\) would lie in \(E\). Hence \(U_D=0\) on \(\partial E\cap G_D\). The connected set \(\{U_D\ne0\}\cap G_D\) meets \(E\) near infinity and cannot cross that boundary. If \(B\) contained any point of \(G_D\), its open intersection with \(G_D\) would contain a point where \(U_D\ne0\), which is impossible. Thus \(B\subset\bar D\) and indeed \(B\subset D\) by one-sided regular openness. The exposed-contact input now gives either equality or \(\bar B\Subset D\). In the latter case \(U_B\) is analytic on both sides of the chosen disk of \(\partial D\), and vanishes on the disk by equality in \(G_D\). Its normal derivative cannot vanish throughout the disk, by the same zero-Cauchy argument as in §1. At a nonzero normal derivative, a real or imaginary component has nonzero gradient and its analytic zero hypersurface agrees locally with the smooth disk, by the implicit function theorem. This contradicts the selected absence of an analytic subpatch. The competitor is therefore \(D\).

The argument permits changes in the datum along the local perturbation. It neither supplies a mate for an exceptional shape nor proves that an exceptional shape cannot have one.


# Supporting full proof 27_Pharos_original_NX_full.md

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
