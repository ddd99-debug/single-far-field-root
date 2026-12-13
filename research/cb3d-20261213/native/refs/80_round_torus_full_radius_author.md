# Determination of an axially illuminated circular ring torus within the full class of circular ring tori

## Statement

Use a prescribed \(k>0,d\in S^2\) and the single plane \(p(x)=e^{ikd\cdot x}\) with coefficient one. The bodies are three-dimensional sound-soft materials with the original CB connected material, compact smooth connected one-sided entire wall and connected own exterior. Only the complex FF4 of this one incident plane is used.

Let \(D\) be a solid circular ring torus with major radius \(R\), minor radius \(a\), \(0<a<R\), whose axis is parallel to \(d\). If any other solid circular ring torus, with arbitrary position, axis, and radii, has the same complete far field, it equals \(D\). There is no smallness, frequency, or slenderness assumption. The conclusion comparing with another torus concerns the stated shape class.

More generally choose axial coordinates with \(\rho\) distance to the axis and height \(z\) measured from the plane of the core circle. Write \(c=a^2/(2R)\) and
\[
 K=\{(\rho,z):(\rho-(R-c))^2+z^2\le c^2\}
\]
rotated about that axis. The actual physical field of \(D\) continues as a single-valued real analytic Helmholtz solution throughout the complement of \(K\), agreeing in its whole original fluid. The measured scattering therefore has a smooth equivalent source in *every* neighborhood of \(K\). Conversely, the convex hull of the support of any compactly supported distribution producing this same scattered far field must contain the entire core circle of \(D\). These conclusions also apply to comparisons with an arbitrary legal CB body via its actual source. An equivalent source need not have a distributional extension supported exactly on \(K\). General CB uniqueness remains open.

## Proof

Translate and rotate coordinates so the axis is the \(z\)-axis, \(d=e_3\), and the core circle is at height zero. A fixed constant phase acquired by the incident plane on translation can be divided out in all compared fields and restored at the end. Rigid covariance preserves equality of the measured patterns. Rotation about this axis preserves the original incident wave and the torus, so exterior uniqueness makes its field independent of azimuth. Put \(\alpha=\rho+iz,\ \beta=\rho-iz\), considered as independent complex variables, and \(\psi=\sqrt{\rho}\,U\) for \(\rho>0\). Direct substitution in \(U_{\rho\rho}+\rho^{-1}U_\rho+U_{zz}+k^2U=0\) gives
\[
 \psi_{\alpha\beta}=-\tfrac14\bigl(k^2+(\alpha+\beta)^{-2}\bigr)\psi .        \tag{1}
\]

**A product of characteristic neighborhoods for the actual exterior field.** By analytic elliptic boundary regularity for analytic Dirichlet data on a real analytic noncharacteristic boundary, the actual solution extends across the wall into a real collar. Equivalently use analyticity up to the analytic wall, analytic Cauchy data there, and the analytic Cauchy problem. Local extensions agree on normal collar overlaps by uniqueness. Compactness gives a uniform width. This uses only the local analytic Dirichlet regularity theorem. [Morrey and Nirenberg](https://doi.org/10.1002/cpa.3160100204)

Choose \(a_0<a\) sufficiently close that the continued scattered field \(s=U-p\) solves the exterior problem outside the concentric coaxial torus of cross-section radius \(a_0\), with its actual continued Cauchy data and the original radiation condition. The full outgoing Green representation there contains a single and a double layer on this new surface. All their real Cauchy densities are rotation-invariant (complex valued), and no zero trace is imposed on this new surface.

We specify the complex continuations of that representation that will be needed. In a fixed observation meridian at azimuth zero the characteristic squared distance to a real source circle \((r',z')\), with angular parameter \(\eta=e^{i\phi}\), is
\[
 Q=\rho^2+r'^2+(z-z')^2-\rho r'(\eta+\eta^{-1}).
\]
The source has \(r'\ge R-a_0>0\). For \(\rho\ne0\) the two zeros in \(\mathbb C^*_\eta\) are distinct unless
\[
 (\rho-r')^2+(z-z')^2=0\quad\hbox{or}\quad
 (\rho+r')^2+(z-z')^2=0.
\]
Equivalently, \(\alpha\) is one of \(\pm r'+iz'\) or \(\beta\) one of \(\pm r'-iz'\). Consider a simply connected product in logarithmic variables
\[
 \alpha=R+a e^{i\theta+x},\qquad \beta=R+a e^{-i\theta+y}                    \tag{2}
\]
where \(\Re\alpha,\Re\beta>0\) and \(|\alpha-R|,|\beta-R|>a_0\). Neither discriminant condition holds. The artificial source has \(|r'+iz'-R|=a_0\); the mirrored sources have negative real part. The product used below contains \(x=y=0\) and a real physical germ at the original wall, reached in the exterior of the artificial source.

The angular integral continues along every path in this product. Here are details allowing the path to cross projections of the original real angular contour. For each real source meridian parameter the two moving simple zeros in \(\mathbb C^*\) avoid each other and \(0,\infty\). Along a piecewise smooth compact path they can be followed and an isotopy moving these two points, fixing neighborhoods of \(0,\infty\), transports the unit circle away from them. Locally the isotopy is given by cutoff vector fields equal to the velocities of the points on disjoint coordinate disks. Subdivision gives the entire transport. The contours and the continued square root on them vary continuously with the meridian parameter on local patches, by the same construction, starting from the positive physical root at the real base. One may use a finite partition in the real meridian parameter, fixed throughout. Locally in target space the final contours can be kept fixed, uniformly away from the punctures on each compact patch, and the kernel is holomorphic there. Contour homotopies preserve the integral on the lifted surface, including \(d\eta/(i\eta)\); the source-normal derivative in the double layer is a rational angular factor times holomorphic functions of the same root, with the same possible punctures. This gives continuation of the actual angular integrals, including their meridian integration, along each such path. Monodromy on the simply connected logarithmic product yields single-valued germs there. Multiplication by \(\sqrt{\rho}\) is holomorphic with the original sign since \(\Re\rho>0\). Equation (1) continues by the identity theorem.

**A Volterra reflection with no finite logarithmic-depth cutoff on the outer radial side.** Fix a real angle \(\theta\) and \(L>0\) such that \(R+a e^t\cos\theta>0\) for \(-L\le t\le L\). In (2) use a complex rectangle about \([-L,L]\) in each variable, made sufficiently narrow that \(\Re\alpha,\Re\beta>0\). Use it symmetrically about zero, enlarging \(L\) slightly if necessary when evaluating an endpoint. The coefficient in \(\Psi_{xy}=W(x,y)\Psi\) for \(\Psi(x,y)=\psi(\alpha,\beta)\) is holomorphic throughout both rectangles by (1). On the initial subrectangles with \(\Re x,\Re y>-\delta\) choose \(\delta>0\) so \(a e^{-\delta}>a_0\); the preceding actual period construction applies. In that initial product the physical zero boundary gives \(\Psi(x,-x)=0\) near zero by the identity theorem on the line \(x=-y\), starting with \(x\) purely imaginary. Put \(f(x)=\Psi(x,0), g(y)=\Psi(0,y)\). Both are known on the initial one-variable rectangle and \(f(0)=g(0)=0\).

To obtain \(g(-u)\) at all \(u\) in the rectangle with \(\Re u>0\), solve for \(T_u(r,s)\) on the *entire* real unit square by
\[
 T_u(r,s)=f(ru)-f(su)
 +\int_s^r\!\int_0^s (-u^2)W(vu,-tu)T_u(v,t)\,dt\,dv.                      \tag{3}
\]
For \(u\) near zero this is the integral identity for \(\Psi(ru,-su)\), obtained by integrating the mixed derivative and using \(\Psi(su,-su)=0\). The straight segments are inside the chosen rectangles. On compact \(u\)-sets let \(M\) bound \(|u^2W|\). In the \(n\)-fold operator iterate all the inner time variables are ordered \(0\le t_n\le\cdots\le t_1\le s\); the signed outer intervals have absolute length at most one. Its norm is at most \(M^n/n!\). The convergent Neumann series gives uniqueness and holomorphic dependence on \(u\). Set \(g(-u)=T_u(0,1)\). Interchanging \(x,y\) and \(W(x,y),W(y,x)\) similarly gives \(f(-u)\) from \(g(u)\). The new definitions agree with the initial ones on the relevant connected overlap by the identity theorem from small \(u\). They yield holomorphic \(f,g\) throughout the two rectangles. The full solution is now obtained by the convergent characteristic integral equation
\[
 \Psi(x,y)=f(x)+g(y)+\int_0^x\!\int_0^y W(s,t)\Psi(s,t)\,dt\,ds .
\]
On compact subrectangles its iterates along straight segments are bounded by \((M'|xy|)^n/(n!)^2\). It agrees with the original solution in the initial product by characteristic uniqueness.

Take a real meridian point \(\rho+iz=R+r e^{i\theta}\), \(0<r<a\). The constructed solution covers that point with \(x=y=\log(r/a)\) if
\[
                  R+(a^2/r)\cos\theta>0 .                                    \tag{4}
\]
Indeed the real radial segments at all logarithmic distances between \(\pm|\log(r/a)|\) are strictly in the right \(\rho\)-half-plane, so \(L\) can be chosen slightly larger. Adjacent angular charts agree on the real exterior collar. On every common angular radial interval leading from that collar, uniqueness of analytic continuation along the radial segment gives the same real solution throughout; smaller angular intervals cover and have the same property. This gives a single-valued real analytic extension also around a full azimuth or meridian period, because the charts after a complete turn agree with the identical physical collar on those rays. Equality (1) implies the physical PDE there. The exceptional closed set is exactly the rotated disk \(K\) in the statement, since failure of (4) is \(r^2+(a^2/R)r\cos\theta\le0\), including the core point \(r=0\). The axis itself is outside \(D\). The real extension glues to the original solution on the whole of its own exterior. For any neighborhood of \(K\), cut the continued scattered field to zero near \(K\) using a smooth cutoff that is one outside that neighborhood (the transition can be compact). The cutoff field is outgoing; its \((-\Delta-k^2)\)-image is a smooth compactly supported source in the neighborhood and produces its exact measured far field by outgoing uniqueness.

**The core circle is forced by the data.** Suppose a compact distributional source giving the torus datum were supported strictly below \(n\cdot c_0-\epsilon\) for a unit \(n\) and a maximizing core point \(c_0\). It is enough first to consider \(n\) with nonzero horizontal projection and then take limits. Use the real meridian plane through \(c_0\) and the axis. It contains \(n\); choose a unit \(e\) in that plane perpendicular to \(n\) with \(d\cdot e<0\), which is possible since the horizontal projection is nonzero. The supporting point \(c_0+a n\) is on the actual torus. In the separated cap the total field of the compact source agrees with the actual exterior field by Rellich and continuation from the outer half-space. Its trace vanishes on the local meridian circle arc there. Complexify the arc on
\[
 Z(s)=c_0+a n\cosh s+i a e\sinh s,\quad s\ge0.
\]
Near \(s=0\) vanishing follows by the one-complex-variable identity theorem from purely imaginary \(s\). For every real \(s\) the real characteristic circle stays at \(n\)-height at least \(n\cdot c_0+a e^{-s}\), strictly above the source. Its roots continue on the compact source neighborhood throughout this path. For large \(s\), the real part of \((Z-y)^2=a^2+(c_0-y)^2+2a\cosh s\, n\cdot(c_0-y)+2ia\sinh s\,e\cdot(c_0-y)\) is bounded below by a positive multiple of \(e^s\) and its modulus above by a multiple of \(e^s\), uniformly on a fixed compact test support around the source. Every fixed finite number of \(y\)-derivatives of the continued kernel is bounded by a polynomial in \(e^s\) times \(\exp(Ce^{s/2})\). A compact distribution has finite order there. The prescribed incident plane has modulus \(\exp(ka|d\cdot e|\sinh s)\) and cannot be canceled. This contradicts the continued zero identity. The support function inequalities for all \(n\), including vertical by continuity, give the claimed convex hull inclusion.

**Identifying the core of a second torus.** Coordinates centered on the reference axis make its far field invariant under rotations about that axis. For any equal-data physical body the angular Killing derivative of its field is zero on an outer real region: the exterior real field there is the same as the rotationally invariant reference field by Rellich. This derivative is a Helmholtz solution on its connected own exterior and vanishes everywhere there. On the wall it is \((X\cdot\nu)q\). The conormal is nonzero on a dense subset, since zero Cauchy data on an open patch would give the identically zero field by extension by zero and unique continuation. Thus \(X\) is tangent to the whole compact smooth wall and its flow preserves the body. A circular ring torus has a unique rotation axis. For instance its volume centroid is its center and its central second moments along its axis and each transverse direction are unequal: averaging the circular cross-section with weight \(R+x\) gives \(\mathbb E[z^2]=a^2/4\) and \(\mathbb E[\rho^2]/2=(R^2+3a^2/4)/2>a^2/4\). The simple central eigenaxis determines the rotation line. Thus a competing circular torus has the same axis as the reference.

Each core circle must belong to the convex hull of the other torus's \(K\), by using equivalent sources in arbitrary shrinking neighborhoods and the proven lower bound. The largest horizontal radius of \(K\) is \(R\), attained at a unique point in each exposed horizontal direction, at its own core-plane height. The exposed face of its convex hull in that direction consists of that same point. Applying the two inclusions first gives equal major radii and then equal axial heights. Hence the core circles coincide.

**Two different minor radii are impossible.** Suppose they are \(a<b<R\) about this common circle. Put \(u=\alpha-R,\ v=\beta-R\). Taking \(\theta=0\) permits arbitrarily large \(L\) in (3). Consequently each actual weighted field is holomorphic locally around every point of the entire positive \(u,v\) quadrant on one real-analytic branch there, agreeing with its physical exterior germ. The constructions for nested rectangles agree on their overlaps by the identity theorem from the physical germ. The two fields coincide on this whole quadrant: in the common real exterior their holomorphic germs agree (the real meridian is maximally totally real), hence they agree near \(u=v>\!b\) and continue throughout the connected quadrant. Write the common field there as \(B(P,Q)\), using real variables \(u=e^{P+Q},\ v=e^{P-Q}\). Its zero traces on the physical circles imply, by the one-variable identity theorem in \(u\) on \(uv=a^2\) and \(uv=b^2\),
\[
 B(\log a,Q)=B(\log b,Q)=0\qquad(Q\in\mathbb R).
\]
The local identity at \(u=v=a\) or \(b\) follows from the actual real meridian circle arc, in its analytic collar. From (1),
\[
 B_{PP}-B_{QQ}+V(P,Q)B=0,\qquad
 V=e^{2P}\left(k^2+(2R+2e^P\cosh Q)^{-2}\right)>0 .                         \tag{5}
\]

In the strip \(\log a\le P\le\log b\), \(V,V_Q\) are uniformly bounded. Evolving in \(Q\) with the two homogeneous Dirichlet boundaries gives
\[
         |B_P(\log b,Q)|\le C e^{C|Q|}.                                    \tag{6}
\]
Indeed, integrate \((|B_Q|^2+|B_P|^2+|B|^2)/2\) over that fixed \(P\)-interval. Both endpoint fluxes vanish, and the absolute derivative is bounded by a constant times the energy. Do the same for \(B_Q\), which has zero endpoint values and a source \(V_Q B\) in its differentiated wave equation. The sum of both energies grows at most exponentially in \(|Q|\) by Gronwall, with finite initial values by analyticity on a compact interval. The equation bounds \(\|B_{PP}\|_2\) by \(\|B_{QQ}\|_2+C\|B\|_2\). The one-dimensional \(H^1\) trace estimate for \(B_P\) proves (6). These energy estimates apply to the real and imaginary parts.

Now evolve in \(P\) from \(P_b=\log b\), with \(B=B_Q=0\) there. In (5), \(V\ge k^2b^2\) for \(P\ge P_b\), and \(V_P\le2V\) by differentiating the positive displayed expression. To bound a fixed interval \([Q-1,Q+1]\) at \(P\), integrate the energy density \((|B_P|^2+|B_Q|^2+V|B|^2)/2\) on its backward wave cone, whose horizontal slices shrink at speed one at both ends. Integration by parts in \(Q\) gives nonpositive boundary contributions by \(2|B_P B_Q|\le|B_P|^2+|B_Q|^2\). The interior contribution is \(\frac12\int V_P |B|^2\le2E\). At \(P_b\) the cone interval has length \(2(1+P-P_b)\) and \(|Q'|\le |Q|+1+P-P_b\). Using (6), Gronwall, and the one-dimensional Sobolev bound on the final interval gives for constants depending only on the fixed configuration
\[
       |B(P,Q)|\le C(1+P-P_b)^{1/2}\exp(C(|Q|+P-P_b+1)).                    \tag{7}
\]
In particular the true weighted field grows at most polynomially in \(u\) as \(u\to+\infty\) with any fixed positive \(v=v_0>b\).

For this same ray the actual three-dimensional observation point is
\[
 Z=(R+(u+v_0)/2)n-i(u-v_0)d/2
\]
for a horizontal unit \(n\). Its characteristic circle for \(u\ge v_0\) stays at horizontal support height at least \(R+v_0>R+b\). Thus the ordinary true outer-torus single layer on its physical lift represents the same field as (7), by continuation from \(u=v_0\). Uniformly over its real compact source, \(\Re (Z-y)^2\ge c_1u\) for large \(u\) and \(|(Z-y)^2|\le C_1u\). This follows by expanding with leading coefficient \(v_0+R-n\cdot y\) in the real part. Its scattered potential is bounded by \(C\exp(C\sqrt u)\). But the original unit plane is \(\exp(k(u-v_0)/2)\); the factor \(\sqrt{\rho}=\sqrt{R+(u+v_0)/2}\) does not remove this exponential growth. This contradicts (7). The two minor radii therefore coincide, completing the stated determination.