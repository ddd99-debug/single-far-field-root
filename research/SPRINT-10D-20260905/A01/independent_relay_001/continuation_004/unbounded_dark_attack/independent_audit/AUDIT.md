# Independent hostile audit of the unbounded-dark theorem

Object: `UNBOUNDED_DARK_THEOREM.md`, SHA256 `afcbe263cd0139eaf3d08554f3537e06afef2417512418e593ee198db59be608`. The hash was checked before reading. Audit date: 2026-09-09. No frozen source was modified and no native verifier, new model, recursive helper, installation or publication was used.

## Outcome and independence boundary

No substantive mathematical error or missing hypothesis was found in the new unbounded-amplitude argument. No mandatory correction to the frozen theorem is identified. The targeted radiation pairing, real component change, two normalizations, support dichotomy and uniform annulus were independently reconstructed below.

This is a local mathematical audit, not a native verifier verdict and not an original-goal completion. This reviewer did not author the new unbounded-dark proof, but previously contributed the inherited c003 physical-vortex/window/thickening material. Therefore this audit is not represented as a fresh nonauthor certification of those older dependencies. The root's separate complete fresh native review remains necessary and independent of this document.

The reviewed conclusion remains confined to the exact two circular-window screen, fixed nonparallel centers with independent physical complex loads, R-R_*=o(epsilon^3), and |tau| tending to infinity. The physical thickening parameter is chosen after epsilon. Arbitrary original obstacle pairs and moving-wall geometries are not covered.

## Inputs actually checked

The full target theorem was read. The full M19 finite-jet proof was read from `verification/M19_finite_jet_classification_v1/proof.md`, including its polar exceptions and denominator-isolation appendix. The author `resonant_shape_attack/SYNCHRONOUS_POLE_THEOREM.md` was read in full. Its normalized text was checked to be the exact initial portion of the submitted M16 proof; M16 additionally appends the earlier physical-screen/thickening proof and source audit.

The substantive exact M16 foundations used here are the pole-removed inverse on the supported window space, its uniform coercivity, the finite-rank equation including the pole, and the flat disk moment limits. The M19 invocation uses its full finite-support classification, including point supports at the two zeros of Y. An off-zero-only statement would not suffice here.

## 1. Radiation scale: two legitimate distribution pairings

Let v=S e_n. The oddness of e_n under reflection in P, the preservation of each individual window, and commutation of S with that reflection imply exact oddness of v. Hence each separate window has zero complex integral. This is stronger than cancellation of the total mass across the two windows and is needed by the proof.

The load's L2 norm is O(epsilon^2). Coercivity and ||v||_2<=C epsilon^(1/2) q0(v)^(1/2) give q0(v)=O(epsilon^5), ||v||_2=O(epsilon^3), and ||v||_1=O(epsilon^4). Dividing a measure of that last total variation by epsilon^5 would not give a bounded measure; the candidate correctly does not do so.

For nu_epsilon=epsilon^(-5) v dS, viewed on unit directions, subtract a test's center value on each window. Its first variation is O(epsilon)||psi||_C1. The L1 bound then gives a uniform C1-dual bound. Taylor remainder of degree two gives O(epsilon)||psi||_C2 after normalization. The finitely many first moments converge through the linear-load disk limit. Thus

    ||nu_epsilon||_(C1)^* <= C,
    nu_epsilon -> D in (C2)^*,
    D=(kappa1 sqrt(C_*)/R_*^2) sum_i D_n delta_(omega_i).

Both factors R_*^(-1) in D are correct: the physical derivative of e_n contributes one, and differentiation of a unit-sphere test in a physical tangent coordinate contributes the other.

The quadratic radiation limit can be written explicitly with conjugation. Let K_epsilon(theta,omega)=J_R(R theta,R omega), and let K_* be its smooth limit. Then

    epsilon^(-10) <J_R v,v>
       = conjugate(nu_epsilon)[K_epsilon nu_epsilon].

Smooth-kernel testing gives K_epsilon nu_epsilon -> K_* D in C^m for every fixed m. Split the difference from D[K_*D] into

    conjugate(nu_epsilon)[K_epsilon nu_epsilon-K_*D]
        +(conjugate(nu_epsilon)-D)[K_*D].

The first term tends to zero by the uniform C1-dual bound and C1 convergence of its test; the second tends to zero by C2-dual convergence. D is real, which explains the absence of a conjugate in the final limit. No total-variation estimate at the normalized scale is needed.

The physical J kernel expressed on unit directions is

    K_*=R_*^(-2) sum_(l,m) j_l^rad Y_lm(theta)Y_lm(omega).

Therefore its positive quadratic form is exactly R_*^(-2) sum j_l^rad |D[Y_lm]|^2, as stated. The two nonzero dipoles have distinct supports, so D is nonzero; a distribution whose every harmonic coefficient vanishes is zero. Positive weights and their rapid decay make the sum finite and strictly positive. The claimed epsilon^10 scale and lower bound follow.

Complex bilinear symmetry gives b_n=int v g_R. Subtracting the smooth load's center value on each window gives O(epsilon^5). Since sigma is real, |sigma+M_nn|>=Im M_nn>=c epsilon^10, and |tau|<=C epsilon^(-5). The sign in Im M_nn is correct: testing A v=e_n by v gives <A v,v>=conjugate(M_nn), while Im A=-J.

## 2. Real operator and component transformation

The exact planar/dark block separation is essential and valid: the reflection keeps each circular window fixed, so no large dark amplitude is multiplied by a merely small off-block entry. The planar block is uniformly invertible after division by epsilon^3, and V^T t_P^0=g follows from its full-rank restriction to P.

Set T=|tau| and zeta tau=T. The real-linear map Q(w)=T^(-1) Re(zeta w)+i Im(zeta w) is invertible for every epsilon. It preserves zeros and commutes with real spatial operators, but not with the complex A. The candidate explicitly uses C=Re A, which is the required correction to that tempting false step.

Starting with C h=g-E t+iJh gives exactly

    Re F=-e_n+T^(-1)[Re(zeta(g-E t_P))-Im(zeta Jh)],
    Im F=Im(zeta(g-E t_P))+Re(zeta Jh).

There is no missing factor T in the imaginary component and no missing radiation term. Writing h=h0-tau v yields zeta Jh=zeta Jh0-T Jv. Consequently its limiting imaginary-component correction is -ell K_*D when T epsilon^5->ell. This verifies the sign and absence of a remaining zeta factor in (6.10).

The radiation estimate bounds Jh in all fixed spatial C^m norms; its dark part vanishes exactly at each center by oddness. The transformed center loads therefore tend to zero, without a asserted rate. Meanwhile Re F converges smoothly to -e_n, forcing the nonzero physical derivative -(sqrt(C_*)/R_*)n at each center. All later normalizations use only these legitimate facts.

## 3. Both moment normalizations survive arbitrary residual center rates

The first normalization L=max(|c_i|,epsilon|b_ij|) tends to zero and has L>=c epsilon. Uniform higher derivatives make the rescaled Taylor remainder O(epsilon^2/L)=O(epsilon). Hence the normalized coefficient pair (C_i,B_i) is bounded, has maximum modulus one, and has a nonzero subsequential limit. The flat real inverse transfers its constant and linear coefficients to moments through the positive constants kappa and kappa1.

For the second normalization M=max(|m_i0|,epsilon|m_ij|), the proof of M>=c' epsilon is valid. If it failed along a sequence with M/epsilon->0, then every m_i0 would tend to zero and every m_ij would tend to zero. After extracting the normalized load coefficients this would force all C_i,B_i to vanish, contradicting their maximum-modulus normalization. The upper bound on M follows from the bounded disk profiles.

The distribution expansion uses a=epsilon^3 L M. Its remainder is bounded by C epsilon^2/M<=C epsilon. Point and tangent-derivative functionals at two distinct centers are independent, and their normalized coefficient maximum is one, so the limiting order-at-most-one distribution cannot vanish by cancellation.

The two cases exhaust every subsequence after selection:

* If epsilon/M tends to zero, all dipole coefficients disappear and at least one atomic coefficient survives.
* If epsilon/M tends to a positive s, then M=O(epsilon) makes all limiting constant-load coefficients C_i zero. Since the normalized polynomial pair is nonzero, r=epsilon/L cannot tend to zero. The limiting real linear coefficient is consequently nonzero at both centers, and the real dipole component at each is -s kappa1 r sqrt(C_*)/R_* in the common physical n direction.

This argument does not assume c_i=O(epsilon), does not replace a small center value by zero, and does not require a prescribed amplitude-growth or detuning expansion. Mixed atoms and dipoles in the second case cause no problem: the off-zero dipole is a nonzero distribution at its own distinct support point.

## 4. Polar exception and the exact finite-jet dependency

The limiting transformed degree-one vector is n+i b_P. Independence of the two original complex center loads implies b_P!=0 for every limiting phase; compactness of the phase circle supplies a positive lower bound. Thus the real and imaginary parts of the limiting degree-one field Y are independent, exactly as M19 requires.

At a center, E_* t'_0=i Im(zeta_0 g_i). Both center values cannot vanish, since that would put g_1 and g_2 on one real complex line. It is entirely possible that one vanishes; the candidate retains that possibility.

M19's exact conclusion for order at most one is: only real multiples of its phase-matched dipoles at the two zeros of Y can have zero phase residual; atoms cannot. Thus a nonzero pure atom limit is always excluded. In the surviving-dipole case, both centers have nonzero dipoles and at least one center is off the zeros of Y, so that case is also excluded. The proof does not incorrectly treat a polar dipole exception as impossible; it makes the second support carry the obstruction.

The transfer multipliers j_l(alpha)/j_l(beta), with the degree-one term set to zero, meet M19's hypotheses: all other denominators are isolated from zero, the high-degree ratios tend to alpha/beta and its reciprocal, and the multiplier is real. The scalar R_*^(-2) in the regular Poisson trace is harmless and was retained correctly.

## 5. Uniform fixed-annulus quantifiers

The argument proves a uniform lower bound for the supremum of the phase residual by contradiction. Any sequence with that supremum tending to zero has convergent phase, bounded planar amplitude, bounded T epsilon^5, normalized load jets and normalized moment jets. The resulting finite distribution is nonzero by the preceding normalization, and one of the two cases contradicts M19. This supplies a positive gamma for every sufficiently small epsilon in the stated family.

The regular Poisson kernels are uniformly smooth on a fixed compact neighborhood of r_*. The normalized distributions are uniformly bounded in C2-dual, so both W_epsilon and its radial derivative have uniform bounds there. The transformed degree-one coefficients are uniformly bounded as well. Selecting a direction whose residual has magnitude at least 2 gamma and using that radial derivative bound gives one h>0 independent of epsilon, although the selected direction may depend on epsilon. This matches the theorem's quantifiers exactly.

The resonant term makes no imaginary contribution to conjugate(A')U', because j_1(kr) is real. The resulting residual bound prevents zeros on the entire fixed-length radial segment, not merely at r_*. First exit of any Omega containing the inner ball and lying inside the outer ball then produces the contradiction, even when Omega is disconnected or has a rough boundary.

For each fixed epsilon, invertibility of Q gives a nonzero original physical field on the compact segment, hence a positive minimum there. The established fixed-screen thickening convergence preserves it after choosing thickness sufficiently small. No uniform thickness rate or transformed incident normalization is used.

## Presentation notes and unreviewed extensions

No mathematical repair is required by this audit. For final exposition, "universal upper scale" in (1.5) is best read as a universal exponent within the stated fixed geometry; the constant can depend on k,d, the two center directions and the chosen radius interval. An explicit parenthetical statement of those dependencies could prevent an unintended claim of uniformity over all geometries, but the current proof does not use such stronger uniformity.

This audit does not establish a quantitative lower bound for gamma, an explicit epsilon threshold, or a uniform physical-thickness rate; none is claimed. It does not reclassify all bright-critical or mixed moving-wall regimes. The theorem's limited annular obstruction and upper dark-amplitude scale are supported by the reviewed argument. Original single-far-field uniqueness remains unresolved.
