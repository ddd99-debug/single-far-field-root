# A compact true shell doublet with both measured polar singularities fitted

## Statement

Fix \(k>0\), its direction \(d\), and the unit plane \(e^{ikd\cdot x}\). There exist a fixed real-analytic nonspherical outer sound-soft body of revolution \(D\), a fixed constant Robin parameter \(\eta>0\), a positive definite \(K_*\in{\rm Sym}_2(\mathbb R)\), and an open neighborhood \(\mathcal O\) of \(K_*\) with the following property. Each target \(K\in\mathcal O\) has a real-analytic nonspherical original inner body of revolution \(C\Subset D\) satisfying all three conditions below at the prescribed physical experiment.

* The full shell Dirichlet Laplacian in the rotation-invariant sector has eigenvalue precisely \(k^2\), with real multiplicity exactly two.
* The *real axial continuation from the north* of every nonzero real quadrature of the true exterior total has the same first singular height for \(C\) as for \(D\). The corresponding true first singular heights from the south also agree. The two real singular heights are intrinsic measurements for each independent scatterer.
* The \(2\times2\) pure-plane Gram matrix formed with the true outer conormals and the local constant-\(\eta\) Robin problem on \(D\setminus\bar C\) is exactly \(K\).

The bodies can all be kept in fixed strictly convex smooth radial graph neighborhoods with a uniform positive separation, bounded derivatives of every fixed order, and uniformly bounded physical pressures on compact subsets of their exteriors at fixed clearance. The outer body has different mean curvatures at its two poles. One may choose \(\mathcal O\) with \(K\succeq c I>0\). Thus even exact agreement of both physical polar obstruction heights and an exact shell double at this \(k\) permit a full open set of two-phase Gram errors on such compact geometries. These errors certify different far fields. The theorem does not assert that the positive target neighborhood reaches zero.

## Proof

Rotate to \(d=e_z\). Use the concentric shell of radii \(a<B\) and the pure-plane Gram \(K_*\) in [the six-control theorem](2026-12-03-six-shape-controls-for-a-compact-axial-unit-plane-shell-doublet.md). Fix its large finite \(\eta\), the six real polynomial inner radial velocities \(h_j(t)\), \(t=\cos\theta\), for which the joint derivative to the three transported axial cluster entries and the three pure-plane Gram entries is invertible. Denote the resulting smooth six-real-coordinate output by \({\cal F}\). For walls close in a fixed sufficiently high finite smooth topology to these spheres, the isolated-cluster projection, its orthonormal frame, the Robin inverse, the physical unique outgoing exterior solve of the outer body, and its two real conormals all vary continuously, with their first derivatives in these six prescribed shape directions. This is the pullback and elliptic regularity argument in the cited six-control proof. At the seed \({\cal F}=(k^2 I,K_*)\).

Here is a pair of positive analytic controls at the two ends of a radial profile. Let \(N\) be even and put
\[
 J_N(t;\alpha_+,\alpha_-)=e^{-N\alpha_+}((1+t)/2)^N
                                +e^{-N\alpha_-}((1-t)/2)^N,                \tag{1}
\]
where both \(\alpha_\pm\) stay in compact intervals of positive numbers. For real \(-1\le t\le1\) this term, and its first derivatives in \(\alpha_\pm\), tend to zero in every fixed \(C^j\) norm. Direct differentiation gives a polynomial in \(N\) times \(e^{-N\min\alpha_\pm}\). In the positive hyperbolic radius \(t=\cosh u\) its two summands become
\[
  [e^{-\alpha_+}\cosh^2(u/2)]^N,\qquad
  [e^{-\alpha_-}\sinh^2(u/2)]^N .
\]
At \(t=-\cosh u\) the roles of the two signs interchange. Write
\[
                     v(\alpha)=2\operatorname{arcosh}(e^{\alpha/2}).
\]
The first positive-end term switches from exponential decay to growth at \(u=v(\alpha_+)\). At that point the unscaled base of the second term is smaller by a fixed factor for equal parameters. On a sufficiently small closed parameter rectangle around any positive equal pair \((\alpha,\alpha)\), this separation is uniform, at both ends and on fixed small neighborhoods of their transition points.

We detail the polar effect. Take a constant radius \(r>0\), a transition center \(v_0>0\), a sufficiently small positive-width rectangle as just described about \(\alpha=2\log\cosh(v_0/2)\), and real base polynomials \(p_0(t)\) of a fixed maximum degree with coefficients sufficiently close to the constant \(r\). For \(p=p_0+J_N\) the hypotheses of the [axial Abel inversion theorem](2026-12-03-abel-inversion-recovers-the-first-polar-singularity-of-a-physical-plane.md) hold at each pole for all large \(N\), uniformly in this range of bases and parameters. Furthermore, writing \(m_\pm(p)=\inf_{u\ge0}p(\pm\cosh u)e^{-u}\),
\[
 m_\pm(p)=p_0(\pm\cosh v(\alpha_\pm))e^{-v(\alpha_\pm)}+o(1),            \tag{2}
\]
uniformly on those ranges. To see this, fix a small neighborhood of the primary threshold at either end. Below this neighborhood all added terms and a fixed number of their \(u\)-derivatives decay exponentially, so \((\partial_u-1)p(\pm\cosh u)<-r/2\) after reducing the fixed base variation. Above this neighborhood the positive primary term and its derivative minus itself dominate the base. Indeed its logarithmic growth rate in \(u\) is \(N\tanh(u/2)\), bounded below by a positive multiple of \(N\) on that tail, whereas the finite-degree bases grow at rate at most their fixed maximum degree in the exponential bound \(C e^{L u}\). The other high term is positive and has logarithmic rate \(N\coth(u/2)\). Thus the whole derivative minus the radius is positive on that tail. The extended radius is positive also there and on the bounded initial part. The quantity \(e^u p(\pm\cosh u)\) is strictly increasing: on the bounded part the base is a sufficiently small \(C^1\) perturbation of \(r\) and both high terms are positive nondecreasing; on the tail the primary term and its derivative dominate.

On the primary transition neighborhood the secondary term, together with its first two derivatives, is exponentially small; the base value of \((\partial_u-1)p_0(\pm\cosh u)\) is strictly negative, bounded away from zero. Write \(T=[e^{-\alpha_\pm}\cosh^2(u/2)]^N,\ l=\tanh(u/2)\), so \(T'=NlT\). At every zero of \((\partial_u-1)p(\pm\cosh u)\) in this neighborhood, \((Nl-1)T\) is bounded above and below by positive constants. The derivative of that primary term there is \(Nl'T+(Nl-1)NlT\ge cN\). The base second derivative is bounded and the secondary derivatives decay, so every zero is simple with positive crossing. There is exactly one since the derivative minus radius changes sign from negative to positive. Its \(u\)-coordinate is \(v(\alpha_\pm)+O(\log N/N)\), from \(T\asymp1/N\), uniformly since \(l\) is separated from zero. The radius contribution of \(T\) there tends to zero, proving (2). These arguments give the strict descending branch, the unique global minimum, and the required upper endpoint inequality. The Abel theorem now identifies the two \(m_\pm\) as the absolute heights of the first actual singularities from their respective ends, separately for every physical quadrature.

Fix \(\mu=a/2\). For the outer body take
\[
       p_D(t)=B+\epsilon P_3(t)+
       J_N(t;\alpha_D,\alpha_D),\qquad
       v(\alpha_D)=\log(B/\mu),
\]
where the nonzero constant \(\epsilon\) is sufficiently small. The two polar heights \(m_\pm(p_D)\) lie in as small a neighborhood of \(\mu\) as desired, first taking \(\epsilon\) small, then \(N\) large. The two high terms are symmetric in the real \(t\) variable. Their smooth norms tend to zero. The fixed odd cubic makes the true polar curvatures unequal for small nonzero \(\epsilon\), by the first variation on the sphere; the two high terms preserve that strict inequality for sufficiently large \(N\).

For the inner base use \(p_0(t)=a+\sum_{j=1}^6 u_jh_j(t)\) and the full profile \(p_C=p_0+J_N(t;\alpha_+,\alpha_-)\). Vary \((\alpha_+,\alpha_-)\) on a small fixed rectangle around the equal parameters with \(v(\alpha_C)=\log(a/\mu)>0\). For every \(\alpha\) in that rectangle and every target \(K\) close enough to \(K_*\), solve
\[
                       {\cal F}=(k^2 I,K)
\]
by retuning \(u_1,\ldots,u_6\). This is uniform on the rectangle. For a direct justification, the six-variable derivative at zero for the starting spheres is invertible. On a small fixed \(u\)-ball, all perturbed outputs and their six-variable derivatives differ only by arbitrarily small amounts from the corresponding initial chart, uniformly in \(\alpha\), by (1) on the real sphere, outer smooth closeness and the continuity already proved. Multiplication by the initial inverse derivative gives a uniform contraction for the small correction equation, or equivalently the quantitative inverse function theorem. Thus its small solution varies continuously in \(\alpha,K\). Its low-degree coefficients are uniformly as close to those of \(a\) as desired by reducing \(\epsilon\), shrinking the target neighborhood and increasing \(N\). The transported cluster target and spectral gaps give exactly two invariant modes at \(k^2\); the Robin index and invertibility in the matched cluster chart yield the required Gram interpretation.

Choose the two opposite faces of each parameter interval so that \(a e^{-v(\alpha)}\) at the lower face strictly exceeds \(\mu\), and at the upper face is strictly smaller than \(\mu\). The face margins can be fixed while satisfying the primary/secondary threshold separation. Now reduce the base variations and the target neighborhood, and choose one sufficiently large even \(N\), so that (2) and its uniform estimates put
\[
                 m_\pm(p_C)-m_\pm(p_D)
\]
strictly above zero on the lower face of the corresponding parameter and strictly below on its upper face, independently of the other parameter. Each function is continuous after the retuning, by uniform coercion of the radius on the far \(u\)-tail and compact minimization, or by its simple minimizing critical point. The two-dimensional intermediate-value theorem (Poincaré–Miranda) supplies parameters with both differences exactly zero, for each fixed target \(K\). Only the two polar auxiliary quantities are fitted by this sign argument. The actual two-phase Gram is already the independently prescribed positive matrix.

The fixed degree \(N\) can exceed all six low control degrees and degree three. The coefficient of \(t^N\) of (1) on both walls is positive since \(N\) is even. Neither radial graph can be a displaced sphere: a spherical profile centered at \(z_0e_z\) would obey \(p(t)^2-2z_0t p(t)+z_0^2-R^2=0\), inconsistent with the highest power at degree \(N\ge2\). The real shapes stay smoothly near the strictly separated seed spheres, preserving positive principal curvatures, positive clearance, connected solid and exterior, and the complete smooth boundary of each. The exterior solution varies continuously with this compact finite-parameter collection, so local bounds hold uniformly away from the walls. Direct positivity at the seed and shrinking the target neighborhood give \(K\succeq cI\) as asserted.

The controls added in (1) are small on the real walls and large on the continued characteristic intervals. They fit actual spectral singularity locations. Equality of the entire two complex far fields still requires the independent zero target for the physical Gram.
