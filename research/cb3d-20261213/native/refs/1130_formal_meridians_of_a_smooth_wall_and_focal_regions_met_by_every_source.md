# A focal region in a real plane forced by one formal meridian of a smooth wall

## Statement

Fix the original smooth sound-soft CB problem in three dimensions, a prescribed \(k>0\), one coefficient-one plane \(p(x)=e^{ikd\cdot x}\) with prescribed \(d\in S^2\), and its full complex FF4 \(F\). Write \(D\) for a realization. Let \(b\in\partial D\) have exterior unit normal \(u\) and suppose the open ray \(b+(0,\infty)u\) is in the exterior of \(\bar D\). This includes every supporting-plane contact. Choose a unit tangent \(v\) and a unit \(n\perp u,v\).

Suppose a real analytic planar curve \(\gamma\), with \(\gamma(0)=b\) and nonzero tangent parallel to \(v\), has infinite-order contact with the true wall. In local defining-function notation \(\rho(\gamma(s))=O(|s|^N)\) on the real axis for every \(N\). Suppose \(\gamma\) has a holomorphic parametrization continuing along both imaginary half axes with
\[
 \gamma(\pm it)=b+G(t)u\ \pm iT(t)v,\qquad t\ge0 ,
\]
where \(G,T\) are continuous and real, \(G(0)=T(0)=0\), \(T\ge0\), \(G(t)\to+\infty\), and \(\limsup_{t\to\infty}T(t)/G(t)<1\). Define a closed set in an actual real plane by
\[
 W=\{b+Xu+Zn:\ (X-G(t))^2+Z^2=T(t)^2\ \text{for some }t\ge0\}.
 \tag{1}
\]
Every compact distribution with outgoing far field \(F\) has support meeting \(W\). In particular **every wall** producing this column meets \(W\), with all the original topologies allowed. Its measured convex scattering support \(C_F\) also meets \(W\).

For the outgoing quadrature \(V_\zeta(\theta)=(\zeta F(\theta)+\bar\zeta\,\overline{F(-\theta)})/2\), \(|\zeta|=1\), the same conclusions hold whenever
\[
 \limsup_{t\to\infty}\ \max_{\pm}
 \big| g_\zeta(\gamma(\pm it))\big|>0,\qquad
 g_\zeta(z)=(\zeta e^{ikd\cdot z}+\bar\zeta e^{-ikd\cdot z})/2.
 \tag{2}
\]
In particular when \(T(t)\to\infty\), (2) holds except possibly when \(d\perp u,v\) and \(\Re(\zeta e^{ikd\cdot b})=0\).

Two explicit consequences have only real geometric hypotheses at the starting point.

* For the formal parabola \(\gamma(s)=b+sv-\kappa s^2u/2,\ \kappa>0\), the required set is
\[
 W_p=\{b+Xu+Zn:\ X\ge \kappa Z^2/2-1/(2\kappa)\}.
 \tag{3}
\]
* For the formal ellipse \(\gamma(s)=b+A(\cos s-1)u+B\sin s\,v,\ A>B>0\), put \(f=\sqrt{A^2-B^2}\). The required set is
\[
 W_e=\{b+Xu+Zn:\ A+X\ge f\sqrt{1+Z^2/B^2}\}.
 \tag{4}
\]
Thus every realizer and the measured convex scattering support reach at least the directional height \(u\cdot b-1/(2\kappa)\) or \(u\cdot b-A+f\), respectively.

If \(b\) is a support point and the same parabola or ellipse has formal contact for every unit tangent \(v\) with fixed parameters, then \(C_F\) and each \(C_{V_\zeta}\) meet the closed normal segment from the vertex \(b\) to the depth \(1/(2\kappa)\) or \(A-f\), respectively. In particular, if two opposite supporting poles \(c\pm Au\) have these formal elliptic meridians of semiaxes \(A,B\), every one of those data-defined convex sets contains the entire segment \([c-fu,c+fu]\). Geometric assumptions are only on the indicated jets and the real rays. There is no solid ellipsoid hypothesis.

## Proof

The condition \(G(t)-T(t)\to+\infty\) makes the union (1) closed, by compactness of bounded parameter intervals. It contains \(b+[0,\infty)u\) since the continuous function \(G+T\) starts at zero and tends to infinity. Suppose the compact support \(K\) of a proposed equivalent source \(\sigma\) misses \(W\). The ray, including its start, misses \(K\). On the exterior side of a real neighborhood of \(b\), its outgoing potential \(s_\sigma\) represents the genuine scattered field. Indeed Rellich gives equality outside a large ball and unique continuation follows the open normal ray in the original exterior and off \(K\). A small wall chart disjoint from \(K\) has a connected exterior side containing a terminal piece near \(b\) of that ray. Consequently \(p+s_\sigma\), analytic across the wall in this chart, vanishes on the whole local wall patch by its exterior trace. Comparing each real \(\gamma(s)\) with its smooth normal projection onto the patch shows \((p+s_\sigma)(\gamma(s))=O(|s|^N)\) for every \(N\). Here the distance is bounded by a constant times the absolute value of the local defining function, and the analytic gradient is locally bounded. The holomorphic one-variable germ is zero.

Use the bilinear complex dot product and \(Q_y(z)=(z-y)\cdot(z-y)\). For a nonreal point \(\gamma(\pm it)\) with \(T(t)>0\), the real points \(y\) for which \(Q_y=0\) are precisely the circle of (1) at \(t\). At \(T(t)=0\) this real locus is the single center. Thus the path avoids \(Q_y=0\) simultaneously for all \(y\in K\). Along each compact part of the path, all square roots start from the positive real distances at \(b\) and continue locally holomorphically in the parameter and smoothly for real \(y\) in a common neighborhood of \(K\). This follows by finitely many overlapping parameter intervals with uniform nonvanishing, extending the already chosen local square roots. The outgoing kernel \(e^{ik\sqrt{Q_y}}/(4\pi\sqrt{Q_y})\) can therefore be paired with the finite-order distribution throughout the continuation. Both continued germ identities hold along the entire two paths.

Put \(z=\gamma(\pm it)\) and translate \(b\) to zero for this estimate. For \(y\) in a fixed bounded real neighborhood of \(K\), expanding the square gives
\[
 Q_y=G^2-T^2-2G\,u\cdot y+|y|^2\ \mp 2iT\,v\cdot y .
\]
For all sufficiently large \(t\), \(\Re Q_y\ge cG^2\) and \(|\Im Q_y|\le C G\). Each determination of the square root then has modulus at least \(c'G\) and imaginary part bounded in absolute value uniformly in \(t,y\). Its first spatial derivatives are bounded by \(|z-y|/|\sqrt{Q_y}|\) up to a fixed factor. Repeated differentiation of the square relation gives bounds \(O(G^{1-j})\) at derivative order \(j\ge1\). In particular every fixed spatial derivative of the continued kernel is \(O(G^{-1})\), irrespective of the selected signs. Applying the distribution estimate with a fixed cutoff equal to one near \(K\) gives \(s_\sigma(\gamma(\pm it))=O(G^{-1})\). To use a fixed cutoff at the end, continue the roots on one fixed neighborhood through a finite initial path portion. On the remaining tails \(\Re Q_y\ge cG^2\) on that neighborhood so each inherited sign is locally constant in \(y\) and persists. The maximum of the two plane-wave moduli at each \(t\) is \(e^{k|d\cdot v|T(t)}\ge1\), contradicting both zero identities for large \(t\).

For the quadrature let \(\tau\) be the true compact wall layer in the normalization \(s_D=\Phi^+*\tau\), \(\Phi^\pm(x)=e^{\pm ik|x|}/(4\pi |x|)\). Its real quadrature \(\eta=(\zeta\tau+\bar\zeta\bar\tau)/2\) supplies the outgoing data \(V_\zeta\), since conjugating a Fourier transform reverses its real argument. Near infinity the genuine real total quadrature is represented by
\[
 g_\zeta+\Phi^+*\sigma+
       \tfrac12\bar\zeta\,(\Phi^--\Phi^+)*\bar\tau .
\]
The last kernel is a constant times \(\sin(k\sqrt{Q_y})/\sqrt{Q_y}\), entire in \(z\). This term is \(O(G^{-1})\) on both paths by the same end estimates on the compact true wall, even if the intermediate circles cross that wall. Rellich applies to the two outgoing potentials of \(\eta,\sigma\) near infinity. The resulting representation thus vanishes on the wall near \(b\) by the same ray and trace argument. Contact and continuation give \(g_\zeta(\gamma(\pm it))=O(G^{-1})\), contradicting (2). If \(d\cdot v\ne0\) and \(T\to\infty\), use \(|\cos(x+iy)|^2=\cos^2 x+\sinh^2 y\). If \(d\cdot v=0\) and \(d\cdot u\ne0\), continuous \(G\to+\infty\) gives arbitrarily large parameters with real cosine of modulus one. In the remaining direction the incident quadrature is constant on the plane.

The physical wall layer of every original realizer is a compact source. The convex scattering support is contained in the closed convex hull of any compact carrier and every open neighborhood of it admits a compact representative, by the compact-source neighborhood theorem of Kusiak and Sylvester (equivalently the outgoing continuation and cutoff characterization). This applies to both columns, which have physical compact representatives. Taking shrinking neighborhoods and using that \(W\) is closed proves the convex-support statements.

For (3), set \(h=t^2\) and solve \((X-\kappa h/2)^2+Z^2=h\). The discriminant condition is \(1+2\kappa X-\kappa^2 Z^2\ge0\), which ensures that the larger root is nonnegative since \(1+\kappa X\ge1/2\). For (4) put \(Y=A+X,\ h=\cosh t\). One needs \((Y-Ah)^2+Z^2=B^2(h^2-1)\) for some \(h\ge1\). Such \(Y\) is positive since \(Ah-B\sqrt{h^2-1}>0\). The quadratic discriminant requires \(B^2Y^2\ge f^2(Z^2+B^2)\). Conversely this inequality and \(Y>0\) give a larger root at least \(AY/f^2\ge A/f>1\). These are precisely the asserted regions.

For a common meridian at every tangent azimuth, replace \(Z^2\) in (3) or (4) by the squared transverse norm. This gives a closed convex solid \(W^*\), since the right-hand sides are convex functions of the transverse vector. Each planar section by a plane containing the axis is the corresponding forced region. In any exceptional quadrature azimuth, approximate the azimuth by nonexceptional ones, possible because the excluded condition \(d\perp u,v\) holds for at most two tangent unit vectors. Compactness of the convex scattering support and closedness give intersection also there. Hence the compact convex set \(C_F\cap W^*\), or \(C_{V_\zeta}\cap W^*\), intersects every plane through the axis. Its orthogonal projection on \(u^\perp\), in coordinates about \(b\), must contain the origin by strict separation. It has an axial point within the claimed depths because both convex supports lie in \(\operatorname{conv}\bar D\), below the supporting plane. The segment between the two corresponding axial points at opposite poles includes both foci and the interval between them. This concludes the proof.
