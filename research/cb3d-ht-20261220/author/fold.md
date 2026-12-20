# Nonzero twist rules out the whole equatorial interpolation with fixed real pressure

In the three-dimensional unit-plane problem, **no outgoing data whatsoever** can give a real double wall with the two equatorial rows (30) of [the continuation test](cost.md), for any $0<\epsilon<1$. This includes arbitrary analytic slope functions and arbitrary changes of the unconstrained remainders, without a bound on the source norm. The second norm bound in that note and the low-profile exclusion of [the earlier countertest](stress-cost.md) are thus superseded for those rows. The less constrained first norm result of that note does not assume (30).

The proof uses the first twisted-edge transport equation of [R147](../baseline/R147.md). We derive the needed part, including the pointwise conclusion for the weaker quadrature. New here is the actual twist of the paid pressure interpolation, the obstruction at one merger, and the compulsory pressure behavior on both approaching branches. The same local test works with the actual matched solutions even if they do not have a common analytic continuation through either obstacle.

## 1. One side of a twisted edge

Suppose two smooth zero sheets meet at a right angle along an open regular curve and the two sides give common Helmholtz jets at the curve. In the application with a common outgoing field the jets are simply its own. In the physical comparison use the two true solutions on their own exterior sides, with the curve exposed. Equality by continuation in the common exterior wedge identifies every one-sided derivative at its edge and hence gives formal vanishing on both walls. Use arclength $s_0$, an oriented transverse orthonormal frame $e_1,e_2$ along the two tangent rays, and $\omega=e_1'\cdot e_2$. At the point of interest assume $\omega\ne0$, and shorten the arc so $\omega$ stays nonzero.

For every fixed nonzero real phase projection of the field there is a first nonidentically zero transverse homogeneous term $r^m A(s_0)\sin(mt)$ on the arc, with $m\ge2$ even. Indeed a real combination cannot vanish identically: the nondecaying incident sine or cosine after a phase shift and the decaying outgoing correction rule it out at infinity, and continuation applies on the own exterior. In the common source setting use continuation to the exterior of the source sphere. For a one-sided solution finite boundary order follows by the reflected frequency proof in [the edge note](edge.md), §1, and for an interior analytic solution it follows directly by analyticity. The first term is harmonic in the normal coordinates by the equation and vanishes on the two rays. Use the least degree with nonzero coefficient function on the arc, initially allowing zeros at points.

In transverse polar coordinates write the two wall angles as $j\pi/2+b_j r+c_jr^2+O(r^3)$, for $j=0,1$. Let $\gamma$ be the edge and $h=1-\gamma''\cdot(r\cos t\, e_1+r\sin t\, e_2)$. Multiplying the field by $\sqrt h$ removes the transverse first derivative in the equation. More explicitly the Laplacian before conjugation is the transverse Laplacian plus $\nabla_\perp\log h\cdot\nabla_\perp+h^{-1}T(h^{-1}T)$, $T=\partial_{s_0}-\omega\partial_t$, by the metric of these coordinates. At degree $m$ the zeroth and tangential terms after conjugation are
$(k^2+|\gamma''|^2/4+T^2)(A\sin mt)$.
The coefficient of degree $m+1$ in the conjugated field is the harmonic
$-mA[b_0\cos((m+1)t)+b_1\sin((m+1)t)]$
by the two boundary values. The degree $m+2$ angular coefficient $P$ has
$P(0)=mA[(m+1)b_0b_1-c_0]$ and
$P(\pi/2)=-(-1)^{m/2}mA[(m+1)b_0b_1+c_1]$.
Test its angular equation by $\sin((m+2)t)$. The boundary term from $(\partial_t^2+(m+2)^2)P$ is $-(m+2)mA(c_0+c_1)$. Only the cosine coefficient $-m(2\omega A'+\omega'A)$ of the remaining terms survives, with integral multiplier $(m+2)/(2(m+1))$. Hence
\[
             2\omega A'+[\omega'+2(m+1)(c_0+c_1)]A=0.              \tag{60}
\]
The real scalar equation forces $A$ nowhere zero. On either face and either side of this arc the normal derivative of the projection has a nonzero leading multiple of $r^{m-1}$, uniformly on a smaller closed arc. This follows by differentiating the smooth jet in the transverse angular direction and using the leading normal to the ray. Consequently **there can be no sequence of zeros of this fixed projected conormal on the wall off the curve converging to the point**. This applies also to the weaker real phase after killing the leading phase at one point.

## 2. Measuring the twist of the interpolation

Use a point on the equator at $\theta=\pi/2$, use the reference radius $R$, and set
\[
     y=R/|X|-1,\qquad x=\cos\theta,\qquad t=X_3/|X|.
\]
Here $\theta$ is azimuth. Let $F$ be the real projection in which the equatorial quadratic is normalized to $y^2-\epsilon^2 x^2$. For a more general test assume the jets
\[
\begin{split}
 F(y,x,0)&= y^2-\epsilon^2 x^2+
       a y^3+b y^2 x+c y x^2+d_3 x^3+O_4,\\
 F_t(y,x,0)&=-2\epsilon\beta x+ e y^2+ f y x+g x^2+O_3 .            \tag{61}
\end{split}
\]
The control letter $e$ here is a cubic coefficient, unrelated to the pressure residual. Require two genuine intersecting smooth zero sheets through the point with independent tangent planes; the slopes $\pm\epsilon$ of the equatorial graphs suffice. These are just conditions on jets in the physical version. In particular the gradient vanishes there. The transformed equation at $t=0$ is
\[
 F_{tt}=-[(1+y)^2 F_{yy}+(1-x^2)F_{xx}-xF_x+
                                      (kR)^2 F/(1+y)^2].
\]
It follows that the quadratic polynomial is $y^2-\epsilon^2 x^2-2\epsilon\beta xt-(1-\epsilon^2)t^2$. Since it vanishes on two tangent planes it has rank two, so $\beta^2=1-\epsilon^2$. More generally near the point the quadratic normal form remains nonzero and the angle remains right, since the harmonic quadratic at each point on the common curve vanishes on the two tangent planes. For (30), the constant in $F_t$ must vanish by the gradient, its linear $y$ term is zero, and the coefficient of $x$ defines this signed $\beta$. Its remaining dependence on the profile is unrestricted.

Use physical Cartesian coordinates $X=R(\xi,1+n,z)$ and set
$\eta=\epsilon\xi+\beta z,\ \tau=-\beta\xi+\epsilon z$.
To second order,
\[
 y=-n+n^2-(\xi^2+z^2)/2+O_3,\qquad x=\xi-n\xi+O_3,\qquad
 t=z-nz+O_3.
\]
The quadratic becomes $n^2-\eta^2$ and $\tau$ is tangent to the seam. The coefficient of $y$ in $F_{tt}(y,x,0)/2$ is $-(2+3a+c)$ by the preceding equation. Thus the cubic terms containing **exactly one** $n$ are
\[
       n\big[\xi^2+z^2+2\eta^2-c\xi^2-f\xi z+(2+3a+c)z^2\big].
\]
In particular the coefficient of $n\eta\tau$ is
\[
                   \Gamma=2\epsilon\beta(2+3a+2c)
                                     +(\beta^2-\epsilon^2) f.       \tag{62}
\]
A moving orthonormal normal frame with no normal-plane rotation has no contribution from its derivatives to the first derivative of the transverse Hessian at this point: its two frame derivatives are tangential, and the Hessian kills the tangent. In that frame the transverse Hessian starts at $\operatorname{diag}(2,-2)$ in dimensionless units. Differentiating the eigendirections of the symmetric two-by-two matrix gives angular speed of magnitude $|\Gamma|/4$ from the off-diagonal derivative. The zero rays bisect the eigendirections since the trace stays zero; their frame has the same speed. Hence
\[
                             |\omega|=|\Gamma|/(4R).               \tag{63}
\]
All calculations were of real physical jets; no holomorphic wall has been assumed.

For (30) both $a,c$ and $f$ are zero. Thus $|\omega|=\epsilon\sqrt{1-\epsilon^2}/R>0$. Meanwhile
\[
                  U_y(\pm\epsilon x,x,0)=\pm2\epsilon x
\]
is real on both equatorial curves. The full gradient of $\Im U$ there is zero: the derivative in $y$ is zero and the two tangential derivatives vanish by the zero trace on the graph, whose radial direction is transverse. The two arcs are off the seam for $x\ne0$ small because their radii differ. This contradicts §1 for the imaginary projection. The same conclusion applies whenever (62) is nonzero and a fixed nontrivial real projection of the pressure has a zero sequence on either incident face. In particular retaining the quadratic and the two real slope constraints but changing higher-order errors with no size limit cannot fix (30).

## 3. Required phase change when the data are freed

Suppose instead that (61) holds with $\Gamma\ne0$, with real zero curves $y_\pm(x)=\pm\epsilon x+O(x^2)$ on the equator. Assume that a fixed constant multiple of the total has real quadratic $n^2-\eta^2$ with zero imaginary quadratic, taking $F$ to be its real part. This normalization is always available at an order-two point, since each harmonic quadratic must be a multiple of the product of the tangent forms. Then there is a finite even $m\ge4$ such that
\[
 \frac{\Im U_y(y_\pm(x),x,0)}{\Re U_y(y_\pm(x),x,0)}
        =C_\pm x^{m-2}+O(x^{m-1}),
 \qquad C_+\ne0,\qquad C_-=(-1)^{(m-2)/2}C_+.                    \tag{64}
\]
Here $U$ denotes the normalized total. Indeed (60) excludes a quadratic first term of the imaginary part anywhere on the shortened arc, since it vanishes at the point. Its own leading transverse order $m$ therefore exceeds two and its coefficient is nonzero at the point. Its leading **full** Taylor polynomial is a real nonzero multiple of
$r^m\sin(m(\arg(n+i\eta)+\pi/4))$, $r^2=n^2+\eta^2$, because the lower transverse coefficients vanish identically on the arc. The real quadratic in the same coordinates is $r^2\sin(2(\arg(n+i\eta)+\pi/4))$. Along the two curves the leading normal-plane directions are $(n,\eta)=(\mp\epsilon x,\epsilon x)$, giving shifted angles $\pi,\pi/2$ modulo $\pi$. The radial derivative in the question has a nonzero angular component there to leading order. Taking the ratios of the angular derivatives, with $r=\sqrt2\epsilon |x|+O(x^2)$, gives (64).

A search can thus keep the general crossing geometry but must either remove the measured twist or pay a linked pressure phase on both sheets. Formula (64) is only a necessary local test, with no assertion that passing its leading term provides the next equations. It does not exclude generic angular profiles in (4) with their pressures free, nor imply a bound on the norm of their coefficients.
