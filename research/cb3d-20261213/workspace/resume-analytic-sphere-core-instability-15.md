# A physical far field can approach that of a ball while admitting no continuation to any prescribed inner sphere

For a single sound-soft column \(F\) at \(k>0,d\in S^2\), define
\[
 R_c(F)=\inf\{R\ge0:\text{an outgoing Helmholtz solution on }|x-c|>R
                                  \text{ has far field }F\}.
\]
An outgoing solution here is a single-valued function solving the homogeneous equation on that whole exterior. Every bounded physical obstacle supplies one such radius. For a ball of radius \(a\) centered at \(c\), \(R_c(F_{\rm ball})=0\). Indeed its outgoing spherical series converges normally at every positive radius, by the factorial decay of the incident coefficients and the fixed-argument spherical Hankel ratios.

**Theorem.** Fix \(c\in\mathbb R^3,\ a>0\) and choose a real unit vector \(v\). There are nonquadratic, strictly convex, real analytic solids of revolution \(A_j\) about \(c+\mathbb Rv\) whose walls converge in \(C^\infty\) to the sphere of radius \(a\), and for which
\[
    F_{A_j}\longrightarrow F_{\rm ball}\text{ in } C^\infty(S^2),\qquad
                      R_c(F_{A_j})\longrightarrow a .
                                                                    \tag{1}
\]
The construction works for each \(k>0,d\in S^2\). If the prescribed \(d\) is not parallel to \(v\), each \(F_{A_j}\) has exactly one original smooth CB realizer. For every fixed \(0<\rho<a\), the observable inner-sphere norm \(N_{\rho,k,c}(F_{A_j})\) of the sphere-isolation theorem is infinite for all sufficiently large \(j\). These columns give neither a nonunique pair nor a disproof of ordinary \(L^2\)-neighborhood uniqueness. They exclude any deduction of the inner continuation bound from ordinary single-plane data closeness, even for strictly convex, analytic, uniquely realized shapes converging smoothly to the ball. [Inner-sphere norm and physical exterior continuation](./sphere-data-isolation-at-arbitrary-frequency.md), [nonaxial uniqueness for solids of revolution](./nonaxial-body-of-revolution-singleton.md)

## An explicit lower bound for every incident direction

Take \(\delta>0,\ 0<\eta<A\), a unit vector \(v\), and the physical radial wall about \(c\) given by
\[
 r=A+\eta\, h_\delta(\mu),\qquad
 h_\delta(\mu)=\cos\!\left(\frac{1}{\mu^2+\delta^2}\right),\qquad
 \mu=v\cdot n,\quad n\in S^2.                                     \tag{2}
\]
It is real analytic and bounds a connected star-shaped material with connected own fluid. For sufficiently small \(\eta\) at fixed \(\delta\) it is strictly convex by \(C^2\) perturbation of the sphere. Its full physical scattered far field at any single plane satisfies
\[
               (A-\eta)e^{-\operatorname{arsinh}\delta}
                          \ \le\ R_c(F)\ \le\ A+\eta .               \tag{3}
\]
The lower bound is independent of frequency, incidence and any size estimate on the conormal. A bounded source confined to a smaller concentric ball, of any distributional order, likewise cannot produce this column, since its outgoing convolution would supply a homogeneous solution on the exterior of that ball.

Suppose an outgoing solution exists outside radius \(R<(A-\eta)e^{-\operatorname{arsinh}\delta}\). Fix
\[
                 R<R'<(A-\eta)(\sqrt{1+\delta^2}-\delta).
\]
The continued scattering solution has smooth Cauchy data on \(|x-c|=R'\). Its ordinary two-layer Green formula there, plus the entire prescribed plane, represents the measured total \(U\) for real \(|x-c|>R'\). It is holomorphic in a neighborhood of each complex \(x=X+iY\), with \(X,Y\) real and
\[
                       |X-c|-R'>|Y| .
\]
For every real source point \(z\) on this integration sphere the squared complex separation has real part \(|X-z|^2-|Y|^2>0\). Use the square root of positive real part in the outgoing fundamental solution and its normal derivative. This is one holomorphic representation on that region, including every compact set with strict margin. No bound on the size of the Cauchy data is assumed.

Choose any real unit \(w\perp v\) and put \(n(u)=\sqrt{1-u^2}\,w+uv\), with the square root continued from \(1\) at \(u=0\). For \(u=iy,\ 0\le y\le\delta\), and real \(r\in[A-\eta,A+\eta]\),
\[
 |\operatorname{Re}(c+rn(u))-c|-|\operatorname{Im}(c+rn(u))|
       =r(\sqrt{1+y^2}-y)\ \ge\ (A-\eta)e^{-\operatorname{arsinh}\delta}>R' .
\]
Consequently \(H(r,u)=U(c+rn(u))\) is holomorphic on an open neighborhood of the product of that real radial interval and the **closed** imaginary segment from 0 to \(i\delta\). On a real \(u\)-interval about zero the true wall trace gives
\[
                      H(A+\eta h_\delta(u),u)=0 .
\]
Indeed \(r=A+\eta h_\delta(u)>R'\) and its outward real ray lies in the true fluid. The continued and genuine fields agree there from infinity. On \(u=iy,\ 0\le y<\delta\), the composed radius remains real in \([A-\eta,A+\eta]\). Thus the composition above is holomorphic in an open set containing the half-open segment, with neighborhoods allowed to shrink near its missing endpoint. Analytic uniqueness along this segment propagates the same zero identity all the way up to every \(y<\delta\).

Fix **any** \(r_0\in(A-\eta,A+\eta)\). The real function
\[
            A+\eta\cos\!\left(\frac{1}{\delta^2-y^2}\right)
\]
equals \(r_0\) at infinitely many \(y_m\uparrow\delta\). Hence \(H(r_0,iy_m)=0\). The function with radius fixed is analytic also at \(u=i\delta\), by the strict Green-kernel margin. Its one-variable identity theorem gives \(H(r_0,0)=0\). This holds for each \(r_0\) in an open interval, so real analyticity along the whole outward ray forces \(U(c+rw)=0\) for all large real \(r\). That contradicts the unit modulus of the true incident plane and \(O(1/r)\) outgoing decay. This proves the lower estimate. The upper estimate is the physical exterior housing. The same oscillation also excludes a quadratic surface for (2): substituting its meridian into any alleged defining quadratic would force the whole real radial interval at \(u=0\) into that quadratic for every transverse meridian \(w\), incompatible with a bounded nondegenerate ellipsoid.

## Smooth convergence and the measured norm

For instance set \(\delta_j=1/j,\ A=a,\ \eta_j=a e^{-j^2}\) and discard finitely many initial indices. For every fixed derivative order, \(h_{\delta_j}\) and its real angular derivatives grow at most polynomially in \(j\), by differentiation of the rational phase and bounded real sine and cosine. Thus these walls converge in \(C^\infty\), and the principal curvatures are positive for all large \(j\). The genuine far fields converge in every angular \(C^m\) norm, by the fixed-annulus Dirichlet problem pulled back under the radial maps, its bounded true outgoing inverse, and the Green formula differentiated on a common distant sphere. Equivalently, the real \(H^1\) solutions converge on the fixed annulus, interior regularity gives convergence of their Cauchy data on a distant sphere, and the far-field kernel there is smooth with every angular derivative bounded. This works uniformly on compact positive frequency bands and all real \(d\). The two sides of (3) tend to \(a\), proving (1). If \(N_{\rho,k,c}(F)\) is finite, its outgoing harmonic series converges locally on the entire exterior \(|x-c|>\rho\), so \(R_c(F)\le\rho\). Equation (3) therefore gives the asserted infinities. Taking \(v\) nonparallel to the prescribed plane makes the whole sequence uniquely realized by the previously proved nonaxial body-of-revolution theorem.

## The exact angular-width threshold for the inner norm near a ball

Write \(T_\sigma=\{\omega\in\mathbb C^3:\omega\cdot\omega=1,\ |\operatorname{Im}\omega|<\sinh\sigma\}\), where \(\sigma>0\). Fix \(0<\rho<a\). If \(\sigma>\log(a/\rho)\), all sufficiently small real radial perturbations \(r=a+g(\omega)\) bounded and holomorphic on \(T_\sigma\) have a uniformly finite \(N_{\rho,k,c}\) at a fixed \(k>0\). In the sphere proof choose the physical evaluation radius \(B\) with \(a<B<\rho e^\sigma\). A fixed radial cutoff supported strictly below \(B\) pulls back the true problem; complex rotation by any angle in a strip \(\sigma'<\sigma\) keeps the coefficients small with their first angular derivatives. The bounded fixed spherical-annulus inverse and elliptic regularity on the \(B\) collar give uniformly holomorphic angular trace there. Pick \(\log(B/\rho)<\sigma''<\sigma'<\sigma\). Its degree-\(\ell\) projection is \(O((2\ell+1)e^{-\sigma''\ell})\) by meridian averaging and Legendre orthogonality. The exact outgoing Hankel factor from \(B\) to \(\rho\) is \(O((B/\rho)^{\ell+1})\). Squaring and summing gives the uniform bound. The remaining positive margins allow the angular Cauchy and interior estimates used here. [Physical complex-rotation proof on a fixed annulus](./sphere-data-isolation-at-arbitrary-frequency.md)

For every \(\sigma<\log(a/\rho)\), choose \(\sinh\sigma<\delta<\sinh(\log(a/\rho))\) and take \(A=a\) in (2). The function \(h_\delta(v\cdot\omega)\) is bounded holomorphic on \(T_\sigma\), since the two poles of its rational phase are separated from the compact closure. Its perturbation norm tends to zero with \(\eta\downarrow0\), whereas the left side of (3) stays greater than \(\rho\). Thus \(N_{\rho,k,c}=\infty\) even along one fixed real analytic shape direction in the indicated band.

At the borderline \(\sigma=\log(a/\rho)\), take small \(\tau>0\), \(A=a+\tau\), and \(\delta_\tau=\sinh(\sigma+\tau/(4a))\). Its profile again has finite supremum \(M_\tau\) on \(T_\sigma\). Take \(0<\eta_\tau<\tau/[4(1+M_\tau)]\). Then the full displacement from the original ball has \(T_\sigma\) supremum at most \(5\tau/4\), but
\[
     (A-\eta_\tau)e^{-\operatorname{arsinh}\delta_\tau}
       >(a+3\tau/4)e^{-\sigma-\tau/(4a)}>\rho
\]
for all small positive \(\tau\). These are again strictly convex eventually by Cauchy estimates in the fixed band on the real sphere. The inner norm is infinite. Hence the strict angular-width threshold above is necessary for a uniform guarantee over all sufficiently small analytic graphs. It is a threshold for the continuation norm; the ordinary \(L^2\)-neighborhood uniqueness question for arbitrary exact pairs remains open.
