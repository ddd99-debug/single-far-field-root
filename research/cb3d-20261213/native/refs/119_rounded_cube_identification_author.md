# Quantitative identification of smoothly rounded cubes at bounded wavelength-scale ratio

## Statement

Fix the physical wave number \(k>0\) and unit incident direction \(d\). Let \(D_m=\{x:\sum_{i=1}^3 x_i^{2m}<1\}\), \(m\ge2\). Define \(p_m=2m,\ q_m=p_m/(p_m-1),\ \phi_0=\pi/(4m),\ \eta_m=\tan\phi_0/\sqrt{1-\tan^2\phi_0}\), write \(h_m=[2\cos(\pi/4+\pi/(4(2m-1)))]^{1-1/(2m)}\), and put
\[
 b_m=\frac{h_m}{\sqrt2}\left(1-\frac{\eta_m}{\sqrt2}\right),\qquad
 L_m=\sqrt{\frac23}\frac{b_m}{1-b_m}.
\]
For the actual single FF4 of \(D_m\) the intersection \(C(F)\) of the convex hulls of **all** compact supports of outgoing free-space source distributions for \(F\) satisfies
\[
             b_m\bar D_m\ \subset\ C(F)\ \subset\ \bar D_m .
\]
One has \(0<b_m<1,\ b_m=1-O(1/m)\), and \(C(F)\) tends to the entire closed unit cube in Hausdorff distance as \(m\to\infty\), uniformly in both \(k>0\) and \(d\). In fact an explicit \(O(1/m)\) Hausdorff bound holds uniformly. The same inclusions hold about the true center and in the true frame after any Euclidean similarity.

Let \(A=c+sO D_m\), \(O\) orthogonal and \(s>0\). If \(ks<L_m\), then every **convex original** competitor \(B\) giving the same full complex far field must contain \(A\) as an open set. Thus if it is also known to have volume at most \(|A|\), it equals \(A\). The containment conclusion requires no volume, diameter, placement or regularity bound on this convex competitor.

For each \(K_0<\infty\) there is an integer \(M(K_0)\) such that any \(A=c+sO D_m\) with \(ks\le K_0\) and \(m\ge M(K_0)\) is uniquely identified within the class of **all** \(c'+s'O'D_n\), \(n\ge M(K_0)\), regardless of the other body's unknown scale, orientation or position. Two exponents may be different. Also, a class allowing unbounded dimensionless sizes can be identified pairwise if each of its members satisfies its own strict inequality \(ks<L_m\). These are smooth reference and competitor results at the original single physical plane. They leave general CB open.

## Proof

We include the full physical source-contact proof below. It guarantees, for every compact real source support \(K\) realizing \(F\), every \(-1<t<1\), each signed coordinate bisector \(n=(\pm e_i\pm e_j)/\sqrt2\) and the remaining axis \(e_\ell\), a point \(y=u n+w e_\ell\in K\) with
\[
         u\ge h_m(1-t^{2m})^{1/(2m)},\qquad |w-t|\le\eta_m u.
\]
This simultaneously accounts for the access ray and the real characteristic circles on the complex wall curve. It applies to arbitrary finite-order sources, hence in particular to any matching physical complete wall source.

For a unit vector \(\xi\), write its ordered component magnitudes as \(a\ge b\ge c_0\ge0\). Choose \(i,j\) carrying its two largest magnitudes, and signs so \(\xi\cdot n=(a+b)/\sqrt2\). Given \(0\le v<1\), let \(t\) have magnitude \(v\) and the sign of \(\xi_\ell\) (arbitrary if that component is zero). At the supplied point,
\[
 h_K(\xi)\ge \xi\cdot y
 \ge c_0 v + h_m\big((a+b)/\sqrt2-\eta_m c_0\big)(1-v^{2m})^{1/(2m)} .
\]
The parenthetical coefficient is positive: \(a+b\ge2c_0\), \(\eta_m<1\), and not all components vanish. Maximizing over \(v\) by \(\ell^p\) duality gives the \(q_m\) norm of \(c_0\) and \(h_m((a+b)/\sqrt2-\eta_m c_0)\). The latter is at least \(b_m(a+b)\), hence at least \(b_m(a^{q_m}+b^{q_m})^{1/q_m}\). The expression for \(h_m\) implies \(0<h_m\le 2^{1/2-1/(2m)}<\sqrt2\) (or evaluate the minimum at the real starting point in the appended proof). Also \(0<\eta_m<1\). Thus \(0<b_m<1\) and
\[
                     h_K(\xi)\ge b_m\|\xi\|_{q_m}
                              = h_{b_m\bar D_m}(\xi).
\]
Intersection over all \(K\) gives the lower inclusion. The genuine wall source supplies the upper one. In the closed formula for \(h_m\), \(\pi/[4(2m-1)]=O(1/m)\), \(\log h_m=\log\sqrt2+O(1/m)\) and \(\eta_m=O(1/m)\). Finally \(3^{-1/(2m)}[-1,1]^3\subset\bar D_m\subset[-1,1]^3\). Squeezing between concentric cubes gives the uniform rate, including for arbitrary varying \(k,d\).

Normalize the similarity of \(A\); the physical wave number becomes \(ks\), with an irrelevant common unit phase when translating coordinates (multiplying the transformed total field by its inverse restores a coefficient-one plane). All estimates above were uniform in direction. If \(B\) is convex and matches the datum, its closed convex material contains \(b_m\bar D_m\), by its genuine wall source. In particular the common material interiors contain the origin. The union of their two closed convex bodies is star shaped about the origin. Every point outside both can escape radially outward while staying outside; all such rays join the same connected far exterior. The common fluid therefore has just its unbounded component.

If \(D_m\) has a material point outside \(\bar B\), \(W=D_m\setminus\bar B\) is nonempty. The actual \(B\)-field vanishes on its whole boundary: on its own wall by Dirichlet, and on points of \(\partial D_m\) in \(G_B\) by equality from the connected common exterior and continuity. It is nonzero in some open subset of \(W\) by its own connected exterior, unique continuation and its actual incident plane. Its restriction lies in \(H^1_0(W)\), including possible contacts, by taking signed truncations of each real quadrature at levels \(\pm\epsilon\); these have compact support in \(W\) and converge in \(H^1\) since the field is smooth in its own fluid and smooth up to its true wall on bounded sets. It gives a nonzero Dirichlet eigenfunction with eigenvalue \((ks)^2\).

The whole \(W\) is in the shell \(D_m\setminus b_m\bar D_m\). In polar coordinates each shell interval is \((b_m R,R)\), with \(R=(\sum_i\theta_i^{2m})^{-1/(2m)}\le\sqrt3\). A smooth compactly supported test \(u\) on the shell satisfies by integrating from the outer zero value
\[
 \int_{b_m R}^R |u|^2 r^2\,dr
 \le \frac{(1-b_m)^2 R^2}{2b_m^2}
              \int_{b_m R}^R |\partial_r u|^2 r^2\,dr .
\]
Indeed pointwise use \(|u(r)|^2\le(R-r)\int_{b_mR}^R |u'|^2\), then bound the weight above by \(R^2\) on the left and below by \(b_m^2R^2\) on the right. After integrating in \(\theta\) and taking closure this yields Rayleigh quotient at least \(L_m^2\) for every nonzero shell function in \(H^1_0\). Zero extension from \(H^1_0(W)\) into the shell is allowed by the defining compact-test approximation. This contradicts \(ks<L_m\). Therefore \(D_m\subset\bar B\) and by openness \(D_m\subset B=\operatorname{int}\bar B\). A strict inclusion of these smooth regular open convex sets gives a positive volume difference. This proves the containment and volume conclusions.

For two rounded cubes satisfying their own strict tests apply the result twice, obtaining equality. To make the second scale genuinely unrestricted in the bounded-window formulation, fix \(M\) so large that \(b_j\ge1/2\) and \(L_j>2\sqrt3 K_0\) for all \(j\ge M\). This is possible by the limit above. For a matching \(B=c'+s'O'D_n\), the intersection \(C(F)\) contains a ball of radius \(b_n s'\), by the lower inclusion for \(B\) and the unit ball inside \(D_n\). It lies in a ball of radius \(\sqrt3\,s\) about \(c\), by the upper inclusion for \(A\). Therefore \(s'\le2\sqrt3\,s\) with no prior assumption on \(s'\). Both strict conditions now hold. All arguments compare the same complete pattern, obtained from just one physical plane.

### Complete derivation of the real source contacts

In this appendix \(r(\phi)=[(1-t^{2m})/(2\cos(2m\phi))]^{1/(2m)}\), \(c(\phi)=\sqrt2r(\phi)\cos\phi\), \(b(\phi)=\sqrt2r(\phi)\sin\phi\), \(0\le\phi<\phi_0\). The test consists of the real ray \(u n+t e_\ell,\ u\ge c(0)\), and the real circles of radius \(b(\phi)\) about \(c(\phi)n+t e_\ell\) in the plane spanned by \(n,e_\ell\). Here \(p=e^{ikd\cdot x}\).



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
For the last step the linear functional \(L(A,B,C)=(A+B)/\sqrt2-\eta_m C\) on this ordered cone has \(L(v)/|v|\) taking values \(1/\sqrt2,1,(\sqrt2-\eta_m)/\sqrt3\) on its three generating rays \((1,0,0),(1,1,0),(1,1,1)\). The minimum of those three values is positive since \(m\ge2\). By linearity, nonnegative combination and the triangle inequality it lower bounds \(L(v)/|v|\) everywhere in the cone. The support function inequality in all real directions gives the closed ball of radius \(h_m\min\{1/\sqrt2,(\sqrt2-\eta_m)/\sqrt3\}\) centered at zero in the convex hull of compact \(K\). An original CB competitor supplies its complete compact conormal single-layer source by zero extension of its total field (the precise sign is immaterial to the support). If its closure is in \(\rho\bar D_m\), the maximum \(n\cdot y\) there is \(\rho 2^{1/2-1/(2m)}\) by Hölder, while the required planar support contact has \(n\cdot y\ge h_m\). This excludes the indicated range. A rigid motion transports the entire proof and scaling changes all real support lengths by the scale factor. The argument and constants hold for every real \(k>0\) and every unit direction, with the exact physical incident coefficient.
