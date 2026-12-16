# N235. One wall from the opposite spectral branch

The parameter in this note can be chosen independently of the obstacle or resonance. We keep the ordinary Dirichlet operator in the exterior of A, including when A is toroidal. Use a unit vector $e$ and $z=e\cdot x$ as test coordinates. No new physical illumination is imposed. Write $D_z=-i\partial_z$ and set
\[
 m>0,\quad R=\sqrt{m^2+k^2},\quad
 B=H_A+m^2,\quad
 T=2B^{-1}D_z\quad\text{on }\mathcal V=H^1_0(G_A)
\]
with metric $\|f\|_m^2=\|\nabla f\|^2+m^2\|f\|^2$. The letter $B$ in operator expressions is the positive operator, while $\Gamma_B$ always denotes the physical outer wall. Then $T$ is self-adjoint, $\|T\|\le1/m$ by the elementary form inequality, and $\ker T=0$ by zero extension and the axial derivative. Write $P_-$ for its negative projection. This is the centered version of the pencil in N233. Indeed on the split bounded shell the full two-branch basis is
\[
              e^{\pm i\sqrt{m^2+\kappa_j^2}\,z}\phi_j ,
\]
of eigenvalues $\pm1/\sqrt{m^2+\kappa_j^2}$ for the shell's $T$. This also follows directly by conjugating the eigenvalue equation by the exponential and using compactness of the shell operator and triviality of its kernel.

Let $\phi$ be **any** full shell Dirichlet eigenfunction at $k^2$ and set
\[
 f=e^{iRz}\mathbf1_\Omega\phi,\qquad q=\partial_{\nu_B}\phi
 \quad\text{from the shell},\qquad b=e\cdot\nu_B .
\]
For every $m>0$ and every nonzero such $\phi$, all open spectral subintervals inside either $(-1/m,0)$ or $(0,1/m)$ have positive spectral weight on $f$ in the unsplit space. More precisely
\[
 \begin{split}
 m\|P_- f\|_m^2&\longrightarrow
   \frac1{2\pi}\int_{\Gamma_B}(|b|-|b|^3/3)|q|^2\,dS,\\
 m^2\langle f,(-T)_+ f\rangle_m&\longrightarrow
   \frac1{6\pi}\int_{\Gamma_B}|b|^3 |q|^2\,dS .                       \tag{1}
 \end{split}
\]
Here the positive part of $-T$ is used. Both limits are strictly positive on nonzero modes. Only the **outer** conormal occurs, despite the extension through an entire shell. This is different from applying the free spatial Fourier transform to $f$. In the free case both walls contribute.

## 1. Full spectral support on compact inputs

In fact any nonzero compactly supported $f\in\mathcal V$ (the support may touch the wall) has this full support. In the resolvent $(1-\omega T)^{-1}$ use a complex parameter $\omega$ off the two real cuts $|\omega|\ge m$. For the compact source $Bf$, unlike for arbitrary noncompact inputs, it can be written as
\[
          e^{i\omega z}
      (H_A-(\omega^2-m^2))^{-1} e^{-i\omega z} Bf .                    \tag{2}
\]
The branch of $\sqrt{\omega^2-m^2}$ has positive imaginary part. This follows first by conjugating the equation, since the resulting field at infinity is in $\mathcal V$: for nonreal $\omega$ the imaginary part of the root exceeds $|\Im\omega|$ by squaring the real and imaginary parts using $m>0$. For real $|\omega|<m$ the same decay holds. The equation is unique by self-adjointness of $T$. For a direct justification with the form source, subtract $f$ from (2) and use $2\omega D_z f$ as the compact $L^2$ load instead of $Bf$.

If the spectral projection of $f$ vanishes on one such subinterval, then (2) continues on the reciprocal subinterval as a $\mathcal V$-valued function by the spectral theorem. There it vanishes outside a ball, since after real modulation it is an $L^2$ solution of a positive-frequency Helmholtz equation outside that ball. The latter assertion follows by spherical harmonics and the two radial solutions of size $1/r$ in each order. Local distribution testing there and the identity theorem show that (2) vanishes outside the same ball for all $\omega$ off the cuts.

The Taylor coefficients at zero now show that the entire closed cyclic space of $f$ for $T$ consists of fields supported in that fixed ball. On this space $T$ is compact, by the compact embedding into $L^2$ there and $\|Tg\|_m\le 2\|g\|_2$ by integration by parts. Its restriction is self-adjoint and injective, so if $f\ne0$ it has an eigenvector. Conjugation as in (2) makes such a vector a homogeneous Helmholtz solution in $G_A$ vanishing in the remote region. This contradicts connectedness and unique continuation.

## 2. The boundary layer at large mass

Write $V=RT$, $h=e^{iRz}q\,dS_B$, $g=B^{-1}h$. In the unsplit energy dual,
\[
                 (1-V)f=g .                                          \tag{3}
\]
This follows by the Dirichlet Green formula. The conjugated expression $B-2RD_z$ on $f$ removes the exponential and leaves $H_A-k^2$ on $\mathbf1_\Omega\phi$. The inner face drops out because tests already have zero trace there. The trace inequality
\[
            \|u\|_{L^2(\Gamma_B)}\le C m^{-1/2}\|u\|_m,\qquad m\ge1
\]
follows by integrating the normal derivative of a cutoff times $|u|^2$ in a fixed tubular neighborhood. Thus $m\|g\|_m^2=O(1)$.

For every continuous $J$ on $[-2,2]$, with $m$ large enough to have $\|V\|\le2$,
\[
 \lim m\langle g,J(V)g\rangle_m
   =\int_{\Gamma_B}\! |q|^2\int_{\mathbb R}
      J\left(\frac{2(1+bt)}{1+|e+t\nu_B|^2}\right)
                     \frac{dt}{2\pi(1+|e+t\nu_B|^2)}\,dS .             \tag{4}
\]
It suffices to prove (4) for powers. The trace in $\langle h,V^j B^{-1}h\rangle$ can be computed with the free operators up to exponentially small errors for fixed $j$. Start with a fixed smooth compact cutoff equal to one near the outer wall and supported in $G_A$. Each free iterate and its first derivatives are exponentially small in the fixed transition region by the kernel estimate below. For $j=0$ the commutator of the cutoff with $B$ is the only error. For subsequent steps add the commutator with $2R D_z$ and the previous energy error acted on by $V$, by subtracting the equations before applying $B^{-1}$. These errors are exponentially small in energy after inversion. This proves the replacement by induction and the trace inequality.

The free kernel of that iterate at separation $Y$ is $m(R/m)^j K_j(mY)$ where
\[
 \widehat K_j(\xi)=\frac{(2\xi\cdot e)^j}{(1+|\xi|^2)^{j+1}},\qquad
                       \widehat u(\xi)=\int e^{-i\xi X}u(X)dX .
\]
Uniformly for unit $e$, $|K_j(X)|\le C_j e^{-c|X|}/|X|$, with exponential decay also for derivatives away from the origin. Indeed apply $(2D_z)^j$ to the heat integral for the inverse power. In absolute value the result is bounded by a constant times
\[
             \int_0^\infty s^{j/2-3/2}e^{-s-|X|^2/(8s)}ds
\]
by the Gaussian derivative bound. Keeping half the exponential for decay gives the assertion, and additional derivatives on $|X|\ge1$ cause no problem.

On the wall double integral freeze the first point $X$, and use $Y=m(X-X')$ for the rescaled second variable. The surface Jacobian after scaling is $m^{-2}$ times a graph Jacobian tending to one on the tangent plane. Off a fixed graph patch the integral tends exponentially to zero by compactness and embeddedness. On each patch local graph coordinates and the preceding integrable bound on the rescaled two-surface give dominated convergence with the phase $e^{-i e\cdot Y}$. Thus the limit per first point is
\[
 |q(X)|^2\int_{\nu_B^\perp} K_j(Y)e^{-i e\cdot Y}dY
       = |q(X)|^2\int_\mathbb R\widehat K_j(e+t\nu_B)\,\frac{dt}{2\pi}.
\]
The restriction identity follows by approximate identity in the normal coordinate and Fourier inversion, since the transverse plane integral is continuous under normal displacement by the same bounds and the symbol on a normal line is integrable. This proves (4).

The limiting measure in (4) has no mass at zero, since $1+bt$ is never identically zero as a function of $t$. By (3) the two tests for (1) therefore use
\[
 J(v)=\frac{\mathbf1_{v<0}}{(1-v)^2},\qquad
 J(v)=\frac{(-v)_+}{(1-v)^2}
\]
with both set to zero near $1$. Approximate the jump at zero from above and below. In the second limit $m/R\to1$. The factor $1-v$ on the ray is $t^2/(1+|e+t\nu_B|^2)$. Thus for $c=|b|>0$ the two integrals after removing the factor $1/(2\pi)$ become
\[
 \int_{1/c}^\infty\frac{2-2cu+u^2}{u^4}\,du=c-c^3/3,\qquad
 \int_{1/c}^\infty\frac{2(cu-1)}{u^4}\,du=c^3/3 .
\]
At $c=0$ both vanish. The full result follows. Positivity follows from an open set of nonzero $b$ near an extremum of $z$ on the compact wall and boundary Cauchy uniqueness for the mode. All limits are uniform on its fixed finite-dimensional unit sphere by polarization. The free version follows by retaining the inner face too, since the cross integrals in (4) are exponentially small for powers owing to positive clearance.

## Scope

The calculation takes place in the unsplit actual geometry, including the full Dirichlet condition at A. In particular the spectral content of a shell eigenmode changes even across the entire opposite branch. It is not justified to carry its one-sign property in the shell into the larger exterior. At a match the original total is still present on the *other* side of B and its truncation contributes the opposite interface load, so cancellation there cannot be excluded by (1). A mixed physical total as in R998 has this same cancellation. No contradiction with the individual prescribed plane or construction has been obtained here.
