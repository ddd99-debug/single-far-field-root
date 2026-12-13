# Shape-independent high azimuths of a single plane-wave measurement

## Statement

Let \(D\) be a bounded connected smooth sound-soft solid in \(\mathbb R^3\) with connected complete one-sided boundary and connected exterior, invariant under rotations about a line \(\ell\). Choose an origin on the line and assume \(\bar D\subset B_R\) about this origin. Use FF4, so that \(s=e^{ikr}F(\hat x)/(4\pi r)+O(r^{-2})\). Translate the coordinates and divide the total field by the known constant incident phase at the new origin. The centered incident field is \(p=e^{ikd\cdot x}\). Let \(f_{nm}\) be the coefficients of the centered, phase-normalized \(F\) in orthonormal spherical harmonics with this axis. With \(k>0\) and \(R>0\) fixed there exist \(M,C,A,L\) depending only on \(k,R\) such that
\[
 |f_{nm}|\le C\frac{A^nL^{|m|}}{(2n+1)!!\,|m|!},\qquad n\ge |m|\ge M .                 \tag{1}
\]
All incident directions and all such shapes obey the same bound.

For fixed \(\ell,R,k,d\) with \(d\) nonparallel to \(\ell\), suppose the full columns of a sequence of these materials converge in distributions on the real sphere and that the limit is the column of an original smooth CB body. This body is a solid of revolution about \(\ell\) and is the unique original CB realizer, including among competitors without a prescribed symmetry or housing. This part uses the measured factorial symmetry theorem reproduced after the proof in the verification packet.

If \(d\perp\ell\), one sufficiently high positive azimuth \(m\), chosen just from \(k,R\), already determines the entire material within the stated axisymmetric housed class. More precisely, in cylindrical coordinates \((\rho,\phi,z)\), multiply the \(m\)-th angular projection of the centered total field by \(i^{-m}\exp(im\phi_d-im\phi)\), where \(\phi_d\) is the incident azimuth. The real part of the resulting scalar is strictly positive throughout \(B_{12R}\setminus(\bar D\cup\ell)\), and extends continuously to zero at its physical wall. The data for this last identification consist of the one complex observer azimuthal projection of the specified incident plane's far pattern. The full pattern is required in the preceding assertion concerning arbitrary competitors.

## Proof

Write \(b=2R,\ a=3R,\ S=12R,\ t=k|d_\perp|\) and \(\zeta=k d_z\). Fix \(m>0\) and remove the harmless constant \(i^m e^{-im\phi_d}\). Rotation covariance of the exterior Dirichlet problem and the Fourier expansion of the one physical plane give
\[
 p_m=e^{im\phi}J_m(t\rho)e^{i\zeta z},\qquad U_m=p_m+s_m.
\]
If \(t=0\), all nonzero projections vanish. Negative azimuths obey the same estimates by the formula for \(J_{-m}\) and a reversed azimuth. No second incident field has to be measured.

On \(B_a\setminus\bar D\) the outgoing exterior sphere Dirichlet-to-Neumann map \(T\) has multipliers \(k h_n^{(1)\prime}(ka)/h_n^{(1)}(ka)\). Their real parts are negative for \(n\) sufficiently large, since the multiplier is \(-(n+1)/a+O(1)\) at fixed argument. This follows from the fixed-argument large-order spherical Hankel asymptotic and the derivative recurrence \(h_n'=h_{n-1}-(n+1)h_n/x\). All frequencies in sector \(m\) have degree \(n\ge m\). For a wall-zero sector function \(v\), the angular gradient alone gives
\[
 \int |\nabla v|^2\ge m^2 a^{-2}\int |v|^2.
\]
Consequently, for all sufficiently large \(m\), the real part of
\[
 {\cal A}(u,v)=\int(\nabla u\cdot\nabla\bar v-k^2u\bar v)-\langle T u,v\rangle_{\partial B_a}
\]
controls \(\|v\|_{H^1}^2\) when \(u=v\), with a constant depending only on \(a,k\). Take a fixed radial smooth cutoff \(\chi\) equal to one on \(B_R\) and supported in \(B_b\). The function \(w=s_m+\chi p_m\) has zero wall trace and satisfies \({\cal A}(w,v)={\cal A}(\chi p_m,v)\). The right-hand side is bounded by \(C\|p_m\|_{H^1(B_b)}\|v\|_{H^1}\), since the lift vanishes near the outer sphere.

The power series for \(e^{im\phi}J_m(t\rho)\) starts with \((t/2)^m(x+iy)^m/m!\). The remaining series after that factor is removed has terms \((-t^2\rho^2/4)^j m!/[j!(m+j)!]\). That series and its first Cartesian derivatives are bounded on \(B_b\) uniformly in \(m\) and \(0\le t\le k\), by the exponential series there. Differentiating the leading polynomial costs at most \(m/b\) in its supremum estimate on the ball. Coercivity and the fixed collar trace estimate now give
\[
 \|s_m\|_{H^1(B_a\setminus\bar D)}
       +\|s_m(a,\cdot)\|_{L^2(S^2)}
        \le C(m+1)(tb/2)^m/m!.                                        \tag{2}
\]
No norm of a wall conormal occurs.

Let \(c_{nm}\) be the spherical coefficients of \(s_m(a,\cdot)\). Each has the bound on the right of (2). At radius \(s>a\) its coefficient is \(c_{nm}h_n^{(1)}(ks)/h_n^{(1)}(ka)\). The far coefficient has modulus \((4\pi/k)|c_{nm}|/|h_n^{(1)}(ka)|\). At fixed positive \(x\), \( |h_n^{(1)}(x)|\sim(2n-1)!!/x^{n+1}\). Thus \(1/|h_n^{(1)}(ka)|\le C(2n+1)(ka)^{n+1}/(2n+1)!!\). Absorbing fixed polynomial factors in a larger exponential proves (1). The same asymptotic at the two fixed arguments gives
\[
 |h_n^{(1)}(kS)/h_n^{(1)}(ka)|\le C(a/S)^{n+1}.                       \tag{3}
\]
The constants in these formulas depend only on the specified radii and \(k\). The large-order formulas used here also follow from the half-integer cylinder functions in [NIST DLMF, section 10.19(i)](https://dlmf.nist.gov/10.19#i).

Each spherical coefficient passes to the limit under distributional convergence. At the finitely many azimuth orders \(|m|<M\) any actual smooth CB realization of the limit has \(|f_{nm}|\le C_1 A_1^n/(2n+1)!!\). Indeed, its fixed smooth wall conormal defines a finite measure on a compact ball, and the plane expansion uses \(j_n(k|x|)\overline {Y_n^m(\hat x)}\). The Bessel series bounds the first factor by \(C(kR_1)^n/(2n+1)!!\), and the addition theorem bounds the second by \(\sqrt{(2n+1)/(4\pi)}\). Combining these low azimuth estimates with (1) yields the measured factorial hypothesis for the whole array. The fixed-body converse and its unrestricted uniqueness conclusion apply at nonparallel incidence.

We next control the trace *relative to the incident mode*, including near the two poles. Put \(\vartheta=\arccos(z/S)\). The associated Legendre formula gives, for \(0\le m\le n\),
\[
 |Y_n^m(\vartheta,\phi)|\le C\sqrt{n+1}\,
                  2^n(\sin\vartheta)^m.                                \tag{4}
\]
For completeness \( |P_n^{(m)}(u)|\le P_n^{(m)}(1)=(n+m)!/[2^m m!(n-m)!]\) for real \(u\in[-1,1]\). Here the superscript in parentheses denotes the ordinary derivative. Differentiate the Legendre generating function \(m\) times. The remaining coefficients are positive multiples of \(C_{n-m}^{m+1/2}(u)\). For \(u=\cos v\) the Gegenbauer generating function is the product \((1-e^{iv}w)^{-m-1/2}(1-e^{-iv}w)^{-m-1/2}\). The triangle inequality on each coefficient gives the bound at \(u=1\). Including the harmonic normalization leaves
\[
 \sqrt{(n+m)!/(n-m)!}/(2^m m!)
 =2^{-m}\sqrt{\binom{n+m}{2m}\binom{2m}{m}}\le 2^n .
\]
This proves (4). Since \(2a/S=1/2\), summing (2) through (4) on the sphere \(S\) gives
\[
 |s_m(S,\vartheta,\phi)|\le
 C(m+1)^2 (tb/2)^m(2a/S)^m(\sin\vartheta)^m/m! .
\]
For \(0<x\le kS\), the Bessel series gives \(J_m(x)\ge (x/2)^m/(2m!)\) once \(\exp((kS)^2/[4(m+1)])-1\le1/2\). Hence at every nonpolar point and \(t>0\),
\[
 |s_m(S,\vartheta,\phi)|/J_m(tS\sin\vartheta)
       \le C(m+1)^2(2ab/S^2)^m .                                       \tag{5}
\]
Here \(2ab/S^2=1/12\). Choose \(m\) sufficiently large that this upper bound is below \(1/2\), \(m>kS\), and (2) applies.

At equatorial incidence \(\zeta=0\). The real part \(g\) of the normalized meridian amplitude of \(U_m\) is positive on the sphere away from its poles by (5). It is zero at its physical wall, and also at the axis by smoothness and nonzero azimuth. It obeys
\[
 -g_{\rho\rho}-\rho^{-1}g_\rho-g_{zz}
             +(m^2/\rho^2-k^2)g=0 .
\]
The coefficient of \(g\) is strictly positive in the ball. A negative minimum cannot occur on the compact closure of the meridian fluid, since at an interior negative minimum the left side is strictly negative. The strong minimum principle gives strict positivity in each component reaching the nonpolar outer sphere. The fluid in \(B_S\) is connected: every point can reach the empty annulus outside \(\bar B_R\) on a path in the connected own exterior, taking only the initial segment up to the annulus. Removing the axis leaves this open three-dimensional region path connected by polygonal perturbation, and its meridian projection is connected. The outer boundary values are positive. This proves the asserted positivity.

Suppose two housed bodies have the same measured \(m\) projection. Rellich's lemma and unique continuation identify their projected total fields in the unbounded common exterior. If their smooth regular-closed solids differ, one has an interior point outside the closure of the other, off the axis. In the other's connected fluid join the outer annulus to that point on an off-axis path in \(B_S\). Until the first hit of the first closed solid the path lies in the unbounded common exterior. At the hit the first field has zero trace and the other's normalized real amplitude is strictly positive. This contradiction proves equality. No assumption on the connectedness of the common exterior as a whole was made.


# Fixed-body measured converse and its supporting proof

# A double factorial test on one measured column for rotational symmetry and uniqueness

## Statement

Fix the original three-dimensional sound-soft CB class, \(k>0\), coefficient-one plane in unit direction \(d\), and full complex FF4. Choose any affine line \(\ell=o+\mathbb R e\) with \(|e|=1\) and \(d\) not parallel to \(e\). Center the measured far pattern at \(o\), writing \(F_o(\theta)=e^{ik\theta\cdot o}F(\theta)\). Let \(f_{nm}\) be its coefficients in the usual orthonormal complex spherical harmonics with polar axis \(e\), \(n\ge0,\ -n\le m\le n\). For an attainable datum the following are equivalent.
- Its physical material is invariant under all rotations about \(\ell\).
- For some finite positive \(C,A,L\) the full measured coefficient array satisfies
\[
       |f_{nm}|\ \le\ C\,\frac{A^n L^{|m|}}{(2n+1)!!\,|m|!}
                    \qquad (n\ge0,\ |m|\le n).
\]
Whenever the bound holds the original smooth CB material is unique against all legal competitors. The test uses only this single normalized complex column and no comparison material or geometric housing. It is an exact infinite-data criterion. For an attainable pattern of a body of revolution with a nonaxial incidence, the bound detects precisely its axes of revolution among the lines nonparallel to the given incidence.

## Proof

Use coordinates relative to \(o\); the physical incident acquires the known constant \(p_c=e^{ikd\cdot o}\) of modulus one. In these coordinates the far data are \(F_o\). A rotation of reference azimuth around the same axis changes the coefficients only by unit phases.

For a true invariant material the actual wall conormal projections \(q_m\) in azimuth about \(\ell\) obey \(\|q_m\|_{L^1}\le C L^{|m|}/|m|!\). This follows by the rotation-equivariant fixed-geometry Dirichlet solver and ordinary smooth boundary estimates from the projected Bessel series of the one incident plane, including fixed Cartesian derivatives at the real axis, as proved in the appended manuscript. The actual compact wall source is \(-q\,dS\). Spherical harmonic expansion of \(e^{-ik\theta\cdot y}\) gives, up to a unit factor and the fixed factor \(4\pi\), the integral of \(j_n(k|y|)\overline{Y_n^m(\hat y)}\) against the source. The source rotation projections select only index \(m\) by orthogonality. The product has a smooth interpretation at \(y=0\). On a containing ball \(|y|\le R_0\) the spherical Bessel series gives \(|j_n(k|y|)|\le C(kR_0)^n/(2n+1)!!\), uniformly in \(n\); for example bound the higher series terms by an exponential in \((kR_0)^2\) after retaining the leading double factorial. The addition theorem bounds \(|Y_n^m|\le\sqrt{(2n+1)/(4\pi)}\) on the real sphere. A fixed enlargement of \(A\) absorbs this last polynomial, proving necessity.

Conversely, assume the coefficient bound and that some legal material \(B\) realizes the datum. We establish exactly the radial infinity and azimuth hypotheses used in the path proof appended below, directly from the measured array. Put \(r\) for the cylindrical radius and \(z\) for axial height. For \(|r|\) sufficiently large and \(z\) in any fixed bounded complex disk take \(s=\sqrt{r^2+z^2}=r+O(1/r)\) on the physical infinity germ. At azimuth zero \(\Omega=(r/s,0,z/s)\) is a bounded complex unit vector in the bilinear sense, with all components uniformly bounded. The homogeneous harmonic polynomial extension of \(Y_n^m\) satisfies \(|Y_n^m(\Omega)|\le C_0^{n+1}\) uniformly in \(m\) here. Indeed the polynomial addition theorem at \(\Omega,\bar\Omega\), continued from the real sphere in each argument, gives
\[
 \sum_{m=-n}^n |Y_n^m(\Omega)|^2
       =\frac{2n+1}{4\pi}P_n(\Omega\cdot\bar\Omega).
\]
The Legendre polynomials on the fixed bounded interval of real arguments \(\Omega\cdot\bar\Omega\ge1\) grow at most exponentially, by their generating function or elementary recurrence. At arbitrary complex azimuth the same terms are multiplied by \(\xi^m\), \(\xi=e^{i\phi}\).

The true outgoing expansion outside a containing sphere is the sum of \(f_{nm} h_n^{(1)}(ks)Y_n^m(\Omega)\xi^m\) times known constants of modulus \(k/(4\pi)\) depending on \(n\) by a unit phase. This follows from the outgoing separated radial solutions and \(h_n^{(1)}(ks)\sim(-i)^{n+1}e^{iks}/(ks)\); expansion about the new center uses precisely \(F_o\). We give a bound uniform at complex infinity. For \(|s|\ge S>0\), the finite outgoing Hankel polynomial bounds \(|ks e^{-iks} h_n^{(1)}(ks)|\) by
\[
 \sum_{j=0}^n\frac{(n+j)!}{j!(n-j)!(2kS)^j}
      \le e^{2kS}\,\frac{(2n-1)!!}{(kS)^n},
\]
with \((-1)!!=1\). The ratio of the term at \(j-1\) to the one at \(j\) is \(2kS\,j/((n+j)(n-j+1))\le 2kS/(n-j+1)\). Sum backwards from \(j=n\) to obtain the bound.

Choose \(S\) sufficiently large that \(A C_0/(kS)<1/2\), then increase the radial cutoff to ensure \(|s|\ge S\) for all stipulated \(z\). The sum in \(n\ge|m|\) of the resulting normalized amplitudes is bounded by \(C' L^{|m|}/|m|!\), uniformly on this complex infinity region. The \(r/s\) and \(e^{ik(s-r)}\) factors are bounded there. Consequently the normalized outgoing amplitude \(r e^{-ikr}s_B\) is single-valued and holomorphic on a full radial infinity disk times \(\mathbb C^*\), locally uniformly for the indicated bounded complex heights, with bound \(C\exp\{C(|\xi|+|\xi|^{-1})\}\). At large real points it is the true wave by the spherical expansion, hence gives its germ throughout the comparison near infinity. Its reflected amplitude obeys the corresponding incoming bound. In particular complex rotation of the total field is entire locally uniformly on a far complex open ball.

Apply the argument in the appended proof beginning with “Propagation of entire dependence on rotation through the true fluid of the competitor,” using this directly reconstructed infinity germ in place of a reference obstacle. For clarity its logical inputs are only the stored germ, bounded definite angular exponential type at radial infinity, the nonaxial unit plane, and the actual own connected fluid and smooth zero wall of \(B\). Entire angular dependence propagates throughout the fluid by three-radius estimates for \(X^jU_B/j!\). At any hypothetical wall transverse to rotation one can sample it from a nearby fluid azimuth. A rational meridian parameter transports a product neighborhood of that chart to the actual infinity germ. The opposite plane phases in the compact-cut curve argument prohibit the transverse chart. It follows that this realizing body is invariant. Any two realizations are accordingly invariant under the same full group, and rotation of the single equality gives infinitely many matching directions. On a bounded difference chamber, the corresponding independent Dirichlet eigenfunctions cannot fit in the finite-dimensional eigenspace, as proved there. This closes both implications and uniqueness.

## Appendix. The angular transport, compact curve estimate and chamber proof

# Nonaxial single-plane uniqueness for every smooth body of revolution against unrestricted three-dimensional competitors

## Statement

Fix any \(k>0\), \(d\in S^2\), and exactly the coefficient-one plane \(p(x)=e^{ikd\cdot x}\). Let \(A\) be any original smooth sound-soft CB material invariant under all rotations about a real line \(\ell\). Suppose \(d\) is not parallel to \(\ell\). For any original CB material \(B\), equality of the complete complex FF4 for this one plane implies \(B=A\). The material, entire embedded one-sided smooth boundary, and whole exterior of each body are connected. There is no restriction on size, location, meridian shape, topology, intersection of the exteriors, analyticity of either wall, symmetry of the competitor, or possible interior Dirichlet eigenvalues. This includes every solid circular ring torus at every nonaxial incidence. The unrestricted conjecture for general references and the all-size axial-incidence question are separate.

## Proof

Work in coordinates on the reference axis with cylindrical variables \(r,\phi,z\), \(\xi=e^{i\phi}\). A coordinate translation contributes the same fixed unit phase to the original plane in both physical problems. Its horizontal component is nonzero, so
\[
 p=p_c\exp\{ik(r\mu(\xi)+d_z z)\},\qquad
 \mu(\xi)=c\xi+\bar c/\xi,\quad c\ne0,\quad |p_c|=1 .
\]
The rational map \(\mu:\mathbb C^*\to\mathbb C\) is proper of degree two, and \(|\xi|+|\xi|^{-1}\le C(1+|\mu|)\).

**The actual exterior germ at large radius.** Let \(m\in\mathbb Z\) denote azimuthal order. Projection commutes with the exterior Dirichlet problem for \(A\). On a fixed bounded neighborhood of its wall the \(m\)-th projected incident plane and any fixed finite number of its Cartesian derivatives are bounded by \(C D^{|m|}/|m|!\). Indeed the projection is proportional to \(e^{im\phi+ikd_z z}J_{|m|}(k|d_\perp|r)\). The leading azimuth monomial is a multiple of \((x_1\pm ix_2)^{|m|}/|m|!\), and the remaining Bessel series in \(r^2\) and its fixed derivatives are uniformly bounded after taking a fixed exponential slack. This includes the axis. The bounded fixed-geometry exterior Dirichlet solution map, with ordinary up-to-boundary regularity on the smooth wall, gives the same type of bound in \(L^1(\partial A)\) for each **projected actual conormal** \(q_m\), since its problem has precisely the projected incident field. All constants are independent of \(m\); one may use the solution map from a sufficiently high fixed Sobolev boundary norm to the conormal norm.

For \(|r|>r_*\) and \(z\) in any fixed bounded complex disk, first take real observation azimuth zero. The true layer representation of each scattered projection has physical root
\[
 \sqrt{(Z-y)^2}=r-y_1+O(1/r)
\]
on the entire complex infinity disk, by expanding the root of \(r^2-2r y_1+y_1^2+y_2^2+(z-y_3)^2\), uniformly on the real compact wall. Thus the radial coefficients of \(r e^{-ikr}s_A\) there are bounded by \(C D^{|m|}/|m|!\) and holomorphic even at \(1/r=0\). Normal summation against \(\xi^m\) gives a single-valued holomorphic outgoing amplitude bounded by \(C\exp\{C(1+|\mu|)\}\) for all \(\xi\in\mathbb C^*\), uniformly on this radial exterior and the specified height disk. In particular the total field there is entire as a function of the added complex rotation angle, also locally uniformly on complex neighborhoods of large-radius real points.

**Propagation of entire dependence on rotation through the true fluid of the competitor.** Denote its physical field by \(V=U_B\) and let \(X=-x_2\partial_{x_1}+x_1\partial_{x_2}\). For any \(x\in G_B\), the functions \(a_j(x)=X^jV(x)/j!\) are real analytic. On small complexified neighborhoods of any compact fluid path they are holomorphic and locally bounded by \(C^{j+1}\). Indeed the real analytic solution extends holomorphically to smaller complex balls and \(V(Q_s x)\) there is holomorphic for a fixed small complex angle \(s\), with Taylor coefficients \(a_j(x)\). By Rellich, on a far open region these are the coefficients of the actual reference field. On some open complex ball there the radial estimate above gives
\(\limsup_j\sup|a_j|^{1/j}=0\), by Cauchy's estimate on every fixed circle of the complex rotation angle.

This zero root bound propagates locally uniformly along any compact path in the connected own fluid \(G_B\). To see this take a finite chain of overlapping complex balls along the path, with a larger fixed ball of holomorphy at each step, and use the three-radius inequality for the supremum of a holomorphic function on concentric balls. It follows by applying the one-variable three-circle inequality on complex lines through the center. A root bound tending to zero on an inner ball and the fixed \(C^{j+1}\) bound on the outer ball give a root bound tending to zero on any fixed intermediate ball. The chain can be chosen by taking a uniform sufficiently small radius on each compact complex chart chain, stepping by less than a quarter of that radius, so the next inner ball lies in the previous intermediate one. Analytic extensions on overlaps used along the path agree with the actual fluid germ. Consequently
\[
                 T(s,x)=\sum_{j\ge0}s^j a_j(x)
\]
is entire in \(s\) and holomorphic on a **fixed local complex neighborhood of each fluid point for all \(s\)**, with normal convergence on every compact \(s\)-disk. The function is \(2\pi\)-periodic in \(s\), since this identity holds for the far reference germ and propagates in \(x\) by the identity theorem for each \(s\). For sufficiently small real \(\delta\) in a fluid chart, \(T(s,Q_\delta x)=T(s+\delta,x)\) follows first near small angles from the actual field and then for every complex \(s\) by its identity theorem. Equivalently, on any short real fluid orbit arc the angular continuation agrees with \(V\). These arguments only differentiate the physical solution in its own open fluid.

Suppose that at some \(x_0=(r_0,\phi_0,z_0)\in\partial B\), \(X\cdot\nu_B\ne0\). In particular \(r_0>0\). In a small real chart its smooth wall is the graph \(\phi=f(r,z)\); one side is its fluid. Choose a neighboring angular value \(\phi_*\) on the fluid side at the *same* \((r_0,z_0)\), still in the graph chart. The local angular continuation based at \(\phi_*\) is holomorphic across that graph for \((r,z)\) in a fixed complex bidisk and for all \(\xi\in\mathbb C^*\), by the preceding propagation and periodicity. For real \((r,z)\) near \((r_0,z_0)\) it has value zero at \(\xi=e^{if(r,z)}\), by continuation along the short true fluid arc and continuity at the real wall. This requires no analytic regularity of \(f\).

**A meridian path to the physical infinity germ.** Take a continuous piecewise smooth path in \(G_B\) from \((r_0,\phi_*,z_0)\) to a distant point and then on a radially outward horizontal ray at fixed height and azimuth. It may be chosen to miss the real axis: a curve in an open three-dimensional set can be perturbed off a line, or one can use a small polygonal perturbation of its compact portion. Its finite portion has positive clearance from the wall and the axis. Parametrize by \(0\le t<\infty\) so \(r_{\rm path}(t)=t+C_0\), \(z_{\rm path}(t)=z_\infty\) for all sufficiently large \(t\), and choose a continuous real lift \(\phi_{\rm path}(t)\). The two continuous functions \(r_{\rm path}(t)-t,z_{\rm path}(t)\) extend to continuous functions of \(u=1/(1+t)\) on \([0,1]\). Approximate them uniformly by real polynomials \(P(u),H(u)\), keeping their values at \(u=1\) exact by an arbitrarily small constant adjustment. Then
\[
                 r(t)=t+P((1+t)^{-1}),\qquad z(t)=H((1+t)^{-1})
\]
are rational functions real on the positive ray. With the approximation sufficiently close, the lift by the same \(\phi_{\rm path}(t)\) stays in the true fluid, has positive radius and starts at \((r_0,\phi_*,z_0)\). On the unbounded tail this follows also from boundedness of \(B\) and divergence of radius. At complex infinity \(r(t)=t+O(1)\) and \(z(t)=O(1)\).

For each finite path point choose a fixed nearby base azimuth \(\phi_b\) from its fluid chart. At \((r(t),\phi_b,z(t))\) apply \(T(s,x)\), with \(\phi_b+s=\phi\) and \(\xi=e^{i\phi}\); the choice of logarithm does not matter by periodicity. This gives holomorphy on a fixed small complex \(t\)-disk times the entire \(\mathbb C^*\). Consecutive such charts along the lifted path agree on overlaps: their nearby real base angles are joined in a common fluid chart, the short-angle shift identity gives equality for every \(\xi\) at nearby real \(t\), and holomorphic uniqueness gives the complex overlap. One may localize the \(t\)-disks in their natural order along the real interval. Repetitions in the spatial projection of the path correspond to different real parameter values and need no identification. The resulting branch therefore exists on a thin complex neighborhood of any fixed compact interval of the positive \(t\)-axis, times \(\mathbb C^*\). On the large positive tail it agrees with the reference germ. On a full complex infinity disk \(|t|>L_0\) that germ exists by the radial estimate, since \(r(t)=t+O(1),z(t)=O(1)\) there.

There is thus a conjugation-invariant compact \(K\subset\mathbb C_t\), with connected complement \(D\) containing \(0\) and \([0,\infty)\), on whose full product \(D\times\mathbb C^*\) this branch \(W(t,\xi)\) is single-valued and holomorphic. Explicitly take a large closed disk together with a narrow open notch removed along the nonnegative real radius, extending a little to the left of 0, and let \(K\) be the remainder. Cut the notch through the right edge of the disk. Take the disk radius well past \(L_0\) and the notch sufficiently narrow inside the path neighborhoods so that its overlap with the infinity germ is confined to the positive end where the two agree. Rounded ends or a finite thin rectangle suffice. The complement of the resulting compact set is connected. Its shape can depend on this individual path. In particular no statement about global continuation through a prescribed flat cut or through the interior of a competing body has been used.

On \(|t|\) large the two physical phases have the form
\[
 W=p_c\exp\{ik(r(t)\mu+d_z z(t))\}+t^{-1}e^{ikt}A_+(t,\xi)
\]
and \(W^\sharp(t,\xi)=\overline{W(\bar t,1/\bar\xi)}\) has the conjugate plane phase and \(t^{-1}e^{-ikt}A_-(t,\xi)\). Both amplitudes are bounded by \(C e^{C(1+|\mu|)}\). The factor \(t/r(t)\) and \(e^{\pm ik(r(t)-t)}\) are bounded at infinity. Removing \(r(t)-t\) and \(d_z z(t)\) from the plane phases costs at most \(C e^{C(1+|\mu|)}\) in either sense.

**Compact-cut argument.** On the common zeros of \(W,W^\sharp\) at large radius the product of their two phase equations gives \(|t|^2=|A_+A_-|\), and their separate absolute values give \(|\operatorname{Im}(k(\mu-1)t)|\le C(1+|\mu|)\). The latter bound extends trivially to bounded \(|t|\). The common zero set is proper, since for large positive real \(t\) and real azimuth the plane has unit modulus while the scattered field decays. On each irreducible one-dimensional analytic component, \(|t|\) is bounded over bounded \(\mu\)-disks by the product bound. The following compact-cut conclusion forces \(t\) constant there.

For completeness, the closure of the part above \(|\mu-1|\le n\) is compact in \(\mathbb C^*\times\mathbb C\) by properness of \(\mu\); added ends are in \(t\in K\). The holomorphic maximum comparison uses the base circle and all cut ends. An excess interior maximum on a local parametrized analytic branch is excluded by adding a small positive multiple of \(|\xi|^2+|t|^2\) to the logarithm of the modulus and applying the subharmonic maximum principle. Weierstrass preparation and local curve parametrization supply the finitely many branches and include ramification and vertical branches. Put \(L_n=L(n+2)\) with \(L\) larger than the phase constant and \(4k(1+\sup_K|t|)\). On the base circle and ends the holomorphic function
\[
 \frac{\tanh\big(\pi k(\mu-1)t/(8L_n)\big)}{\mu-1}
\]
with its removable value at \(\mu=1\), has modulus at most \(1/n\). On the curve the argument has imaginary part of modulus \(\le\pi/8\), so \(|\tanh|\le1\); at cut ends the argument has modulus \(<1/2\) and \(|\tanh w|\le2|w|\). Compact comparison and \(n\to\infty\) give \(|t|\le8L/(\pi k)\) throughout the curve.

For any point there at \(t_1\notin K\), polynomial separation in one complex variable gives a polynomial \(P_1\) with \(\sup_K |P_1|=1<|P_1(t_1)|\). This follows by Runge approximation on \(K\cup\{t_1\}\), whose complement is connected. The logarithm of the supremum of \(\max(1,|P_1(t)|)\) over each \(\mu\)-fiber of the curve, with floor one also at an empty fiber before taking the logarithm, is bounded above, upper semicontinuous, and subharmonic on \(\mathbb C\). Upper semicontinuity follows by the compactness and cut-end floor. For harmonic comparison on a disk with nonnegative harmonic majorant \(h\) at its boundary, take a holomorphic \(H_1\) with real part \(h\) and compare \(P_1(t)e^{-H_1(\mu)}\) on the curve over the disk. The floor ensures the bound also at cut ends. Continuous harmonic boundary data may first be approximated by harmonic polynomials on the closed disk. The subharmonic function is constant by Liouville's theorem, with positive value by the selected fiber. Its maximum is therefore attained at an actual curve point. The maximum principle on the complex curve makes \(P_1(t)\) constant on its irreducible component, hence \(t\) constant. This proves the asserted conclusion, including for cuts not lying on the real line.

At the initial wall chart, for every real \(t\) sufficiently close to zero on the positive side,
\((t,e^{if(r(t),z(t))})\) is a common zero by the physical trace and conjugation. Near its initial point a proper analytic set in the complex surface has finitely many curve branches and isolated points. Each of those branches belongs to a closed irreducible analytic curve component of the one-dimensional part in the product and hence has constant \(t\). This cannot contain the displayed arc with its interval of different \(t\). The contradiction rules out every transverse angular wall point of \(B\).

**Returning to the original pair.** The vector field \(X\) is thus tangent to the full smooth compact wall of \(B\), including the axis where \(X=0\). Its rotation flow preserves the wall and its bounded material side. Both obstacles now possess the same rotation symmetry. Rotating the one measured equality gives equality of the two *actual* columns for every incident direction \(Qd\) in the nontrivial circular orbit, with the common unit phase from any affine origin correctly canceling. If \(A,B\) were distinct, regular openness gives for one \(j\) a nonempty bounded open \(W_j=G_j\setminus\bar E\), where \(E\) is the unbounded common exterior: take an interior point of the other material outside the first closure. For each such direction the true \(U_j\) vanishes continuously on the boundary of \(W_j\), coming from its own smooth wall or from the exposed boundary of \(E\) by equality there. The restriction belongs to \(H^1_0(W_j)\), by truncating each continuous real and imaginary part away from its zero level then smoothing in the interior; bounded gradients up to the true wall on the bounded region and vanishing of the gradient almost everywhere on the zero set give convergence in \(H^1\). These are Dirichlet eigenfunctions at \(k^2\). Any finite number associated to distinct directions are linearly independent: a dependence continues throughout connected \(G_j\), while at infinity a sum of distinct plane waves cannot decay unless all coefficients vanish, as its growing-ball mean squared modulus tends to their squared-coefficient sum. There are infinitely many distinct \(Qd\). Bounded open sets have finite-dimensional Dirichlet eigenspaces by the compact embedding of zero-extended \(H^1_0\). This contradiction proves \(A=B\).

The two-phase compact-cut continuation uses the historical C140/C142 curve method. The transport of entire angular dependence through the unrestricted competitor's **own** fluid and the rational meridian through a transverse wall chart are what allow the compact exceptional parameter set to be chosen afresh for every path.
