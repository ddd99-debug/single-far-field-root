ADVICE_ONLY — sub66 — 2026-10-23 UTC — execution_backend: PHAROS.

A complete common **local** inward collar has a known applicable method for a sufficiently small, independently declared finite affine family of the analytic torus. The method combines the actual exterior inverse with quantitative analytic boundary regularity. It can accommodate a separately declared sufficiently shallow housing, with its initial gap chosen once before n/h/qualification. It does not certify an already specified deeper housing or a useful escape corridor. This is an applicability assessment, not a new verified family theorem or a numerical collar certificate.

Accepted be009316fe50f7a8 already constructs W for one fixed B, glues a complete collar, and selects δ inside it. Its proof explicitly calls that width qualitative. Accepted edce6d1507222d53 supplies the actual outgoing problem, wall smoothness and source conventions; accepted 9c6765dbbdd8695f supplies a fixed-domain inverse, unchanged incident load and the correct normal pullback. Its finite-order shape regularity alone supplies no uniform spatial analyticity. [N1–N3]

At the declaration stage fix V(x)=Mx+b near B, a compact interval |t|≤τ, and Φ_t=I+tV there; use a fixed smooth cutoff farther away so Φ_t is identity near an enclosing sphere. Require invertibility, positive tubular/embedding margins, and containment in the permitted support. The cutoff need not be analytic: only the complete near-wall region needs analytic coefficients. A finite number of prescribed affine directions works identically with a compact parameter box. Every shrink of this box occurs before qualification. Any extra intended transversality is a separate geometric condition; it is not needed for the collar argument.

Write F_t=DΦ_t, J_t=det F_t and A_t=J_t F_t^{-1}F_t^{-T}. On the fixed truncated exterior, let 𝓑_t be the full outgoing weak operator with coefficients A_t,J_t and the unchanged sphere DtN. The actual pullback is

    u_t=U_Bt∘Φ_t=𝓑_t^{-1}ℓ_p,
    ℓ_p(v)=〈∂_r p−T_R p,Tr_R v〉,     p=exp(ik d·x).

This is precisely 9c's physical formulation. If N=||𝓑_0^{-1}|| and the declared interval satisfies sup_t||𝓑_t−𝓑_0||≤1/(2N), then ||𝓑_t^{-1}||≤2N and sup_t||u_t||H¹≤2N||ℓ_p||. The matrix formulas give the required operator perturbation bound. No material eigenfrequency is excluded. N may be large; no nontrapping or frequency-uniform estimate is imported. This solves the actual new problem for every t. Transporting W_0 instead would change the differential operator and generally would not give U_Bt.

The decisive primary input is Costabel–Dauge–Nicaise, *Smooth domains*, February 2010, Theorem 2.7.1, pp.104–107. For an analytic boundary piece, a second-order analytic elliptic system and admissible complementing analytic boundary operators, (2.68) controls every derivative order by factorial weights and lower-order solution/data norms. Scalar Helmholtz with zero Dirichlet data satisfies these hypotheses. Crucially, Remark 2.6.8, p.104, makes the constants in the underlying estimates depend continuously on the chart radius, basic H² estimate, inverse highest-normal coefficient and coefficient analyticity moduli. The normal-derivative induction is proved in Proposition 2.6.4, pp.101–102. [L1](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf)

Here is the project-specific applicability inference. Use a fixed finite analytic atlas of ∂B with nested charts. Near B, F_t is spatially constant. After flattening, the coefficients have common bounds of the form

    ||∂^α a_t||∞ ≤ M_a ρ_a^{−|α|}|α|!,

with uniform ellipticity and a nonzero second-normal coefficient. Fixed torus charts, bounded F_t and F_t^{-1}, and fixed k determine these constants. The scalar Dirichlet complementing condition persists. The basic local H² constant is uniform by absorbing a small H²→L² coefficient perturbation on fixed charts. Thus the cited analytic estimate has one constant A for the family. Since Lu_t=0 and the boundary data are zero, its right side reduces to the uniformly bounded H¹ norm. Sobolev embedding on smaller half-charts then gives, with constants independent of t,n,h,

    ||∂^α u_t||∞ ≤ M_* L_*^{|α|}|α|!.

All derivatives, including normal ones, occur here. Convergent Taylor extensions, a finite shrunk tubular cover and agreement with the physical exterior on overlaps give a single-valued W_t throughout

    G_Bt ∪ {x∈R³ : dist(x,∂B_t)<ε_*}.

The width can be selected below the common chart and tubular radii and a fixed geometric multiple of L_*^{-1}. Local analytic data control the radius; the exterior inverse controls the amplitude M_*. These are dependencies, not evaluated numerical values. Torus topology introduces no additional monodromy in this small tubular construction. [N1–N3; application of L1]

The physical conormal is also accounted for:

    q_t=∂_νt p+Λ_Bt^+(−p),
    q_t∘Φ_t=|F_t^{-T}ν| ∂_νu_t.

Spatial analyticity of q_t follows from the full derivative estimate and analytic normal. It is not a claim that the DtN maps arbitrary smooth data to analytic data. Parameter analyticity has a separate primary check: Dölz–Henríquez, arXiv:2305.19853v2, Assumptions 2.8/4.4 and Corollary 4.9, prove holomorphic dependence of the pulled-back physical Neumann trace in L². Their direct formulation (4.13)–(4.15) uses an invertible combined-field equation for the fixed plane wave, including at interior resonances. Finite affine analytic families meet the bi-Lipschitz, summability and piecewise C¹,¹ hypotheses. This parameter result alone does not give a spatial collar or an analytic-space DtN norm. [L2](https://arxiv.org/pdf/2305.19853v2)

For a separately prescribed C_t, the necessary domain comparison is the **whole layer** condition, with a positive margin:

    closure(C_t)⊂B_t,
    B_t\closure(C_t) ⊂ {dist(x,∂B_t)<ε_*/2},

together with the required smoothness and connected exterior. Proximity of selected mouth points is insufficient. A declared inward normal-graph housing with depth between δ/2 and 2δ fits if, for example, 2δ<ε_*/2. C_t need not equal Φ_t(C_0); its independent motion must preserve that inequality over the whole parameter box. Choose δ and the geometry once, before n,h or any successful residual. If C_t was already fixed outside this bound, the present argument does not certify it. Nor may this selection be relabeled as a continuation of an old qualified design with a different gap.

With that inclusion W_t exists on all G_Ct, and exterior uniqueness supplies the actual cancellation

    W_t=U_Ct+P_Ct(W_t|∂C_t).

This supplies the target trace for possible source retuning. It supplies neither its passive finite-row realization nor a relative residual budget.

What is paid is precise: the accepted actual solver and fixed-B mechanism; a primary factorial boundary estimate with explicit constant dependencies; and an applicable uniformization mechanism for this small analytic family. A future consumer still has to instantiate its charts, parameter inequalities and complete housing inclusion. Merely recursively generating normal derivatives from (0,q_t), asserting q_t is smooth, or citing C∞ shape dependence would leave an unproved bound M L^m m!. The literature addresses that bound here. For a prescribed deeper corridor, the outstanding statement is a single-valued extension on every required B_t\C_t, with common positive continuation widths and controlled norms; none of the sources examined supplies that global statement for arbitrary prescribed inner tori. This inquiry does not perform R44's fixed-B deep-domain probe or N55's finite-h strain derivative test.

Finally, local collar availability leaves the whole-class/thin-layer problem intact. For a connected analytic housing, g_t=W_t|∂C_t is analytic. If D_t⊂C_t retains an exposed open housing patch accessible from G_Ct, exact matching forces g_t to vanish there and hence on the whole housing. In a uniformly thin normal layer whose first Dirichlet eigenvalue exceeds k², the zero traces on both walls force W_t to vanish in the layer, contradicting its original incident field. The fixed-torus version is already in be009; applying this screen to a new family requires its actual metric/Poincaré bounds. Nonrigid affine outer motion does not itself destroy thinness. Conversely, a class releasing the complete housing is not excluded merely by this patch argument. It still needs affordable physical source tracking, full-wall geometry and first reentry, and a comparison of its whole permitted class with applicable exclusions. An absolute analytic bound on W_t gives no bound proportional to the original residual e₀. The collar is therefore a legitimate local input, not an escape or closure mechanism.

**Exact source/read ledger — outside the ≤1800-word advice limit.**

All filesystem paths below are relative to this project root unless specified. Retrieval is not claimed as whole-proof reading. No worker-private or frozen packet was opened. Existing local papers were reused.

| Key | Source, version and actual read scope |
|---|---|
| Scope | Current user request; PROBLEM.md completely; OPERATOR.md current opening 1–24; expert_guidance/GUIDANCE.md 1–28 and 370–387, including both do-not-cite entries. An earlier combined OPERATOR display was truncated and supplies no additional read claim. |
| Requirements | materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md, lines 50–175; activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md 1–23. These are requirements, not achievements. |
| Prior advice | GM fcf6eccbde5350b4 fetched and read completely: main receipt, 2026-10-23T07:35:18.759342+00:00, unverified. Own COMPLETE_HOUSING_DRIFT_MECHANISM_ADVICE.md read throughout, with 62–98 reread separately. Own FULLWALL_CONTINUATION_ARCHITECTURE_ADVICE.md: keyword locations and substantive 129–180, 300–335; earlier combined display was truncated and is not credited as a fresh complete read. |
| N1 | be009316fe50f7a8: fresh native fact_get including proof confirms current graph membership; substantive existing local reading_sources/be009316fe50f7a8_S.md 1–65, P.md 1–89 and 125–140. These cover the fixed torus, Morrey-based collar, gluing, full G_C identity and thin-layer use. Its cited Morrey book and Ma–Qian–Wu–Zhang paper were not substantively reread here. |
| N2 | 9c6765dbbdd8695f: native statement opening (first 4200 characters), including the beginning of its shape-regularity clause; native proof copied to subagents/sub66/reading_sources/9c6765dbbdd8695f_P.md. Read 169–260, 872–1002 and 1236–1286: full outgoing inverse, physical load, perturbation bounds and normal factor. No new whole-proof audit. |
| N3 | edce6d1507222d53: native statement through source/current entries; native proof copied to subagents/sub66/reading_sources/edce6d1507222d53_P.md. Read 1–130: exact cited exterior well-posedness, smooth boundary bootstrap, uniqueness and DtN convention. The underlying CWGLS/Hunter sources were not reread in this invocation. |
| L1 | Costabel–Dauge–Nicaise, *Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains*, author preliminary version, February 2010; downloaded from the author URL linked above to literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.pdf and extracted once to the adjacent .txt. Read foreword pp.3–4 and opening of p.5; Proposition 2.2.15 proof and Corollary 2.2.16, pp.78–79; basic estimate (2.47), p.94; §2.6.a through Proposition 2.6.4 and its completed induction, pp.98–102; Remark 2.6.8 and Theorem 2.7.1 with proof, pp.104–107. The inhomogeneous §2.6.b was only partially read; homogeneous Dirichlet is the application. Text ranges: 1–100, 3880–3988, 4690–4890, 4960–5305, 5420–5625. |
| L1 locator | Existing Costabel_Dauge_Nicaise_2010_author_draft.txt, February 9, 2010, read 1–191, especially §1/Theorem 1.1, printed p.4. This shorter polygons/polyhedra paper led to the primary smooth-domain proof; its later corner results are unused. Author landing page identifies the smooth-domain text as preliminary, not a published monograph. HAL access was denied; author PDF succeeded. Search disclosed no correction used here; that is not a claim of exhaustive corrigendum coverage. |
| L2 | Dölz–Henríquez, *Parametric Shape Holomorphy of Boundary Integral Operators with Applications*, arXiv:2305.19853v2, 7 July 2024, reused literature/papers/2305.19853v2.pdf/.txt. Read Assumption 2.8, p.6; Corollary 3.3 and its short proof, p.18; direct/indirect formulations, pp.19–21; Assumption 4.4 and Theorem 4.5 opening, p.23; Theorem 4.7/proof and Corollaries 4.8–4.9/proof, pp.25–27. Text ranges: 1–75, 300–334, 1158–1388, 1482–1509, 1609–1735; additional 1085–1160 was consulted but is not relied upon. Earlier kernel proofs were located, not fully reviewed. ArXiv landing page checked v2 is its latest listed version. Publisher metadata confirms SIAM J. Math. Anal. 56(5), 6731–6767, 1 October 2024, DOI 10.1137/23M1576451; journal proof text was not compared. In v2, displayed (4.52) omits the factor i in the first plane-wave derivative term; use the physical formula (4.14), ∂νp−iηp. This does not affect the holomorphy argument. |

Search ledger: shared-memory/fact searches used “moving outer torus analytic continuation collar be009 9c6765 edce” and “edce analytic torus continuation”; only the three specified native facts and the exact main receipt were used. Other AUTHOR hits were not adopted. The arXiv-theorem query asked for uniform factorial estimates for analytic elliptic Dirichlet boundary problems; its four returned hits were irrelevant. Public web searches covered analytic boundary estimates, affine/parametric Helmholtz shape holomorphy, Morrey §6.6, and versions/corrections of L1/L2. The Hiptmair–Schwab–Spence star-shaped penetrable-scattering abstract was unsuitable for direct import and was not used. Morrey's PDF was located but the web reader rejected its size; it was not downloaded or read. L1 supplies the primary proof actually examined. Failed screenshot requests do not count as reads.

PDF SHA-256 bindings:

    Costabel_Dauge_Nicaise_2010_Smooth_Domains.pdf
    768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c
    2305.19853v2.pdf
    115256c0866f807b92effc4eddcaba8e8ade08a6c9c6160488dea8ecbc8b9f6f

Only this report, documentary native-proof copies in this home, and the new primary PDF/text in this project's literature were written. Public source retrieval and document extraction only: no mathematical computation, actors, theorem fact, gate, truth-store mutation, worker action, Goal/model/account action, private/frozen/protected/other-project access, or outward publication. This bounded advice inquiry ends here.
