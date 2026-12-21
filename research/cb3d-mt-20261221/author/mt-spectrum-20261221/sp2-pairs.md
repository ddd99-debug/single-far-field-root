# Opposite remote plates, their complete feedback, and an upstream test

MT author proof. Use the same \(M,d,p,k=1\), physical Green kernel and normalized density space as in **sp2-crossing.md**. There are two results. The first excludes arbitrarily thin physical thickenings at any fixed separated plate geometry, whether a plate and its mirror coincide, cross or miss. The second exhibits a trial-independent, order-one return on the reflected plane for genuinely opposite, cofocused pairs at large distances, even when their normal offset is arbitrarily small and nonzero. The two arguments have different hypotheses.

## 1. A fixed finite arrangement, then positive thickness

Consider a fixed central solid (or none) and finitely many closed smooth convex planar disks in space, pairwise disjoint with positive separation. The plates are away from the central solid and its mirror. Take the true outgoing field of the central solid and the plates with the specified plane as input. For clarity, at a zero-thickness plate both faces carry the Dirichlet trace and the field belongs to \(H^1_{\rm loc}\) across the plate. Well-posedness and convergence from thin connected thickenings are proved variationally in **sp-screen.md** §6.

Take smooth positive thickenings converging to the plates. On each compact interior patch require two faces converging as graphs in \(C^\infty\) to that patch, as for thin ellipsoids away from their rims. Require the exterior convergence in **sp-screen.md** §6, for instance with thickenings containing the disks and regular connecting tree necks shrinking after thickness, and the corresponding reflected convergence. Permit smooth changes tending to zero with the same graph convergence and the same recovery and weak-limit test properties. Keep the resulting connected material and boundary legal, with the pair distinct. Assume access from the unbounded common fluid immediately on the two exterior sides of a reflected test patch wherever the original obstacle is absent. In the coincident limit case assume access above the higher of the two sheets on one tested side. Only an open patch is needed, avoiding the attaching curves. Below we specify the elementary access checks for the separated remote geometry.

If the collection of plates is not mirror-invariant, there is a relative open patch of a reflected plate disjoint from the original disks. Indeed a finite union of closed disks is the closure of its relative planar interiors. If every reflected disk were contained in the original union then reflection would give the reverse inclusion. At a missing point one can take a smaller interior patch avoiding all original disks and the connecting curves. Suppose there were true matches along a sequence of thickenings tending to zero. On both approaching faces of this patch the actual original exterior field vanishes by limiting from the common unbounded fluid. The original fields converge in smooth norms on a neighborhood of this patch by interior estimates. The limiting original field thus vanishes on the patch and its normal derivative also vanishes there. For the derivative just subtract the values on the two faces on each fixed normal line, divide by their positive separation, and use smooth convergence. The field is regular across the patch, so Cauchy uniqueness forces zero in the connected limiting fluid, impossible under the specified incident wave. This argument does not assume a nonzero lower bound on the thickness or on the rate of convergence.

If the limiting plate union is invariant, choose an interior patch of a common disk away from attachments and work on one exterior side. The original and mirrored limiting fields separately have zero trace there. Both limiting normal pressures are nonzero on a common smaller open patch, with absolute values bounded below after a further restriction. In fact each pressure is continuous and cannot vanish on any open subset by one-sided Cauchy uniqueness and the incident wave. The two open dense sets of nonzero values intersect. The same proof works with a fixed real phase. The physical positive-thickness fields and their normal pressures converge up to these faces, on their own fluid sides, with uniformly bounded Hessians. To see this without any global uniform reach, use the converging upper graph charts on a smaller patch, restrict each field to the exterior half-chart, and apply the smooth flat-boundary local estimates there. The uniform \(H^1\) bound of §6 and the homogeneous Dirichlet trace give all fixed higher bounds on smaller patches. Interior convergence identifies the limit. The approaching face on the other side of the material is never inside this chart's **fluid** half.

If the two positive-thickness sheets differ at some point of this smaller patch, the lower of the two physical fields is defined up to the higher graph there. It has two zeros on the same transversal segment at separation tending to zero. The first derivative at its own wall would be bounded by a constant times the separation by the Hessian estimate. The derivative is the pressure times a uniformly nonzero normal component. This contradicts the lower bound, irrespective of which sheet is higher or how often the order changes. If the sheets agree on that whole patch, the physical materials have an exposed common open patch. The connected-boundary case of **R8**, independently proved in **sp2-order.md** §§1–4 for exact data, forces equality of the two entire materials. Thus the stipulated distinct matches do not exist at all sufficiently small thicknesses. The argument is local to a common patch and does not require symmetry of the entire central receiver.

For remote pairs in disjoint enclosing balls separate from the center, each enclosing ball containing at most one original disk and one reflected disk, the indicated test patches are accessible under the standard thin ellipsoid and tree construction. If the two disks meet, their union is star-shaped about a common point and any exterior point can be joined to the outer sphere by a radial segment avoiding the union. If they are disjoint, the exterior of two disjoint compact convex sets is connected. For example detour a segment around their disjoint convex small parallel neighborhoods. Thus a point just to either side of a missing patch, or above a common patch, has a path outside the enclosing ball in the limiting common fluid. A short initial normal segment can be kept clear of all attachments and the remainder of the path can avoid the finite smooth connecting curves in three dimensions. Compactness along that remainder preserves a positive clearance at sufficiently small thickness. The initial normal segment remains accessible by the converging graph descriptions. This explains the exposure condition without any argument inside hidden fluid. This fixed-layout proof gives no joint threshold if all control geometries and separations vary as thickness tends to zero.

## 2. A large-distance case with the complete inverse bounded

Take fixed \(m\) disjoint elliptic plates \(c_i+hD_i\) of sizes comparable to \(h\), with uniformly controlled scaled ellipses as in **sp2-crossing.md**. Assume center distances from one another and from a fixed central receiver at the origin are comparable to \(h^2\). Let \(r_i=c_i/|c_i|\), with \(|r_i\cdot e_x|\) bounded below by a fixed positive number. Use the genuine focusing normals
\[
              n_i=\frac{d+r_i}{|d+r_i|},\qquad
              \mu_i=n_i\cdot d>0 .                                  \tag{M1}
\]
In particular \(\mu_i\) is uniformly separated from zero. Denote by \(T\) the isolated inverses composed with propagation as in §2 of **sp2-crossing.md**. We claim
\[
                  \|T^{m(m-1)+1}\|=o(1),\qquad
                  \|(I-T)^{-1}\|=O(1).                             \tag{M2}
\]
This includes collinear paths and illumination of one plate by the reflection from its opposite partner. The spectrum of one selected pair of transfer modes is not sufficient for this conclusion.

For a path of transfers to have nonvanishing norm along a subsequence, pass to limits of all scaled centers and normals. As in (P3), at each intermediate vertex the incoming and outgoing unit directions must have the same projection tangent to that limiting plate. At grazing incidence the intermediate normalized density is already \(o(1)\). The projected-direction condition therefore suffices as a necessary condition. Since the two directions have length one, they are either identical, or related by the orthogonal reflection with normal \(n_i\). Write the latter map as \(S_i\). By (M1),
\[
                              S_i d=-r_i,\qquad S_i r_i=-d .
\]

There can be no directed cycle of this type. Indeed remove all straight-through vertices from a closed limiting path. If all vertices are removed, a closed positive-length path in one direction is impossible. Otherwise one obtains a closed specular polygon with straight edges, with rotations of the indices understood cyclically. The remaining edges have positive lengths since the removed segments were all forward. On an edge \(i\to j\) with direction \(w\), one has \(w\cdot r_j\ge w\cdot r_i\) by convexity of Euclidean distance to zero. If \(v\) is the preceding edge direction and \(u\) the following one, the two endpoint reflection laws now give
\[
                        u\cdot d=-w\cdot r_j\le -w\cdot r_i=v\cdot d .
\]
Summation around the polygon forces equality everywhere. Equality in the radial inequality requires both endpoints on a common ray from zero. Indeed multiplying the difference by the length gives \((|c_i|+|c_j|)(1-r_i\cdot r_j)\) in the limiting scaled coordinates. Thus each edge is radial. Reflection of a radial direction at a vertex produces \(\pm d\), impossible for a radial edge at these off-axis centers. This proves the claim about cycles.

There are only \(m(m-1)\) directed edges. A path of length \(m(m-1)+1\) repeats a directed edge and hence would contain a closed cycle with the same incoming and outgoing matching condition at the junction. This is impossible, so at least one successive transfer pair has limit mismatch. The uniform \(o(1)\) two-step estimate of **sp2-crossing.md** §2 applies. Summing the finite list of paths proves (M2) using the finite geometric identity for the inverse. As in that note, a fixed central receiver contributes only \(O(h^{-2})\) in normalized operator norm, by its true bounded scattering inverse and the outgoing representation. Therefore the full physical densities including feedback satisfy \(\|f_i\|_*/h=O(1)\). We will need no asymptotic substitution for any of these densities.

## 3. An order-one observation even at a nonzero vanishing offset

Suppose the centers are paired by an involution \(i\mapsto\bar i\), with
\[
                           M c_{\bar i}-c_i=o(h^2).                \tag{M3}
\]
Both tilted normals in a pair are then nearly identical after reflection. Choose the pair containing a minimal \(d\cdot c_j\), and label its members \(i,\bar i\) so that
\[
                |c_i|+d\cdot c_i\ge |c_{\bar i}|+d\cdot c_{\bar i}.
\]
Suppose \(M c_{\bar i}\ne c_i\), even by an arbitrarily small amount. The exactly coincident case at fixed layout was covered in §1. Denote \(n=n_i,\ \mu=\mu_i,\ \tau=\Pi_n d,\ c=c_i\). The hyperplane at \(c\) with normal \(n\) supports the convex function \(X\mapsto |X|+d\cdot X\) in the sense that
\[
                          n\cdot(Mc_{\bar i}-c)<0 .
\]
Indeed the function has gradient \(|d+r_i|n\), is \(M\)-invariant and is no larger at the reflected center. Equality in the supporting inequality and equality of the two values would force the centers on the same ray with identical distance since the ray is not \(-d\). This would give exact coincidence.

Use the following parametrization of the reflected plate over \(n^\perp\), with scaled variable \(v\) and physical height \(t\):
\[
 X(v)=c+x_c+h v+n\,t(v),\qquad
 x_c=\Pi_n(Mc_{\bar i}-c),\quad
 t(v)=t_0+h b\cdot v,\quad t_0<0,\quad |b|=o(1).
\]
The last bound holds because \(Mn_{\bar i}-n_i=o(1)\). The projected scaled ellipse contains a fixed-radius disk about zero. Choose a smooth nonnegative \(\chi\) with integral one, uniform smooth bounds and support in this disk where
\[
                             t(v)\le t_0-c_*h|b|<0                \tag{M4}
\]
for some fixed \(c_*>0\). This is possible by taking a subdisk opposite the slope, or a concentric disk if \(b=0\). Then the full screen solution satisfies
\[
      \int \chi(v)e^{-id\cdot X(v)}
         (\partial_n+i\mu)U(X(v))\,dv=2i\mu+o(1).                  \tag{M5}
\]
In particular it cannot have zero Cauchy data everywhere on this patch. The derivative here is taken in free space along the original plane normal.

The incident term in (M5) is exactly \(2i\mu\). The central outgoing term is \(O(h^{-2})\) including its first derivative. From any different plate \(j\ne i\), propagation to the reflected patch has the form of (S5)'s receiver expansion, a carrier times a smooth bounded scaled envelope; this first-step bound requires only the density estimate in §2. More explicitly the direction is
\[
                 w_j=(Mc_{\bar i}-c_j)/|Mc_{\bar i}-c_j| .
\]
Derivatives \(\partial_n\) multiply the carrier by \(i n\cdot w_j\) and differentiate the envelope with a factor \(1/h\). Every limiting \(w_j\) has \(d\cdot w_j\le0\) by the choice of a minimal axial pair, (M3) and the order \(h^2\) center separations. If \(\Pi_n(w_j-d)\) has nonzero limit, integration by parts in \(v\) kills this term, since \(b=o(1)\). Otherwise its unit limiting direction has the same tangential projection as \(d\). It cannot equal \(d\), so the normal component tends to \(-\mu\) in the sense \(n\cdot w_j+\mu\to0\). The multiplier in (M5) kills that term. These arguments along convergent subsequences cover all other plates, including the partner \(\bar i\).

For the remaining plate \(i\) we give a direct calculation with its exact density \(f_i\). For \(t<0\) take the Fourier representation of the outgoing layer proved in **sp-screen.md** §2. The multiplier of \(\partial_n+i\mu\) is \(i(\mu-\gamma(\xi))\sigma(\xi)e^{-i\gamma(\xi)t}\). Here
\(\gamma(\xi)=\sqrt{1-|\xi|^2}\) in the propagating disk and \(i\sqrt{|\xi|^2-1}\) outside. Apart from constant phases the tested integral involves
\[
 J_h(\xi)=e^{i(\xi-\tau)\cdot x_c}
  \int \chi(v)\exp\{ih(\xi-\tau)\cdot v-i(\gamma(\xi)+\mu)t(v)\}\,dv .
\]
Cauchy–Schwarz bounds the own-plate contribution by
\[
        \|f_i\|_*
        \left(\int |\sigma|\,|\mu-\gamma|^2 |J_h|^2
                                    \,\frac{d\xi}{(2\pi)^2}\right)^{1/2}.     \tag{M6}
\]
For each fixed \(h\) the support lies strictly in \(t<0\), so the formula follows first for smooth densities and then by the norm bound below.

Inside the unit disk
\[
          |J_h|\le C_N(1+h|\xi-\tau-(\gamma+\mu)b|)^{-N}
\]
for every fixed integer \(N\). A small fixed neighborhood of \(\tau\) stays uniformly inside that disk since \(\mu\) is bounded below. There the map \(\xi\mapsto \xi-\tau-(\gamma+\mu)b\) is a small Lipschitz perturbation of translation. It is one-to-one with Jacobian bounded away from zero. Using it as variable \(\xi'\), one has
\(|\mu-\gamma(\xi)|\le C(|\xi'|+|b|)\). This neighborhood contributes \(O(h^{-2}(h^{-2}+|b|^2))\) to the integral in (M6). Off the neighborhood inside the disk, rapid decay suffices since \(|\sigma|\) is integrable there.

For the exterior frequencies put \(\gamma=i\kappa\). On the cutoff the factor \(\exp(\kappa t(v))\) and all its fixed derivatives in \(v\) are uniformly bounded by (M4), since every factor \(h\kappa |b|\) is absorbed by \(\exp(-c_*h\kappa|b|)\). Therefore
\[
                   |J_h|\le C_N(1+h|\xi-\tau-\mu b|)^{-N}.
\]
Here the distance is uniformly positive and grows linearly at infinity. The weight in (M6) has at most linear growth at infinity and integrable singularity at the unit circle. Thus the exterior contribution is smaller than any fixed inverse power. Together the integral is \(o(h^{-2})\), while \(\|f_i\|_*=O(h)\). This proves (M5), including offsets much smaller than a wavelength. In the exactly parallel shifted case \(b=0\), the cancellation at tangential frequency \(\tau\) is exact in the multiplier for every negative \(t_0\).

For each fixed sufficiently large configuration satisfying the displacement condition, a smaller reflected subpatch has a nonzero value of \((\partial_n+i\mu)U\) and positive clearance from all original plates. If both faces after arbitrarily thin positive thickening could carry the true zero values forced by matching, the limit would have zero Cauchy data there by §1. This contradicts (M5). An observation in (M5) is a necessary test on the *limiting* double-face solution, not an imposed derivative condition on a single Dirichlet face of a solid.

This quantitative statement allows the plate positions and offsets to vary in the specified scaled regime. It controls the zero-thickness test before choosing a sufficiently small positive thickness at each finite configuration. It does not provide a uniform comparison of errors for simultaneous limits in all parameters. In particular offsets through thick overlapping material, additional nearby scatterers at distances much smaller than the stated center separations, or geometric families without the prescribed focal normals are outside (M2)–(M5).
