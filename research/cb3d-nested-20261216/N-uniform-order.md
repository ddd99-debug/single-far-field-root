# N99. A uniform finite order of detection even with mode reselection and lags

Combine NBG-2 and N97. In the geometry of a putative match the restriction to the axial problem is enough to justify analyticity of the outer wall. No additional hypothesis is needed for this step. The meridian of B is a smooth zero curve of a real analytic component of $U_A$ which is not identically zero. At positive radius its leading homogeneous term at a zero is a nonzero planar harmonic polynomial by the axial equation. Thus its zero rays are simple in angle. In coordinates with one axis tangent, substitute $(t,tv)$, divide by the vanishing order in $t$, and apply the analytic implicit function theorem at the tangent slope. The smooth graph must equal this branch on both sides. At an axial pole the leading harmonic polynomial in three dimensions is zonal. Its restriction to the unit sphere satisfies the Legendre ordinary differential equation and is nonzero as a function. It vanishes at the horizontal tangent plane, so its derivative with respect to latitude there is nonzero by ordinary differential equation uniqueness. The same substitution in a signed meridian gives an even analytic height graph, analytic as a function of the squared radius. This uses the smooth axis regularity of the physical field. Consequently the conormal traces in the full shell eigenspace are analytic on B, as are $g_{iY}$ from N97, by analytic elliptic boundary regularity (subtract the constant trace in the latter case). The inner wall need not be analytic.

Let $\phi_j$ be an orthonormal basis of the full complex shell eigenspace at $k^2$, dimension $m>0$. Use the $m+1$ actual far coefficients
\[
   L_\sigma(t)=\big(E(t;\sigma,\partial_\nu\phi_1),\ldots,
                      E(t;\sigma,\partial_\nu\phi_m), F_A(t)\big)
\]
as the columns of an operator into angular $L^2$. For every real continuous delay the columns are independent except at discrete real frequencies. Even allowing $\sigma$ to range over the entire chord 1-Lipschitz family there are constants $c>0$, $h_0>0$, $N<\infty$ for the given pair such that
\[
       \int_{k-h}^{k+h} s_{\min}(L_\sigma(t))^2\,dt
                        \ \ge\ c h^{2N+1},\qquad 0<h<h_0 .
\]
The minimum singular value allows arbitrary normalized combinations selected separately at every frequency, including cancellation against a scalar multiple of the response of A.

Indeed, if the exterior product of all columns vanished identically, at small positive $t$ the first $m$ columns would still be independent by exterior uniqueness and the low-frequency shell Dirichlet inverse. The subtraction of N92 therefore gives
\[
                e^{-it(\sigma-z)}g_t\in
                 V=\operatorname{span}\{e^{-ik\sigma}\partial_\nu\phi_j\}.
\]
Continue meromorphically to zero and positive imaginary frequencies as in N97. At zero, $g_0>0$ and $e^{ik\sigma}g_0$ is analytic on B. Thus $\sigma$ is analytic locally by taking a logarithm, using continuity and $k\ne0$. On every downstream patch of N97 the exponential rate of $g_{iY}$ is zero, uniformly on closed smaller patches (the proof of (2) uses uniform margins there). A nonzero element of $V$ cannot vanish on an open patch by Cauchy uniqueness. Norms given by restriction to any two such closed patches with interior, in the supremum norm, are therefore equivalent on $V$. Two different values of $\sigma-z$ at downstream points would give an exponentially divergent ratio on sufficiently small such patches for $e^{Y(\sigma-z)}g_{iY}$. Hence $\sigma-z$ is constant there, and by analyticity on the entire connected wall. Now (3) of N97 applies on an open patch strictly outside the shadow, again violating norm equivalence with a downstream patch. This proves the claimed independence off a discrete set by analyticity in frequency.

Normalize each delay at a single point (a harmless unit factor on the first $m$ columns for real $t$). The resulting family is compact in the uniform norm. The Hilbert-space exterior product $D_\sigma$ is analytic near $k$ with uniform bounds and continuous Taylor coefficients in this parameter by the bounded-source formulas. The preceding result and compactness give $N$ and a uniform lower bound on the maximum norm of the first $N+1$ Taylor coefficients, counting the constant. Integrate the squared norm of its Taylor polynomial on the stated interval. The positive definite Gram matrix of $1,x,\ldots,x^N$ on $[-1,1]$ gives a lower bound by a fixed multiple of $h^{2N+1}$. The squared integral norm of the remainder is $O(h^{2N+3})$. Finally all singular values are uniformly bounded and their product equals $\|D_\sigma\|$, giving the assertion.

This rules out a flat band of coincidences under all these changes. The first $m$ columns are identically zero at the designated point $k$ whether or not the outer physical pressure lies in their source space. Consequently no pointwise lower bound at $k$ follows. Even the mixed double walls having analytic B admit these tests.
