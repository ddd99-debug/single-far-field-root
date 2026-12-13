# Integer tomography on complex null lines for arbitrary three-dimensional walls

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\), \(d\in S^2\), any original reference \(A\), **any** real unit normal \(n\) and \(h=\max_{\bar A}n\cdot x\). Use orthonormal coordinates \((w,y)\) along \(n\) and its two-plane, both complexified when needed. Let \(U^\pm\) denote the germs of \(U_A,\overline{U_A}\) from the real end, continued together. For \(s>h\), a real vector \(v\in n^\perp\) with \(|v|\le1\), and real \(y\in n^\perp\), take the two ordinary one-variable holomorphic functions
\[
                     U^\pm(s+\lambda,\ y+i\lambda v).
\]
Define \(N_{s,v}(y)\) to count their common zeros in \(\Re\lambda>0\), with minimum of the two zero orders at each, not counting zeros on the imaginary axis. We work up to planar measure zero, separately for each \(s,v\). For \(|v|=1\) the direction \(n+iv\) is complex isotropic. All functions used here are continuations of a single experiment.

For almost every level \(s>h\) the following hold.

* These integers are compactly supported, bounded almost everywhere for each \(v\). Their total mass is independent of \(v\), even for a single prescribed unit \(v\) compared with \(v=0\). For every unit planar \(b\), the marginal in \(b\cdot y\) agrees with the vertical one whenever \(b\cdot v=0\); at fixed \(b\cdot v\) it depends affinely on the remaining tilt component.
* The integers for \(v\) on **any open arc of the unit circle** at that level determine all the other integers for \(|v|\le1\), including the vertical count \(N_{s,0}\). More precisely there is a compact oriented integer one-cycle \(J_s\) in real coordinates \((t,y)\) of dimension three. It is the signed common-divisor link at \((s+it,y)\) defined in the proof. The integers are characterized by
\[
                \partial [N_{s,v}]=(\pi_v)_*J_s,\qquad
                      \pi_v(t,y)=y+tv,                                  \tag{1}
\]
where \([N]\) denotes integration over the oriented plane weighted by \(N\). This entire cycle is recovered from the open arc.
* For every realizer \(B\) of the original column, with no assumption on the mutual positions,
\[
 \left|\operatorname{proj}_{n^\perp}
      \big(B\cap\{x:n\cdot x>s\}\big)\right|
                   \le \int_{n^\perp}N_{s,v}(y)\,dy .                   \tag{2}
\]
The same bound holds for the projection of the union of these open caps over **all** realizers. For the vertical count, the projected caps are contained in its positive set modulo null sets. In particular vanishing of just one of these integral counts precludes every protrusion past this level.

Varying the level, the parity of the reconstructed vertical counts recovers all regular real zero sheets in \(\{w>h\}\) up to closure, as follows. On this real half-space form the almost-everywhere function \(P(s,y)=N_{s,0}(y)\bmod 2\) with values \(0,1\). Its distributional derivative has support exactly the relative closure of the regular common real hypersurface patches of the total there, where some real quadrature has nonzero gradient. In particular this closed set contains the exposed portions of every competitor wall in this half-space. This recovers the union of possible zero sheets there, not a choice of a particular realizer. Neither the reference support level nor the absence of a second wall is inferred from a second illumination.

## Proof

### 1. A compactness issue for the complex continuation

Use the convex tube
\[
       \mathcal T_h=\{(w,y):\Re w>h+|\Im y|\}.
\]
For every source point \(q\) on the reference wall, \(Q_q(Z)=(Z-q)\cdot(Z-q)\) is nonzero throughout this tube. Indeed the real points on a complex characteristic circle satisfy \(|\Re Z-q|=|\Im Z|\) and \((\Re Z-q)\cdot\Im Z=0\), so the normal coordinate of any of them differs from \(\Re w\) by at most \(|\Im y|\), including the real limiting case. Thus square roots from the real end are holomorphic on the tube, with a common continuous choice across the wall. The physical pair there is given by the actual Dirichlet conormal formula reproduced in the infinity lemma below. In particular the germ obtained from the complete complex column by the outgoing expansion, Rellich and continuation agrees with that formula.

Let \(\mathcal Z\) denote the common holomorphic divisor, with minimum multiplicities, and \(W\) its support. The support is relatively closed and pure of complex dimension two if nonempty. These assertions follow by local factorization of holomorphic germs, as does the fact that simultaneous zeros outside \(W\) are locally contained in a set of complex dimension at most one. For example after removing a local defining equation for the divisor the two remaining germs have no common factor. Neither original function vanishes identically by its real end. A global holomorphic defining function \(f\) with the prescribed orders exists on the convex tube by the classical second Cousin theorem on contractible Stein domains. Equivalently the calculations below use local defining functions; the change in \(d\arg f\) by a locally exact smooth differential does not affect the link.

For every \(s>h\) the set
\[
               W\cap\{\Re w\ge s+|\Im y|\}                              \tag{3}
\]
is compact. Here it is important to use actual hypersurface germs. For if \(Z_j\) escaped, the infinity lemma at the end gives along a subsequence, with \(M_j=|Z_j|\),
\[
             Z_j/M_j\to p,\quad p^2=0,\quad |p|=1,\qquad
        Z_j^2/(2M_j)\to p\cdot q_0
\]
for some real \(q_0\in\operatorname{conv}\bar A\). Thus \((Z_j-q_0)^2=o(M_j)\). The real and imaginary parts of \(Z_j-q_0\) have lengths comparable with \(M_j\) and asymptotically perpendicular unit directions. Their length difference is \(o(1)\) and the component of the real part parallel to the imaginary one is \(o(1)\). Project the real part orthogonally to the perpendicular plane and adjust its length to that of the imaginary part. The \(o(1)\) displacement thus obtained places \(q_0\), up to \(o(1)\), on the characteristic circle. But all those circles lie in \(\{n\cdot x\ge s\}\), whereas \(n\cdot q_0\le h\). This proves (3).

For fixed \(s,v\) the restrictions with \(\Re\lambda\ge0\) in the statement lie in the closed subtube in (3). A whole such complex ray cannot be in \(W\). Hence the divisor intersection count on each ray is finite, has compact support in \(y\), and is locally uniformly bounded including at the imaginary boundary: all intersections are in a compact range of \((\lambda,y)\), and near any limiting ray use finitely many small \(\lambda\)-disks about the zeros of the limiting restriction, with contours free of zeros, and the argument principle. These restrictions exist on a neighborhood of each compact portion of the closed half-plane. For almost every real base point the common zero count of the two actual functions equals the divisor count, since the nondivisorial residual sets project under
\((w,Y)\mapsto Y-i(w-s)v\)
into a planar null set on the real base. Indeed use countably many regular curve charts and singular points, projecting each holomorphic curve locally to a point or a holomorphic curve, using local parametrization at exceptional points. A complex curve in \(\mathbb C^2\) has area-zero intersection with the real two-plane by real analytic uniqueness on an open totally real set and the zero-set theorem. The possible residual sets inside \(W\) where the minimum order would increase are treated by the same argument. We may thus work with the divisor restriction throughout.

### 2. The cycle at a cut

Consider the vertical slice at \(\Re w=s\) with \(Y=y\) real. Its points on \(W\) form a compact set \(L_s\) in \((t,y)\), \(w=s+it\). For almost every \(s>h\) it consists of finitely many real analytic arcs up to subdivision and finitely many exceptional points, allowing an empty set or circles. At ordinary points distinct branches are separated, a reduced complex branch is smooth with \(w\) a holomorphic graph over \(Y\), and the map
\[
                     (t,y)\mapsto f_{\rm red}(s+it,y)
\]
has real rank two for its local reduced equation.

Here are details for these slicing facts. In the whole vertical tube with real \(Y\) the singular, crossing and critical-projection sets for the reduced hypersurface are locally contained in complex curves or points. Indeed no component can be vertical over the planar coordinates near this real slice: an open vertical fiber at real \(Y\) would continue to unbounded \(\Re w\), forbidden by (3). The same conclusion holds in a local chart at a vertical tangency since the fiber at that real point is isolated; use Weierstrass preparation in \(w\) and the discriminant of the reduced polynomial. Such exceptional sets meet the real-\(Y\) slice in real dimension at most one, by the curve projection argument and isolated fibers. On the remaining graph charts apply Sard's theorem to the real function \(\Re w(y)\). At a regular level its nonzero differential, together with \(i\,dt\) in the equation \(s+it-w(y)=0\), gives the asserted rank. The dimension-at-most-one exceptional sets give only isolated points or no points on a generic level by real analytic stratification and Sard. Compactness on each closed level band strictly above \(h\) gives the finiteness assertions using the local finiteness and finite arc decomposition of relatively compact subanalytic curves. All restrictions here are real analytic on a neighborhood of the relevant compact subsets. This slicing argument uses no tilt parameter.

Orient the three-space by \(dt\wedge dy_1\wedge dy_2\). On the ordinary arcs orient the link by **minus** the local complex winding orientation: for a positively oriented transverse disk the local intersection sign is minus the winding of the reduced function on its boundary. Include the divisor multiplicity. This defines \(J_s\) with locally finite, here finite, length and integer weights. More precisely for
\[
                \omega=(2\pi)^{-1}\Im(df/f)
\]
pulled back to the real three-space, the two-form distribution \(d\omega\) acts by minus integration over this link, pairing with test one-forms by wedge product. On the smooth parts this follows from the one-variable winding around a simple complex coordinate and the submersion theorem. There is no extra term at the exceptional points. In fact \(\omega\) is locally integrable and near any exceptional point its integral norm on balls of radius \(\epsilon\) is \(O(\epsilon^2)\). Choose three independent real directions in the slice for which the holomorphic line restriction of the local equation has finite order at that point (the slice is totally real). In each direction apply Weierstrass preparation with the two transverse variables as parameters. On real parallel lines the integrated absolute imaginary logarithmic derivative of each linear factor is at most \(\pi\), by the elementary integral of the Poisson kernel for each nonreal root, and zero off a real root. The unit contributes a bounded derivative. Integrating over transverse area proves the estimate, with a constant depending on the local preparation. Cutting out the points with cutoff derivatives of order \(1/\epsilon\) proves the claimed distributional identity. In particular this is a closed current, with the stated orientation even if local orientations must be added at singular crossings.

### 3. Tilt transport and inversion

For fixed \(v\) the boundary of each right half-plane has parametrization
\[
                 w=s+it,\qquad Y=y-tv .
\]
Thus points of the link go to the base by \(y=Y+tv\). The image has planar area zero. For bases off this image the divisor count is locally constant by the argument principle and compactness. To check its distributional derivative on any bounded base patch take a large right half-disk enclosing every intersection for the bases of the patch, with no zeros on the semicircular part or its ends. The positive boundary orientation traverses the imaginary part **downward**. Integrate the angular one-form of the restricted \(f\) along this contour to represent the count off the image. The boundary term on the straight segment is locally integrable in the base by the preceding estimate and change of coordinates \((t,y)\mapsto(t,y-tv)\). Differentiation as a distribution and Stokes in the contour variable give precisely (1). Explicitly in the coordinates \((t,y)\) on this segment write \(d\omega=\iota_{(b_t,b_1,b_2)}(dt\wedge dy_1\wedge dy_2)\) after the shear. Then
\[
                     \nabla_y N_{s,v}
                       =\int (b_2,-b_1)\,dt .
\]
This follows by differentiating minus the integral of \(\omega_t\), with the endpoint terms canceled by the smooth return contour, on which \(d\omega=0\). The oriented boundary of the weighted plane has vector components \((\partial_2 N,-\partial_1 N)\); the negative sign in the definition of \(J_s\) gives (1). No regularity of a projected curve or genericity of \(v\) was used.

To see the marginal assertion integrate against \(\varphi(b\cdot y)\) for a real unit \(b\). Choose unit \(c\) with \((b,c)\) positively oriented and use the one-form \(\Phi(b\cdot y)c\cdot dy\) where \(\Phi'=\varphi\). Pulling it back to the cycle gives
\[
 \int N_{s,v}(y)\varphi(b\cdot y)\,dy
   =\int_{J_s}\Phi(b\cdot y+t\,b\cdot v)
                              \big(c\cdot dy+(c\cdot v)dt\big).          \tag{4}
\]
All tests can be cut off outside the compact supports. This gives affine dependence on \(c\cdot v\) with \(b\cdot v\) fixed. Conjugating all complex coordinates sends the divisor to itself with the same multiplicities, since the two fields interchange. On the real slice this is \(t\mapsto-t\), reversing both the ambient and the target complex orientations and therefore preserving the oriented cycle. For \(b\cdot v=0\) the term containing \(dt\) in (4) integrates to zero by this reflection. This proves the marginal identity with the vertical count. Choosing \(b\perp v\) and \(\varphi=1\) proves mass independence.

For inversion, represent \(J_s\) by its three compact vector measures and take the Fourier transform with phase \(e^{-i(\sigma t+\xi\cdot y)}\). From the boundary in (1) we know
\[
               \widehat J_y(v\cdot\xi,\xi)
                             + v\,\widehat J_t(v\cdot\xi,\xi)
\]
for all real planar \(\xi\) and the observed unit tilts \(v\). For a nonempty open set of \((\sigma,\xi)\) two distinct tilts of the given arc satisfy \(v\cdot\xi=\sigma\): take \(\xi\) initially directed along the middle of a smaller arc and \(\sigma\) slightly below \(|\xi|\). Subtraction and then substitution determine all three components on this open set. Analyticity from compact support and Fourier uniqueness recover the whole cycle. Formula (1) then recovers every count since a compactly supported integrable function is determined by its distributional gradient. This is an exact-data assertion, with no stability claim.

### 4. Real walls and cap projections

For a realizer \(B\), let \(y\) be in the projection of its open cap above \(s\). The last point of \(\bar B\) on the real vertical ray upward from a cap point is on its complete wall strictly above the level. The ray beyond is in the unbounded common exterior. Hence \(U_A\) vanishes at that point by Rellich, continuation and the Dirichlet trace. The two vertical functions thus have a common zero there. The excluded null set for the reference's one-variable counts is independent of any choice of competitor, proving (2), including the union version.

On almost every real vertical line, all common zeros in \(\Re w>h\) agree in count with the common divisor intersections on each closed subtube and avoid the discriminant and singular projections, by exhaustion and the curve projection argument. Any such real intersection is locally on a holomorphic graph \(w=g(Y)\). If \(g\) is not real on an open real patch then the set of bases where it is real has area zero; omit these over countably many charts as well. Otherwise this is a genuine smooth common zero sheet. Its divisor multiplicity is one, for higher multiplicity would give zero Cauchy data on a real open patch. For almost every such base the total has nonzero gradient there, by the same Cauchy uniqueness and analyticity (omit the zero set of a nontrivial restricted derivative). All nonreal roots are paired by conjugation with equal multiplicities. It follows that the parity function is, up to null sets, the parity of the number of regular real sheet intersections strictly above the level. The count has measurable representatives jointly: locally on compact level bands one can use the divisor along vertical lines, with finite local Weierstrass root lists, or the countable graph charts off null sets. Formula (1) at good levels determines this same equivalence class by Fubini.

On the complement of the relative closure of the regular real sheet patches this parity is locally constant almost everywhere. Indeed in a small real box there, almost every base has no real intersection in the box, so parity is independent of height in that box. At its central base choose a height in the box avoiding real divisor points on this line, possible by discreteness. At that height the parity is locally constant in the base up to null sets: isolate any nonreal roots with that real part in conjugate disks disjoint from the real line, which only affect counts in pairs. All roots off the cutting line remain on their respective sides under small variations, by compactness and the argument principle. Thus the original parity is constant almost everywhere in a neighborhood of the center, as asserted.

Conversely on a regular real patch there are vertically transverse points in every relative open subset. If the vertical vector were tangent on a patch, vertical line segments would be zeros, contradicting continuation along a real ray to infinity. Near a transverse point take a small box where the zeros on the real side are precisely that one regular graph, by the implicit function theorem for a regular real component. On almost every base through a smaller box the parity differs by one below and above this graph. This precludes local almost-everywhere constancy and puts the patch in the support of the distributional derivative. The derivative vanishes on an open ball exactly when the function is almost everywhere constant there. Finally every exposed competitor patch beyond the reference support level is locally a zero patch in the true reference fluid, and the nonzero-gradient points are dense by Cauchy uniqueness. This proves the support assertion.

### Appendix. Compactness input at complex infinity

The following is the complete angular annulus argument of the native research manuscript, Proposition 256, with its physical hypotheses made explicit here. Write \(\Gamma=\partial A\), use material-outward conormal \(q=\partial_\nu U_A\), and take outgoing and incoming Green formulas on the real end. They follow by the compact surface representation of the scattered field and Green's identity replacing the incident layer. Continue them on continuous source-root choices. In the proof \(z\) denotes the full complex Cartesian vector, with bilinear square and Hermitian norm.


Use one actual complete wall \(\Gamma\) with its conormal \(q\), the prescribed unit plane, and both signed integral expressions of the preceding Green representation,
\[
 U^\pm(z)=e^{\pm ikd\cdot z}-
    \int_\Gamma q_\pm(y)\frac{e^{\pm ikr_y}}{4\pi r_y}\,dS_y,\qquad
 q_+=q,\quad q_-=\bar q,\quad r_y^2=(z-y)^2.
\]
Here \(v^2=v\cdot v\) is bilinear. At every point considered all squared distances are nonzero, with a common continuous choice of roots over \(\Gamma\). Allow either lift at each point independently. Suppose that at \(z_j\), \(|z_j|=R_j\to\infty\), the two holomorphic germs have a common nonunit divisor. Then
\[
        |z_j^2|=O(R_j),\qquad |d\cdot\Im z_j|=O(\sqrt{R_j}).
\]
For every converging subsequence \(z_j/R_j\to w,\ z_j^2/(2R_j)\to t\),
\[
            w^2=0,\quad |w|=1,\quad
            t\in\operatorname{conv}\{w\cdot y:y\in\Gamma\}.      \tag{1}
\]
There is no fixed characteristic plane and no exception at \(d\cdot w=0\). This is a hypersurface conclusion, not a bound of this strength for isolated simultaneous roots. 

#### Proof of the compactness input

Fix a real center \(c\). Translate coordinates by it and divide the two fields by their respective plane factors at \(c\). Put \(Y=y-c\) and \(z_j-c=r_j n_j,\ n_j^2=1\) when \((z_j-c)^2\ne0\). Let \(N=|n_j|\) using the ordinary Hermitian norm. We prove that along any subsequence on which \(|r_j|\to\infty\), \(N\to\infty\), and \(n_j/N\to m\),
\[
                   \limsup |r_j|/N\ \le\ 2\max_\Gamma |m\cdot Y|.             \tag{2}
\]
When \(N\) is bounded, escape with \(|r_j|\to\infty\) is impossible. Indeed at such points \(r_y=\pm(r_j+O(1))\) with a uniform sign by connectedness. The product of the two integral bounds is \(O(|r_j|^{-2})\) whereas the plane product is one.

Suppose (2) fails. Choose \(B>2\max|m\cdot Y|\) and \(\delta>0\) so that \(|r_j|>(1+\delta)BN\) along a subsequence. Throughout the following disk of angular vectors \(n(\zeta)\) we arrange
\[
 |n|\le K N,\quad 2\max|n\cdot Y|<(B-\epsilon)N,\quad
 d\cdot n-1=A\zeta,\quad |\zeta|\le 1+\eta,\quad 0<\eta<\delta,               \tag{3}
\]
with \(n_j\) attained in the unit disk, \(\sqrt N\le |A|\le 2N\) for large \(j\). Choose the sign of \(r_j,n_j\) so the given lift agrees with
\[
 r_y=r(1-2n\cdot Y/r+Y^2/r^2)^{1/2}
\]
at \((r_j,n_j)\) using the root near one. This is possible by the strict margin at \(n_j\), and changing sign leaves (2) unchanged, taking a further subsequence if necessary. The formula is then holomorphic on the whole disk for \(|r|\ge BN\), with a neighborhood margin. There \(|r_y|\asymp |r|\) and \(|r_y-r|\le K N\).

For (3) take \(d=e_3\) and write \(u=n_1+i n_2,\ v=n_1-i n_2,\ l=n_3\), with \(uv=1-l^2\). Interchange \(u,v\) so \(|u_j|\ge |v_j|\). Then \(|u_j|\gtrsim N\), since \(|l_j|^2\le1+|u_j|^2\). If \(|l_j-1|\ge\sqrt N\), put \(A=l_j-1\) and take
\[
       u=\zeta u_j,\qquad v=-(2+A\zeta)A/u_j,\qquad l=1+A\zeta .
\]
This is \(n(\zeta)=\zeta n_j+O(1)\) uniformly on the disk. Choose \(\eta\) sufficiently small for the margin. If \(|l_j-1|<\sqrt N\), take \(u=u_j,\ l=1+\sqrt N\zeta,\ v=(1-l^2)/u_j\). This gives \(n=n_j+O(\sqrt N)\) there. Thus (3) holds also in this case.

At every simultaneous root on this radial cylinder, removing the two factors \(e^{\pm ikr}\) gives
\[
                    |\Im g|\le K_0 N,\qquad |r|\le e^{K_0 N},
                    \qquad g=r A\zeta .                                      \tag{4}
\]
Indeed \(k|\Im g|+\log |r|\le K N\) by the individual bounds and the two opposite signs. A fiber over fixed \(\zeta\) therefore contains no whole radial component. The common divisor at the marked point restricts to a common curve there. Its local defining function cannot pull back identically to zero on an open disk times a radial neighborhood, by the same bound and radial continuation. Use the union of the one-dimensional components of the simultaneous zero set on this cylinder. It is locally closed as an analytic set, including through branch points, and the point belongs to it.

Write \(L=1+\eta,\ a=\exp(-(K_0+3)N)\), and \(D=(2K_0+2)N\). On every such curve above \(a\le|\zeta|\le L,\ |r|\ge BN\), compare the two harmonic functions
\[
  2\Re\exp\big((LBN|A|\pm g)/D\big)
       \quad\text{with}\quad \frac{\log(L/|\zeta|)}{\log(L/a)} .
\]
The first functions are positive by (4), at least one in value **each** on \(|r|=BN\) and on \(|\zeta|=a\) by (4) and \(|A|\le2N\). At the outer circle the comparator is zero. Both differences are nonnegative by the minimum principle, applied on the local curve normalizations. More explicitly a negative minimum is attained by compactness using (4) and the neighborhood margin. Constancy would propagate on a branch until a boundary is reached, since a nonconstant coordinate cannot have compact boundaryless image there.

At \(|\zeta|=1\) the comparator is bounded below by \(c_1/N\). Hence
\[
  |\Re g|\le LBN|A|+O(N\log N),\qquad
  |r|\le LBN+O(N\log N/|A|)=LBN+o(N).
\]
By the maximum modulus principle applied to \(r\), the last bound holds throughout the curve over the unit disk in \(|r|\ge BN\). The only other boundary is \(|r|=BN\), and an interior constant-radius branch projects openly to the base and must reach the boundary. This contradicts the marked root and proves (2).

If \(|z_j^2|/R_j\) were unbounded, use \(c=0\) along a subsequence with this ratio tending to infinity. The ratio is \(|r_j|/N\), contradicting (2) or the bounded angular case. Thus \(|z_j^2|\le K R_j\). Now all \(|r_y|=O(\sqrt{R_j})\) and \(\int_\Gamma |r_y|^{-1}dS\le K R_j^{-1/2}\). For the latter estimate, pass to a limiting normalized null vector \(w\). Its real and imaginary parts are nonzero independent vectors, so one real component of \((z_j-y)^2/R_j\) has a wall coordinate derivative bounded away from zero on each of finitely many small charts. Integration of the inverse square root of its absolute value proves the bound as in source 45. The larger incident modulus gives the stated bound on \(d\cdot\Im z_j\).

Finally for every fixed \(c\) with \(t-w\cdot c\ne0\), both radial and angular moduli diverge and the left side of (2) tends to \(2|t-w\cdot c|\). The angular limit is \(w\) times a unit scalar after extraction. Thus
\[
            |t-w\cdot c|\le\max_{\Gamma}|w\cdot y-w\cdot c|.
\]
This also holds trivially when the left side is zero. The complex numbers \(w\cdot c\) cover the plane. Intersecting these closed disks gives the convex hull, since a strictly separating line gives a separating disk with center sufficiently far along its inward normal. This proves (1).



