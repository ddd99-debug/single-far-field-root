# N-SC. Axis contacts on forced continuation sheets

Research note, not independently verified. This is a conditional tool for the two-root continuation problem. It uses N-LV for one specific pure-plane obstruction. The axis chart construction is local and does not presume analytic continuation of a real material boundary.

Use independent coordinates $s=\rho+iz,\ t=\rho-iz$ as in N09. Let $U=(u,u^\#)$ be the pair analytically continued from the actual incident-one total and its conjugate, and $Y=\sqrt{\rho}\,U$. Off the axis,
\[
 Y_{st}=-\tfrac14(k^2+(s+t)^{-2})Y.
\]
Each entry of the unweighted pair satisfies $L=\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2+k^2$. Denote an axis point by $(s_0,-s_0)$ with $s_0=iz_0$.

## An axis chart from two characteristic traces

Suppose one determination is given near $(s_1,t_1)=(s_0+\lambda,-s_0+\lambda)$, $\lambda\ne0$. Require the two traces $Y(s,t_1)$ and $Y(s_1,t)$ to continue through open neighborhoods of the straight segments from $s_1$ to $s_0$ and from $t_1$ to $-s_0$. These are one-variable hypotheses including the endpoints. No mixed continuation across the axis is assumed.

There is then a determination in a punctured axis polydisk of the form
\[
 U(\rho,z)=H(\rho,z)+G(\rho,z)\log(\rho/r_0),                    \tag{1}
\]
where $r_0$ is a sufficiently small positive multiple of $\lambda$. Both $H,G$ are analytic through the axis and even in $\rho$, and
\[
 LG=0,\qquad LH=-2G_\rho/\rho.
\]
This conclusion is for the determination reached along the simultaneous radial approach, including its subsequent logarithmic turns.

Indeed put $f(s)=Y(s,t_1), g(t)=Y(s_1,t)$ and use the Riemann kernel $R$ of R2437 §1. The continuation from the corner is
\[
 R(s,t;s_1,t_1)Y(s_1,t_1)
 +\int_{s_1}^s R(s,t;\sigma,t_1)f'(\sigma)d\sigma
 +\int_{t_1}^t R(s,t;s_1,\tau)g'(\tau)d\tau .
\]
The formula follows by differentiation and matching the two traces. The kernel is regular at the moving upper endpoints on its initial branch. Along the radial approach with both shifted coordinates equal to a positive multiple of $\lambda$, all sums in the kernel denominators and in $1+\zeta$ are nonzero, and the cross ratio stays on the nonnegative real axis. At $\rho=r_0$ let $|z-z_0|<6|r_0|$. Take $|r_0|$ small enough that the straight integration segments stay in the trace neighborhoods. They are now small perturbations of the original segments. All sums after division by $\lambda$ have positive real part. For example $\sigma+t$ interpolates $s_1+t$ and $s+t=2r_0$, and $\sigma+t_1$ interpolates $s_1+t_1$ and $s+t_1$. The same holds in the other integral. The kernel can be followed holomorphically. More explicitly, for fixed segment fraction less than one, the cross ratio avoids both $-1$ and $0$ in this $z$ disk since $s,t$ are separated from $s_1,t_1$. The disk is simply connected. Near the upper endpoint use the regular small-cross-ratio germ, uniformly on a slightly smaller closed disk. These conditions persist in a neighborhood in $\rho$. Thus the unweighted Cauchy data $F=U(r_0,z)$ and $J_1=U_\rho(r_0,z)$ are analytic for $|z-z_0|<5|r_0|$.

For clarity the regular-singular inversion can be performed directly. Set $D=\partial_z^2+k^2$ and
\[
 \mathcal J(r)=\sum_{j\ge0}\frac{(-r^2D/4)^j}{(j!)^2},\qquad
 \mathcal W(r)=\mathcal J(r)\log(r/r_0)
  -\sum_{j\ge1}\left(\sum_{m=1}^j m^{-1}\right)\frac{(-r^2D/4)^j}{(j!)^2}.
\]
The two formal series satisfy the radial equation and $r(\mathcal J\mathcal W'-\mathcal J'\mathcal W)=1$ by the equation and the leading terms. On analytic data each series costs any loss of disk radius strictly greater than $|r|$, likewise after one radial derivative. In fact with a spare radius $d>|r|$, Cauchy's estimate bounds $D^j$ by a fixed multiple of $(2j)!d^{-2j}$ times the larger-disk norm. In the binomial expansion the ratio for the term with $k^{2l}$ is bounded by $(|k|d)^{2l}/(2l)!$, using $\binom jl\le\binom{2j}{2l}$. The remaining series is controlled by $(|r|/d)^{2j}$ times polynomial and harmonic factors. Absolute convergence with successively assigned radius losses also justifies the products below.

Put
\[
 A=r_0(\mathcal W'(r_0)F-\mathcal W(r_0)J_1),\qquad
 B=r_0(\mathcal J(r_0)J_1-\mathcal J'(r_0)F).
\]
Then $\mathcal J(r)A+\mathcal W(r)B$ agrees with the given Cauchy data by the Wronskian and commutation of these series. The radius budget permits the products for $|r|<3|r_0|/2$ on a smaller $z$ disk. Noncharacteristic analytic uniqueness at $r_0$ proves (1).

## Consequence for any actual common zero branch approaching an axis point

Within a chart (1), a positive-dimensional common zero germ sufficiently close to an axis point is contained in
\[
                         H=G=0                                  \tag{2}
\]
if it is on the local branches through that point. Here and below, isolated intersections on other logarithmic determinations are not being classified.

If $G$ vanishes identically this is immediate. If $\det(H,G)$ vanishes identically with $G$ nonzero, the unweighted pair has the form $\phi G$ off the zeros of one component of $G$, with $\phi$ a nonconstant common scalar containing the logarithm. The two original fields are linearly independent by their distinct plane factors on the physical end. This is the common-factor case ruled out by the N-LV argument using the actual pure plane. That argument is needed here, since the determinant can vanish identically for other axial equations or incidences.

Otherwise the analytic determinant has only finitely many local curve branches through the point, by plane curve preparation and normalization. On each branch other than the axis write $\rho=w^m h(w)$, $m>0$ and $h(0)\ne0$. If some $G_i$ is not identically zero on it, the meromorphic function $-H_i/G_i$ would agree with a logarithm of $\rho/r_0$ on an open germ. Differentiation is impossible since a derivative of a meromorphic function has residue zero while $d\rho/\rho$ has residue $m$. Hence both $G_i$ vanish along the branch, and both $H_i$ also vanish there. This argument works for every logarithmic determination.

Any branch in (2) through the point is smooth and its projection to $s$ is regular. To see this, choose a nonzero regular solution component from $G$, or from $H$ when $G$ is identically zero. Its order $n$ at the point is finite, necessarily positive. Its initial homogeneous form is the even regular zonal harmonic
\[
 c R^n P_n((z-z_0)/R),\qquad R^2=(z-z_0)^2+\rho^2,\quad c\ne0.
\]
Indeed the lowest homogeneous equation is the axial Laplace equation, with the even coefficients determined recursively by the nonzero coefficient of $(z-z_0)^n$. The Legendre polynomial has $n$ simple real roots in $(-1,1)$ by orthogonality, giving $n$ distinct lines $z-z_0=m_j\rho$ with finite real slopes $m_j$. Substitution of $z-z_0=\rho v$ and division by $\rho^n$ gives the branches by implicit inversion. Consequently
\[
 t=b(s),\quad b'(s_0)=\frac{1-i m_j}{1+i m_j},\quad
 |b'(s_0)|=1,\quad b'(s_0)\ne-1 .
\]
Thus the coordinate root extends through an axis contact even when the field itself retains a logarithm. In particular on this normalization
\[
 \operatorname{Res}_{s_0}\frac{db}{s+b}
   =\frac{1-i m_j}{2}.
\]
A subsequent branched pullback multiplies the residue by the ramification index. If all contacts in a region are of this kind, the imaginary part of the contour integral of $(db-ds)/(s+b)$ around a compact bordered subregion is zero by residues, provided there are no other singularities.

## Why the chart and the passage are still insufficient

The rank-one exclusion N-LV uses the pure radiation end. By contrast case (2) is locally feasible even for a pair of independent solutions. Let $z=F(\rho^2)$ be any analytic real axis wall germ. In Cartesian coordinates solve the regular Helmholtz equation by analytic Cauchy data for two components of $G$ with zero wall value and arbitrary independent rotationally invariant analytic normal slopes. Analytic uniqueness gives rotation invariance, so $G_\rho/\rho$ is analytic across the axis. Solve for $H$ with analytic forcing $-2G_\rho/\rho$, zero wall value and arbitrary analytic invariant normal data. Then (1) solves the weighted physical equation on the punctured neighborhood and vanishes on the wall in every logarithmic determination. This local construction says nothing about the required incident and radiation conditions.

The characteristic chart hypothesis holds for the regular physical axis in the true exterior and for a continuation determination admitting the two specified characteristic traces. For example a fixed regular joining tube during a first approach, carrying the traces up to the two endpoint disks, suffices. It has not been proved for a general continuation that has repeatedly swept the opposite domain. An infinite $a$ clock and finite opposite clocks can visit all small neighborhoods without yielding a *single* projected axis contact on a controlled determination. The chart radii can shrink. Even if each realized contact is removable as a root, neither a positive sampling frequency nor a fixed inverse radius follows from the modulus-one derivative there. The local residue statement is not a Jensen count excluding asymptotic values.
