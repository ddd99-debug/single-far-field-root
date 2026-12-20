# A legal overhang family testing the loss of axial ordering

This is a stress test of [mirror-opening.md](mirror-opening.md), §§6 and 9. Its weight $n$ is derived from the actual geometry by the **positive comparison problem** (V11)–(V13). No true physical equal-data solution is assumed in the test. In particular we do not replace a measured pressure by a prescribed source in order to claim a match.

The point of the construction is that dropping the ordering and depth restrictions simultaneously allows the supposedly oscillatory first term of the amplitude equations to have size of order $L=\log(1/\epsilon)$, even though $0\le n\le C/L$. This effect occurs for closed connected smooth materials with a real hidden chamber. It cannot be ruled out from positivity and the size of $n$ alone.

## 1. Finite geometry at each $\epsilon$

Take $k=1,\ d=e_z$, $t=-x$, $u=(y,z)$, $r=|u|$, $\epsilon>0$ small, $a=\epsilon/3$. Begin with material between two graphs $f<x<g$ over $r<10$. In $r<1$ put
\[
      f=\frac{(r^2-a^2/4)(r^2-a^2)}{a^3}\,C(r/a),\qquad
                      g=H_0+(y^2+2z^2)/10 .
\]
Here $C$ is smooth positive, equal to a positive constant for $\rho\le0.8$ and $\rho\ge1.2$, and $1/(2(\rho^2-1/4))$ near $\rho=1$. The lower graph is the compatible parabola $(r^2-a^2)/(2a)$ near the outer crossing. Interpolate this pair between $r=1$ and $r=2$ by a common smooth convex cut-off to
\[
                      H_0+0.01z\ \pm\sqrt{100-r^2},
\]
using these latter graphs through the fold. Use the minus sign for the lower one. Take $H_0$ larger than $100$ plus the length of the extension described below and the supremum of the initial $|f|$ up to $r=2$. Then $g>f$, $g+f>0$, and $f$ has exactly the two roots $r=a/2,a$, being negative between them. The fold is smooth by the sphere parameter.

We can break the rotational symmetry of the lower graph also locally by multiplying its initial formula by
\[
     1+\frac{z/a}{10(1+r^2/a^2)}
                  \exp[-1/(1-r^2/a^2)^2]
\]
with the correction zero at $r=a$. Use this version below. It preserves the signs and the outer jets. Choose $H_0$ after this change.

Take
\[
  u_0=(0,3a/4),\quad q^2=y^2+(z-3a/4)^2/4,\quad q_0=a/100,
  \quad h_*=e^{-L^3},\quad N=\lfloor e^{L^2}\rfloor .
\]
For $q<3q_0$ we are strictly in the annular overlap. Replace the lower surface $t=-f$ there by the positive graph $t=a-q^2/a$ up to $q=2q_0$, using a smooth convex interpolation to the original between $2q_0$ and $3q_0$. Excise its open subdisk $q<q_0$. From $t_b=a-q_0^2/a$ attach a closed-ended extension of material with cross sections $q<w(t)$. Start with $w(t)=\sqrt{a(a-t)}$, so the entire seam agrees with the original graph germ. Before $t=a$ interpolate smoothly to the constant $h_*$, finishing while the square root is still larger than $h_*$. Put $t_j=2\pi j$ for $1\le j\le N$, $\delta=\pi/6$, and away from the initial and final caps use
\[
       w(t)=h_*+(q_0/2-h_*)\sum_{j=1}^N \theta(t-t_j).
\]
The fixed smooth cut-off $\theta$ has values in $[0,1]$, is one on $[-\delta/2,\delta/2]$ and zero off $(-\delta,\delta)$. End the extension at $T=2\pi N+\pi$, changing to $w(t)=\sqrt{h_*(T-t)}$ inside the last $h_*$ of length with a smooth cut-off completed before $T$. The tip is an elliptic paraboloid $t=T-q^2/h_*$. The extension after the seam stays within $q\le q_0$. In terms of open material include the interior of the seam disk at $t_b$, or equivalently take the interior of the joined solids.

The entire changed wall is smooth, compact, embedded and one-sided. The inserted disk has the matching seam and a single smooth tip, with embedded elliptical cross sections at all intervening heights. The removed disk of the old wall is replaced by a disk, hence the total wall is an embedded sphere. The material is open and connected through the seam and the original interval body. It is bounded at each $\epsilon$. The exterior is connected by separation of the embedded sphere. The extension stays over the annulus where the opposite material covers every positive $t$ up to the tip, since $g>T$ there. The extension and its mirror do not affect the common central fluid
\[
        H=\{r<a/2,\ |x|<f(u)\},\qquad
        |H|=2\int_{r<a/2} f\,du>0.
\]
The gap ends at the inner circle and is separated from the exterior gap by the overlapping annulus. The disk in that gap has area $\pi a^2/4$. The material and its mirror differ on a positive volume already above the central disk. The outer rim is an orthogonal crossing. The plane outside $r=a$ is in the unbounded common fluid. The whole construction is even in $y$, and the projection of the material in $t>0$ stays within $r\le a$. The true working domain on $t<0$ can be taken to be the positive cap $r<a/2,\ -f<t<0$, attached through the central aperture. These are legal geometries of §9 of the opening proof, without either (V19) or (V20) for small $\epsilon$. The working domain at the rim is Lipschitz and its lower-fluid side satisfies the tangent-ball requirement.

The number of ordered pieces here cannot be reduced by counting only the large excursions of the vertical coordinate. In each interval about $t_j$ the section grows and shrinks by at least $q_0/2-h_*$. On any interval of length $4\pi$ within the succession of extensions there is a complete such growth and shrinkage. Thus a partition of the kind in (V19) requires $J+E_*\gtrsim N$. Also $\log T\sim L^2$. There is no uniform regularity claim as $\epsilon\downarrow0$.

## 2. The positive weight on these geometries

Use the actual removed material in $t>0$, its reflection and the screen as in §9 of the opening proof to construct $V_*,Y,n,\gamma,\mu$. All their definitions are independent of a hypothetical CB match. In particular
\[
      Y=P\quad\text{on the removed material},\qquad
      0\le Y\le P,\qquad \mathcal H Y=\mu\ge0\quad(t>0).
\]
The pressure $\mu$ is the pressure of the positive comparison field $V_*$. As in (V13), $0\le n\le C/L$ and $n_\gamma''=n\,dt-\int\gamma\,d\mu$ on this ray, with $n\le n_\gamma\le(1+C\epsilon)n$. Also $\mu$ has mass at most $C/L$ on each unit strip separated by one from zero by testing with a cut-off as in (V14). None of those estimates needs monotonicity.

On each $I_j=(t_j-\delta,t_j+\delta)$ one has
\[
                     \mu(I_j\times\mathbb R^2)\ge c/L.             \tag{C1}
\]
Indeed for $|t-t_j|\le\delta/2$ the disk about $u_0$ of radius $q_0/4$ is inside the removed material. There $Y=P\ge1/2$. At horizontal distance one from $u_0$, $Y\le P\le C/L$. Along almost every radial line centered at $u_0$, the fundamental theorem and the weighted Cauchy–Schwarz inequality give
\[
           \int_{q_0/4}^1|\partial_\rho Y|^2\rho\,d\rho
                  \ge\frac{(1/2-C/L)^2}{\log(4/q_0)}.
\]
Integrate over the angle and this fixed length of heights. On the other hand, testing $\mathcal H Y=\mu$ by $Y$ times the square of a cut-off equal to one on that central interval and supported in $I_j$ bounds the gradient energy there by $C\mu(I_j\times\mathbb R^2)+C/L^2$, using $\|P\|_{L^2(du)}\le C/L$. This proves (C1).

In contrast, the mass outside the $I_j$ on any intervening unit strip in $1\le t\le T$ is at most $C/L^3$. On that part the removed material is inside $|u-u_0|\le2h_*$. Use a nonnegative horizontal cut-off which is one there and falls logarithmically to zero at distance one. It may be chosen with both $L^1$ norm and $L^1$ norm of the Laplacian at most $C/\log(1/h_*)$. To check this take the unsmoothed cut-off, one up to radius $3h_*$ and logarithmic from $3h_*$ to one. Its distributional Laplacian consists of the two circular derivative jumps of total variation $4\pi/\log(1/(3h_*))$. Convolve with a smooth nonnegative mollifier of radius $h_*/2$. Multiply by a nonnegative axial cut-off supported in $t>0$ and equal to one on the chosen unit strip, with uniformly bounded derivatives and length. Testing $\mathcal H Y=\mu$ and using $0\le Y\le2$ proves the bound by positivity. The test is allowed to extend over part of a larger cross section, since it is nonnegative there.

## 3. An oscillatory term really can cost order $L$

Use a smooth nonnegative $f_+$ equal to zero up to one and to $(1+t)^{-1}$ after two. Moving this transition from $(0,1)$ to $(1,2)$ in the amplitude proof only changes local $O(1/L)$ terms at the present normalization. By (C1), $\cos t\ge\cos\delta$ on $I_j$, and the bound on the remaining portions,
\[
     \int_{t>0} f_+(t)\cos t\,\gamma(u)\,d\mu(t,u)
       \ge \frac cL \sum_{j=1}^N\frac1j
               -\frac C{L^3}\log(2+T)-C/L
       \ge c' L .
\]
By (V13), testing away from zero and moving both derivatives to $f_+\cos t$, the left side is
\[
            \int_0^\infty f_+(t)\cos t\,(n+n_\gamma)(t)\,dt
                                          +O(1/L).
\]
Terms with positive-order derivatives on $f_+$ cost $O(1/L)$ by integrability. To remove an axial cut-off at infinity use $n_\gamma\le C n$ and $n\in L^1$ for the individual body.

In fact $\int f_+ n\le C L$. Up to $T+2$ this follows directly from $n\le C/L$. Beyond the support of $\mu$ test $n\,dt=n_\gamma''$ by cut-offs of successively longer intervals with bounded second derivative integral, giving an unweighted tail of size at most $C/L$. Therefore replacing $n_\gamma$ by $n$ costs at most $C\epsilon L$. We have proved
\[
       \Re\int_0^\infty f_+(t)e^{-it}n(t)\,dt\ge c'' L .             \tag{C2}
\]
This is the incident oscillation in the backward amplitude equation at zero, up to conjugation. For this term alone it is impossible to infer an error $g+A_-e$ with $\|g\|_\infty+\|e\|_\infty=o(1)$ uniformly over the family from the local size of $n$. Indeed $(A_-1)(0)=O(L)$, whereas the term itself has size bounded below by a fixed multiple of $L$.

This countertest concerns the attempted **separate** treatment of the incident oscillation in the comparison equation. The opposite traveling amplitude could interact with it, and the exact physical jump has not been solved for these overhangs. There is no inference that mirror equality is possible. Every parameter choice remains finite and uses a real legal geometry, but the pressure in (C1) is a comparison pressure. Neither (C1) nor (C2) is a measured physical pressure or a CB counterexample.

