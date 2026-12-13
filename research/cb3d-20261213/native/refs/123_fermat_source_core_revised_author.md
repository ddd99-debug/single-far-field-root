# An explicit three-dimensional convex source core for the single far field of a Fermat surface

## Statement

Let \(m\ge2\) be an integer and let
\[
    D_m=\{x\in\mathbb R^3:x_1^{2m}+x_2^{2m}+x_3^{2m}<1\}.
\]
At any prescribed \(k>0,d\in S^2\), use the coefficient-one plane \(e^{ikd\cdot x}\) and the full complex FF4 of its physical sound-soft scattering. Let \(K\subset\mathbb R^3\) be any compact set supporting any compactly supported complex distribution whose outgoing free-space potential has exactly this FF4. Write
\[
 \phi_0=\frac{\pi}{4m},\quad \eta_m=\frac{\tan\phi_0}{\sqrt{1-\tan^2\phi_0}},\quad
 h_m=\left[2\cos\!\left(\frac\pi4+\frac{\pi}{4(2m-1)}\right)\right]^{1-1/(2m)},\quad
 R_m=h_m\min\left\{\frac1{\sqrt2},\frac{\sqrt2-\eta_m}{\sqrt3}\right\}>0 .
\]
Then \(\overline B(0,R_m)\subset\operatorname{conv} K\). This lower bound holds also in the intersection of the convex hulls of **all** such source supports for the given one measurement. In particular every allowed CB comparison body with the same far field has the stated closed ball in \(\operatorname{conv}\overline B\), the convex hull of its compact material closure. No slab of width less than \(2R_m\), in any orientation or location and of unlimited lateral extent, supports an equivalent compact distribution. The conclusion scales and moves with the reference body under arbitrary Euclidean similarities.

More precisely, for every permutation of \((i,j,\ell)=(1,2,3)\), either choice of signs in \(n=(\pm e_i\pm e_j)/\sqrt2\), and every \(-1<t<1\), \(K\) meets a specified subset of the real two-plane \(L=\operatorname{span}\{n,e_\ell\}\). Set
\[
 r(\phi)=\left(\frac{1-t^{2m}}{2\cos(2m\phi)}\right)^{1/(2m)},\quad
 c(\phi)=\sqrt2\,r(\phi)\cos\phi,\quad b(\phi)=\sqrt2\,r(\phi)\sin\phi
 \quad (0\le\phi<\phi_0).
\]
The subset is the union of the ray \(\{u n+t e_\ell:u\ge c(0)\}\) and the circles in \(L\) centered at \(c(\phi)n+t e_\ell\) of radii \(b(\phi)\). Every point of this subset has coordinates \(un+w e_\ell\) satisfying
\[
             u\ge (1-t^{2m})^{1/(2m)}h_m,\qquad |w-t|\le\eta_m u .
\]
For example at \(m=2\), \(h_2=1\). No competitor contained in \(\rho D_m\) with \(\rho<h_m/2^{1/2-1/(2m)}\) gives the same data, regardless of its own topology, shape or smoothness constants beyond the original hypotheses. At \(m=2\) this ratio is \(2^{-1/4}\). The assertions are per fixed physical measurement and do not settle collisions between all larger general competitors.

## Proof

The reference is a bounded smooth connected convex body with smooth connected entire wall and connected own exterior, since its radial level function is positive homogeneous and the level gradient is nonzero. Translate and change orthonormal coordinates as needed; we prove the result in the displayed frame. Write \(s_f(x)=\langle f(y),\exp(ik|x-y|)/(4\pi |x-y|)\rangle\) for the outgoing potential of the source supported in \(K\). In the real unbounded component of \(G_{D_m}\setminus K\) it equals the actual scattered field by Rellich and continuation from infinity.

Fix \(n,t\) as in the statement, recording the signs by \(s_i,s_j\in\{\pm1\}\). On the complexified wall consider the exact curve
\[
  z(\phi)=s_i e_i\,r(\phi)e^{i\phi}
            +s_j e_j\,r(\phi)e^{-i\phi}+t e_\ell .
\]
Indeed \(z_i^{2m}+z_j^{2m}+z_\ell^{2m}=1\). The curve starts at the real wall point \(y_0=c(0)n+t e_\ell\) and leaves every compact set at the other end since \(r\to\infty\). It is real-analytic along every finite subarc, and lies on the smooth complexified wall there because its first two coordinates are nonzero. Its real part is \(c(\phi)n+t e_\ell\) and its imaginary part is \(b(\phi)(s_i e_i-s_j e_j)/\sqrt2\). Consequently for real \(y\), the kernel discriminant \(Q_y(z)=(z-y)\cdot(z-y)\) vanishes precisely on the indicated circle when \(\phi>0\), by taking real and imaginary parts. At \(\phi=0\) it vanishes only at \(y_0\).

If \(K\) avoids both the ray and the circles, the open real ray beyond \(y_0\) stays outside \(D_m\) and reaches infinity without meeting \(K\). A small ball about \(y_0\) misses the compact \(K\), and the exterior side of a small wall chart there is in the same unbounded common fluid with the exterior of the sources. Hence the physical real-germ trace of \(p+s_f\) on that chart vanishes. Its sharp \(p^\#+s_f^\#\), where the sharp means conjugating the coefficients and the real restriction, has zero trace as well. Both complexified restrictions vanish as holomorphic germs on the wall, by identity on a maximally totally real surface patch.

On any compact initial segment of the displayed curve, \(Q_y(z)\) is nonzero uniformly for \(y\in K\). Both restrictions continue along this segment using the square root pulled continuously from its positive value at the real starting point. To verify compatibility for a distributional source, subdivide the compact target segment into finitely many target neighborhoods so that the previous smooth source-dependent roots continue uniquely near the compact \(K\). This may also be done on a slightly enlarged compact source neighborhood by the uniform nonvanishing. The locally transported kernel is holomorphic in target and smooth in real sources with all finite derivatives, so distributional pairing transports the holomorphic germ. The sharp uses the negative exponential and conjugated source with the same initially positive real root. Thus the two continued zero traces persist along every finite part of the curve; no assumption about either field on another global sheet is needed.

Along the escaping end one has
\[
       z\cdot z= 2r^2\cos(2\phi)+t^2\in\mathbb R,\qquad
       Q_y(z)= 2r^2\cos(2\phi)+O_K(r).
\]
Here \(\cos(2\phi)\) stays bounded below by the positive \(\cos(2\phi_0)\) since \(m\ge2\). Every determination of \(\sqrt{Q_y}\), uniformly in a fixed bounded real neighborhood of \(K\), has modulus at least \(c r\) and imaginary part bounded by a constant there. This follows by expanding around the positive square root of \(2r^2\cos(2\phi)\), up to sign. The first real source derivatives of either root are \(O(1)\), and each order \(j\ge2\) is \(O_j(r^{1-j})\), by differentiating the square root of the quadratic. Signs of the continued branches do not affect these bounds. Consequently both transported kernels and all their finitely many needed source derivatives are \(O_{K,k,j}(1/r)\). More explicitly choose an initial compact curve segment past which the above positive-leading estimate holds on a fixed bounded neighborhood, then shrink the neighborhood of \(K\) for that compact initial segment. The two determinations already reached near \(K\) remain locally constant signs relative to the principal root throughout the tail on this fixed neighborhood. A single cutoff and the finite-order seminorm for the compactly supported distribution now give \(s_f(z),s_f^\#(z)=O(1/r)\) on their respective transported germs. But \(p(z)p^\#(z)=1\) identically. The two zero traces would make this product \(O(r^{-2})\), a contradiction. This proves the exact real support contact. It used neither symmetry of the prescribed direction nor a limit in frequency.

For a circle point \(y=u n+w e_\ell\) with center \(c n+t e_\ell\) and radius \(b\), one has \(u\ge c-b>0\) and \((u-c)^2+(w-t)^2=b^2\le(\tan\phi_0)^2c^2\). Maximizing the quadratic upper bound in \(c\) at fixed \(u\) gives \((w-t)^2\le\eta_m^2u^2\). The ray obeys the same inequality. For the other lower bound minimize \(c-b\) over \(\phi\). Apart from the constant \(\sqrt2[(1-t^{2m})/2]^{1/(2m)}\), the function is \((\cos\phi-\sin\phi)(\cos(2m\phi))^{-1/(2m)}\). Its logarithmic derivative is \(\tan(2m\phi)-\tan(\pi/4+\phi)\), negative then positive with its only zero at \(\pi/[4(2m-1)]\); the endpoint limit at \(\phi_0\) is infinite. At the minimizer \(\cos\phi-\sin\phi=\sqrt2\cos(2m\phi)\). Substitution yields \((1-t^{2m})^{1/(2m)}h_m\). The starting ray gives at least this same bound.

Set \(t=0\). For each real unit vector \(\xi\), let its component magnitudes, in descending order, be \(A\ge B\ge C\ge0\). Choose the pair \((i,j)\) carrying the largest two magnitudes and their signs so that \(\xi\cdot n=(A+B)/\sqrt2\). The support point just proved for this cap satisfies
\[
        \xi\cdot y
        \ge u\left((A+B)/\sqrt2-\eta_m C\right)
        \ge h_m\min\{1/\sqrt2,(\sqrt2-\eta_m)/\sqrt3\}.
\]
For the last step the linear functional \(L(A,B,C)=(A+B)/\sqrt2-\eta_m C\) on this ordered cone has \(L(v)/|v|\) taking values \(1/\sqrt2,1,(\sqrt2-\eta_m)/\sqrt3\) on its three generating rays \((1,0,0),(1,1,0),(1,1,1)\). The minimum of those three values is positive since \(m\ge2\). By linearity, nonnegative combination and the triangle inequality it lower bounds \(L(v)/|v|\) everywhere in the cone. The support function inequality in all real directions gives the stated closed ball in the convex hull of compact \(K\). An original open CB competitor \(B\) supplies a conormal single-layer source supported on its complete compact boundary by zero extension of its total field. Its closed convex hull \(\operatorname{conv}\overline B\) contains \(\operatorname{conv}\partial B\), so it contains the full closed test ball, including possible tangent points on its boundary. If its closure is in \(\rho\bar D_m\), the maximum \(n\cdot y\) there is \(\rho 2^{1/2-1/(2m)}\) by Hölder, while the required planar support contact has \(n\cdot y\ge h_m\). This excludes the indicated range. A rigid motion transports the entire proof and scaling changes all real support lengths by the scale factor. The argument and constants hold for every real \(k>0\) and every unit direction, with the exact physical incident coefficient.
