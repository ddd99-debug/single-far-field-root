# Main derivation02 — source consumer for a compact deformation of sparse angular space

2026-10-11. UNVERIFIED MAIN CANDIDATE, not a native fact, not a claimed new general X/N bridge. This continues MAIN_01's abstract mechanism and pays its source-end consumer under explicit fixed-space hypotheses. It does not pay the two-wall producer. Fact_search and gm_search for sparse Fourier/compact perturbation/angular restriction returned no matching current accepted statement; this is a limited project overlap search, not a worldwide novelty search.

## 1. Precise candidate

Use normalized measure dtheta/(2pi) on the circle. Let S⊂Z have tail separation tending to infinity: for each M>0 there is a finite F⊂S such that distinct integers of S\F differ by at least M. Let H_S be its closed Fourier subspace. Let K:H_S→L²(T) be compact, T=ι+K, and M=T(H_S). The inclusion is ι. No injectivity of T is assumed; take the orthogonal complement of its finite kernel when choosing preimages.

Then M is closed. For every angular shift theta0,

    dist(exp(i t cos(theta-theta0)), M) → 1  as t→+infinity.       (2.1)

The limiting norm is1 in our normalization. In particular it cannot tend to zero.

Physical consequence: let U=p_d+s be the actual total field in an original connected exterior G, with the fixed coefficient-one plane and complete outgoing FF4 remainder. Fix an axis ell=o+R a with |a|=1 and a fixed angular space M as above, in fixed cylindrical coordinates about ell. All circle norms use the normalized angular measure dtheta/(2pi), not physical arclength. If every sufficiently large full circle in the plane z=0 has angular trace U in M, then d must be parallel to a. If additionally 1∉M, no direction d is possible. There is no new obstacle or illumination in this assertion.

If 0∉S and ||K||<1, then 1∉M: Tf=1 would give f+P_S Kf=0, forcing f=0, a contradiction. More generally, still assuming 0∉S, invertibility of I+P_S K suffices for this last statement. Small norm is a sufficient condition, not a property of arbitrary wall perturbations.

With MAIN_01's additional analytic-range/smoothing hypothesis on K, a local collar relation can be propagated through actual safe fluid boxes into these exterior circles. Thus the combination gives a complete CONDITIONAL local-to-source consumer. The complete actual nonrotational wall recurrence has not supplied any such fixed T.

## 2. A sparse projection lemma, with the edge frequencies retained

Write f_t(theta)=exp(i t cos theta), and c_n(t)=(2pi)^(-1)∫ exp(i(t cos theta-n theta))dtheta. Its norm is1. The exact identification c_n=i^n J_n(t) is consistent with NIST DLMF10.9.2, checked at https://dlmf.nist.gov/10.9.E2; we prove the estimates below directly from the integral and do not import a uniform Bessel asymptotic.

First # (S∩[-R,R])=o(R). For any fixed M, apart from the finite head there are at most2R/M+1 indices in that interval. Divide by R, let R→infinity and then M→infinity.

Fix0<epsilon<1/4. Uniformly for |n|≤(1-epsilon)t,

    |c_n(t)| ≤ C_epsilon t^(-1/2).                            (2.2)

Here is an elementary uniform justification. The phase divided by t is cos theta-(n/t)theta. Its stationary points satisfy sin theta=-n/t and have second derivative of magnitude at least sqrt(1-(1-epsilon)^2). There are two, uniformly nondegenerate for this range of n/t. On fixed small neighborhoods where the second derivative stays bounded away from zero and has fixed sign, the subset |phase'|≤t^(-1/2) has length O_epsilon(t^(-1/2)). On each remaining monotonic-derivative piece, integrate by parts: the endpoint terms are O(t^(-1/2)), and the integral of |phase''|/(t|phase'|²) has the same bound by substitution phase'. Away from those neighborhoods the first derivative is uniformly nonzero and one integration by parts is O_epsilon(t^(-1)). A uniformly finite partition proves (2.2). Thus the squared Fourier mass on S within that central band is at most C_epsilon #(S∩[-t,t])/t, tending to zero.

The two turning-point bands cannot be discarded by (2.2). Choose a smooth cutoff chi_epsilon equal1 where |sin theta|≤1-3epsilon and equal0 where |sin theta|≥1-2epsilon, with values in[0,1]. The measure of supp(1-chi_epsilon) is O(sqrt(epsilon)), so

    ||(1-chi_epsilon)f_t||_2 ≤ C epsilon^(1/4).                (2.3)

For |n|≥(1-epsilon)t, on the support of chi_epsilon the unscaled phase derivative obeys

    |-t sin theta-n| ≥ |n|-(1-2epsilon)t.

A single integration by parts, differentiating the cutoff and the reciprocal phase derivative, gives

    |Fourier_n(chi_epsilon f_t)| ≤ C_epsilon/(t+|n|).          (2.4)

For (1-epsilon)t≤|n|≤2t this follows from the lower bound epsilon t and |phase''|≤t; for |n|≥2t the denominator is at least |n|/2 and the same estimate follows. The smooth periodic integrand has no omitted endpoint term. Summing the squares of (2.4) over this entire infinite tail gives O_epsilon(1/t). By (2.3), the limsup of the high-frequency projection norm of f_t is at most C epsilon^(1/4).

Combining central and tail estimates, then sending epsilon→0, proves

    ||P_S f_t||_2 →0.                                        (2.5)

Every fixed Fourier coefficient tends to zero by (2.2), so f_t⇀0 weakly. Translating theta multiplies each Fourier coefficient by a phase and does not change either statement. No finite angular truncation has replaced the source; the entire tail was estimated.

## 3. Passing from H_S to its compact deformation

MAIN_01's direct compactness argument shows that ker T is finite dimensional, T is bounded below on H_0=(ker T)^⊥, and M is closed. Let P_M be orthogonal projection onto M and choose the bounded minimal preimages h_t∈H_0 such that T h_t=P_M f_t. They are bounded because ||P_M f_t||≤1 and the inverse on H_0 is bounded.

Since f_t⇀0 and P_M is bounded, T h_t⇀0. For any weakly convergent subsequence h_t⇀h, compactness gives Kh_t→Kh and hence Th=0. As h∈H_0, h=0. Every subsequence therefore has this weak limit and Kh_t→0 strongly. Now

    ||P_M f_t||² = <f_t,T h_t>
                 = <P_S f_t,h_t> + <f_t,K h_t> →0,

by (2.5), boundedness of h_t and compactness. (Inner-product convention only conjugates this equality; the estimate is unchanged.) Orthogonal decomposition and ||f_t||=1 give (2.1). This proof retains the full finite kernel instead of assuming away exceptional directions.

## 4. Exact physical source return

Choose orthonormal e1,e2 perpendicular to a. On x=o+rho(e1 cos theta+e2 sin theta), write d_perp=d-(d·a)a. If d_perp≠0, its angle is theta0 and the incident trace is

    p_d(x)=exp(ik d·o) exp(i k rho |d_perp| cos(theta-theta0)).

This is the original unit plane with its exact centering phase. As rho→infinity every such full circle lies in the true exterior, and the complete outgoing expansion gives ||s||_L²(circle)=O(1/rho), uniformly in theta. If U's trace belongs to M, its distance from the displayed plane trace tends to zero, contradicting (2.1). Hence d_perp=0.

For d=±a, on the same circles p_d=exp(ik d·o) is a fixed nonzero constant and s→0. Since M is closed and linear, membership of all these U traces implies1∈M. Thus 1∉M excludes the aligned cases as well. The argument only uses actual exterior circles and the full outgoing remainder; it does not project away an incoming source or give physical values in a solid. No whole-boundary symmetry of the obstacle is asserted as a conclusion.

## 5. Sharpness warning for the propagation input

Compact C-infinity smoothing alone is insufficient for MAIN_01's short-arc propagation. Fix a nonempty proper arc I and a nonzero smooth periodic bump g supported away from I. Pick one s∈S and the smooth unit Fourier mode f0(theta)=exp(i s theta)∈H_S (if H_S≠{0}), and set

    Kf=<f,f0>(g-f0),  T=ι+K,

using the convention that the coefficient is linear in f. This K is finite rank and smooth-valued. C076's injective restriction on H_S implies g∉H_S. If Tf=0 and f=a f0+h with h⊥f0, then h+a g=0; hence a=0 and h=0. T is injective, yet Tf0=g is nonzero and vanishes on I. Thus the deformed space has a restriction kernel despite compact smooth K. This is only a minimal functional-analytic countertest, not a physical obstacle construction.

Analyticity was essential: if Kf is globally analytic for EVERY f, then MAIN_01's analytic reconstruction proof works. Its quantitative uniform factorial bound is a convenient sufficient hypothesis, stronger than needed for that particular proof. There is still no demonstration that arbitrary smooth wall recurrences generate an analytic-range K, a compact K, or one fixed space independent of meridian coordinates.

## 6. Scope and next mathematical use

This candidate now has a source-end consequence rather than only a closed-range statement. It is a conditional consumer, not a new producer for arbitrary X. It extends a mechanism on paper from a sparse Fourier subspace to a compactly deformed subspace; it does not claim worldwide novelty. Main has personally read C076 new §§1–7 and C084 complete moduleI, but not all dependency appendices. Current accepted facts do not include the sparse restriction lemma; any submission must reproduce it with exact source attribution or first obtain the necessary native dependency.

Next comparison for the X worker: determine whether the actual first higher-wall-jet coupling is compact on the natural normalized synthesis coefficients and analytic in angle, or identify the degree growth/free coefficients that defeat this candidate. Mere dense Fourier support is not a refutation, whereas an actual noncompact shift is. General N/X/CB/SC remain OPEN; zero new native accepted facts at writing.
