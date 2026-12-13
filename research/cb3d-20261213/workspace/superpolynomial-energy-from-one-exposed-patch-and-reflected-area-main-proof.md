# High-frequency matches with varying convex rivals require superpolynomial growth on the fixed reference

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be **any fixed original smooth solid**, possibly nonconvex, with arbitrary topology. Fix a ball \(H\) containing \(\bar A\) with positive clearance. If \(k_j\to\infty,\ d_j\in S^2\) and at each individual experiment a different smooth **convex** original solid \(B_j\) gives the same complete complex column, then for every real \(M\)
\[
                  k_j^{-M}\|U_A(k_j,d_j)\|_{L^2(H\setminus\bar A)}
                                \ \longrightarrow\ \infty .          \tag{1}
\]
There are no uniform geometry or location bounds on the competitors. In particular, if the fixed reference is weakly star-shaped about a point (the material-outward normal satisfies \((x-o)\cdot\nu_A\ge0\) everywhere), then all sufficiently large prescribed frequencies, in all directions, identify it against **all** smooth convex original competitors. The same holds for any reference with a polynomial bound on these norms uniform in direction. The result concerns actual one-column equalities. It leaves possible trapping growth, nonconvex competitors and bounded frequencies untreated.

## Proof

We use the included proofs below of the Hausdorff limit argument and the shrinking-gap argument. We detail the necessary changes, especially why a patch of outgoing line data now suffices in place of the entire illuminated hemisphere. Surface area is measured without orientation. Throughout, the support function of a body means that of its closed convex hull.

Assume (1) fails. Pass to a sequence with a common polynomial bound, directions \(d_j\to d\) and convex bodies converging in Hausdorff distance to a compact convex \(K\), using the housing result in the appendix which requires only a fixed smooth reference. Write \(h=1/k_j\). The bound for \(A\) extends to polynomial bounds in every fixed local Sobolev norm on its closed exterior. Use fixed smooth boundary elliptic estimates, first on smaller pieces within \(H\) with a free annulus still present, and then a cutoff to the free outgoing kernel applied to the scattered wave on that annulus. The estimate outside on separated compact sets follows by differentiating that kernel. For the variable convex solids the elementary bounds (2) of the Hausdorff proof hold on every fixed ball. The multiplier proof there works unchanged on a fixed weakly star-shaped reference since the only geometry needed for that estimate is the sign of the pressure term at the wall and a common radius enclosing the body. This proves the last assertion once the contradiction is obtained.

### A fixed patch and the actual line measures

Select a unit normal \(N\) as close to \(-d\) as needed, exposing a unique point of \(\bar A\) with strictly positive principal curvatures. Indeed the support function is differentiable at almost every direction and thus has a unique supporting point there. By Sard's theorem we can simultaneously require a regular value of the smooth Gauss map of \(\partial A\). Semidefiniteness at support and nonsingularity give positive curvature. The point and positivity persist smoothly on a neighborhood of normals by the inverse function theorem, compactness and the strict support gap away from the point. Use a relatively compact connected neighborhood \(O\) of \(N\) in this patch, bounded away from \(d\cdot n=0\).

There is a fixed smooth everywhere positively curved convex enclosure \(D\) of \(A\) with exactly this wall on a neighborhood of \(\bar O\), shrinking \(O\) if necessary. Smooth the support function by a narrow smooth rotational convolution, and add a positive constant larger than the uniform error. The resulting support majorant has positive definite spherical Hessian plus its value times the metric, by convexity of the averaged homogeneous extension. Interpolate by a fixed smooth cutoff back to the actual support on the chosen patch, with transition compactly inside the good neighborhood. The error there is small in \(C^2\) since the actual support is smooth on a larger patch. Thus the interpolated function majorizes the original support and retains positivity of the curvature-radius matrix everywhere. Its inverse Gauss map \(n\mapsto h_D(n)n+\nabla_{S^2}h_D(n)\) gives the claimed enclosure.

The difference of the totals for \(A\) and \(D\) is \(O(h^\infty)\) in every fixed \(C^m\) on a small exterior neighborhood of this patch, including the wall. Here we use the included propagation argument for a remote boundary source **only for the one fixed convex enclosure**. The difference is outgoing homogeneous outside \(D\), polynomially bounded there, with zero trace on the agreement patch. For a point of the smaller compact patch and every normal outside the agreement patch its support inequality for \(D\) is strict with a uniform margin by uniqueness of the normal. Thus straight outgoing rays from remote boundary data, including tangents, cannot reach this neighborhood: each stays in the outer supporting half-space of its departure. On the strictly positively curved convex enclosure there is no second reflection or gliding segment, and every remaining backwards generalized ray reaches the incoming ring, uniformly after shrinking. This checks the hypotheses of the included propagation assertion.

We use the oriented line labels \((b,\omega)\), \(b\perp\omega\), of the Hausdorff proof. Define
\[
          a=-d\cdot n,\quad e=d+2a n,\quad
          x_D(n)=h_D(n)n+\nabla_{S^2} h_D(n),\qquad n\in O.
\]
The outgoing measure of the \(B_j\) at infinity, after taking joint subsequences, agrees with that of the fixed enclosure on a neighborhood in line space of the family
\[
                      \big(\pi_{e}x_D(n),e\big),\qquad n\in O .        \tag{2}
\]
In fact, at a short positive distance along each displayed ray the difference of \(A,D\) is rapidly decreasing on the local receiving set just proved. Propagate this absence of semiclassical wavefront along the *free* outward segment to a large common ring, using the interior free propagation theorem for polynomially bounded solutions. This step takes place in the exterior of \(D\), regardless of whether the line crosses a \(B_j\) on the way. At the ring \(A\) and \(B_j\) agree exactly by Rellich. The estimates hold on open phase space neighborhoods and give equality of the end measures on the associated open line charts by localizing at the ring. One can use the free propagation assertion from the appended proof or the ordinary real-principal-type propagation for \(-h^2\Delta-1\), whose rays are straight. No interior polynomial bound uniform of order zero on \(A\) is used for this transfer. The end measures being compared are those of \(B_j\) and \(D\), both locally bounded there by (2) of the Hausdorff proof.

On (2) the measure for \(D\) is the pushforward of \(a\,dS_D\) by its specular rays as proved in the appendix. It is nonzero and has nonatomic angular marginal on the patch; no direction here is \(d\). It follows that \(K\) has interior. Indeed the zero-projection case gives no nonforward rays by the mass identity in the appendix. In the planar plate case, (11) of that proof already accounts for *all* the outgoing mass on hit lines: on the relative interior of the front side it gives direction \(d-2(d\cdot n_{\rm plate})n_{\rm plate}\) with flux density \(|d\cdot n_{\rm plate}|\,dS\), by canceling the equal nonzero normal weights. Exhaust the relative interior by compact patches and use (4) there. Hence there is only one nonforward direction in that case.

### The offset on a short arc of normals is zero

For full-dimensional \(K\), the limit stress proof gives a regular supporting normal \(n\) with outgoing direction \(d+2a n\) at almost every nonforward exit. As in the last step of that proof, equality on (2) implies for almost every \(n\in O\)
\[
    x_K(n)-x_D(n)=t(n)e,\qquad h_K(n)-h_D(n)=t(n)a,\qquad
           \nabla_{S^2}(a(h_K-h_D))=0 .
\]
Thus \(h_K=h_D+c/a\) on \(O\) for a constant \(c\). We cannot use vanishing at grazing on this patch. Instead we will compare the two area elements.

The support of \(K\) is now smooth on \(O\), so its supporting point is unique and varies smoothly there. Its curvature-radius matrix \(R_K=\nabla^2_{S^2}h_K+h_K I\) is semidefinite and \(dx_K=R_K\) on tangent spaces. There is an open subpatch of positive definiteness: otherwise an open patch of maximal rank would have rank at most one, giving by constant rank entire nontrivial local fibers of \(x_K\), hence nonunique normals at all those points. This contradicts the regular exit for almost every normal in that patch, which follows from the positive density of the reference ray measure and injectivity of \(n\mapsto e\). At a rank-two point there is a smooth positively curved boundary patch of \(K\) with these normals. Indeed the projected support parametrization is locally a graph and each point is an upper endpoint of its normal-chart vertical line by the supporting inequality. In the following use a relatively compact subpatch of that graph.

We record why the limiting outgoing measure on this patch is exactly \(a\,dS_K\), even when the rest of \(K\) is singular. Retain the notation \(S,m,\lambda,w_\epsilon,w\) of (5)–(8) of the Hausdorff proof. The equality of the bounds following (8) gives \(dm=2a^2dS_K\) here. It also forces
\[
                            S:Dn=0
\]
on this subpatch, with \(n\) extended by the signed distance. In detail, in deriving (8) one can keep the nonnegative term from the Hessian on any smaller subpatch weighted by \(0\le\gamma\le1\) smooth compactly supported there, since \(\beta\ge1\). For each sufficiently small fixed \(\epsilon\) the projection in \(w_\epsilon\) is smooth near that compact set on the shifted exterior side. Removing mollification there gives \(\int\gamma S:Dw_\epsilon\). On the surface \(S n=0\) by (7) since \(a>0\). Restricted to tangent pairs \(Dw_\epsilon\to a Dn\) uniformly: write \(w_\epsilon=\operatorname{dist}(x-\epsilon d,K)n(x-\epsilon d)/\epsilon\), use distance \(\epsilon a+O(\epsilon^2)\), and note the projected normal tensor divided by \(\epsilon\) has tangent restriction \(O(\epsilon)\). Thus a nonnegative \(\int\gamma a S:Dn\) can still be subtracted in the upper bound in (8), independent of the smooth approximants to \(\beta\). Equality forces it to be zero. The normal test \(V=\varphi n\) in (6) now gives precisely \(\int \varphi a\,d\lambda=\int\varphi a^2dS_K\) on this patch, since all exits have the specular direction there. In particular boundary stress concentration cannot supply missing reflected mass.

The two inverse Gauss maps on the subpatch give the same outgoing line for every normal there by continuity. Conversely no other regular lit point can give that direction since the direction determines its normal and the support point is unique. The line-measure equality and positive weight \(a\) therefore imply equality of the area elements in normal coordinates,
\[
                         \det R_K=\det R_D .
\]
But \(\nabla^2 a=-aI\) on the unit sphere, hence
\[
             R_K-R_D=c\left(\frac{2I}{a}+
                           \frac{2\,da\otimes da}{a^3}\right).
\]
Both matrices are positive definite here. Strict determinant monotonicity forces \(c=0\), proving agreement on the full open patch \(O\).

### From this exposed patch to a genuine thin gap

Use \(N\) as vertical axis at the initially chosen point. The upper graphs of \(B_j\) converge in \(C^1\) locally to this support graph of \(D\), identical to that of \(A\), by (2) of the gap proof. All normals in the argument may be taken close to the central one. We claim that on a smaller compact patch of normals, \(h_{B_j}<h_A\) for large \(j\). Otherwise select offending normals and their points of support. Those points converge along a subsequence to the corresponding point of the common patch, by compactness and uniqueness at the limiting normal. Each lies on or outside the corresponding supporting plane of \(D\). At a point outside \(\bar D\) in this local neighborhood the fixed-body half-space bound gives \(|U_D|\ge c'\operatorname{dist}(x,\bar D)\). The difference from \(U_A\) vanishes on the patch and is \(O(h^\infty)\) in \(C^1\) on this exterior neighborhood, so the same strict nonvanishing holds for \(U_A\) off the wall there. Yet the ray in the supporting normal direction is in the unbounded joint exterior of \(A,B_j\), requiring zero at its foot by the physical trace. A common support contact would force equality by the exposed-contact proof. This proves strict separation.

Consequently the rest of the included shrinking-gap proof applies with the following details. Above the local top graph the entire upward ray misses \(A\) because \(D\) encloses it, and misses \(B_j\) by convexity. Thus the physical trace and conormal agreement used in the gap are valid. Formula (4) there for the fixed \(A\) follows from the one for \(D\) and the remote-source estimate in all fixed smooth norms. The cap becomes analytic by the same argument using \(U_{B_j}\). The analytic lift bound uses only the fixed polynomial bound on \(A\), since it is multiplied by \(\exp(C/h)\) on the fixed lifted chart. The moving-body \(L^2\) estimates follow from the common inner ball.

The central incidence may be close to normal rather than exactly normal. Choose \(N\) at the outset close enough to \(-d\) for the coercivity in (6)–(7) of the gap proof, which only uses the smallness of the tangential incident component and of the inclination to the chart vertical. For (5) there, the reflected area Jacobian grows strictly at **every** transverse illuminated point with positive curvature. In detail, projecting the differential \(de(v)=2a Dn(v)-2(d\cdot Dn(v))n\) back to the tangent plane along \(e\) gives
\[
                 2\left(a I+d_T\otimes d_T/a\right) Dn(v).
\]
Here \(d_T\) is the tangential part of the incident direction and one uses the actual \(d_j\) and its incidence factor. The trace is positive by positive definiteness, giving the required strict derivative of the volume expansion independently of a curvature ratio. The amplitude, the tests, the averaged gap bound and the scaled analytic Cauchy estimate therefore yield exactly the contradiction at the bottom trace in that proof. This establishes (1).

### Included propagation and one-plane comparison proofs

The propagation assertion is used for a fixed smooth strictly positively curved enclosure. Of the remaining proofs we need the true fixed-body half-space estimate, exposed contact, uniform housing, stress and ray arguments for varying convex bodies, and the local gap contradiction.
