# Working blueprint: original problem remains incomplete

Terminal verdict: CHECKPOINT. No native whole-problem verification has run. The complete scoped necessity argument below is not an original-target proof. The final target statement is copied verbatim from the current input.

# Necessary phase winding in a bounded ambiguous-field region

This is a complete **scoped candidate theorem packet for the controller's separate fresh verification**. It does not prove either alternative of the original inverse obstacle problem. No proof-verification service has been run on this packet. The original fixed k, d and coefficient-one plane wave are retained throughout the physical statements. No novelty claim is made.

RH_MODE = RETHLAS_ONLY. History visibility: current input, public literature and fresh lane work; no old project proof contents.

## Definitions and dependency boundary

Fix k>0 and d∈S². For an admissible obstacle D as in the current input, write G_D=R³\closure(D) and U_D(x)=exp(ik x·d)+u_D^s(x). Admissible means bounded open, C∞ boundary, connected exterior; neither D nor its boundary is assumed connected.

For a C¹ complex function u that is nonzero along a piecewise C¹ closed curve γ, define

    wind(u,γ) = (1/(2π)) ∮γ Im(∇u/u)·dx.

This is the integer degree of u/|u| along γ. Orientation can change its sign; only its nonvanishing matters.

We use the following standard analytical facts with their precise instantiations:

1. **Exterior asymptotics and Rellich uniqueness.** If v solves (Δ+k²)v=0 outside a ball in R³ and satisfies the outgoing Sommerfeld condition, then v(rω)=e^{ikr}v∞(ω)/r+O(r⁻²), uniformly in ω. If v∞=0, then v=0 outside the ball. Applied to u_1^s−u_2^s this gives equality outside a ball. This statement, together with unique continuation, is the only far-field inverse step used here. Standard source: Colton–Kress, *Inverse Acoustic and Electromagnetic Scattering Theory*, 2nd ed. (1998), exterior radiation/Rellich results. paper_id=ColtonKress1998; theorem_id=Rellich lemma and outgoing far-field expansion (number not asserted); arXiv_id=not applicable. The same exact reduction and expansion are recorded in Ikehata, arXiv:1912.05139, pp. 1–3, §1.1 Step 2. Its public PDF and complete extracted text were read locally.
2. **Analytic continuation.** A distributional solution of the constant-coefficient elliptic equation (Δ+k²)v=0 on a connected open subset of R³ is smooth and real analytic. If it vanishes on a nonempty open subset, it vanishes throughout that connected set. This applies separately to real and imaginary parts and their real linear combinations. This is the standard analytic elliptic regularity/identity theorem, not an inverse uniqueness assumption.
3. **Smooth boundary regularity.** The physical Dirichlet solution for a bounded C∞ obstacle and smooth incident data is smooth up to its boundary locally from the exterior. In particular U_D and ∇U_D are bounded on the closure of the exterior intersected with each fixed bounded ball. Thus restrictions to bounded open subsets of G_D belong to H¹ and are continuous up to boundary portions inherited from ∂D. This is direct-problem elliptic boundary regularity.
4. **Elementary Sobolev calculus.** Lipschitz truncations of real H¹ functions satisfy the a.e. chain rule; ∇f=0 a.e. on a level set {f=c}. An H¹ function compactly supported in an open set is approximable there by compactly supported smooth functions. These facts apply to the truncations constructed explicitly below.

The following proofs supply the bounded-region, cutoff, current and phase-lift steps rather than importing a spectral-multiplicity or uniqueness theorem. In particular, no positive-supersolution, size, simple-spectrum, no-zero or simply-connectedness assumption is imposed on the original obstacles.

# lemma lem:bounded-region

## statement

Let D₁,D₂ be distinct admissible obstacles with identical full complex far fields at the fixed k,d. Let O be the unbounded connected component of G₁∩G₂. For at least one j∈{1,2}, H_j=G_j\closure(O) is a nonempty bounded open set. Each connected component Ω of this H_j is a nonempty bounded connected open subset of G_j, and u=U_j|Ω satisfies

    (Δ+k²)u=0 in Ω,  u∈H¹₀(Ω)∩C(closure Ω),  u=0 on ∂Ω.

No boundary regularity of Ω is asserted or needed.

## proof

Rellich uniqueness and analytic continuation give U₁=U₂ on O. The sets D_j are regular open: D_j=int(closure(D_j)), since their boundaries are smooth hypersurfaces with the local one-sided domain property. If both D₂\closure(D₁) and D₁\closure(D₂) were empty, the closures, and hence their interiors, would coincide. Therefore after interchanging indices there is x∈D₂\closure(D₁). Since D₂ is open and disjoint from O, it is disjoint from closure(O). Thus x∈H₁.

Outside a ball containing both obstacles, the common exterior is connected and contained in O. Hence H₁ is bounded. It is open as the intersection of G₁ with the complement of the closed set closure(O). Components of an open subset of Euclidean space are open, so each Ω is an open connected bounded subset of G₁.

Let y∈∂Ω. If y were in H₁, a small ball in H₁ meeting Ω would put y in Ω, a contradiction. Thus y∈∂H₁⊂∂G₁∪∂O. Also ∂O⊂∂D₁∪∂D₂: a point of G₁∩G₂ in the closure of O has a connected ball in G₁∩G₂ meeting O and so belongs to O; it cannot be a boundary point. Points of ∂O cannot lie in the interior of either closed obstacle, either. These observations leave only the two obstacle boundaries.

On ∂D₁, U₁=0. At a point of ∂O\∂D₁ in closure(G₁), the point belongs to G₁∩∂D₂. Take a sequence from O approaching it, use U₁=U₂ there, and use the exterior continuity of U₂ with zero Dirichlet value. This gives U₁=0 at that point. Consequently u is continuous on closure Ω and vanishes on all of ∂Ω. Local smooth boundary regularity of U₁ and interior smoothness imply u∈H¹(Ω).

For completeness, zero continuous boundary values here really imply H¹₀ without a trace theorem for Ω. If f is either real component of u, set Tε(f)=sign(f)(|f|−ε)₊. Its support is a compact subset of Ω: continuity on the compact closure and the zero boundary value exclude accumulation on ∂Ω. The Sobolev chain rule gives Tε(f)→f in H¹ as ε↓0; for the gradient use ∇f=0 a.e. on {f=0}. Each Tε(f) can be mollified within Ω. Thus f∈H¹₀(Ω), and the same holds for u. The equation is inherited from G₁. ∎

# lemma lem:physical-phase-rigidity

## statement

For any admissible obstacle D, U_D cannot be a fixed complex multiple of a real-valued function on any nonempty open subset of G_D. In particular U_D does not vanish on an open subset of G_D.

## proof

If e^{-iα}U_D is real on a nonempty open set, the real-analytic Helmholtz solution Im(e^{-iα}U_D) vanishes throughout the connected G_D. But along x=td for sufficiently large t,

    Im(e^{-iα}U_D(td)) = sin(kt−α)+O(t⁻¹).

Taking t_n=(α+π/2+2πn)/k>0 gives a limit of 1, a contradiction. If U_D vanishes on an open set, it also has a fixed phase there, so that case is excluded. This uses the prescribed coefficient one, without any coordinate rotation or rescaling. ∎

# lemma lem:weighted-phase-lift

## statement

Let Ω⊂R³ be bounded open and let u∈H¹(Ω;C)∩C(closure Ω) be C² in Ω, vanish on ∂Ω, and solve (Δ+k²)u=0. Let V be any connected component of {x∈Ω:u(x)≠0}. If u/|u| has a single-valued real C² phase lift θ on V, so u=ρe^{iθ}, ρ=|u|>0, then θ is constant on V.

There is no boundedness assumption on θ and no regularity assumption on ∂Ω or ∂V.

## proof

The boundary of V is contained in ∂Ω∪{u=0}: at an interior nonzero point a small nonzero ball would connect that point to V. Thus u vanishes continuously on ∂V. The imaginary part of conjugate(u)(Δ+k²)u=0 gives

    div(ρ²∇θ)=0 in V,
    ρ²|∇θ|² ≤ |∇u|²,  |∇ρ|² ≤ |∇u|².

In particular E=∫_V ρ²|∇θ|²<∞. Choose a smooth χ:[0,∞)→[0,1] that is zero on [0,1], one on [2,∞), and has |χ'|≤C. Let ηε=χ(ρ/ε). Its support is compact in V. To see this even if V is one of infinitely many components, any accumulation point in closure Ω of a sequence in V with ρ≥ε has ρ≥ε and lies in Ω; a small nonzero ball then makes the accumulation point belong to V. The compactness of closure Ω finishes the argument.

The cutoff energy satisfies

    Aε = ∫_V ρ²|∇ηε|²
       ≤ 4C² ∫_{V∩{ε<ρ<2ε}} |∇ρ|²  → 0.

The convergence follows from dominated convergence and ρ>0 in V. For M>0 use the bounded truncation T_M(t)=max(−M,min(t,M)). The compactly supported H¹ test function ηε²T_M(θ) is admissible in the divergence equation. Integration by parts gives

    ∫_V ηε² ρ² 1_{|θ|<M}|∇θ|²
       = −2∫_V ηε T_M(θ) ρ²∇θ·∇ηε.

The absolute value of the right side is at most 2M E^{1/2}Aε^{1/2}, which tends to zero. The left side tends, by dominated convergence, to ∫_{|θ|<M}ρ²|∇θ|². Therefore this integral is zero for every M. Since θ is finite at every point of V, letting M run through the positive integers yields ∇θ=0 a.e., hence everywhere by smoothness. Connectedness makes θ constant. ∎

# lemma lem:phase-periods

## statement

Let V⊂R³ be open and connected, and u∈C²(V;C) be nonvanishing. Either there is a real C² lift θ with u=|u|e^{iθ}, or there is a piecewise C¹ closed curve γ⊂V with wind(u,γ)≠0.

## proof

The C¹ one-form a=Im(du/u) is locally d(arg u), so it is closed. For a closed curve γ, local arguments along successive subintervals of γ change by a total integer multiple of 2π. Thus ∫γa∈2πZ. If all such integrals vanish, fix x₀∈V and an argument α₀ of u(x₀), and define θ(x)=α₀+∫_{x₀}^x a along any piecewise smooth path. Open connected subsets of Euclidean space are path connected by polygonal paths. Vanishing closed-path integrals makes θ well defined. Locally its gradient is a and it agrees with an argument of u, so θ is C² and u=|u|e^{iθ}. The contrapositive proves the alternative. ∎

# theorem thm:mandatory-winding-for-ambiguity

## statement

Fix exactly the k>0 and d∈S² of the original input. Suppose two distinct admissible sound-soft obstacles D₁,D₂, with the coefficient-one incident plane wave exp(ik x·d), have identical full complex far fields for every observation direction. Define O and choose j,Ω as in Lemma lem:bounded-region. Then **every** connected component V of {x∈Ω:U_j(x)≠0} contains a piecewise C¹ closed curve γ such that

    (1/(2π)) ∮γ Im(∇U_j/U_j)·dx ∈ Z\{0}.

In particular no such V is simply connected. If Ω is simply connected, U_j must have a zero in its interior. All these conclusions are necessary conditions on a hypothetical ambiguous pair; they are not a proof that such a pair exists or cannot exist.

## proof

Lemma lem:bounded-region gives all the bounded-domain, continuity, finite-energy, equation and zero-boundary hypotheses of Lemma lem:weighted-phase-lift. By Lemma lem:physical-phase-rigidity the nonzero set in Ω is nonempty, and U_j cannot have constant phase on any of its open components V. If all its phase periods on V vanished, Lemma lem:phase-periods would give a phase lift, and Lemma lem:weighted-phase-lift would make the phase constant, a contradiction. Hence a nonzero integer period exists on every V. A simply connected V has zero periods (or a global argument by the same path argument), so cannot occur. If Ω were simply connected and U_j never zero there, V=Ω would contradict this. ∎

## Scope limitations and first unresolved implication

This theorem keeps the original physical assumptions when deriving a necessary condition. It does not assume, and does not establish, that the required phase winding is forbidden for a sound-soft scattered field. The **first unresolved implication** is:

    The complete physical sound-soft plane-wave conditions
    ⇒ no nonempty bounded Ω⊂G_D with U_D∈H¹₀(Ω)∩C(closure Ω), U_D=0 on ∂Ω,
       whose every nonzero component carries nonzero phase winding.

The right-hand configuration would have to be excluded to close this uniqueness route. It has not been excluded. Outgoing radiation alone is insufficient, as the explicit monopole ring test in FAILED_TESTS.md shows. Conversely, constructing a winding eigenfunction does not meet the full incoming plane-wave and obstacle-boundary requirements of alternative B.

## Reproduction

Read the current input, the four lemmas in order, and the final scoped theorem. Check the weighted cutoff limit directly; no floating-point computation enters its proof. Reconstruct the bounded region using the unbounded common exterior, not an arbitrary raw set difference. Consult SOURCE_RECORDS.md for downloaded primary sources, and VALIDATION.json for actual verification status. The controller may submit this complete scoped packet to a separate fresh verifier with its own scoped statement; this native worker has not submitted it to the whole-original-problem tool.


# theorem thm:original-target

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

Not completed. The scoped lemmas give compulsory phase winding in a bounded zero-trace region if an ambiguous pair exists. The first unproved implication is that the full physical smooth sound-soft plane-wave conditions exclude such a region. No admissible exact pair for alternative B has been constructed. Neither alternative A nor alternative B is proved here.
