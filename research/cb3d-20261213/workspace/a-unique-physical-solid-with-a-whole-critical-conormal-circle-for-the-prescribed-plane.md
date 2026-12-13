# A complete circle of critical wall points on a uniquely determined single-plane obstacle

## Statement

For every preassigned \(k>0,\ d\in S^2\) there is a genuine smooth bounded three-dimensional sound-soft material \(B\) of revolution about \(d\), diffeomorphic to a solid torus, with connected smooth one-sided full wall and connected own exterior. Its true total \(U_B=e^{ikd\cdot x}+s_B\) has vanishing normal derivative along an entire circle on an open spherical portion of its wall. At every point of that circle the meridional derivative of this complex conormal is nonzero. In particular the total and its whole gradient vanish all around the circle, with a nonzero mixed normal-meridional second derivative. For every constant phase except the single exceptional line of phases modulo \(\pi\), the corresponding real quadrature has a second analytic nodal surface germ crossing the spherical wall orthogonally along the complete circle. Agreement of these second germs for independent phases is not assumed.

At this same frequency and direction the full complex FF4 of \(B\) uniquely determines it against **all** original smooth CB competitors of any size or topology, allowing bounded components of the joint fluid. One can arrange \(B\subset B_{(4/5)/k}(0)\) and
\[
                 \sup_{k|x|\ge2}|s_B(x)|<1.                           \tag{1}
\]
Thus the wall condition at a full circle that an exposed transverse crossing would require can occur for the actual prescribed plane on a single-realizer obstacle.

## Proof

We first keep the comparison sphere of radius one and vary the dimensionless wave number \(t\) in \(I=[18/25,39/50]\). Rotate the axis to \(d\). Let \(N,S\) be its two poles and \(y\) a point of its equator, of polar angle \(\vartheta=\pi/2\). Let \(g_t\) be the outer radial derivative of the genuine solid ball total for the plane \(e^{itd\cdot x}\). We will use a shell with two polar windows and evaluate the field on its *inward* equatorial face.

### Relative phases of the two polar illuminations

On \(I\), \(g_t(S)\ne0\) and \(z(t)=g_t(N)/g_t(S)\) satisfies
\[
 -\tfrac12<\Re z(t)<-\tfrac3{10},\qquad
 \Im z(18/25)>\tfrac3{100},\quad \Im z(39/50)<-\tfrac4{100}.         \tag{2}
\]
Here is an exact certificate. The Wronskian \(j_\ell y_\ell'-j_\ell'y_\ell=1/t^2\) in the spherical expansion gives a common factor \(e^{-it}\) times the two absolutely convergent sums
\[
 S_\pm=\sum_{\ell=0}^\infty (2\ell+1)i^\ell(\pm1)^\ell/H_\ell,
 \quad H_0=1,\quad H_1=t^{-1}-i,\quad
 H_{\ell+1}=(2\ell+1)H_\ell/t-H_{\ell-1}.
\]
Indeed \(H_\ell=it e^{-it}h_\ell^{(1)}(t)\). The supplied exact rational interval calculation encloses the terms \(0\le\ell\le13\) on sixty intervals of length \(1/1000\), and separately at the two endpoints. On every interval it establishes \(\Re H_{14}>10^{13}\), \(\Re H_{15}>2\Re H_{14}\) uniformly (using the upper bound for the right side). Because \((2\ell+1)/t>3\) thereafter, the real parts at least double at every further step. The full truncation error in either sum is at most \((4\cdot14+6)/10^{13}\), by the geometric bound for the terms \(2\ell+1\). The complex reciprocals use a strictly positive interval lower bound for the squared modulus including for \(S_-\). All operations and the output inequalities (2) are reproduced in certify_opposite_polar_pressures.py, appended below. No floating-point zero or assumption of a simple crossing is used. The Wronskian and the spherical Hankel formulas are also recorded in [DLMF §§10.49–10.50](https://dlmf.nist.gov/10.50).

### Pressure inside the two windows

In the unit ball at \(t\in I\) the homogeneous Dirichlet eigenvalue gap is uniform, because the first eigenvalue is \(\pi^2\). Denote its Poisson kernel by \(P_t(x,p)\), so the free interior solution for smooth boundary data \(v\) is \(\int P_t(x,p)v(p)\,dS(p)\). Write \(K_t(y,p)=\partial_{\nu_y}P_t(y,p)\) off the boundary diagonal, with radial outward normal. Then
\[
  K_t(y,N)=K_t(y,S)\ne0,\qquad
  \partial_\vartheta K_t(y,N)=-\partial_\vartheta K_t(y,S)\ne0 .     \tag{3}
\]
The kernel is smooth off the diagonal and depends smoothly on \(t\). For completeness, \(P_t(x,N)>0\) in the ball, by the positive Dirichlet Green function below the first eigenvalue and the boundary point lemma at the boundary pole in its second variable. At a different boundary point its normal derivative is strictly negative by the same lemma. Reflection gives the first equality. In the northern half-ball \(H=P_t(\cdot,N)-P_t(\cdot,S)\) is strictly positive. Indeed its Green function is the Dirichlet ball Green function minus its reflected source; the positive Poisson kernel of the half-ball at \(N\) is its derivative in that source, giving just this difference. The reflection in the equatorial plane preserves the operator and the spherical face. Equivalently use positive approximations of the point datum in the northern half-ball. The plane and the spherical wall both have zero trace for \(H\) near their orthogonal intersection.

This axisymmetric field is analytic near the equator up to and through the sphere by analytic elliptic boundary regularity with zero Dirichlet data, away from both poles. In cylindrical meridian coordinates near \(y\) the equation is elliptic with Euclidean Laplacian principal part and smooth lower-order terms (the cylindrical radius is nonzero). The first nonzero homogeneous Taylor term is a nonzero harmonic polynomial in the two meridian variables, vanishes on the two perpendicular tangent rays, and is nonnegative inside their quadrant. It has degree exactly two: a nonconstant homogeneous harmonic polynomial vanishing on both rays is a multiple of \(r^m\sin(m\theta)\) for positive even \(m\) in suitable orthonormal axes, and every \(m\ge4\) changes sign in the quadrant. A constant term is excluded by zero trace. The linear or constant case also cannot vanish on two perpendicular directions without vanishing identically. Thus the mixed derivative normal to the two walls is nonzero, yielding the second assertion in (3) by reflection. Compactness of \(I\) makes the nonzero absolute lower bounds in (3) uniform.

Remove open geodesic disks of radii \(\epsilon,\ \epsilon\lambda^{1/3}\) about \(N,S\) from the unit sphere, with \(1/5\le\lambda\le7/10\). The remaining connected screen has connected fluid. For its physical total the Dirichlet trace \(w\) on the sphere is supported on the two openings, and the interior field is exactly the interior Poisson extension of \(w\). In the common radial normal the interface equation on the disks is
\[
     (N^{\rm int}_t-N^{\rm ext,+}_t)w=g_t .
\]
The restricted trace has zero extension in \(H^{1/2}\), and the equality is in the weak disk pairing. The two-window rescaling in the appended proof applies with the empty interior core and no eigenmode. In this case the interior Poisson map is the ordinary resolvent of the ball with no pole; the proof of the disk inverse is entirely on the outer wall and needs no core. Its principal symbol is \(2|\xi|\). In particular for every smooth test \(v\)
\[
 \epsilon^{-3}\int v w\,dS \longrightarrow
      c_*\big(v(N)g_t(N)+\lambda v(S)g_t(S)\big),\qquad c_*>0,       \tag{4}
\]
with \(\|w\|_{H^{1/2}}=O(\epsilon^{3/2})\), \(\|w\|_{L^1}=O(\epsilon^3)\). All these statements hold uniformly on \(I\) and the indicated compact \(\lambda\) interval and for tests in compact smooth families. Indeed along convergent parameter sequences the lower-order operators and elliptic bounds remain bounded, the two disk radii divided by \(\epsilon\) stay uniformly positive, and the rescaled equations on their individual unit disks have the same unique limits from the appended proof. The input functions \(g_t\) converge smoothly. The compact-parameter conclusion follows by the subsequence criterion.

Let \(q_\epsilon\) be the outward radial derivative of the interior field on an equatorial arc of the unit sphere. Apply (4) to \(K_t(y,\cdot)\) and its meridional derivative, multiplying by a cutoff equal to one on both polar caps and supported away from the equatorial arc. The exact Poisson expression for \(q_\epsilon\) uses precisely those tests. Write \(K=K_t(y,N),\ K'=\partial_\vartheta K_t(y,N)\). At the equator one obtains the uniform limits
\[
 \epsilon^{-3}q_\epsilon=c_*K\,(g_t(N)+\lambda g_t(S))+o(1),\qquad
 \epsilon^{-3}\partial_\vartheta q_\epsilon
       =c_*K'\,(g_t(N)-\lambda g_t(S))+o(1).                         \tag{5}
\]
In the exterior, the trace \(w\to0\) gives convergence to the true solid-ball total in every local free exterior smooth norm, uniformly in these parameters.

### Finite smooth materials and an exact complete critical circle

At each fixed \(\epsilon\), thicken the connected annular screen into a shell of width tending to zero, symmetric about the axis and rounded at its two rims. For instance use parallel concentric faces at \(1-\delta,1+\delta\) outside small collars of the rims and round in the meridian plane inside \(O(\delta)\) of each edge, with a smooth fixed rounding profile and monotone smooth transitions. The equatorial faces remain exactly spherical and both polar openings remain open. The solid is diffeomorphic to a solid torus: it is a rounded thickening of an annulus. It has one complete connected smooth wall, one connected material and a connected own exterior. Smooth rim transport gives continuous dependence on \(\lambda\) over the chosen compact interval. Take \(\delta\) small enough that \(t(1+\delta)<4/5\) uniformly.

For \(\delta\to0\) at fixed \(\epsilon\), the corresponding hard spaces converge in the Mosco sense to the closed screen space. One can include the screen mid-surface away from vanishing rim collars throughout the construction. Weakly bounded hard tests have zero trace on each compact interior subpatch of this surface; the two smooth rims are Newtonian polar by logarithmic tube cutoffs. Density of smooth tests missing the compact screen gives strong recovery by geometric confinement. Along any convergent sequence of \(\lambda\)'s, smooth diffeomorphisms between the nearby rims fix the equator and reduce to the same argument. On an enclosing sphere the outgoing Dirichlet-to-Neumann formulation has a Gårding bound with compact error, and its limiting homogeneous equation has only zero solution by connectedness, Rellich and continuation. Normalization and the recovery tests therefore bound all physical solutions at this fixed \(\epsilon\), and identify their weak \(H^1\) and strong \(L^2\) limits with the screen solution. Testing against the total minus a strong recovery sequence gives strong local \(H^1\) convergence. This argument also works as \(t,\lambda\) tend to any limiting point of the parameter rectangle. Interior elliptic boundary estimates upgrade convergence on the inward equatorial face, parametrized by its polar angle, to smooth convergence of radial derivatives and their meridian derivatives: flatten the concentric faces by smooth maps tending to identity in a fixed equatorial chart, use zero Dirichlet data there, the uniform local \(H^1\) bounds and successively smaller charts. Consequently these convergences are uniform on the compact parameter rectangle. The common free outer collar similarly gives smooth convergence there.

Let \(q_{\epsilon,\delta}\) be radial pressure on the true inner face. The outward material normal on this face has the opposite sign, which leaves its zero and first tangential nonvanishing unchanged. Normalize \(q_{\epsilon,\delta}\) by the nowhere-zero complex number \(\epsilon^3 c_* K g_t(S)\). By first taking small \(\epsilon\), and then small positive \(\delta\) at fixed \(\epsilon\), the resulting continuous map on the rectangle is uniformly as close as desired to \(z(t)+\lambda\). By (2), the real part has opposite strict signs on \(\lambda=1/5\) and \(\lambda=7/10\), and the imaginary part has opposite strict signs on the two \(t\)-ends. The intermediate value theorem in two dimensions (Poincaré–Miranda, equivalently degree on this rectangle) gives a zero of the **actual** complex pressure. The derivative in (5) remains nonzero there: at a root, \(z(t)+\lambda=o(1)\) while \(\lambda\ge1/5\), so \(z(t)-\lambda\) stays away from zero. Use the uniform lower bounds for \(K'\) and \(g_t(S)\) and the stated convergence also for \(\partial_\vartheta q_{\epsilon,\delta}\). These statements hold at every such zero for sufficiently small widths in this order. Rotational symmetry of the body and of the true plane makes the whole equatorial circle on the same true inward face a critical circle.

On its open spherical face the actual total admits an analytic local continuation through the wall. Divide it by \(r-(1-\delta)\); its quotient is analytic and has boundary value \(q_{\epsilon,\delta}\). At a pressure zero, the radial derivative of the quotient is zero because \(\partial_r^2 U_B=-2\partial_r U_B/r\) on the zero spherical face. Its meridional derivative is nonzero by (5). For a real quadrature with nonzero meridional derivative the implicit function theorem gives its unique second surface germ, of revolution about the axis, with normal tangent to the spherical face there. The two surfaces meet orthogonally. Compactness and rotation give the germ along the full circle.

### Global uniqueness against unrestricted original competitors

We give explicit control of the scattering away from the small reference ball. Temporarily measure distances in units \(1/k\) so that the reference radius is \(t\le4/5\), the comparison wave number is one, and \(r\) below is dimensionless. For the sound-soft ball the absolute scattered amplitude at \(r\ge2\) is bounded above by
\[
 \sum_{\ell\ge0}(2\ell+1)\frac{|j_\ell(t)|}{|h_\ell^{(1)}(t)|}
                          |h_\ell^{(1)}(r)|.
\]
Here \(|P_\ell|\le1\) on the real sphere. For \(\ell\ge1\), the same recurrence as above and \(0<t<1\) give
\(\Re H_\ell\ge 2^{\ell-1}(\ell-1)!/t^\ell\): the real parts start increasing, and the next real part is at least \(2\ell/t\) times the current one for \(\ell\ge1\). Also \(|j_\ell(t)|\le t^\ell/(2\ell+1)!!\) by the alternating series. For \(r\ge2\) use the finite spherical Hankel polynomial with coefficients \(A_{\ell m}=(\ell+m)!/(2^m m!(\ell-m)!)\) and \(|e^{ir}|=1\). Since \(A_{\ell,\ell-j}/A_{\ell,\ell}\le1/j!\), bounding each inverse power at \(r=2\) gives
\[
 |h_\ell^{(1)}(r)|\le (2\ell-1)!!\, e^2 /2^{\ell+1}.
\]
The monopole contributes at most \(t/2\). For degree one use \(|h_1^{(1)}(r)|\le1/2+1/4\) and \(1/|h_1^{(1)}(t)|\le t^2\), obtaining at most \(3t^3/4\). The sum at degrees \(\ell\ge2\) is bounded above by \(e^2 t^3(\exp(t^2/4)-1)/4\) by the preceding factorial bounds. Since \(e^2<8\) and \(\exp(4/25)-1<1/5\), the total is at most \(618/625<1\).

The exterior fields of the two-window screens and the thin smooth bodies tend to the respective ball fields on a common free sphere, for instance radius \(3/2\) in the earlier unit-radius coordinates, with both Cauchy traces. This follows in the first limit from the exterior Poisson map of the small trace, and in the second from the uniform strong convergence and exterior elliptic estimates. The outgoing Green representation from that sphere gives uniform convergence of scattered differences on the **entire** region \(t|x|\ge2\) in the unit-radius coordinates, since the kernel and its first derivatives there are uniformly bounded for \(t\in I\), at a fixed separation from the integration sphere. Take the parameters sufficiently small, uniformly before the exact zero is selected, to retain the strict inequality (1).

Return to the original prescribed \(k\) by multiplying all unit-radius coordinates of the chosen true body by \(t/k\). The coefficient-one incident field and the Dirichlet, radiation, critical-circle and nonzero derivative properties transform exactly. For any original competitor \(A\) with the same complete FF4, both totals equal on the unbounded common fluid by Rellich. If \(A\) had a farthest point of radius at least \(2/k\), approach that wall point along its outward radial ray from infinity. The ray is free of both bodies and the true \(B\)-field cannot vanish at its endpoint by (1), whereas the true \(A\)-total has zero wall trace. Thus both candidates lie in the ball of radius \(2/k\). Distinct original bodies in such a housing would have a nonempty bounded component of either own exterior minus the closure of the unbounded common exterior; to see existence, take an interior point of one material lying in the other's fluid, interchanging labels if needed. Smooth one-sided distinct solids have such an open difference. This chamber lies in the housing. The corresponding matched total restricts to a nontrivial Dirichlet \(k^2\)-eigenfunction there. Indeed its traces vanish on its own wall and on the exposed common exterior boundary of the other wall, by equality on the unbounded common fluid. Truncation of each real quadrature away from zero gives compactly supported \(H^1\) approximants on the chamber, proving the zero-trace assertion at arbitrary seams. At least one quadrature is nonzero there by continuation in the connected own exterior and the incident wave at infinity. Zero extension to the housing contradicts its first Dirichlet eigenvalue \((\pi k/2)^2>k^2\). This argument uses no prior restriction on the location of a competitor or on hidden joint fluid.

