# A cubic inverse-thickness obstruction for a flat nonnegative scalar coating

**Status.** Author-side theorem. For the selected strictly nested spherical cores every sequence of exact scalar replacements would require the scale below. This result concerns scalar potentials. The stronger exclusion for actual connected hard constructions is [packet 10](resume-hard-satellite-removal-10.md).

Use the fixed \(k,d,a,b,R\) of [packet 09](resume-scalar-hard-coating-09.md), including its nonresonance and single-degree chamber. There exist \(c,\epsilon_0>0\) such that any smooth real \(V\ge0\) supported in \(R-\epsilon<r<R+\epsilon\), \(0<\epsilon<\epsilon_0\), for which the two genuine sound-soft balls give equal full far fields under \(e^{ikd\cdot x}\) for \((\Delta+k^2-V)U=0\), must satisfy
\[
                       \epsilon^3\|V\|_\infty\ \ge c .                        \tag{1}
\]
In addition, for every fixed nonempty open angular cap \(C\), its integrated potential is at least \(c_C/\epsilon\) for sufficiently small \(\epsilon\) at an exact match. These are necessary conditions with constants depending on the fixed geometry. No angular derivative bound is imposed on \(V\).

## Uniform boundary estimates at a match

Write \(r_i=R-\epsilon,\ r_+=R+\epsilon\). On the inside of the coating the actual common shell field has a single spherical degree, so
\[
 f(\omega)=U(r_i,\omega)=v\cdot\omega,\qquad
 \partial_rU(r_i,\omega)=\beta_i f(\omega),\quad
 \beta_i=L'(r_i)/L(r_i)\in\mathbb R .
\]
Here \(v\ne0\) by unique continuation, \(\beta_i\) stays bounded, and \(s=|v|\to0\) uniformly along matching sequences by packet 09. Use \(g=U(r_+,\cdot)\) and \(E=\int_{r_i<r<r_+}(|\nabla U|^2+V|U|^2)\). Packet 09 supplies a uniform bound on \(E\) for all sufficiently thin exact matches. Throughout, sphere norms and tests are in the unit angular coordinates; positive factors \(r_i^2,r_+^2\) are bounded above and below.

The radial fundamental theorem of calculus gives
\[
 \|g-f\|_2\le C\sqrt{\epsilon E},\qquad
 \sup_{r_i\le r\le r_+}\|U(r,\cdot)\|_2\le C(s+\sqrt{\epsilon E}).
\]
At the outer edge the exact normal derivative is \(q_{r_+}+\Lambda_{r_+}g\), where \(q_\rho\) is the ordinary sound-soft radius-\(\rho\) sphere's plane conormal, and \(\Lambda_\rho\) lifts outgoing Dirichlet data there. Integration by parts in the coating bounds
\[
 E\le C\{\|g\|_2+\|g\|_2^2+s^2+\epsilon(s^2+\epsilon E)\}.
\]
Indeed \(\Re\langle\Lambda_{r_+}g,g\rangle\le C\|g\|_2^2\), the inner Robin term is bounded by \(Cs^2\), and the volume term is \(k^2\int |U|^2\). The preceding trace bounds and Young's inequality therefore give \(E\le C(s+\epsilon)\).

For each fixed real spherical polynomial \(\chi\) the form
\[
 B_\rho(g)=\Im\int_{S^2}\chi\bar g\,(q_\rho+\Lambda_\rho g)
\]
is uniformly Lipschitz on bounded subsets of \(L^2\) for \(\rho\) near \(R\). To verify the quadratic term write \(\Lambda_\rho=D_\rho+iH_\rho\) with self-adjoint diagonal parts. The imaginary part \(H_\rho\) is bounded uniformly, from the Wronskian in its spherical eigenvalues. The imaginary part of the quadratic form with \(D_\rho\) uses only the commutator with multiplication by \(\chi\), divided by \(2i\) up to sign. If \(\chi\) has degree \(m\), multiplication couples orders differing by at most \(m\), by spherical harmonic multiplication. The differences of their \(D_\rho\) eigenvalues are bounded uniformly: each eigenvalue is \(-(\ell+1)/\rho+O(1)\) uniformly at large \(\ell\) for this compact set of \(\rho\). On each one of the \(2m+1\) diagonals the operator norm is bounded by that eigenvalue difference bound times \(\|\chi\|_\infty\), by orthogonality of distinct input and output degrees on the diagonal. This proves the assertion for smooth \(g\), with continuous extension to \(L^2\).

Conservation of \(\Im(\bar U\nabla U)\) in the coating and vanishing radial current pointwise on its inner edge give
\[
       |B_{r_+}(g)|\le C_\chi\sqrt{\epsilon}(s+\sqrt{\epsilon E})\sqrt E .
\]
Using Lipschitz continuity to replace \(g\) by \(f\) costs \(O_\chi(\sqrt{\epsilon E})\). The quadratic term at \(f\) is \(O_\chi(s^2)\).

The real-linear map \(v\mapsto\Im(\overline{v\cdot\omega}\,q_R(\omega_z))\) is injective. At every latitude \(-1<\mu<1\), its zero Fourier coefficients in longitude imply \(\Im(\bar v_x q_R(\mu))=\Im(\bar v_y q_R(\mu))=0\), and also \(\mu\Im(\bar v_z q_R(\mu))=0\). If any component of \(v\) were nonzero, all Legendre coefficients of \(q_R\) would lie in one complex real line. The nonzero coefficients are proportional to \((2\ell+1)i^\ell/h_\ell^{(1)}(kR)\). Consecutive phases differ asymptotically by \(\pi/2\), as proved in packet 09, giving the contradiction. Consequently finitely many real polynomial tests \(\chi\) detect the map with lower bound \(c|v|\), by density and finite dimensionality. Smooth dependence of the physical sphere conormal on its radius preserves this bound at \(r_+\). Applying the preceding estimates for these tests yields \(s\le C(\sqrt{\epsilon E}+s^2)\). Absorb \(s^2\) using \(s\to0\), and combine with \(E\le C(s+\epsilon)\). The conclusions are
\[
                 |v|+\|g\|_2+E\le C\epsilon .                               \tag{2}
\]
The fixed cap source test in packet 09 has \(\liminf|\int VU\psi|>0\). Cauchy–Schwarz and (2) give the stated \(c_C/\epsilon\) mass on the cap.

## Positive angular transfer through a thin ring

Consider a hypothetical sequence of exact matches with \(\epsilon\downarrow0,\ M=\|V\|_\infty,\ \epsilon^3M\to0\). Choose a radial distance \(\ell\to0\) with
\[
 \sqrt{\epsilon}\ll\ell,\qquad
          \ell(1+|\log\epsilon|+\epsilon\sqrt M)\longrightarrow0 .           \tag{3}
\]
This is possible since \(\sqrt\epsilon(1+|\log\epsilon|+\epsilon\sqrt M)\to0\), for instance by taking the geometric mean of \(\sqrt\epsilon\) and the reciprocal of the bracket. Put \(r_o=R+\ell\) and \(h=r_o-r_i\).

The true exterior values on \(r_o\) satisfy uniformly in angle
\[
                     U(r_o,\omega)/\ell\longrightarrow q_R(\omega_z).         \tag{4}
\]
Indeed subtract the true zero-total-trace sphere solution \(U_{r_+}^0\). The resulting outgoing lift of \(g\) has \(L^\infty\) norm at \(r_o\) bounded by \(C\|g\|_2/(\ell-\epsilon)\). Its order-\(l\) multiplier has modulus at most \(C(r_+/r_o)^{l+1}\), from the fixed-argument spherical Hankel expansion uniformly for both radii in a compact positive interval and adjustment of finitely many orders. The harmonic addition theorem and Cauchy–Schwarz give the stated bound by summing \(\sum_l(2l+1)(r_+/r_o)^{2l+2}\). Dividing by \(\ell\), (2)–(3) make this error tend to zero. Uniform radial Taylor expansion of the sphere solution gives \(U_{r_+}^0(r_o)/\ell\to q_R\), completing (4).

For real data \(G\) on \(r_o\), let \(P_VG\) be the value on \(r_i\) of the solution with that outer Dirichlet data and the actual constant inner Robin law \(\partial_r u=\beta_i u\). This is a positive linear operator. On functions zero at \(r_o\), the squared volume \(L^2\) norm is at most \(Ch^2\|\partial_r u\|_2^2\) and the squared inner trace at most \(Ch\|\partial_r u\|_2^2\), by radial integration. Thus the real form for \(-\Delta+V-k^2\) with boundary contribution \(\beta_i\int_{r_i}|u|^2\) is coercive for small \(h\). Testing with the negative part proves the comparison principle, including inhomogeneous ordered Robin inequalities. It also gives \(0\le P_VG\le P_0G\) for nonnegative data.

There is a lower bound uniform in angle,
\[
           P_V1\ \ge\frac{c\,e^{-2\epsilon\sqrt M}}
                                {1+h(1+\sqrt M)} .                           \tag{5}
\]
Compare with a positive radial subsolution for \(-\Delta+M\mathbf1_{(r_i,r_+)}\). Write it as a constant times \(b(r)/r\); take \(b(r_i)=1,\ b'(r_i)=B\ge\max(0,\beta_i+1/r_i)\) with \(B\) fixed. On the inner segment use \(b''=Mb\), and on the remaining segment \(b''=0\), with continuous derivative. Normalize to outer value one. This solves a stronger volume equation and has outer-normal Robin residual nonpositive at \(r_i\), as required for a subsolution. The formula for \(\cosh(2\epsilon\sqrt M)\), \(\sinh(2\epsilon\sqrt M)/\sqrt M\) with value \(2\epsilon\) at \(M=0\), and the following linear segment give \(b(r_o)\le C[1+h(1+\sqrt M)]e^{2\epsilon\sqrt M}\). This proves (5).

For any fixed angular distance \(D>0\), the transfer of data of modulus at most one supported distance at least \(D\) from \(\omega_0\) is bounded at \(\omega_0\) by \(C e^{-c_D/h}\), with constants uniform in \(\omega_0,V\). A real supersolution is
\[
 C b_0(r)\exp\{\lambda(1-\omega\cdot\omega_0-[1-\cos D])\},\qquad
 b_0(r)=\frac{r_i}{r}
       [\cos(\gamma(r-r_i)/h)-B_0h\sin(\gamma(r-r_i)/h)] .
\]
Take \(\gamma=\pi/4\), \(B_0\) sufficiently large and fixed so that \(-b'_0(r_i)+\beta_i b_0(r_i)\ge0\). Then \(b_0\) is bounded above and below by positive constants. Its radial negative Laplacian equals \((\gamma/h)^2 b_0\). For the angular exponential its logarithmic Laplacian quotient is bounded above by \(2\lambda+\lambda^2\). Choose \(\lambda=c_0/h\) with \(c_0>0\) sufficiently small. The product is a supersolution of \(-\Delta+V-k^2\) everywhere in the annulus. At \(r_o\) it dominates the absolute value of the indicated data after increasing \(C\). Comparison proves the bound. Complex real and imaginary parts may be tested separately.

By (3) the off-cap estimate divided by the right side of (5) tends to zero for every fixed \(D>0\). Here \(\log(1+\sqrt M)=O(1+|\log\epsilon|)\) along this sequence. Therefore \(P_VG(\omega)/(P_V1)(\omega)\) converges uniformly to \(G_0(\omega)\) whenever \(G\to G_0\) uniformly with \(G_0\) fixed and continuous. To see it, test the difference \(G-G_0(\omega)\) on a cap and its complement with a smooth cutoff. Positivity bounds the first contribution by its local modulus of continuity times \(P_V1\); the second contribution is negligible by the off-cap estimate. Then let the chosen cap radius shrink.

Apply this assertion to the complex boundary data (4). The physical inner trace gives exactly
\[
          \frac{v\cdot\omega}{\ell(P_V1)(\omega)}
                            \ \longrightarrow\ q_R(\omega_z).
\]
Extract \(v/|v|\to v_*\) of unit length. The denominator is strictly positive real. At every point with both \(v_*\cdot\omega\ne0\) and \(q_R(\omega_z)\ne0\), the two limiting complex phases must agree. Thus \(\Im(\overline{v_*\cdot\omega}\,q_R(\omega_z))=0\) everywhere, including the remaining points where the product is zero. The injectivity established above forces \(v_*=0\), a contradiction. This rules out any sequence with \(\epsilon^3 M\to0\) and proves (1).

## Retaining the specified input and output of the anisotropic coating

For the *fixed* nonzero interior and exterior fields of packet 08, up to any constant phase on the interior side, a stronger conclusion applies to arbitrary real scalar potentials, even if both signs are allowed. If a scalar coating in \(R<r<R+\epsilon\) reproduces these two germs, it must obey
\[
    \int_{R<r<R+\epsilon}|\nabla U|^2\ge c/\epsilon,\qquad
                          \|(V)_-\|_\infty\ge c'/\epsilon^2 .                 \tag{6}
\]
Indeed the inner radial current vanishes pointwise, whereas the prescribed outer radial current at \(R\) is not identically zero. Its formula is \(\Im(\overline{tY}q_R)+\Im\tau\,|tY|^2\). On the equator \(\omega_z=0\) its values at opposite points sum to \(2\Im\tau\,|t\omega_x|^2\). Choose a real smooth angular test detecting this discrepancy. The corresponding radial integrals differ by an amount bounded away from zero also at \(R+\epsilon\), by smooth exterior dependence. Any real scalar potential conserves \(\Im(\bar U\nabla U)\), so integration of its divergence against that test gives \(c\le C\|U\|_{L^2(\mathrm{coat})}\|\nabla U\|_{L^2(\mathrm{coat})}\). The inner trace has fixed norm, whence radial integration bounds the first factor by \(C(\sqrt\epsilon+\epsilon\|\nabla U\|_2)\). This gives the first bound of (6). Both boundary value–normal derivative pairings are bounded because both endpoint germs are fixed. The real energy identity for \(E_1=\|\nabla U\|_2^2\) therefore gives
\[
     E_1-O(1)\le(k^2+\|V_-\|_\infty)\|U\|_2^2
                  \le C(k^2+\|V_-\|_\infty)(\epsilon+\epsilon^2 E_1).
\]
By the first bound, \(\epsilon\le C\epsilon^2E_1\), proving the second bound. Thus even arbitrarily high repulsion cannot implement these particular endpoints in an arbitrarily thin layer. The attractive part required by (6) is absent in a flat repulsive hard-hole limit.

The argument for (1) permits both endpoint fields to change and imposes no angular resolution bound. The possibility of a scalar coating above the required growth with changed endpoints, or of a finite-thickness coating with different transfer behavior, is unresolved.
