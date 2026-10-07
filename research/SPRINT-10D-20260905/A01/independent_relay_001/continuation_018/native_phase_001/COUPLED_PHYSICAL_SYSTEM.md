# Full physical continuation equations and the next exact test

RH_MODE=RETHLAS_ONLY. Author derivation; original target UNRESOLVED. This file keeps both entire source reproductions. It is not an asserted solution.

## 1. Exact zeroth-order system

Use Phi_k(x)=e^{ik|x|}/(4pi|x|), and for each entire smooth boundary Gamma_j=partial D_j let S_j be its single-layer potential. The support audit reconstructs
\[
U_j=p-S_jq_j,\qquad S_jq_j=p\text{ throughout }D_j,
\]
where q_j is necessarily the actual exterior normal derivative of U_j. At interior Dirichlet resonances it is essential to impose the entire interior equality rather than only its boundary trace.

If h is above both obstacles, equal far fields are equivalent to
\[
S_1q_1(\cdot,h)=S_2q_2(\cdot,h),
\tag{C0}
\]
together with both interior reproduction equations. No connectedness of the common exterior is presumed. All moments and fields below are attached to complete sheets, including hidden portions.

## 2. First shape and density variation, fully coupled

Use a fixed normal graph Gamma_{j,t}: y_t=y+t v_j(y)nu_j(y)+O(t²), with v_j real. Let J_{j,t} be its surface Jacobian, q_{j,t}(y_t) its physical density, and
\[
\rho_j=\left.\partial_t(q_{j,t}(y_t)J_{j,t})\right|_0
=\dot q_j+H_jv_jq_j.
\]
Let \(\mathcal D_j g(x)=\int_{\Gamma_j}\partial_{\nu_y}\Phi_k(x-y)g(y)dS_y\) be the double layer. Ordinary differentiation of the nonsingular integral at every fixed x away from Gamma_j gives
\[
\dot S_jq_j=S_j\rho_j+\mathcal D_j(v_jq_j).
\]
Thus continuation of the TWO full interior identities requires
\[
S_j\rho_j+\mathcal D_j(v_jq_j)=\dot p
\quad\text{throughout }D_j,\qquad j=1,2.
\tag{C1-int}
\]
Continuation of the common far field requires equality, for every observation direction theta, of
\[
\int_{\Gamma_j}e^{-ik\theta\cdot y}
[\rho_j-ik(\theta\cdot\nu_j)v_jq_j]\,dS_y.
\tag{C1-ff}
\]
These are complex equations with real v_j; densities rho_j remain complex. They cannot be replaced by separately fitted far-field moments. For the original fixed incidence, dot p=0; for a proposed auxiliary-to-plane path, dot p is its actual specified derivative.

The derivative total field is
\[
W_j=\dot p-S_j\rho_j-\mathcal D_j(v_jq_j).
\]
It vanishes inside D_j by (C1-int). With the usual exterior-minus-interior double-layer jump +g (for our Phi and outward obstacle normal), its exterior trace is -v_jq_j, agreeing with the direct geometric chain rule. This derivation never assumes that the normal derivative is nonzero.

## 3. Second variation as an exact repair condition

Choose graphs y_t=y+t v_jnu_j+t²b_jnu_j/2+o(t²) with real b_j, and let sigma_j be the second derivative at zero of the density times surface Jacobian. Differentiating at fixed interior x gives the necessary equations
\[
S_j\sigma_j+
\mathcal D_j(2v_j\rho_j+b_jq_j)
+\int_{\Gamma_j}\partial_{\nu_y}^2\Phi_k(x-y)\,v_j^2q_j\,dS_y
=\ddot p(x),\quad x\in D_j.
\tag{C2-int}
\]
Here partial_nu_y² denotes the second directional derivative along the fixed normal vector of the original graph; it does not differentiate the normal itself. The normal-graph Jacobian and physical density variations are already included in rho_j,sigma_j.

Their far-field counterparts are equality between j=1,2 of
\[
\int_{\Gamma_j}e^{-ik\theta\cdot y}
[\sigma_j-ik(\theta\cdot\nu_j)(2v_j\rho_j+b_jq_j)
-k^2(\theta\cdot\nu_j)^2 v_j^2q_j]\,dS_y.
\tag{C2-ff}
\]
There is no approximation in these derivatives under the stated twice differentiable family assumptions. At fixed interior points all kernels are smooth, so these formulas follow from ordinary differentiation under an integral over a compact smooth surface. Existence of velocities and densities satisfying these equations to all orders, convergence, and a full physical path remain distinct obligations.

## 4. Why the performed repairs do not yet solve these equations globally

The original fixed-plane identities contribute an exact outgoing DtN condition but no new data after equality is known. The support's factorial flux sequence prevents adding a uniform compact-source coercivity estimate. The phase-rotated whole-field repair proves that two scalar phase-trace conditions can coexist with an exact coefficient-one plane plus outgoing radiation. It therefore cannot substitute for (C1-int) on both full interiors, much less for (C0) on actual distinct obstacles.

At a real spherical base, (C1-int) and the real velocities force real derivative traces and the verified obstruction applies. At the critical dipole base, keeping the exact second-order equations defeats quadratic delayed insertion. At a general physical base q_j has variable phase, and none of those real-trace reductions follows.

## 5. A specific next executable, retaining the full angular tail

A more difficult auxiliary starting field is the complex dipole
\[
q_0(x)=j_1(k r)\frac{x_1+i x_2}{r},
\]
with the dipole axis chosen perpendicular to the fixed incident-direction frame so that the prescribed d is the z-axis in this notation. More simply choose coordinates with d=e_z and the dipole moment e_x+i e_y; this chooses an auxiliary source relative to the fixed d, not a different physical incident wave. Use its first two full zero spheres. Its normal phase varies with azimuth, and it has critical poles. This retains a real two-wall geometry while removing the globally real base.

For incidence insertion q0+t(p-q0), isolate the azimuthal m=0 and m=2 pieces of W. Their inner-sphere traces must be f(mu) and conjugate(f(mu)), respectively, where mu=cos theta and smooth real wall velocities require
\[
f(\mu)=(1-\mu^2)g(\mu),\qquad g\in C^\infty([-1,1];\mathbb C).
\]
The incident -q0 term has m=1 and zero trace on both base spheres; it does not alter this pair of equations.

Let T_m^{a,b} be the exact outgoing propagation operator between the two spheres in azimuthal sector m, diagonal in associated Legendre functions P_l^m with multiplier h_l^(1)(kb)/h_l^(1)(ka). No Hankel denominator vanishes on the positive real axis, by its j/y Wronskian. The two trace-phase equations imply the exact infinite-dimensional range equation
\[
(T_2^{a,b}-\overline{T_0^{a,b}})\,\bar f
=\bar p_b-\overline{T_0^{a,b}}\bar p_a,\qquad
p_r(\mu)=e^{ikr\mu}.
\tag{NEXT}
\]
Here the bar on T_0 conjugates its kernel/multipliers, not the input. Derivation: the m=0 outer trace is p_b+T_0(f-p_a); the m=2 field has no incident component and outer trace T_2 bar f. Reality of the normal velocity on the outer sphere equates the latter to the conjugate of the former.

The next exact test is to determine whether the full right-hand side of (NEXT) lies in the range on the stated pole-divisible smooth class with enough coefficient control to define an outgoing W throughout r>a. Finite matrices or vanishing residuals cannot answer that range question. If a full derivative exists, (C2-int) and (C2-ff) are the next necessary physical continuation tests, not a claim that a finite deformation reaches p. This test is a concrete future calculation, not a completed construction in this round.

## First open arrow

For arbitrary admissible D_1,D_2 and their full smooth source densities,
\[
\boxed{
S_jq_j=p\ \text{in each }D_j,\quad
S_1q_1=S_2q_2\ \text{on one full plane above both}
\quad\Longrightarrow\quad D_1=D_2 .
}
\]
This implication remains unproved. An exact distinct solution of the displayed premise would instead resolve alternative B. The performed work establishes neither outcome.

