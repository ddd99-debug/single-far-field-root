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
