# NJR31-3. The torus period and a projected axial momentum bound

This continues NJR31-2. Use $D=-i\partial_z$, $A_1=\partial_\rho$, $C_1=\partial_\rho+1/\rho$, and $B_1=D-k$. The pair below in the order $(Y,b)$ has $b=-iv$ in the notation of N223. The azimuthal order-one entry stands for a smooth physical field multiplied by $e^{i\varphi}$; it is odd and vanishes on every free axis interval, while the scalar entry is even. We never allow a singularity at an axis point in the fluid.

## All outgoing derivative pairs and the torus period

Consider outgoing fields $Y,b$ of the corresponding orders on the inner exterior satisfying
\[
            A_1 b=B_1 Y,\qquad C_1Y=(D+k)b .
\]
The linear map $s\mapsto (A_1s,B_1s)$ on axial outgoing fields is injective. Its range on these pairs is exactly the zero-period subspace for the closed differential
\[
               \alpha=p^{-1}(Y\,d\rho+i b\,dz).
\]
For an inner body meeting the axis this costs no condition. For a toroidal inner body the period around the meridian is an independent complex scalar. This is the extra defect of the radial logarithm in NJR31-2, not a hidden incoming spherical wave.

Indeed if $d\chi=\alpha$ locally, $s_0=p\chi$ has the prescribed first derivatives and
\[
     (\Delta_3+k^2)s_0=C_1Y-(D+k)b=0.
\]
Consequently $W_1=\rho p^{-1}Y$ and
$W_{\log\rho}=\rho\log\rho\,p^{-1}Y-\chi$ are precisely the primitives of NJR31-2 for $b$ at $\zeta=k$. The regular condition is automatic, while the logarithmic test on a torus vanishes exactly with the period of $\alpha$. When the period is zero, NJR31-2 gives $s$ outgoing with $B_1 s=b$. Then
$B_1(Y-A_1s)=0$ and both order-one fields are outgoing, so the difference vanishes by its angular amplitude and Rellich. The scalar uniqueness also follows from NJR31-2.

For independence choose a small closed meridional rectangle in the toroidal material. Let $\eta$ be a smooth bump of unit integral supported in its open height range. Let $\sigma(\rho)$ be a smooth radial cutoff equal to one on the axis side of the rectangle and zero beyond it, with derivative supported strictly in its radial interval. Then $\alpha_0=\sigma(\rho)\eta(z)\,dz$ is compactly supported in space, smooth at the axis, and closed on the exterior. It has period $\pm1$ by Stokes and the support of its exterior derivative inside the rectangle. Locally $s_0=p\int\alpha_0$ has Helmholtz source $p(\operatorname{div}_3\alpha_0+2ik(\alpha_0)_z)$, identifying the one-form with its vector field, with the last subscript here the vertical component. This expression is smooth compactly supported on the full space. Subtract from $s_0$ the global outgoing solution with that source. The resulting local fields differ by constant multiples of $p$ on overlaps, so their two derivative entries are globally defined, homogeneous in the exterior and outgoing. Their period remains $\pm1$. In contrast, on the actual inner wall
$(Y,b)=(\nu_\rho q_A,-i\nu_z q_A)$ has $\alpha$ identically zero on tangents. Thus the nonzero period example cannot be a physical candidate.

## A constraint on the whole axial shell eigenspace using outgoing tests

Let $\Omega=B\setminus\bar A$, $E$ its complete axial Dirichlet eigenspace and $P_E$ the orthogonal projection in $L^2(\Omega)$ with three-dimensional volume, conjugate-linear first slot. Put
\[
 X=\overline{\mathscr X_A|_\Omega},\qquad
 V=\overline{(B_1\mathscr X_A)|_\Omega}
\]
with the same norm, with projections $P_X,P_V$. By NJR31-2 the codimension of $V$ in $X$ is one on a disk-type inner body and two for a torus. Indeed the defining functionals are continuous on $X$ by transferring to a fixed strictly exterior parallel of $A$ in the shell, and applying interior estimates there. Approximation in the common kernel follows by subtracting a fixed smooth outgoing linear right inverse of this finite list.

For an actual match write $u=U_A|_\Omega$, $s=U_A-p$, $M=\|u\|^2$, and
\[
              t=\|Du\|^2/(k^2M),\qquad b=B_1s=B_1 u .
\]
Here $M>0$ by unique continuation, and $0<t<1$ by the Dirichlet energy and the nonvanishing of both longitudinal and transverse derivative energies. Vanishing of either would make the zero extension constant in that direction and compactly supported. Then
\[
 P_E b=-ku,\quad b\in V,\quad \|b\|^2=k^2(1+t)M .                   \tag{1}
\]
Indeed $P_EDu=0$ by testing the commutator of $\Delta$ with multiplication by $z$ on $u$, since $zu$ satisfies both zero traces. The actual pure incident is essential in $b\in V$.

Define $G=P_E P_V|_E$, a nonnegative finite-dimensional operator, and $G^\dagger$ its pseudoinverse. One obtains
\[
 u\in \operatorname{ran}G,\qquad
 \langle u,G^\dagger u\rangle\le(1+t)M,\qquad
 \|(I-P_V)u\|^2\le \frac{t}{1+t}M < M/2.                            \tag{2}
\]
For the first bound take the least-norm preimage under $P_E|_V$ in (1). Its adjoint on $E$ is $P_V|_E$, so a least-norm preimage is $-kP_V G^\dagger u$. The last bound follows also by testing $\langle u,b\rangle=-kM$. In particular
\[
 \|(I-P_X)p\|^2+\|(P_X-P_V)u\|^2=\|(I-P_V)u\|^2.
\]
The first term on the left is strictly positive. In fact if outgoing restrictions converge to $p$, their Cauchy data converge on a strictly interior parallel of $A$ by interior estimates, so the limiting solution outside that parallel is outgoing by continuous dependence on the Dirichlet data. It agrees with $p$ on a collar, which is impossible.

Equality in the non-strict last estimate of (2) requires
$P_Vu=-b/[k(1+t)]$. It is equivalent to the following additional constraint:
\[
           \langle b,(D+kt)r\rangle=0\quad(r\in\mathscr X_A).         \tag{3}
\]
Indeed integration by parts with both zero traces gives $\langle u,B_1 r\rangle=\langle b,r\rangle$. The assertion follows by substituting the proposed projection and reversing the calculation. Thus equality requires that $b$ lie in the one- or two-dimensional Riesz span of the functionals of NJR31-2 at the **interior** angular label $\zeta=-kt$. It simultaneously annihilates the forward deficiency space since $b\in V$.

The purely outgoing tests differ from the mixed experiment. For a smooth additional Herglotz density $h$, $B_1 U_A$ has a nonzero incoming term for every nonzero $h$, since the multiplier $kc-k$ vanishes only at the prescribed pole in the incident label. It then cannot lie even in $X$. Convergence of outgoing restrictions to that field would give an outgoing continuation by the same parallel argument. Thus R998 need not satisfy (1). No estimate here forces the actual projection in (2) to be too small for a matching mode. The missing step is a geometry-independent exclusion in the complete shell space, including strict inequality cases.