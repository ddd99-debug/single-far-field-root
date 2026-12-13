# Native author snapshot, propositions 196 through 198

The following statements and proofs are preserved from the ongoing native generation, prior to separate independent verification.

# Proposition 196. Angular scale of the regular correction for a fixed pair

## statement

Use \(T,M\) from Proposition 195, with a nonempty private side, and put \(m=\dim M\). Write \(b_\lambda(d)\) for the square root of the regularized minimum there at the atom \(\delta_d\). Let \(n=\log(1/\sqrt\lambda)/\log\log(1/\sqrt\lambda)\) and \(N=\lfloor n\rfloor\). For positive constants \(a_m,C_m\) depending only on \(m\), the set where \(b_\lambda(d)\le a_m n\) is covered by at most \(m\) spherical disks of radius \(C_m/n\), for all sufficiently small \(\lambda\) for the fixed pair. At any \(m+1\) distinct fixed transverse offsets \(s_i\) from any \(d\), at least one \(b_\lambda(\exp_d(s_i/n))\) is bounded below by \(c(s_1,\ldots,s_{m+1})n\) for every sufficiently small \(\lambda\).

## proof

Set \(H_\lambda=(TT^*+\lambda I)^{-1/2}T\), \(x_d=(TT^*+\lambda I)^{-1/2}T\delta_d\). The minimum is the distance from \(x_d\) to \((TT^*+\lambda I)^{-1/2}M\). For a measure \(\mu\) of bounded total variation the squared regularized norm of its image is the minimum of \(\|g\|^2+\lambda^{-1}\|T(g-\mu)\|^2\). The spherical truncation at \((1+\epsilon)n\) gives an upper bound \(\|\Pi_{\lceil(1+\epsilon)n\rceil}\mu\|^2+o(1)\) by the factorial incident tails on the true geometries. The minimizing density has norm \(O(n)\) and residual \(O(n\sqrt\lambda)\). Finite-band observability on one private side, used in Proposition 194, recovers every degree up to \(\lfloor(1-\epsilon)n\rfloor\) with \(o(1)\) angular norm error, uniformly on this measure ball. The addition theorem bounds the squared norm of the intermediate band by \(O(\epsilon n^2+n)\|\mu\|_{\mathrm{TV}}^2\). Taking limits in this order and polarizing two atoms gives, uniformly in both directions,
\[
 \langle x_d,x_e\rangle=K_N(d,e)+o(n^2),
 \qquad K_N(d,e)=\sum_{\ell\le N}\frac{2\ell+1}{4\pi}P_\ell(d\cdot e).
\]

At angular separation \(s/n\), \(4\pi K_N/n^2\) tends to \(2J_1(s)/s\), with value one at zero. Indeed the integral formula
\(P_\ell(\cos\theta)=\pi^{-1}\int_0^\pi(\cos\theta+i\sin\theta\cos\phi)^\ell d\phi\)
and a Riemann sum give the normalized Fourier transform of the unit disk, uniformly for bounded \(s\). For the coarse covering, taper the last \(\epsilon N\) terms by a smooth coefficient \(a_\ell\), with first and second differences \(O((\epsilon N)^{-1})\) and \(O((\epsilon N)^{-2})\). This costs \(O(\epsilon N^2+N)\) pointwise. By the Legendre recurrence, multiplication of the tapered kernel by \(1-\cos\theta\) gives coefficients \(((2\ell+1)a_\ell-\ell a_{\ell-1}-(\ell+1)a_{\ell+1})/(4\pi)\) with absolute sum \(O_\epsilon(1)\). Thus normalized off-diagonal entries are arbitrarily small for separations at least \(C_m/n\), first choosing \(\epsilon\) small and then \(C_m\) large. Any \(m+1\) such normalized vectors have a uniformly positive Gram matrix. A linear combination of coefficient norm one has zero projection onto the \(m\)-dimensional test space, so at least one residual norm exceeds \(a_m n\). A maximal separated set gives the disk covering. For distinct fixed offsets the limiting Gram is strictly positive because a finite exponential sum with distinct frequencies cannot vanish on the open unit disk. This gives the offset bound. The location of a covering disk can include the prescribed direction. Native record 72-JP3.

# Proposition 197. Cost of cancelling the prescribed atom near two distinct balls

## statement

Fix concentric radii \(0<a<b\). Let two admissible hard bodies lie between the balls of radii \(a-h,a+h\) and \(b-h,b+h\), respectively, in the sense of material inclusion. If their complete columns agree for mathematical illumination \(\mu+g_h\), with \(\mu\) a fixed finite angular measure and \(g_h\in L^2(S^2)\), then
\[
 \liminf_{h\downarrow0}
 \frac{\|g_h\|_2}{\log(1/h)/\log\log(1/h)}
 \ \ge\ \left(\frac1{4\pi}\sum_\omega|\mu(\{\omega\})|^2\right)^{1/2}.
\]

## proof

For either radius \(r\) compare the true total to the total for the sphere \(r+h\), zero extended inside. The truncated outgoing inverse on the arbitrary intermediate hard body has a uniform \(H^1\) form bound. Indeed a normalized approximate kernel, extended by zero, converges subsequentially in \(L^2\) to a null field zero in the ball \(r\), satisfying the homogeneous Helmholtz equation outside it and the outgoing sphere condition. The Dirichlet problem there gives zero, and the Gårding bound contradicts normalization. Radial integration from \(r-h\) gives an \(L^2\) trace bound \(C\sqrt h\,\|\nabla v\|_2\) at \(r+h\) for each zero-extended test. The equation for the difference has the larger sphere's pressure as a surface source with norm at most \(C(\|\mu\|_{\mathrm{TV}}+\|g_h\|_2)\). One radial trace bound gives \(O(\sqrt h)\) times this incident norm in \(H^1\), and the second gives \(O(h)\) times it on \(r+h\). Outgoing propagation to a fixed sphere \(c>b\) is bounded there. Changing the ideal sphere from \(r+h\) to \(r\) also costs \(O(h)\) there by smooth radial dependence.

The ideal difference on \(c\) multiplies degree \(\ell\), up to sign, by
\(4\pi i^\ell h_\ell^{(1)}(kc)[j_\ell(ka)/h_\ell^{(1)}(ka)-j_\ell(kb)/h_\ell^{(1)}(kb)]\).
For sufficiently large \(\ell\) its modulus is comparable to \(|j_\ell(kb)|(b/c)^{\ell+1}\), hence is at least \(\exp(-\ell\log\ell-C\ell)\) by the fixed-argument spherical Bessel expansions. Put \(N_h=\log(1/h)/\log\log(1/h)\). Along a sequence with \(\|g_h\|=O(N_h)\), all degrees from a fixed cutoff through \((1-\epsilon)N_h\) of \(\mu+g_h\) have combined norm \(o(1)\) by the near-field estimate. The normalized squared \(L^2\) norm of the truncated measure through degree \(J\), divided by \(J^2\), tends to \(\sum_\omega|\mu(\{\omega\})|^2/(4\pi)\) by the addition kernel and dominated convergence off its diagonal. Letting \(\epsilon\downarrow0\) proves the bound. For the unmodified balls, high-pass filtering an atom at degree \(N\) can give a nonzero near-field mismatch as small as \(\exp(-N\log N+O(N))\) at regular cost asymptotic to \(N/\sqrt{4\pi}\). Exact closure under deformation is a separate condition. Native record 72-JP4.

# Proposition 198. The exterior response of increasing hard solids at a trapped frequency

## statement

Let \(D_n\) be any increasing sequence of admissible solids compactly contained in a fixed smaller ball inside \(B_R\). In \(H^1(B_R)\) let \(X_n\) consist of the hard Dirichlet spaces extended by zero, and \(X=\bigcap_n X_n\). At any prescribed \(k>0\), the full outgoing boundary response on \(\Sigma=\partial B_R\) converges in operator norm from \(H^{-1/2}(\Sigma)\) to \(H^{1/2}(\Sigma)\) to the response on \(X\). This holds even when \(X\) has trapped eigenfunctions at \(k^2\). After projection off the fixed space of those trapped modes, the convergence holds in \(H^1(B_R)\) in the same operator norm. In particular the prescribed pure-plane field has the ordinary limiting exterior far field whenever \(X\) imposes the whole zero trace on a smooth limiting wall and contains its ordinary exterior Dirichlet space as a direct component.

## proof

Let \(\Lambda\) be the exact outgoing spherical Dirichlet-to-Neumann operator, and \(\gamma\) the trace on \(\Sigma\). Use the equivalent Hilbert product
\[
 h(u,v)=\int_{B_R}(\nabla u\cdot\nabla\bar v+C u\bar v)
              -\langle\operatorname{Re}\Lambda\,\gamma u,\gamma v\rangle .
\]
The real spherical multipliers are bounded above and have principal term \(-(\ell+1)/R\). The imaginary multipliers are strictly positive and rapidly decreasing by the Hankel Wronskian. The trace inequality gives coercivity for large \(C\). With this product the outgoing Helmholtz form is represented by \(L=I-J\) with \(J\) compact by Rellich compactness and the smoothing imaginary trace. Write \(P\) for orthogonal projections with a subscript identifying the space. Every null vector of \(P_XL|_X\) has \(\gamma z=0\) by the imaginary part, and then zero conormal on the free outer collar by its weak equation. Thus it vanishes in that collar. The adjoint kernel equals the same finite-dimensional space \(Z\), and in the ambient Hilbert space \(Lz=L^*z\) for \(z\in Z\). On \(V=X\ominus Z\) the limit compression is boundedly invertible.

Let \(Y_n=X_n\ominus X\), so \(P_{Y_n}\to0\) strongly. Both \(JP_{Y_n}\) and \(P_{Y_n}J\) tend to zero in norm. For an outer forcing \(f\), also denoting by \(f\) its ambient Riesz representative, write the genuine solution \(u_n=z_n+v_n+y_n\) in \(Z\oplus V\oplus Y_n\). Set \(v_\infty=(P_VL|_V)^{-1}P_V f\). Testing on \(V\) gives \(\|v_n-v_\infty\|\le o(1)\|y_n\|\). Tests in \(Z\) are allowed in every \(X_n\). Since \(f\) annihilates \(Z\), those tests give \(h(Lz_n,y_n)=0\), using \(Lz=L^*z\) and \(LZ\perp X\). Testing by \(y_n\) now yields
\[
 (1-o(1))\|y_n\|\le\|P_{Y_n}f\|+o(1)\|v_n\|.
\]
This estimate is independent of the possibly large trapped piece.

Choose a real smooth \(\chi\) supported in the common outer collar and equal to one near \(\Sigma\). For \(y\in Y_n\), \(h(y,\chi^2y)=0\) because \(\chi^2y\in X\). Expansion gives \(h(\chi y,\chi y)=\int|\nabla\chi|^2|y|^2\). By compactness the \(L^2(B_R)\) norm on the unit ball of \(Y_n\) tends uniformly to zero. Hence \(\|P_{Y_n}f\|=o(1)\|f\|_{H^{-1/2}(\Sigma)}\). Substitution proves the asserted convergence of \(u_n-P_Zu_n\), and \(\gamma z_n=0\) gives the outer response. The pure-plane forcing is \(\partial_\nu p-\Lambda p\). On a smooth separating Dirichlet wall the exterior component has the unique outgoing Dirichlet solution there. Thus two independently increasing sequences with distinct admissible accessible limiting solids and vanishing difference of their physical columns would yield an exact original counterpair. No such sequences have been exhibited here. Native record 72-KP1.
