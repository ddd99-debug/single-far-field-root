# C139 exact dependency boundary

Status: author-audited candidate for B_all; fresh independent review not yet dispatched by this lane. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY, with all accessed historical files supplied inside this workspace.

## Carrying local sources and complete imported claims

**D1 — exact sphere response.** For every k>0, d∈S², a>0 and c∈R³, the complete coefficient-one sound-soft sphere response is

    Ũ_B(x)=exp(ik d·c) Σ_{l≥0}(2l+1)i^l
      [j_l(k|x-c|)−j_l(ka)h_l(k|x-c|)/h_l(ka)]P_l(μ),
    μ=(x-c)·d/|x-c|, x≠c.

Every angular degree is retained. The series converges with every finite derivative on punctured real compact sets, solves Helmholtz there, is axisymmetric about c+R d, and restricts to the actual outgoing-plus-incident total field outside the ball. Its scattered part is O(1/r) at real infinity. Its dimensionless function W_A and its coefficient conjugate W_A^sharp are holomorphic on C*×C. Full proofs: C059_P.md/P_BODY.md §§1–2,6 and C138_PROOF_PACKET_002.md §§1–2. C139 PROOF §2.1 displays the all-mode estimates and physical identification. Source theorem identifiers: C059 S(A), the continuation part of S(D); C138 §§1–2. paper_id/arXiv_id: not applicable to these local proof artifacts.

**D2 — positive-radius common-germ law.** Fix any A>0 and the exact W_A of D1. For every nonconstant holomorphic germ γ:(Δ,0)→C*×C such that W_A∘γ=W_A^sharp∘γ=0 and t(γ(0))=b∈(0,∞), one has b=A. This has no obstacle-position, center-location or b<A assumption. It imposes no proper projection, finite global sheet number, radius graph, analyticity of an unknown wall, or removability of the original field at t=0. Full proof: C138_PROOF_PACKET_002.md §§3–9, reconstructed in C139 PROOF §2. Source theorem identifier: the conclusion of C138 §§8–9, using its §7 common-curve rigidity lemma. paper_id/arXiv_id: not applicable to this local proof artifact.

**D2's precise analytic sublemma.** A nonempty closed connected pure one-dimensional analytic subset C of C_μ×C*_t on which |t| is bounded over every bounded μ-disk and |Im((μ−1)t)|≤L(1+|μ|) for one finite L>0 has constant t. C138 §§4–7 construct the needed curve and prove compact comparison, tanh control, fiber-envelope harmonic comparison, subharmonic Liouville and the connected maximum argument. C139 PROOF §§2.2–2.5 reconstruct these steps. The compact closure is taken in C² only for the comparison function; its added t=0 set need not be analytic. This is not a theorem asserting compactness of the global curve or properness of its projection.

No other historical research result carries B_all. In particular the final C138 T_sph, C138 packet001's algebraic restriction, C137, C059's support-indicator refutation, source-compression construction and rational certificate are not used to infer arbitrary-competitor uniqueness. Complete C059 source and output remain included for faithful source delivery, without rerunning or claiming their numerical work as C139 progress.

## Exact source location convention

Repository declaration supplied with the input: ddd99-debug/single-far-field-root.

C138 fixed ref: da9c4f9a6f8d3da072ef7416aa756a0926451809.

C138 source prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

Within that prefix the carrying files are PROOF_PACKET_002.md (34538 bytes, SHA-256 07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c) and DEPENDENCIES_PACKET_002.md (9556 bytes, SHA-256 986d19086794e31ae0119ebc195598a86661a140a4cf287e855a07169f07dfdf). The statement, acceptance and actual response are supplied as distinct contextual records, with their exact hashes in SOURCE_CHECK_001.json.

C059 fixed ref: e033c81f139f572fd8e09969dd8c5fcd89bba31f.

C059 source prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/

The complete S.md is 3675 bytes, SHA-256 2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a; P.md is 27005 bytes, SHA-256 21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93; P_BODY.md is 20994 bytes, SHA-256 b30accf8c6d5b25cfd5410b40ad9b8b468cf295c9ac23fc62f38db0cca2b2454. The C059 metadata records are supplied separately.

SOURCE_CHECK_001.json expands every source to its full declared commit/path, original data/c139.refs local path, exact review_sources local copy, measured byte count, SHA-256 and Git-blob SHA-1. All supplied sources are copied byte-for-byte, not reconstructed from a transcript. Matching the supplied binding proves local byte identity with that declaration. This lane does not claim a fresh remote GitHub authentication. The full texts are additionally concatenated in INLINE_REVIEW_PACKET_001.md for the coordinator's inline delivery; the constituent files, rather than separator/newline framing, define their original bytes.

## Foundational results with exact assumptions

1. **One-variable holomorphic theory.** Locally uniform holomorphic series admit termwise derivatives on compact subdomains. The identity theorem applies on connected open domains; bounded isolated singularities are removable. Nonconstant holomorphic maps into C are open and satisfy the maximum modulus principle. A harmonic function on a simply connected disk has a harmonic conjugate. These are applied on t≠0 domains, local branch disks or ordinary μ-disks. Removability is used for bounded local root parametrizations and the quotient at μ=1, never to remove the physical center singularity.
2. **Local analytic sets.** In a complex surface the proper common zero set here has only curves and isolated points. The finite-branch construction using a root-counting contour, monodromy and bounded removal is spelled out in C138 §4 and C139 §2.2. It gives the closed pure one-dimensional part and its closed connected analytic component. There is no assumption that its projection is proper or has globally finite fibers.
3. **Subharmonic theory in one complex base variable.** An upper-semicontinuous locally upper-bounded function into [−∞,∞), not identically −∞, with disk harmonic comparison is subharmonic. Its distributional Laplacian is a nonnegative measure and Jensen/Riesz relates circle means to that measure. The bounded-above entire-plane Liouville conclusion and each comparison hypothesis are explained in PROOF §2.5. The strict maximum argument uses the Laplacian of the squared norm of a nonconstant holomorphic branch. No corresponding higher-dimensional Liouville assertion is imported.
4. **Helmholtz continuation and boundary regularity.** Smooth-boundary sound-soft exterior solutions have smooth local exterior traces. A distributional solution of the constant-coefficient elliptic equation (Δ+k²)w=0 is smooth; w(x)exp(ks) is harmonic in one additional real variable and therefore analytic. An analytic solution vanishing on a nonempty open subset of a connected domain vanishes throughout it. The local zero extension requires both zero Cauchy traces and the one-sided smooth wall, all checked in PROOF §4.
5. **Outgoing uniqueness.** Outside an enclosing ball an outgoing Helmholtz solution has a spherical-harmonic expansion with radial h_l^{(1)}. Its complete complex far-field coefficients determine the expansion; zero far field gives the zero solution there. Smooth scattering solutions have s=O(1/r). These facts are used in PROOF §§3–4 only in actual fluid domains. Existence/uniqueness for the ordinary sound-soft scattering problem is part of the stipulated physical setting, and C059 checks the sphere identification explicitly.
6. **Smooth and analytic geometry.** Connected open subsets of R³ are polygonally connected and remain connected after one point is removed, as proved in PROOF §3. A nonzero tangent rotational vector makes an off-axis meridian plane transverse to a smooth wall. A real analytic scalar with nonzero gradient has an analytic regular zero curve; a regular smooth subarc contained in it is locally an open subarc. The map (ρ,z)↦(t,μ) has Jacobian ρ/t². Compactness plus the inverse function theorem makes a full smooth boundary contained in a sphere equal the sphere. Each use is justified in PROOF §§5–6.

These are foundational calculus/analysis statements, not imported research-paper assertions. No paper theorem retrieved in this lane is a hidden dependency. The theorem-search permission refusal is preserved rather than bypassed. Literature comparison and novelty are assigned to the coordinator and are logically separate from this proof.

## New closure obligations and exact use

| Obligation | Hypotheses actually used | Proof location |
| --- | --- | --- |
| C1: punctured own-exterior equality | Connected open G_D, dimension three, same incident field and complete complex far field, D1 | §3 |
| C2: exterior traces away from c | One-sided embedded C∞ full wall, (17), D1 away from c | §3, (18) |
| C3: actual q_D regular points dense | Both physical Cauchy traces on a patch, local zero extension, connected G_D, incident-plus-outgoing asymptotic | §4 |
| C4: local common germ at every off-axis regular point | Axisymmetry of D1, (18), meridian transversality, analytic implicit function and complexification | §5 |
| C5: every such point has radius a | C4 and D2 for arbitrary b>0 | §5, (21) |
| C6: entire wall and material | C3, distance continuity, compact embedded full boundary, nonempty bounded open material | §6 |

## Historical verdict boundary and first open arrow

C138_ACCEPTANCE.json reports an actual correct verdict for the old T_sph with c∈D and strict compact containment in B_a(c). Its actual response expressly says that named historical C059 files were unavailable in that verifier workspace; it checked displayed mathematics, not those unavailable files' hashes. This qualification is preserved and not transferred to the new review workspace. Here all supplied carrying files are actually present and their local bytes measured.

No C139 review response is fabricated or presumed. The sole open validation arrow is the coordinator-dispatched independent native review of this exact frozen B_all proof and all its carrying texts. The author found no unsupported mathematical arrow, which remains subject to that review. Canonical control state, old acceptances, and remote repository state are untouched.
