# Bounded hostile audit of the bounded-dark moment bridge

Date: 2026-09-08. Independent author-side audit; no native verifier.
Reviewed: continuation_004/resonant_shape_attack/BOUNDED_DARK_MOMENT_BRIDGE_WORKING.md.
The working source was not edited. This audit assumes the separately supplied off-zero finite-jet phase theorem only in its explicitly stated form; it audits that theorem's application, not its proof.

## Disposition

No actual premise gap or mathematical failure was located in the bridge, conditional on the full synchronous-screen foundations and the stated off-zero finite-jet theorem. The two successive normalizations are justified, their limiting distribution cannot vanish, and the C^(J+1) dual bound is adequate for the varying-R kernel limit. Compactness supplies a fixed radial interval without any rate or expansion for the bounded effective amplitudes.

One statement clarification is needed: section 1 should explicitly say that the exclusion holds for all sufficiently small epsilon. That is exactly what section 6 proves. Parent has confirmed this quantifier will be made explicit in a new frozen submission, preserving the working source.

The imported phase theorem must cover arbitrary complex distributions of finite order, supported on a subset of the two specified nonantipodal points, with the exact multiplier T_1 = 0 and T_l = j_l(alpha)/j_l(beta) for l != 1. The argument does not provide an a priori small numerical value for J. Parent plans to include this theorem, the complete synchronous reduction, and the screen/thickening dependencies in full. No prior scoped verdict is used here as a substitute for a dependency.

## 1. Limiting interpolation and off-zero support

Since sigma_R = (R-R_*) + O((R-R_*)^2), the detuning assumption gives sigma_R/epsilon^3 -> 0. Divide the exact matrix equation by epsilon^3 and extract a convergent subsequence from bounded t_epsilon. The limit satisfies

    V V^T t_0 = V g.

V has rank two because its columns are nonparallel real vectors. Its injectivity over C as well as over R gives V^T t_0 = g. With Y(theta) = sqrt(C_*) theta dot t_0, one therefore has Y(omega_i) = g_i exactly.

The condition Im(conjugate(g_1)g_2) != 0 makes both g_i nonzero and prevents the real and imaginary coefficient vectors of Y from being dependent. Thus A_0 = Y/[k j_1'(beta)] has independent real and imaginary parts and

    A_0(omega_i) = g_i/[k j_1'(beta)] != 0.

The denominator is real and nonzero. The source points are distinct and nonantipodal because the directions are nonparallel. Every possible normalized limiting jet is consequently supported away from the two zeros of A_0. This verifies the phase theorem's geometric and phase hypotheses for every joint limit, including when some coefficients at one source disappear.

## 2. A uniform finite Taylor order over bounded t

The displayed spherical-average calculation is correct. The radial derivative of

    j_0(kr) - j_0(kR) h_0^(1)(kr)/h_0^(1)(kR)

at R is -i k/[(kR)^2 h_0^(1)(kR)], by the Wronskian. It is nonzero. Hence g_(R_*)-E_(R_*)t cannot be identically zero for any t: subtraction of a degree-one function cannot remove this degree-zero coefficient.

At one fixed source center, real analyticity implies that some finite derivative is nonzero for each t. Otherwise all derivatives there would vanish, forcing this analytic function to vanish on the connected sphere. To make the order uniform, for each t choose one nonzero derivative and an open neighborhood of t where its magnitude stays above a positive constant. A finite subcover of the compact t ball yields a finite maximum derivative order J and a positive minimum lower bound. Continuous dependence on R, uniform on this finite list of derivatives and the compact t ball, preserves the bound for R near R_*.

Physical geodesic coordinates cause no loss of uniformity: after pulling to the unit sphere their derivatives differ by smooth powers of 1/R in the fixed tangent frames. R stays in a compact interval bounded away from zero. The quoted fast decay of the closed-sphere harmonic coefficients also gives all fixed derivative bounds uniformly in R and bounded t.

If c_(epsilon,i,alpha) are Taylor coefficients, the definition

    L_epsilon = max epsilon^|alpha| |c_(epsilon,i,alpha)|

implies L_epsilon >= c epsilon^J for epsilon < 1. The normalized coefficient vector has maximum modulus one. The Taylor remainder, including its derivatives in rescaled y coordinates, is O(epsilon^(J+1)/L_epsilon) = O(epsilon). For derivatives of order greater than J the Taylor polynomial differentiates to zero and the rescaling supplies at least epsilon^(J+1). Thus the asserted convergence in every fixed smooth norm is justified even though J is finite.

The polynomial pair obtained from a subsequential coefficient limit cannot be zero, since the coefficient maximum remains one. Arbitrarily fast variation of t_epsilon or center loads does not affect this compactness argument.

## 3. Rescaled disk inversion with variable polynomial loads

The bound on the rescaled Taylor expansion gives |f_epsilon| <= C L_epsilon throughout the windows. Uniform coercivity therefore yields

    q_0(h_epsilon) <= C epsilon^3 L_epsilon^2,
    ||h_epsilon||_2 <= C epsilon^2 L_epsilon.

After h = epsilon L_epsilon H, the supported flat H^(1/2) norms are bounded independently of epsilon and of the size of L_epsilon. The principal form has scale epsilon^3 L_epsilon^2. The L2-bounded regular remainder has scale epsilon^4 L_epsilon^2 and hence relative size O(epsilon). The same cancellation of L_epsilon occurs in the normalized load pairing. Thus a very small L_epsilon introduces no unaccounted operator error.

On the rescaled disk, the right-hand sides converge smoothly to the polynomial P_i. The spherical metric and distant-window errors vanish under the already supplied fractional-form argument. Weak compactness and uniqueness give the stated limiting equation 2|D| H_i = P_i. The argument needs convergence of these rescaled loads, rather than a uniform bound for their normalized derivatives in the original physical coordinates.

Polynomial moments are bounded linear functionals on the fixed disk L2 space, so they converge under this weak convergence. If all moments of degree at most J vanished for both limiting H_i, then

    sum_i integral H_i conjugate(P_i) = 0.

The disk equation makes this the strictly positive real energy of the nonzero pair H_i, which is impossible. The energy identity has the correct conjugation convention for complex P_i. A contradiction sequence in the compact normalized polynomial coefficient sphere consequently gives a uniform lower bound for the maximum unweighted moment, rather than just pointwise nonvanishing for each limit.

## 4. The second normalization gives a nonzero finite jet

The exact area Jacobians tend smoothly to one. Their insertion in m_(epsilon,i,alpha) preserves moment convergence and the uniform positive lower bound on the largest unweighted moment. Since alpha! <= J!,

    M_epsilon >= c' epsilon^J

after changing the constant. The unweighted moments remain bounded by the uniform disk L1 norms.

Substituting h = epsilon L_epsilon H and dS = epsilon^2 j dy into the definition of nu cancels epsilon^3 L_epsilon exactly. Taylor expansion of a unit-sphere test in the physical normal coordinates then gives the displayed coefficients

    beta_(epsilon,i,alpha)
       = epsilon^|alpha| m_(epsilon,i,alpha)/(alpha! M_epsilon).

Their maximum modulus is exactly one by definition of M_epsilon. The test remainder is bounded by

    C epsilon^(J+1) ||psi||_(C^(J+1)) / M_epsilon
       <= C epsilon ||psi||_(C^(J+1)).

Thus (5.1) is an operator-norm error estimate on the dual of C^(J+1), not merely convergence for one fixed test.

At the two distinct fixed unit-sphere points, coordinate derivative evaluations of orders at most J are linearly independent. Local cutoff polynomials can prescribe each finite jet separately. The physical-coordinate derivative basis depends continuously on R in this same operator norm, since R only rescales the fixed normal coordinates. A limit of coefficient vectors with maximum one therefore gives a nonzero distribution. No cancellation between distinct centers or between derivative orders can turn it into zero.

The finite-dimensional normalized coefficient set is compact, and its corresponding distributions are uniformly separated from zero in any fixed norm on that finite-dimensional jet space. The total variation of nu_epsilon can diverge; it is neither needed nor asserted. Its uniform C^(J+1) dual bound is the correct replacement.

## 5. Varying R kernels and exact normalization

Let K_R^reg(x,R omega) denote the physical-area Poisson kernel with degree one omitted. On any fixed compact inner ball it is smooth jointly in R, x, and omega, with all fixed derivative orders uniformly bounded. Its convergence as R -> R_* holds in the mixed norms C_x^m C_omega^(J+1). These facts follow from finite-degree nonresonance after pole removal and geometric convergence of the high-degree series.

If nu_epsilon converges in the C^(J+1) dual norm and R_epsilon -> R_*, then

    W_epsilon(x) = nu_epsilon[K_R^reg(x,R dot)]

converges in each C^m inner norm by the same dual estimate, applied also to x derivatives. This permits tests varying with both R and x and does not appeal to a measure total-variation bound.

At r = r_*, the physical kernel is

    (1/(4 pi R_*^2)) sum_(l != 1) (2l+1)
          [j_l(alpha)/j_l(beta)] P_l(theta dot omega).

The unit-sphere convolution kernel for the spectral multiplier T has 1/(4 pi) instead. Therefore W_0 = R_*^-2 T mu is the correct normalization for the source convention in this proof. The degree-one multiplier is explicitly set to zero, avoiding any evaluation of an undefined resonant quotient. The large-degree multiplier ratios have the asserted geometric limits.

## 6. Uniform phase separation and one fixed radial interval

The joint cluster set of bounded t_epsilon and normalized jet coefficients is compact. Every member has nonzero mu and satisfies the off-zero support properties in section 1 of this audit. The assumed exact phase theorem therefore makes

    Im(conjugate(A_0) T mu)

a nonzero continuous sphere function for every member. Dependence on these finite-dimensional coefficients is continuous in the sphere sup norm. Compactness consequently gives a positive minimum of that sup norm. Equivalently, if the finite-epsilon sup norms tended to zero along some sequence, a convergent joint subsequence would contradict the phase theorem in its limit.

Uniform C^1 inner bounds for W_epsilon follow from section 5; A_epsilon is uniformly bounded because t_epsilon is bounded and j_1'(kR) stays nonzero. Thus the radial derivative of the real phase residual is uniformly bounded on one fixed annulus about r_*.

Choose theta_epsilon where the residual at r_* has absolute value at least 2 gamma. A radial derivative bound K then gives absolute value at least gamma throughout |r-r_*| <= h whenever K h <= gamma. h can simultaneously be chosen so that 0 < r_*-h < r_*+h < R_*. The direction may depend on epsilon; the domain-exit argument uses one ray for each fixed field and does not require a common direction.

Finally a_epsilon = epsilon^3 L_epsilon M_epsilon is real and strictly positive. The exact resonant term gives

    Im(conjugate(A_epsilon) j_1(kr) A_epsilon) = 0,

so division by a_epsilon introduces no uncontrolled resonant error. The selected radial segment has U != 0. Any open domain containing the inner ball and compactly contained in the outer ball must have a first boundary exit on that segment. Boundary smoothness is unnecessary.

## 7. Examples and dependency boundary

The noncritical epsilon^5 formulas of the full synchronous theorem imply bounded planar and normal amplitudes, so they satisfy the bridge assumptions. At R = R_* exactly, the same formulas give finite normal limit b_5/c_5 with c_5 > 0. This application uses those full uniform moment statements, not only their leading rank-two epsilon^3 matrix.

For each fixed epsilon, the constructed radial segment has a positive minimum of |U|. The imported fixed-screen thickening theorem can preserve this minimum by choosing thickness afterward. The bridge itself supplies neither a uniform thickness rate nor a moving-wall expansion, and does not claim either.

The original unrestricted uniqueness problem, unbounded-amplitude regimes, and domains without the stated concentric sandwich remain outside the result. With the explicit small-epsilon quantifier and full stated dependencies supplied, the bounded-dark bridge survives this hostile audit.

Reviewed working-source SHA-256: 4BF11EBC83D2B72CE7257F3B51B4C49E8774934BDAE31B082F039B1C6E4EE11B
