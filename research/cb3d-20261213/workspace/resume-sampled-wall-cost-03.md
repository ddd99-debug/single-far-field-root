# The cost of exact contacts on two prospective spherical walls

**Status.** Author-side estimate for any fixed unit plane in three dimensions. It concerns the near fields of exact finite-contact constructions. The full CB problem remains OPEN and NOT_LEAN_FORMALIZED.

Fix \(k>0,d\in S^2\) and \(p=e^{ikd\cdot x}\). For \(j=1,2\) let \(B_j=B(c_j,R_j)\), choose \(0<\rho_j<R_j\), and let \(F_j^p\) be the physical single-plane sound-soft FF4 of the complete radius-\(R_j\) ball. Assume \(\eta=\|F_1^p-F_2^p\|_{L^2(S^2)}>0\). For instance, concentric balls with \(k(R_2-R_1)=2\pi\) satisfy this condition by the explicit order-one computation below. The following estimate requires no hypotheses on sources inside the smaller spheres.

On each complete exterior \(|x-c_j|\ge\rho_j\) let \(U_j=p+s_j\) be Helmholtz with outgoing \(s_j\), possessing an \(L^2\) angular trace on the radius-\(\rho_j\) sphere. Let the two \(s_j\) have exactly the same FF4 \(F\). Use unit-sphere area in the angular norms and put
\[
 M=\max_j\|s_j(c_j+\rho_j\omega)\|_2,\qquad q=\max_j\frac{\rho_j}{R_j}<1 .
\]
At each trial sphere take a geodesic \(1/(2eL)\)-net of directions, \(L\ge1\) an integer and \(e\) Euler's number. The net and radial errors may differ on the two spheres. Suppose all sampled values satisfy
\[
   |U_j(c_j+(R_j+\delta_{j,\omega})\omega)|\le \varepsilon,\qquad
       |\delta_{j,\omega}|\le D\le D_0,\qquad
  0<D_0<\tfrac12\min_j(R_j-\rho_j).
\]
There is a finite constant \(C\) depending only on the fixed geometry, \(k\) and \(D_0\) such that
\[
 \eta\ \le\ C\left\{\varepsilon+D(1+M)
       +\max_j\frac{e^{kR_j}(kR_j)^{L+1}}{(L+1)!}
       +\sqrt{L+1}\,q^L M\right\}.                                    \tag{1}
\]
In particular, exact values zero at the unshifted sample sites imply \(M\ge c\,q^{-L}/\sqrt{L+1}\) for all sufficiently large \(L\). For sufficiently small bounded \(\varepsilon,D\) and large \(L\), the lower bound is \(c/(D+\sqrt{L+1}\,q^L)\). These estimates continue to hold when \(F\) satisfies the full optical theorem and prescribed extra angular observations. Such fields with exact unshifted contacts exist in the differential construction whenever its seed lies inside both radius-\(\rho_j\) balls and satisfies the stated nonproportionality condition. [Exact spatial interpolation](resume-free-walls-02.md)

**Fixed wall traces.** On each trial sphere write \(f_j=U_j|_{\partial B_j}\). The exterior Dirichlet-to-far-field map \(K_j\) satisfies \(K_j f_j=F-F_j^p\) by direct uniqueness. It is bounded from angular \(L^2\) to far-field \(L^2\). Indeed in spherical harmonics about \(c_j\) it multiplies each degree by \(4\pi(-i)^{\ell+1}/(k h_\ell^{(1)}(kR_j))\), followed in world coordinates by a unit-modulus angular translation phase. The positive real-axis denominators are nonzero and grow in magnitude at high order. Thus
\[
                     \eta\le C\big(\|f_1\|_\infty+\|f_2\|_\infty\big).    \tag{2}
\]

**Propagation from the inner spheres.** At two fixed positive radii \(u<v\) spherical separation gives the exact outgoing multiplier \(h_\ell^{(1)}(kv)/h_\ell^{(1)}(ku)\). Its absolute value is bounded by \(C_{u,v}(u/v)^{\ell+1}\) for all \(\ell\). In fact, the definition in terms of \(H_{\ell+1/2}^{(1)}\) and its fixed-argument large-order equivalent give an asymptotic ratio \((u/v)^{\ell+1}(1+o(1))\). Finite degrees can be absorbed in the constant. [NIST DLMF §§10.19(i)](https://dlmf.nist.gov/10.19.i), [10.47(ii)](https://dlmf.nist.gov/10.47.ii)

Let \(s_{j,>L}(R_j,\omega)\) be the tail above spherical degree \(L\). The spherical harmonic addition theorem and Cauchy–Schwarz give
\[
 \|s_{j,>L}(R_j,\cdot)\|_\infty
 \le M\left[\sum_{\ell>L}\frac{2\ell+1}{4\pi}
   \left|\frac{h_\ell^{(1)}(kR_j)}{h_\ell^{(1)}(k\rho_j)}\right|^2\right]^{1/2}
 \le C M\sqrt{L+1}\,q^L .                                                \tag{3}
\]
The radial derivative of \(U_j\) throughout the fixed trial annulus \(R_j-D_0\le r\le R_j+D_0\) is bounded by \(C(1+M)\). To see uniformity in the field, choose a fixed radius strictly between \(\rho_j\) and \(R_j-D_0\). The same multiplier estimate gives an \(H^{1/2}\) trace bound \(CM\) for the outgoing field there. The bounded exterior Dirichlet solution map for this fixed sphere and interior elliptic estimates bound the \(C^1\) norm throughout the separated trial annulus; the unit plane adds a fixed constant. At each sampled angular direction it follows that \(|f_j(\omega)|\le\varepsilon+CD(1+M)\).

**Recovering the complete trace from a net.** Every spherical polynomial \(P\) of degree at most \(L\) satisfies \(\|P\|_\infty\le2\max_{\mathrm{net}}|P|\) on the specified net. Its great-circle restriction is a trigonometric polynomial of degree \(L\) bounded by \(\|P\|_\infty\) on the real line. Multiplying its Laurent polynomial by \(z^L\) and applying the maximum principle inside and outside the unit circle bounds its holomorphic extension at \(t+iv\) by \(e^{L|v|}\|P\|_\infty\). A Cauchy circle of radius \(1/L\) bounds its real directional derivative by \(eL\|P\|_\infty\). Apply this along a shortest arc from a point of maximum modulus to the nearest net point.

Approximate \(f_j\) by the degree-\(L\) polynomial comprising its outgoing degrees through \(L\) and the degree-\(L\) Taylor polynomial of \(e^{ikR_j d\cdot\omega}\) times \(e^{ikd\cdot c_j}\). The uniform error is bounded by (3) plus \(e^{kR_j}(kR_j)^{L+1}/(L+1)!\). Estimate the polynomial on the sample net, apply the preceding factor-two bound, add the approximation error and use (2). This proves (1), including its rate with perturbed radii and sample residuals.

**A cubature version and an explicit pair.** Suppose \(c_1=c_2=c_0\), \(R_2=R_1+2\pi/k\) and the sample sites and weights on each sphere give a positive cubature integrating spherical polynomials of degree at most \(L+1\) exactly. No angular mesh bound is needed for the following unshifted version. Choose the real degree-one zonal harmonic \(Y\) along \(d\), normalized in \(L^2\). By the plane expansion, the corresponding trace coefficient at radius \(R_j\) is
\[
 \alpha j_1(t_j)+\beta h_1^{(1)}(t_j),\qquad t_j=kR_j,
\]
with a fixed \(\alpha\ne0\) (including the plane's center phase) and one common outgoing coefficient \(\beta\). Equality of the two coefficients \(\beta\) follows from equality of the scattered FF4 and separation outside both spheres. Real-axis Hankel nonvanishing and the elementary expressions for \(j_1,y_1\) give
\[
 j_1(t_2)y_1(t_1)-j_1(t_1)y_1(t_2)=\frac{t_2-t_1}{t_1^2t_2^2}\ne0 .
\]
Eliminating \(\beta\) gives a positive lower bound on the larger of the two displayed trace-coefficient moduli, uniform over all outgoing fields. The same identity shows that the complete balls have different pure-plane FF4 patterns. For any degree-\(L\) polynomial approximation to \(f_j\) with error \(\tau_j\), cubature gives its \(Y\)-coefficient from the nodes. The weights sum to \(4\pi\); if \(f_j\) vanishes at every node, its \(Y\)-coefficient has modulus at most \((4\pi\|Y\|_\infty+\|Y\|_{L^1})\tau_j\). Using the approximation above proves the same exponential lower bound for exact cubature zeros. Positive cubatures of every required order exist, for instance by applying finite-dimensional Carathéodory to the mean vector of a real basis of spherical polynomials.

When the inner radius is common and the moving spheres are concentric, (3) holds separately with \(q_j=\rho/R_j\). The resulting bound is \(c(R_1/\rho)^L/\sqrt{L+1}\). Thus a sequence producing arbitrarily many exact finite contacts and converging to a physical target pattern in every compact complex angular window can nevertheless have exponentially divergent near fields on **every** fixed source-free sphere strictly inside the first trial sphere that still encloses the seed. Such divergence prevents obtaining a two-wall field by bounded near-field compactness in this construction.
