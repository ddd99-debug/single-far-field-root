# Low axial multiplicity excludes two large-radius continuations from the C095 seed

## Statement

Let two strictly nested bodies of revolution about the propagation axis have identical physical far fields for the prescribed unit plane or for that plane plus an ordinary smooth zonal Herglotz wave. The axisymmetric Dirichlet spectrum of the shell between them must contain \(k^2\) with multiplicity at least two. In the normalized C095 seed there are exactly three axial eigenvalues strictly below \(k^2=1\) and exactly two at \(1\). The lower count stays three along any continuous regular axial continuation carrying a double eigenvalue, until a third axial eigenvalue joins it.

The lower count excludes a macroscopic interior ball and controls separation of convex walls. If at most three axial levels are strictly below \(k^2\), the shell contains no Euclidean ball of radius \(r>\sqrt{10}\pi/k\), even away from the axis. For convex bodies, if the outer body's inradius is at least \(\kappa\) times its diameter, their Hausdorff separation is at most \(4\sqrt{10}\pi/(\kappa k)\), independently of both diameters.

Two possible large-radius limits can be excluded even at the critical radial frequency. Write the inner and outer walls as
\[
       r=R+a_R(\theta),\qquad r=R+a_R(\theta)+W_R(\theta),
       \qquad R\longrightarrow\infty ,
\]
where \(\theta\in[0,\pi]\) is the polar angle. Assume axisymmetric smooth graphs, a uniform positive lower thickness, bounded upper thickness, and bounded \(a_R\) in \(C^1(S^2)\). Each of the following two regimes has **simple** first \(N\) axial Dirichlet levels for all sufficiently large \(R\), for every fixed \(N\).

1. The walls are parallel through leading order, \(W_R=w_R+R^{-2}V_R\), where \(w_R\to w>0\), \(V_R\to V\) and \(a_R\to a\) in \(C^1(S^2)\). The effective angular operator is the axial spherical Laplacian with real potential \(\pi^2|\nabla_Sa|^2/w^2-2\pi^2 V/w^3\).
2. The gap \(W_R=W(\theta)\) is a fixed smooth positive function with a unique global maximum at a nondegenerate latitude \(0<\theta_0<\pi\). The rescaled low levels are those of a one-dimensional harmonic oscillator.

In the first regime, if \(|w_R-\pi/k|=O(R^{-2})\), the prescribed true plane never matches the two walls for all sufficiently large \(R\), **without any branch or index hypothesis**. In the second regime \(k^2\le\min_\theta\pi^2/W(\theta)^2\) precludes every match as well. More generally a C095 branch retaining its seed spectral count cannot reach the pure plane by escaping along either family. A finite-size departure from the initial sphere neighborhood and continuations with other thickness behavior remain unresolved.

## Proof

### The seed and the inradius

The shared inner total and its conjugate are independent on the shell. A relation would extend to the full inner exterior and at infinity force a linear combination of opposite unit planes to tend to zero. A smooth regular angular wave and a true scattered field decay there. At zero regular correction the argument gives the same conclusion for the prescribed plane alone. Thus both shell eigenfunctions are axial and independent.

For the normalized C095 radii \(0<a<b=a+2\pi\), the spherical radial forms act on \(y=r u_\ell\) by \(-y''+\ell(\ell+1)y/r^2\) with Dirichlet endpoints. The explicit seed has a nonzero Dirichlet solution for \(\ell=3\) at energy one (the historical radial identity is in Git blob **4378530e017f8df8e0ded43b02977083837fb541**). Between consecutive zeros of this solution, the positive potential makes \(\int|y'|^2<\int|y|^2\), so one-dimensional Poincaré gives a distance strictly greater than \(\pi\). As the full length equals \(2\pi\), it has no interior zero and its ground energy is one. The ground energies strictly increase with \(\ell\) by the centrifugal-potential lower gap on the fixed interval. Exactly those for \(\ell=0,1,2\) lie below one. The second radial level for \(\ell=0\) equals one, and all higher levels as well as every second level for \(\ell>0\) are strictly larger. There is one angular state per \(\ell\) in the axial sector. Local continuity of ordered eigenvalues under smooth equivariant deformation proves the count assertion along the stated branch.

For any shell ball of radius \(r\), choose a meridian through its center, of coordinates \((\rho_0,z_0)\). Take \(0<s<2r/\sqrt5\). For sufficiently small \(\delta>0\) the meridian rectangle
\[
  \rho_0+\delta<\rho<\rho_0+\delta+s,\qquad |z-z_0|<s/2
\]
lies in the ball. Rotating the rectangle about the axis keeps it in the shell. For a zero-trace meridian test \(u=\rho^{-1/2}\psi\) there, rotation and integration by parts give the Rayleigh form with usual planar measure,
\[
  \frac{\int(|\nabla\psi|^2-|\psi|^2/(4\rho^2))\,d\rho\,dz}{\int|\psi|^2\,d\rho\,dz}.
\]
Use the four square modes with both Dirichlet indices in \(\{1,2\}\). Every combination has quotient at most \(8\pi^2/s^2\), and the negative potential only decreases it. If \(r>\sqrt{10}\pi/k\), one can make \(8\pi^2/s^2<k^2\), contradicting the lower count.

For the convex Hausdorff bound put \(L=\operatorname{diam}B\), let \(\bar B\) contain a ball of radius \(b\ge\kappa L\) centered at \(c\), and let \(y\in\bar B\) realize \(\delta=d_H(\bar A,\bar B)\). A supporting plane of \(\bar A\) normal to the segment from its nearest point to \(y\) separates \(y\) by \(\delta\). The convex hull of \(y\) and that inner ball of \(\bar B\) contains a ball centered at \((1-\lambda)y+\lambda c\) of radius \(\lambda b\), \(\lambda=\delta/[2(L+b)]\). The entire ball has distance at least \(\delta-\lambda(L+b)=\delta/2\) from the supporting plane on the exterior side of \(\bar A\). Its interior is in the shell. Since \(b\le L\), its radius is at least \(\kappa\delta/4\). Apply the shell inradius bound.

### Exact radial change of variables

For either family write \(W=W_R\), \(r=R+a_R(\theta)+W(\theta)t\), \(0<t<1\), and
\[
                 v(\theta,t)=\sqrt{W(\theta)}\,r\,u(r,\theta).
\]
This is unitary for the axial \(L^2\) norm, with measure \(d\sigma(\theta)\,dt\) on the fixed spherical cylinder; \(d\sigma=2\pi\sin\theta\,d\theta\) on zonal functions. The shell Dirichlet form becomes exactly
\[
 Q_R(v)=\int\left\{\frac{|\partial_t v|^2}{W^2}
 +\frac1{r^2}\left|
 \nabla_S v-\frac{\nabla_S W}{2W}v
 -\frac{\nabla_Sa_R+t\nabla_S W}{W}\,\partial_t v
 \right|^2\right\}\,d\sigma\,dt .                                     \tag{1}
\]
At fixed \(\theta\), substituting \(ru\) makes the radial boundary term vanish because both endpoints are Dirichlet. The angular derivative in (1) is taken at fixed physical radius before the change of variables. These facts prove (1) first for smooth tests and then by form density.

Let \(\varphi(t)=\sqrt2\sin(\pi t)\). On each radial interval the projections onto \(\varphi\) and its orthogonal complement satisfy
\[
 \int_0^1(|v_t|^2-\pi^2|v|^2)\,dt\ \ge\ \tfrac34\int_0^1 |(v^\perp)_t|^2\,dt
\]
by the next Dirichlet frequency \(2\pi\). We use this pointwise angular inequality below.

### Almost constant thickness, including the threshold \(w=\pi/k\)

Subtract \(\pi^2/w_R^2\) times the squared norm in (1) and multiply the form by \(R^2\). Its radial part splits as
\[
 \int\frac{R^2}{W_R^2}(|v_t|^2-\pi^2|v|^2)
 +\int R^2\pi^2(W_R^{-2}-w_R^{-2})|v|^2 .
\]
The first term is nonnegative after radial integration, and the potential in the second converges uniformly to \(-2\pi^2 V/w^3\). Also \(R^2/r^2\to1\) uniformly. A sequence with bounded norm and bounded rescaled form therefore has \(\|(v^\perp)_t\|_2=O(R^{-1})\), bounded \(\|v_t\|_2\) and, by (1), bounded angular gradient norm. Rellich compactness on the fixed cylinder gives a strong \(L^2\) limit \(g(\theta)\varphi(t)\) and weak gradient limits. Moreover \(v_t\to g\varphi'\) strongly along the same subsequence, by the radial gap and convergence of the ground projections.

Weak lower semicontinuity now gives the limiting lower form
\[
 Q_{\rm eff}(g)=\int_{S^2}\left\{|\nabla_Sg|^2+
 \left(\frac{\pi^2}{w^2}|\nabla_Sa|^2-\frac{2\pi^2 V}{w^3}\right)|g|^2\right\}\,d\sigma .
\]
The cross term disappears because \(\int_0^1\varphi\varphi'=0\). Conversely \(v=g\varphi\) reaches this limit for every smooth zonal \(g\), and such tests are form-dense. The min-max principle gives, for each fixed \(n\ge1\), with eigenvalues in increasing order and counted with multiplicity,
\[
 R^2\left(\lambda_{n,R}^{\rm ax}-\pi^2/w_R^2\right)\longrightarrow \nu_n(Q_{\rm eff}).
                                                                    \tag{2}
\]
For the upper bound take finite-dimensional trial spaces of the recovery tests. For the lower bound take the first \(n\) orthonormal exact eigenvectors. The upper bound supplies bounded rescaled forms; compactness gives \(n\) orthonormal limiting ground projections. Applying the lower-form bound to each fixed linear combination and then min-max gives the reverse inequality.

The effective zonal operator is a scalar Sturm–Liouville operator on \(0<\theta<\pi\). Its eigenvalues are simple. For detail, its potential is continuous, and the weak eigen-equation on \(S^2\) yields \(W^{2,p}\) regularity for every finite \(p\) by Sobolev bootstrap. The meridian eigenfunctions and first derivatives are bounded up to the poles. For two solutions at the same eigenvalue the Wronskian multiplied by \(\sin\theta\) is constant in the interior and hence zero at a pole. ODE uniqueness gives dependence. Thus adjacent limiting values in (2) differ, excluding any fixed low-index degeneracy for all sufficiently large \(R\). If \(|w_R-\pi/k|=O(R^{-2})\), the numbers \(R^2(k^2-\pi^2/w_R^2)\) are bounded above. Choose one fixed effective eigenvalue larger than that upper bound plus one, possible by compact resolvent. Equation (2) then places \(k^2\) below that fixed-index exact axial level. All levels through that index are simple for large \(R\), so the multiplicity of \(k^2\) is at most one and the two true pure-plane fields cannot match.

### A fixed thickness profile with one nondegenerate widest latitude

Set \(V_0(\theta)=\pi^2/W(\theta)^2\), \(E_0=V_0(\theta_0)\), and \(b=V_0''(\theta_0)/2>0\). On the compact angular interval the unique nondegenerate minimum gives \(V_0-E_0\ge c|\theta-\theta_0|^2\). Consider \(R(Q_R-E_0\|\cdot\|_2^2)\). Its radial part is exactly
\[
 R\int W^{-2}(|v_t|^2-\pi^2|v|^2)+R\int(V_0-E_0)|v|^2 .
\]
Both terms are nonnegative after radial integration. Unit vectors with bounded rescaled form have \(\|(v^\perp)_t\|_2=O(R^{-1/2})\), bounded \(\|v_t\|_2\), and \(R\int|\theta-\theta_0|^2|v|^2\le C\). The angular term bounds \(R^{-1/2}\|\partial_\theta v\|_2\) because the two terms subtracted from the gradient in (1) have bounded \(L^2\) norm. Expanding the square by Cauchy–Schwarz shows, for these vectors, that the whole rescaled angular term equals \(R^{-1}\|\partial_\theta v\|_2^2+o(1)\). This uses \(R^2/r^2=1+O(R^{-1})\) and the uniform \(C^1\) bound on \(a_R,W\).

Put \(x=\sqrt R(\theta-\theta_0)\), \(w_R(x,t)=R^{-1/4}v(\theta_0+x/\sqrt R,t)\) on its expanded interval. The measure becomes \(2\pi\sin(\theta_0+x/\sqrt R)\,dx\,dt\) for the \(w_R\) norm. On compact \(x\)-intervals this weight tends uniformly to \(c_*=2\pi\sin\theta_0>0\). Local Rellich compactness and the radial gap give a limit \(f(x)\varphi(t)\). The bound on the second \(x\)-moment shows that the norm outside \(|x|\le L\), squared, is at most \(C/L^2\) in the exact varying measure. Thus unit norms and mutual orthogonality pass to the limit with measure \(c_*dx\). Lower semicontinuity on each compact interval, the Taylor expansion at \(\theta_0\), and exhaustion give the lower form
\[
         c_*\int_{\mathbb R}(|f'|^2+bx^2|f|^2)\,dx .
\]
Conversely, for \(f\in C_c^\infty(\mathbb R)\) the exact tests \(v=R^{1/4}f(\sqrt R(\theta-\theta_0))\varphi(t)\) recover this form and its norm in the limit; their angular supports stay away from both poles. The same finite-vector min-max argument as for (2) yields
\[
       R(\lambda_{n,R}^{\rm ax}-E_0)\longrightarrow (2n-1)\sqrt b .
\]
Here the right side is the \(n\)-th eigenvalue of the ordinary one-dimensional harmonic oscillator. In particular its strict ordering excludes any low-index double level. Also the unrescaled form in (1) exceeds \(E_0\|v\|^2\) for each nonzero \(v\): its radial part is bounded below by \(\int V_0|v|^2\), and the minimum latitude has spherical measure zero. Compact resolvent gives \(\lambda_{1,R}^{\rm ax}>E_0\). This proves the claims for the actual shell spectrum.
