# Every angular sector of an expanding outer zero curve must carry exponential physical conormal

## Statement

Use the fixed original unit plane \(p=e^{ikd\cdot x}\), \(k>0\), and coordinates \((X,z)\) with \(z=d\cdot x\). On a real transverse plane \(z=z_0\) take the exterior time data \(f=U(X,z_0),\, g_0=-iU_z(X,z_0)\) of an original obstacle outside a sufficiently large disk. Consider in \(2+1\) real variables a smooth exterior Dirichlet evolution \(u_{tt}-\Delta_Xu-k^2u=0\) in \(r>G(t,\theta)\), \(r=|X|\), with these far initial data. Require bounded compatible initial data with bounded first spatial derivative of the displacement on its exterior and trace zero on the initial rim; in its full initial exterior the data can in particular be those of the actual continued rim theorem. Write \(H_t=\{r<G(t,\theta)\}\), let \(n\) point out of \(H_t\), and \(v\) denote its normal velocity. Assume
\[
 a(1+t)\le G(t,\theta)\le b(1+t),\quad |G_t|\le1-\delta,\quad
 |G_\theta|\le C(1+t),\quad |G_{t\theta}|+(1+t)|G_{tt}|\le C ,
\]
with \(a,\delta>0\), and \(G(t,\theta)/t\to V(\theta)>0\) uniformly as \(t\to\infty\). For an open arc \(I\subset S^1\), define the positive measure
\[
 J_I(T)=\int_0^T e^{-kt}\int_{\partial H_t,\,\theta\in I}
                  (1-v^2)|\partial_n u|\,d\ell\,dt .
\]
Its full angular mass grows at most polynomially in \(T\), and every individual arc satisfies the quantitative lower bound
\[
              \liminf_{T\to\infty}T^{-2}J_I(T)
                          \ \ge\ k\int_I V(\theta)^2\,d\theta .
\]
In particular an exponentially subcritical conormal on a single open angular arc is impossible. The result includes genuine, noncircular analytic rims accessible under the continuation theorem, with all original three-dimensional conditions on the rest of the physical material. No convexity, monotone radial velocity, or sign of the complex pressure is required.

## Proof

We first derive the global polynomial upper bound after normalization. In a finite time interval up to \(T\) we can cut off both initial data at radius \(C_0(1+T)\), with cutoff identically one in a ball containing the unit-speed backward cones of all moving rim points up to \(T\). For example choose the radius on which it equals one larger than \(T+\sup_{t\le T,\theta}G(t,\theta)+2\); take support inside twice this radius and bounded first cutoff derivative. Finite propagation and uniqueness for the timelike Dirichlet boundary preserve the rim solution and conormal up to \(T\). This follows also from the local wave energy on past cones since boundary-following energy flux cancels on the moving wall. The compactly truncated data have unweighted positive energy \(O((1+T)^2)\) at zero from the uniform initial bounds. They are unchanged near the rim. We use this finite-energy solution for the estimates through \(T\).

Choose a smooth cutoff \(0\le\chi\le1\) supported in a compact subinterval of \((0,\infty)\), identically one on \([a,b]\). With \(e_r=X/|X|\) set \(b_0=\chi(r/(1+t))G_t(t,\theta)e_r\). Extend by zero near the origin. Then \(b_0\cdot n=v\) on the rim, \(|b_0|\le1-\delta\), and
\[
 |\nabla_X b_0|+|\partial_t b_0|\le C/(1+t).
\]
For \(A=u_t,\ B=\nabla_Xu\), define the real energy density
\[
 e=\tfrac12(|A|^2+|B|^2+k^2|u|^2)+\Re(\bar A\, b_0\cdot B),\qquad
 E(t)=\int_{\mathbb R^2\setminus\overline H_t}e .
\]
This energy is uniformly equivalent to the positive square norms. The flux for its time derivative is
\[
 Z=\Re\{(\bar A+b_0\cdot\bar B)B\}
           +\tfrac12 b_0(|A|^2-|B|^2+k^2|u|^2).
\]
Direct differentiation, using the PDE, yields \(\partial_t e-\operatorname{div}Z=2k^2\Re(\bar u A)+R\), with \(|R|\le C(|\partial_t b_0|+|\nabla b_0|)e\). In particular the undifferentiated \(k^2\Re(\bar u b_0\cdot B)\) in differentiating the mixed energy is included in the spatial divergence. On the rim \(u=0,\ B=n\partial_nu,\ A=-v\partial_nu\); consequently \(Z\cdot n=-v e\). The flux and the moving-volume term cancel for the exterior. Also
\[
 2kE-2k^2\Re\int \bar u A
 =k\int\big(|A-ku|^2+|B|^2+
                    2\Re[(\bar A-k\bar u)b_0\cdot B]\big)
       +2k^2\Re\int\bar u\,b_0\cdot B .
\]
The first integral is nonnegative since \(|b_0|<1\). The last integral is \(-k^2\int(\operatorname{div}b_0)|u|^2\) by the zero trace. Thus
\[
 E(t)\le C(1+T)^2(1+t)^C e^{2kt},\qquad 0\le t\le T .
\]
The sharp exponential coefficient here is independent of the size of the subluminal speed.

For control of the true boundary derivative take \(N=\chi(r/(1+t))e_r\). Its time and space derivatives are bounded, and \(N\cdot n\ge c>0\) on the whole rim by the slope assumptions. For the pure mixed density \(e_N=\Re(\bar A N\cdot B)\) the flux is \(Z_N=\Re[(N\cdot\bar B) B]+\tfrac12 N(|A|^2-|B|^2+k^2|u|^2)\). The absolute value of its volume error \(\partial_t e_N-\operatorname{div} Z_N\) is bounded by \(C e\). At the moving boundary,
\[
 Z_N\cdot n+v e_N=\tfrac12(1-v^2)(N\cdot n)|\partial_n u|^2 .
\]
Integrating the identity on the moving exterior bounds the time integral of this positive quantity by \(C(E(0)+E(T)+\int_0^T E(t)\,dt)\). There are no terms at infinity for the truncated solution, and the conormal equals the true one on the rim. In particular the integrated squared conormal through \(T\) is at most \(C(1+T)^C e^{2kT}\). Each full rim length is \(O(1+t)\). On a unit time slab \([n,n+1]\) Cauchy–Schwarz and \(e^{-kt}\le e^{-kn}\), with the preceding bound at \(T=n+1\), give \(J_{S^1}(n+1)-J_{S^1}(n)\le C(1+n)^C\). Summation proves the polynomial bound.

Now use the original, uncut data. Extend \(u\) by zero on \(H_t\). Its inhomogeneous source has density \((v^2-1)\partial_nu\) on the moving rim. The free initial extensions are bounded, with Lipschitz displacement because its rim trace is zero. In particular the free solution \(u^0\) has \(e^{-kT}u^0(X,T)\to e^{ikz_0}\) uniformly. The retarded kernel is
\[
 K_l(X)=\mathbf1_{|X|<l}\frac{\cosh(k\sqrt{l^2-|X|^2})}
                                      {2\pi\sqrt{l^2-|X|^2}},
 \qquad e^{-kl}\int K_l\le(2k)^{-1}.
\]
For clarity, these facts follow by projecting the three-dimensional Kirchhoff velocity formula with auxiliary data \(e^{ks}h(X)\) to \(s=0\). The resulting kernel is as displayed. In the velocity and differentiated displacement formulas use \(X'=X-T\omega,\ |\omega|<1\), with weight involving \(\cosh(kT\sqrt{1-|\omega|^2})\). After normalization the weight, and the weights for the data gradient in the displacement derivative, have bounded total mass. They have \(O(1/T)\) planar density in \(T\omega\) on \(|\omega|<1/2\) and exponentially small mass off that set. Data errors \(f-e^{ikz_0},g_0-k e^{ikz_0},\nabla f\) vanish at transverse infinity, hence their normalized averages vanish uniformly, whereas constant data give the asserted plane. The complete formulas and weak-data proof appear in regular-plane-imaginary-translates-and-physical-conormal-growth.md. Differentiating the exterior indicator in the distributional equation gives precisely the stated source density. With the present smooth moving curves the retarded representation holds distributionally and for a.e. time; inequalities for all large \(T\) follow by one-sided limiting times and continuity of \(J_I\).

Fix a compact angular subarc \(I'\) strictly within \(I\). Choose \(\alpha,\epsilon>0\) small enough that \(V(\theta)-\epsilon>\alpha\) there. Consider the portion \(K(T)\) of the zero extension inside \(H_T\) with angles in \(I'\) and radii from \(\alpha T\) to \(T(V(\theta)-\epsilon)\). Uniform convergence of the radial graphs puts this entire set in \(H_T\) for large \(T\). Its distance from every ray of angle outside \(I\) is at least \(c T\) for a fixed \(c>0\). For a source point on such a ray and \(0<l=T-t\le T\), its kernel normalized by \(e^{-kl}\) has integral on \(K(T)\) at most \(T e^{-k c^2T/2}\). Indeed the integral is zero if \(l<cT\); otherwise the exponential factor costs at least \(k(l-\sqrt{l^2-c^2T^2})\ge k c^2T/2\) and the unweighted denominator divided by \(2\pi\) integrates to \(l\) over the wave disk. Total contributions from outside \(I\) to the normalized absolute integral are therefore \(o(1)\), by the polynomial mass bound already proved. Contributions from sources in \(I\) are bounded by \(J_I(T)/(2k)\) using the full normalized mass. Since the zero extension cancels \(u^0\) on \(K(T)\),
\[
 (1-o(1))|K(T)|\le J_I(T)/(2k)+o(1).
\]
Divide by \(T^2\), then let \(\alpha,\epsilon\downarrow0\) and exhaust \(I\) by compact subarcs. This proves the stated sharp-normalization lower bound.

