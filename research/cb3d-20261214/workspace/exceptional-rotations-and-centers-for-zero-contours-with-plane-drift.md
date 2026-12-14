# Exceptional rotations and centers for zero contours retaining the incident drift

## Statement

Use real orthonormal coordinates with the prescribed direction \(d=e_3\), write \(\pi Z=(Z_1,Z_2)\), and let the prescribed unit plane be \(p(Z)=e^{ikZ_3}\) for arbitrary \(k>0\). For an angle \(0<\phi<\pi\) put \(\sigma=e^{i\phi}\). Fix a countable collection of holomorphic functions on connected open subsets of \(\mathbb C^3\), none identically zero. They may include any number of local determinations of a wave.

Consider arbitrary nonempty bounded smooth open sets \(K\subset\mathbb R^3\) and smooth maps \(Z\) on their closed exteriors, smooth in local extension charts at the boundary. Suppose
\[
 J=D_Y Z,\qquad \det J\ne0,\qquad
 Z(Y)=c+\sigma Y\quad\text{outside a compact set},\qquad c\in\mathbb R^3 .
\]
Require on the closed exterior
\[
 b=\sigma^{-2}\det(J)J^{-1}e_3\in\mathbb R^3,\qquad
 A=\sigma^{-2}\det(J)J^{-1}J^{-t},\qquad -\Im A\succeq0 .              \tag{1}
\]
The last matrix is real symmetric and may be singular. Suppose every boundary point has a relative neighborhood in \(\partial K\) mapped into the zero set of some one function from the collection.

Then **at most countably many pairs \((\phi,\pi c)\)** admit any such \(K,Z\). For a fixed finite list of functions with a prescribed compact subset of the domain of each, the list of pairs is **finite** if at every boundary point the function for that neighborhood can be chosen with the image of the point in its prescribed compact subset. There is no bound required on the sizes of the parameter domains \(K\), or on the norms of the maps. There is no injectivity or graph condition on either projection \(\Re Z,\Im Z\), or even on \(Z\) itself.

The countable version applies to all holomorphic continuations of a fixed nonzero germ, in particular to the physical total from a fixed single plane at a bounded sound-soft obstacle, with outgoing Sommerfeld scattered field in the connected exterior. The plane preconditioning \(w=p^{-1}U\) gives (1) as a necessary condition for a current
\[
       -k^{-1}\Im(\bar w A\nabla_Y w)-C|w|^2
\]
to have nonnegative divergence on every local solution, where \(C\) is real and divergence free. A fixed finite compact choice of charts suffices for deformations staying in a small complex neighborhood of a compact real wall through which the total extends holomorphically. For example in a hypothetical strict nesting with equal complete complex far fields in the normalization \(e^{ikR}F/(4\pi R)\), the total of the smaller obstacle extends through the whole outer wall and vanishes there by exterior uniqueness. For deformations ending on its local complex zeros in this fixed neighborhood, even a sequence of positive angles tending to zero is impossible under (1).

This is a restriction on a proposed flux argument. It leaves possible exceptional parameters and currents with sign only on a specified solution. It does not assume or prove that a second physical zero wall produces any such contour. General single-plane uniqueness with connected material, complete smooth connected wall and connected own exterior remains open.

## Proof

### 1. The drift and a real time function

The divergence form after pulling back the equation \(\Delta w+2ik\partial_3w=0\) by \(Z\) is
\[
        \operatorname{div}(A\nabla w)+2ik b\cdot\nabla w=0
\]
by the chain rule and the divergence-free cofactor columns. For the displayed current the divergence is
\[
   -k^{-1}\Im(\nabla\bar w\cdot A\nabla w)
           +2\Re(\bar w(b-C)\cdot\nabla w).
\]
Arbitrary complex values and gradients can be realized at each point by local Helmholtz germs before division by \(p\), using the sine and cosine in each coordinate centered there. Division and pullback are invertible on these jets. First varying the value at fixed gradient gives \(b=C\), and varying the gradient gives the sign in (1).

Put \(s=\sigma^{-2}\det J\), so that \(Jb=s e_3\). We have
\[
       \Im(A^{-1})=- (A^{-1})^* (\Im A) A^{-1}\succeq0,\qquad
       b^t A^{-1} b = s .
\]
Here the Hermitian imaginary part agrees with entrywise imaginary part for a symmetric matrix, and \(b\) is real. Thus \(\Im s\ge0\). In particular \(b\) is nowhere zero and
\[
       D_b(\pi Z)=0,\qquad D_b Z_3=s .
\]
There is a smooth real function \(t\), equal to \(Y_3\) near infinity, with \(D_b t>0\) everywhere on the closed exterior. Indeed start with \(t_0=\Im Z_3/\sin\phi\). Its bad set \(\Im s=0\) is compact since \(s=\sigma\) near infinity. Add
\[
       \epsilon\chi\,(\Re s/|s|)\Re Z_3
\]
with a smooth compact cutoff \(\chi=1\) near that set. At each bad point the derivative of \(\Re s/|s|\) is zero and the added derivative along \(b\) equals \(\epsilon|s|\). Continuity on a compact neighborhood and strict positivity away from it give the claim for small positive \(\epsilon\). This construction allows \(s\) to take both positive and negative real values.

### 2. The rays arriving from infinity

The real vector field \(B=b/(D_b t)\) is \(e_3\) near infinity. Extend it smoothly across the compact missing region in real parameter space, without a condition on the extension. This can be done in local charts followed by a partition of unity. The extended field is complete. Choose \(T\) large so that \(K\), the part where the field differs from \(e_3\), and the exterior part where \(t\ne Y_3\) or \(Z\ne c+\sigma Y\) are all inside the ball of radius \(T-1\). Enlarge \(T\) so that \(|t|<T-1\) on the compact exterior part where the formulas at infinity can fail, and on \(\partial K\).

Write \(\Psi(y,u)\) for the extended flow for time \(u-T\) from \((y,T)\), with \(y\in\mathbb R^2\). This is a local real diffeomorphism at every finite parameter. The independent two initial plane directions and the field at \((y,T)\) are transported by an invertible flow derivative. Until first touching \(\partial K\) in descending \(u\),
\[
      t(\Psi(y,u))=u,\qquad \pi Z(\Psi(y,u))=\pi c+\sigma y .            \tag{2}
\]
In particular a first hit occurs strictly between \(-T\) and \(T\), if at all. A trajectory avoiding the boundary down to \(-T\) ends at \((y,-T)\) by the end formulas and (2), and thereafter escapes.

Let \(L\) be the set of \(y\)'s with a hit. It is compact, since all hits needed to detect membership occur in the finite flow box just described, and for large \(|y|\) the motion is entirely vertical. It has nonempty interior. Otherwise the avoiding labels are dense and \(\Psi(y,-T)=(y,-T)\) for every label by continuity. In addition the image of the closed flow box misses the open set \(K\), also by density. Take the parameter box to be \(\{|y|\le R,\ |u|\le T\}\) for \(R>T\). On its entire boundary \(\Psi\) is the identity, so every point of \(K\) is in its image by degree one. This is a contradiction. No assertion about bounded flow segments behind the first boundary is needed.

Choose any supporting direction \(n\) of unit length in the label plane and any maximizing label \(y_*\in L\) for \(n\cdot y\). At its first hit, say at \(u_*\), the vector \(B\) is tangent to \(\partial K\), since a transverse intersection persists for an open set of labels. The inverse flow chart takes a neighborhood of the hit in \(\partial K\) to a smooth surface whose projection to the label plane lies in \(L\), even for neighboring labels that hit earlier. The projection differential there has rank exactly one, since its kernel in the chart is vertical. Its image line must be perpendicular to \(n\). Consequently a single maximizing label can account for at most two opposite directions. By (2) and \(Jb=s e_3\), the boundary image through this hit has a nonzero vertical tangent in complex space at some point above
\[
                        \pi c+\sigma y_* .                            \tag{3}
\]

### 3. The possible critical values for a fixed holomorphic zero set

All points (3) for the prescribed family belong to a fixed countable union of points and images of compact subdisks of holomorphic curves in \(\mathbb C^2\). In the compact version one needs only finitely many. We detail this local claim to include repeated factors and singular points.

Work at a boundary image using the prescribed function there, and take a reduced equation for its zero hypersurface. Factor the germ into distinct irreducible factors \(H\). Points on intersections of two different factors lie in analytic sets of dimension at most one in \(\mathbb C^3\). At a point on just one factor the boundary neighborhood lies in \(H=0\) locally, so the vertical tangent gives \(\partial_3 H=0\). For each factor, either
\[
                   H=\partial_3 H=0
\]
defines a germ of dimension at most one, or \(H\) divides \(\partial_3 H\). In the latter case \(\partial_3 H=aH\) with \(a\) holomorphic, so removing a nonvanishing factor by integration in \(Z_3\) gives a nonzero equation in the two horizontal variables only. Its zeros in those variables form a plane curve germ. All these local assertions hold after shrinking the neighborhood. For analytic germs of dimension at most one take their finite curve parametrizations and isolated points, projecting the parametrizations by \(\pi\) when necessary. Shrink the neighborhood again so closed smaller parameter disks inside the holomorphy disks suffice. The analytic facts here are the local decomposition of hypersurfaces, dimension drop for a proper analytic subset of an irreducible germ, and the parametrization theorem for a curve germ. See J.-P. Demailly, [Complex Analytic and Differential Geometry, chapter II, §§2, 4 and 6](https://www.ime.usp.br/~cordaro/wp-content/uploads/2022/03/Jean-Pierre-Demailly-Complex-Analytic-and-Differential-Geometry-1.pdf#page=91). Equivalently the dimension drop in the two-equation case follows by taking a nonzero Weierstrass resultant in a common regular coordinate.

A countable subcover in each domain suffices. With prescribed compact sets, take a finite subcover of the zeros on each compact set. This proves the claim. For a single analytic germ and all its ordinary holomorphic continuations one may use countably many local functions. Indeed each continuation along a compact path can be described up to its terminal germ by finitely many overlapping balls from a countable rational basis, small enough for the successive determinations to be holomorphic throughout the balls. The first determination and the chain specify all the others by identity on overlaps. Include all such chains. This argument uses no agreement of different continuations.

### 4. The exceptional affine real planes

For \(a\in\mathbb R^2\) put \(P(a,\sigma)=a+\sigma\mathbb R^2\). A complex affine line in the preceding list meets this plane in at most a real affine line since the plane is totally real. In label coordinates all the resulting real lines and points can account for at most countably many supporting directions of \(L\). Indeed a single point accounts for at most two. On a line meeting \(L\), except for the two normal directions to the line, only the two extreme points of the compact intersection with \(L\) can be maximizing labels. Apply this to the fixed plane with \(a=\pi c\). Since every unit direction is tested, at least one parametrized disk whose image is not contained in a complex affine line must meet that plane in uncountably many distinct image points.

For each such disk, only finitely many pairs \((\phi,a)\) can give an uncountable intersection. Let \(f=(f_1,f_2)\) be the holomorphic map on a neighborhood of the closed parameter disk. The projective tangent
\[
                         [f'_1:f'_2]
\]
extends through derivative zeros by cancelling the common order. It is a nonconstant meromorphic direction map, since constant direction would give a line. The inverse of \(\mathbb {RP}^1\) in the compact disk is covered by finitely many compact real analytic arcs in the open parametrization domain, with each arc analytic past its ends. Indeed at each point over the real projective line use a real projective coordinate on the target with value zero there. In a local holomorphic coordinate on the source the resulting map is a positive integral power, so its real preimage is a finite union of line segments locally. Compactness gives the assertion.

In the preimage of \(P(a,\sigma)\) the isolated points are countable. At any accumulation point with nonzero derivative, the image complex tangent contains a nonzero vector in \(\sigma\mathbb R^2\), by taking limits of normalized differences. Thus the projective tangent is real there. The derivative zeros in the compact disk are finite. Uncountable intersection now forces one of the fixed real analytic parameter arcs to have its whole image in \(P(a,\sigma)\) by the real analytic identity theorem. Each arc image is nonconstant and determines at most one such pair. For different angles in the open half-turn the two plane directions intersect only at zero, so two different such planes have at most a single common point. For the same angle two different real translations give disjoint planes, since \(\mathbb R^2\cap\sigma\mathbb R^2=\{0\}\).

This proves the finite assertion disk by disk, and the countable assertion by the countable cover. On a real compact wall with a holomorphic field in a neighborhood, choose a finite covering by smaller open balls whose closures are in the holomorphy charts. Their union is the fixed neighborhood in the statement. In strict nesting the outer wall and its two-sided collar are away from the smaller material, so real analyticity of the Helmholtz solution supplies those charts. Equality of the complex columns gives equality on the connected exterior of the larger obstacle by Rellich uniqueness, and its Dirichlet trace gives the asserted zeros. This completes the proof.
