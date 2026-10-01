# C092 independent analysis/geometry full-chain review — frozen V1

Terminal verdict: **CHECKPOINT**.

Review finding: **No critical mathematical error or proof gap identified in the exact scoped V1 statement and its complete carrying proof.** The original inverse-obstacle problem remains UNRESOLVED. This is a nonauthor audit, not a verifier-service return, formal proof, global P/S theorem, or original uniqueness decision.

## 1. Identity, exposure, and exact input binding

Reviewer role: NONAUTHOR_ANALYSIS_GEOMETRY; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. Requested model gpt-6-astra with ultra reasoning; effective backend UNKNOWN. This is one delegated context under the existing C092 lead. No child context, second model session, verifier request, service/configuration action, Git action, Goal action, numerical scattering solve, or installation was made.

Read first: the complete current USER_ATTACHMENT.md and BOUNDARY.json, the exact original data/c018_original/C018_NATIVE_LEAD_001.md, and COMMON_INPUT.md. Native memory_init was actually invoked before mathematical reconstruction, followed by branch_update and append-only records. The current BRIEF was also read. The whole frozen PROOF_V1.md was read in consecutive untruncated portions, including all of its appended C090 proof. No other reviewer's draft was read. An author supplied only the operational fact that installed `pdftotext` can run by PATH; no mathematical conclusion was inherited from that message.

| Artifact | Actual SHA256 |
|---|---|
| review_inputs/STATEMENT_V1.md | `7ef5fa7ae269c6ca1aae872bd054f770b8141c99f3bd2aab873fd3e9a0014b53` |
| review_inputs/PROOF_V1.md | `92c8ad5bf2c790b39a80cc73a00662466762e9f57d7de796f454d513d7a44a63` |
| input/C090/phase084/SUBMITTED_PROOF_REQ1.md | `558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db` |
| Separately nominated LEAD_FINITE_STEP_AND_FAMILY_BOUNDARY.md | `abe7258ba26c9722947ad355ab630594f8c60b0b499b3859ed281b66acbeeb3c` |

Both V1 hashes match BINDING_V1.json. An executable comparison confirms that the complete embedded C090 proof equals the staged original text after normalization of line endings by Python text reading and stripping terminal whitespace. The raw-file hashes above remain distinct from that textual inclusion check.

The separate lead follow-through is reviewed in Section 10 below, outside V1 and outside any future fresh acceptance unless separately submitted. Any later V2 is outside this V1 report.

## 2. Exact theorem and quantifiers audited

For each fixed nonempty admissible smooth obstacle D at the original k>0, direction d, and coefficient-one plane wave, define its complete physical far field f with the factor 1/(4πr), and the actual complete residual objective for the pair (D,D+a). The claim concerns sufficiently large longitudinal translations a=td, with constants allowed to depend on this fixed D,k,d. It asserts uniformly over every real transverse unit vector e:

    E_ee(td) - E_d(td)/(2t) = -2π |f(d)|²/t² + O_D(t^-3).

In particular E_d(td)=0 forces a negative transverse translation curvature. If the full independent two-wall real shape derivative vanishes, the same curvature is the full normal-graph Hessian on (0,e·ν₂), so complete semistability is impossible. The proof also rules out translation-local minima on that distant longitudinal ray.

The obstacle class remains arbitrary within the fixed-seed requirement: all admitted components, smooth one-sided boundary, and connected own exterior are kept. No convexity, symmetry, star shape, spectral exclusion, backward nonvanishing, q nonvanishing, common-background deletion, or finite angular model is inserted. For each selected finite t the pair is bounded; no uniform common enclosing container as t→∞ is claimed.

The geometric subclass is nonempty and specified before imposing stationarity: choose any actual nonempty admissible D and take sufficiently large finite t. This is not evidence that any member is fully stationary. The candidate correctly does not claim such a member exists.

## 3. Reconstruction of the entire inherited forward foundation

I did not use C090's historical acceptance as a premise. Its complete argument is included in the frozen proof and was reconstructed as follows.

1. **Geometry.** A compact smooth whole boundary has a finite atlas and a positive tubular radius. The explicitly cut off map T_g is a compactly supported ambient perturbation of identity. Its derivative bound below 1/2 gives global injectivity and a quantitative lower Lipschitz bound; properness and local invertibility give surjectivity. All material/fluid components and connectedness of the exterior are transported by a genuine ambient diffeomorphism. The local graph and separated-chart argument gives uniform reach in a sufficiently small C² neighborhood. None of this assumes that arbitrary varying obstacles form a compact class.

2. **Outgoing operator.** On an enclosing sphere the all-mode outgoing multipliers are k h_l'(kR)/h_l(kR). The spherical-Bessel Wronskian gives Im T_l=1/(kR²|h_l(kR)|²)>0. The displayed finite polynomial representation gives h_l≠0 on positive real arguments and T_l=-(l+1)/R+O(l^-1) at fixed kR; the coefficient-product estimate and Cauchy derivative estimate justify this asymptotic. Thus the physical form is a compact perturbation of the coercive reference form. The latter controls H¹ through the gradient and outer trace; the connected bounded fluid domain argument is valid because the sphere has an obstacle-free collar.

3. **Invertibility without a spectral loophole.** The imaginary part of the homogeneous variational equation annihilates every sphere coefficient. The outgoing extension is zero outside and analytic unique continuation gives zero throughout the connected own exterior. Fredholm index zero then supplies the inverse. The incident forcing is exactly ∂_r p-Tp, rather than zero; this distinction is retained. Arbitrary full-wall outgoing Dirichlet data are constructed by a collar lift and the same physical inverse.

4. **Moving geometry and regularity.** Pullback retains the same outer operator because the map is identity near the sphere. The displayed coefficient perturbation and Neumann-series bound provide a fixed-neighborhood inverse and its parameter derivatives. The material-outward DtN has the indicated minus sign in the weak inner-boundary Green formula. The local difference-quotient argument uses only the finite coefficient derivatives stated: H² from tangential quotients and solving for the second normal derivative, then H³/H⁴ by differentiation and normal recovery. It supplies the C¹ q and kernel bounds used below. The difference equation has an H² source because coefficient differences are C³ at the coefficient level and the comparison field is H⁴. Graph C⁴ control is sufficient for that step. There is no inverse of a shape-control operator hidden here.

5. **Reciprocity and Euler traces.** Exterior representation with material-outward normal gives f_w=∫(b∂_νP-P∂_νw). Applying bilinear Green to the two outgoing fields w and s_θ cancels the extra term and yields F b=∫bK with no conjugate on K. Differentiating the complete zero trace gives v=-wq and z=-2V·∇v-D²U[V,V], with an additional -qA·ν for a nonaffine path. The wall identities U_νν=-Hq, D²U(τ,ν)=τ·∇_Γq, D²U(τ,τ)=q II(τ,τ) produce the exact displayed tangent/curvature expression. The transport recalculation, translation check, and fixed-surface reparametrization check agree. In current normal affine coordinates it reduces to 2hΛ(hq)+Hh²q.

6. **Remaining appended sections.** The whole closed-surface integration by parts places the surface Jacobian inside the pulled-back divergence. The C¹ multiplier bound on H^{1/2} follows from its fractional difference quotient; its extra local kernel is integrable in surface dimension two. The complete DtN bound gives the stated quadratic forward bound and integration gives the Taylor remainder. These stronger C090 remainder estimates are valid as written but are not needed to determine the C092 curvature sign. None of the appended translation, tangential, q-zero, component, density, or high-frequency hostile checks conflicts with the core argument.

The Banach-space coefficient/inverse construction also justifies C² dependence along the nonlinear smooth graph path used in C092 Section 7, not merely differentiation along one affine line. All relevant finite directions and graph accelerations are smooth. Standard trace, compact embedding, and Fredholm facts are used at their ordinary bounded smooth-domain scopes; no inaccessible paper theorem is carrying the C092 conclusion.

## 4. Exact physical translation and strict forward nonvanishing

For x in the translated own exterior, U_a(x)=exp(ikd·a)U(x-a) has exactly the original incident part exp(ikd·x). Translation preserves outgoingness and the whole zero boundary. The established direct uniqueness identifies it with the physical translated solution. Its far field is exp(ik(d-θ)·a)f(θ), hence the full objective is

    E(a)=∫ |f(θ)|² [1-cos(k(d-θ)·a)] dθ.

The factor 1/2 in the residual norm is correctly consumed by |1-exp(iφ)|²=2(1-cosφ). Its first and second translation derivatives have the displayed factors k and k² and the correct signs.

If f vanished identically, all outgoing spherical modes would vanish, then s=0 in the connected exterior, contrary to s=-p and |p|=1 on a nonempty boundary. Thus N=||f||²>0. If a≠0 and the full translated residual vanished, continuity gives an open patch on which f≠0. The continuous phase there would have values in 2πZ, hence its spherical gradient would vanish; the tangential projection of a cannot vanish on an open patch unless a=0. This establishes the claimed strict nonzero residual for every nonzero translation. Boundedness independently excludes D+a=D.

At the forward point the representation gives

    f(d)=ik∫_Γ d·ν + ∫_Γ conjugate(s) ∂_νs.

The first integral is zero by the divergence theorem for the complete bounded material. Green's identity in the own truncated exterior uses inner normal -ν and therefore yields a positive outgoing imaginary flux. With the exact 1/(4πr) normalization its limit is kN/(16π²), so Im f(d)=kN/(16π²)>0. This checks both the optical sign and the normalization, and establishes W₀=2π|f(d)|²>0. No inference about f(-d) is made.

## 5. Endpoint smoothness without symmetry

For d as polar axis, u=1-θ·d and ρ²=u(2-u). The area measure is du dφ. Near either pole, w=|f|² is a smooth function F(y) of transverse coordinates y=ρη and the axial coordinate ±sqrt(1-|y|²).

For the unweighted average and each even quadratic angular weight, the function of the real variable ρ obtained by angular integration is smooth and even: replace ρ by -ρ and then shift φ by π. For any finite required number of u derivatives, expand F to sufficiently high finite Taylor order and retain the derivative bounds of the remainder. Odd total transverse degree integrates to zero. The even terms are polynomials in ρ², while the remainder and its differentiated versions vanish to the required order. Thus the averages are C^m in ρ² for every m, and therefore C∞ in u up to both endpoints. This is the frozen Taylor justification written out as a dependency check, not a new repair.

The same argument applies to the mixed sinφ cosφ weight. Writing e=αe₁+βe₂ makes M_e a quadratic combination of three fixed smooth functions. With α²+β²=1, all needed norms are uniformly bounded. No axial symmetry of w is used.

The exact constants are W(0)=2πw(d), W(2)=2πw(-d), M_e(0)=πw(d), and M_e(2)=πw(-d). Therefore V_e=u(2-u)M_e has V_e(0)=V_e(2)=0, V'_e(0)=W₀, and V'_e(2)=-W₂. The distinction between π and 2π is correct.

## 6. Integration signs, uniform remainder, and threshold

Set A=uW and K=kt. Direct integration by parts gives exactly

    E_d(td) = -2W₂ cos(2K)/t
       + [A'(2)sin(2K)-∫ A'' sin(Ku)du]/(kt²),

    E_ee(td) = [-W₂ cos(2K)-W₀]/t²
       + [-V''_e(2)sin(2K)+∫ V'''_e sin(Ku)du]/(kt³).

These signs were recomputed from the definite integrals, not accepted from the author display. All lower endpoint sine terms vanish. Eliminating the backward cosine term yields precisely E_ee-E_d/(2t)=-W₀/t²+r₂-r₁/(2t).

The constants C₁=(|A'(2)|+||A''||_{L¹})/k and C₂=sup_e(|V''_e(2)|+||V'''_e||_{L¹})/k are finite. Their stated combination C_D=C₁/2+C₂ bounds the error uniformly for every transverse unit e. No division by W₂ occurs, so a zero backward amplitude is fully covered. The estimate itself holds for all positive t; the sign conclusion needs the explicitly larger threshold.

Taking T_D>2C_D/W₀ makes the error smaller than W₀/(2t²), giving E_ee≤-W₀/(2t²)=-π|f(d)|²/t² whenever E_d=0. Enlarging T_D beyond the finite d-width of D plus one separates the projected d intervals, hence gives genuinely disjoint closures with a positive distance. It is not a mistaken use of positive Hausdorff distance as disjointness. These constants are qualitative exact finite constants, not numerical certificates or uniform bounds over varying seeds.

## 7. Actual residual adjoint and the full Hessian

The superposition Z_j=∫U_j^(-θ)conjugate(R(θ))dθ has the required own zero walls and incidence I_R, with only Z_j-I_R outgoing. Uniform smooth test-field dependence and the reciprocal kernel justify integration and normal differentiation. This is a deterministic construction from the actual complete residual; no freely selected adjoint is present.

The bilinear kernel and the first-linear complex inner product give

    DE[h₁,h₂]=-∫h₁ Re(q₁ζ₁)+∫h₂ Re(q₂ζ₂).

The signs are correct for R=f₁-f₂. Arbitrary smooth real wall functions give the asserted equivalence with pointwise complete wall stationarity. Every component participates, and no trace is divided by.

Full stationarity implies zero derivative for translation of the second obstacle in direction d, so the axial hypothesis of the curvature result is satisfied. For a transverse translation, normal projection of the whole translated compact boundary gives a smooth graph g_s with derivative e·ν₂. Its second derivative need not vanish. The exact chain rule is

    E_translation''=D²E_graph[(0,e·ν₂),(0,e·ν₂)]
                      +DE_graph[(0,g''₀)].

The last term vanishes only because complete stationarity has already been imposed. Axial stationarity alone or even all three translation first derivatives would not justify removing it. The frozen proof respects this ordering.

Consequently the computed curvature is genuinely the complete paired real objective Hessian, including its positive squared first-response term and every residual second-response contribution. A direction with first component zero is an allowed direction in the full paired space. The strict inequality excludes semistability, and the C² expansion of the current-normal affine path gives two-sided local physical descent. A small enough parameter preserves admissibility and the initial disjointness. No accumulated or terminal descent assertion is hidden in this step.

## 8. Hostile checks and first unsupported original implication

The diagonal check gives a positive translation Hessian at a=0, so the distant sign has not been incorrectly extended through the diagonal. The backward-zero case does not break the formulas. A common translation of both obstacles multiplies the residual by a unit phase and leaves E invariant; the negative directions move only the second obstacle. All uses of fields remain in their own exteriors. Multiple material/wall components and q zeros do not change any step.

There is **no identified first unsupported line within the frozen scoped theorem**. There is also no exact stationary example. The first unsupported original-scope implication would be to infer a P exclusion or a signed complete Hessian direction for an arbitrary genuinely different pair from this distant longitudinal-translate calculation. No argument makes an arbitrary pair a translate of a single seed, and even a universal P/S result would not by itself exclude distinct R=0 pairs.

C067/C068/C091 RESULT files and C090's scope table/errata were read for provenance. Their acceptance labels were not proof premises. Old projected-normal and common-component objectives differ from the present complete two-own-far-field objective. The reviewed contribution is the exact forward-endpoint cancellation and resulting sign on the declared physical subclass; this audit makes no literature-first claim and does not certify all historical deduplication narratives.

## 9. Actual executable checks and source handling

`EXACT_ALGEBRA_CHECK.py` uses only Python's standard library and exact rational arithmetic. It independently computes angular monomial moments divided by π and a definite exponential-antiderivative recurrence. Its actual run checks 165 coordinate monomials of degree at most eight, 660 weighted latitude endpoint cases, 825 exact integration identities, and 5,940 odd-cancellation Taylor cases. All passed. The same run verified input hashes and embedded C090 text inclusion. The complete source, raw log, and structured result are saved. These are algebra and byte checks, not a physical-scattering numerical certificate or a replacement for the analytic smooth-function proof.

Actual native theorem searches returned unrelated or differently scoped results; none was imported. The latitude search raw output is preserved. The downloaded and locally extracted [Colton–Kress 2009 survey](https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/colton-kress-2009.pdf) was read around its definitions, Theorem 2.1, Lemma 2.2, Corollary 2.3, and Theorem 2.6. Its outgoing expansion and boundary representation use u∞=f/(4π). Its Rellich statement follows from the outgoing expansion and analyticity. These agree with the frozen direct derivations and supply context only; no source theorem is an additional missing premise.

Attempts to import fitz and pypdf failed with actual ModuleNotFoundError; nothing was installed. Installed `pdftotext -layout` then succeeded. The earlier observation of no displayed path was corrected: mixed PowerShell table formatting was not evidence that the command was unavailable. Neither tool failure affected a mathematical conclusion.

## 10. Separate audit of the lead finite-step and family-boundary document

This section is bound to the supplemental hash in Section 1, not to V1 acceptance. No critical error or gap was identified in that additional argument.

**Third derivative.** Near a pole write θ·e=ρ(η·e). The cubic factor is of odd angular degree; its product with the constant Taylor term averages to zero. The first possible nonzero averaged term has total transverse degree four. Odd degrees vanish after combining the Taylor terms of w and exp(-iksρ η·e). Consequently G is a smooth function of ρ² with G=O(ρ⁴), hence G=G'=0 at both u endpoints. The finite-order Taylor remainder argument is uniform for e in the transverse unit circle and |s|≤s₀. Three integrations by parts retain only G'' endpoint terms and an integral of G''', exactly as encoded by C₃. Multiplication by k³ cancels (kt)^-3, so the stated bound is C₃/t³ with no missing k.

**Finite gain.** Half of E_ee≤-W₀/(2t²) contributes -W₀s²/(4t²). The third-order remainder is at most C₃|s|³/(6t³). The declared threshold t≥4C₃s₀/(3W₀) makes it at most W₀s²/(8t²). Choosing one sign makes the actual linear term nonpositive. If full stationarity holds, that term vanishes and both signs give the stated finite gain. The phase covariance recomputes the entire physical solution exactly along the rigid path. Transverse displacement does not alter the separation of d-projections. This is an exact finite legal response, but does not construct a full-wall critical point.

**Axial criticality when W₂>0.** At successive sufficiently large points with cos(2kt)=+1 and -1, the O(t^-2) remainder is smaller than the magnitude of the leading ±2W₂/t term. The signs alternate, and continuity supplies an unbounded sequence of axial critical points. These remain only one-parameter critical points. No existence conclusion is drawn if W₂=0.

**All-direction floor.** The latitude average about an arbitrary v is endpoint smooth by the same argument; taking rotations in compact SO(3) controls its C¹ norm uniformly without requiring a global choice of transverse frame. The displayed single integration by parts yields |H(a)|≤C_far/|a| and hence E(a)≥N-C_far/|a|. For any δ>0, choose a sufficiently large outer radius and combine the N/2 bound outside it with the positive continuous minimum on the compact annulus δ≤|a|≤R. The nonzero-residual lemma applies to every a≠0. Therefore inf_{|a|≥δ} E(a)>0, and every translation-only sequence with E→0 has a→0.

**Hausdorff claim.** For any nonempty compact K and a≠0, translation gives d_H(K,K+a)≤|a|. Let x maximize v·x on K with v=a/|a|. For every y∈K, v·(x+a-y)≥|a|, so dist(x+a,K)≥|a|. The reverse inequality follows. This uses no convexity and proves the displayed equality exactly. The residual floor therefore prevents a protected distinct endpoint throughout the translation family.

The supplement strengthens the finite-step interpretation while exposing its actual terminal limitation. It does not extend the physical S exclusion beyond the specified subclass. Review recommendations require no author correction to either nominated document.

## 11. Reproduction and final scope

From the current workspace run:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe staged_continuation/continuation_092/reviews/ANALYSIS/EXACT_ALGEBRA_CHECK.py

Read the frozen formulas and complete carrying argument, then recompute Sections 4–7 above; the exact check log corroborates only the algebra/binding portions. No installation is needed. Check REVIEW_STATUS.json and CHECKSUMS.sha256 for the audit artifacts.

The reviewer has not originated or self-certified an author repair. Original status remains UNRESOLVED, formalization NOT_FORMALIZED, and verifier-service acceptance is not asserted here. The one first open original-bearing arrow remains an actual P exclusion or negative complete paired Hessian mechanism for arbitrary non-diagonal own-exterior pairs outside the audited geometric subclass.
