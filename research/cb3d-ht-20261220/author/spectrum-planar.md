# A planar single seam and a tilted skew rotational axis

**Author result for the one-plane CB problem.** Use the original prescribed plane and legal smooth materials in the radial half-turn template of [core.md](core.md). Suppose the single transverse seam is contained in a plane. A match is impossible if a nonempty open patch of an exposed face is tangent to infinitesimal rotation about a line having **nonzero vertical component**. No right angle or special seam profile is assumed. Together with [the horizontal-axis argument](spectrum-skew.md) this excludes any rotationally invariant exposed patch in the planar radial template when the crossing is orthogonal. This result does not assume that the full wall or the whole outer envelope is a surface of revolution.

## 1. Symmetries derived on the plane

Suppose equality for a contradiction. The seam goes through the two poles on the incident axis and therefore lies in a vertical plane. Use $\Pi=\{y=0\}$. Its radial projection is a simple closed curve in the corresponding great circle and consequently the whole great circle. Thus the two exposed faces lie on opposite open sides of $\Pi$. The enclosed planar region is smooth and strictly star-shaped about the origin. In particular its outward planar unit normal $H$ has strictly positive radial dot product. As in [one-patch.md](one-patch.md), §1, the physical equality implies that both exposed faces are analytic, the local rotational tangency holds on the whole connected face and the normals have constant mutual angle along the seam. We also use the sphere exclusion in §2 there. The cases of axes coplanar with the incident line are already covered by its §3. The new case has an axis skew to that line.

Call the face with the given tangency $S_A$, its mate $S_B$ and the axis $l_A$, with $l_B=Rl_A$. Choose a unit direction $(a,b,c)$ of $l_A$ with $c\ne0$. If $a=0$, the projection of the axis into $\Pi$ is the vertical line $x=x_0$. Reflection in the plane through that line normal to $\Pi$ preserves the exposed face and its boundary, by the connected one-sided orbit argument in [the torus reduction](spectrum-torus-all.md), §2. Here and below this argument uses just $\bar S_A\setminus S_A\subset\Pi$ and $S_A$ in one open half-space. The seam is also invariant under $x\mapsto-x$ in $\Pi$ by $R$. Thus $x_0=0$ by boundedness, putting the axis in the plane $x=0$, already covered. Assume $ac\ne0$. By choice of signs of coordinates and of the axis direction we can take $a,c>0$.

The projection meets the incident line at a point $K$. With $Z$ the height relative to $K$, the two axes pass through $(0,h,0)$ and $(0,-h,0)$ in $(x,y,Z)$ coordinates, with directions $(a,b,c)$ and $(-a,-b,c)$. Here $h\ne0$, since the coplanar case was already covered. We may take $h>0$ by reversing the horizontal $y$ coordinate. The two vertical-plane-in-$y$ reflections furnished by the one-sided orbit argument act on the seam as planar reflections $\sigma_A,\sigma_B$ in the lines with directions $(a,c),(-a,c)$ through $K$. Each ambient reflection fixes the $y$ direction. It preserves the corresponding labeled face; it is not assumed to preserve the opposite face.

Use oriented unit tangent $T=(\dot x,0,\dot Z)$ on the seam with $H=(\dot Z,0,-\dot x)$ pointing outward in $\Pi$, and write $Y=e_y$. Each outward material normal has strictly positive $H$ component. Indeed it is a combination of $H,Y$ and has positive dot product with the original position vector in $\Pi$ by strict star shape of the radial graphs. Thus there are smooth angles
\[
 N_A=\cos\mu_A H+\sin\mu_A Y,\qquad
 N_B=\cos\mu_B H+\sin\mu_B Y,\qquad
                    -\pi/2<\mu_A,\mu_B<\pi/2 .
\]
The signed difference $\mu_B-\mu_A$ is a nonzero constant by transversality, connectedness and the constant angle. The orientation of the normal is fixed by the positive $H$ component. Thus $\mu_A$ is invariant under $\sigma_A$, and the constant difference gives invariance also of $\mu_B$ under $\sigma_A$. The reverse argument applies to $\sigma_B$. This gives invariance of **both** scalar functions under both planar reflections without assuming invariance of the hidden parts. Write $Y_A=\tan\mu_A$, $Y_B=\tan\mu_B$.

## 2. Rotation of the two scalar identities

With $p=(x,Z)$ and the planar part of $T$ still denoted by $T$, the angular vectors are
\[
       (bZ+ch,cx-aZ,-bx-ah),\qquad
       (-bZ-ch,cx+aZ,bx-ah).
\]
Tangency implies
\[
 \begin{split}
 (cx-aZ)Y_A+b\,p\cdot T+h(a\dot x+c\dot Z)&=0,\\
 (cx+aZ)Y_B-b\,p\cdot T-h(-a\dot x+c\dot Z)&=0 .                  \tag{PS1}
 \end{split}
\]
The product of the planar reflections is a nonidentity rotation about $K$ since $ac\ne0$. If its order is at least three or infinite, apply the first identity at three images under powers of this rotation. At the images both $p$ and $T$ are rotated by the same angle while $p\cdot T$ and $Y_A$ are unchanged. The identity is a trigonometric polynomial of degree one in that angle. Three distinct zeros make it an identity. In particular the first harmonic vanishes. Writing $\mathcal J(x,Z)=(-Z,x)$ and $w=(a,c)$, that harmonic is
\[
                    w\cdot\mathcal R_\theta(Y_A\mathcal Jp+h T).
\]
Consequently $Y_A\mathcal Jp+h T=0$ at every point, hence $p\cdot T=0$. The seam is a circle about $K$. But then its distance to the point $(0,h,0)$ on $l_A$ is constant. An angular sweep from any open arc with $cx-aZ\ne0$ gives an open spherical patch of $S_A$, forbidden by the physical patch argument.

It remains that the product has order two, so $a=c$. Its central inversion still gives $b\,p\cdot T=0$ by adding the two instances of the first identity. If $b\ne0$, the same circle contradiction applies. Thus only $a=c=1/\sqrt2,\ b=0$ remains.

## 3. The exceptional pair of perpendicular projected axes

Use the positively oriented planar coordinates
\[
 U=(x+Z)/\sqrt2,\qquad V=(-x+Z)/\sqrt2.
\]
The letters here denote coordinates only. The seam is invariant under each coordinate reflection and under interchange of $U,V$ by $R$. It is strictly star-shaped about $K$: by central inversion and the strict inequality for the original origin it is strictly star-shaped also about the reflected origin, and averaging the two radial dot products gives the strict inequality for $K$. To see that the center is inside, every ray from $K$ can only cross outward and the bounded inside is nonempty. In particular there is a connected arc with $U>V>0$ from the positive $U$ axis to the positive diagonal, traversed in that order by the chosen orientation.

Now (PS1) becomes
\[
                   VY_A=h\dot U,\qquad UY_B=h\dot V .              \tag{PS2}
\]
At the diagonal $R$ reverses the seam orientation, so $T=(-1,1)/\sqrt2$ in these coordinates. Thus $Y_A<0<Y_B$ and $Y_A+Y_B=0$ there. Set $\delta=\mu_B-\mu_A>0$ and write $\mu=\mu_A$, so $Y_A=\tan\mu$, $Y_B=\tan(\mu+\delta)$. The unit speed identity and its derivative using (PS2) give
\[
 \begin{split}
               V^2Y_A^2+U^2Y_B^2&=h^2,\\
 \mathcal D\dot\mu&=-\frac{UV}{h}Y_A Y_B(Y_A+Y_B),\\
 \mathcal D&=V^2Y_A(1+Y_A^2)+U^2Y_B(1+Y_B^2).                     \tag{PS3}
 \end{split}
\]
Neither $Y_A$ nor $Y_B$ can vanish on the open arc. At such a point $\mathcal D$ would be nonzero by the speed identity, and the scalar ODE for $\mu$ with the given $U,V$ would uniquely select the corresponding constant value locally. The zero set would then be both open and closed in the arc, contrary to the signs at the diagonal. Thus $Y_A<0<Y_B$ throughout. If $\mathcal D$ vanishes in the open arc then (PS3) requires $Y_A+Y_B=0$, but in that case $\mathcal D=Y_B(1+Y_B^2)(U^2-V^2)>0$. So it has constant sign, positive by evaluation at the positive $U$ axis where $\dot V=1$.

Equation (PS3) shows that the derivative $\dot\mu$ has the sign of $\mu+\delta/2$, because the sum of the two tangents is strictly increasing and zero at $-\delta/2$. Hence $(\mu+\delta/2)^2$ is nondecreasing towards the diagonal. It is zero at the diagonal. It must be zero throughout the open arc. The first equation of (PS3) now makes $U^2+V^2$ constant there. A nonempty subarc has $cx-aZ=-V\ne0$, giving the same spherical patch contradiction. This finishes the tilted-axis assertion.

Only the given one-plane equality in the unbounded common fluid entered the propagation and angle steps. The remainder used exact geometry at the entire seam. It does not justify replacing a nonplanar seam by a plane or a nearly rotational surface by a rotational one.

## 4. What a horizontal displaced axis would require at other angles

The following additional test permits arbitrary transverse angles. In the same planar radial geometry take $c=0$ instead, and assume the incident axis and $l_A$ are skew. We continue to assume a match. The case of a point projection, $a=0$, is impossible. Then rotation about $l_A$ preserves $\Pi$, so its vector is tangent to the whole seam because $N_A\cdot H>0$. The seam would be a circle about the projected point. Its reflection under $R$ is the same circle, putting that point on the incident axis, contrary to skewness.

Let $a>0$. The projected line of $l_A$ is horizontal, and the one-sided orbit argument gives a seam invariant under $Z\mapsto-Z$ about its height. Retain $K$, the intersection with the incident axis, as origin for $(x,Z)$ and let $h>0$ denote the horizontal $y$ displacement of the point on $l_A$ at $x=0$. The direction is $(a,b,0)$, with $a^2+b^2=1$, and the signs of the horizontal axes allow $b\ge0$. The reflections of the seam in $x=0$ and $Z=0$ give central inversion about $K$, so the planar curve is strictly star-shaped also about $K$.

At a point of the open upper half $Z>0$, both rotational vectors are transverse to the seam. The planar seam is analytic there since both exposed sheets continue analytically through its point by the transverse rotation flows. Moreover $\dot x\ne0$. Indeed if $\dot x=0$ the two rotational tangencies in (PS1) give the same $Y_A,Y_B$ by $c=0$, contradicting transversality. Thus the upper half is the graph $Z=\sqrt{W(x)}$ over $-x_e<x<x_e$ for some $x_e>0$, with $W$ even, positive inside and zero at the endpoints. At the top vertical pole $x=0$ let $Z=L>0$. The signed angular difference there has magnitude $2\arctan(h/L)$ by (PS1), and $S_A$ is on the $y>0$ side. For the latter claim, $H$ points vertically up in the shifted $(x,Z)$ plane at that pole and $Y_A=-h/L<Y_B=h/L$. Solving the two local walls there as height graphs shows the larger height is on $A$ for $y>0$.

Set
\[
 D=W+(W'/2)^2,\qquad V=x+W'/2 .
\]
As in (SK11) of [the toroidal calculation](spectrum-skew.md), with transverse offset now $a h$, the dot product and determinant of the two normals give
\[
  a^2D+b^2V^2-a^2 h^2=C\sqrt D,\qquad
             C=\frac{a^2(L^2-h^2)}{L}.                              \tag{PS4}
\]
This follows on the upper arc from (PS1), since $Z^2/\dot x^2=D$ and $Z/\dot x$ has fixed sign. If $V'=0$ on a nonempty interval, then $W=\alpha x+\beta-x^2$ there. Rotation sweeps a sphere: the axial parameter is $a x-b h$ and the squared rotational radius is $(b x+a h)^2+W$. This is forbidden. Differentiation therefore gives
\[
       \left(a^2-\frac C{2\sqrt D}\right)W'+2b^2 V=0                 \tag{PS5}
\]
by continuity. For $b=0$, (PS4) gives constant $D$, so $W'V'=0$ and hence $W'=0$ throughout the upper half, impossible. Assume $0<b<1$.

### 4.1. The seam is forced to be a parallel curve of an ellipse

Write $H_*=\sqrt D$ and define
\[
 A=\frac{L^2+h^2}{2L},\qquad \epsilon=\frac{L^2-h^2}{L^2+h^2}.
\]
The letter $A$ in the formulas of this subsection is a positive length, not the material. At zero $H_*=L$, $V=0$ and $a^2-C/(2H_*)>0$. Equations (PS4)–(PS5) on the branch through this point give the following parametrization:
\[
 \begin{split}
  V&=A u/b,\qquad w=(1-a^2 u^2)^{1/2},\qquad H_*=A(\epsilon+w),\\
  x&=\frac{A u}{b}\left(1+\frac{b^2\epsilon}{w}\right),\qquad
  W=A^2(1-u^2)\left(1+\frac{\epsilon}{w}\right)^2 .
 \end{split}                                                       \tag{PS6}
\]
Indeed (PS4) completes the square in $H_*$, giving the positive square-root branch through $u=0$. Then (PS5) gives $V-x=-A b u(1+\epsilon/w)$ and $W=H_*^2-(V-x)^2$. The branch covers $0\le u<1$ and reaches the equator $Z=0$ at $u=1$, with $\epsilon>-b$. Here are the details. On the upper arc the quadratic in (PS4) bounds $H_*$ and $V$, and $H_*>0$ cannot tend to zero at an endpoint: the seam is smooth with vertical tangent by its reflection about $Z=0$, so $\dot x=O(Z)$ there. Thus $H_*^2=Z^2/\dot x^2$ is bounded below on the closed upper half by a positive constant. While $W>0$, (PS6) gives $|u|<1$ and $w>b$, so the root is never multiple and the formulas continue. At the right endpoint $W=0$ implies $|u|=1$, since $H_*$ stays positive. Also $dx/du=(A/b)(1+b^2\epsilon/w^3)>0$ as long as $w\ge b$ and $w+\epsilon>0$. Thus $u=1$ at the right endpoint and $\epsilon>-b$. Setting $u=\cos t$, the two coordinates in (PS6) describe the ellipse $(A\cos t/b,A\sin t)$ displaced by signed distance $A\epsilon$ in its outward unit normal direction. The equations hold for the entire seam by reflection.

### 4.2. The sign from the bounded exposed face

We show that $\epsilon\le0$ is impossible by continuing the **analytic exposed face**, with no continuation of an arbitrary hidden part. On the upper seam the swept rotational profile has axial parameter $a x-b h$ and squared radius
\[
                       f(x)=(b x+a h)^2+W(x).                       \tag{PS7}
\]
Here $x$ remains the parameter of the planar seam even on a continued profile. For $x$ just below $x_e$ the circular portion in $y>0$ is on $S_A$ by tangency and the whole orbit interval argument. The angular vector is transverse there. For $x=x_e$ the circle has radius $b x_e+a h>0$ and is in the closed half-space $y\ge0$, with all but its planar point in the open side. Indeed its center on the line has $y$ coordinate $a(b x_e+a h)$ and its maximum transverse change of $y$ is $a\sqrt{f(x_e)}$.

If $\epsilon=0$, then $W=A^2-b^2x^2$ and $f(x)$ is affine of positive slope for $x\ge x_e$. The circles thereafter are entirely in $y>0$ since $W<0$, and the exposed surface would extend to infinity. More explicitly, choose on each profile circle the point of maximum $y$. This analytic curve is on the exposed surface for an initial interval. It continues to lie on the face as long as it stays in $y>0$ and is analytic: the face is relatively closed in that half-space, and at an interior endpoint of agreement the analytic graph equation composed with the curve vanishes by the identity theorem. This contradicts boundedness.

If $-b<\epsilon<0$, continue (PS6) past $u=1$ until $w=w_*=(-b^2\epsilon)^{1/3}$, where $0<w_*<b$ and $x$ first stops increasing. On $w_*\le w\le b$, $1+\epsilon/w>0$ because $|\epsilon|<b$, and $1+b^2\epsilon/w\ge1+\epsilon/w$. Thus
\[
 b x+a h=A u(1+b^2\epsilon/w)+a h
               > A\sqrt{u^2-1}(1+\epsilon/w)=\sqrt{-W}.
\]
The radius stays positive, and $W<0$ for $u>1$ puts the circles strictly inside the exposed half-space. Hence the same analytic-curve argument continues the face all the way to the limiting profile point. But
\[
   \frac{dW}{dx}=-2A b u(1+\epsilon/w),\qquad
   \frac{d}{du}\frac{dW}{dx}=-2 A b(1+\epsilon/w^3).
\]
The latter is nonzero at $w_*$, while $dx/du$ tends to zero. Thus $f'$ stays finite and $f''$ is unbounded. A smooth face cannot have this behavior. Its limiting tangent plane contains the nonzero angular vector and the limit of the profile derivative in $x$, which has axial component $a\ne0$. It must therefore have a smooth local rotational profile as a graph over the axial parameter. This contradiction completes the sign test.

In particular in this planar case the only remaining horizontal orientation has both horizontal components nonzero and $h<L$, with the exact seam (PS6). The normals would have an acute mutual angle. This argument uses a compact exposed face to obtain a sign after the angle calculation and does not infer existence of a physical match on any of the surviving profiles.
