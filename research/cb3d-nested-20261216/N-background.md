# N92. A strict spectral loss for the whole shell eigenspace with the inner obstacle present

The auxiliary frequencies below use the same geometry and the same unit direction. The original frequency $k>0$ is fixed. We do not assume a match, and allow the entire Dirichlet eigenspace (or its axial part) of $\Omega=B\setminus\bar A$. Write $z=d\cdot x$, $p_t=e^{itz}$, $L_t=-\Delta-2it\partial_z$, and $G_A=\mathbb R^3\setminus\bar A$. All integrals in space are three dimensional, in the axial reduction with weight $2\pi\rho$. In contrast to the whole-space calculation NHO, the *background obstacle A* remains in this calculation.

For $\phi\in E_k$ let
\[
 h=e^{-ikz}\partial_{\nu_B}\phi\,dS_B,\qquad
 W={\bf1}_\Omega e^{-ikz}\phi.
\]
The normal points out of $B$. Denote by $T_s h$ the solution of $L_s v=h$ in $G_A$, trace zero on A, selected by requiring that $p_s v$ is the Dirichlet outgoing field of the load $p_s h$. Use the decaying kernel for $\Im s>0$, the $e^{itr}/(4\pi r)$ convention at all real $t\ne0$ including negative $t$, and the decaying exterior Laplace problem at zero. Let $E_h(t)$ be the far coefficient of $p_t T_t h$ at real $t\ne0$. Independently let $F_A(t)$ be the actual full scattered coefficient of A at the unit plane $p_t$ in that convention. On angular $L^2$ let $\Pi(t)$ be orthogonal projection onto $\mathbb C F_A(t)$, well-defined for $t\ne0$ by Rellich and the nonzero wall value.

Then
\[
 \int_{\mathbb R}\frac{t^2\|E_h(t)\|^2}{16\pi^3(t-k)^2}\,dt
       =2k^2\|\phi\|^2_{L^2(\Omega)} .                                      \tag{1}
\]
For every $\phi\ne0$, on **every nonempty open frequency interval** the part of this integral with $E_h$ replaced by $(I-\Pi)E_h$ is strictly positive. Consequently, for a fixed shell with nonzero eigenspace,
\[
 \int_{\mathbb R}\frac{t^2\|\Pi(t) E_h(t)\|^2}{16\pi^3(t-k)^2}\,dt
       \le(1-\epsilon)\,2k^2\|\phi\|^2_{L^2(\Omega)},\qquad \epsilon>0.        \tag{2}
\]
The constant may depend on the entire geometry and frequency.

## Energy and boundary measure

Put $M(s)=s\langle h,T_s h\rangle$, with conjugation on the first argument. Standard exterior layer theory, or subtraction of the free layer followed by the exterior Dirichlet solution, gives local analyticity of the outgoing solution and traces at each real frequency including zero. More explicitly near any real nonzero frequency use the combined double and single layer on A, with a nonzero imaginary coupling of the sign selecting the outgoing exterior, and analytic kernels in $s$. The Fredholm inverse exists by outgoing uniqueness and interior impedance uniqueness. At zero the exterior decaying Laplace problem can use the invertible Newton single layer on A. These inverses remain analytic on small disks. In the upper half-plane use the nonnegative Dirichlet Laplacian resolvent at $s^2$. Away from both walls the resulting field $p_s v$ is an outgoing compact-source potential by the exterior representation.

For $\Im s>0$ we have $v=T_s h\in\dot H^1_0(G_A)$, extended by zero through A. Indeed $v=e^{is(r-z)}O(1/r)$ at infinity with the corresponding differentiated symbol bounds. Angular integration of $e^{-2\Im s\,(r-z)}$ costs $O_s(1/r)$ and with an extra $|\hat x-d|^2$ costs $O_s(1/r^2)$. This proves the gradient and cutoff estimates. In the drift integration by parts, the boundary integral of $|v|^2$ on large spheres tends to zero. Absolute integrability of $\bar v\partial_z v$ there follows since the phase derivative has factor $1-\hat x\cdot d$. Thus
\[
           \Im M(s)=(\Im s)\|\nabla T_s h\|_2^2.
\]
For example $\langle v,h\rangle=\|\nabla v\|^2+2s\langle v,-i\partial_z v\rangle$ with real drift form. The real-axis flux identity for the remodulated field gives
\[
              \Im M(t)=\frac{t^2}{16\pi^2}\|E_h(t)\|^2.
\]
The scalar Herglotz representation has no singular measure on the line by local holomorphic extension from above and Stieltjes inversion. Its linear coefficient vanishes. In fact for $s=iY$ one has $\|\nabla v\|^2=\Re\langle h,v\rangle$ so the gradients are uniformly bounded in the energy space. Each weak limit as $Y\to\infty$ solves $\partial_z v=0$ on $G_A$ by division by $Y$. Its zero extension still solves this equation throughout space, by zero trace, and is in $L^6$, hence vanishes. This proof includes bounded vertical fluid intervals. The energy identity now gives strong convergence to zero and thus $\Im M(iY)/Y\to0$.

In $G_A$, $L_k W=h$ so $T_k h=W$ by uniqueness and $E_h(k)=0$. Testing $L_s v=h$ with $W$ and using the compactly supported equation for $W$ gives
\[
          M(s)=(s-k)\langle\nabla W,\nabla T_s h\rangle .
\]
Here $\langle W,h\rangle=0$ and the drift is symmetric on this pairing. Taking the derivative at $k$ gives $\|\nabla W\|^2$, equal to $2k^2\|\phi\|^2$ by the Dirichlet eigenvalue identity and zero integrated momentum (test the conserved current of $\phi$ with the height). The Herglotz formula or the limit of $\Im M(k+i\eta)/\eta$ as $\eta\downarrow0$ now gives (1).

## Why the loss is strict

Suppose proportionality holds almost everywhere on one interval. All exterior far coefficients used here continue real analytically through every real parameter including zero, by the same local inverses, the analytic incident field on bounded sets and the far coefficient formula. Apply this to the alternating product of the two patterns, tested with arbitrary angular functions. Thus proportionality holds also throughout a positive interval near zero. If $E_h(t)=\alpha(t) F_A(t)$ there, subtract $\alpha(t)p_t^{-1}U_A(t)$ from $T_t h$ in the entire exterior of A. By Rellich the result is $-\alpha(t)$ outside B. In the shell, by the low-frequency Dirichlet inverse, it is $-\alpha(t)\eta_t$, where
\[
       L_t\eta_t=0,\qquad \eta_t|_A=0,\qquad \eta_t|_B=1 .
\]
In particular
\[
                  h=-\alpha(t)\,\partial_{\nu_B}\eta_t\,dS_B.
\]
The scalar cannot be zero since $h\ne0$ by boundary Cauchy uniqueness. The normal derivatives for all these $t$ therefore belong to one fixed complex line.

Write $H=\eta_0$, $V=\partial_t\eta_t|_0$. Both traces of $V$ vanish and $\Delta V=-2i\partial_z H$. Thus $\int_{\partial B}\partial_\nu V=-2i\int_\Omega H\partial_z H=0$, where the boundary integral denotes the whole B wall. The integral of $\partial_\nu H$ is $\int_\Omega|\nabla H|^2>0$. Analyticity and the proposed fixed line would imply $\partial_\nu V=0$ there. But if $Z$ is harmonic with values zero on A and $z$ on B, then
\[
\begin{split}
 2\int_\Omega Z\partial_z H
 &=\int_{\partial B} z^2\partial_\nu H+|B|-\int_\Omega|\nabla Z|^2\\
 &\ge |B|-\int_\Omega H^2 >0 .
\end{split}
\]
Indeed $\Delta(zH)=2\partial_z H$, and the outward flux of $z d$ on B is $|B|$. The competitor $zH$ for $Z$ has energy $\int_{\partial B}z^2\partial_\nu H+\int_\Omega H^2$ by integration by parts. Green's identity for $V,Z$ now contradicts zero outer derivative of $V$. This proves strict loss. Compactness of the finite-dimensional unit sphere gives (2), using (1) for continuity.

## What this does and does not detect

For the physical candidate $h=e^{-ikz}q_B\,dS_B$ the same integral identity would hold, including the strict deficit. At the specified frequency the background response is zero in every direction. The proof of loss concerns the response at other frequencies of a **frozen** demodulated outer source in a **frequency-dependent** true inner exterior. It makes no identification of that response with the field of a different pure experiment. For real mixed walls the shell identity and strict deficit also hold with their shell eigenfunction. In particular no premise supplies saturation of (2) for a pure match.
