# N76. The pressure area at the origin of the compact stress

This necessary constraint uses the two actual traces. All integrals here omit the common factor $2\pi$ of axial rotation. Assume a true nested match. In the meridian $W$ of the shell put $w=e^{-ikz}U$, $M=\int_W\rho |U|^2$, $L=\det Dw$ with columns in order $\rho,z$. Use ordinary Euclidean area on the value plane. Define the matrix measure
\[
 S=w_*\{\rho Dw Dw^t-k\rho^2 L I\}.
\]
The braces include $d\rho\,dz$. This is the compact stress in 53-H2 and 74-AEP1. To check directly, integrate the chain rule against a vector test $X(w)$. The boundary term for the first part is zero since $X(0)$ is constant and $\int_{\partial W}\rho\partial_n w=0$ by $\mathrm{div}(\rho\nabla w)=-2ik\rho w_z$. The remaining term is $2k\int_W\rho X(w)\cdot i w_z$. For the second part use
$L(\mathrm{div}X)(w)d\rho\wedge dz=d(X_1(w)dw_2-X_2(w)dw_1)$,
then integrate by parts with weight $\rho^2$. This cancels the first term. The axis terms vanish by even regularity. Thus $\mathrm{div} S=0$.

## Angular measure and a two-scale assertion

Let $\mu_0$ be the sum of the measures $\rho |q_D|ds$ assigned to the directions of $\bar p q_A$ and $-\bar p q_B$, respectively. Add to $\mu_0$ the same weighted derivatives of every regular interior real zero sheet of $U$, each taken in both opposite directions after demodulation, to obtain $\mu$. Zero densities have no assigned direction. Both positive measures have zero first moment, by the same flux computation. For either measure put
\[
 {\cal A}(\lambda)=\tfrac14\iint
 (1-\delta/\pi)\sin\delta\,d\lambda(\theta)d\lambda(\phi),
 \qquad \delta=(\phi-\theta)\ \mathrm{mod}\ 2\pi\in[0,2\pi).
\]
The kernel is continuous, nonnegative and independent of the angle cut. For any nonnegative smooth unit-mass mollifier $\eta$ supported in the unit disk and $\eta_t=t^{-2}\eta(\cdot/t)$,
\[
 \lim_{R\to\infty}\lim_{t\downarrow0}
 \int_{|y|<tR}\det(S*\eta_t)(y)\,dy
   ={\cal A}(\mu)\ \ge {\cal A}(\mu_0).
\]
Consequently the other part of the integral has exactly the opposite limit. Indeed every compact smooth symmetric divergence-free matrix is a cofactor Hessian (integrate twice on the plane), so its determinant integrates to zero by a divergence. No unsmoothed determinant of a measure is required.

To prove the assertion, the rescaled measures $S(t\,\cdot)/t$ converge locally weakly to the superposition of ray stresses
\[
 \int_{\mathbb S^1}\int_0^\infty e_\theta e_\theta^t\,\delta_{s e_\theta}\,ds\,d\mu(\theta).
\]
Here are details concerning possible exceptional sets. Use the full three-dimensional compact shell first and divide by $2\pi$. For $h=\Re U,\Im U$, the measures
$t^{-1}\mathbf1_{|h|\le Ct}|\nabla h|^2$ have uniformly bounded mass and converge weakly. This follows by testing the equation with the product of a smooth test and $h/t$ clipped to $[-C,C]$, which vanishes at both walls. The limit applied to a test $\psi$ is
$C\int(k^2|h|\psi-\nabla |h|\cdot\nabla\psi)$.
It charges no closed subset of $\{h=0,\nabla h=0\}$, by cutoffs in an $\epsilon$ neighborhood with gradient $O(1/\epsilon)$, since $|\nabla h|=O(\epsilon)$ there. This uses smoothness up to the actual walls, and the volume of the neighborhood tends to zero for a nontrivial component by interior analyticity. An identically zero component has zero energy. On $|w|\le Ct$ these two positive bounds, up to constants and an $O(t)$ density, dominate all entries of the rescaled matrix including the Jacobian term (the radius is bounded). Thus the common critical set is harmless.

At regular zeros straighten one noncritical real component and use its value divided by $t$ as transverse coordinate. On its zero surface the other component must vanish for a contribution to survive, by dominated convergence. In the analytic interior the positive-area part consists locally of common sheets by analytic uniqueness on that surface. At the boundary there is a single inward side. In normal coordinates the leading field is distance times its derivative, so the limit along each side has the displayed ray density and the limiting Jacobian is zero. The axis has zero surface measure in these charts. Exhausting away from the critical set using the previous bounds proves the convergence and finiteness.

The rescaled convolution therefore converges smoothly on compact sets to the ray stress convolved with $\eta$. The unsmoothed ray stress is the cofactor Hessian of the support function of a convex planar set $K$ whose directed edge normals have length measure $\mu$. For a balanced finite atomic measure this follows by arranging the edges $i e_\theta$ times their masses in increasing angular order. The gradient jumps at the normal ray by the corresponding edge. In general discretize by replacing the vectors in small angular intervals by their resultant. Balance is preserved, the masses converge weakly and the polygons, translated to contain a chosen vertex at the origin, have bounded diameter. Take a Hausdorff convergent subsequence, pass to distributions using locally uniform convergence of support functions, and use continuity of convex area. In a polygon the signed area is half the sum of cross products of earlier with later edges. Average the starting angle uniformly over a full turn. For two directions at difference $\delta$ the chance of their stated order is $1-\delta/(2\pi)$. Antisymmetrizing gives exactly $\mathcal A$. This proves the area formula also in the limit.

Finally for the convolved support function the gradient lies in $K$ and attains every interior point by coercive minimization after subtracting a linear function. At points with positive definite Hessian no gradient value is repeated, by convexity on the joining segment. The change of variables formula and the null area of the set of critical values give total Hessian determinant integral $|K|$, also valid when $K$ has empty interior. This proves the two-scale assertion.

## The physical ordering and the cut

If both walls meet the axis,
\[
                         k M\le {\cal A}(\mu_0).
\]
Otherwise the inner body is toroidal. Cut the annular half-meridian from inner boundary to outer boundary, the latter including any axis part. Traverse the positively oriented cut-open boundary starting along that cut from inner to outer, then along the outer boundary. For
\[
 db=\rho(w_z\,d\rho-w_\rho\,dz)-ik\rho^2dw
\]
let $T$ be its increment along the first cut and $P$ along the outer boundary. Then
\[
             |-kM-\Im(\bar T P)|\le {\cal A}(\mu_0).
\]
The form is closed by the equation. Its increments on the oriented walls have direction measure $\mu_0$, and vanish on the axis. The total area $\frac12\int\Im(\bar b\,db)$ on this boundary is $-kM$ by NJG-06. Explicitly the Jacobian is $(\rho^2+k^2\rho^4)L-k\rho^3|\nabla w|^2$. Use $2L=\mathrm{curl}\Im(\bar w\nabla w)$ and the vanishing wall traces. This gives $\int \rho^2 L=kM$ using $\int\rho\Im(\bar U U_z)=0$ by the conserved current tested with $z$. The terms of higher radial weight reduce to $-k\int\rho^3(|\nabla U|^2-k^2|U|^2)=-2kM$ by testing with $\rho^2\bar U$. Hence the claimed area. The four successive increments $T,P,-T,-P$ contribute the parallelogram area $\Im(\bar T P)$, the individual cut areas cancel. The remaining two walls with their increments concatenated form a closed curve. In the case touching the axis no cut is needed.

For any rectifiable closed curve of given direction measure its absolute signed area is at most the area obtained by angular ordering. For polygons maximize signed area over permutations. Interchanging any two consecutive blocks, with cyclic change of start allowed, shows that their summed vectors must have nonnegative cross product. Hence every cyclic triple of vertices has nonnegative orientation. Unless collinear, these vertices run once around their convex hull in positive order, with possible subdivisions on straight sides. Indeed every directed edge supports the hull on its left, and a second circuit would exhibit three noncollinear vertices in reverse cyclic order. This gives the sorted bound, and reversing the order gives the lower bound. For a rectifiable path parameterized by arclength use successive equal mesh chords. Their piecewise velocities converge in $L^1$ to the path velocity, so the direction measures weighted by speed converge weakly and the signed areas converge. This proves both estimates.

The statements above hold also for a true mixed double wall. They show why the compensating negative integral away from the zero value cannot simply be dropped. Neither the order of pressure phases nor the cut for a torus has been prescribed by the pure incoming condition.
