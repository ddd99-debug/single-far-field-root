# Attempt 3. Positive wall traces, the exact plane and the spherical correction

This is an exploratory calculation for the two-vortex alternative, not an independently verified resolution. The input used here differs from the oriented current calculation in attempt 2. Strict sign of a *single common projection* on both walls comes from a closed nodal curve. It makes positive real tests possible, while the other quadrature and the sine kernel still enter their measured values.

## Why one cannot start from a contradiction with positivity

For example a positive constant multiple of surface area on each of two concentric spheres of radii $\pi/k,2\pi/k$ has zero Fourier transform on $|\xi|=k$ even on each sphere separately, since the transform there is $4\pi R^2\sin(kR)/(kR)$. These measures are not presented as pressures for the plane or as an example at the target spectral position.

More strongly, in any hypothetical sign-changing case let $v=\Re(cu)$ be as in the dichotomy. The compact negative nodal domain is the region obtained by rotating the bounded inside of the interior Jordan nodal circle. It stays off the axis and has a smooth wall. On this region $-v$ is a positive Dirichlet ground state at $k^2$. Its inward derivative is strictly positive and has zero Fourier transform as a wall measure on the frequency sphere by Green. Thus positive nonradiating densities would already occur on an additional interior surface. Positivity needs an input from the actual exterior.

## Exact physical test on both complete walls

Let $P_D h=z$ denote the full far amplitude, in $e^{ikR}/R$ units, of the exterior outgoing solution with Dirichlet data h. Test data h can be complex and need not be physical illuminations. Write $f=F/(4\pi)$ for the *common* scattered amplitude. The following identity uses both branches of Green's formula:
\[
 \int_{\Gamma_D} q_D\,\Re h\,dS
     =2\pi\big(z(-d)+\overline{z(d)}\big)+ik\langle z,f\rangle,          \tag{1}
\]
with inner product conjugate-linear first. Indeed for the outgoing test V, the bilinear Green pairing against the physical total gives $\int q_D h=4\pi z(-d)$. The pairing against the conjugate total gives $\int\bar q_D h=4\pi z(d)-2ik\langle f,z\rangle$. To check the constants use $V\partial_R U-U\partial_R V$ at a large sphere. The two outgoing terms cancel in the limit. The conjugate scattered term instead contributes $-2ik\int\bar f z$. For the plane, integrate the circle average in $t=\omega\cdot d$. The leading expression is $ikR\int(t-1)e^{ikR(1+t)}z(\omega)\,d\omega$. The endpoint at $1$ vanishes, the endpoint at $-1$ gives $4\pi z(-d)$, and the remaining terms tend to zero by integration by parts, using differentiated smooth angular asymptotics. The opposite plane exchanges the endpoints. Conjugate the second pairing and average the two equalities. This proves (1).

Equivalently the exact interior identity is
\[
 S_D^+q_D(x)=p(x),\quad x\in D,\qquad
 S_D^+q(x)=\int_{\Gamma_D}\frac{e^{ik|x-y|}}{4\pi|x-y|}q(y)\,dS_y .
\]
In fact the extension by zero of $U_D$ has Helmholtz source $q_D dS_D$. Subtract p and use the outgoing fundamental solution, with source minus the delta, and free outgoing uniqueness. In particular $4\pi f=-\widehat{q_DdS_D}(k\omega)$ with Fourier sign minus. For an interior monopole at x the two real kernels have exact values
\[
 \begin{split}
 I(x)&=\int_{\Gamma_D} q_D(y)\frac{\sin(k|x-y|)}{4\pi|x-y|}\,dS_y
       =-\frac{k}{4\pi}\int_{\mathbb S^2} e^{ik\omega\cdot x}f(\omega)\,d\omega,\\
 \int_{\Gamma_D} q_D(y)\frac{\cos(k|x-y|)}{4\pi|x-y|}\,dS_y
       &=p(x)-i I(x).
 \end{split}                                                         \tag{2}
\]
Use spherical integration of the plane for the first formula. The first formula holds at every x, the second uses $x\in D$. In particular (1) is not a test on the first real component of a single layer with the regular sine component dropped.

For any two tests with $\Re h_D\ge0$ on the respective complete walls and at least one real part not identically zero, put $z=P_A h_A-P_B h_B$. If the two-vortex match exists, then for its **same** c,
\[
 \Re\left[c\left(2\pi\{z(-d)+\overline{z(d)}\}
                        +ik\langle z,f\rangle\right)\right]>0 .        \tag{3}
\]
Indeed integrate the two strict signs of the dichotomy against these real parts. Thus zero in the convex hull of finitely many displayed complex values rules out this branch. With real boundary data the values are just $4\pi z(-d)$, so equal directional amplitudes for one such pair suffice. Only positivity of *test* data is used here. Replacing the incident plane by a mixture changes the angular functional even if the same radiation convention is kept.

## Eliminating the unknown common amplitude by a simultaneous bound

The following version only uses the geometry, shell eigenspace and test data. Use the complex span $\mathcal H$ of the far amplitudes
\[
             -\frac1{4\pi}\int_{\Gamma_B} e^{-ik\omega\cdot y}
                 \partial_{\nu_B}w(y)\,dS_y,\qquad w\in E_k .
\]
Let $\Pi$ be orthogonal projection onto this entire finite-dimensional subspace and let $\ell\in\mathcal H$ reproduce evaluation at d, meaning $\langle\ell,g\rangle=g(d)$ for $g\in\mathcal H$. These definitions need no injectivity of the far map. The physical f belongs to this space without assuming an upper multiplicity. The optical relation $4\pi\Im f(d)=k\|f\|^2$ follows by using $h=p|_{\Gamma_D}$ with $z=-f$ in the two Green pairings above, also using that $\int\bar q_D p$ is the conjugate of $\int q_D\bar p$ as obtained by the single-layer far formula. Thus
\[
          \left\|f-\frac{2\pi i}{k}\ell\right\|
                       =\frac{2\pi}{k}\|\ell\| .
\]
In (3) the complex value divided by $2\pi$ consequently belongs to the closed disk with center and radius
\[
 m(z)=z(-d)+\overline{((I-\Pi)z)(d)},\qquad
 r(z)=\|\Pi z\|\,\|\ell\| .                                           \tag{4}
\]
In particular if for every $|c|=1$ at least one admissible test difference has
$\Re(c m(z))+r(z)\le0$, then the double-vortex branch is impossible. A finite list suffices whenever the resulting closed arcs cover the unit circle. For instance the tests can use point sources in the respective materials with nonnegative real traces, checked directly on the two given walls. They need not have the same source inside both materials. The center shift in (4) depends on retaining the pure incident functional and its unitarity relation. This is a sufficient certificate. Failure of coverage says nothing about existence, as the same f must realize every test.

## A check that the real positive tests have content

For a sphere of radius R with $x=kR\ge3$ an explicit **strictly positive real test** on that one wall has zero far amplitude at $-d$. This check does not require the complementary signs of NIC32-1. The full set of three test values actually surrounds zero, so the exclusion persists for all sufficiently close smooth obstacles in the sense of two-sided inclusion between concentric balls. The claim here excludes only the double-vortex alternative when either wall has this property. No assumption that either wall is near a sphere enters (1)–(4).

Use the center as origin, as translations introduce one common nonzero scalar in the evaluation. Put $\eta=1+\cos\theta$ in the boundary variable with polar direction d. For real polynomial data g let $m(g)=(P_D g)(-d)/(P_D1)(-d)$. The outgoing solution with boundary data the Legendre polynomial $P_j$ is its product with $h_j^{(1)}(kr)/h_j^{(1)}(x)$. Hence $m(P_j)=i^j h_0^{(1)}(x)/h_j^{(1)}(x)$ by the Hankel far asymptotic and $P_j(-1)=(-1)^j$. To see directly the identities needed below, use $h_0=-ie^{ix}/x,\ h_1=-i(1+i/x)h_0,\ h_{j+1}=(2j+1)h_j/x-h_{j-1}$ for the outgoing radial solutions. With $t=x^2,\ D_2=t^2+3t+9,\ D_3=t^3+6t^2+45t+225$, these give
\[
 m(P_1)=\frac{-t+ix}{1+t},\quad
 m(P_2)=\frac{t(t-3-3ix)}{D_2},\quad
 m(P_3)=\frac{-t^3+15t^2+ixt(6t-15)}{D_3}.
\]
In particular $m(\eta)=(1+ix)/(1+t)$. From $\eta^3=2P_0+18P_1/5+2P_2+2P_3/5$ we get the imaginary sign already used for another purpose in NIC32-1, and also the intercept
\[
\begin{split}
 \Im m(\eta^3)
 &=\frac{x(36450+12420t-900t^2-210t^3-30t^4)}
                  {5(1+t)D_2D_3}<0,\\
 \Re m(\eta^3)-x^{-1}\Im m(\eta^3)
 &=-\frac{6(2t^3+27t^2+279t+540)}{D_2D_3}<0 .
\end{split}
\]
The first numerator in parentheses is negative at $t=9$ and its derivative is strictly negative thereafter. Set $\lambda=-\Im m(\eta^3)/\Im m(\eta)>0$ and $\delta=-\Re m(\eta^3)+x^{-1}\Im m(\eta^3)>0$. Then
\[
             h=\delta+\lambda\eta+\eta^3>0,\qquad m(h)=0 .
\]
The positive coefficients and real independence of $1,m(\eta)$ put zero strictly inside the triangle of the three original complex values. In particular no physical pressure projection can have a fixed strict sign over the wall.

For completeness consider arbitrary legal smooth bodies between the concentric radii $R-\epsilon,R+\epsilon$ with $\epsilon\to0$. Extend the three polynomial data by fixed smooth functions equal to $1,\eta,\eta^3$ on an annulus containing all late walls, where the cosine is taken in the radial direction from the fixed center. Use smooth radial cutoffs supported away from the center. Subtract the respective compact extension from the outgoing solutions. The resulting outgoing solutions have zero traces and fixed smooth compact volume forcing restricted to the varying exteriors. They converge on remote compact annuli to the corresponding solution for the sphere, with their far values converging at $-d$.

Here is the compactness argument. On a large fixed ball outside the forcing and the moving walls use the zero extensions of the subtracted solutions into their own obstacles, with the exact outgoing DtN condition at the large sphere. The real part of the weak energy form controls the squared $H^1$ norm up to a constant times the squared $L^2$ norm uniformly. Indeed the real part of the outgoing DtN is bounded above as a quadratic form by a constant times boundary $L^2$ at this fixed sphere, by its diagonal coefficients $k h_j^{(1)\prime}(kR_*)/h_j^{(1)}(kR_*)=-(j+1)/R_*+O(1)$ at fixed $R_*$. This last estimate follows also from $h_j'=h_{j-1}-(j+1)h_j/x$ and the fixed-argument large-degree Hankel asymptotic. Apply the fixed-ball trace inequality. If norms diverge, normalize by them, pass weakly in $H^1$ and strongly in $L^2$, and test off the closed limiting ball of radius R. The limit vanishes inside that ball and has zero trace on its sphere. By approximation in the smooth annulus the limiting equation has the true outer radiation operator and zero right side. Exterior uniqueness forces the zero limit, contradicting the uniform form bound. With bounded norms the same passage gives the inhomogeneous spherical problem. Interior smooth convergence on a fixed remote annulus follows by elliptic regularity, and the far coefficients converge by the Green formula on a sphere there. This uses no derivative estimates on the moving boundaries.

Consequently the three values still surround zero, and a positive combination with a strictly positive constant term yields the required test on the moving wall. This verifies a useful feature of (3) even when the actual sign distribution on the complementary boundary is unknown. This calculation concerns a test of the general mechanism, not a reduction of arbitrary pairs to a spherical family.

## Remaining obstruction

I have no proof that the real nonnegative test cones intersect nontrivially, or contain a nontrivial zero test, on all legal pairs in the unresolved spectral position. In particular I have not ruled out strict separation for the two sets of angular values. Formula (4) gives an independent sufficient covering test but there is no proof of that covering for general normal-thickness shells. The positivity countertest at the start and the angular correction in (1) prevent the two immediate shortcuts. R998 neither has the stipulated plane alone nor the required lower count.
