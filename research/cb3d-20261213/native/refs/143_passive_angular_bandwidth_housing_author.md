# Angular bandwidth required by passive infinitesimal scatterers in a bounded housing

## Statement

Let \(A\) be any original three-dimensional smooth CB obstacle and \(U(x;\omega)\) its total wave for the coefficient-one plane of incidence \(\omega\) at prescribed \(k>0\). Fix the actual incidence \(d\), put \(u=U(\cdot;d)\), and use FF4 normalization \(u-p=e^{ikr}F(\hat x)/(4\pi r)+O(r^{-2})\). For a finite nonnegative Borel measure \(\mu\) in the closed own fluid put
\[
  J_\mu(\theta)=-\int u(y) U(y;-\theta)\,d\mu(y).
\]
For fixed separated small Dirichlet balls with radius speeds \(r_j>0\), this is their true first far-field variation with \(\mu=4\pi\sum_j r_j\delta_{y_j}\). For every \(0<a<1\) there are constants \(C,c>0\), depending only on \(A,k,d,a\), and real-linear functionals \(\Lambda_n\) of the complex spherical harmonics of degrees at most \(n\), uniformly bounded in the sup norm on angular functions, for which
\[
 \left|\Lambda_n(J_\mu)+\int |u|^2\,d\mu\right|
 \le C e^{-cn}\int_{k|y|\le an}|u|\,d\mu+
                  C\int_{k|y|>an}|u|\,d\mu .                         \tag{1}
\]
The origin for these radii is any one fixed origin. In particular, if the first \(n\) harmonics (all degrees through \(n\)) vanish and \(|u|\ge\gamma>0\) on the measure, then a fraction bounded below by a positive constant depending only on the fixed data and \(\gamma\) must lie at \(k|y|>an\) for all sufficiently large \(n\). If the whole measure is in \(k|y|\le an\) and those harmonics vanish, then
\[
     \mu\{|u|\ge s\}\le C^2 e^{-2cn}s^{-2}\mu(\mathbb R^3)
              \qquad(s>0).                                           \tag{2}
\]
For each fixed finite separated family of distinct centers in the own fluid and away from \(u=0\), large enough \(n\) detects every sufficiently small nontrivial addition of balls at those centers using the same scalar \(\Lambda_n\), even with arbitrary positive relative radii. If a particular such family of added balls is joined to \(A\) by a fixed set of shrinking smooth tubes along disjoint arcs, that strict detection persists at sufficiently small positive tube width. The constants describing sufficiently small radii or widths in this nonlinear corollary are allowed to depend on the fixed design.

## Proof

With \(c_0=k/(8\pi^2)\) the exact time reversal identity in the own exterior is
\[
   \bar u(y)=U(y;-d)-ic_0\int_{S^2}\overline{F(\theta)}U(y;-\theta)\,d\sigma(\theta).
                                                                    \tag{3}
\]
Indeed write the scattered field as the outgoing single layer with signed physical Dirichlet conormal, whose FF4 is its angular Fourier restriction. Conjugation changes its kernel to the incoming one. Subtract the corresponding outgoing kernel using
\(\Phi^+(x)-\Phi^-(x)=ic_0\int_{S^2}e^{ik\omega\cdot x}\,d\sigma(\omega)\).
The extra entire incidence therefore has density \(-ic_0\overline{F(-\omega)}\). The conjugated total field vanishes on the same wall; exterior uniqueness with this incidence proves (3). Fields extend continuously to the wall by standard smooth Dirichlet regularity. All \(U(y;\omega)\) are bounded in the exterior uniformly in the real incidence. This follows from continuous dependence for smooth incident traces on the fixed wall and the uniform exterior outgoing representation.

Fix \(a<b<1\). Use a real \(C^\infty\) cutoff \(h(t)\) equal to one for \(0\le t\le b\) and zero for \(t\ge1\). The angular filter \(P_n\) multiplies each degree \(\ell\) by \(h(\ell/n)\). Its kernel is
\[
 K_n(s)= (4\pi)^{-1}\sum_{\ell\ge0}(2\ell+1)h(\ell/n)P_\ell(s),
 \quad s=\theta\cdot\omega,
\]
where on the right \(P_\ell(s)\) are the Legendre polynomials. The filter has uniformly bounded \(C(S^2)\) operator norm. Here are details of that bound. Multiplication of the zonal sum by \(1-s\) changes its coefficient sequence \(v_\ell\) to
\[
 Dv_\ell=v_\ell-\frac{\ell v_{\ell-1}+(\ell+1)v_{\ell+1}}{2\ell+1},
\]
with the absent first term at zero suppressed. This follows from the three-term Legendre recurrence. The sequence \(D^2 h(\ell/n)\) is supported on \(bn-2\le\ell\le n+2\) and is \(O(n^{-4})\). To see the bound, \(Dv_\ell\) is minus one half of the central second difference and minus \((v_{\ell+1}-v_{\ell-1})/[2(2\ell+1)]\). Each difference of order \(j\) of the sampled smooth cutoff costs \(O(n^{-j})\). On the transition interval the \(j\)-th differences of \((2\ell+1)^{-1}\) are \(O(n^{-1-j})\). The discrete product rule therefore gives bounds \(O(n^{-2-j})\) for \(j=0,1,2\) differences of \(Dv\), yielding the stated second iteration. Fixed small \(n\) can be absorbed into the constants. Since \(|P_\ell(s)|\le1\), the raw and twice-differenced estimates give \(|K_n(s)|\le C n^2(1+n^2(1-s))^{-2}\). Integrating \(2\pi\,ds\) gives the asserted uniform norm.

For any \(y\) with \(k|y|\le an\), the plane \(\omega\mapsto e^{-ik\omega\cdot y}\) has a spherical polynomial approximant of degree at most \(\lfloor bn\rfloor\) with uniform error \(C e^{-cn}\). For \(y\ne0\), put \(s=\omega\cdot\hat y\) and \(t=k|y|\). On the Bernstein ellipse \(s=(z+z^{-1})/2\), \(|z|=e^\eta\), the modulus of \(e^{-its}\) is at most \(e^{t\sinh\eta}\). The Laurent series has equal opposite-order coefficients; pairing opposite powers gives the Chebyshev expansion in \(s\). Cauchy's inequality and the geometric series bound its tail beyond degree \(\lfloor bn\rfloor\) by \(C_\eta e^{t\sinh\eta-bn\eta}\). Choose \(\eta>0\) small so that \(a\sinh\eta<b\eta\). The zero vector is immediate. The filter reproduces all these polynomials and has bounded uniform norm, so its plane error has the same exponential bound. For \(y\) on any fixed compact containing the wall, all spatial derivatives of any fixed order \(m\) satisfy the same conclusion by first using degree \(\lfloor bn\rfloor-m\) and multiplying by the corresponding polynomial \((-ik\omega)^\alpha\).

The scattered part is the linear exterior outgoing Dirichlet response to the negative plane trace on the fixed wall. Filtering in \(\theta\) commutes with this fixed solution map. The input error on the wall tends to zero exponentially in \(C^2\) by the preceding derivative estimate, hence also in \(H^{3/2}(\partial A)\). The map from such traces to bounded continuous outgoing solutions in the whole closed exterior is bounded: local \(H^2\) Dirichlet estimates with the well-posed exterior solution estimate give a fixed-ball bound, and outside a larger sphere the representation using Cauchy data on an intermediate sphere gives a uniform bound. These facts are used only for the fixed smooth obstacle. We have thus proved
\[
 \sup_{\theta}|P_n[U(y;-\cdot)](\theta)-U(y;-\theta)|
 \le \begin{cases}C e^{-cn},& k|y|\le an,\\ C,& k|y|>an.\end{cases} \tag{4}
\]

Define \(\Lambda_n(J)=\Re\{(P_n J)(d)-ic_0\int\bar F P_nJ\,d\sigma\}\). Its input consists just of the stated coefficients and its sup-norm bound is uniform. Apply it to the integral for \(J_\mu\), use (3) for the unfiltered terms and (4) for the error. This proves (1). For vanishing coefficients in the interior case, Cauchy–Schwarz gives \(\int|u|^2d\mu\le C^2e^{-2cn}\mu(\mathbb R^3)\), and Chebyshev gives (2). In the general case divide by the total mass and use the global finite bound \(M=\sup|u|\) in the error terms and the lower bound \(\gamma^2\) on normalized energy. For large \(n\) this gives \(\mu(k|y|>an)/\mu(\mathbb R^3)\ge\gamma^2/(2CM)\) for a nonzero such measure.

For clarity about physical infinitesimal and finite probes, use the outgoing Dirichlet Green function of \(A\) with free singular kernel \(\Phi^+\). Its far field in the first variable is \(U(y;-\theta)\) by symmetry and the plane asymptotics of the free kernel. With finitely many fixed separated centers, place on each added sphere of radius \(r_j\) a Green single layer. In coordinates on the unit sphere use the density \(r_j\rho_j\) if the physical density is \(\rho_j\). The diagonal operators at zero radii are the invertible Laplace unit-sphere single layers, taking constants to themselves, and their analytic dynamic correction and each cross term are \(O(\sum r_j)\) from \(H^{-1/2}\) to \(H^{1/2}\). The rescaled right hand sides are \(-u(y_j)+O(\sum r_j)\). Inverting and taking the continuous far-field pairing gives
\[
       F_{\mathrm{new}}-F_A
        =-4\pi\sum_j r_j u(y_j)U(y_j;-\cdot)+O((\sum_j r_j)^2)
\]
in \(C(S^2)\), uniformly in all relative positive radii of this fixed family. The constants here can depend on the distinct centers. For large fixed \(n\) every center is inside the cutoff radius and \(Ce^{-cn}<\tfrac12\min_j|u(y_j)|\). Thus the scalar applied to the linear term is strictly negative by at least \(2\pi\min_j|u(y_j)|^2\sum_jr_j\). Uniform boundedness of the scalar absorbs the quadratic error for small enough total radius.

For the last assertion fix those positive radii and the arcs. In a fixed ball with outgoing condition on its outer sphere, the \(H^1\) zero-extended Dirichlet spaces for the joined solids converge in the sense of Mosco to those for the disconnected solids. Weak limits vanish in the old solids. For strong recovery start with smooth test functions zero near these solids, dense for a smooth boundary, and cut them off near the arc skeleton. A logarithmic transverse cutoff on a smooth arc between distances \(\epsilon^2,\epsilon\) costs \(O(1/|\log\epsilon|)\) in Dirichlet energy, with vanishing contribution from endpoint balls. Diagonal selection provides the strong recovery for shrinking tube widths and joins contained in the shrinking neighborhoods. The outer variational form has a fixed Gårding estimate, since the exact spherical outgoing DtN has elliptic negative real principal part. Normalized contradiction using compact volume and boundary \(L^2\) convergence and the recovery tests gives uniformly bounded solution norms by limiting exterior uniqueness. The same test passage then gives weak \(H^1\) convergence to the disconnected total wave. The finite angular scalar is a continuous linear observation of the trace on this fixed outer sphere; its strictly negative value persists for small positive widths. This final statement concerns each fixed positive-radius design.
