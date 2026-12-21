# Finite compatibility rows on the projected exterior problems

In the common sphere experiment take $P=0$, $n$ a mirror-plane unit vector, $n^\perp$ an orthogonal unit vector in that plane, and
$$
       e_i=\cos\lambda_i\, n+\sin\lambda_i\, n^\perp,\qquad
                       0<\lambda_i\le\pi/12
$$
with $m\ge2$ distinct angles. We use $t=-n\cdot X$, $s=-n^\perp\cdot X$ for tangent calculations, so the line in that notation has slope $\lambda_i^{\rm jet}=\tan\lambda_i$. The outward rays use $t<0$. The unit sphere has center $O_\epsilon=-\cos\epsilon\,n-\sin\epsilon\,e_x$. Its two intersections with the $i$-th line are $0$ and
$$
    Q_i(\epsilon)=-2\cos\epsilon\,(e_i\cdot n)e_i .
$$
All these second points are different and none equals zero. At the symmetric position the reflected directions of the static lemma give, together with $e_i$, the distinct line slopes $\pm\tan\lambda_i$.

For each $i$ use a smooth solid torus $T_i$ of revolution with axis $\mathbb R e_i$, disjoint from this line, and a smooth meridian disk. Its meridian boundary parameter below can be transported from the unperturbed one by the specified smooth geometry. A complex scalar datum $f_i$ represents the **integral** against $\cos\phi_i$, with $x=\rho_i\cos\phi_i$. Let $W_i$ be the outgoing solution off $\overline T_i$ with trace $f_i\cos\phi_i/\pi$, or the decaying solution if the model frequency $K=0$. Smooth traces give smooth fields up to the torus. The functionals below are continuous on the output little Hölder spaces and have smooth kernels. For point derivatives this follows by the separated exterior Green formula. For far coefficients use the same formula first on a sufficiently large fixed sphere, then integrate the field and its normal derivative against smooth harmonics. These maps depend smoothly on the frequency near any positive value and on smooth small deformations of the tori: pull back to fixed smooth domains by smooth collar extensions supported away from the lines and the far sphere, use the invertible truncated form and local derivative estimates. At a fixed torus the same argument gives analyticity in $K$ through zero, using the frequency chapter's decaying normalization.

## 1. Independent reading coordinates on the full output space

Use the following scalar coordinates on each output.

* At $P$, the coefficients $y_{j,i}$ of $t^j$ in $\partial_x W_i(0,\lambda_i^{\rm jet}t,t)$ for $0\le j\le2m-2$.
* The value $z_i=\partial_x W_i(Q_i(\epsilon))$.
* The exterior multipole coefficients $c_{l,i}$ for $1\le l<m$, in one real angular harmonic per degree,
$$
         H_{l,i}(\omega)=\omega_x P_l'(e_i\cdot\omega).
$$
This is a degree $l$ spherical harmonic, for example by infinitesimal rotation of the zonal $P_l(e_i\cdot\omega)$. At positive frequency use the same normalization of the outgoing radial function for all $i$ in a given degree; at zero take $r^{-l-1}$. One normalization uniform through zero uses $h_l^{(1)}(K r)$ divided by $h_l^{(1)}(K R_b)$, extending to $(R_b/r)^{l+1}$ about a fixed large $R_b$. Use the $H_{l,i}$ coefficient at $R_b$ in that convention. The squared angular norms are identical for all $i$.

All these rows for each single output are independent. Test with the projection of a free point source at arbitrary $Y\in T_i$. The coefficients at the two axial points are the actual $x$ derivative and its directional derivatives on the axis, since the projected solution at a free axis reads exactly these quantities. Thus the leading singularities of the corresponding functions of $Y$ at $P$ are nonzero multiples of the derivatives $\partial_x\partial_{e_i}^j |Y|^{-1}$ of different degrees. They are nonzero since differentiating $-Y_x|Y|^{-3}$ along the axis $j$ times gives a nonzero coefficient of $Y_x$ near a nonzero axial point. The second intersection contributes a distinct point dipole. The coefficient functions for $c_{l,i}$ are regular and nonzero near both points. More precisely, they are analytic functions, **not identically zero** (they can vanish at individual points), with leading terms nonzero multiples of the homogeneous extensions of $H_{l,i}$. This follows by expanding the free kernel on the large sphere as a function of the pole inside. For detail, its angular projection solves the regular radial equation of degree $l$ in the pole radius, times the same harmonic by rotation invariance. The jump of radial derivative of the potential of this harmonic shell is a nonzero multiple of that harmonic. If the interior radial coefficient were zero, the exterior zero Dirichlet solution would be zero too, contradicting the jump. The regular solution has nonzero leading coefficient of order $l$ by the radial ODE. The first cosine projection leaves this angular pairing unchanged. Analytic continuation from $T_i$ in the ball off the two poles first eliminates all singular coefficients, then the remaining different harmonic degrees. This proves independence. Different tuple components are independent by taking inputs separately.

## 2. Intrinsic and centered-sphere identities

For traces obtained by projecting one field satisfying the true equations near $P$ and at infinity, the following independent universal relations hold.

* $y_j\in J_j$ of sp4-jets, since these are restrictions of a single homogeneous polynomial of degree $j$ in two variables. They impose $\sum_{j=0}^{m-2}(m-j-1)=m(m-1)/2$ conditions.
* At each $1\le l<m$, $(c_{l,i})_i$ must lie in the image of a single degree-$l$ harmonic paired with the $m$ functions $H_{l,i}$. That pairing has rank $l$. Indeed a relation among $P_l'(e_i\cdot w)$ for $w$ in the mirror disk is exactly a relation among the leading powers $(e_i\cdot w)^{l-1}$, since their lower terms follow by repeated planar Laplacians, with common coefficients, using $|e_i|=1$. Those powers have rank $l$ by Vandermonde. This supplies another $m(m-1)/2$ conditions. It applies to the actual total since the one prescribed plane has zero first cosine projection about all these axes. Only the scattering part contributes.

For fields vanishing on the spherical wall near $P,Q_i$, at $\epsilon=0$ the additional requirements are exactly the following **local** linear constraints on these rows: $z_i=0$ and, among the $y$ rows, membership in the triangular odd-pressure image of sp4-jets. Their number is $m+m(m+1)/2$. In fact sp4-jets computes this image and the triangular complement. In its convention take $R=\cos\epsilon$ and $\theta=-\epsilon$, so $R_\theta=1$; this is simply a smooth parameter substitution in all the local equations. At zero the constraints are independent by the first part and the local rank formulas. In total they give
$$
          D_m=m(m-1)+m+\frac{m(m+1)}2
                  =\frac{3m^2+m}{2}                              \tag{M1}
$$
independent complex constraints on the scalar output space. They apply in particular to every continued point source of the exterior sphere with the stated support restrictions. They also apply to the linear tests with arbitrary smooth Dirichlet amplitudes on the comparison apparatus, zero on the retained sphere patches. Those fields have a common continuation near $P$ and outside all the solids by (R6)–(R8), and the needed projected exterior problems are genuine outgoing ones.

## 3. The dimension at positive model frequencies

All arguments below are for the *same* fixed collection of tori and same unit sphere in the centered configuration. Let $Y$ be the tuple of complex $h^b$ spaces of meridian data with nonintegral $b=m_0+\alpha+3/2$ as in the operator estimates (here $m_0$ denotes the fixed regularity index, independent of the number of axes). Use a fixed comparison apparatus satisfying the full designated contact hypotheses. With complex Dirichlet amplitudes independent of the pressure, the diagonal elliptic preconditioner of axis-frequency §3 gives an analytic
$$
                 T_K=I+C_K:Y\longrightarrow Y
$$
with compact $C_K$, on a connected complex neighborhood of $0\le K\le2$. In this use the local principal block for each projection has its own nonzero row of designated weights. Every other active observation through a designated point satisfies the stated transversality conditions, including for the inverse endpoint and any radial path. Consequently the expansion and analyticity proof there apply to the finite block matrix, with all off-diagonal pieces compact. Only this linear complex operator on the fixed reference apparatus is used in the frequency argument.

On an open source ball $B_0$ with closure inside the strict allowed region in the sphere exterior, let $b_K(X)$ be the tuple of continued sphere Green columns for a point $X\in B_0$. The source sign or a common nonzero normalization does not affect the argument. Since the real point and all the inverse segments stay strictly within all projected solids, these are smooth functions of the output parameters, smooth in $X$ and analytic in $K$ in the same sense as in axis-frequency. Define
$$
       \mathcal T_K(f,a)=T_K f+\int_{B_0} b_K(X)a(X)\,dX,\qquad
             a\in L^2(B_0;\mathbb C).
$$
This is norm-continuous at zero with closed finite-codimensional image containing $\operatorname{im}T_K$. Its annihilators satisfy the pointwise tests on $B_0$ by continuity. The static and second-order calculations of cost3-static and cost3-lift give a cokernel dimension at most $D_m$ for small positive $K$. Their compactness step applies since $T_0$ is Fredholm and $Y^*$ injects into distributions by smooth density. The lower bound is (M1), by the independent rows above. Thus equality holds at some $K_*>0$.

Here is the precise continuation to the physical calibration interval. At $K_*$ write $d_*=\dim\ker T_{K_*}=\operatorname{codim}\operatorname{im}T_{K_*}$. Choose $d_*-D_m$ individual point columns in $B_0$ spanning the rest of the image of $\mathcal T_{K_*}$ modulo the range of $T_{K_*}$. This is possible since the projection of the span of all the point columns into the finite quotient contains the integrals, and conversely their point values are limits of averages. Append $D_m$ smooth columns completing the quotient, and $d_*$ smooth rows separating the kernel. The square analytic augmentation constructed from these fixed points, columns and rows, as in axis-frequency §4, is invertible at $K_*$ and hence except at isolated $K$. In particular a $K$ in the open physical calibration interval about one can be used. At this $K$ the joint annihilator of $T_K$ and all the sphere columns on $B_0$ has complex dimension at most $D_m$. It is exactly the span of the (M1) constraints.

In applying this result to physical real controls, a smooth complex density tuple $g$ which annihilates the point columns throughout the strict region containing the reference attachments automatically annihilates $T_K$. Indeed add the finitely many dual measures of axis-frequency §4. Their sum is still a compactly supported bounded functional on the truncated sphere energy space. The corresponding sphere solution is zero throughout that open region by the point tests. Extending comparison data inside the added material as there, the bilinear symmetry identity gives zero against the comparison output. The argument only requires vanishing in a component **containing the open attachments**, with every attached wall outside the sphere except its contact arcs in that same component. It requires no extension across a contact of a field of unknown regularity.

