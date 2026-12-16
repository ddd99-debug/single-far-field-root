# N68. A test of ordinary and joint contact counting

This is an abstract model of the projected meridian curves only. The curves below have **no supplied Helmholtz fields**. They cannot be used as obstacles giving equal data.

In the inverse coordinates of R2296 take the unit circular disk as the auxiliary core, $x=1/a$, $y=1/b$, and $a=\rho+iz$, $b=\rho-iz$ on the real locus. For any finite $m$ there are proper holomorphic annular parametrizations into the open bidisk such that

* both projections stay a common positive distance from zero, and the curves respect the involution $(x,y)\mapsto(\bar y,\bar x)$ and the signed reflection $(x,y)\mapsto(-\bar x,-\bar y)$;
* their real loci include $m$ strictly nested disjoint regular analytic signed ovals outside the core;
* one-coordinate boundary contacts with the other coordinate in the open disk occur at most once per boundary point on the entire collection. The contact graphs at these points are smooth from the open side. Where there are persistent joint boundary contacts the angle changes have positive slope and are never rotations on any interval;
* no joint contact has both its endpoints carrying ordinary contacts from this collection.

Here a joint contact is a boundary point of one of the parametrizations with $|x|=|y|=1$. An ordinary contact has just one of these equalities. Regularity of a parametrization at a contact is only claimed in the boundary projection used there. The joint assertion includes endpoints of the open arcs.

### Construction and projections

Choose distinct $\theta_j$ strictly between $0$ and $\pi$. Let $g_j$ be a real smooth even nonnegative function of angle with mean one, supported on the two small arcs of radius $\epsilon$ about $\pm\theta_j$, strictly positive on the two open arcs. They can be translates of one fixed rescaled smooth bump. Write $g=1+2\sum_{n>0}g_n\cos nt$ for a single choice, so $|g_n|\le1$. On $-L<s<L$, $\zeta=s+it$ with $t$ modulo $2\pi$, set
\[
 f(\zeta)=\zeta+L+4L\sum_{n\ge1}g_n
          \frac{\sinh(n(\zeta+L))}{\sinh(2nL)},\qquad
 x=i e^{-f(\zeta)},\quad y=-i e^{-f(-\zeta)} .
\]
Both exponentials are single valued. The expansions are smooth on the closed strip modulo the period increment of $f$. The real part $u$ of $f$ is zero at the left boundary and $2L g$ at the right. It lies strictly between zero and a finite upper bound in the interior. At least one projection meets the unit circle at every boundary point. This proves properness, and compactness gives the positive distance from zero. The involutions act by $\zeta\mapsto-\bar\zeta,\bar\zeta$ respectively. The nonconstant projections imply discrete fibers and properness makes each fiber finite. Locally one can take a finite collection of small disks over a bidisk point. On each, a nonconstant first coordinate has local form $x-x_0=\lambda^l$ in a suitable parameter. The product of the $l$ linear factors with the corresponding $y(\lambda)$ values is holomorphic in $(x,y)$ by invariance under the $l$th roots of unity. This also gives analytic images locally.

At $s=0$, $f(it)=L+it+O(L e^{-L})$ in any fixed $C^j$, uniformly in the bumps. The angular derivative is close to one, and $y=\bar x$. The corresponding real $a$ ovals are radial graphs of radius $\exp(L+O(Le^{-L}))$, hence regular, with transverse right-angle crossings on the signed axis by symmetry. Taking the $L_j$ large and separated gives strict nesting of the ovals. The exceptional complex axis $a+b=0$ is not an identity on any annulus.

Write $\psi^\pm(t)=\Im f(\pm L+it)$. In particular
\[
 \psi^-(t)=t+4L\sum g_n\frac{\sin nt}{\sinh(2nL)},\qquad
 \psi^+(t)=t+4L\sum g_n\coth(2nL)\sin nt.
\]
The first is within $O(Le^{-2L})$ of the identity in $C^1$. At $s=-L$ the angles are $\pi/2-\psi^-(t),-\pi/2+\psi^+(t)$, and $y$ is interior exactly for $g(t)>0$. At $s=L$ interchange and conjugate. For large $L$ and small $\epsilon$ the ordinary arcs for the different $j$ are disjoint on each circle. The appropriate boundary projection is a diffeomorphism, which gives ordinary uniqueness even at the parametrization level. In particular identical open image components from different annuli cannot occur, since properness would then give the same ordinary contacts. Smooth local inverse on the open side follows from the nonzero boundary derivative. At a joint point $\partial_s u(L,t)<0$ by the strict boundary point lemma, and $\partial_s u(-L,t)>0$. Thus both angles have derivatives of the same strict sign on the left. Their changes are analytic along the interiors of joint arcs by reflection at a circular boundary. Rotation on an open subarc would imply $y=Cx$ throughout by reflection and analytic uniqueness, contrary to ordinary contacts.

### Keeping both ends from being marked

The following choice avoids even a *single* joint incidence with both ends ordinary elsewhere. Let $S$ denote the set of all $\pm\theta_j$ modulo $2\pi$. As $\epsilon\to0$, on compact arcs disjoint from $\pm\theta_j$,
\[
 4\sum_{n\ge1}g_{j,n}\sin nt\longrightarrow
 C_j(t)=\cot((t+\theta_j)/2)+\cot((t-\theta_j)/2)
\]
with first derivatives. Indeed insert the radial factor $r^n$, use $2\sum r^n\sin n\alpha\to\cot(\alpha/2)$ off zero by geometric summation, convolve with $g_j$ in normalized angular measure, and then shrink its support. At each $t_*\in S\setminus\{\pm\theta_j\}$ the number $C_j(t_*)$ is nonzero since $\sin t_*\ne0$.

For large $T$ choose $L_j\in[jT,jT+1]$ for $1\le j\le m$ so that all $t_*+L_j C_j(t_*)$ stay a fixed distance $\eta>0$ from $S$ on the circle. This is possible independently of $T$. For any one forbidden target, the excluded length on a unit interval is at most a constant depending on its nonzero slope times $\eta$, so use a finite union bound. For $m=1$ no exclusions are needed. On the relevant compact neighborhoods the difference of $\coth(2nL)$ from one has total first-derivative cost $O(Le^{-4L})$ in $\psi^+$. First take $T$ sufficiently large, and then $\epsilon$ sufficiently small. On each such neighborhood $\psi^+$ has derivative bounded by $C(1+L)$, and the values at the specified centers are within $\eta/4$ of the chosen targets.

Now at a left joint point of annulus $j$, its $x$ cannot be marked by that same annulus, by injectivity of $\psi^-$. If marked by another, $t$ lies within $\epsilon+O(Te^{-2T})$ of a center $t_*$ of the other annulus. Consequently $\psi^+_j(t)$ stays at distance at least $\eta/2$ from $S$, by the preceding derivative estimate, enlarging $T$ and decreasing $\epsilon$ in that order. All $y$-marks are within $\epsilon+O(Te^{-2T})$ of $-\pi/2+S$. The $y$ end therefore is not marked. The other boundary follows by symmetry.

### Scope

R1860 needs its joint contribution. The abstract projection, boundedness and ordinary uniqueness information, even with the two-mark exclusion above, allows arbitrarily many ovals. In the open gaps the opposite angle derivative in this construction can be large, so inverse branches produce contractions. No compatible pressure traces on such branches, natural continuation of an actual field, or prescribed incoming radiation have been constructed. In particular this does not test away the local PDE constraints of R2362. It invalidates a strategy based solely on the stated projection and incidence properties.
