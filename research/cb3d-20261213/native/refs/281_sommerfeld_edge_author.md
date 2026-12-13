# The Sommerfeld half-plane has vortex lines and no additional Dirichlet surface

Let the straight sound-soft screen be \(K=\{(x,y,z):x\ge0,\ y=0\}\), with edge in the \(z\)-direction. Illuminate it by the unit normal plane \(e^{-iky}\), with fixed \(k>0\). Every zero of the exact Sommerfeld field in \(\mathbb R^3\setminus K\) lies on a line parallel to the edge. In the perpendicular cross-section these points are locally finite and the real differential of the complex field has rank two at every one. All are in the reflected-light quadrant \(x>0,\ y>0\). For each integer \(N\ge1\), infinitely many of these points approach the geometrical-optics level \(y=N\pi/k\) as \(x\to+\infty\).

The same regular-zero conclusion, with the appropriate reflection sector, holds for every non-grazing planar incidence. A compactness criterion below transfers the exclusion of any second zero face to original bounded smooth three-dimensional obstacles. Even arbitrarily small or thin visible competitor patches are excluded on a fixed compact set off the limiting screen.

## Exact zero set

Use \(x=r\cos\theta,\ y=r\sin\theta,\ 0<\theta<2\pi\). For incident \(e^{-ikr\cos(\theta-\alpha)}\), \(0<\alpha<\pi\), put
\[
 a=\sqrt{2kr}\cos((\theta-\alpha)/2),\qquad
 b=\sqrt{2kr}\cos((\theta+\alpha)/2).
\]
Let \(C=\sqrt{\pi}e^{i\pi/4}\), \(R=|C|=\sqrt\pi\), and
\[
       G(t)=e^{-it^2}\int_{-\infty}^{t}e^{iv^2}\,dv .
\]
The integral on the real line uses its Fresnel value. The exact sound-soft Sommerfeld field is
\[
               U(r,\theta)=C^{-1}e^{ikr}\,[G(a)-G(b)].                       \tag{1}
\]
Indeed the two Fresnel factors multiply the incident and reflected phase respectively, and \(a^2=kr(1+\cos(\theta-\alpha))\) with the analogous formula for \(b\). This normalization gives the unit incident coefficient and zero trace on both faces of the screen. The exact formula in this orientation is given in [A. V. Shanin, *A generalization of the separation of variables method for some 2D diffraction problems*, equation 4.1](https://acoustics.phys.msu.ru/teachers/shanin_files/~shanin/papers/sepvar.pdf).

The change of real coordinates from the slit plane to \(\{a>b\}\) is a diffeomorphism. The quantities \(\sqrt{2kr}\cos(\theta/2)\) and \(\sqrt{2kr}\sin(\theta/2)>0\) are parabolic coordinates, and the final linear transformation has nonzero determinant for the stated \(\alpha\). The relation
\[
 G'(t)=1-2itG(t)
\]
makes the transversality calculation at any double value \(G(a)=G(b)=w\) explicit:
\[
                 \Im\big(\overline{G'(b)}G'(a)\big)=-2(a-b)\Re w.             \tag{2}
\]
We show that no double value is on the imaginary axis.

For \(t\ge0\) set \(h(t)=G(-t)=X(t)+iY(t)\). Then \(h(0)=C/2\) and \(G(t)=C e^{-it^2}-h(t)\). For \(t>0\) rotate the contour in \(\int_0^\infty e^{iv^2+2itv}\,dv\) to the positive imaginary axis. Its circular arc has integrand modulus \(e^{-L^2\sin(2\phi)-2tL\sin\phi}\); the arc near zero contributes \(O(1/L)\), and the half nearer \(\pi/2\) is exponentially small by \(t>0\). Thus
\[
       X(t)=\int_0^\infty e^{-2ts}\sin(s^2)\,ds>0,\qquad
       Y(t)=\int_0^\infty e^{-2ts}\cos(s^2)\,ds\le\frac1{2t}.                \tag{3}
\]
For positivity substitute \(u=s^2\) and pair successive opposite half-periods of \(\sin u\) against the strictly decreasing weight \(e^{-2t\sqrt u}/(2\sqrt u)\). The same integral representation shows \(h(t)\to0\). The differential equation for \(h\) gives
\[
 (|h|^2)'=-2X,\qquad Y'=-2tX,\qquad X'=-1+2tY .
\]
Consequently \(Y(t)>0\), \(-1\le X'(t)\le0\), and \(|h(t)|\) decreases strictly from \(R/2\) to zero. The negative half of \(G\) is injective and for \(t>0\), \(|G(t)|\ge R-|h(t)|>R/2\). Every double value with \(a>b\) must have \(a>b>0\), precisely in \(0<\theta<\pi-\alpha\).

For \(0\le t\le\sqrt{\pi/2}\),
\(\Re G(t)=R\cos(\pi/4-t^2)-X(t)\ge R/\sqrt2-R/2>0\). At a subsequent crossing of the imaginary axis a possible ordinate must be one of
\[
                   v_\pm(t)=-Y(t)\pm\sqrt{R^2-X(t)^2}.
\]
The two signs give opposite signs of ordinate since \(|h|<R\). Both functions are strictly increasing on \(t>\sqrt{\pi/2}\). Their derivatives are bounded below by
\[
          X(t)\left(2t-\frac{1}{\sqrt{R^2-X(t)^2}}\right)>0
\]
using (3) and \(0<X\le R/2\). An imaginary-axis value cannot occur at two different real parameters. Now (2) gives rank two at every offscreen zero. The inverse function theorem and closedness of the zero set give local finiteness in the open slit plane. In three dimensions (1) is constant along the edge direction. More generally a nonzero transverse wavenumber and an edgewise carrier \(e^{i\eta z}\), with transverse wavenumber \(\sqrt{k^2-\eta^2}\), preserve its zero lines and their rank.

At the forward grazing angular limit \(\alpha=\pi\), \(a=-b=\sqrt{2kr}\sin(\theta/2)>0\). The difference in (1) is \(2e^{-ia^2}\int_0^a e^{it^2}\,dt\), which has no offscreen zero. The imaginary part of the integral is positive by pairing opposite half-periods after substituting \(u=t^2\), also stopping within an incomplete last half-period. At the other endpoint \(\alpha=0\), the two terms of (1) coincide and the fixed-position angular limit is zero. The original-bounded-obstacle criterion below uses normal incidence.

## Genuine zeros close to the standing-wave planes

For \(t\to+\infty\), integration by parts in the Fresnel tail gives
\[
 h(t)=\frac{i}{2t}+\frac1{4t^3}+O(t^{-5}),\qquad
 h'(t)=-\frac{i}{2t^2}+O(t^{-4}).
\]
For the first estimate apply integration by parts to \(\int_t^\infty e^{iu^2}du\) with \((e^{iu^2})'=2iu e^{iu^2}\); one further integration bounds the oscillatory remainder of order \(t^{-5}\). The derivative estimate then follows from \(h'=-1-2it h\).

For a large real parameter \(s\), temporarily interpolating between integer turns, define
\[
 t_s(\phi)=\sqrt{2\pi s+\pi/4-\phi},\qquad
 z_s(\phi)=R e^{i\phi}-h(t_s(\phi)).
\]
For integer \(s\) this is \(G(t_s(\phi))\). Use fixed angular intervals enlarged slightly around \([-\pi/4,\pi/4]\) and \([3\pi/4,5\pi/4]\). There \(\partial_\phi\arg z_s=1+O(t_s^{-1})\) for a consistent lift and \(\arg z_s=\phi+O(t_s^{-1})\). Write \(\rho_s(\psi)=|z_s(\phi_s(\psi))|\) after inverting \(\psi=\arg z_s\). At fixed \(\phi\),
\[
 \partial_s z_s=\frac{i\pi}{2t_s^3}+O(t_s^{-5}),\qquad
 \partial_\phi z_s=iR e^{i\phi}+O(t_s^{-3}).
\]
Hence \(\partial_s\phi_s|_\psi=O(t_s^{-3})\), while \(\partial_\phi |z_s|=O(t_s^{-1})\). Taking a radial derivative at fixed polar angle yields, uniformly on the two closed test intervals,
\[
       \partial_s\rho_s(\psi)
           =\frac{\pi\sin\psi}{2(2\pi s)^{3/2}}+O(s^{-2}).                    \tag{4}
\]
Fix \(N\ge1\). For sufficiently large integers \(m\), \(\rho_{m+N}-\rho_m\) has opposite signs at the two endpoints of each test interval, by (4). A common radius occurs inside each. Their actual angles have respectively positive and negative real direction, yielding distinct intersections with \(a=t_{m+N}(\phi_{m+N})>b=t_m(\phi_m)>0\). At the same polar angle \(\phi_{m+N}-\phi_m=O_N(m^{-3/2})\), so \(a^2-b^2=2\pi N+O_N(m^{-3/2})\). The \(b\) values in either selected interval for successive integers eventually lie in disjoint parameter ranges. At normal incidence \(\alpha=\pi/2\) the coordinate identities are \(kx=ab,\ 2ky=a^2-b^2\). Thus both sequences have
\[
                 kx\longrightarrow+\infty,\qquad
                 ky=\pi N+O_N(m^{-3/2}).
\]
Isolated vortices persist arbitrarily far into the region where geometrical optics predicts an entire standing-wave plane.

## A criterion for original closed smooth obstacles near a straight edge

Let \(A_j\) be original bounded three-dimensional CB obstacles at the same given \(k,d\). Choose observation centers \(c_j\) and orthogonal frames \(P_j\) with \(P_j^Td\to-e_y\). Use \(X=kP_j^T(x-c_j)\) and set \(u_j(X)=e^{-ikd\cdot c_j}U_{A_j}(x)\), extended by zero inside its transformed material. The incident becomes \(e^{i(P_j^Td)\cdot X}\) with exact unit coefficient. Write \(K\) for the dimensionless screen above, and \(U_*\) for (1) at \(k=1,\alpha=\pi/2\). Suppose every compact subset of \(\mathbb R^3\setminus K\) eventually lies in the transformed own fluid and \(u_j\to U_*\) in \(C^1_{\rm loc}\) there.

For every compact \(M\Subset\mathbb R^3\setminus K\), all large \(j\) have **no exposed wall point of any distinct matching \(B_j\) in \(M\)**, in these coordinates. Exposed here means a true \(B_j\)-wall point on the boundary of the unbounded joint fluid. At every point of \(M\) where \(U_*\ne0\), convergence keeps \(u_j\) nonzero nearby. At every zero of \(U_*\) its real differential has rank two by (2), a condition persisting in a fixed neighborhood for large \(j\). Such a map cannot vanish on an open smooth surface. A finite covering treats the compact set, including neighborhoods of all its vortex lines. If an exposed \(B_j\)-wall point were present, the \(A_j\)-fluid contains a ball about it, and the smooth \(B_j\)-fluid half there lies in the unbounded joint fluid after shrinking. Rellich equality and the true Dirichlet trace would give a full local \(B_j\)-wall patch of zeros of \(u_j\). This contradiction uses no positive lower bound on the patch area, curvature radius or limiting extent.

In particular, if a proposed sequence has a visibly closing second wall at some \(|X_j|\le L\), \(\operatorname{dist}(X_j,K)\ge\delta>0\), with fixed \(L,\delta\), it cannot match for arbitrarily large \(j\) under this edge limit.

Here is a sufficient version of the convergence hypotheses expressed in terms of the original physical fields and elementary incident/reflected plane waves. It allows weak control of the traces and specifies the incoming radiation permitted from distant ends of a finite mirror. Use transverse polar variables \(r,\theta\) in \(X\), and let
\[
 U_{\rm GO}
  =e^{-ir\cos(\theta-\pi/2)}{\bf1}_{\cos((\theta-\pi/2)/2)>0}
   -e^{-ir\cos(\theta+\pi/2)}{\bf1}_{\cos((\theta+\pi/2)/2)>0}.
\]
The two angular boundaries have measure zero in the radial estimates. In addition to eventual inclusion of compact sets off \(K\) in the own fluid, assume the following.

* On each fixed ball the zero-extended \(u_j\) are bounded in \(H^1\). Their Dirichlet traces on each relatively compact interior patch of the plane screen converge weakly to zero in \(L^2\), and \(\partial_z u_j\to0\) in distributions on \(\mathbb R^3\). The trace condition holds, for example, when each such patch is eventually contained in the closed material.
* In dimensionless units assume
\[
 \lim_{L\to\infty}\limsup_{j\to\infty}
 \int_{-1}^{1}\int_L^{L+1}\int_0^{2\pi}
      r\,\big|(\partial_r-i)(u_j-U_{\rm GO})\big|^2\,d\theta\,dr\,dz=0.         \tag{5}
\]
Only radial derivatives of the explicit piecewise planes are used here.

For completeness, (1) satisfies (5) itself. For each single signed beam in (1), put \(t=a\) or \(b\). After subtracting the geometrical beam, its value is \(C^{-1}e^{ir}[-\operatorname{sign}(t)h(|t|)]\) off the angular transition. The radial derivative minus \(i\) times the beam difference is bounded by \(C_1|t|/(r(1+t^2))\), by the displayed tail derivative and \(\partial_rt=t/(2r)\). Its squared norm on a unit shell with polar area weight is consequently \(O(1/L)\). At the edge (1) is \(O(\sqrt r)\) with first derivatives \(O(r^{-1/2})\), by its analytic expansion in the two parabolic coordinates. It is locally \(H^1\) across the slit when both equal Dirichlet traces are used.

Any subsequence has a further weak \(H^1_{\rm loc}\) limit, independent of \(z\), with zero traces on the two faces and the two-dimensional Helmholtz equation off the slit. Interior Helmholtz estimates and compactness upgrade convergence to \(C^1\) on smaller compact sets off \(K\). Weak lower semicontinuity on each fixed annulus passes (5) to the limit. Its difference \(w\) from (1) therefore obeys the homogeneous version of (5). In the polar slit plane, project \(w\) onto \(\sin(m\theta/2)\), \(m=1,2,\ldots\). Testing the weak equation on annuli in polar coordinates and the zero face traces give the radial Bessel equation of order \(m/2\). Local \(H^1\) at \(r=0\) eliminates its singular second solution. The projected radial function is \(c_mJ_{m/2}(r)\). The shell condition for \(w\) applies to each projection by Cauchy–Schwarz. For any fixed real \(\nu=m/2\), \(J'_\nu(r)-iJ_\nu(r)\) has leading term \(-i\sqrt{2/(\pi r)}\exp(-i(r-\nu\pi/2-\pi/4))\), with remainder \(O(r^{-3/2})\). Its squared norm with weight \(r\) on a unit shell tends to \(2/\pi\). Hence every \(c_m=0\), and the complete sine basis gives \(w=0\). All subsequential limits agree with \(U_*\), proving the required convergence. [NIST DLMF, Bessel and derivative asymptotics, §10.17](https://dlmf.nist.gov/10.17).

The earlier planar-edge-hidden-gap.md treats a second face sharing an edge of a compact planar support. Here the exact unbounded straight-edge model excludes **all** offscreen visible wall patches on compact edge-scale sets and identifies genuine vortex lines close to every parallel optical level. A bounded mirror's shape convergence alone does not control its incoming local field or assert (5). Construction in which the closing wall retreats beyond every fixed edge window, becomes hidden, or has a different local illumination remains open.

