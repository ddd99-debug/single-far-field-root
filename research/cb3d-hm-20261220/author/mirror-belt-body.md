# A legal chambered realization of the real analytic belt

HM author geometric construction for (B1)–(B4). The original crossing geometry is (G) of geometry.md, with $M:x\mapsto-x$, $J:y\mapsto-y$, and prescribed axial direction $e_z$. We retain its hidden component, outer and inner circles and their complete germs. Only a distant strictly exposed belt is changed. The test in mirror-analytic-belt.md uses the true total of the **changed** body.

## 1. Choice of the planar section and scale

Start with the dimensionless body (G) at scale one. Fix $z_c$ strictly between $\sqrt{15}/4$ and $1$. At this height the entire cross-section of the wall in $(x,y)$ is a closed embedded analytic curve $\Gamma$ with strictly positive $x$, symmetric under $J$. Indeed it is parametrized by the circle $t^2+y^2=1-z_c^2$ on the signed unit sphere, which stays on the analytic side $t+1/4>0$. Its tangent never vanishes, by the signed fold construction, and the height projection from the wall is a submersion there. The inequalities of geometry.md put both sheets in $x>0$. In a small height interval this remains true uniformly.

For sufficiently small strict parameters of (G), $\Gamma$ is not a circle. At zero perturbation its first coordinate is $\tau(t^2+t+3/16)$, with $\tau=2/\sqrt{15}$, and $y=\pm\sqrt{1-z_c^2-t^2}$. A circle would have center $(x_0,0)$ by symmetry. The expression $(\tau(t^2+t+3/16)-x_0)^2+y^2$ has a nonzero quartic coefficient in $t$, so cannot be constant. Choose four nonconcyclic points and retain this property by small perturbation. The curve is regular and may also be kept strictly convex by choosing $z_c$ close enough to one and taking the perturbation sufficiently small. For the original parametrization with $t=R\cos\theta$, $y=R\sin\theta$, its signed turning determinant is $\tau R^2+O(R^3)$, uniformly positive for small $R$. On this compact circle the perturbation is small with any fixed number of derivatives because $t+1/4$ is bounded away from zero. Strict convexity of this planar section is not needed for the collar calculations, but makes the verification of nonrigidity immediate.

Now scale the body and the section by a fixed $b>0$ at the prescribed $k>0$, still writing $z_c,\Gamma$ for their physical versions. The operator in (B2) becomes, upon arclength rescaling, $b^{-2}(\partial_{\phi_0}^2+\kappa_0^2/4)+k^2$, where subscript zero denotes unit scale. The self-adjoint operator on the compact arclength circle with smooth bounded potential has discrete spectrum by compact Sobolev embedding and the bounded perturbation of the periodic Laplacian. Thus a countable set of scales is enough to exclude. Fix any other scale in a chosen positive finite open interval, for instance a large one. This gives (B2) without any claim of spectral simplicity or any gap for the two physical chambers.

## 2. Inserting the genuine belt

In the fixed tubular coordinates $(n,\phi)$ of the planar curve, and $Z=z-z_c$, the old wall is $n=f_0(Z,\phi)$ for sufficiently small $|Z|$, where $f_0$ is real analytic and $f_0(0,\phi)=0$. This follows by the analytic implicit function theorem at the cross-section, since the height is a submersion and $n$ crosses the wall in that plane. The fluid lies on $n>f_0$. Take a small fixed $\rho>0$ so that the chart extends through $|Z|<3\rho$ with all its relevant wall and nearby points at $x>0$ and positive clearance from $MA$. Let $\chi$ be even, one on $|Z|\le\rho$, zero on $|Z|\ge2\rho$ and analytic in each open transition, with flat joins. Set
$$
        f_T(Z,\phi)=f_0(Z,\phi)+\chi(Z)(F_T(Z)-f_0(Z,\phi)),
              \qquad F_T(Z)=-\epsilon Z^2 e^{-(T^2+Z^2)^{-1/3}} ,
$$
with any fixed small $\epsilon>0$. The resulting full belt is a real analytic surface through $Z=0$ for every $T>0$.


For clarity, a globally smooth ambient change realizing the insertion takes $n$ to $n+\chi_0(n)(f_T-f_0)$ and fixes $Z,\phi$, using a fixed smooth normal cutoff equal to one near all the affected walls and supported in the tube. This map is strictly increasing in $n$ for sufficiently small $\rho$ uniformly in $T$, since $f_0=O(Z)$ and $F_T=O(Z^2)$ on the real axis. It is identity outside the chart. The cutoff may be chosen so its support and its reflection are disjoint and miss the other body. The legal material and its full boundary remain smooth and connected, and its own exterior remains connected. Applying the reflected change on the disjoint reflected support gives an ambient diffeomorphism of the pair. The two original contours, their crossing angles, the disk and hidden component are fixed, and the material difference remains nonzero. The modified patch is strictly exposed, and its reflected image stays at a fixed positive distance inside the own fluid. In fact the height band above the old outer radius places the two materials in opposite open half-spaces. The old external cross-section can be followed around the planar section to infinity without entering the other body, and the pair diffeomorphism preserves this. Reflection $J$ preserves the construction, and arclength can be chosen with $J\Gamma(\phi)=\Gamma(-\phi)$.

For any fixed order, the real functions $F_T$ and their derivatives converge uniformly as $T\downarrow0$ to those of $-\epsilon Z^2 e^{-|Z|^{-2/3}}$ extended by zero at $Z=0$. Indeed a fixed number of differentiations costs only powers of $(T^2+Z^2)^{-1}$ near the origin and the exponential dominates every such power. Split a compact interval into a small neighborhood of zero and its complement. The same applies to the ambient maps and inverses. Thus the domains converge smoothly to a legal limit. In the truncated direct problem use the composition of the limit and current ambient maps to identify the domains, fixing the large sphere. The weak coefficients converge in operator norm by $C^1$ convergence, so the direct inverses are uniformly bounded near the limit. This supplies precisely the real uniformity used in mirror-belt-continuation.md. It does not assert a uniform complex radius in $Z$ for the wall or the pressure.

## 3. Excluding a local rigid symmetry

On the real analytic belt a rigid field tangent to any open piece is tangent everywhere on the connected belt and up to its central section. Write the field in planar and longitudinal components as
$$
      (a+\omega J_0 u+ Z B,\ c-B\cdot u),\qquad u=(x,y),
$$
where $J_0$ is rotation by $\pi/2$ in the plane. At $Z=0$, $F_T=F_T'=0$. Thus $a+\omega J_0\Gamma$ is tangent to the whole noncircular closed curve, forcing $a=\omega=0$. Indeed planar rigid orbits are lines or circles unless stationary. The normal covector on the belt is $(\nu,-F_T')$. Differentiating its pairing with the remaining field at $Z=0$ gives
$$
                \nu\cdot B-F_T''(0)(c-B\cdot\Gamma)=0.
$$
Differentiate along arclength to get $(\kappa+F_T''(0))B\cdot\Gamma'=0$. The curvature is nonconstant because the curve is not a circle, and its tangent changes direction on an open interval where the coefficient is nonzero. Thus $B=0$. Since $F_T''(0)=-2\epsilon e^{-T^{-2/3}}\ne0$, also $c=0$.

A proposed open patch of tangency in either transition component would extend by analytic identity to the entire transition, and with all derivatives to its end. At the adjacent belt edge all jets agree with the analytic continuation of the belt, hence imply the excluded rigid symmetry there. For the unchanged parts use geometry.md. In particular this construction does not use a planar or rotational patch to obtain the obstruction.

## 4. Final selection of $T$

After the scale, chart, support and $\epsilon$ have been fixed, choose all sufficiently small **positive** $T$ to fit the real intervals and the finite number of strip losses of mirror-belt-continuation.md. Those estimates have a common positive starting angular strip and constants independent of $T$ apart from the sizes of the data. Smallness for convergence is independent of those sizes. The comparison field evaluated near the belt comes from the reflected physical solution in a fixed interior neighborhood. Its complex extension has a radius depending only on that clearance and the fixed local coordinates. For instance use Green representation on a real interior ball of radius less than the clearance. The squared complex distances to its boundary stay off the branch cut in a smaller complex neighborhood, as do their source derivatives, regardless of the physical field values. Take $T$ small enough also for the path in (B8) in this comparison neighborhood. No estimate on the velocity or on an analytic continuation of its boundary values enters this selection.

This is an order of selection for finite legal bodies. The formula (B1) is used on a complete analytic open belt; the whole closed body is only asserted smooth. The nonanalytic joins outside the belt are **not** used by (B3). Likewise the argument does not depend on any negative result at the lower mixed rim. It uses the complete real plane problem of the changed body to supply the analytic width, the physical independence and the symmetry of the pressure. It leaves unrestricted analytic geometries outside this construction unresolved.

