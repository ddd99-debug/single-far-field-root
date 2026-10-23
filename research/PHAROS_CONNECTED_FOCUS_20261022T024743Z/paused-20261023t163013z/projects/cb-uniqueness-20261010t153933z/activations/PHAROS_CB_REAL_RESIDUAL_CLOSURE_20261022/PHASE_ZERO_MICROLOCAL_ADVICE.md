ADVICE_ONLY — sub68 — 2026-10-23 UTC — execution_backend: PHAROS.

The proposed zero-symbol test does **not yet give an actual defect or dual-price mismatch**. The physical source vanishes at the same conormal zero, and concentration retains a nonlocal outer response that the principal-symbol argument misses. A finite derivative loss remains plausible in the simple-zero model. Neither observation establishes a right inverse. All new deductions below are advice, not accepted facts.

Fix the current actual strictly nested pair, with Γ=∂D, Σ=∂B, material normals, q=q_B, T=U_D|Σ, Λ=Λ_B⁺ and R=Obs(U_B−U_D)=−Obs E_BT. Keep the frozen master X and full complex FF4. Assume the tested point y₀ really satisfies q(y₀)=0 and rank DΣq(y₀)=2. This is a local hypothesis, not an existence certificate: native ac6's marked transverse charts concern q_D. Its initial axisymmetric outer torus cannot have a rank-two conormal zero; the cited statement does not certify one on its moved outer wall.

For real ψ, retain the complete physical-area densities
\[
g_D^\psi(x)=-\Im\!\left[q_D(x)\int_\Sigma
 P_D(y,x)\psi(y)\bar q(y)\,dS_y\right],
\qquad
g_B^\psi=\psi\Im(\bar q\Lambda T)
              +\Im\{q\Lambda(\psi\bar T)\}.
\tag{1}
\]
These are the transpose of the **density** variation of Φ=Im(\bar qT); the scalar convention additionally has −HψΦ, H=divΣN. Native 9c supplies the outgoing Poisson kernel, transpose symmetry, symbol −|ξ|, and smooth radiative imaginary kernel. Thus Λ=L+iJ with real kernels, L of order one and J the complete FF4 radiation Gram operator. No replacement by a self-adjoint outgoing DtN, deleted resonance, or truncated far field is made. The separated inner kernel is smoothing at this fixed positive separation; its constants need not be uniform along a family.

The optical subtraction must also move. Native edce's optical identities give
\[
\Pi=\int_\Sigma\Phi\,dS=\gamma\|F_R\|_2^2,
\quad \gamma=k/(16\pi^2),\quad
\rho=|q|^2,\quad m=\int_\Sigma\rho\,dS,\quad c=\Pi/m.
\]
For the centered diagnostic z=Φ−cρ, let aψ=m⁻¹∫ψρ and χ=ψ−aψ. With ψ held fixed in material coordinates and normal velocities, differentiating Π, m, q and physical area gives the exact candidate transpose
\[
\widetilde g_D^\psi=g_D^\chi,\qquad
\widetilde g_B^\psi=g_B^\chi-c\,b^\chi,
\qquad
b^\chi=-2\Re\{q\Lambda(\chi\bar q)\}-H\chi\rho.
\tag{2}
\]
Indeed the density derivative of ρ is −2Re(\bar qΛ(qf_B))−Hf_Bρ. Formula (2) retains the rank-one mean terms through χ. The centered outer principal coefficient is **Φ−2cρ**, not z=Φ−cρ. Both still vanish at q=0. This diagnostic centering is distinct from closureadjoint R2's ℓ_D-based residual projection.

Use exact coordinates q=x+iy near y₀, writing T=u+iv. Then
\[
\Phi=xv-yu,\qquad z=xv-yu-c(x^2+y^2).
\tag{3}
\]
The source is therefore in the real ideal (x,y); treating it as a nonzero constant at the degenerate point creates a false witness. If T₀=T(y₀)≠0, dΦ(0)=(v₀,−u₀)≠0, and z has the same linear part. If T₀=0, both Φ and z vanish to at least second order. This says nothing about smooth real divisibility of T by q: Φ=0 at the point does not imply T=0 there.

A point-concentration test makes the missing response explicit. Interpret δ₀ using physical area. Distributionally, (1) gives
\[
g_D^{\delta_0}=0,\qquad
g_B^{\delta_0}=\Im\{q\,\bar T_0\Lambda\delta_0\},
\qquad \langle z,\delta_0\rangle=0.
\tag{4}
\]
The optical corrections in (2) also vanish for this test. If T₀≠0, the outer density in (4) is **nonzero**. In an orthonormal tangent chart, native 9c's complete kernel has real part (2π)⁻¹|y|⁻³+O(|y|⁻²) and smooth imaginary part. Multiplication by Im(q\bar T₀), whose nonzero linear part follows from transversality, leaves a nonzero singular angular term. A zero coefficient at the output point does not eliminate this distribution. If T₀=0, δ₀ annihilates both response densities, but also annihilates the actual target. For s≥4, smooth mollifications converge in H^{1−s}, and the order-one transpose converges in H^{−s}; the nonlocal tail cannot be discarded. Derivatives of δ₀ are not automatically annihilators, since they differentiate q and the complete kernels.

Genuinely oscillatory tests have a second limitation. Set Z=H^{s−1}(Σ;R), with ordinary controls in H^s(Γ;R)⊕H^s(Σ;R). For this diagnostic, a cost-C correction with relative error η requires
\[
|\langle z,\psi\rangle|-\eta\|z\|_Z\|\psi\|_{Z'}
\le C\|\widetilde g^\psi\|_{H^{-s}\oplus H^{-s}}.
\tag{5}
\]
For a **fixed nonzero actual z** and fixed η>0, any normalized high-frequency sequence ψ_j weakly tending to zero in Z′ has ⟨z,ψ_j⟩→0. Eventually (5)'s proposed lower-bound numerator is negative, regardless of the denominator. Fixed-cutoff oscillatory packets also pair rapidly decreasingly with every smooth actual source and separated kernel. Shrinking packets must retain their moments and uncertainty-scale terms; point concentration is governed by (4). This does not exclude a finite-frequency witness, exact-error obstruction, or a family with η→0 or changing normalized sources. None has been constructed here. Nor is \|z\|_Z=O(e²), e=\|R\|_X, supplied by the quadratic optical mean.

There is a concrete finite-loss possibility when T₀≠0. Freeze the metric at y₀ and put ℓ=v₀x−u₀y. Under simultaneous localization and frequency scaling, the leading diagnostic operator is |D|_{g₀}(ℓf_B), and its transpose is ℓ|D|_{g₀}ψ. The derivative of ℓ inside the former is essential. For compactly supported smooth f and integer s≥0, integration by parts in the direction normal to ℓ=0 gives
\[
\|f\|_{H^s}\le C_s\|\ell f\|_{H^{s+1}}.
\tag{6}
\]
At order zero, ⟨∂ₙ(ℓf),f⟩=(|∇ℓ|/2)\|f\|²; differentiated versions give (6). Replacing |D|_{g₀} by its positive elliptic low-frequency regularization Q, the model consequently satisfies \|f\|_{H^s}≤C\|Q(ℓf)\|_{H^s}: one extra target derivative compared with elliptic H^{s−1} control.

This is an a priori model estimate on existing inputs. Smooth solvability of Q(ℓf)=w additionally requires (Q⁻¹w)|_{ℓ=0}=0; w|_{ℓ=0}=0 does not imply it. Actual lower terms, cutoffs and global coupling have not been absorbed or shown compatible. Constants include inverse transversality and |T₀|⁻¹. At T₀=0 this model degenerates further, and the term Im(\bar qΛT), involving the full nonlocal ΛT, remains. Transversality of q alone gives neither a uniform loss order nor surjectivity for the full diagnostic.

Finally, (5) is **not a master-X price inequality**. A boundary test requires a bounded lift through the actual observation map. For example, representing its uncentered pairing would require a continuous real λ whose actual outer pullback is a_B=iqψ, with its inner pullback fixed by the complete transfer kernel. Arbitrary ψ does not provide such λ or its X′ norm. Even if that lift exists, the ordinary outer residual adjoint is Re(q\bar a_B)=0, whereas g_B^ψ generally is nonzero: g_B differentiates a moving diagnostic, including its changing q and geometry. It cannot replace L₀*λ in the residual-price denominator.

For any chosen residual optical projection, retain its exact subtraction in λ(R_proj), the whole ordinary/augmented adjoint, and the term η\|R_proj\|_X\|λ\|_{X′}. Neither inward trace bounds nor \|R\|_X descent follow from H^{s−1} phase control. The local result is therefore a cancellation of the proposed leading witness and a precise remaining range condition. Actual higher-order compatibility, finite-loss bounds for the complete operator, geometric cost and residual contraction remain unproved; closurephase's global interface is not duplicated or assumed.

---

Exact source/read ledger, additional to the synthesis word limit. All reading credit below is this return's own. Set P=`/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`, A=`P/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022`, M=`P/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858`, J=`P/workers/closureadjoint/actual_adjoint_round2`. These prefixes denote absolute paths. Earlier ledgers do not transfer primary-source reading credit.

| Source | Personally read scope and evidentiary status |
|---|---|
| `P/PROBLEM.md` | Complete 1–74. The original physical task is unchanged. |
| `P/OPERATOR.md`; `P/expert_guidance/GUIDANCE.md` | Guaranteed untruncated reads 1–45 and 1–65 respectively, including current pinned instructions. An initial combined attempt to display the complete files was truncated; no complete historical reading claimed. |
| `A/PARALLEL24_COMMON.md` | Complete. Latest bounded advice-only scope, accepted IDs, author exclusions and preserved packets. |
| `A/INTERFACE.md` | Complete 1–44 in a restored bounded read. Historical “H open” text is not a reversal of native ac6 acceptance. |
| `M/PHAROS_LONG_TERM_TASK.md` | Complete 1–251, restored by untruncated 1–85 and 86–251 reads after oversized combined output. |
| `M/SOURCE_INDEX.md`; `M/READING_LEDGER.json` | Index guaranteed 1–55 and 139–149, covering relevant native entrances and provenance; other initial inventory output was truncated and is not relied on. Reading ledger complete 1–67. Listed links/papers/reviews were not automatically opened or inherited. |
| `A/UNDIVIDED_PHASE_TRANSPORT_ADVICE.md` | Complete 1–151, synthesis and entire ledger. Prior advice, not an accepted predecessor. New arguments above were checked from native ingredients. |
| `A/TASK_closurephase_undivided_phase.md` | Complete 1–13. Read to avoid duplicating its global transport/correction assignment; no in-flight closurephase result was read or treated as proved. |
| `P/subagents/sub68/PHASE_DOMAIN_REPAIR_ADVICE.md` | Initial combined display truncated. Orientation only; neither complete fresh review nor external-paper reading credit claimed. Its literature was not imported as a theorem. |
| Native GM `a6ad4c082006e4b8` | Successful complete fresh `gm_get` without project override: main's receipt, timestamp 2026-10-23T10:56:04.130222+00:00, claim, evidence and status read. It records receipt of advice, not mathematical acceptance. |
| Native `9c6765dbbdd8695f` | Successful fresh complete statement/predecessor read. Canonical `P/fact_graph/facts/9c6765dbbdd8695f.md` proof read at 393–675 and 734–865: physical transport, exact Green/Poisson/FF4, transpose symmetry, radiative imaginary kernel, actual DtN principal symbol, full off-diagonal singularity and initial distributional annihilator formulas. Other proof portions not reread. |
| Native `edce6d1507222d53` | Successful fresh complete statement/predecessor read. Only its one-obstacle Green and optical identities are used. Proof not reread; canonical file hashed, not thereby credited as a new proof read. |
| Native `ac6edaca56e3ddfa`; `b0d83d237e1e7fff` | Successful fresh complete statements and predecessors read. The former fixes first-H/current chart scope; the latter supplies no moving-pair trace estimate. Neither proof was retrieved in this return. Frozen author headers inside native statements are not their present graph status. |
| `J/S.md` | Complete 1–266, including current actual duals, first-path scope, optical convention, retuned restriction and near-annihilator costs. AUTHOR/UNVERIFIED. |
| `J/P.md` | 1–78 and 335–415 read continuously; exact master-X kernel pullbacks/source identity and optical/retuning/bump-cost section. Remaining proof not read except keyword-location hits. No whole correctness review or native promotion claimed. |
| Searches/tools | Filename searches stayed within this native home and the named activation. One overbroad filename filter matched the activation's own name and produced truncated filenames only; none became source-reading credit. Targeted text searches used the named public R2 files. Native fact search returned IDs `4cd51a75ed22d09d`, `ccec61f8b1a236b2`, `c199c6b3b0cd3c89`, `13151e527ea18cb0`, `d7d67e80115d22f9`; the full result display was truncated, IDs/titles were recovered, and no new premise was taken from them. `pharos --help` and `pharos mcp-call --help` were read; no CLI control action occurred. |
| Failed retrievals | Two `gm_get` calls with project overrides and one overridden `fact_get` returned tool errors. Retrying the pinned tools without overrides succeeded. No success was claimed for those failed calls, and no actor/service change was made. |
| External sources and skills | No external page, paper, skill, worker-private memory, private actor history, other project or deployment code was read. No external applicability claim is being made. Local analytic deductions remain advice. |

Observed SHA-256 bindings, not claims of full-file reading:

```text
PROBLEM             5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb
OPERATOR            ddbd1045e4a4e3f0838ade252dbbe3b37b9853fb52ba29c5b1b4ed7bfd522eb8
GUIDANCE            0ba4ac2130f3b1fda3ace83922ecb89c72c80d8e3477c5e9737ab29a9c08d88f
PARALLEL24_COMMON   1f8f372a744dede9a94039c04967f28f24f8956c5cb0710a13ddae0fe3bf73b9
INTERFACE           10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971
Pinned task         d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5
SOURCE_INDEX        0f13d2832bb182ed798c94ee75e1380f5d034945b4b7ed4e32c950bb72955a4c
READING_LEDGER      9d4d77e655c32e6b3190f46ddbf59087e4d0683ba8eb17bf92d0f7ae2a763947
Previous undivided  4c0feddd1cc78c4c95f80f6b18565bfaff70dc56d458c6423405449b537983ee
closurephase TASK   53ed4e5d1692507491bb22174beefdb35e86fd4a9091289af1f617e3656a05bc
9c canonical graph  80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736
edce graph          ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c
Adjoint R2 S        d4f01b953c29e7254d200838cb3f60915cc3d796de8479e8d983808298cc1dde
Adjoint R2 P        64b8c855dae1434b761ce6bc1b011d33c68efecc0de7d92e27c070c3497a4a9b
```

Only this requested new report was written. No mathematical computation, gate, fact submission, truth-store mutation, actor/successor, Goal/model/account change, frozen-packet edit or outward publication occurred. One bounded ADVICE_ONLY return.
