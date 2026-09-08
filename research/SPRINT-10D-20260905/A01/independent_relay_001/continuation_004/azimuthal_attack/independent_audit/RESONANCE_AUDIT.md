# Bounded independent audit of the synchronous-pole candidate

Date: 2026-09-08. Independent author-side audit; no native request.
Reviewed: continuation_004/resonant_shape_attack/SYNCHRONOUS_POLE_THEOREM.md.
SHA-256: 2A5B13438B732D3F15F8A2726F8F8AF37795A90580926726FA1DDC27CA62F089.
The frozen source was read only. This audit concentrates on the nondegenerate joint epsilon^3 theorem and its uniformity, with a bounded check of the auxiliary epsilon^5 and radiation claims.

## Disposition

No fatal flaw was found in the nondegenerate synchronous epsilon^3 exclusion. The candidate removes the resonant degree before obtaining aperture estimates, and its exact phase projection eliminates the resonant term before dividing by epsilon^3. Consequently the proof does not require an unjustified rate for convergence of the resonant amplitude.

This is not a full native verdict. The smooth-thickening extension expressly depends on a previously proved fixed-screen convergence theorem that is not included in this file. A self-contained full submission including that extension should append its exact statement and proof, or explicitly keep the extension conditional on that imported result. The companion moving-wall theorem was not reviewed here. The main screen theorem remains conditional on its explicit non-co-phase assumption (1.1); the additional claim that admissible pairs exist invokes a separate Cauchy uniqueness argument, whose details can be appended if existence is part of the submitted result.

## 1. Pole isolation and regular operator

The degree-one zeros are simple because at sin z - z cos z = 0 one has j_1'(z) = j_0(z) = cos z != 0. The displayed recurrences at beta are correct, including

    j_4(beta) = cos beta (1 - 35/beta^2) > 0.

The radial min-max comparison gives strict increase of each fixed-index zero with angular degree. Since the second j_4 zero exceeds beta and j_4 is positive both near zero and at beta, its first zero cannot precede beta. This excludes all higher-degree resonances there. Together with the explicitly nonzero degrees zero, two, and three, it justifies an interval I where the degree-one pole is isolated uniformly.

The multiplier identity

    b_l = (2l+1)/R - k j_(l+1)/j_l - k h_(l-1)/h_l

has the correct signs. Its two ratios are uniformly O(1/l) on the indicated fixed positive argument interval. Removing the whole interior degree-one logarithmic derivative makes A_R-B_0,R uniformly bounded on L2 through R_*.

The Laplace quadratic form constant is consistent with B_0,R = 2 Lambda_int,0 + 1/R: the quadratic form of the interior Laplace DtN is (1/(4 pi)) times the double difference integral, so B_0 has the stated 1/(2 pi) coefficient. On two separated small windows, interaction with a nearby zero annulus gives

    ||h||_2^2 <= C epsilon q_0,R(h)

uniformly in R in I. The bounded regular perturbation is then absorbed for sufficiently small epsilon. This proves the asserted uniform coercivity of A_R, without ever treating the singular B_R as uniformly bounded or coercive.

## 2. Exact finite-dimensional equation and the sign of radiation

For R != R_*, write t = gamma_R E_R^* h. The restricted matching equation is

    A_R h + E_R t = g_R,

so h = S(g_R-E_R t) and (sigma_R I + M)t = b follow algebraically. At the pole, the interior resonant solution written in (4.4) has trace sigma_R E_R t and radial derivative E_R t. Together with E_R^* h = sigma_R t, this supplies both compatibility and the resonant homogeneous component. Thus the extension through the pole is a genuine finite-dimensional matching formulation.

The imaginary-part sign is correct. If v = S E_R c, then

    a_R(v,v) = integral E_R c conjugate(v)
             = conjugate(c^* M c).

Since Im A_R = -Im T_ext, this gives

    Im(c^* M c) = <Im T_ext v,v> > 0.

Every outgoing spherical DtN imaginary multiplier is 1/[k R^2 |h_l^(1)(kR)|^2] > 0. Also v cannot vanish for c != 0: the corresponding degree-one load cannot vanish on an open window. Hence sigma_R I + M is invertible for real R, including the pole. This argument does not require the leading epsilon^3 matrix to be full rank.

The expansion sigma_R = (R-R_*) + O((R-R_*)^2) follows directly from a simple zero, with the factors of k correctly included.

## 3. Uniform aperture estimates and moment convergence

The scaling estimates can be recovered directly from coercivity. Two windows have total area O(epsilon^2), and therefore

    q_0(Sf)/2 <= ||f||_infinity ||Sf||_1
              <= C epsilon^(3/2) ||f||_infinity q_0(Sf)^(1/2).

This gives q_0(Sf) = O(epsilon^3), ||Sf||_2 = O(epsilon^2), and ||Sf||_1 = O(epsilon^3), uniformly in R in I. In particular the normalized measures have uniformly bounded total variation.

Under physical geodesic scaling h = epsilon H, both the principal quadratic form and its smooth-load pairing have scale epsilon^3. On every fixed rescaled neighborhood, the spherical distances and area factors converge to their planar counterparts. Beyond rescaled radius M, the interaction of a supported H with its zero exterior is bounded by C/M times its L2 norm squared. The other physical window remains separated and introduces a vanishing error. The uniformly L2-bounded regular perturbation has bilinear size O(epsilon^4), so it vanishes after division by epsilon^3.

These estimates supply the usual weak compactness argument on the fixed planar disk. The limiting supported H1/2 function belongs to the closure of smooth compactly supported disk functions: inward dilation followed by mollification proves this even at the critical exponent. Testing the rescaled equation against compactly supported smooth functions identifies the unique limit as f(q_i) psi_0. Its integral is kappa f(q_i). Weak convergence and uniqueness identify every subsequence, giving the stated moment convergence along any R(epsilon) -> R_*.

Uniformity for the interior Poisson integrals is also available. After omitting degree one, all finite denominators are separated from zero near R_*; the large-degree series and every fixed derivative order converge geometrically on each fixed compact ball strictly inside B_(R_*). Combined with bounded total variation of the aperture measures, this yields the stated C^m convergence. The epsilon-dependent load g_R-E_R t has uniformly bounded smooth norms once t converges, since E_R is finite dimensional and the closed-sphere exterior data vary smoothly with R.

No fixed-R estimate is being extrapolated through an unremoved pole in these steps. The proof uses one compact interval of regular operators throughout.

## 4. Nondegenerate epsilon^3 inversion and phase residual

Under the explicit exclusion of s = 0 and the two bright shifts, the limiting matrix

    s I + kappa V V^T

is invertible. The exact equation therefore gives t -> t_0 without needing any convergence rate. The effective two-window load is

    f = s (s I_2 + kappa V^T V)^(-1) g.

This is a real invertible transformation of g. For a real invertible two-by-two matrix T,

    Im(conjugate((Tg)_1) (Tg)_2)
        = det(T) Im(conjugate(g_1)g_2),

so the required phase independence survives. Equation t_0 = (kappa/s)V f and the amplitude factor D in (6.3) have the stated normalization and real sign.

The regular limiting kernel on r = r_* is real, and its degree-zero coefficient is nonzero because both j_0(alpha) and j_0(beta) are nonzero. The bracket in (7.2) cannot vanish identically: the two nonparallel directions map the sphere onto an ellipse containing a neighborhood of (0,0), and x tau(y) - y tau(x) = 0 on that neighborhood forces tau to be linear and odd. Analyticity would then force its degree-zero coefficient to vanish, a contradiction.

Choose theta_0 where this residual is nonzero and then a fixed radial interval around r_* where it stays bounded away from zero. The decisive step is the exact identity

    epsilon^-3 Im(conjugate(A_epsilon(theta_0)) U(r theta_0))
      = Im(conjugate(A_epsilon(theta_0)) W_epsilon(r theta_0)).

The resonant term is exactly real after this multiplication, for every epsilon and every real r. Thus no term of the form epsilon^-3 (A_epsilon-A_0) is being discarded. Uniform convergence of W_epsilon and ordinary convergence of A_epsilon suffice. This proves a nonzero field on the whole fixed radial segment for every sufficiently small epsilon.

Any open domain containing the inner ball and compactly contained in the outer ball has a first exit point on that ray in the closed radial interval. This is a boundary point regardless of boundary regularity or disconnected extra components. It contradicts the whole-boundary zero condition. The absence of a smoothness assumption on Omega is therefore supported.

For thickening, the resulting minimum of |U| on this compact segment is positive for each fixed epsilon. A fixed-screen compact convergence theorem can preserve it by choosing thickness afterward. No uniform thickness rate follows, and none is asserted.

## 5. Bounded checks of the auxiliary scales

The normal degree-one mode is exactly odd under reflection in the plane of the two centers. Planar degree-one modes are even, and both the window geometry and A_R preserve this reflection. The block diagonal identity for M is consequently exact.

For a load vanishing at both centers, the same coercivity calculation uses ||f|| on the windows = O(epsilon), giving energy O(epsilon^5) and h = epsilon^2 H. Pairing with another load vanishing at the centers yields the stated epsilon^5 gradient moment. The constant kappa_1 is positive by the flat disk energy identity. The tangential gradient of e_n is sqrt(C_*) n/R_* at each center, giving c_5 = 2 kappa_1 C_*/R_*^2. Bilinear symmetry and oddness justify the b_n formula. Thus the distinguished epsilon^5 scale is consistent, and the epsilon^3 residual indeed vanishes in that regime at leading order. The candidate correctly declines to extend the main theorem to s = 0 by continuity.

The outgoing DtN imaginary kernel is smooth because its positive harmonic multipliers decay faster than every power. Weak aperture measures with bounded total variation can therefore be paired through this smooth quadratic kernel. Its two-point Gram matrix is positive definite, since every nonzero finite atomic measure has some nonzero spherical-harmonic coefficient. This supports the epsilon^6 bright radiation scale and the warning that omitted real corrections are needed to locate the resonance to that precision.

These auxiliary observations do not repair or settle the explicitly excluded bright singular shifts, the dark resonance, or arbitrary moving outer walls.

## Final scope

The nondegenerate synchronous screen exclusion survives this bounded independent audit, including the joint-limit and uniformity pressure points. It remains a local geometric exclusion near the first internal radial zero sphere under the stated detuning and phase assumptions. No unrestricted obstacle uniqueness conclusion follows. A full submission must preserve the exceptional scales and supply any imported thickening theorem that it includes as a proved consequence.
