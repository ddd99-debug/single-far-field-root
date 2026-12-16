# NSF50-2. Norm limit at zero conductivity and the exact vertical transfer

Use the fixed $k$, $\Omega$ and wall conventions of NSF50-1. The incoming end of a vertical shell segment is determined by the actual geometry. For almost every $a\in d^\perp$ the vertical line $a+zd$ meets the two complete walls transversely and in finitely many points. This follows from Sard's theorem for orthogonal projection of the compact smooth walls and compactness of each regular fiber. Write $I=(z_-,z_+)$ for each component of the open shell on the line and $g_\pm$ for endpoint values of $g$ on $\Gamma$ extended by zero on $\partial A$. For surface $L^2$ data these values make sense in the integral with multiplicity by the area formula and projection Jacobian $|\nu_z|$. Write $\int\sum_I$ for integration over $a$ with this sum. The transfer $Pg(a,z)=g_-$ for $z\in I$ is bounded $L^2(\Gamma)\to L^2(\Omega)$ by the finite shell height. There is no assumed bound on the number of intervals over all $a$.

For $\varepsilon>0$ solve
\[
 (-\varepsilon\Delta+2k\partial_z)u=0,\qquad
   u|_{\partial A}=0,\quad u|_{\Gamma}=g.
\]
Write $R_\varepsilon g=u$ and
$Y_\varepsilon g=-i(\varepsilon\partial_{\nu_B}u-k\nu_z g)$.
These are the shell operators at $\lambda=-i\varepsilon$ in (3) of NSF50-1. The Dirichlet inverse follows for example by coercivity on zero traces after taking the real part.

Then
\[
 \begin{split}
 R_\varepsilon&\longrightarrow P
              &&\text{in norm }H^{1/2}(\Gamma)\to L^2(\Omega),\\
 Y_\varepsilon&\longrightarrow Y_0
              &&\text{in norm }H^{1/2}(\Gamma)\to H^{-1/2}(\Gamma),\\
 \langle f,Y_0g\rangle
       &=-ik\int\sum_I(\bar f_+g_++\bar f_-g_- -2\bar f_+g_-)\,da.     \tag{1}
 \end{split}
\]
In particular the last operator itself maps $L^2(\Gamma)$ boundedly into $L^2(\Gamma)$. The energy retained in the layer has limit
\[
 \lim_{\varepsilon\downarrow0}\varepsilon
            \|\nabla R_\varepsilon g\|_2^2
       = k\int\sum_I |g_+-g_-|^2\,da,                                  \tag{2}
\]
also for $g$ varying strongly in $H^{1/2}$ to the displayed limiting trace.

## Bulk control, including grazing and arbitrary topology

Put $b=2k$. First $\|R_\varepsilon g\|_2\le C\|g\|_{L^2(\Gamma)}$ uniformly for small $\varepsilon$. For smooth data, $|u|^2$ is a subsolution. Let $v$ solve $(-\varepsilon\Delta-b\partial_z)v=1$ with zero traces. It is nonnegative and bounded by $(z_{\rm top}-z)/b$ with a fixed $z_{\rm top}>\sup_{\bar\Omega}z$, by comparison. On the near-boundary strip of width $\varepsilon$ use $C(1-\exp(-\alpha r/\varepsilon))$ where $r$ is the smooth inward distance to the shell boundary. For $\alpha>b+1$, the adjoint operator on this barrier equals
\[
 \frac{C\alpha}{\varepsilon}e^{-\alpha r/\varepsilon}
              (\alpha-b\,\partial_z r-\varepsilon\Delta r).
\]
It dominates $1$ for small $\varepsilon$ and fixed large $C$ chosen also to dominate $v$ on $r=\varepsilon$. Hence $0\le-\varepsilon\partial_{\nu_\Omega}v\le C'$ on both walls. Green's formula against the subsolution yields
$\int_\Omega |u|^2\le-\varepsilon\int_{\partial\Omega}|u|^2\partial_{\nu_\Omega}v$,
as claimed. This passes to trace data by approximation.

For continuous smooth data the limit at every point above a regular transverse position is the lower endpoint value. To see this fix $x=(a_0,z_0)$ in the interval and choose $z_1\in(z_0,z_+)$. In a sufficiently narrow tube $|a-a_0|<R$ the lower endpoint is a smooth graph $z_-(a)$ and the region from that graph to $z_1$ is in the shell. Compare the real and imaginary parts of $u-g_-(a_0)$ with both signs of the bound
\[
 \omega(R)+C\left(\frac{|a-a_0|^2}{R^2}
       +\frac{4\varepsilon(z-z_{\rm bottom})}{b R^2}
       +e^{b(z-z_1)/\varepsilon}\right),
\]
where $z_{\rm bottom}<\inf_\Omega z$, $\omega(R)$ bounds the oscillation of the lower values, and $C$ dominates twice the global boundary supremum. This is a solution of the drift equation and controls the lower, lateral and upper faces by the maximum principle. At $x$ take $\varepsilon\downarrow0$ first, then $R\downarrow0$. Dominated convergence by the global maximum bound gives strong $L^2$ convergence for smooth data. The uniform bulk bound extends this to every fixed $L^2$ datum and then yields operator norm convergence from $H^{1/2}$ by compact inclusion into $L^2$.

## Trace convergence

Choose a bounded $H^1$ lift $\tilde f$ of $f$ on $\Gamma$, zero on $\partial A$. Integration by parts yields
\[
 i\langle f,Y_\varepsilon g\rangle
  =\varepsilon\int_\Omega\nabla\overline{\tilde f}\cdot\nabla u
       -b\int_\Omega\partial_z\overline{\tilde f}\,u
       +\frac b2\int_\Gamma \nu_z\bar f g .
 \tag{3}
\]
For $f=g$ the real part equals $\varepsilon\|\nabla u\|_2^2$, as is seen using $u$ itself as the lift. The bulk bound and Young's inequality in (3) with a bounded lift give $\sqrt\varepsilon\|\nabla u\|_2\le C\|g\|_{H^{1/2}}$. Thus the first term tends to zero in the stated trace operator norm. The remaining terms converge in that norm by the established bulk convergence. Integrating $\partial_z\overline{\tilde f}$ along each segment against $Pg$ gives exactly (1), first for smooth lifts and then by continuity. Taking the real part for $f=g$ proves (2). In particular the computation has not assigned the value one at an incoming segment from $A$, and it retains segments with both endpoints on the same wall.
