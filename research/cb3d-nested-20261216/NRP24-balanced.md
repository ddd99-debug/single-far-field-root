# NRP24-1. The singular oblique family with conserved distributional flux

Use the actual three-dimensional meridian, $\rho>0$, $p=e^{ikz}$, $w=U/p$ and $K=k\rho^2$. For a column of complex derivatives put
\[
     C=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad C^2=I,\quad
              C^t=-C,\quad C^*=C,\qquad h=\lambda-K.
\]
The letter $C$ here is a matrix. The N78 primitive will be denoted $C_U$, $M=-i C_U$. The family of N176a is
\[
                 Y_\lambda=M+h w,\qquad
                    \nabla Y_\lambda=(hI+\rho C)\nabla w.              \tag{1}
\]
All transverse derivatives are physical meridian derivatives ordered $\rho,z$. At real $\lambda$ the usual divergence coefficient $(\rho I+hC)^{-1}$ has poles at $\lambda=k\rho^2\pm\rho$. Both involve positive radii for some parameters. The conservative version on the entire meridian is
\[
           \nabla Y=(\rho I+hC)F,\qquad \operatorname{div}F=0.          \tag{2}
\]
Here gradients suffice, and periods of the potential are allowed. On a genuine bank with normal $\nu$ use $\tau=(\nu_z,-\nu_\rho)$.

## 1. There are no internal singular modes in the balanced system

For **every** complex $\lambda$, including all real singular values, the local distributional solutions of (2) have smooth real analytic $F$ and $\nabla Y$, and are precisely
\[
              F=C\nabla w,\qquad
       \partial_\rho(\rho w_\rho)+\partial_z(\rho w_z)
                           +2ik\rho w_z=0 .                            \tag{3}
\]
The assertion is local at positive radius and retains the specified physical regularity on the axis for applications.

In fact $\operatorname{curl}(CF)=i\operatorname{div} F=0$, with curl $\partial_\rho(\cdot)_z-\partial_z(\cdot)_\rho$. Thus $CF=\nabla w$ distributionally on small disks. For clarity this local Poincaré step can be seen by taking a distributional particular solution of $\Delta w_0=\operatorname{div}(CF)$ on an inner disk, using convolution of a cutoff source with the planar fundamental solution. The remaining curl-free, divergence-free difference is harmonic by differentiating its two equations, hence smooth, and has an ordinary scalar potential on the disk. Now curl of (2) is exactly
\[
                     i\operatorname{div}(\rho\nabla w)-2k\rho w_z=0 .
\]
Equivalently $p w$ is an axial distributional Helmholtz solution on a positive-radius neighborhood in three-space by lifting the two coordinates under rotation. Interior elliptic regularity and the analytic Helmholtz equation give analyticity. One may also use a compactly supported cutoff of this distribution equal to one in a smaller ball, and convolve its Helmholtz image with the outgoing fundamental solution. The source then stays away from the smaller ball and the resulting potential is analytic there. The converse follows by direct substitution and ordinary local integration. In particular a distribution concentrated on a singular cylinder, or an additional distributional flux at its intersections with ordinary interior charts, cannot be added as a new homogeneous degree of freedom in (2). A homogeneous limit of regular equations must obey this conclusion if both the gradients and fluxes converge in distributions and the coefficients converge locally smoothly.

For the bilinear transpose the equations are $\nabla Z=(\rho I-h C)G$, $\operatorname{div}G=0$. They give $G=C\nabla v$ and $\operatorname{div}(\rho\nabla v)-2ik\rho v_z=0$, equivalently $\bar p v$ is a genuine Helmholtz solution. Again no interior singular mode appears. The adjoint for a sesquilinear pairing uses the conjugate parameter and $C^*=C$.

## 2. Walls, cycles and the entire axis

On any smooth ordinary bank,
\[
       F_\nu=i w_\tau,\quad F_\tau=-i w_\nu,\quad
       Y_\nu=h w_\nu+i\rho w_\tau,\quad
       Y_\tau=h w_\tau-i\rho w_\nu .                                 \tag{4}
\]
Consequently $F_\nu=0$ gives constant $w$ along the bank and $Y_\nu=i h Y_\tau/\rho$. The familiar oblique equation alone, after replacing $F$ by a formula singular at a whole vertical portion of the wall, need not by algebra alone impose the converse at that portion. The statement here requires the true zero flux. For a physical zero wall $w=0$ and $Y_\tau=-i\rho\bar p q$.

Locally constructed $w$ has increments by constants on continuing around loops. The difference $Y_\lambda-\lambda w$ has differential $\rho C\nabla w-K\nabla w$, independent of $\lambda$. Thus if the increment of $w$ on a loop is $d$, the increment of $Y_\lambda$ is $\lambda d$ plus a fixed constant. In the actual nested shell and the single exteriors, $F_\nu=0$ on the complete banks gives zero periods of $w$. In the half-plane meridian, a bank meeting the axis is an arc ending there and a bank avoiding it is a closed curve. This follows by taking the rotational quotient of the connected smooth boundary, which is a connected compact one-manifold with boundary at the fixed points. The material side is bounded with no additional boundary. In the strict shell the only possible hole of the positive meridian is the inner closed curve when $A$ avoids the axis. The exterior has a hole just when its own boundary avoids the axis. Each such loop can be taken on a true bank, where (4) gives the zero period. These statements use the full connected surfaces and their actual material side. Away from the axis $w$ is then a global function up to one additive constant. At free axis intervals the formulation for physical modes requires $p w$ smooth under axial rotation, so $w_\rho=O(\rho)$. In particular $\partial_z M=i\rho w_\rho$ and $\partial_\rho M=-i\rho w_z+2k\rho w$ give finite constant axis values of $M$ on the separate free intervals. No singular solution supported on an axis is admitted by this regularity convention.

Even with single-valued $w$, $M$ and $Y_\lambda$ can have a nonzero common period on a torus. At a zero wall the increment of $Y_\lambda$ in orientation $-\tau$ is
\[
       i\int_{\Gamma^{\rm mer}}\rho\bar p q\,d\ell
                    =\frac{i}{2\pi}\int_\Gamma\bar p q\,dS .           \tag{5}
\]
For an axis-meeting wall the same number is the change between the corresponding endpoint values. The sign is the one in N78, $Y_\lambda=M=-i C_U$ on the wall. Taking a cut in a toroidal meridian identifies precisely the two traces differing by this increment. Requiring both traces equal without a physical reason would discard the prescribed exterior itself.

## 3. Exact spaces in the hypothetical match

Assume now a genuine pure match. Let $E$ be the complex axial Dirichlet shell eigenspace and $m=\dim_{\mathbb C}E$. Consider the space of solutions of (2) on the true shell with physical smoothness up to the full banks and axis, $F_\nu=0$ on both banks, **allowing** the periods of $Y$. Count fluxes, or potentials modulo constants retaining their periods. For every parameter the dimension is exactly $m$, with common identification by $F=C\nabla(U/p)$, $U\in E$.

To see this, subtract the outer-bank constant from $w$. By (3),(4), $U=pw$ now has zero outer trace and inner trace $d p$ with some complex $d$. Pair with the true shell eigenfunction $U_A|_\Omega$ by Green's identity. With the sign appropriate to the inner bank it gives
\[
                           d\int_{\Gamma_A}p\bar q_A\,dS=0 .
\]
The integral is nonzero. Indeed in the fixed normalization of N78 the far field at the incident direction is $F_A(d_{\rm inc})=-\int_{\Gamma_A}\bar p q_A\,dS$. Its imaginary part is a nonzero multiple of the squared far-field norm by the pure optical identity; zero far field would give $U_A=p$ by outgoing uniqueness, impossible on the hard wall. It follows that the bank constants agree, hence $U\in E$. Conversely every element of $E$ gives a solution with the permitted period. A zero flux would give constant $w$ and the zero bank trace then makes it zero. Thus the dimension is as asserted. This is the one-direction counterpart of the larger constant-input space in N73, with the two bank constants fixed by the actual matched mode.

The linear functional (5) on $E$ at the inner wall has rank one by the same optical identity. It agrees with the corresponding functional at the outer wall by testing the shell solution against $p$. In particular, for toroidal $A$, the subspace with single-valued $Y$ has dimension $m-1$ and misses the true mode. For axis-meeting $A$ the equal-endpoint restriction has the same effect. Fixing the actual increment instead gives an affine slice of direction dimension $m-1$. Neither the kernel dimension nor the affine slice depends on $\lambda$.

In a single connected physical exterior use $F_\nu=0$ and choose the constant of $w$ so its wall trace is zero. If $p w$ is constrained to be a constant multiple of $p$ plus a Sommerfeld field, this space of fluxes has dimension one by direct scattering uniqueness and existence. Taking coefficient exactly one fixes the element. For large $r$ on the branch from the lower axis, with $s=w-1$, $c=C_U-iK$ as in N78, one has the exact expansion
\[
       Y_\lambda-\lambda=-i c+(\lambda-K)s .
\]
Thus at every interior angular direction $\mu=z/r$ the leading $r^{-1}(Y_\lambda-\lambda)$ is
\[
       -k(1-\mu^2)
          \sum_{\sigma=\pm}e^{ikr(\sigma-\mu)}a_\sigma(\mu)+O(r^{-1})
\]
for the two possible radiation branches of N78. The absence of the smooth incoming contribution is independent of $\lambda$; a nonzero extra smooth angular density is detected on an open set. The pure coefficient still requires the wall normalization and the fixed incident term. The discrete spectrum of the shell with conormal zero has not supplied a new adjustable exterior illumination.

## 4. What the resolvent tests can detect

For solutions of the bilinear transpose, the conormal datum is $G_\nu=i v_\tau$, independent of the pencil parameter for a fixed physical transpose field. On a simply connected piece with ordinary boundary these tests against the trace $Y=M$ reduce by integration by parts to the pressure tests against $\bar p v$. On a closed bank where $v$ is single valued one must keep the endpoint correction $i[Y]v$ if the primitive was cut; on a genuine slit the two corresponding faces are part of the same Green identity. Formula (4) fixes each of these corrections. For the whole system there is an even more direct parameter transport:
\[
           (F,Y_\lambda)\longmapsto
                     (F,Y_\lambda+(\lambda'-\lambda)w).
\]
It keeps the physical wall traces, all periods and the ordinary outgoing branch condition after updating the displayed affine end term. In particular a homogeneous singular test obtained solely by allowing distributional flux at a real pencil pole cannot create a new spectral condition. A pole giving a genuine extra source would have to be included on the right-hand side of a new equation.

The pressure rank in §3 uses the optical identity of a single incident plane. For a mixed field, the forward projection need not by itself furnish that rank test. The distributional equivalence in §1 nevertheless holds for the mixed system as well. These results neither exclude a second physical wall nor supply one. They rule out the specific attempted gain of separate homogeneous modes at the real transport singularities.
