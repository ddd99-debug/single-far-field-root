# N176 revised (N176a). The real generating function attached to the two physical solutions

Work with the actual meridian and the notation of N78,
$w=U/p$, $K=k\rho^2$,
$dC=\rho(w_z+2ik w)d\rho-\rho w_\rho dz$.
Write $M=-iC$, $B_0=M-Kw$, and use real scalar products on complex values. Keep the lower-axis normalization and any slit as in N78. The real current primitive $S$ of N17 has
\[
 dS=\rho(\Im(\bar U U_z)d\rho-\Im(\bar U U_\rho)dz)
    =w\cdot dM-\tfrac12|w|^2 dK .
\]
For each constant complex number $\alpha$, the primitive for $U-\alpha p$ and its value at the moving zero are
\[
 S_\alpha=S-\alpha\cdot M+\tfrac12 K|\alpha|^2,
 \qquad V(x)=S_{w(x)}(x).
\]
These algebraic operations use no new incidence. All identities hold on the smooth branches, with jumps in $M$ equal to $-i$ times those in $C$. The primitive $S$ is single valued by the extension of the conserved current by zero across a hard wall. At any physical zero wall $V=S$ is constant and $B_0=M$ there, with
$\partial_\tau M=-i\rho\bar p q$ in the N78 orientation. Off the poles all formulas are two dimensional with the radial weights displayed.

Let $X=Dw$ in real coordinates with derivative columns in order $\rho,z$. With $\operatorname{cof}X$ denoting the cofactor matrix, not its transpose, one has
\[
 DB_0=\rho\operatorname{cof}X-KX,\qquad dV=-B_0\cdot dw .
\]
Indeed the two derivatives of $M$ are $-i\rho w_z+2k\rho w,i\rho w_\rho$, and differentiation gives both formulas. Consequently $(w,B_0)$ is an exact Lagrangian immersion wherever $X\ne0$ on $\rho>0$. The pulled back canonical one-form is $-dV$ and, if $X$ has rank one, its null direction has nonzero image under $\operatorname{cof}X$. No assumption is needed at pressure phase turns. If $J=\det X\ne0$ take the local inverse function chart on the value plane. Then
\[
 D_w^2 V=K I-\frac{\rho}{J}\operatorname{cof}(XX^t),\qquad
 \det(KI-D_w^2V)=K/k .
\]
In particular every negative sheet has $D_w^2 V>K I$. At a regular root $w(x)=\alpha$ the ordinary spatial Hessian of $S_\alpha$ is $\rho J I$. To see this, use $dS_\alpha=(w-\alpha)\cdot(dM-\alpha dK)-|w-\alpha|^2dK/2$ and $X^t\operatorname{cof}X=J I$. This stationary sign refers to extrema on the physical meridian, while the first Hessian is on the target. Fold points and wall roots do not furnish inverse charts.

## The actual outer normalization

Set $s=w-1$, $c=C-iK$ and $\mu=z/r$, with two smooth spherical amplitudes $a_\pm$ as in N78. For the axial exterior use the branch reached by traversing a remote semicircle from bottom to top. Normalize $S=0$ on the lower axis. Then
\[
 \begin{split}
 T(\mu)&=-k\int_{-1}^{\mu} (|a_+(v)|^2-|a_-(v)|^2)\,dv,\qquad
 S_1=T(\mu)+O(1/r),\\
 V&=S_1-\Im(\bar s c)+\tfrac12 K|s|^2\\
 &=T(\mu)+\tfrac{k}{2}(1-\mu^2)
 \left(|a_+|^2+|a_-|^2+2\Re(e^{2ikr}a_+\bar a_-)\right)+O(1/r).
 \end{split}
\]
Indeed on those circles $\partial_\mu S_1=-r^2\Im(\overline{U-p}\partial_r(U-p))$, whose leading cross term has zero imaginary part. The N78 integration gives bounded $c$. Thus the existence and value of the limit
\[
 V\longrightarrow T-\tfrac12(1-\mu^2)T'
\]
for every interior angle are together equivalent to absence of the smooth incoming amplitude. Even when the amplitudes have disjoint supports the sign of the diagonal term distinguishes them. In the pure problem $T$ is strictly decreasing because the analytic outgoing coefficient is nonzero on a dense set by nontransparency. The limit depends on the branch of $S_1$ as specified. Fixed additive shifts of $C$ would shift $T$ and the limiting $V$ by the same constant.

## An obstruction in a minimum argument

For a complex constant $m$ and real constant $a$ with $L=K+a>0$ in the region, set
\[
 G=\min_\alpha(S_\alpha-\alpha\cdot m+a|\alpha|^2/2)
 = S-|M+m|^2/(2L),\quad \beta=(M+m)/L .
\]
At a critical point of $G$ with $w\ne\beta$, the fixed field $U-\beta p$ has zero phase gradient there. Its real derivative has rank at most one, hence $\Delta S_\beta=0$ at that point by the curl of its current and $\nabla S_\beta=0$. Differentiating the minimum, with $\beta$ varied only after evaluating the fixed derivatives, gives
\[
 D^2G=D^2 S_\beta-\frac1L (DM-\beta\,dK)^t(DM-\beta\,dK).
\]
Here the last matrix product uses spatial derivative columns. If it vanishes then $w_\rho=0$ and $w_z=-2ik(w-\beta)$, incompatible with zero phase gradient for the physical difference. Thus such a critical point cannot be a minimum.

If instead $w=\beta$, then
\[
 D^2G=\rho J I-\frac{\rho^2}{L}
                (\operatorname{cof}X)^t\operatorname{cof}X .
\]
For $X\ne0$ a minimum therefore requires $J>0$ and
$L\ge\rho\,\sigma_{\max}(X)/\sigma_{\min}(X)$. This is possible at an ordinary thickness. It really occurs even in the pure exterior. In fact wherever a given true field has $J>0$, choose $a$ sufficiently large and then $m=Lw-M$ at the point. The Hessian becomes positive definite, giving a strict local minimum. At any immersed wall point $X$ has rank one and the test with $w=\beta$ cannot yield a minimum there.

For completeness, positive $J$ occurs on a pure axial remote cone. Write $s=e^{ik(r-z)}(a_+(\mu)/r+O(r^{-2}))$ with radially differentiated symbol estimates. Direct differentiation, using $\det D_{(\rho,z)}(r,\mu)=\sqrt{1-\mu^2}/r$, gives
\[
 J=\frac{k\sqrt{1-\mu^2}}{r^3}
  \left(|a_+|^2-\tfrac12(1-\mu)(|a_+|^2)'\right)+O(r^{-4}).
\]
At the forward angle the coefficient inside parentheses is $|a_+(1)|^2>0$ by the optical identity with the specified nonzero incoming atom. Any sufficiently close fixed interior angle works. Thus even the outgoing law cannot justify an unrestricted minimum principle of the foregoing kind.

Finally, the conformal and anticonformal derivative parts of $B_0$ have respective factors $\rho-k\rho^2,-\rho-k\rho^2$ relative to those of $w$. At radii $\rho+1/k,\rho$ these factors coincide. The corresponding two tangent planes in the product of value planes are identical with opposite orientations, so a single constant real two-form cannot be strictly positive on all the model tangent planes throughout any such range. The models use arbitrary admissible first jets, not an assertion that the particular physical field realizes all of them. This explains the cost of a pointwise argument. No global comparison between either of the two wall values of $V$ and the radiative limit has been deduced.
