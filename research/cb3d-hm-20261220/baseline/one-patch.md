# Can one unit plane and its full complex FF4 distinguish every pair of legal three-dimensional sound-soft obstacles?

## From one exposed patch to an obstruction on both half-turn templates

Use the original physical class and normalization of [the problem](../problem.md) and [the two templates](core.md). The half-turn $R$ is about the $z$ axis, $d=e_z$, and $k$ is any fixed positive number. In this note $S_A=\partial A\cap G_B$, $S_B=R S_A$, $B=RA$. We require $A\ne B$. An open patch with **local rotational symmetry** about an affine line $l$ means just that the infinitesimal rotation about $l$ is tangent on that patch. There need be no complete circular orbit in it.

**Result.** In each template a match is impossible if even one nonempty relatively open patch of $S_A$ has local rotational symmetry as follows.

* In the one-circle radial template the line $l$ may be **any line coplanar with the incident axis**, including all parallel axes. The same exclusion holds without star shape if the exterior of the union is connected, its boundary consists of the two connected open faces and transverse seams, and there are two distinct seam points fixed by $R$. We use that both faces reach each such point.
* In the toroidal template the line $l$ may be any line parallel to the incident axis, or any horizontal line meeting that axis. The seam need not be round. For parallel displaced axes it suffices to have the two connected faces and one smooth closed transverse seam in $y=0,\ x>0$.
* In both templates even a patch with zero Gaussian curvature everywhere is impossible, without any rotational condition.

There are no assumptions of analyticity on either material, no restrictions on the thickness, no passage of fluid circles through the materials, and no prescribed crossing angle. Higher order zeros of the pressure or the field are allowed. The conclusion concerns the two exposed faces, not an arbitrarily chosen unexposed part of a material. The line in the first assertion need not be the axis of a local crossing circle. In particular the assertion includes the one-circle radial consequence in [the confocal calculation](spectrum-load-rigidity.md) by another proof. It gives no local classification of meridian germs without that global geometry.

## 1. Propagation on each open face

For each template the entire boundary of $O=A\cup B$ is the two connected exposed faces and the transverse intersection curves. This follows from the radial or tubular graph formulas. The common fluid is connected. The corresponding conclusions are assumed in the extensions of the statement. Equality of the FF4 columns implies equality of the two totals in that fluid by Rellich's lemma and unique continuation. On $S_A$ the true field $U_B$ is an **interior analytic solution** with zero trace, since $U_A=0$ on its own wall. Use the corresponding argument on $S_B$. At the seam the two separate fields have identical one-sided Taylor jets to every order by taking limits from the common fluid. No equality in a different fluid is needed.

Here is a short analytic-root argument for use even at critical points of a face. At any point take a nontrivial real component $f$ of the interior field. Its first nonzero Taylor polynomial $H$ is homogeneous harmonic since $(\Delta+k^2)f=0$. Use orthogonal coordinates $(y,t)$ with the face $t=g(y)$ tangent to $t=0$ and the point at zero. Then $H(y,0)=0$, and $H_t(y,0)$ cannot be identically zero, by the harmonic equation and the Taylor recursion in $t$. On an open arc of unit directions $\eta$ where the latter derivative is bounded away from zero, the analytic equation
\[
          r^{-\deg H} f(r\eta,r u)=0
\]
at $r=u=0$ has a unique small solution $u(r,\eta)$ analytic in $r$, uniformly bounded on a common complex disk after shortening the arc. Thus $g(r\eta)=r u(r,\eta)$ for small real $r$. The homogeneous degree $j$ Taylor section of $g$ is bounded by $C^{j+1}$ there. It obeys the same type of bound on the whole unit circle. Indeed on a smaller arc write $\eta=(1,t)/\sqrt{1+t^2}$ in rotated coordinates. The section at $(1,t)$ is a polynomial of degree at most $j$ bounded by $C_1^{j+1}$ on a fixed interval. Interpolate at $j+1$ equally spaced points. In the Lagrange term of index $i$ the denominator has absolute value $(c/j)^j i!(j-i)!$ with $c$ the interval length, and the sum of absolute numerator coefficients is bounded by $C_2^j$. This proves exponential bounds on all coefficients. The Taylor series converges on a disk, defining an analytic graph $\tilde g$ on which $f$ vanishes by identity from the open cone.

To justify equality throughout the disk, divide $f$ analytically by $t-\tilde g(y)$ and denote the quotient by $a$. If $g$ differs from $\tilde g$ arbitrarily close to zero then $a(y,g(y))=0$ on open sets accumulating there. All its derivatives at zero vanish by continuity. The Taylor series therefore gives $a(y,\tilde g(y))\equiv0$, contradicting its leading part $H_t(y,0)\not\equiv0$. This proves real analyticity of each of the two connected open faces, without assuming it at the seam.

Consequently tangency of a specified Killing field on an open patch propagates to the whole face, and by continuity to its edge on that side. The same holds for the equation of a specified sphere, a plane, or zero Gaussian curvature. The angle between the exterior normals is constant on each transverse seam by [R27, §5](../baseline/R27.md). The inputs to that statement are the actual equal fields, the complete smooth own walls, transversality and exposure. In brief, on each open arc some finite least nonzero transverse Taylor section exists by boundary finite order, is harmonic in the normal plane, and has the two tangent lines among its zeros where nonzero. The possible degrees are locally bounded by the finite order at the point in question. This gives a finite set of angles on a dense subset of a short arc, hence constancy by continuity. We need no restriction to right angles.

Finally every supporting direction of $\bar A\cup\bar B$ is attained at a smooth exposed face point, since a common support at a seam would force the normals to coincide. If both faces had zero Gaussian curvature their Gauss images would have area zero by Sard's theorem, an impossibility. Propagation and $R$ therefore already prove the last assertion. In particular a locally planar or translation-invariant patch will not do.

## 2. What rotational symmetry of the **outer envelope** would imply

Suppose the same infinitesimal rotation $X$ is tangent on both exposed faces. Then $X$ is tangent along the seam curves since the tangent planes intersect in their tangent line. Its flow preserves each seam and the open faces. For example a trajectory on a face cannot reach its boundary at finite time by uniqueness of the backward trajectory there. Equivalently the distributional derivative of the indicator of $O$ along $X$ is zero by the divergence theorem, and equality up to null sets implies equality for the Lipschitz solids. Thus $O$ is rotational. This applies immediately if $Rl=l$ as lines, in particular for the incident axis or any horizontal line through it.

In the axial case invariance of the incident plane and exterior uniqueness give $XU_A=0$ on the common end. The differentiated field solves the homogeneous equation throughout $G_A$, so is zero there. At its own wall this yields $(X\cdot\nu_A)q_A=0$. Nonzero pressures are dense by Cauchy uniqueness and the plane at infinity, so the full wall and hence its material are invariant. This contradicts $A\ne RA$.

For a nonaxial line apply the **sufficient direction** of [R193](../baseline/R193.md) to the legal smooth realizer $A$. We check its entire factorial hypothesis without treating $O$ as a legal smooth reference. The common total is the Dirichlet total of the Lipschitz $O$ by zero trace, the Sommerfeld condition and exterior uniqueness. Take the origin $o$ on $l$. At a fixed sphere containing $\bar O$ in its interior, the azimuthal component of order $m$ of the scattered field and its radial derivative have $L^2$ norms bounded by
\[
                       C D^{|m|}/|m|!.
\]
Indeed the projection commutes with the fixed exterior solver. The plane relative to $o$ has a constant unit factor, an axial exponential and a transverse exponential. Truncation of the transverse exponential before degree $|m|$ contributes nothing to this order. Its tail on any fixed ball, with any fixed number of derivatives, has the displayed bound by the exponential series and a fixed enlargement of $D$. For the fixed Lipschitz Dirichlet solver one needs only the $H^{1/2}$ boundary data norm to bound the field in $H^1$ on a surrounding annulus, then interior estimates. To see the fixed bound directly, if it fails in the truncated exterior out to a larger sphere, normalize solutions in $H^1$ there with vanishing data, and take weak $H^1$, strong $L^2$ limits. Use the outgoing exterior Dirichlet-to-Neumann operator on the sphere. Its boundedness $H^{1/2}\to H^{-1/2}$ and upper bound for the real quadratic form by a constant times the squared $L^2$ norm follow from the scalar outgoing Hankel logarithmic derivatives $-(j+1)/r+O(1)$ at fixed radius for large degree $j$. The limit is zero by outgoing uniqueness. Subtract a lift tending to zero in $H^1$ supported near the obstacle and test the weak equation by the remaining zero-trace function. Compactness of the sphere trace into $L^2$ and the real form bound force the gradient norm to zero as well. This contradicts normalization and proves the bound.

The spherical Green formula for the scattered field selects the same $m$ in the centered far coefficient of degree $j$ and order $m$. Its regular radial factors are $j_j(kr)$ and $k j'_j(kr)$ at fixed sphere radius, bounded by $C D_1^j/(2j+1)!!$ by the regular Bessel series, including the derivative after enlargement of $D_1$. Hence for the expansion of $e^{ik\theta\cdot o}F_A(\theta)$ about $l$ one has
\[
                |f_{jm}|\le C\,\frac{D_1^j D^{|m|}}{(2j+1)!!\,|m|!}
                      \qquad\text{for every } j,m.                 \tag{146}
\]
There is no truncation of the physics in this calculation. R193 applies because the origin lies on the selected nonaxial line and the measured datum has the original legal smooth realizer. Its proof uses the bound at complex radial infinity, propagation of holomorphic rotation in the **own fluid of that realizer**, and the two opposite plane phases at infinity to rule out a wall transverse to rotation. It then gives uniqueness among legal smooth materials, contradicting the other realizer $B$. In particular none of those smooth-wall arguments has to be applied to the crease of $O$.

We shall also use this if $S_A$ lies on a sphere. The other face then lies on the rotated sphere of the same radius. If the two centers coincide there is no transverse seam. Otherwise the two open faces are tangent to rotation about the horizontal line joining the two centers, giving precisely the nonaxial contradiction just proved.

## 3. A coplanar axis at a fixed seam point

Suppose $l$ and the incident axis are coplanar and $Rl\ne l$. Put their plane at $y=0$. At a fixed point $P$ of $R$ on the seam the unit outward normals are $\nu$ and $R\nu$. Transversality implies $\nu_z\ne0$ and a nonzero horizontal component. When the lines intersect, use a fixed seam point $P$ different from their intersection. This is possible under the two-point hypothesis. At $P$ the rotation generator about $l$ is parallel to the $y$ axis and nonzero, so $\nu_y=0$ and $\nu_x\ne0$.

### A one-sided profile argument

We spell out why the meridian profiles used below really agree at adjacent seam points. A smooth graph $F(X,Y)$ of the **whole** $A$ wall near $P$ will be compared to $F(-X,-Y)$ for $B$. Here the origin of these coordinates is $P$ on the base, $F_X(0,0)\ne0$ and $F_Y(0,0)=0$. The actual seam has $X=\gamma(Y)$ with $\gamma$ odd and $\gamma(Y)=O(Y^3)$ by the implicit function theorem. One side of this graph is $S_A$. On that side $F$ is analytic by §1. We use an analytic transverse coordinate $t=t(X,Y)$ satisfying
\[
     t_X(0,0)\ne0,\qquad
     t_\Gamma(Y)=t(\gamma(Y),Y)=t_0+\lambda Y^2+O(Y^3),
                          \qquad\lambda\ne0 .
\]
In the $(t,Y)$ coordinates suppose $F$ has zero $Y$ derivative at fixed $t$ on $S_A$, by rotational tangency. The restriction to $S_A$ near $P$ is then a **single** function $f(t)$, with nonzero derivative near $t_0$, including the one-sided limits. Indeed, reverse the sign of $t$ if necessary to have $\lambda>0$. The graph $t_\Gamma$ has a strict minimum, with two strictly monotone sides. If $S_A$ is above it, the slices in a small rectangle are intervals. If below, two separate intervals can occur for $t>t_0$. Choose a fixed small $Y$ on either side of zero and restrict $t$ enough that both lines are inside the patch. The two analytic profiles agree for $t<t_0$, thus also for $t>t_0$ by the analytic identity theorem. Restrict the chart further. The derivative is $F_X/t_X$, so the smooth full graph gives its common nonzero limiting value and fixes its sign. We use continuity to the seam only. We do not analytically continue the actual wall from $S_A$ into the other side.

At a seam point equality of the two heights and injectivity of this common $f$ give
\[
                          t(X,Y)=t(-X,-Y).                         \tag{147}
\]
The normals at paired points are obtained from the same profile by continuity.

### Lines meeting the incident axis

Put their intersection at the origin, write $e=(s,0,c)$ for the unit direction of $l$, with $sc\ne0$. Take the local radial coordinate $\log r=F(X,Y)$ where
\[
      \omega=(X,Y,\sigma\sqrt{1-X^2-Y^2}),\quad
      \sigma=\pm1,\quad r\omega\in\partial A .
\]
The graph is valid by $\nu_z\ne0$. Its first derivatives have the values required above because of $\nu_x,\nu_y$. Take $t=e\cdot\omega$. This gives $t_X(0,0)=s$ and $\lambda=-\sigma c/2$. Rotation about $l$ keeps $r$ and $t$ fixed and acts nontrivially in the remaining angular coordinate, so the one-sided argument applies. Equation (147) gives $X=0$ and the open seam intervals supply a nontrivial interval of $t$ values. There the two normals, with a common choice of sign, are
\[
  \frac{(1+t f')\omega-f'e}{\sqrt{1+(1-t^2)(f')^2}},
    \qquad
  \frac{(1+t f')\omega-f'Re}{\sqrt{1+(1-t^2)(f')^2}} .
\]
They differ in their first component only. The angle is constant. Hence
\[
       \frac{f'}{\sqrt{1+(1-t^2)(f')^2}}=b\ne0
\]
is constant on that interval. Set $w=1/f'$. Then $w^2=t^2+b^{-2}-1$, $w'=t/w$ and $r'=r/w$ for $r=\exp f$. If $w+t\ne0$, $r/(w+t)$ is a nonzero constant $D$, so
\[
                   r^2-2D r t =D^2(b^{-2}-1).
\]
This is a sphere centered at $D e$, of positive radius $|D/b|$. If $w+t=0$ somewhere, then $b^2=1$, and on the interval where $w$ stays nonzero either the preceding case holds or $w=-t$, making $rt$ constant, a plane. Every interior $t$ of the seam range on a small monotone branch occurs also on an open part of $S_A$. The spherical or plane equation therefore propagates to all of $S_A$, impossible by §§1–2.

### Displaced parallel lines

Let $l$ pass through $(a,0,0)$ parallel to $e_z$ with $a>0$. Use $z=F(X,Y)$ in actual horizontal Cartesian coordinates and $t=\sqrt{(X-a)^2+Y^2}$. The same argument works with $t_X(0,0)=-1$ and $\lambda=1/(2a)$. Equation (147) gives $X=0$. Now the magnitude of the first component of the normal is
\[
                     \frac{a|f'|}{t\sqrt{1+(f')^2}},
\]
again constant and nonzero since the normals differ only by reflection of that component. Thus $f'/\sqrt{1+(f')^2}=b t$ with a fixed $b\ne0$. Integration gives $f=D-b^{-1}\sqrt{1-b^2t^2}$, a sphere patch. This finishes the fixed-point proof.

## 4. The two-seam torus with parallel axes

The outstanding case in the torus assertion is a vertical axis through $(a,b,0)$ different from the incident axis. Its mate passes through $(-a,-b,0)$. Parametrize the seam in $y=0,\ x>0$ by arclength $(x,0,z)$ and use primes for arclength derivatives. If $b=0$, at every point with $x\ne\pm a$ both rotation generators are along the $y$ axis. Both tangent planes then contain this direction and the seam tangent, impossible by transversality. Such points exist since a regular closed plane curve cannot have constant $x$.

For $b\ne0$ let $w=z'$, $H=(w,0,-x')$ and $Y=(0,1,0)$. In the orthonormal normal frame $(H,Y)$ vectors parallel to the respective normals, when nonzero, are
\[
            M_A=(x-a)H-bwY,\qquad M_B=(x+a)H+bwY .
\]
Indeed these are perpendicular to the seam tangent and to the corresponding rotation generators by direct calculation. The ratio of dot product to signed normal-plane determinant of the two actual unit normals is a constant $C$, by constant angle and transversality. The ratio is unchanged by any two nonzero real scalings. We obtain on the entire seam
\[
                      x^2-a^2-b^2 w^2=2C b x w .                  \tag{148}
\]
The cross-multiplied relation holds also where $M_A$ or $M_B$ is zero. At a zero of $w$ we have $x=|a|>0$. Therefore
\[
     x=F(w)=C b w+\sqrt{a^2+(1+C^2)b^2 w^2}.
\]
The smooth periodic $w$ has both signs and its only possible extremal values are $\pm1$, since $x'=F'(w)w'$ and $(x')^2+w^2=1$. Furthermore $F'\ne0$ on $(-1,1)$, with fixed sign. Each traversal through these values is monotone and complete, and the change in $z$ in either direction is
\[
    \int_{-1}^1\frac{w|F'(w)|}{\sqrt{1-w^2}}\,dw
     ={\rm sign}(F')\int_{-1}^1
       \frac{(1+C^2)b^2 w^2}
       {\sqrt{1-w^2}\sqrt{a^2+(1+C^2)b^2w^2}}\,dw\ne0 .
\]
There can be only finitely many traversals by the bounded derivative of $w$. There is no interval at an endpoint $w=\pm1$. In fact on a traversal $(w')^2=(1-w^2)/F'(w)^2$, so $F'$ cannot vanish at its endpoints by boundedness of $w'$ and analyticity of $F$ there. Differentiation gives $w''\to-w/F'(w)^2\ne0$ on approach, making the endpoint isolated. Thus there is a nonzero total change of height, contradicting closure.

## 5. Scope for the search

The rotation assumption is local to one exposed patch. The result eliminates, for example, all versions of the single circle template with an exposed meridian band of exact rotational invariance about its transverse central axis, independently of thickness and independently of how accurately (4) has been calibrated. Requiring finitely many rotational jets or a small angular analytic perturbation instead is insufficient for this proof. The torus calculation does not require a circular meridian. No argument here rules out two nonrotational patches, or a general skew axis. The geometric restrictions come from the common **physical** field. No matching between independent auxiliary solutions or between hidden common-fluid values was used.
