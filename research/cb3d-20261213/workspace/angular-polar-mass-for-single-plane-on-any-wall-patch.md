# The angular mass carried by sets of zero Newtonian capacity in a plane-wave column

## Statement

Fix \(k>0,\ d\in S^2,\ a\ne0\). Write \(H_\sigma(z)=\int_{S^2}e^{ik\omega\cdot z}\,d\sigma(\omega)\) for finite complex Borel angular measures, and call \(\rho\) Rajchman if \(H_\rho(x)\to0\) as real \(|x|\to\infty\). Call a Borel set polar if it has zero Newtonian capacity in \(\mathbb R^3\), equivalently if none of its compact subsets supports a probability of finite \(I_1(\tau)=\iint |\omega-\omega'|^{-1}d\tau(\omega)d\tau(\omega')\). Let \(\eta\) be any finite complex measure whose variation gives zero mass to polar sets, and \(\rho\) any finite Rajchman measure. No bound on their masses or common energy is assumed. If
\[
 H_{a\delta_d+\nu+\eta+\rho}=0
\]
on any nonempty relatively open patch of a real embedded \(C^1\) surface, with \(|\nu|(\{d\})=0\) and \(\|\nu\|_{\rm TV}\le |a|\), then \(\nu=b\delta_{\omega_*}\) with \(\omega_*\ne d,\ |b|=|a|\).

In particular, for any measure whose field vanishes on such a patch and which has an atom \(a\) at \(d\), the part of its remaining variation carried on polar sets has mass at least \(|a|\). Equality forces that entire polar part to consist of a single other atom. The statements apply to an exact representation of a true single-plane far-field column on any original smooth sound-soft CB body by other incident directions, including arbitrary allowed topology. At a fixed such body the \(L^2(S^2)\) distance of its unit-plane column from the corresponding mixtures with \(\|\nu\|\le c<1,\ I_1(|\eta|)\le M,\ \|d\rho/dS\|_{p}\le M\), for fixed finite \(M\) and \(1<p\le\infty\), is strictly positive even if \(\nu\) can charge \(d\). At threshold, the single antipodal atom with an integrable correction can occur on the whole boundary of a smooth original body.

## Proof

A Rajchman measure is atomless by the mean square of its Fourier transform on growing cubes: expansion gives by dominated convergence the sum of squared atomic moduli as the limit. Every continuous multiple of a Rajchman measure is Rajchman, because the algebra of restrictions of the characters is uniformly dense on the sphere and multiplication by a character translates the Fourier transform. The decay is uniform for multipliers in any compact uniform-norm family. Surface area has transform \(4\pi\sin(k|x|)/(k|x|)\), so all its integrable densities are Rajchman by approximation. Points are polar, hence \(\eta\) is atomless. Translate a point of the physical zero patch to the origin. This multiplies each measure by a unit phase, preserving its mass, capacity properties and the Rajchman property, and replaces \(a\) by a number of the same modulus. Work in the translated coordinates.

First we obtain remote circular barriers with small correction fields on suitable real two-planes. For \(\mu=|\eta|\) its Newtonian potential \(U(x)=\int |x-y|^{-1}d\mu(y)\) is finite outside a polar set. In fact if a compact set \(K\subset\{U=\infty\}\) had positive capacity, its equilibrium probability would have bounded Newtonian potential on all of space by the Newtonian equilibrium and maximum principles. Fubini with this probability gives a finite upper bound for its integral of \(U\), a contradiction. Thus \(\mu\{U=\infty\}=0\), and the restriction \(\eta_N=\eta|_{\{U\le N\}}\) tends to \(\eta\) in variation, with \(I_1(|\eta_N|)\le N\|\eta\|\). One can also see the polarity assertion without equilibrium theory: for any positive finite-energy probability on \(K\), restrict it to a compact subset of its positive-mass bounded-potential level; that restriction has bounded potential on its support. Elsewhere the nearest support point is at distance at most the distance to every source point, giving \(U_{\rm restriction}(y)\le 2\sup_{\rm support} U_{\rm restriction}\). The resulting nonzero restricted measure gives the same contradiction.

For a fixed finite \(T>0\) and \(\sigma=\eta_N\), define the nonnegative function on real space
\[
 B(x)=\sum_{\alpha\in\mathbb N^3}(kT)^{|\alpha|}\,|H_{\omega^\alpha\sigma}(x)|/\alpha!.
\]
It is globally bounded and Lipschitz by the exponential series and the bound \(k\|\sigma\|\) on each term's unweighted Lipschitz constant. For all unit \(e\) and \(|t|\le T\), expansion in each Cartesian coordinate gives \(|H_\sigma(x+it e)|\le B(x)\). The Fourier energy identity in \(\mathbb R^3\), with kernel \(1/|x|\) and Fourier multiplier a positive constant times \(|\xi|^{-2}\), yields
\[
 \int_1^\infty\int_{S^2}|H_{\omega^\alpha\sigma}(r\theta)|^2\,dS(\theta)\,dr
       \ \le C_k I_1(|\sigma|).
\]
For complex measures one first convolves with Gaussian approximations, applies Plancherel, bounds the regularized kernel by \(C/|x-y|\), and passes by Fatou. All \(\alpha\) have the same upper bound since \(|\omega^\alpha|\le1\). Minkowski and monotone convergence therefore give \(\int_1^\infty A(r)dr<\infty\), where \(A(r)=\int_{S^2}B(r\theta)^2dS(\theta)\). For \(R>4\) put \(J(R)=\int_{R-2}^{R+2}r A(r)dr\). Fubini gives \(\int_5^\infty J(R)dR/R<\infty\), so \(J(R_j)\to0\) on a sequence \(R_j\to\infty\). The integral of \(B^2\) over the planar annulus \(R_j-2\le|x|\le R_j+2\), averaged over Haar oriented orthonormal frames \((e,v)\) for the plane through zero, is a fixed positive multiple of \(J(R_j)\) by invariance and polar coordinates. In any fixed positive-Haar-measure set of allowed frames there is consequently a frame with that integral tending to zero as \(j\to\infty\). The uniform Lipschitz bound implies uniform smallness on its narrower annulus \(||x|-R_j|\le1\): any point with \(B\ge\epsilon\) gives a disk of radius \(\min(1/2,\epsilon/[2(1+\operatorname{Lip}B)])\) within the larger annulus where \(B\ge\epsilon/2\).

In particular for each prescribed tolerance one first truncates \(\eta\) until \(e^{kT}\|\eta-\eta_N\|\) is below tolerance. Taking one of the arbitrarily remote good middle annuli above makes
\[
 \sup_{x\ {\rm on\ that\ band},\ |t|\le T}
          |H_{\eta+\rho}(x+it e)|
\]
arbitrarily small: for \(\rho\) use compactness of \(\{\exp(-kt\omega\cdot e)\}\) and weighted Rajchman decay. Multiplying by the reciprocal of the original plane in this strip changes the bound by at most \(e^{kT}\).

For a frame write \(x=\sigma v+s e,\ \lambda=s+it\), and define the entire function
\[
 f(\sigma,\lambda)=a+\int e^{ik(\omega-d)\cdot(\sigma v+\lambda e)}d(\nu+\eta+\rho)(\omega),\quad
 f^\#(\sigma,\lambda)=\overline{f(\bar\sigma,\bar\lambda)} .
\]
Choose \(T\) large enough that \(\int e^{-kT(1-\omega\cdot d)}d|\nu+\eta+\rho|<|a|/4\), by absence of any atom at \(d\) in the remainder. At \(e=d\) this bounds the integral in \(f\) at \(t=-T\), uniformly in all real \((\sigma,s)\). By continuity of the weights in \(e\), \(f\ne0\) there and \(f^\#\ne0\) at \(t=T\) for all \(e\) in an open cone about \(d\).

At any common root with \(|t|\le T\), take \(f\) when \(t\le0\) and conjugate the reflected equation when \(t\ge0\). The normalized \(\nu\) contribution is
\[
   \int g(\omega)e^{ik(\omega-d)\cdot x}
                     e^{k|t|(\omega-d)\cdot e}\,d|\nu|,\qquad g=d\nu/d|\nu|.
\]
If \(m=\|\nu\|<|a|\), choose the cone about \(d\) sufficiently narrow that \(m e^{2kT|e-d|}<|a|-\epsilon\) for some fixed \(\epsilon>0\). On any chosen good band with normalized corrections smaller than \(\epsilon\), there is no common root in the strip.

Suppose \(m=|a|>0\). Set \(E=\mathrm{span}_{\mathbb R}(\mathrm{supp}|\nu|-d)\) and let \(P_E\) denote orthogonal projection. If \(\dim E\ge2\), \(P_Ed\ne0\) because \((\omega-d)\cdot d<0\) at every other direction. Choose \(v_*\perp d\) unit with \(P_Ed,P_Ev_*\) independent since the available projections span \(E\). Fix \(s_0>0\) such that near the frame \((d,v_*)\) the restriction of \(P_E\) to the plane has lower singular value at least \(s_0\). Choose \(r>0\) small enough that \(2r/s_0<1,\ 4kr<2\pi\). The continuous function
\[
 G(h)=\int |e^{ik(\omega-d)\cdot h}-1|^2d|\nu|
\]
depends only on \(P_Eh\), and has a positive minimum \(g_0\) on \(r\le|P_Eh|\le2r\). Indeed all the phases on this small annulus have arguments of absolute value \(<2\pi\), so a zero would force orthogonality to the whole generating support.

For \(u=-a/|a|\), by narrowing the cone and taking the normalized corrections sufficiently small one ensures that at each common root on the good band
\[
        \int |g(\omega)e^{ik(\omega-d)\cdot x}-u|^2d|\nu|<g_0/10.        \tag{1}
\]
To see uniformity, in any contrary sequence \(e\to d\) with normalized correction tending to zero, a subsequential limit of \(|t|\in[0,T]\) must be zero. Otherwise the modulus of the \(\nu\) integral is bounded in the limit by \(\int e^{-k|t_{\rm lim}|(1-\omega\cdot d)}d|\nu|<m\). With \(t\to0\) the weights converge uniformly to one. The integral of the unweighted phase tends to \(-a\), and expanding the square gives (1). Thus for two spatial projections \(x,y\) of common roots in the middle band, \(G(x-y)<g_0\) by the triangle inequality in \(L^2(|\nu|)\); their projected distance cannot lie in \([r,2r]\).

Choose the final open set of frames in the stated cone (near \((d,v_*)\) in the rank-two case), also requiring \(e\) transverse to the physical patch at the origin. This has positive Haar measure even if \(d\) itself is tangent, since tangency is a single great circle of possible \(e\). Pick a good frame and \(R>4\) as above. For real \(\sigma\) let \(\mathcal Z=\{(\sigma,\lambda):f=f^\#=0\}\). The physical patch, written as a \(C^1\) graph over \(e^\perp\), gives a connected arc of real zeros through \((0,0)\) projecting onto an interval of \(\sigma\)'s. Its component in the closed common-zero set stays in \(|t|<T\) since both boundary levels have no common root. It cannot reach \(|x|=R\). In the strict case the whole band excludes roots. In the rank-two case, if \(x_*\) in the component attained the circle, all points of its plane at \(P_E\)-distance in \([r,2r]\) from \(x_*\) lie in that middle band by the inverse bound \(1/s_0\). No such points of the component exist by (1), yet the component contains the origin at projected distance at least \(s_0R>2r\). The intermediate-value property for continuous images of connected sets is a contradiction. Thus the component is compact in both cases.

At a maximal real \(\sigma_*\) of this component take a sequence in it with distinct \(\sigma\uparrow\sigma_*\). The interval at the physical patch and connectedness guarantee that these \(\sigma\)'s exist; compactness gives an accumulation point at \(\sigma_*\). The entire function \(f(\sigma_*,\cdot)\) is not identically zero since it is nonzero at the lower strip edge. Locally at that point prepare \(f\) as a monic Weierstrass polynomial in the longitudinal variable. Its finitely many convergent Puiseux branches project nonconstantly to the \(\sigma\) coordinate. Infinitely many of the accumulating common zeros lie on one branch; the restriction of the analytic \(f^\#\) to its Puiseux parameter therefore vanishes identically. A ray of this parameter over real \(\sigma>\sigma_*\) gives a connected common-root arc landing at the point. It belongs to the same component, contradicting maximality. This rules out the strict case and the borderline case of \(\dim E\ge2\). A line through \(d\) intersects the sphere at at most one other point, proving the classification.

For the polar mass formulation, take the supremum of the remaining variation over all Borel polar sets, and realize it on the countable union of polar sets attaining the supremum in the limit. Such a union is polar: a finite-energy probability on it would give positive mass on one of the sets, and restriction and inner regularity would give a nonzero finite-energy measure on a compact subset there. Restricting the remainder to that union and its complement gives \(\nu\) and \(\eta\) as in the statement. In physical scattering the difference of incident measures has zero far field exactly when its entire incident wave is zero on the complete wall, by outgoing exterior uniqueness and Rellich. The geometry and material assumptions on the original body are fully retained.

For separation, finite-energy balls of complex measures defined by \(I_1(|\eta|)\le M\) are weak-star sequentially compact on the sphere: the energy bounds their mass squared by \(2M\), limit points of the variations dominate the limiting variation, and the positive kernel truncated at height \(N\) is continuous, followed by monotone convergence. Every member charges no polar set by restriction and inner regularity. The other measure and \(L^p\) balls are weak-star compact or weakly compact as appropriate. The scattering column depends continuously on angular direction in the uniform norm and also on observation angle, so the images of these compact sets of measures are compact in \(L^2\). If a limiting residual has atom \(b\) at the true direction, its removal leaves true coefficient \(1-b\) of modulus at least \(1-|b|>c-|b|\); the strict case prohibits equality. Finally \(2\cos(kd\cdot x)+L\sin(k|x|)/(k|x|)\) with large real \(L\) has a smooth radial zero graph near \(k|x|=\pi\) by the uniform implicit function theorem. Its spectrum has two opposite equal atoms and an integrable density. This establishes attainment on a connected genus-zero solid with connected exterior.

For the Fourier energy identity see P. Mattila, *The Fourier transform and Hausdorff dimension*, section on finite energy, https://mat.uab.cat/manet/wp-content/uploads/2013/12/St_Feliu_Mattila.pdf . All bounds above use absolute energy before Fourier transformation.
