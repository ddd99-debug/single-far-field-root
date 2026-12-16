# NPC34-01. A positive parabolic capacity and its exact Newton replacement

Put the origin on the rotation axis of $A$ and use $z=d\cdot x_{\rm phys}$ relative to this origin. The known constant phase can be divided out everywhere in the calculation and restored in the physical field. Write
\[
 x=r+z,\qquad y=r-z,\quad \rho=\sqrt{xy},\quad r=(x+y)/2,\quad
 dV=\tfrac12 r\,dx\,dy\,d\vartheta .
\]
Here $\vartheta$ is the physical azimuth. In particular this coordinate calculation does not remove the three-dimensional radial weight. The normalized angular average will be denoted by $\fint d\vartheta$.

Fix $\beta>1$ and
\[
 A_0(r)=(e+r)\log^\beta(e+r),\qquad
 \Lambda(R)=\int_R^\infty\frac{dr}{A_0(r)}
           =\frac{\log^{1-\beta}(e+R)}{\beta-1}.
\]
This $A_0$ is a weight, not a body. For a correction $g$ use $W=\bar p g$ and the energy
\[
       \mathcal E(g)=\fint d\vartheta\int_0^\infty\!\int_0^\infty
                    A_0(r)|W_x|^2\,dx\,dy .                            \tag{1}
\]
The Hilbert space consists of fields absolutely continuous on finite $x$ intervals for a.e. $(y,\vartheta)$ with limiting value zero as $x\to\infty$ and finite (1). Indeed $A_0^{1/2} W_x$ is unitary onto $L^2(dx\,dy\,d\vartheta/(2\pi))$: reconstruct by integration from $+\infty$. A useful pointwise bound is
\[
  |W(x,y,\vartheta)|\le \sqrt{2\Lambda(r)}\,H(y,\vartheta),\qquad
  H^2(y,\vartheta)=\int_0^\infty A_0((t+y)/2)|W_t(t,y,\vartheta)|^2dt.   \tag{2}
\]
Consequently $\|g\|_{L^2(r<R)}\le C R\sqrt{\mathcal E(g)}$. Traces on the physical axis are not imposed on this auxiliary space of corrections; a true total keeps its ordinary three-dimensional regularity there. In particular the directional norm weights a derivative that annihilates the whole outgoing radial phase after division by $p$.

For compactly supported $L^2$ tests $v$ with conjugate-linear first slot, the exact dual norm is
\[
 \mathcal E^*(v)=\fint d\vartheta\int_0^\infty\!\int_0^\infty
              \frac{|Q_v(x,y,\vartheta)|^2}{A_0((x+y)/2)}\,dx\,dy,
 \quad
 Q_v(x,y,\vartheta)=\pi\int_0^x \tfrac{t+y}{2}(\bar p v)(t,y,\vartheta)\,dt .
                                                                         \tag{3}
\]
That is, $\sup_g|\langle v,g\rangle|^2/\mathcal E(g)=\mathcal E^*(v)$. Substitute the reconstruction in the pairing, use Fubini first for compact derivative data and then density with (2). The lower endpoint $0$ in $Q_v$ is essential. The norm is finite and is zero only for a zero test.

The least cost for $g=-p$ on the ball $r\le R$ is
\[
                          \operatorname{Cap}(R)=R/\Lambda(R).           \tag{4}
\]
For each $0<y<2R$, minimize first on $x>2R-y$. Cauchy–Schwarz gives the lower bound $1/(2\Lambda(R))$ per line. It is achieved by $W=-\Lambda(r)/\Lambda(R)$ there, with value $-1$ on the inside. Set $W=0$ for $y>2R$. The transverse jump costs nothing in (1). This is a positive capacity despite the zero capacity for the unweighted degenerate angular matrix of N-PC34-direct.

## Exact cost when the full physical pure match exists

Let $S(t)=\sin(t\sqrt H)/\sqrt H$ for the Dirichlet Laplacian $H$ of the actual $G_A$, $\Gamma$ the complete trace at the internal $\partial B$. For $h\in C_c^\infty((0,T)\times\partial B)$ use the exact wave controls
$V[h]=\int_0^T S(t)\Gamma^* h(t)\,dt$, extended by zero through $A$. Put
\[
 \mathcal K(T)=\sup_{V[h]\ne0}\frac{|\langle V[h],p\rangle|^2}
                                   {\mathcal E^*(V[h])}.
\]
By Hilbert duality this is the least $\mathcal E(g)$ with $\Gamma S(t)(p+g)=0$ for $|t|<T$, as follows by testing the wave in time, oddness and the local bound (2). It is finite, since the controls are supported within $r<T+C$ and (4) applies. A true pure match gives
\[
 \lim_{T\to\infty}\mathcal K(T)
           =\mathcal E(U_A^0-p)<\infty.                                \tag{5}
\]
In fact this is the least cost for all times. The asserted field annihilates the controls because its total on $G_A$ is a genuine common eigenfunction, and wave duality on each finite cone is justified by local truncation. The scattered field after division by $p$ is $e^{iky}$ times a smooth symbol $a(\omega)/r+O(r^{-2})$ at infinity. It is axial, and its smooth angular dependence can be written smoothly in $\omega\cdot d=(x-y)/(x+y)$ up to both poles. Thus $W_x=O(r^{-2})$ there. Near compact sets the zero extension of $U_A$ is Lipschitz and piecewise smooth with the ordinary axial parity on the fluid side. In particular $W_\rho=O(\rho)$ where needed near the axis, so the factor $y/(2\rho)$ in $\partial_x$ does not create a singularity. Formula (1) is finite. Inside $A$ the subtracted field has $W=-1$ and contributes nothing to (1).

We prove uniqueness of the exterior part of an all-time finite-cost correction. Suppose $v$ of finite energy satisfies $\Gamma S(t)v=0$ for all $t$. By (2), the wave has polynomially bounded local energy by finite propagation. Its Laplace transform at $\Re a>0$ is the local action $R_A(a)v$ of $(H+a^2)^{-1}$ by truncation, or by exponential decay of the kernel on remote sources. Restricting $S(t)v$ to $\Omega$ gives the Dirichlet wave there with initial velocity $v|_\Omega$, by both zero traces. Thus for a compact smooth shell test $h$,
\[
 \langle h,R_A(a)v\rangle=\langle h,(H_\Omega+a^2)^{-1}v|_\Omega\rangle.
\]
As $a=b-i\kappa$, $b\downarrow0$, at any positive shell eigenfrequency $\kappa$, the left side is $O(b^{-1/2}+1)$. To verify this, use the usual compact-source expansion at a real outgoing frequency as in N231. With a smooth radial cutoff the remote integral is a constant times
\[
  \int e^{-(a-ik)x/2-(a+ik)y/2}\,C(a,x,y,\vartheta)
           (\bar p v)(x,y,\vartheta)\,dx\,dy\,d\vartheta .
\]
The function $C$ is bounded, and $\int_0^\infty |C_x|dx$ is uniformly bounded for fixed $y,\vartheta$. Indeed it has bounded derivatives in $1/r$ and angle off the fixed inner ball by the compact kernel formula. Along each $x$-line the polar angle is monotone through at most $\pi$ and $1/r$ is monotone; the cutoff contributes bounded variation. Integrate by parts in $x$ against the exponential, with $|a-ik|\ge\kappa+k$. The boundary term at $x=0$ and the $C_x$ term cost $O(b^{-1/2})$ by (2), Cauchy–Schwarz in $y,\vartheta$ and the exponential. The derivative on $\bar p v$ obeys the same bound since $\int_0^\infty A_0((x+y)/2)^{-1}dx\le2\Lambda(0)$. The interior integral stays bounded by the local resolvent bound. Multiplication by $a^2+\kappa^2$ extracts zero projection at every shell frequency, including the full multiplicities. Completeness gives $v=0$ on the shell.

Now $S(t)v$ vanishes identically there. Its zero extension through $A$ is an entire free wave vanishing on a ball for all time. For example, the radial equation of NWC33-05 at each spherical harmonic about a point of that ball has zero data at a small positive radius for every time, hence is zero at all radii by the finite-cone d'Alembert argument. A temporal smoothing justifies the radial argument for energy data. Passing to initial velocity proves $v=0$ in $G_A$. A weak limit of bounded minimizers over increasing horizons annihilates every control, so the just-proved uniqueness and the zero internal energy of the stated extension prove (5).
