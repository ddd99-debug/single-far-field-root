Run_id: 20261215T003301Z_afbbbf3b5396. Statement: In three dimensions fix any \(k>0\), unit \(d\), and the single incident wave \(p(x)=\exp(ikd\cdot x)\) of coefficient one. Each obstacle is a nonempty bounded connected open material with compact connected smooth embedded one-sided full boundary and connected own exterior. In that exterior its total \(U=p+s\) solves \((\Delta+k^2)U=0\), vanishes on the entire boundary and has Sommerfeld outgoing correction \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). Let \(A\) be invariant under all rotations about a line parallel to \(d\), and \(B\) any such legal obstacle, without a symmetry requirement. Write \((\rho,z)\) for meridian radius and height along this axis. Take the origin on the axis. Let \(E\) be the unbounded joint exterior, \(K=\mathbb R^3\setminus E\). Include all hidden common fluid in \(K\).

**Theorem.** For every \(R>0\) there is a number \(\eta=\eta(k,R)\in(0,1/4)\) with the following property. Suppose \(\bar A\subset B_R(0)\) and the two full complex far fields for this experiment agree. Then \(B\) has the same rotation symmetry. If \(A\ne B\), for every \(z_0\in\mathbb R\) and \(0<L\le R\),
\[
 \{\eta L<\rho<L,\ |z-z_0|<L\}\subset E
 \quad\Longrightarrow\quad
 \{0\le\rho<L,\ |z-z_0|\le L/2\}\subset E.                 \tag{1}
\]
All azimuths are included. There is no bound assumed on either true field near either wall. The assertion is uniform even as \(L\to0\), at arbitrary size parameter \(kR\). There is no hypothesis on accessibility of a limiting fluid, convergence or normalization of the unscaled fields, or existence of a limiting trace at the axis.

Thus an exposed axial projection of the filled pair into a cylindrical window with a sufficiently thin core and a completely clear surrounding annulus rules out a distinct match. In strict nesting \(K\) is just the closed outer material. In particular an outer body with such a projection has no strictly inner rival. The same exclusion applies to exposed crossings, using the actual \(K\) of the pair. The theorem does not assert uniqueness for all axial bodies.. Proof:
# A scale-independent exclusion for actual double walls under one axial plane wave

## Statement

In three dimensions fix any \(k>0\), unit \(d\), and the single incident wave \(p(x)=\exp(ikd\cdot x)\) of coefficient one. Each obstacle is a nonempty bounded connected open material with compact connected smooth embedded one-sided full boundary and connected own exterior. In that exterior its total \(U=p+s\) solves \((\Delta+k^2)U=0\), vanishes on the entire boundary and has Sommerfeld outgoing correction \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). Let \(A\) be invariant under all rotations about a line parallel to \(d\), and \(B\) any such legal obstacle, without a symmetry requirement. Write \((\rho,z)\) for meridian radius and height along this axis. Take the origin on the axis. Let \(E\) be the unbounded joint exterior, \(K=\mathbb R^3\setminus E\). Include all hidden common fluid in \(K\).

**Theorem.** For every \(R>0\) there is a number \(\eta=\eta(k,R)\in(0,1/4)\) with the following property. Suppose \(\bar A\subset B_R(0)\) and the two full complex far fields for this experiment agree. Then \(B\) has the same rotation symmetry. If \(A\ne B\), for every \(z_0\in\mathbb R\) and \(0<L\le R\),
\[
 \{\eta L<\rho<L,\ |z-z_0|<L\}\subset E
 \quad\Longrightarrow\quad
 \{0\le\rho<L,\ |z-z_0|\le L/2\}\subset E.                 \tag{1}
\]
All azimuths are included. There is no bound assumed on either true field near either wall. The assertion is uniform even as \(L\to0\), at arbitrary size parameter \(kR\). There is no hypothesis on accessibility of a limiting fluid, convergence or normalization of the unscaled fields, or existence of a limiting trace at the axis.

Thus an exposed axial projection of the filled pair into a cylindrical window with a sufficiently thin core and a completely clear surrounding annulus rules out a distinct match. In strict nesting \(K\) is just the closed outer material. In particular an outer body with such a projection has no strictly inner rival. The same exclusion applies to exposed crossings, using the actual \(K\) of the pair. The theorem does not assert uniqueness for all axial bodies.

## Proof

We give the dependency arguments here. Identifiers refer to the manuscripts in ddd99-debug/single-far-field-root at c6c6416a2a35d112d3bf56412c0e37d8910d69b1. We adapt the contact argument of R27, the true exterior and planar estimates of R2467 and the two separate gradient flows of R2470. The main additional steps are homogeneous doubling even in a trapped limit, a short line potential with a small global residual, a bound on radial segments up to the first material, and a local energy estimate on faces. They remove the free-side hypothesis in R2470 and permit shrinking windows.

### 1. Physical entrance

Translate and rotate coordinates so \(p=e^{ikz}\), removing a common constant phase if necessary, which is restored in the physical fields. Rellich uniqueness and continuation give equality on \(E\). The generator of rotations kills \(U_A\) by forward uniqueness. It commutes with Helmholtz, hence kills \(U_B\) in the whole connected exterior of \(B\) by continuation from \(E\). At the wall this means tangency wherever the normal derivative is nonzero. These points are dense by zero extension across a zero Cauchy patch and unique continuation, since the field cannot vanish near infinity. The full wall is invariant under the flow of the tangent field, hence so is its bounded material side. This uses no orbit of new incident directions. A real quadrature of a total is nontrivial for every nonzero phase multiplier by the plane at infinity. It satisfies
\[
 u_{\rho\rho}+\rho^{-1}u_\rho+u_{zz}+k^2u=0
\]
off the axis and is smooth in the three Cartesian variables at every free axis point.

Here are details ensuring that every simultaneous exposed contact of distinct bodies is transverse. Each real quadrature has finite order on its own smooth wall. In boundary normal coordinates reflect oddly across the zero trace, and reflect the block diagonal divergence coefficients and the bounded potential evenly. The reflected function is a weak solution by cancellation of conormal terms. The leading matrix is symmetric uniformly elliptic and Lipschitz locally. We use the classical strong unique continuation theorem in the form of [Armstrong and Silvestre, Proposition 2.1](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2011/0018/0005/MRL-2011-0018-0005-a009.pdf#page=3). A weak local \(H^1\) solution of a divergence equation with such a matrix and bounded first and zeroth order terms on a connected open set, vanishing to infinite order at an interior point, is identically zero. Flat smooth boundary jets would give precisely that infinite order after reflection. This contradicts continuation in the own exterior.

At a tangent contact take Cartesian coordinates \(y,w\) with one fluid above \(w=a(y)\), the other graph \(w=b(y)\), both functions vanishing to second order or higher. If on an open set accumulating at zero \(b>a\) and the first total vanishes at \(w=b(y)\), then for the real part of the first total the function
\[
 \int_0^1 u_w(y,a(y)+t(b(y)-a(y)))\,dt
\]
vanishes there. Use a smooth extension just for Taylor expansion. Its jets at zero must vanish by continuity. But if the leading field term is \(P_m\), the degree \(m-1\) term in this integral is \(\partial_w P_m(y,0)\). The nonzero harmonic homogeneous \(P_m\) vanishes on the tangent plane and cannot also have zero normal derivative there, by polynomial Cauchy uniqueness. With like normals the local common exterior above both graphs is connected and lies in \(E\) at an exposed contact. Thus any strict ordering accumulating there gives the contradiction, exchanging labels as needed. With opposite normals the projection of local \(E\) gives the offending open set since each incident open vertical fiber between the graphs belongs to \(E\). Like-normal exposed contacts therefore have local coincidence with common fluid side in \(E\). The set of such contacts is open and closed in each complete wall by continuity of the normals and this same local conclusion. Nonempty coincidence forces equality of both walls and materials.

Transverse exposed contacts form a compact smooth one-manifold for distinct bodies. In a transverse chart the entire common exterior quadrant is connected and incident to \(E\). Thus the exposed set is open locally in the intersection, and it is closed by the preceding exclusion. By rotation these contacts are finitely many off-axis circles, since at the axis smooth invariant walls have horizontal tangent plane. In particular the exceptional meridian points are finite. No condition is imposed at hidden intersections.

The closures must meet. Otherwise the joint exterior is connected by detouring around each solid in a disjoint connected outer collar (use paths transverse to the smooth walls). The two fields would glue on their open cover of space, giving an entire outgoing correction, necessarily zero, contrary to the traces. If there is no exposed intersection, each wall meeting \(\partial E\) is entirely exposed. Indeed that portion is closed and relatively open by a free chart off the other closed solid. At least one wall is exposed. Its own connected exterior then contains \(E\) with no further relative boundary unless the other wall is exposed too. In the latter case the whole walls are disjoint and each avoids the other closed material. Connectedness of each material, with its collar near the wall, would make the closures disjoint. Hence just one is exposed, \(E\) equals its own exterior, and the other closure lies strictly inside. If there are exposed intersections, a transverse quadrant gives actual material overlap. In both cases the material union is connected and open.

### 2. Uniform estimates and homogeneous doubling

The appendix proves the two estimates from R2467 needed below. In particular on the far end \(|s|+|\partial_zs|+|\partial_z^2s|\le C/|x|\) uniformly for housed axial obstacles at the given \(k\). A rival is housed uniformly too. At a point of maximal radius on a rival beyond a sufficiently large sphere the outward ray lies in \(E\), so the reference total, of modulus at least \(1/2\) there, could not vanish at that point. From now on both solids and \(K\) lie in a common fixed ball.

Choose a large fixed meridian box \(0<\rho<P,\ z_-<z<z_+\) containing this ball with ample margin, with \(\cos(kz_\pm)=1\). On the horizontal ends \(\Re U_j>0\). On the outer vertical segment the number of strict sign intervals for
\[
                    \sigma\Re U_j-c,\qquad \sigma=\pm1
\]
is bounded uniformly for every real constant \(c\). Indeed the cosine with an arbitrarily small fixed \(C^2\) perturbation has on a fixed finite partition either first or second derivative separated from zero, so Rolle's theorem applies. For either sign and \(c\ge0\) on the horizontal ends we only need the following convention. For superlevels of \(-\Re U_j\) use the stated ends, and for superlevels of \(+\Re U_j\) use ends with \(\cos(kz_\pm)=-1\) instead. For unshifted sign counts the original ends suffice. All boxes fit in a fixed larger one. Each sign interval on a cut can be incident to only one component having nonzero contact there.

For \(u=a\Re U_j\), \(a>0\) arbitrary, there is a uniform constant for every free meridian disk of radius \(b\) with closure in the fixed interior region of the box,
\[
             \sup_{D_{b/2}}|u|\le C\sup_{D_{b/4}}|u|.             \tag{2}
\]
We only need disks away from the axis. Unlike the inhomogeneous estimate of R2467 there is no term for the distant field. If the ratio diverges, let \(M(r)\) be the maximum modulus on concentric circles and maximize \(M(r)(b-r)^l\), \(0\le r\le b\), with \(l\to\infty\) so slowly that comparison with the half disk forces \(r_*>b/4\). With \(h_*=(b-r_*)/l\) this gives (A1) in the appendix with \(\epsilon=-1\). Every fixed multiple of \(h_*\) is available near the maximum, and \(h_*/r_*\to0\). By the appendix there are arbitrarily many alternating attachments to a slightly smaller circle. For their sign components outside that circle in the box, those meeting a strict sign interval at a box cut have uniformly bounded number by the preceding paragraph, regardless of \(a\). On all others the box boundary values are zero at contacts, so (A3) and the volume bound in the appendix give a uniform count independent of the sample fraction. The planar noninterlacing argument there is a contradiction. This proves (2).

### 3. Reduction to a crossing and choice of normalization

Suppose (1) fails for a sequence \(\eta_n\downarrow0\) and distinct matching pairs. In the central half of the height range there is a point of \(K_n\) at radius \(\le\eta_n L_n\). Moving out at that height to the last point of \(K_n\) before the clear annulus gives a point on \(\partial E_n\), hence on at least one wall. There is an open material point at positive radius \(\le\eta_n L_n\) with height within \(0.55 L_n\) of the center.

The material union cannot be confined to \(\rho\le\eta_n L_n,\ |z-z_{0,n}|\le 0.9 L_n\) for infinitely many indices. Otherwise \(K_n\) is in the same closed cylinder by connectedness of its outside. For distinct solids one of the open sets \(G_j\setminus\bar E_n\) is nonempty, where \(G_j\) denotes the own exterior. Indeed one material has a point outside the other closure by one-sidedness. The real part of that other body's total is nontrivial on this bounded open set by continuation and vanishes continuously on its boundary, by the own trace or agreement from \(E_n\). Comparison on a sign component with the Newton potential of \(k^2\) times its supremum times the component indicator gives a fixed positive lower volume as in the appendix. The proposed cylinder volume tends to zero.

Connect the initial material point in the open union to a point outside that smaller cylinder by a path missing the axis, possible by small polygonal perturbation. Before reaching either end it cannot exit radially through the free annulus. It therefore crosses one of the height intervals with offsets \([0.6,0.8] L_n\) or \([-0.8,-0.6] L_n\) while \(0<\rho\le\eta_n L_n\). Take the subpath between the appropriate last and first hits. By subdivision and recentering we obtain windows with center height \(Z_n\), scale \(s_n=\tau L_n\) for some fixed sufficiently small \(\tau>0\), and coordinates
\[
        r=\rho/s_n,\qquad t=(z-Z_n)/s_n .
\]
The centers are uniformly bounded. We can take \(s_n\le s_{\max}\) as small as needed in terms of \(k,R\), with
\[
  e_n<r<2,\quad |t|<2\quad\text{in } E_n,\qquad e_n=\eta_n/\tau\to0,       \tag{3}
\]
and a continuous crossing in \(K_n\) between \(t=-1\) and \(1\) in \(0<r\le e_n\). Crossings persist on any shorter closed subinterval. Enlarge the box margins in Section 2 beforehand to contain all these windows.

Pass to \(s_n\to s_*\ge0\). Multiply the real part of both actual totals by the same \(a_n>0\) so the maximum absolute value on one fixed closed meridian disk compactly contained in \(0<r<2,\ |t|<2\) is one for the common field. Normalization is possible by unique continuation. Write \(u_j=a_n\Re U_j\), with common value \(u\) in \(E_n\), suppressing \(n\). This is solely a real test on the given experiment. By (2) in a finite chain of free disks on each compact set, the rescaled common fields are locally bounded on this punctured cylinder. One can start with any sufficiently small disk interior to the normalization disk, then step by less than a quarter of each available radius. Interior estimates for the rotationally invariant three-dimensional equation with wave number \(ks_n\) give, by diagonal extraction, a smooth local limit \(v\) on the punctured cylinder, nonzero by normalization, with wave number \(ks_*\), possibly zero. Nothing so far allows continuation to the axis.

### 4. A short line potential

In physical variables put \({\cal L}=\Delta_3+k^2\). Choose a smooth cutoff \(0\le\chi\le1\) of distance, equal to one up to \(b\), zero beyond \(2b\), where \(2kb<\pi/3\). Let \(H(x)\) be smooth about the center \((0,0,Z_n)\), equal to \(\cos(k(z-Z_n))\) within distance \(b\) and one outside \(2b\), using a smooth convex interpolation. With \(s=s_n,\ Z=Z_n\) use
\[
 h(x)=s H(x)+\tfrac12\int_{Z-3s}^{Z+3s}
          \chi(|x-y_\zeta|)\frac{\cos(k|x-y_\zeta|)}{|x-y_\zeta|}\,d\zeta,
 \qquad y_\zeta=(0,0,\zeta).
\]
Take \(s_{\max}<b/10\). Off the closed axial segment \(h\ge c s\), \(|{\cal L}h|\le C s\); in the window (3) and all the way to the punctured axis there, \({\cal L}h=0\). The singularity is logarithmic and \(h\to+\infty\) on approach to any point of the closed segment, including the endpoints by a one-sided integral. Outside a fixed compact set \(h=s\). On every fixed housing
\[
             \int h\,dx\le C s,                                        \tag{4}
\]
by integrating the locally integrable kernel first. In scaled variables, writing \(h_n(r,t)\) for the same function,
\[
 h_n=\log(1/r)+O(1),\qquad r\partial_r h_n\longrightarrow-1
             \quad(r\downarrow0)
\]
uniformly for \(|t|\le 3/2\) and all \(n\). Indeed the singular integral with cosine replaced by one is half the sum of \(\operatorname{arsinh}((3\pm t)/r)\). The difference kernel in scaled distance \(d'\) is \(O((ks)^2 d')\) with bounded first derivative. The potentials converge smoothly off the axis in this window as \(s\to s_*\), with the same logarithm in the limit. In particular for \(A_n=r h_n^2\) and \(0<q<1/2\),
\[
 \sup_{|t|\le 3/2}\int_0^q A_n^{-1}\,dr\le C/\log(1/q),\qquad
 \sup_{|t|\le 3/2}\int_0^q A_n\,dr\le C q^2(1+\log^2 q).                \tag{5}
\]
For either label set \(f_j=u_j/h\) in its own fluid and \(f=u/h\) in the common end. In scaled coordinates in the narrow window
\[
                    \operatorname{div}(A_n\nabla f_j)=0.              \tag{6}
\]
Here divergence, gradient and area are planar. Each individual \(f_j\) vanishes continuously on its own wall and tends to zero on the axis of this window by smooth boundedness for that individual experiment.

The following two estimates are in physical space.

* For any \(T>0\), either label and either sign \(\sigma\), the number of components of \(\{\sigma f_j>T\}\) in its positive-radius meridian fluid cut by the box of Section 2, which contain a point with \(\sigma f_j\ge2T\), is bounded independently of \(n,a_n,T\). Use the indicated choice of ends for that sign, with \(h=s\) on the cuts. Components incident to a positive cut interval of \(\sigma u_j-Th\) are counted there. Otherwise on the solid of rotation of the component \(w=\sigma u_j-Th\) is positive with zero boundary values, filling regular free axis points with positive values. The singular segment is avoided for each individual problem. If \(M=\sup w\), then \(M\ge cTs\) and
\[
    -\Delta_3 w=k^2w+T{\cal L}h\le k^2M+CTs.
\]
Newton comparison gives \(M\le C'(k^2 M+CTs)\mathrm{vol}^{2/3}\), a uniform lower volume. Filling axis points makes sense because a strictly positive neighborhood there is connected in the open meridian.
* Let \(D\) be any bounded meridian face with compact closure in the positive-radius own fluid and sufficiently small volume \(V\) of its solid of rotation. If \(\sigma f_j\le M_0\) on its boundary with \(M_0>0\), then \(\sigma f_j\le C M_0\) throughout it. Indeed apply the same comparison to the positive part of \(\sigma u_j-M_0h\) to obtain
\[
 \sup(\sigma u_j-M_0 h)_+
 \le C V^{2/3}(k^2\sup(\sigma u_j-M_0 h)_++C M_0s).
\]
Absorb the first term and divide by \(h\ge c s\). No estimate of the other sign is required.

### 5. Planar faces and a local energy bound

We spell out a planar device used three times. From ordered points on a vertical segment in a fixed box draw disjoint simple arms going left into the open half-plane of positive radius. They meet the segment only at their starts. Suppose their other ends are joined by an embedded finite tree disjoint from the segment and the arm interiors. Trim all unnecessary branches. In applications to an open component one may first join the endpoints by a polygonal tree in it. Truncate each arm at its first contact with this compact tree, subdivide there and trim. The arms then attach at distinct points, even if some original endpoints have been lost. A tree in a closed smooth material can also be made by taking short disjoint inward segments and joining their inner ends in its open connected positive-radius section, then extracting a finite tree. This section is connected by paths avoiding the axis.

For consecutive retained starts the two arms, intervening vertical interval and tree path give a Jordan curve. The sides adjacent to their intervals from the left are pairwise disjoint on the sphere. In fact all other starts are on the opposite side of each curve by a detour just to the right of the segment. A remaining branch of the tree with arms cannot enter the selected side since it would have to end at a further start or form a cycle. The selected sides are faces of the graph and distinct intervals have their left neighborhoods on opposite sides of the first curve. Discard at most one unbounded side. The others lie in the box and at positive radius since the graph is compact there. In applications with the whole graph in an own fluid, the projection of the closed own material is connected and misses the graph, so it can meet at most one selected face. Discard that face. By starting with enough arms we get a remaining face of arbitrarily small fixed upper volume of rotation, since the total available physical volume is bounded. Its closure then lies in the own fluid. When the tree is in the material we instead allow material inside a face, and use the zero wall value.

Here is the estimate on a small fluid face used below. In scaled variables let the vertical starts lie at \(r=q\le1/2\), \(|t|<1\), with the two selected starts separated by at least a fixed \(\delta>0\). Suppose both selected arms stay within \(o(1)\) in height of their respective starts (or are horizontal). Let \(g=\pm f_j/T\), \(T>0\), satisfy
\[
 |g|\le 1/2,\quad |A_n\partial_r g|\le C\quad\text{on the vertical interval},\qquad
 g>1\quad\text{on the tree},\qquad g\ge-C\quad\text{on both arms}.   \tag{7}
\]
Constants can be uniform along a subsequence. The second face estimate gives \(g\ge-C'\) throughout. In the central portion of the interval, take the part of the face immediately left of the segment up to radius zero, meaning its intersection with \(0<r<q\) and those central heights. Set \(w=(1-g)_+\) on this intersection and zero elsewhere in that strip. Its only internal face boundary there is tree where \(w\) vanishes. For each individual index the face stays off the axis. With a height cutoff \(\psi\) supported in the middle two thirds and one in the middle third, \(|\psi'|\le C/\delta\), integration of (6) against \(\psi^2 w\) gives
\[
 \int \psi^2 A_n|\nabla w|^2\,dr\,dt
 \ \le\ 2\int_{r=q}\psi^2 w |A_n\partial_r g|\,dt+
         4\int A_n w^2|\psi'|^2\,dr\,dt\le C_\delta .              \tag{8}
\]
The test is supported away from the arms and vanishes near the tree, so the vertical line is the only boundary term. This also follows by the Sobolev chain rule and exhaustion. The last estimate uses (5) and the lower bound for \(g\). On every middle-third ray \(w(q,t)\ge1/2\). Consequently \(q\to0\) is impossible by radial Cauchy–Schwarz from zero and (5). Even for fixed \(q\), it is impossible that for each fixed sufficiently small \(0<l<q\) one eventually has \(w(l,t)\ge1/2\) on all those rays. Indeed (8) would be bounded below by a fixed positive multiple of \(\delta\log(1/l)\), by integrating from zero to \(l\). This local estimate does not require control along a return arc of a level in the remote parts of the face.

### 6. Regularity across a subinterval is forced

We work with just the first obstacle. For each of a large fixed finite number of distinct heights \(t_i\in(-1,1)\), use the horizontal arm from \(q=1/2\) to the left up to the first closed own material, or up to the axis if it comes first. All but the endpoint lie in the own fluid. The maximum of \(|f_1|\) on each arm is finite for each index. After subselection, for each marked height these maxima are either bounded or tend to infinity.

Only a uniformly bounded number can tend to infinity, independently of how many heights were marked. Otherwise choose \(T_n\to\infty\) so that on each of the diverging arms \(|f_1|\) reaches \(2T_n\). Truncate at the first such point. At the outer line the field and scaled first derivatives are bounded by local convergence in (3). By Section 4, for a sufficiently large group we have as many of these truncated arms as needed terminating with the same sign in one component of \(\{\sigma f_1>T_n\}\). Apply the tree construction there, retruncating as in Section 5, and choose a small fluid face. The constants deciding the required number of arms are independent of their separations. The minimum separation for the finite set chosen is positive.

Take \(g=\sigma f_1/T_n\). On the arms \(|g|\le2\), on the tree \(g>1\), and the outer data satisfy (7). At every fixed \(0<l<1/2\), the entire central slab \(l\le r\le1/2\) between the arms is eventually free and \(g\to0\) uniformly there by (3) and local convergence. It cannot meet the tree and is on the selected face side (away from the arms). Thus the fixed-\(q\) contradiction following (8) applies. This proves the asserted uniform count.

Start therefore with enough fixed heights to leave as many bounded arms as needed. On these \(|u_1|\le C h\) all along the arm with one constant after subselection. Either two reach the axis, or as many as needed end at positive radius on the closed material, passing to a subsequence to fix types. In the first case take the rectangle between the two arms and the axis, using the full rotated cylinder in space. In the second case use the material tree of Section 5 to select a bounded face between two consecutive starts with small physical volume. The arms are retained to first contact with the material. There is no need to remove material from the face except when solving in its fluid part. For the cylinder case its volume is small by taking \(s_{\max}\) small at the outset. The selected indices can be fixed by subselection. In either case the open strip
\[
              e_n<r<1/2,\qquad t_i<t<t_j
\]
is in the selected region, since the material tree cannot meet the strip and the strip is on the left side of the chosen vertical interval.

We need a better comparison here than \(O(h)\). Let \(x_i,x_j\) be the two physical axis points at the heights of these arms. On the rotated region's fluid boundary,
\[
      |u_1(x)|\le C\Psi(x),\qquad
      \Psi(x)=1+s/|x-x_i|+s/|x-x_j|.                              \tag{9}
\]
Indeed the logarithm along either arm is bounded by \(C(1+1/r)\), the outer segment is bounded and material traces are zero. In the full cylinder any interior free axis is filled and has no boundary condition. Both poles of \(\Psi\) are outside the open region or on its boundary. For the face case this follows from positive radius of its compact closure. For the fluid portion \(\Omega\) of volume at most \(V\), set \(M=\sup_\Omega|u_1|/\Psi\), finite for each index. Comparing both signs with the harmonic majorant in (9) plus the Newton potential of \(k^2|u_1|{\bf1}_\Omega\) gives
\[
 M\le C+C'k^2 M(V^{2/3}+s V^{1/3}).
\]
In fact \(\int_\Omega |x-y|^{-2}\,dy\le C V^{1/3}\) by splitting at radius \(V^{1/3}\), hence the mixed product of two inverse distances is controlled by Cauchy–Schwarz. Boundary poles can be excised and the radii taken to zero for each individual problem. Choose the fixed volume threshold to absorb the last term, possible since \(s\le s_{\max}\). Thus (9) holds inside with a uniform enlarged constant.

It follows that \(v\) is bounded in a punctured cylinder over a shorter open interval strictly between the two heights. It extends as a regular solution across the axis there. For detail, use a radial cutoff zero for \(r<\epsilon^2\), one for \(r>\epsilon\), linear in \(\log r\) between. Its gradient has squared three-dimensional integral \(O(1/|\log\epsilon|)\) on a bounded window. The local Caccioppoli inequality with this cutoff and a fixed compact cutoff gives locally finite gradient energy by boundedness. Testing the distributional first derivatives and the equation through the cutoff now removes the axis by Cauchy–Schwarz. Interior elliptic regularity yields the asserted smooth analytic solution. It is nontrivial there by connectedness of the original punctured cylinder and continuation. The axial trace cannot vanish identically on an interval. The even radial Taylor expansion of a smooth analytic rotational solution has coefficients satisfying
\[
                4(m+1)^2 v_{m+1}=-(\partial_t^2+(ks_*)^2)v_m .
\]
Identically zero \(v_0\) would kill all coefficients. We have thus proved the requisite axial regularity on a subinterval without assuming it.

### 7. The physical two-wall contradiction

Shrink to a fixed closed interval \(I\subset(-1,1)\) of positive length on which, reversing the common real sign if necessary, \(v(0,t)>0\). For fixed small \(q>0\) the scaled common functions and derivatives converge on that line. In the limit, as \(q\downarrow0\),
\[
       f(q,t)\to0,\qquad
       q(h_n\partial_r u-u\partial_r h_n)\ \longrightarrow\ v(0,t)
\]
in the iterated sense (first take the subsequential limit in \(n\), then \(q\downarrow0\)). This is uniform on \(I\) by Section 4 and regularity just proved. A diagonal subsequence gives \(q_n\downarrow0,\ e_n<q_n\) with
\[
           |f|\le 1/2,\qquad 0<c\le \lambda=A_n\partial_r f\le C       \tag{10}
\]
on \(r=q_n,\ t\in I\). The crossing in (3) persists inside \(0<r<q_n\) across \(I\).

We detail the two physical flows since an incorrect identification in a hidden fluid would change the problem. For each label separately, starting at \(y=(q_n,t)\), follow
\[
 \dot X=-\nabla f_j/|\nabla f_j|^2,\qquad f_j(X(\xi))=f(y)-\xi
\]
in its own open fluid inside \(Q_n=(0,q_n)\times\operatorname{int} I\). Stop at \(-3\), a critical point, the axis, an own wall or exit from the rectangle. By (10) entry is strict and return through the open right segment impossible. Up to stopping, trajectories of one label do not meet, by uniqueness and that entry condition. The flow map from \((t,\xi)\) has absolute Jacobian \(\lambda(y)/(A_n(X)|\nabla f_j(X)|^2)\), since (6) means the vector field preserves the area weight \(A_n|\nabla f_j|^2\) and the initial transverse factor is \(\partial_r f_j/|\nabla f_j|^2\). Cauchy–Schwarz in time (at most four units) and change of variables imply for scaled lengths
\[
              \int_I \lambda(y)\ell_j(t)^2\,dt
                  \le 4\iint_{Q_n}A_n^{-1}\,dr\,dt=o(1).            \tag{11}
\]
One may exhaust the open domain of smooth flow before stopping. Almost every path has finite length and therefore an endpoint, with continuation possible unless a stopping event occurs.

The set of entering parameters ending at an interior critical point is null. On small disks (6) gives a local stream function with gradient the quarter-turn of \(A_n\nabla f_j\), constant on these trajectories. Its critical values have measure zero by Sard. In a smooth flow chart at fixed time the derivative of that stream value in \(t\) has modulus \(\lambda(y)>0\) by the Jacobian. Use countably many disks and rational times on final portions to conclude. The same argument for a single value excludes termination at any prescribed interior point or prescribed smooth own wall point of positive radius. In the latter case integrate the stream form in a small flattened one-sided chart with continuous extension to the point. In particular discard the finitely many simultaneous exposed contacts for either label. These null sets can depend on \(n\).

On a fixed smaller interval, outside sets of length tending to zero, both lengths are uniformly \(o(1)\) by (10)–(11). Thus no horizontal end is reached. For every remaining start at least one label reaches \(-3\). Indeed the flows agree while in \(E_n\). A path going to the axis while staying in \(E_n\) up to the endpoint is impossible since a left-right crossing meets the given bottom-top crossing in \(K_n\) by planar separation. This holds for continuous crossings as well, by compact disjoint approximation by polygonal crossings if they missed. Any first departure before the target takes place on \(\partial E_n\), where the common trace is zero. Outside the discarded cases exactly one wall is present and the other label is in its open fluid. That trajectory continues past zero, after which its strictly negative value forbids an own wall or an axis endpoint. If no such departure occurs before the target, both flows reach the target. This is the step using a second genuine physical wall.

Select a sufficiently large but fixed number of mutually separated small height intervals in the smaller interval. In each choose a start satisfying the conclusions above. At \(-3\) we have, by Section 4 with \(T=1\), only a bounded number of components of \(\{-f_j>1\}\) available for the two labels together. The common sign reversal if used is handled by choosing the corresponding box ends. We get as many starts as required with one label and one component by pigeonholing. Join their endpoints by a tree in that component and truncate as in Section 5. The tree misses the selected vertical segment by (10). The arms are simple, disjoint, entirely in this label's own fluid and stay within \(o(1)\) of the respective starting heights. Keep a small bounded face free of that label's material.

For \(g=-f_j\) on this face all conditions of (7) hold by monotone descent along the arms and (10). Their initial separations have a fixed positive lower bound. But now \(q=q_n\to0\), contradicting (8). This proves (1).

Throughout the proof the only measured input was the prescribed coefficient-one plane. The real scaling estimates apply to its actual totals, without varying the incident data or requiring a continuation across an own wall. The argument excludes a stated class of actual pairs. For a general pair no such gap in the meridian projection of \(K\) has been proved.

### Appendix. Uniform far end and the local fast-change argument

The following proof is carried from R2470, Appendix, based on R2467, with a small-o typo corrected. It uses only the single housed rotational obstacle. The symbols in this appendix are local. In Section 2 the final planar count for the reverse application is modified as explained there.

#### Large nodal regions and planar order

Use meridian coordinates \((\rho,z)\), \(\rho\ge0\). A real amplitude \(f\) of fixed integer order \(m\) means that \(f(\rho,z)e^{im\phi}\) solves Helmholtz, is smooth across the free axis, and has zero trace on all material walls. Put \(f=0\) on the material. Off the axis in the fluid,
\[
            (\Delta_3+k^2)f=m^2\rho^{-2} f
\]
where \(f\) alone is interpreted as a rotationally invariant function. It vanishes at free axis points if \(m\ne0\). The same equation holds for its negative.

In a fixed bounded meridian region cut out by circles and the axis, take a connected component of \(\{\sigma f>0\}\), \(\sigma=\pm1\), in the region with \(\rho>0\). Suppose on all the artificial cuts bounding it \(\sigma f\le b\), \(b\ge0\), and its supremum \(M\) is positive and at least \(2b\). Its solid of rotation has volume at least \(c k^{-3}>0\), with \(c\) absolute. Indeed on that solid where \(\sigma f>b\), the function \(\sigma f-b\) has zero boundary values and \(-\Delta_3(\sigma f-b)\le k^2 M\). The free axis points with strict inequality \(\sigma f>b\) in the interior of the cuts are filled in when \(m=0\), since a positive neighborhood on the open meridian is connected there. Comparing with the Newton potential of \(k^2 M\) times the indicator of the solid gives \(M-b\le C k^2 M\,\mathrm{vol}^{2/3}\), by splitting the integral at radius \(\mathrm{vol}^{1/3}\). This maximum principle comparison only uses continuity up to the boundary. Distinct such components consume disjoint volumes, so their number in a fixed ball is bounded.

We use the following elementary planar observation. Suppose ordered points on a circle are attached by arcs of alternating strict signs to components on one side of the circle, with the attaching arcs in that same side except for their endpoints. No component of one sign can recur interlaced with a recurring component of the other sign. Joining two of the attachments inside one open connected component produces a crosscut, which separates the two other attachments by the Jordan curve theorem. For the exterior side use the sphere with infinity added. This works for a semicircle as well, with paths restricted to the meridian half-plane. If there are at most \(H\) components involved, there can be at most \(H^2\) consecutive disjoint pairs of signs \(+,-\), since no ordered pair of components can occur twice.

#### A local limit at a fast radial change

We give the scaling argument for the two uses below. In a free meridian annulus let \(M(r)=\sup|f|\) on the circle of radius \(r\) about a specified meridian center. Use the part of the circle in \(\rho\ge0\), even if its center is off the axis. Consider a sequence with \(m\) fixed, and points \(p\) of maximal modulus at radii \(r_*\) satisfying, in the scaled neighborhood described below,
\[
  |f(y)|/M(r_*)\ \le\
       (1+\epsilon(r(y)-r_*)/(a h))^{-a},\qquad
       a\longrightarrow\infty,\quad h\to0,\quad h/r_*\to0.          \tag{A1}
\]
Here \(\epsilon=1\) or \(-1\), \(M(r_*)>0\), and the annulus permits all fixed multiples of \(h\) about the maximizing point, after rotation into three dimensions. We always use (A1) where the base is positive. Flip sign to have \(f(p)>0\).

First let the distance of \(p\) to the axis divided by \(h\) tend to infinity. Rescale lengths by \(h\) about \(p\), and divide \(f\) by \(M(r_*)\). Use coordinates \(t\) in the direction of \(\epsilon\nabla r(p)\) and \(y\) in the meridian tangent direction. The meridian equation tends to the planar Laplace equation. The first order coefficient is \(O(h/\rho)\) and the order zero term \(k^2h^2-m^2h^2/\rho^2\) tends to zero locally smoothly. By (A1) and interior estimates a limit \(v\) is entire harmonic, with \(v(0,0)=1\) and \(|v(t,y)|\le e^{-t}\). Thus
\[
                          v=e^{-t}\cos y .                            \tag{A2}
\]
Indeed the bounded function \(e^t v\) satisfies \((\Delta-2\partial_t+1)e^t v=0\), where the operator acts on the whole product. Its distributional Fourier transform is supported on \(\xi_t=0,\ |\xi_y|=1\). A bounded function with that support is independent of \(t\) (test in the other variables and use the point-support theorem in one dimension). The resulting oscillator and the maximum at zero give (A2).

In the remaining case the distances to the axis in scaled units stay bounded after subselection. Place the scaled origin on the axis at the height of \(p\), and pass to limits \(\rho(p)/h\to s_0\) and \(-\epsilon\nabla r(p)\to(\alpha,\beta)\) in the meridian. We have \(\alpha\le0\): for \(\epsilon=1\) our center will be on the axis, and for \(\epsilon=-1\) the radial derivative with respect to \(\rho\) is at most \(\rho(p)/r_*\). Apply compactness in three dimensions to \(f e^{im\phi}/M(r_*)\), taking \(p\) at azimuth zero. With transverse radius \(s\) and scaled axial variable \(Z\), the nonzero entire harmonic limit satisfies
\[
                       |v|\le \exp(\alpha(s-s_0)+\beta Z).
\]
This follows by Taylor expansion of the meridian radius, whose scaled error on compact sets is \(O(h/r_*)\). If \(\alpha<0\), the bounded function \(e^{-\beta Z}v\) has Fourier transform supported on \(\xi_Z=0,\ |\xi_\perp|=|\beta|\) by its constant-coefficient equation (also when \(\beta=0\)). It is independent of \(Z\). Its exponential transverse decay then gives a continuous two-dimensional Fourier transform supported on a set of area zero, a contradiction. Thus \(\alpha=0,\ |\beta|=1\). With \(t=-\beta Z\) the same Fourier argument now gives
\[
      v=e^{-t}g(s)e^{im\phi},
            \qquad s=\text{scaled transverse radius}.
\]
Here \(g\) is real, solves \(g''+g'/s+(1-m^2/s^2)g=0\) for \(s>0\), and is nonzero somewhere. There are arbitrarily many alternating nonzero values at positive radii. In fact \(\sqrt{s}\,g\) satisfies the oscillator equation with coefficient \(1+(1/4-m^2)/s^2\ge1/2\) for large \(s\), so Sturm comparison and simplicity give the assertion.

In both cases pick as many alternating sample points as desired on the maximizing circle, using the indicated fixed scaled tangential displacements in (A2), or fixed positive transverse radii in the axial limit. The circle converges to the line \(t=0\) locally in this scaling, and the order can be taken along a single arc. Their absolute values are at least \(\eta M(r_*)\) for some fixed \(\eta>0\) after the number of samples is fixed. Choose a fixed \(T\) with \(e^{-T}<\eta/4\). Moving each sample radially from \(r_*\) to \(r_*+\epsilon T h\) stays of its strict sign by local convergence on these finitely many segments (in the axial limit the transverse radii change by \(o(1)\)). Yet everywhere on that last circle (A1) gives
\[
                            |f|<\tfrac12\eta M(r_*).                  \tag{A3}
\]
If the components containing these samples, cut at the last circle on the side containing the samples, are confined to a fixed housing and any other artificial boundaries also satisfy (A3), we have a contradiction. The volume estimate gives a fixed \(H\) **independent of \(\eta\)**, and the alternating radial attachments violate the planar observation. In uses with a second artificial boundary, its supremum divided by \(M(r_*)\) will tend to zero.

#### The true fields outside the housing

Write \(V_m=u_m(\rho,z)e^{im\phi}\) for the azimuthal projection of the total, \(P_m\) for the corresponding projection of the unit plane. Rotation invariance ensures that each \(V_m\) has zero full wall trace, \(V_m-P_m\) is outgoing, and each real quadrature of \(u_m\) is an amplitude as above. For smoothness across the axis this last assertion follows also by reflecting in a meridian plane and conjugating. We first show that for fixed \(m\), uniformly in all bodies and directions,
\[
                    \max_{|x|=S}|V_m(x)|\le C(m,S,k,R),\qquad S>R .   \tag{A4}
\]

Here are details on the fixed free sphere used below. On degree \(l\) the exterior outgoing Dirichlet-to-Neumann map \(\Lambda_S\) has multiplier \(H_l'(S)/H_l(S)\), with \(H_l(r)=h_l^{(1)}(kr)\). It has real part at most \(-1/S\) and modulus at most \((l+1)/S+k\). Indeed \(w=r^2|H_l(r)|^2\) is a polynomial in \(r^{-2}\) by the finite spherical Hankel formula ([DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6)), with constant \(k^{-2}\). From the equation for \(rH_l\),
\[
  w'''+4(k^2-L/r^2)w'+4Lw/r^3=0,\qquad L=l(l+1).
\]
Thus coefficients of \(r^{-2j}\) satisfy
\[
            a_{j+1}/a_j=(2j+1)(L-j(j+1))/(2k^2(j+1))\quad(j<l).
\]
This proves the real-part bounds by logarithmic differentiation, and \(\Im(H_l'/H_l)=1/(kw)\) follows by the conserved radial flux and the end asymptotic. The free exterior Dirichlet solution operator sends bounded \(L^2\) traces on the sphere to a precompact family on compact subsets strictly outside it, with every derivative, also for their far fields. Indeed the map to Neumann data is bounded from \(L^2\) to \(H^{-1}\) by the multipliers. The two Cauchy layers have smooth kernels away from the sphere and in the far pattern. Their scattered fields, with all fixed Cartesian derivatives, are bounded by \(C/r\) on \(|x|\ge S+\delta\) for each fixed \(\delta>0\).

If (A4) fails, normalize by a sequence of these maxima \(L_n\to\infty\). The incident projections divided by \(L_n\) tend locally smoothly to zero, and by the sphere estimates a subsequential limit outside is outgoing. On every larger sphere the flux \(\Im\int\bar V_m\partial_r V_m\) vanishes by Green's formula and the hard wall. The limit therefore vanishes by its outgoing flux and Rellich uniqueness. In particular, for fixed \(S<S'<S''\) the supremum on \(S'\le|x|\le S''\) is \(o(L_n)\) before division.

At a maximizing point on \(|x|=S\) choose a real quadrature \(f_n\) of \(u_m\) attaining \(L_n\) there. Use its maximum modulus \(M_n(r)\) on each meridian half-circle about the origin. Maximize
\[
                           M_n(r)(r-R)^{a_n},\qquad R\le r\le S'' .
\]
Here \(a_n\to\infty\) sufficiently slowly that the maximum cannot occur in \([S',S'']\), by comparison with \(r=S\). It is attained at \(r_*>R\). This is (A1) with \(\epsilon=1,\ h=(r_*-R)/a_n\), with room for every fixed scaled neighborhood. The cut (A3) encloses the samples in the fixed ball of radius \(S''\), with no other artificial boundary. The contradiction proves (A4).

For the axial incident plane only order zero occurs. Applying (A4) on a fixed free sphere and the free-sphere layer estimates beyond a slightly larger radius therefore gives exactly the uniform \(O(1/|x|)\) exterior estimates for the unscaled scattered field with two derivatives used above.


Use AGENTS.md to verify the above proof for the statement.