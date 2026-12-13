# Exact compact double walls with a unit-plane limit throughout a slab of fixed width

## Statement

Fix \(k>0,d\in S^2\). There are strictly nested nonspherical real-analytic original solids \(A_n\Subset B_n\) and smooth angular illuminations \(I_n(0)=1\), with exactly equal nonzero complete scattered far fields at every finite index. The origin is on the upstream inner wall. In this **single fixed spatial frame**, both walls tend smoothly locally to parallel planes at \(x\cdot d=0,-\pi/k\), and their whole-wall Euclidean clearance tends to \(\pi/k\). On every fixed compact set the incident fields converge smoothly to \(p=e^{ikd\cdot x}\). The analytically continued common totals tend there to \(e^{ikd\cdot x}-e^{-ikd\cdot x}\); on the limiting common exterior \(x\cdot d<-\pi/k\) these are limits of the actual total fields. Thus the illumination calibrates the two facing wall patches and the intervening slab simultaneously. The diameter of each solid diverges. Their limiting material sides are half-spaces.

Before translating to the fixed wall point and normalizing there, the incident angular density is the same probability density \((1+\omega\cdot d)/(4\pi)\) at all indices. The only scattered term is an exact outgoing dipole about the receding center. The limit does not retain a bounded physical obstacle.

## Proof

Use \(k=1\), polar radius \(r\) about an initial origin, and \(\mu=d\cdot x/r\). Let \(j_\ell,n_\ell,h_\ell=j_\ell+i n_\ell\) be spherical Bessel, Neumann and outgoing Hankel functions. The stated probability density yields
\[
           I=j_0(r)+i\mu j_1(r).
\]
Indeed the constant density term gives \(\sin r/r\); the linear term is its directional derivative divided by \(i\). Put \(s=-i\mu h_1(r)\). This term is outgoing away from the polar center and has nonzero complete far field. The total is real and has the exact formula
\[
           U=I+s=j_0(r)+\mu n_1(r)
              =\frac{(1-\mu)r\sin r-\mu\cos r}{r^2}.                     \tag{1}
\]
For \(-1\le\mu<1\) set \(b=\mu/(1-\mu)\in[-1/2,\infty)\). For each sufficiently large integer \(n\), \(r\tan r=b\) has a unique root \(r_n(\mu)\) in \((n\pi-\pi/4,n\pi+\pi/2)\). The derivative has sign \(\operatorname{sign}(r+\sin r\cos r)>0\). At \(\mu=1\) take \(r_n(1)=n\pi+\pi/2\); the numerator of (1) has nonzero radial derivative there. The implicit function theorem also applies at \(\mu=-1\), so \(r=r_n(\mu)\) is a complete embedded real-analytic radial graph with both poles. Consecutive graphs are disjoint; their interiors give original ball-type solids enclosing the polar center. Equation (1) and exterior uniqueness give the same outgoing dipole for both true Dirichlet problems.

The graphs are nonspherical. Rotation invariance would put the center of any spherical graph on its polar axis. The radius varies with \(\mu\), so the center could not be the origin. A shifted sphere would make \(\mu\) a rational function of \(r\) on a nonempty interval by its quadratic equation. Equation (1) would then make \(\tan r=\mu/[r(1-\mu)]\) rational on that interval, impossible by meromorphic continuation and its infinitely many poles.

The radial gaps tend uniformly to \(\pi\). Indeed \(r_n=n\pi+\arctan(b/r_n)\) for \(\mu<1\), and \(|\partial_r\arctan(b/r)|=|b|/(r^2+b^2)\le1/(2r)\), uniformly in \(b\). This proves \(r_{n+1}-r_n=\pi+O(n^{-1})\), also at the pole by continuity. To obtain the Euclidean clearance, implicit differentiation gives
\[
       \frac{dr_n}{d\mu}
              =\frac{r_n}{r_n^2(1-\mu)^2+\mu}.
\]
For \(\mu\le1/2\) this is \(O(n^{-1})\), whereas for \(\mu\ge1/2\) the spherical angular gradient is bounded by \(C n\sqrt{1-\mu}/(1+n^2(1-\mu)^2)\le C\sqrt n\). In the annulus \(|r-n\pi|<10\), the defining function \(r-r_n(\hat x\cdot d)\) therefore has gradient norm \(\le1+C/n\). A point pair at minimal distance has distance \(\le\pi+O(n^{-1})\) by the radial upper bound, so its joining segment lies in that annulus for large \(n\). The defining function changes by at least \(\pi-O(n^{-1})\) between its endpoints. This proves the matching lower bound on Euclidean clearance.

Set \(a_n=r_n(-1)=n\pi+O(n^{-1})\), and translate the upstream inner-wall point to zero by evaluating the fields at \(X-a_nd\). The outer upstream point moves to \(-(r_{n+1}(-1)-a_n)d\to-\pi d\). On any fixed compact set, \(r=a_n-X\cdot d+O(n^{-1})\) and \(\mu=-1+O(n^{-2})\) in every fixed smooth norm. Using \(j_1=\sin r/r^2-\cos r/r\), the incident there is
\[
          I(X-a_nd)= \frac{i e^{-ir}}r+O(n^{-2}),\qquad
          I(-a_nd)= i(-1)^n/a_n+O(n^{-2}).
\]
Divide all fields by the second quantity, nonzero for all large \(n\). The resulting incidents converge smoothly locally to \(e^{iX\cdot d}\). Equation (1) gives on the same compact sets
\[
  \frac{U(X-a_nd)}{I(-a_nd)}\longrightarrow
                  2i\sin(X\cdot d)=e^{iX\cdot d}-e^{-iX\cdot d}.
\]
The estimates hold after any fixed differentiation by the elementary formulas away from the receding pole. To check local geometry, on the selected upstream patches the zero equations are \(|X-a_nd|=n\pi+\arctan(b(\mu)/|X-a_nd|)\) and the same equation with \(n+1\). Here \(\mu\) stays near \(-1\) on fixed patches, so \(b\) and all its derivatives stay bounded. These equations have longitudinal derivative tending to \(-1\); they and their derivatives give the asserted smooth local planes and half-space material limits. Globally the radii lie between \(n\pi-\pi/4\) and \(n\pi+\pi/2\), proving diameter divergence. Translation multiplies the angular density by a unit phase depending on \(\omega\); the final normalization gives total variation asymptotic to \(a_n\).

Dilation \(X=kx\) restores prescribed \(k\), with the far patterns divided by \(k\) in the \(e^{ikr}/(4\pi r)\) convention. At every finite stage the normalized incident law remains an ordinary smooth density. The nondecaying reflected plane arises only in the common local limit as the finite material closes at diverging lateral distance.
