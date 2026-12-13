# Pure incidence and the real-source barrier

These working calculations concern the remaining original-pair question. Their status is author-side.

## A distinction between the pure plane and its mixed countertests

Fix a smooth compact physical source \(\Gamma\), its outgoing layer \(s\), and the real transverse base \(b\in d^\perp\). Put \(z=b+\lambda d\). For \(|\lambda|\) large choose the downstream complex root
\[
 r_y=(\lambda-y\cdot d)
    \left(1+\frac{|b-\pi y|^2}{(\lambda-y\cdot d)^2}\right)^{1/2},
 \quad\hbox{with the square root tending to }1 .
\]
It agrees with the physical root on the large positive real ray. Uniformly in the compact source and locally uniformly in \(b\), both \(r_y-\lambda\) and \(\lambda/r_y\) are holomorphic in \(1/\lambda\) near zero. Hence \(e^{-ik\lambda}s(b+\lambda d)\) is holomorphic at axial complex infinity and vanishes there.

For a unit atom plus \(g\in L^1(S^2)\), the additional normalized incident contribution is the entire function of \(\lambda\)
\[
        e^{-ik\lambda}H_g(b+\lambda d).
\]
It tends to zero along \(\lambda=-iT\), by the atom-dominance bound. If the normalized total field on the downstream sheet is meromorphic at infinity at this \(b\), that entire contribution is therefore a polynomial tending to zero there and vanishes identically on the line. If this holds on any open real set of bases \(b\), real unique continuation and Fourier injectivity give \(g=0\). Conversely the pure physical plane has the asserted holomorphic germ at every real base. This places a genuinely purity-sensitive condition on the continuation of a shell eigenfield. Vanishing of a single return, exclusion of a returned real patch, and the transverse contact estimate alone also hold with a finite smooth correction in the atom-dominated limits and cannot suffice to exclude the C095 mixed pair.

## Hidden common-fluid chambers and simultaneous source avoidance

For \(z=x+iv\) the real points satisfying \((z-y)\cdot(z-y)=0\) form the circle
\[
       |y-x|=|v|,\qquad (y-x)\cdot v=0
\]
if \(v\ne0\), and the singleton \(x\) otherwise. The resulting compact connected set varies continuously in Hausdorff distance, including when its radius goes to zero. Along a path avoiding the characteristic cones of both original real walls this set stays in one connected component of the real complement of their union. Indeed it lies in one component at each parameter; compactness and positive distance from the closed walls make that component locally constant. Thus a path avoiding both real sources cannot move a physical real point in the unbounded common exterior to a real point in a hidden common-fluid chamber. Merely complexifying the target does not identify the two hidden Cauchy data.

## Four-dimensional harmonic lifting

The harmonic lift \(e^{ku}U(x)\) on \(G_A\times\mathbb R\) suggests varying the imaginary fourth coordinate. In four real dimensions the characteristic sphere at \((x+iv,s+it)\), for \(t\ne0\), projects to the ellipsoid in three physical dimensions
\[
    |x-y|^2+\frac{((x-y)\cdot v)^2}{t^2}=|v|^2+t^2 .
\]
At \(t=0,\ v\ne0\) the projection is the filled disk perpendicular to \(v\) with radius \(|v|\) and center \(x\). At a real target it is the singleton \(x\). The solid ellipsoid for \(t\ne0\) contains that entire disk. To remain in the component accessible from a real exterior point, the solid cannot enclose any fixed point of \(A\): along a path where the projected characteristic sphere avoids \(A\), a fixed material point cannot enter the solid across its boundary. At a degeneration \(t=0\) the whole limiting disk is itself part of the projected characteristic sphere, so passage through a collapsed ellipsoid cannot switch this status. Taking a very large imaginary fourth coordinate can place the ellipsoid outside the obstacle while putting the material on the inaccessible enclosed side. This use of the universal harmonic hull therefore does not provide the required bypass of a real-source contact. The explicit fourth-coordinate calculation is distinct from harmonic-lift interior analyticity.

Eastwood and Xu describe even-dimensional harmonic hulls and give an explicit branching obstruction in dimension three in their Section 5. [Original paper](https://arxiv.org/pdf/1012.2620)
