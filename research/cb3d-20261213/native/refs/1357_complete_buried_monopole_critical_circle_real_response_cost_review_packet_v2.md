# Buried poles and a full circle of critical points in a fixed single-plane experiment

## Statement

For each prescribed \(k>0,d\in S^2\) there is a smooth connected solid torus \(A\) with connected full wall \(\Gamma\) and connected own exterior such that the Dirichlet total for \(p=e^{ikd\cdot x}\) has conormal \(q=0\) along a circle \(K\) of radius \(R>0\) about the incident axis. Its full far field determines \(A\) within the original CB class. Use any nonempty open wall patch \(O\). For a normal velocity \(a\) let \(V_a\) be its outgoing shape derivative with wall trace \(-qa\), and let \(F_a\) be its FF4, extending complex linearly from real velocities. Define the time-reversed outgoing response by
\[
 W_g=\overline{V_{\bar g}}-Hh_g,\qquad
 h_g(\omega)=-\frac{ik}{8\pi^2}\overline{F_{\bar g}(-\omega)},\quad
 Hh(x)=\int_{S^2}e^{ik\omega\cdot x}h(\omega)\,d\omega .
\]
For every material point \(z\) off the axis, the outgoing monopole \(P_z=e^{ik|x-z|}/(4\pi|x-z|)\) cannot be an exact \(V_a+W_g\), even with global smooth complex velocities. Their smooth trace range on the whole wall is dense and has infinite algebraic codimension among the traces of smooth outgoing solutions. The unavailable traces can be chosen to be linearly independent modulo the range and each to arise from a single material monopole.

There is an exact cost for approximation on the circle alone by true shape responses on any prescribed patch \(O\). Use normalized arc measure and set
\[
 \mathcal N_z(\epsilon)=\inf\big\{\|F_{\bar g}\|_{L^2(S^2)}:
 a,g\in C^\infty_c(O;\mathbb C),\
 \| (V_a+W_g-P_z)|_K\|_{L^2(K)}<\epsilon\big\}.
\]
Write \(z=(\rho\cos\psi,\rho\sin\psi,z_*)\) in cylindrical coordinates about \(d\), and let \(b\) be the height of \(K\). Then
\[
 \lim_{\epsilon\downarrow0}
 \frac{\log(2+\mathcal N_z(\epsilon))}
 {\log(1/\epsilon)\log\log(1/\epsilon)}
 =\frac{1}{\gamma},\qquad
 \cosh\gamma=\frac{R^2+\rho^2+(z_*-b)^2}{2R\rho}.                 \tag{1}
\]
This gives the same lower rate for a fit on the entire wall in the uniform norm. A norm of the wall velocities which controls their emitted FF4 also obeys the lower bound. Equality in (1) concerns the angular far-field norm in the circle experiment.

## Proof

Take the actual torus in the accompanying critical-circle construction, with the incident direction as vertical axis. Its physical conormal vanishes identically on \(K\). As a result
\[
                       (V_a+W_g)|_K=-(Hh_g)|_K.                    \tag{2}
\]
This holds for the whole wall as control patch as well. On a smaller disk of any nonempty \(O\), \(q\ne0\) by boundary unique continuation, so the derivatives \(V_{\bar g}\) achieve arbitrary compactly supported smooth Dirichlet traces on that disk. Their far fields are dense in \(L^2(S^2)\): a density orthogonal to them gives by Green's identity a Herglotz total with zero conormal in the disk. Its Dirichlet trace is zero there as well, so unique continuation and the outgoing condition force its entire incident wave, and hence the angular density, to vanish. Antipodal conjugation is isometric and (2) uses a fixed nonzero normalization. The accompanying full density proof gives the stronger statement that the traces of \(V_a+W_g\) from \(O\) are dense in \(C^\infty(\Gamma)\).

Write \(x(\phi)=(R\cos\phi,R\sin\phi,b)\). For \(w=e^{i(\phi-\psi)}\) the squared distance to \(z\) is
\[
 Q(w)=R^2+\rho^2+(z_*-b)^2-R\rho(w+w^{-1})
     =R\rho\, e^\gamma(1-e^{-\gamma}w)(1-e^{-\gamma}/w).
\]
The point \(z\) is off the axis and belongs to the open material. Thus \(Q\) has two distinct simple roots \(e^{\pm\gamma}\) and \(\gamma>0\). On the annulus between the roots, take the square root positive at \(w=1\). At the outer root \(s=e^\gamma\), the monopole has genuine algebraic singularity of order \(-1/2\), with nonzero leading coefficient. Every entire illumination on \(\mathbb C^3\), in particular every \(Hh_g\), restricts to a single-valued holomorphic function on all of \(\mathbb C^*\) under the same parametrization. Equality even just around \(K\) would extend the monopole through that outer root. This proves the exact obstruction.

In a small ball inside the material off the axis one may vary the height \(z_*\), while \(\rho,\psi\) stay fixed, on a subinterval where \(z_*\ne b\). This makes \(\gamma\) strictly monotone. Pick infinitely many such points with distinct \(\gamma\). In any nonzero finite linear combination, the summand with smallest \(\gamma\) has a branch singularity where all other summands are holomorphic. Therefore its trace lies outside the joint response space. The combination argument holds on the whole wall because it already holds on \(K\). Dirichlet traces of material monopoles are smooth and give their true outgoing exteriors by uniqueness.

For the exact cost normalize the circle \(L^2\) by \(d\phi/(2\pi)\). Parameterize the unit sphere by \(t=\omega\cdot d\) and \(\chi\), with measure \(dt\,d\chi\). In the input azimuthal mode \(e^{im\chi}/\sqrt{2\pi}\), the trace \(h\mapsto Hh|_K\) maps to the circle mode \(e^{im\phi}\) with coefficient
\[
 \sqrt{2\pi}\,i^m\int_{-1}^1 h_m(t)e^{ikbt}
             J_m(kR\sqrt{1-t^2})\,dt .
\]
Hence there is a single nonzero singular value per \(m\),
\[
 \sigma_m=\left(2\pi\int_{-1}^1 |J_m(kR\sqrt{1-t^2})|^2dt\right)^{1/2}>0,\qquad
 \sigma_m\asymp\frac{(kR/2)^{|m|}}{|m|!\,(1+|m|)^{1/4}}.       \tag{3}
\]
Indeed the bounded-argument Bessel series has relative remainder \(O((1+|m|)^{-1})\) after its first term, uniformly with the first factor pulled out even at zero. Also \(\int_{-1}^1(1-t^2)^{|m|}dt\asymp (1+|m|)^{-1/2}\). For any fixed low mode the small positive arguments near an endpoint show strict positivity. [NIST DLMF, Bessel generating function](https://dlmf.nist.gov/10.12.E1)

Let \(u_m\) be the Fourier coefficient of \(P_z(x(\cdot))\). For \(m\to+\infty\),
\[
 |u_m|=c_z\,e^{-\gamma m}m^{-1/2}(1+O(m^{-1})),\qquad c_z>0,       \tag{4}
\]
and the modulus is the same for \(-m\) by reflection about \(\psi\). To see (4) remove the azimuthal phase. The negative Laurent series is holomorphic for \(|w|>e^{-\gamma}\), in particular near and beyond the outer root. Subtracting it gives a power series in the disk \(|w|<s\). The factors in \(Q\) continue this series across a slightly larger circle cut outwards from \(s\). Locally the monopole is an analytic function plus \(c(1-w/s)^{-1/2}+O((1-w/s)^{1/2})\) with \(c\ne0\). In fact the sine part of \(\exp(ik\sqrt Q)/\sqrt Q\) is entire in \(Q\); the cosine part is \(Q^{-1/2}\) times an entire function taking value one at zero. The binomial coefficient of the leading term is \(s^{-m}(\pi m)^{-1/2}(1+O(m^{-1}))\), and the square-root remainder has coefficients \(O(s^{-m}m^{-3/2})\) by slit-domain singularity transfer. [Flajolet and Odlyzko, Corollary 3](https://algo.inria.fr/flajolet/Publications/FlOd90b.pdf)

Let \(L=\log(1/\epsilon)\). Given \(0<\delta<1\), take \(m=\lfloor(1-\delta)L/\gamma\rfloor\). By (4), \(|u_m|/\epsilon\to\infty\). From (2) and (3) every fit has \(\|h_g\|_2\ge (|u_m|-\epsilon)/\sigma_m\). Stirling's formula gives lower limit at least \((1-\delta)/\gamma\) in (1); let \(\delta\downarrow0\). For the upper bound take \(M=\lceil(1+\delta)L/\gamma\rceil\). Omitting all \(|m|>M\) costs \(o(\epsilon)\) in \(L^2(K)\). For the remaining coefficients the minimizing input in each mode is a multiple of the conjugate kernel in (3). Thus the finite polynomial is exactly attainable by a density of squared norm \(\sum_{|m|\le M}|u_m|^2/\sigma_m^2\), whose logarithmic norm is at most \(M\log M+O(M)\). By the patch density proved above, approximate the negative of this density in \(L^2(S^2)\) by an actual \(h_g\), close enough to use less than \(\epsilon/2\) in circle trace and adding at most one to the input norm. One may take \(a=0\). Since \(\|F_{\bar g}\|_2=(8\pi^2/k)\|h_g\|_2\), the constant drops out of (1). Letting \(\delta\downarrow0\) proves the upper limit. The lower bound for wall velocities follows, for example, from the smooth far-field kernel applied to the Dirichlet datum \(-q\bar g\), giving \(\|F_{\bar g}\|_2\le C\|g\|_{L^2(\Gamma)}\).

All the illuminations used for the wall derivatives are the one prescribed plane. The extra observations in this test are the far fields of shape perturbations. The critical-circle torus itself has a unique unperturbed column.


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



# Appendix A. Executable rational interval certificate

```python
"""Rational interval enclosure of the two true polar pressures of a sound-soft ball."""
from fractions import Fraction as F

def point(x):
    x = F(x)
    return (x, x)

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def neg(x):
    return -x[1], -x[0]

def mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)

def inv(x):
    assert x[0] > 0 or x[1] < 0
    return 1/x[1], 1/x[0]

def sq(x):
    return (F(0) if x[0] <= 0 <= x[1] else min(a*a for a in x),
            max(a*a for a in x))

def cadd(z, w):
    return add(z[0], w[0]), add(z[1], w[1])

def cneg(z):
    return neg(z[0]), neg(z[1])

def cscale(x, z):
    return mul(x, z[0]), mul(x, z[1])

def recip(z):
    return cscale(inv(add(sq(z[0]), sq(z[1]))), (z[0], neg(z[1])))

def cmul(z, w):
    return (add(mul(z[0], w[0]), neg(mul(z[1], w[1]))),
            add(mul(z[0], w[1]), mul(z[1], w[0])))

def polar_ratio(t):
    # H_l = i*t*exp(-it)*h_l^(1)(t), and R*g has common factor exp(-it).
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    north = south = (zero, zero)
    power = (one, zero)
    nmax = 13
    for ell in range(nmax+1):
        hl = prev
        term = cscale(point(2*ell+1), cmul(power, recip(hl)))
        north = cadd(north, term)
        south = cadd(south, term if ell%2 == 0 else cneg(term))
        power = (neg(power[1]), power[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur), cneg(prev))
        prev, cur = cur, nxt
    # Re H_{nmax+1} positive; the recurrence gives at least doubling thereafter.
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    tail = F(4*(nmax+1)+6,10**13)
    err = (-tail,tail)
    north, south = cadd(north,(err,err)), cadd(south,(err,err))
    return cmul(north,recip(south))

def certify():
    # Grid includes both endpoints. Bounds use only exact rational arithmetic.
    left, right = 720, 780
    for j in range(left,right):
        ratio = polar_ratio((F(j,1000),F(j+1,1000)))
        assert -F(1,2)<ratio[0][0]<=ratio[0][1]<-F(3,10)
    lo = polar_ratio(point(F(left,1000)))[1]
    hi = polar_ratio(point(F(right,1000)))[1]
    assert lo[0] > F(3,100) and hi[1] < -F(4,100)
    print("Re(g_N/g_S) in (-1/2,-3/10) throughout [18/25,39/50].")
    print("Im(g_N/g_S) > 3/100 at 18/25 and < -4/100 at 39/50.")

if __name__ == "__main__":
    certify()


```

# Appendix B. Full proof of the disk limit

# Small openings at the actual shell frequency and the single-plane test for two nested solids

## Statement

Fix the original \(k>0\), \(d\in S^2\) and the unit incident plane \(p_d=e^{ikd\cdot x}\). Let \(C\Subset D\) be any two original bounded smooth sound-soft materials with connected material, complete smooth one-sided wall and own exterior, of arbitrary topology. Use FF4, with scattered field \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Write \(\Gamma=\partial D,\ \Omega=D\setminus\bar C\), and use the normal \(\nu\) from \(D\) into its exterior on \(\Gamma\). Fix a real \(L^2(\Omega)\)-orthonormal basis \(\phi_1,\ldots,\phi_m\) of the Dirichlet eigenspace at \(k^2\), allowing \(m=0\). Put \(q_l=\partial_\nu\phi_l\) on \(\Gamma\), and let \(g_e=\partial_\nu U_D(k,e)\) be the true Dirichlet conormal of \(D\) for the plane in direction \(e\).

Fix distinct \(x_i\in\Gamma\) and positive radii \(r_i\), \(1\le i\le J\), \(J\ge1\). Let \(Q_{il}=q_l(x_i)\), \(W=\operatorname{diag}(r_i^3)\), \(G_e=(g_e(x_i))_{i=1}^J\), and assume \(\operatorname{rank}Q=m\). Denote by \(P_Q\) orthogonal projection in the Hermitian inner product with weight \(W\) onto the complex range of \(Q\); for \(m=0\) set \(P_Q=0\). Excise the relatively open geodesic disks of radii \(\epsilon r_i\) centered at these points from the closed surface \(\Gamma\) and call their union \(O_\epsilon\). Take the hard compact set \(K_\epsilon=\bar C\cup(\Gamma\setminus O_\epsilon)\). For small \(\epsilon>0\) its fluid is connected. There is a universal constant \(c_*>0\), defined below independently of \(k\) and the shapes, such that
\[
 \epsilon^{-3}\big(F_{K_\epsilon}(k,d;\theta)-F_D(k,d;\theta)\big)
 \ \longrightarrow\ 
 c_* \sum_{i=1}^J r_i^3 g_{-\theta}(x_i)
       \big((I-P_Q)G_d\big)_i .                                      \tag{1}
\]
The convergence is uniform in \(d\) in each fixed \(C^a\) observation norm. The inner physical total on compact subsets of \(\Omega\) converges to the shell eigenfunction whose coefficients solve the weighted least-squares fit of \(G_d\) by \(Q\), including zero when \(m=0\). No frequency detuning is made, also at multiple resonances.

The right side of (1) is zero on any positive-area observation aperture exactly when \(G_d\in\operatorname{ran}Q\). The original comparison has the following equivalent condition at its one prescribed plane:
\[
 F_C(k,d)=F_D(k,d)
 \quad\Longleftrightarrow\quad
 \|F_{K_\epsilon}(k,d)-F_D(k,d)\|_{L^2(P)}=o(\epsilon^3)
 \text{ for every full-rank array of at most }m+1\text{ openings}       \tag{2}
\]
for any fixed measurable \(P\subset S^2\) of positive area. If the two original columns agree the auxiliary columns coincide exactly for every nonempty opening array, without a rank requirement. When they differ, \(m\) points can first be chosen independently of the incidence to identify all the shell modes, and one additional point witnesses a nonzero coefficient in (1). At \(m=0\) only the additional point is needed. When \(m>0\) and \(J=m\) with full rank, the leading discrepancy vanishes for **every** \(d\), even without any original match.

For each fixed array there also exist genuine connected, positive-volume, smooth original solids \(B_\epsilon\), with connected complete wall and own exterior, whose normalized column differences have exactly the limit (1). They may be chosen independently of \(d\) with \(\sup_d\|F_{B_\epsilon}(k,d)-F_{K_\epsilon}(k,d)\|_{L^2(S^2)}\le\epsilon^4\). Consequently (2) has the identical asymptotic test with these smooth families for its respective arrays. A supercubic small error for an insufficient set of openings is compatible with distinct original columns.

## Proof

The shell is connected. Each component can be reached from the connected inner collar of \(\Gamma\) by following paths in the own exterior of \(C\) to their first approach to the outer boundary. A nonempty opening then joins the shell and the exterior of \(D\). Hard scattering for the compact material and the remaining two-sided smooth screen is understood in the variational zero-trace space. The free-sphere outgoing formulation is Fredholm by a Gårding inequality and compact embedding. A homogeneous solution is zero in the connected fluid by Rellich and continuation, hence zero as an energy field. Equivalently the interface construction below gives the unique physical solution.

We recall the interface operators. Use \(N^+\) for the exterior outgoing Dirichlet-to-Neumann map on \(\Gamma\), in the stated material normal. In the shell use zero data on \(\partial C\). At \(k^2\), an outer trace \(w\) extends as a homogeneous interior solution precisely when \(\int_\Gamma q_l w=0\) for all \(l\). With these conditions choose its unique solution orthogonal in \(L^2\) to the eigenspace and denote its outer derivative by \(N^0 w\). Extend \(N^0\) to arbitrary traces by taking the constant term of the interior Dirichlet-to-Neumann map in the spectral parameter \(\lambda\) at \(k^2\). To see the compatibility and normalization, Green subtraction for the Dirichlet solution with trace \(w\) at \(\lambda\) gives \((\lambda-k^2)(u(\lambda),\phi_l)=\int_\Gamma wq_l\). Removing the finite-rank pole leaves the orthogonal solution on compatible data. Interior elliptic boundary factorization gives the principal symbol \(+|\xi|_\Gamma\) and the exterior map has symbol \(-|\xi|_\Gamma\). For the constant term this follows also by constructing the local elliptic Poisson parametrix holomorphically in \(\lambda\); its order-one symbol is independent of \(\lambda\). The global pole consists of smooth conormal products, and the correction to the parametrix is meromorphically smoothing. Only the outer component is under consideration, so the disjoint inner wall changes no local symbol. These are the usual smooth Helmholtz Dirichlet-to-Neumann properties; see Girouard, Karpukhin, Levitin and Polterovich, section 4, https://arxiv.org/abs/2102.06594. Set \(L=N^0-N^+\), a classical operator with scalar real positive principal symbol \(2|\xi|_\Gamma\) and smooth kernel off the diagonal.

Let \(X_\epsilon\subset H^{1/2}(\Gamma)\) be the traces zero off the openings in the zero-extension trace space, equivalently the closure of smooth tests compact in the union of the open disks. In smooth disk coordinates this is the usual zero-extension \(H^{1/2}\) space; the smooth boundary curves are polar for the ambient three-dimensional energy. The Fredholm shell compatibility uses these same interface traces. In the following the surface pairing is linear on the field and conjugate-linear on the test. The real Gårding lower bound for \(L\) is \(c\|w\|_{H^{1/2}}^2-C\|w\|_2^2\). Since \(\Gamma\) has dimension two, its \(H^{1/2}\) norm controls \(L^4\), whence \(\|w\|_2\le C\epsilon^{1/2}\|w\|_{H^{1/2}}\) on \(X_\epsilon\). The restricted form is coercive for small \(\epsilon\). Define \(S_\epsilon f\in X_\epsilon\) by
\[
 \langle L S_\epsilon f,v\rangle=\int_\Gamma f\bar v,\qquad v\in X_\epsilon.
\]
For a bounded \(f\), Hölder on a set of area \(O(\epsilon^2)\) gives
\[
 \|S_\epsilon f\|_{H^{1/2}}\le C\epsilon^{3/2}\|f\|_\infty,\qquad
 \|S_\epsilon f\|_{L^1}\le C\epsilon^3\|f\|_\infty.                  \tag{3}
\]

We give the local limit of this inverse. On the Euclidean unit disk \(B_1\subset\mathbb R^2\), let \(\psi\) be the real zero-extended \(H^{1/2}\) solution of \(2|D_y|\psi=1\) tested on \(B_1\). The homogeneous norm with Fourier multiplier \(|\xi|^{1/2}\) controls the full supported norm on this disk, so Lax–Milgram applies. Then \(c_*=\int_{B_1}\psi=\langle2|D_y|\psi,\psi\rangle>0\). For smooth functions \(f,t_1\) we have
\[
 \epsilon^{-3}\int_\Gamma t_1 S_\epsilon f
       \longrightarrow c_*\sum_i r_i^3 t_1(x_i)f(x_i).               \tag{4}
\]
To prove this, use geodesic normal coordinates based on an orthonormal frame at \(x_i\) and write \(\delta=\epsilon r_i\). Pull back \(w=S_\epsilon f\) from this disk by \(x=\exp_{x_i}(\delta y)\) and divide by \(\delta\); extend by zero on the rest of the tangent plane. Its \(H^{1/2}(\mathbb R^2)\) norm is uniformly bounded. Indeed a fixed cutoff first separates this component from the others, and its homogeneous squared norm rescales by \(\delta^{-3}\) from that of the unscaled component. Its scaled \(L^2\) norm is also controlled by this supported homogeneous norm. Test with \(\chi(\exp_{x_i}^{-1}(x)/\delta)\) for \(\chi\in C^\infty_c(B_1)\). On the same disk the surface adjoint acting on the test equals
\(\delta^{-1}(2|D_y|\chi)(y)+O_\chi(1)\) uniformly. In the local Fourier formula the order-one symbol differs from its value at the chart center by \(O(\delta)|\xi|\), and its order-zero remainder contributes \(O(1)\) because the Fourier transform of \(\chi\) is rapidly decreasing. The smooth kernel on each other disk gives \(O_\chi(\delta^2)\) there. Chart Jacobians converge uniformly to one. Using (3), dividing the weak equation by \(\delta^2\), and passing to a weak subsequence thus gives \(2|D_y|\tilde w=f(x_i)\) on \(B_1\). The weak limit stays in the closed zero-extension disk space, so it equals \(f(x_i)\psi\). This gives (4) by testing the resulting mass, with the bilinear product as displayed. The bounds (3) and the weak limit proof also give uniform convergence in (4) for \(f,t_1\) in fixed compact subsets of \(C(\Gamma)\), by approximation or finite nets. Smooth angular derivatives of \(g_{-\theta}\) range over compact sets of smooth functions.

Let \(w_\epsilon\) be the full interface trace. Its exterior solution is \(U_D+P^+w_\epsilon\), where \(P^+\) is the outgoing exterior Poisson operator. Its shell solution is the orthogonal Dirichlet extension of \(w_\epsilon\) plus \(\sum_l a_l^\epsilon\phi_l\). Matching the two conormals on the openings and imposing all compatibility conditions give exactly
\[
 w_\epsilon=S_\epsilon\big(g_d-\textstyle\sum_l a_l^\epsilon q_l\big),
 \qquad \int_\Gamma q_l w_\epsilon=0 .
\]
Conversely these equations give a global weak physical solution by Green's formula and the common trace. The matrix of the coefficient system has entries \(\int q_jS_\epsilon q_l\); after division by \(\epsilon^3\) it tends by (4) to \(c_*Q^TWQ\). The right side tends after the same division to \(c_*Q^T W G_d\). Full column rank gives uniform boundedness and convergence of \(a^\epsilon\) to the least-squares coefficients, uniformly in \(d\). Formula (3) gives \(w_\epsilon\to0\) in \(H^{1/2}\); the canonical interior solution operator on the compatible subspace is bounded into \(H^1(\Omega)\). This proves the assertion about the shell limit, with smooth convergence on inner compact sets by interior elliptic estimates.

For every exterior Dirichlet trace \(w\), the FF4 of \(P^+w\) is \(\int_\Gamma g_{-\theta}w\). This is the bilinear Green identity against the physical total for the opposite observation direction; the two outgoing waves have zero mutual flux, the incident test gives the FF4 with the displayed sign. Equation (4) now proves (1), including fixed observation derivatives. The functions \(\theta\mapsto g_{-\theta}(x_i)\) are complex-linearly independent on each positive-area aperture. Indeed an alleged relation continues by real analyticity to the whole sphere. It is the far field of the exterior Dirichlet Poisson solution with boundary distribution \(\sum_i c_i\delta_{x_i}\). The identity for this distribution follows by transposition or smooth approximation, since all angular kernels are smooth on the wall. On a smooth exterior the outgoing Dirichlet Poisson operator extends to distributional boundary data with that distributional Dirichlet trace (also by the elliptic combined layer system on Sobolev spaces of arbitrary order). If its far field is zero, Rellich on a free enclosing sphere and continuation throughout the exterior give the zero solution, whose distributional trace is zero. The point masses at distinct points are independent.

The \(q_l\) are linearly independent even on an arbitrary open patch. A linear combination with zero conormal there and zero Dirichlet trace has zero Cauchy data, and continuation in the connected shell forces the mode to vanish. Hence \(m\) evaluation rows can be chosen invertibly. On those anchors there is a unique interpolant \(q_h\) to \(g_d\) from the conormal eigenspace. Exact equality for \(C,D\) is equivalent to \(q_h=g_d\) on \(\Gamma\): the restriction of a matching \(C\)-total to the shell supplies the eigenfunction, and in the converse direction gluing \(h\) to \(U_D\) across their zero trace and matching conormal gives the true \(C\)-total. In the matching case this same \(C\)-total is the hard solution for every partially screened wall since its trace vanishes on all of \(\Gamma\); uniqueness uses connected fluid. In the mismatching case select another point where the complex residual is nonzero. Its row added to the anchors violates interpolation, hence has nonzero coefficient by (1) and the independence just proved. For \(m=0\), \(g_d\) cannot vanish on the whole wall since its total has a nonzero plane, so one row suffices. For \(J=m>0\) all data vectors lie in the column space. This proves (2).

For completeness the endpoints in this test can be approached with original smooth three-dimensional bodies. Fix \(\epsilon\) first. The compact smooth surface with nonempty boundary \(S=\Gamma\setminus O_\epsilon\) is connected. Join it to \(\bar C\) by a smooth embedded arc with interior in the shell and transverse endpoints, disjoint from the rims. It has zero Newtonian capacity. Take smooth arbitrarily thin regular neighborhoods of \(S\), a small enlargement of \(\bar C\), and a thin solid tube about the arc joining them. The sheet neighborhood is a rounded thickening of a two-sided connected surface with boundary; its single boundary consists of two copies joined around the nonempty rims. One connecting 1-handle joins its boundary to the single boundary of the enlarged \(C\). By rounding with arbitrarily small outward clearance these are smooth original solids containing \(K_\epsilon\) and lying in shrinking neighborhoods of \(K_\epsilon\) union the arc. The complete boundary and material are connected, hence the unbounded fluid is the whole exterior by separation of the compact embedded boundary. This construction keeps every opening nonempty for sufficiently small neighborhood widths at the fixed \(\epsilon\).

The hard spaces converge in Mosco sense on an enclosing ball to that of \(K_\epsilon\). Weak limits vanish on \(K_\epsilon\) by containment and closedness of its hard trace space. Strong recovery uses approximation by functions missing \(K_\epsilon\) and the polar arc, followed by a diagonal choice as the widths shrink. The free-sphere variational equation then gives convergence of the far fields uniformly for all incident directions at the fixed \(k\). Indeed a normalized unbounded subsequence would have a weak homogeneous limit in the hard space, zero by connected-fluid uniqueness; compact \(L^2\) and compact outer \(L^2\) trace convergence and the spherical radiation Gårding estimate contradict unit energy. For a bounded sequence, recovered tests identify the unique limit, and smooth convergence on a free outer collar gives the far fields. Compactness of \(S^2\) treats varying directions. For each fixed \(\epsilon\) choose the width small enough to meet the displayed \(\epsilon^4\) tolerance. This gives the claimed absolute asymptotic on genuine bodies, retaining the degree of accuracy asserted in (2).



# Local shape responses of one physical plane and their time reversals

## Statement

Let \(A\) be any original sound-soft solid in three-space, with connected nonempty bounded material, compact connected smooth full wall \(\Gamma\) and connected own exterior \(G\). Fix \(k>0\), \(d\in S^2\), \(U=e^{ikd\cdot x}+s\), and \(q=\partial_\nu U\). Choose any nonempty open patch \(O\subset\Gamma\). For a real normal wall velocity \(v\) let \(V_v\) be the true first shape derivative at this one experiment and \(F_v\) its complex FF4. Thus \(V_v\) is outgoing and has trace \(-qv\). Extend \(v\mapsto V_v\) complex-linearly, using the two real velocities for the real and imaginary parts.

For a complex control \(g\) define
\[
 h_g(\omega)=-{ik\over 8\pi^2}\overline{F_{\bar g}(-\omega)},\qquad
 H_g(x)=\int_{S^2} e^{ik\omega\cdot x}h_g(\omega)\,d\omega,\qquad
 W_g=\overline{V_{\bar g}}-H_g .
\]
The entire correction is explicitly determined by the far-field derivative for the same incident plane. Then \(W_g\) is outgoing. The following statements hold.

1. With \(a,g\in C_c^\infty(O;\mathbb C)\), the boundary traces of \(V_a+W_g\) are dense in \(C^\infty(\Gamma;\mathbb C)\), in all derivative seminorms. In particular one can approximate any outgoing point multipole at any prescribed material interior point in every exterior smooth compact norm up to the wall and in every smooth far-field norm. At each stage at most four real wall variations, all on \(O\), suffice. No hypothesis is made on the physical conormal zeros or on the topology.
2. If all zeros of \(q:\Gamma\to\mathbb C\) are transverse (the list may be empty), every smooth complex Dirichlet trace is obtained **exactly** as the trace of \(V_a+W_g\) with global smooth controls. For a real analytic wall, analytic target traces admit analytic controls under the same hypothesis. More precisely, on a sufficiently small relatively compact strongly pseudoconvex complex neighborhood of the real wall, the corresponding map is onto the Banach space of holomorphic functions that are \(C^m\) up to its boundary, for each fixed integer \(m\ge2\). The neighborhood may be shrunk so the wall parametrization, target for the analytic application and conormal are defined beyond its closure.
3. Consequently at such a reference and for each \(z\in A\), some real first shape response among at most four has no analytic continuation from infinity to \(z\) along any *prescribed* path of compatible real Helmholtz germs to \(z\). Here the controls can first be chosen to synthesize the outgoing monopole at \(z\), independently of the path. For each path at least one of those responses fails along that path. The same controls work for this alternative on all paths; the failing response may depend on the path. This is an assertion about shape derivatives, not a reconstruction formula for the unknown unperturbed obstacle from its unperturbed far field alone.

## Proof

For smooth angular density \(h\), stationary phase on the unit sphere gives the incoming coefficient of \(H_k h\) in front of \(e^{-ikr}/r\) as \(-2\pi h(-\theta)/(ik)\), and the outgoing coefficient as \(2\pi h(\theta)/(ik)\). The expansion and the differentiated expansion have errors \(O(r^{-2})\). Equivalently one can use the spherical harmonic expansion and its fixed-mode phases. Thus \(H_g\) has exactly the incoming coefficient of \(\overline{V_{\bar g}}\) and \(W_g\) obeys the outgoing condition. Its boundary trace is \(-\bar qg-H_g|_\Gamma\). Dropping a common minus sign, it suffices to study the complex-linear operator
\[
                L(a,g)=qa+\bar q g+H_g|_\Gamma .                       \tag{1}
\]
The standard Hadamard formula used here follows by differentiating the material zero trace; the Eulerian derivative has boundary value \(-qv\), satisfies Helmholtz in \(G\), and is outgoing by differentiating on an enclosing sphere. Smooth dependence follows from the pulled-back exterior boundary problem.

**Density from one patch.** Let \(\lambda\) be a complex-linear continuous functional on \(C^\infty(\Gamma)\) annihilating (1) for controls in \(O\). It is a distribution on the compact wall. We have \(\lambda(qa)=0\) for every test supported there. Choose a smaller open disk \(O'\Subset O\) with \(q\ne0\); such a disk exists since zero Cauchy data on an open wall would imply \(U=0\) in \(G\). Then \(\lambda=0\) on \(O'\). Taking \(g=q t\) for tests \(t\) in \(O'\) shows that \(\lambda(H_{q t}|_\Gamma)=0\), since \(\bar q q t=q(\bar q t)\).

The densities \(h_{q t}\) as \(t\) ranges over \(C_c^\infty(O')\) are dense in complex \(L^2(S^2)\). Indeed \(V_{\overline{q t}}\) has arbitrary smooth compactly supported Dirichlet data \(-|q|^2\bar t\) there. The far-field map from those data has dense range. Green's identity with the physical reference total for incidence direction \(-\theta\) gives the far pattern for an outgoing Dirichlet datum \(b\) by integrating \(b\) against that total's conormal, up to a fixed nonzero normalization and sign. Hence a density orthogonal to all these far fields gives a Herglotz total with zero conormal on \(O'\). Its Dirichlet trace already vanishes, so zero extension across the patch and unique continuation give zero in \(G\). The entire incident Herglotz field is then outgoing and vanishes, and Fourier injectivity on the sphere forces its density zero. Antipodal conjugation in the definition of \(h_{q t}\) preserves density. The traces on \(\Gamma\) of Herglotz waves depend continuously from \(L^2(S^2)\) to \(C^\infty(\Gamma)\), so \(\lambda\) annihilates them all.

Push \(\lambda\) to the ambient distribution \(T\) defined by \(\langle T,\varphi\rangle=\lambda(\varphi|_\Gamma)\). Testing all Herglotz waves says its Fourier transform vanishes on the real frequency sphere (first almost everywhere, hence everywhere). The outgoing potential of \(T\) therefore vanishes near infinity by Rellich. The complement of \(\operatorname{supp}T\) is connected. Indeed the material and its exterior are connected and are joined through the free wall disk \(O'\); any further free wall point has such neighboring fluid or material. Unique continuation makes the potential vanish off \(\operatorname{supp}T\). Thus it is a distribution supported on the smooth hypersurface \(\Gamma\). Its Helmholtz image is \(-T\), of normal distribution order zero. In normal coordinates a distribution supported on the wall is locally a finite sum of derivatives \(\delta^{(j)}(n)\) with tangential distribution coefficients. If a highest coefficient is nonzero, the coefficient of the normal derivative two orders higher in its Helmholtz image is that same coefficient, from the normal second derivative. The lower-order normal and tangential terms cannot cancel it. The potential must vanish identically, hence \(T=\lambda=0\). Hahn–Banach proves density. Exterior Dirichlet continuity, elliptic regularity up to the smooth wall and the far-field representation give the claimed field and data approximations.

**Exact smooth controls.** The transverse zero set consists of finitely many \(x_1,\ldots,x_N\). Let \(P\) be a finite-rank smooth interpolation operator preserving values at those points (zero if the set is empty). The uncorrected row \(L_0(a,g)=qa+\bar qg\) has a linear right inverse on smooth functions with those values zero. It can be chosen with a loss of at most one derivative from \(C^{m+1}\) to \(C^m\). Near a zero use \((\Re q,\Im q)\) as smooth real coordinates \(y=(y_1,y_2)\) and write \(w(y)=\sum y_i\int_0^1\partial_i w(ty)\,dt\). Express \(y_i\) as linear combinations of \(q,\bar q\). Away from the zeros divide by the nonvanishing \(q\), and patch the local pairs with a smooth partition of unity. Applying this construction to \(w-Pw\) defines \(R_0\) with \(L_0R_0=\mathrm{Id}-P\), and maps smooth inputs to smooth pairs. Take any fixed \(m\ge2\). The correction \(g\mapsto H_g|_\Gamma\) is smoothing: the far field of the exterior solution with smooth Dirichlet data extends continuously from \(C^m(\Gamma)\) to \(L^2(S^2)\), and the Herglotz map has uniform bounds in all derivative norms on the wall. Hence on \(C^{m+1}(\Gamma)\),
\[
              L R_0=\mathrm{Id}-P+\text{a compact smoothing operator}. \tag{2}
\]
Its range is closed of finite codimension. The image of smooth pairs under \(L\) is dense in \(C^{m+1}\) by part 1 and smooth approximation. Its projection to the finite-dimensional quotient by the range in (2) is therefore onto. Given smooth target data, subtract finitely many smooth images landing in its quotient class and solve (2) for the difference in \(C^{m+1}\). The resulting preimage is smooth by (2), since the target, \(P\) and the correction remainders there are smooth. Applying \(R_0\) and adding the finite pairs gives a single smooth pair by linearity. This proves part 2 in the smooth case.

**Analytic controls at a fixed wall.** Complexify the compact analytic surface to a narrow conjugation-invariant Stein tube and choose a smaller smooth strongly pseudoconvex tube \(\mathcal D\) compactly inside it. For example use a sufficiently small sublevel of the squared length on the Grauert tube of its real analytic metric. The real inclusion \(X:\Gamma\to\mathbb R^3\), \(q\), and \(q^\#(\zeta)=\overline{q(\bar\zeta)}\) extend holomorphically beyond the chosen closure. The conormal is analytic by analytic boundary regularity for the Dirichlet problem. At a real transverse zero the holomorphic differentials of \(q,q^\#\) are independent since the real gradients of \(\Re q,\Im q\) are independent. By compactness and local holomorphic inversion, shrink the tube so their only common zeros in its closure are the simple real points \(x_i\). Put \(X_m=\mathcal O(\mathcal D)\cap C^m(\bar{\mathcal D})\) with its \(C^m\) norm. The restrictions of ambient polynomials in the real coordinates are dense in \(L^2(\Gamma)\) by uniform polynomial approximation on the embedded real compact surface, and are in \(X_m\). Conjugation with the real structure preserves \(X_m\).

There is a bounded linear division \(R_0:X_m\to X_m^2\) with \(L_0R_0=\mathrm{Id}-P\), where \(\bar q\) in \(L_0\) now denotes its holomorphic representative \(q^\#\). Here \(P\) may use fixed polynomials interpolating values at the finitely many points. To see this, for \(w(x_i)=0\) first divide holomorphically on small inner polydiscs in coordinates \((q,q^\#)\) by the preceding integral Taylor formula, with derivative bounds furnished by Cauchy on slightly larger inner polydiscs. Away from the zeros initially use the smooth pair
\((\overline q\,w,\overline{q^\#}\,w)/(|q|^2+|q^\#|^2)\), with bars here denoting pointwise conjugation. Glue by smooth cutoffs to a pair \(A,B\) equal to holomorphic pairs near the zeros. Then \(qA+q^\#B=w\), and
\(\bar\partial A=q^\#\eta,\ \bar\partial B=-q\eta\) for a closed \((0,1)\)-form \(\eta\), zero near the common zeros. Its \(C^m\) norm is bounded by \(C_m\|w\|_{C^m}\): outside the inner polydiscs differentiation by \(\bar\partial\) falls only on the smooth fixed coefficients and cutoffs. A bounded \(\bar\partial\) solution operator on the strongly pseudoconvex Stein domain supplies \(u\) with \(\bar\partial u=\eta\) and the same \(C^m\) bound. Then \(A-q^\#u,B+qu\) give the desired holomorphic division. See the strongly pseudoconvex estimate in Theorem 23 of [Fornæss, Forstnerič and Wold](https://users.fmf.uni-lj.si/forstneric/papers/2020Approximation.pdf).

For \(g\in X_m\), \(H_g\circ X\) is uniformly bounded on a slightly larger tube by \(C\|g\|_{X_m}\), since \(X\) extends there and the angular \(L^2\) bound is controlled by the real wall values. Thus this correction is compact into \(X_m\). Formula (2) holds there, making the image of \(L:X_m^2\to X_m\) a subspace containing a closed finite-codimensional subspace and hence itself closed. For a continuous functional \(\lambda\) annihilating the image, use \(a\) arbitrary and \(g=qt\) as before. The far fields produced by \(-|q|^2\bar t\), now \(t\in X_m\) on the real slice, are still dense in \(L^2(S^2)\). Multiplication by \(|q|^2\), nonzero almost everywhere, has dense range on \(L^2(\Gamma)\), and polynomial restrictions are dense there. The wall-to-far map is continuous from \(L^2(\Gamma)\) by the smooth conormal kernel in Green's identity, and its range is dense by the preceding Cauchy uniqueness argument. It follows that \(\lambda\) annihilates all Herglotz traces as members of \(X_m\), by continuity into that norm. Returning to (1) gives \(\lambda(qa+q^\#g)=0\), so the division just proved puts \(\lambda\) in the span of the evaluations at \(x_i\). No nonzero linear combination of these evaluations annihilates all Herglotz waves. Indeed the resulting finite sum of point sources would have zero far field; continuation in the connected punctured space and the individual monopole singularities force every coefficient zero. This proves \(\lambda=0\), and closed range proves surjectivity.

For an outgoing multipole with pole at \(z\in A\), its trace is smooth, and analytic on a sufficiently small complex wall tube in the analytic case. Uniqueness of the outgoing exterior problem identifies the synthesized field with the chosen multipole on \(G\). If all the real first responses used for the monopole continued along the same real path to \(z\), their conjugates would too, and the explicit Herglotz correction is entire. Their combination would remove the pole by continuation through connected punctured real neighborhoods, which is impossible. This proves the final assertion. The unit plane and smooth full-wall conditions remain those of the original problem throughout.

