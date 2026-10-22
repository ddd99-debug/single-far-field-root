# Auxiliary toroidal seed: exact construction at the prescribed wavenumber

The illumination in this construction is a specified smooth Herglotz wave, not the required coefficient-one plane wave. The obstacles are admissible for the original geometric class, but the construction is not alternative B. Its purpose is to test a mechanism with phase winding and no complex zeros inside the disagreement shell.

# definition def:toroidal_herglotz_field

Choose an orthonormal coordinate system with its third axis equal to the originally prescribed $d$, and write $(\rho,\phi,z)$ for cylindrical coordinates. Fix an integer $m\ge1$. For $R>0$ and $\eta\in[-k,k]$ put $\kappa(\eta)=\sqrt{k^2-\eta^2}$. Define
\[
F_R(\rho,z)=R\int_{-k}^{k}
J_m(R\kappa)J_m(\rho\kappa)e^{i\eta z}\,d\eta,
\qquad q_R=e^{im\phi}F_R(\rho,z).
\tag{T1}
\]
Here $J_m$ is the usual Bessel function of integer order, defined by its entire series.

# lemma lem:torus_field_is_entire_herglotz

## statement

The function $q_R$ is an entire Helmholtz solution at the prescribed $k$. It is the Herglotz wave with real analytic angular density
\[
g_R(\omega)=\frac{kR}{2\pi i^m}
J_m\!\left(kR\sqrt{\omega_1^2+\omega_2^2}\right)
e^{im\phi_\omega},
\qquad q_R(x)=\int_{S^2}g_R(\omega)e^{ikx\cdot\omega}\,dS(\omega).
\tag{T2}
\]
The apparently undefined polar factor extends real analytically at the poles. For real $\rho,z$, $F_R$ is real.

## proof

The series for the product in (T2) is a locally uniformly convergent series of polynomials of the form
\[
\frac{(-1)^j(kR/2)^{2j+m}}{j!(j+m)!}
(\omega_1+i\omega_2)^m(\omega_1^2+\omega_2^2)^j.
\]
It gives the claimed analytic extension. Integrating the plane wave in its azimuthal variable uses the exact identity
\[
\int_0^{2\pi}e^{im\psi}e^{it\cos(\psi-\phi)}\,d\psi
=2\pi i^m e^{im\phi}J_m(t).
\]
With $\eta=k\omega_3$ and $dS=d\psi\,d\eta/k$, this proves (T1)--(T2), including their constants. Differentiation under the integral makes $q_R$ entire and gives $(\Delta+k^2)q_R=0$. Finally the integrand's Bessel product is even in $\eta$, so the sine part of $e^{i\eta z}$ integrates to zero. Hence $F_R$ is real.

# Standard Bessel facts and source boundary

The integer-order integral identity above is equivalent to NIST DLMF 10.9.2. For fixed integer $m$ and real $t\to+\infty$, with $\alpha_m=m\pi/2+\pi/4$, the complete estimates used below are
\[
J_m(t)=\sqrt{\frac2{\pi t}}\cos(t-\alpha_m)+O_m(t^{-3/2}),
\qquad
J_m'(t)=-\sqrt{\frac2{\pi t}}\sin(t-\alpha_m)+O_m(t^{-3/2}).
\tag{T3}
\]
In particular $|J_m(t)|+|J_m'(t)|\le C_m\min(1,t^{-1/2})$ for $t>0$.

`paper_id=NIST_DLMF_Chapter10`; `theorem_id=10.9.2, 10.17.3, 10.17.9`; `arXiv id`: not applicable. Sources: https://dlmf.nist.gov/10.9 and https://dlmf.nist.gov/10.17, saved locally and read with their fixed-order and positive-real-argument hypotheses. These are standard special-function formulas. They also follow directly by applying the one-dimensional stationary-phase expansion at the two nondegenerate critical points of the displayed integer-order Fourier integral; differentiation inserts its smooth cosine amplitude. The bounds near zero follow from the entire series. No large-order or complex-argument uniformity is needed for this seed construction.

# lemma lem:large_ring_tube_limit

## statement

For every fixed $B>0$, uniformly for $|s|,|z|\le B$,
\[
F_R(R+s,z)\longrightarrow J_0\!\left(k\sqrt{s^2+z^2}\right)
\quad\hbox{in }C^1\quad(R\to\infty).
\tag{T4}
\]

## proof

Set $\eta=k\cos\theta$, so $\kappa=k\sin\theta$. Then
\[
F_R(R+s,z)=R\int_0^\pi\kappa
J_m(R\kappa)J_m((R+s)\kappa)e^{ikz\cos\theta}\,d\theta.
\tag{T5}
\]
Take $R>2B+1$. The integrand and its first derivatives in $s,z$ are uniformly bounded on this whole interval, independently of $R$. For example, when $R\kappa\ge1$ the two Bessel bounds in (T3) give $R\kappa|J_m(R\kappa)J_m((R+s)\kappa)|\le C$; the $s$ derivative inserts another factor $\kappa$ and a bounded derivative with the same decay. When $R\kappa<1$, boundedness of the Bessel functions and derivatives gives the same conclusion. Thus the two endpoint intervals of length $R^{-1/2}$ contribute $O(R^{-1/2})$ in $C^1$.

On the remaining interval both arguments tend uniformly to infinity. Multiplying (T3), including its derivative estimate, gives the following expression up to an error bounded in $C^1_{s,z}$ by $C/(R\kappa)$:
\[
\frac1\pi\sqrt{\frac R{R+s}}
\left\{\cos(s\kappa)+\cos\big((2R+s)\kappa-2\alpha_m\big)\right\}
e^{ikz\cos\theta}.
\tag{T6}
\]
The error integral is $O((\log R)/R)$, since $\int_{R^{-1/2}}^{\pi-R^{-1/2}}(\sin\theta)^{-1}\,d\theta=O(\log R)$. The first-derivative estimates can be obtained either by differentiating (T5) and using both formulas in (T3), or by the product rule in (T6); the prefactor derivative is $O(R^{-1})$.

The integral of the oscillating second cosine in (T6) is $O(R^{-1/2})$, also after a first $s$ or $z$ derivative. Here the amplitudes in the expressions $a(\theta;s,z,R)e^{2ikR\sin\theta}$ have uniformly bounded first two derivatives on $[0,\pi]$. One elementary estimate is to remove $|\theta-\pi/2|<R^{-1/2}$, whose integral has that bound, and integrate by parts on its complement using phase derivative $2kR\cos\theta$. The boundary terms and the derivative of $1/\cos\theta$ give $O(R^{-1/2})$; the remaining amplitude term is $O((\log R)/R)$. Adding back the endpoint intervals changes the estimate by the same permitted error.

The nonoscillating term converges in $C^1$ to
\[
\frac1\pi\int_0^\pi
\cos(ks\sin\theta)e^{ikz\cos\theta}\,d\theta
=J_0\!\left(k\sqrt{s^2+z^2}\right).
\]
The equality is the circular plane-wave integral: pairing opposite signs of the sine coordinate in its full $2\pi$ integral gives the left side. This proves (T4).

# lemma lem:two_analytic_toroidal_zero_boundaries

## statement

Let $a<b$ be two consecutive positive zeros of $r\mapsto J_0(kr)$. For all sufficiently large $R$, the zero set of $F_R$ has two real analytic simple closed curves in the meridian plane, one close to the circle $(\rho-R)^2+z^2=a^2$, the other close to its counterpart of radius $b$. They bound nested disks contained in $\rho>0$, and $F_R$ is nonzero in the annulus between them. Its normal derivative is nonzero on both curves.

## proof

Positive zeros of $J_0$ exist by its fixed-order oscillatory asymptotic. They are simple, since the Bessel ordinary differential equation and uniqueness would otherwise force $J_0$ to vanish identically. Choose a small $\varepsilon>0$ with disjoint bands $[a-\varepsilon,a+\varepsilon]$ and $[b-\varepsilon,b+\varepsilon]$, with $a-\varepsilon>0$, on each of which the radial derivative of $J_0(kr)$ is bounded away from zero. Its endpoint signs are opposite on each band, and it is bounded away from zero between the bands.

In polar meridian coordinates $(\rho-R,z)=(t\cos\vartheta,t\sin\vartheta)$, the uniform $C^1$ convergence proves, for every sufficiently large $R$, the same endpoint signs and radial derivative bounds. For each $\vartheta$ there is exactly one root $t_{1,R}(\vartheta)$ in the first band and one $t_{2,R}(\vartheta)$ in the second. The real analytic implicit function theorem makes them real analytic periodic functions. The resulting polar graphs are embedded simple closed curves and bound star-shaped disks around $(R,0)$. They are nested because their radial bands are disjoint. Take also $R>b+\varepsilon$, so their disks lie strictly in $\rho>0$.

There are no other zeros between the curves: away from the bands this follows from the uniform sign bound, and inside either band from strict radial monotonicity. On each zero curve the nonzero radial derivative implies nonzero full meridian gradient and hence a nonzero normal derivative.

# theorem thm:auxiliary_toroidal_pair_with_zero_free_disagreement

## statement

At the originally prescribed $k>0$, and for every fixed integer $m\ge1$, there are sufficiently large radii $R$ for which the explicitly defined entire Herglotz field $q_R$ in (T1)--(T2) has two distinct nested bounded real analytic solid-torus obstacles $D_{1,R},D_{2,R}$ with connected exteriors and with $\overline{D_{1,R}}\subset D_{2,R}$, such that:

1. $q_R$ vanishes on both obstacle boundaries, so both obstacles have exactly zero scattered field for this same auxiliary illumination.
2. $q_R$ never vanishes in $V_R=D_{2,R}\setminus\overline{D_{1,R}}$.
3. Its phase winds by $m$ along a longitudinal circle in $V_R$, and its real and imaginary parts there are independent Dirichlet eigenfunctions at $k^2$.
4. Its complex normal derivative is nowhere zero on either boundary, and $\lambda_1(V_R)<k^2$.

The illumination $q_R$ is a smooth Herglotz superposition and is not the required coefficient-one traveling plane wave. This is an auxiliary starting construction, not alternative B.

## proof

Revolve the two meridian disks from the preceding lemma around the axis $d$ to obtain $D_{1,R},D_{2,R}$. Their closures avoid the axis. The polar-graph construction and revolution give bounded real analytic embedded torus boundaries and the strict inclusion of closures. Each exterior is connected: the complement of its meridian disk in the half-plane $\rho\ge0$ is connected and has access to the axis, since the closed disk lies strictly within $\rho>0$. A meridian path at fixed azimuth connects any exterior point to the axis, and the axis connects to infinity. The obstacle interiors are also connected solid tori.

The Herglotz field is entire and has zero trace on both surfaces. Taking scattered field zero therefore gives the sound-soft solution for this auxiliary incident field; the zero field satisfies Sommerfeld radiation exactly. Between the two boundaries $F_R$ has one fixed nonzero real sign, while $e^{im\phi}$ is nonzero. This proves the absence of complex zeros. A circle at fixed meridian point has $q_R=F_R e^{im\phi}$ and winding $m$.

On either boundary the normal is meridional. Consequently $\partial_\nu q_R=e^{im\phi}\partial_\nu F_R$ is nonzero. In $V_R$, the two real functions $F_R\cos(m\phi)$ and $F_R\sin(m\phi)$ satisfy Helmholtz and zero Dirichlet boundary conditions and are linearly independent. Smoothness gives their $H^1_0$ membership.

Finally, the real function $F_R$, viewed as azimuthally constant on $V_R$, is also a nonzero $H^1_0(V_R)$ function. The separated equation for $q_R$ gives
\[
\left(\Delta+k^2-\frac{m^2}{\rho^2}\right)F_R=0.
\]
Integration by parts yields its Rayleigh quotient
\[
\frac{\int_{V_R}|\nabla F_R|^2}{\int_{V_R}F_R^2}
=k^2-m^2\frac{\int_{V_R}\rho^{-2}F_R^2}{\int_{V_R}F_R^2}<k^2.
\]
The variational principle gives the last assertion. For fixed $R$, the smooth spherical density in (T2) gives $q_R(x)=O(1/|x|)$ by stationary phase at the two stationary points of the spherical plane-wave phase, uniformly in observation direction. Thus it cannot equal the target plane wave, whose modulus is one. The representation (T2) specifies the altered illumination exactly; none of these conclusions asserts continuation to the original plane wave.
