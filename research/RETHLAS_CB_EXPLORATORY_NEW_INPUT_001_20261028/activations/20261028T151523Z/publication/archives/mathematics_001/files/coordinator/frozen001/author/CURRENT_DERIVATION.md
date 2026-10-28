# Exact whole-wall phase constraint from the fixed plane

**New content in this draft:** an explicit FF4-normalized, strictly negative longitudinal wall phase-current integral for every actual original obstacle. It excludes a precise class of whole-wall phase prescriptions. The subtraction calculation for two equal-data obstacles gives zero and does not establish obstacle uniqueness.

AUTHOR_RESEARCH — one finite author draft, pending independent review. RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra; backend attestation UNKNOWN. Native registration BLOCKED. This is not a verified blueprint or a native accepted result.

## 1. Actual objects and hypotheses

Fix arbitrary given k>0 and d∈S² before choosing D. Retain the original nonempty bounded path-connected open material D, its compact connected one-sided embedded C∞ **whole** boundary Γ, and its connected complete exterior G=R³\closure(D). Handles are allowed. No convexity, analyticity of Γ, simple spectrum, nonresonance, or small-size restriction is imposed.

The actual field is

\[
U=p+s,\qquad p(x)=e^{ikd\cdot x},\qquad
(\Delta+k^2)U=0\text{ in }G,\qquad U|_\Gamma=0.
\]

Only s is outgoing. Its complete complex far field has the original normalization

\[
s(r\theta)=\frac{e^{ikr}}{4\pi r}F(\theta)+O(r^{-2}).
\]

Let n point **from material into fluid**, q=∂nU, H=div_Γ n, and a_T=a−(a·n)n for a constant real vector a. Define the actual, well-defined scalar

\[
I_a(D):=\int_\Gamma (a\cdot n)
 \operatorname{Im}\bigl(\overline q\,a_T\cdot\nabla_\Gamma q\bigr)\,dS. \tag{1}
\]

This is a boundary integral of the actual response, not a control variable or a new norm. It uses the entire wall and no quotient by q. Integrals on S² use ordinary surface area measure dω, not normalized probability measure.

## 2. Analytical dependencies and regularity

The finite calculation uses the following ordinary direct-scattering foundations, with their exact required scope stated here. No theorem about inverse obstacle uniqueness is used.

**R — local Dirichlet regularity.** For the uniformly elliptic operator Δ+k², a locally H¹ weak solution near a C∞ one-sided boundary patch with smooth Dirichlet trace is locally H^m up to that patch for every finite m. This is a local assertion; it neither inverts a bounded Dirichlet operator nor removes its kernel. In local flattened coordinates the principal coefficients are smooth and uniformly elliptic. Tangential difference-quotient estimates, followed by solving the equation for the second normal derivative, give the local H² estimate; differentiating and repeating gives H^m. A cutoff supported in a slightly larger patch localizes each step. Sobolev embedding and a finite boundary cover then give the C² traces used below, and indeed C∞ regularity. Here the trace is identically zero and the inhomogeneous term is zero. Thus q and ∇Γq are smooth on the compact wall independently of any proposed inverse uniqueness result. The same assertion covers the usual weak formulation of the actual scattering solution.

**E — outgoing expansion with derivatives.** For an outgoing Helmholtz solution outside a sphere enclosing D, the exterior representation on that sphere uses the smooth boundary traces and

\[
\Phi_k(x-y)=\frac{e^{ik|x-y|}}{4\pi|x-y|}.
\]

For bounded y its kernel expansion is uniform in θ, with derivatives in x:

\[
\Phi_k(r\theta-y)
 =\frac{e^{ikr}}{4\pi r}e^{-ik\theta\cdot y}+O(r^{-2}),\qquad
\partial_a\Phi_k(r\theta-y)
 =\frac{e^{ikr}}{4\pi r}ik(a\cdot\theta)e^{-ik\theta\cdot y}
  +O(r^{-2}).
\]

Integration over the fixed compact sphere, also for its normal-derivative kernel, gives a smooth F, differentiated far-field coefficient ik(a·θ)F, and the radial derivative estimates required for the flux limit. This justification uses the Helmholtz representation, rather than differentiating an arbitrary big-O term without control. The sphere is a mathematical integration surface, not a new observation or a change to the incident field.

**L — direct Rellich lemma and continuation.** If a homogeneous outgoing Helmholtz field in the exterior of a ball in R³ has zero full far field, it vanishes there. A homogeneous constant-coefficient Helmholtz solution that vanishes on a nonempty open subset of a connected open domain vanishes on that domain. Apply these only to s on its own G. These are the standard direct-field routines explicitly used in PREVIOUS_DECISION §3.1 and checked in PREVIOUS_REVIEW; those files identify the baseline use, not a new certification of these foundational results. They are not re-proved here.

R, E and L are declared classical analytical dependencies. No newly searched paper theorem, historical BE009 claim, W9 estimate, N/X classification or source-summary acceptance is used. No external source checking was requested or performed. Bibliographic novelty of (1) and the final relation has not been assessed.

# Lemma 1 — Exact transverse derivative and wall trace

## statement

For every real constant e with e·d=0, the field v_e=e·∇U is a homogeneous outgoing Helmholtz field on G with FF4 coefficient A_e(θ)=ik(e·θ)F(θ). On the actual wall,

\[
v_e=(e\cdot n)q,\qquad
\partial_n v_e=e_T\cdot\nabla_\Gamma q-H(e\cdot n)q. \tag{2}
\]

## proof

The fixed plane satisfies e·∇p=ik(e·d)p=0 exactly. Hence v_e=e·∇s, and E supplies the stated outgoing expansion. Constant-coefficient differentiation commutes with Δ+k².

Since U=0 on Γ, its tangential gradient is zero and ∇U=nq there. For a tangent vector t,

\[
t(q)=t(n\cdot\nabla U)
  =(D_t n)\cdot\nabla U+\nabla^2U(t,n)
  =\nabla^2U(t,n),
\]

because D_t n is tangent and ∇U=nq. In signed-distance coordinates on the fluid side,

\[
0=(\Delta+k^2)U|_\Gamma
  =\partial_n^2U+Hq+\Delta_\Gamma(U|_\Gamma)+k^2U|_\Gamma
  =\partial_n^2U+Hq.
\]

Decompose e=e_T+(e·n)n in ∇²U(n,e) to get (2). This computation is local on the fluid side; no field is continued through the material. All complex phases of q are retained. ∎

# Lemma 2 — Positive transverse flux with the FF4 constant

## statement

For each real e perpendicular to d,

\[
I_e(D)=\frac{k^3}{16\pi^2}
       \int_{\mathbb S^2}(e\cdot\theta)^2|F(\theta)|^2\,d\omega.
                                                               \tag{3}
\]

## proof

For any complex homogeneous Helmholtz solution v with real k,

\[
\operatorname{div}\operatorname{Im}(\overline v\nabla v)
 =\operatorname{Im}\bigl(|\nabla v|^2-k^2|v|^2\bigr)=0.
\]

Apply this to v_e on the complete truncated fluid G∩B_R, including all its fluid regions. The normal of the truncated fluid is **−n** on Γ and radial outward on Σ_R. Therefore

\[
\int_\Gamma\operatorname{Im}(\overline {v_e}\,\partial_n v_e)\,dS
 =\int_{\Sigma_R}\operatorname{Im}(\overline {v_e}\,\partial_r v_e)\,dS.
                                                               \tag{4}
\]

By (2), the left side equals I_e: the additional term
−H(e·n)²|q|² is real. In particular curvature has not been neglected or assumed to have a sign.

The differentiated expansion from E gives

\[
v_e=\frac{e^{ikr}}{4\pi r}A_e+O(r^{-2}),\qquad
\partial_rv_e=ik\frac{e^{ikr}}{4\pi r}A_e+O(r^{-2}).
\]

Consequently the right side of (4) tends to

\[
\frac{k}{16\pi^2}\int|A_e|^2\,d\omega
 =\frac{k^3}{16\pi^2}\int(e\cdot\theta)^2|F|^2\,d\omega.
\]

This proves (3), including its positive orientation and exact factor. ∎

# Lemma 3 — Nonzero radiation independently of obstacle uniqueness

## statement

For the actual original nonempty D, F is not identically zero. If e is a nonzero vector perpendicular to d, the right side of (3) is strictly positive. Also

\[
\int_{\mathbb S^2}\bigl(1-(d\cdot\theta)^2\bigr)|F(\theta)|^2\,d\omega>0.
                                                               \tag{5}
\]

## proof

If F vanished identically, L applied to s would first make s=0 outside an enclosing ball and then throughout its connected own exterior G. Smooth traces give U|Γ=p|Γ, contradicting U|Γ=0 and |p|=1 on the nonempty boundary. This invokes no comparison between two obstacles.

Continuity of F implies that it is nonzero on an open set of positive surface measure. The zero set of (e·θ)² is a great circle; the zero set of 1−(d·θ)² consists of two poles. Neither contains an open subset of S². Each weighted integral is therefore strictly positive. No quantitative lower bound uniform in D is claimed. ∎

# Lemma 4 — Pointwise tangential cancellation

## statement

For any real orthonormal frame (e_1,e_2,d),

\[
I_{e_1}(D)+I_{e_2}(D)+I_d(D)=0.                    \tag{6}
\]

## proof

At every point of Γ,

\[
\sum_{a\in\{e_1,e_2,d\}}(a\cdot n)a_T
 =\sum_a(a\cdot n)a-\sum_a(a\cdot n)^2n=n-n=0.
\]

Multiply its contraction with ∇Γq by conj(q), take the imaginary part and integrate. This is pointwise linear algebra on the actual complete wall. ∎

## Finite attacks, corrections, and the stopping position

**False outgoing extension.** Treating ∂dU as outgoing fails at the exact line

\[
\partial_dU=ikp+\partial_ds.
\]

The first term does not decay. If all three raw Cartesian derivatives were illicitly treated as outgoing, their purported nonnegative far-field fluxes would have strictly positive sum, contradicting the pointwise wall cancellation (6). This is an error in that extension, not a contradiction to the original problem.

For an explicit correction within the same diagnostic, the legitimate field w=(∂d−ik)U=(∂d−ik)s is outgoing. Its wall traces give the **additional** term −ikq in ∂nw. Thus its correct flux equation is

\[
I_d-k\int_\Gamma(n\cdot d)|q|^2\,dS
 =\frac{k^3}{16\pi^2}\int_{\mathbb S^2}(d\cdot\theta-1)^2|F|^2\,d\omega.
                                                               \tag{7}
\]

Equation (7) is a normalization/sign cross-check, not another mechanism or a phase-control assumption. The proof of the selected proposition needs only transverse derivatives and (6).

**Zeros, topology, and resonances.** q may vanish. Formula (1) stays smooth there, and no lower bound on |q| is assumed. No global arg(q) is chosen. The surface normal exists by the one-sided boundary hypothesis. Every actual wall and all own fluid are included in (4); any multiply connected fluid geometry is retained. No interior Dirichlet inverse, resonance removal, nested/crossing decomposition, or hidden intersection-fluid equality is used. In particular there is no restriction to a nonresonant or genus-zero subclass.

**What the plane supplies.** Transverse invariance of p makes the derivatives in Lemma 1 purely scattered fields. The nowhere-zero original coefficient-one p supplies the contradiction in Lemma 3. Algebra (2)–(6) applies more widely to an incident Helmholtz field annihilated by both transverse derivatives, conditional on nonzero scattering for strictness. The general transversely invariant incident solution is A exp(ikd·x)+B exp(−ikd·x); the original field is exactly its A=1,B=0 member. This containment statement selects no alternative illumination. The coefficient one remains fixed throughout. Multiplying an experiment by a nonzero complex scalar would scale both sides quadratically, but no such change is made here.

**The actual pair-comparison calculation fails to separate geometry.** If hypothetical original D_1,D_2 have equal complete complex far fields, the selected relation yields

\[
I_d(D_1)-I_d(D_2)
 =-\frac{k^3}{16\pi^2}\int(1-(d\cdot\theta)^2)
       (|F_1|^2-|F_2|^2)\,d\omega=0.               \tag{8}
\]

Both individual values are negative. There is no contradiction, no identification of the two integration surfaces, and no permission to continue one field through the other solid. Equality of this scalar is not equality of obstacles. Equation (8) is the recorded failed calculation. Deriving a geometry-to-phase separation from it would require additional mathematical input and lies outside the frozen diagnostic. No such extra assertion is postulated or pursued.

**Research scope.** The excluded assumption combination is a legal original response plus a nonnegative longitudinal wall integrand everywhere (indeed even a nonnegative integral). The original target does not assume that sign condition. No inspected historical construction has been shown to satisfy it. The exclusion therefore concerns only actual candidate phase prescriptions that do satisfy that condition. It proves neither general CB uniqueness nor nonexistence of legal exact pairs, and constructs no such pair. Complex far-field data have not been replaced by phaseless observations: |F|² here is only a derived quantity, so losing phase in (8) limits what this particular calculation can conclude.

**Reproducibility.** Starting from the stated actual-field equations, check (2) by the Hessian decomposition, (4) with the inner fluid normal −n, the FF4 factor in (3), and the pointwise frame sum in (6). Then check Lemma 3 before claiming strictness. No numerical experiment, computational certificate, additional physical measurement or external paper result is part of the claim.

# Proposition P — Strict longitudinal wall phase constraint

## statement

For every original legal D at the arbitrary preassigned k>0,d∈S² and coefficient-one incident plane, its actual response satisfies

\[
\boxed{\displaystyle
\int_\Gamma(n\cdot d)\operatorname{Im}
     (\overline q\,d_T\cdot\nabla_\Gamma q)\,dS
 =-\frac{k^3}{16\pi^2}\int_{\mathbb S^2}
      [1-(d\cdot\theta)^2]|F(\theta)|^2\,d\omega<0.}
                                                               \tag{P}
\]

Hence the continuous wall integrand is negative at some point. At such a point q≠0 and 0<|n·d|<1. On a neighborhood where q=ρ exp(iφ) with a smooth **local** phase, that sign is

\[
(n\cdot d)\rho^2 d_T\cdot\nabla_\Gamma\phi<0.
\]

In particular no actual original response can have this integrand nonnegative on its entire wall. This is a necessary single-body constraint, not an inverse uniqueness theorem.

## proof

Choose an orthonormal pair e_1,e_2 spanning d⊥. By Lemmas 2 and 4,

\[
I_d=-(I_{e_1}+I_{e_2})
 =-\frac{k^3}{16\pi^2}\int
       [(e_1\cdot\theta)^2+(e_2\cdot\theta)^2]|F|^2\,d\omega.
\]

The bracket equals 1−(d·θ)². Lemma 3 proves strict negativity. Smoothness and compactness imply that a strictly negative integral has a point with strictly negative integrand. At q=0 or n·d=0 or |n·d|=1 the integrand vanishes, so none of those cases occurs at that point. A nonvanishing smooth complex q admits a smooth phase on a sufficiently small neighborhood; direct differentiation gives Im(conj(q)∇Γq)=ρ²∇Γφ there. This proves every assertion at the declared author scope. ∎
