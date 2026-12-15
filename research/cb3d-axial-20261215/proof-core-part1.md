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

