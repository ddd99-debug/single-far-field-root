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
