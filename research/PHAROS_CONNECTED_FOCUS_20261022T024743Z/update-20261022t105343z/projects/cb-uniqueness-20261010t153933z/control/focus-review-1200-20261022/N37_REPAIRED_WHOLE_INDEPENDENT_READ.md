**Whole-object advisory verdict: NO SUBSTANTIVE GAP IDENTIFIED at the complete, unchanged, fixed-body N37 scope.**

Reader: sub63. Review date: 2026-10-22 UTC; native binding and source reading completed by 05:59:03 UTC. Execution backend: PHAROS. This is an independent advisory reading of the entire repaired object, not a native correctness verdict, acceptance of a calculus fragment, or permission to submit. The current object remains **AUTHOR_UNVERIFIED**, with no fact_id. I found the former P5 calculus/source/remainder defect addressed by the new integrated argument and did not identify another unpaid implication in the unchanged statement.

The conclusion concerns the S/P pair bound below. It is not inherited from the earlier N37 no-gap opinion, the author's SELF_AUDIT, or the completed R2A14 review. In particular, fixed-body source support here does not resolve the moving-family uniformity gap recorded for R2A14.

**Complete object and native/version binding.** All packet-relative paths in this report refer to `workers/stage11a/results/launch-20261022/N37_CALCULUS_REPAIR/`.

| Object | Independently checked identity |
|---|---|
| New native author finding | `cb022965b16d67ac`; author `stage11a`; kind `proof_attempt`; timestamp `2026-10-22T05:48:36.840363+00:00`; status `unverified`; fact_id null |
| Unchanged S.md SHA256 | `210ac2666700d1304573f2e87b34b368a1ed3d5a5d4d5ca503257df0a6350fee` |
| Revised integrated P.md SHA256 | `1a2358b76649b3ec03dec79220d1bd8a85db3b6830ae1e405523b1b469f46054` |
| Original native author finding | `4829d1a769309ea4`; still unverified, fact_id null |
| Original N37 P SHA256 | `1c0353991a7841007e5aa56800723893b57d99d95371cf351893c520e9f8b529` |
| Complete PROOF.diff SHA256 | `9883be14ef3921cc5242912687812106ab8f516b7115fc12f94dfbe6ea86424f` |
| Actual former native gate | `20261022T051406Z_210ac2666700`; automatic verification `7267721ff9c54472`; returned 05:22:32 UTC |
| Actual former terminal verdict | **wrong / 1 critical error / 0 listed gaps**, with no accepted fact |
| Former submitted proof, including historical appendix | SHA256 `c2caabe0d124c3c8478434f14cd47b5f22d9cfb519c5d7a8b99e5a3cdbb97e5a` |
| Preserved terminal JSON SHA256 | `b5bef6e9f265b468d29e151e554a0b3e524c5036ccd2d09dca14fcc81b1ea9de` |

Fresh native reads were made through `pharos mcp-call gm_get` with the explicit project name after the embedded MCP reads failed. Their complete receipts are `subagents/sub63/N37_NATIVE_READBACK.json`, `N37_ORIGINAL_NATIVE_READBACK.json`, and `N37_REJECTION_NATIVE_READBACK.json`. This recovered the read without changing a service or project configuration.

I independently compared the new native entry with GM_REQUEST.json: kind, claim, **entire evidence**, and links are exactly equal. Its entire evidence also equals GM_EVIDENCE.md: 71,685 characters / 73,257 UTF-8 bytes. Each of S.md, P.md, RESULT.md, SOURCE_READINGS.md, and SELF_AUDIT.md occurs in full, byte-for-byte, in that evidence. SOURCE_BINDING.json and external_refs.json are included in the same complete evidence, not detached premises.

The original native entry contains the exact frozen original S/P. Fresh native verification `7267721ff9c54472` has the same complete statement, verdict, verification_report, and repair hints as the actual preserved terminal JSON. Its generic GM `status: open` does not override its explicit `verdict: wrong`. A direct byte comparison also confirms that the repair's saved terminal JSON equals the old gate's `native/TERMINAL_VERIFICATION.json`.

Independent text comparisons confirm that revised P §§1–5 and §§8–9 are retained verbatim. The full diff changes the introduction and §§6–7. The unchanged S hash also equals the former submitted statement hash. This is a genuinely new proof object for the same statement; neither the rejection nor the original proof was overwritten.

The only native mathematical predecessors remain `710f3a7e2925744b` and `c9b870abbc056ca4`. I fetched and read both complete statements through fresh `fact_get` calls; receipts are `subagents/sub63/N37_PREDECESSOR_710_NATIVE.json` and `N37_PREDECESSOR_C9_NATIVE.json`. The former supplies an actual finite lawful original-plane body with transverse conormal zeros (parts B/E); the latter supplies only the fixed-sphere/strong-analytic endpoint countertest. Their frozen author-status headers do not replace their fact-graph status. No A36, A37, 9c6765dbbdd8695f, R2A14, or Gevrey candidate has been added as a premise.

**Exact personal reading ranges.** Line numbers refer to the local files actually read, not another reader's coverage.

| File or source | Reading completed |
|---|---|
| `PROBLEM.md` | 1–74, complete |
| `expert_guidance/GUIDANCE.md` | 1–249, complete in bounded reads; current direction 1–24 and Do not cite/superseded 140–145 explicitly checked |
| Assigned `HELPER_N37_COMPLETE_REPAIR_READ.md` | Complete; author repair assignment A39 also read completely for scope |
| `worker_report/stage11a/20261022T054848Z.md` | 1–114, complete |
| `S.md` | 1–141, complete |
| `P.md` | 1–972, complete; particularly 6a:351–411, 6b:413–535, 6c:537–634, 6d:635–700, 6e:701–757, 7:759–856 |
| `RESULT.md`, `SOURCE_READINGS.md`, `SELF_AUDIT.md` | 1–38, 1–121, 1–58 respectively, complete |
| `PROOF.diff` | 1–690, complete in three consecutive reads |
| `SOURCE_BINDING.json`, `external_refs.json`, `INTEGRITY_CHECKS.json`, `GM_READBACK_BINDING.json`, `ROUND_COMPLETION.json` | Complete; author integrity claims separately checked as described above |
| `sources/REJECTED_TERMINAL_VERIFICATION.json` | 1–14, complete report and repair hints; actual old TERMINAL_BINDING/PREFLIGHT_BINDING and fresh native verification also read |
| Original `sources/N37_PROOF.md` | Original header 1–35 and replaced/tail text 320–580 directly read; unchanged §§1–5 (12–322) and §§8–9 (466–580) additionally bound by exact equality to the completely read revised proof. No claim of a second separate cover-to-cover original read |
| Frozen C127 candidate002 S/P/dependencies | `C127_STATEMENT.md` 1–45, `C127_PROOF.md` 1–167, `C127_DEPENDENCIES.md` 1–31, all complete |
| Grubb chapter 7 text | 1–250; 361–470; 790–1035; 1136–1340. Includes Definitions 7.1–7.2, reconstruction statement, full Theorem 7.5 proof, full Theorem 7.13 proof, Theorem 7.18 and Corollary 7.19 with proofs. Printed p.178 independently rendered and visually inspected |
| Taylor DtN text | 147–190, 250–396, 465–585; includes original normal/region definitions and all §2.2 (2.2.1)–(2.2.14) |
| Taylor short-course text | 274–330 and 1255–1365; carrying passages are Chapter I §1 (1.21)–(1.24) and §8 (8.1)–(8.2) |

The three carrying author PDFs were also opened at their public primary URLs. Local PDF and extracted-text SHA256 values were independently compared with SOURCE_READINGS.md and agree. I did not reread Evans–Zworski, which the repaired proof explicitly does not use, or C127's original review bodies. I do not claim a fresh review of the historical result, the entire literature, or any sibling task. The previous N37 advisory opinion was not used as evidence for this verdict.

**Primary applicability and the repaired analytical chain.**

1. **The precise calculus citations apply to the stated localization.** Grubb 7.13(1),(3) supplies the scalar classical (1,0) reduction/composition; 7.18(1)/7.19(1) supplies a properly supported elliptic parametrix; 7.5 supplies the compactly localized Sobolev map. Compact charts and fixed cutoffs satisfy those hypotheses. The printed p.178 distinguishes overlined D = +i∂ from the unbarred D in composition; the proof's coefficient `(1/i)^|α|` is consistent. The finite atlas and asymptotic parametrix construction do not presume an invertible physical single layer. [Grubb, chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf), PDF SHA256 `f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8`.

2. **Taylor's interior Laplace theorem is not misidentified as the outgoing Helmholtz theorem.** Taylor §2.2 uses the kernel for Δ, a bounded interior region, and its outward normal; its single-layer principal sign is negative and its DtN sign positive. Revised P explicitly distinguishes these conventions. Its own §6b gives the Helmholtz kernel expansion, positive single-layer symbol `1/(2|ξ|_g)`, exterior `+1/2` double-layer trace, and `S_+Λ_+=-I/2+C_+`, hence the required material-normal principal symbol `-|ξ|_g`. The dyadic remainder estimate retains lower-order terms. This is a checked specialization, not an import of Taylor's positivity or interior inverse. [Taylor, DtN §2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf), PDF SHA256 `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144`.

3. **Global physical corrections and the adjoints are retained.** P 480–535 uses bilinear Green reciprocity for two outgoing solutions, so `Λ_+^t=Λ_+` relative to physical area. The Hermitian adjoint is incoming `Λ_-`, a different operation. Moving Λ onto the second variable of a smooth kernel justifies the smoothing remainder in the parametrix identity using the fixed C∞ continuity. The smooth sine-kernel differences and the same argument give `Λ_+-Λ_-` smoothing. Thus `Λ=L+iK` retains the full radiative K and never assumes interior nonresonance. The smooth-chart and separated-kernel uses match Taylor's compact-manifold calculus. [Taylor, short course, Chapter I §§1,8](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf), PDF SHA256 `2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475`.

4. **The new exact symbol really uses the original phase construction.** P §3 already selects every phase as a constant covector applied to the same actual `(u,v)=(Re q,Im q)` chart. It does not select unrelated coordinates for different carriers. The finite positive rescalings preserve this fact and exclude every mixed zero covector. In §6c the coordinate kernel includes its input area density. The identity `u(x)v(y)-v(x)u(y)=-j(x)·(x-y)` therefore gives the exact symbol `-i j·∂ξ ell`, with the order-zero principal symbol and all lower terms retained. The skew-transpose pairing is performed with dS before the coordinate calculation; no false Lebesgue-measure symmetry or conjugated quadratic form enters. The leading symbol of `[b,C]` has the displayed negative sign and is even in ξ.

5. **The finite derivative budget and frequency tail are paid.** In two coordinate dimensions, the fixed-support `(1-Δ)^4` estimate controls `I_j` through j=5 by C8. The symbol remainder uses `I_3(b)` for the far-frequency part and an order-minus-two bound for the near part. Exact Fourier translation then uses `I_2(a)` for the complementary frequency tail, including the region where `Nκ+η` is small. The comparison on the other region stays away from zero. The separated-output kernel is integrated twice with all cutoffs and physical density included. These checks support the claimed complete L² error `C_* ||b||_C8 ||a||_C8 N^-2`; they do not silently require higher derivatives of the varying b or a. Fixed symbol, metric, cutoff, and separated-kernel seminorms are allowed because the body is fixed.

6. **No mixed phase or radiative contribution is dropped.** §6e treats every `±κ_i±κ_j` and every same-carrier `2κ_j`. One integration by parts in the leading paired term supplies the extra N^-1; pairing the L² remainder gives the same order. The complete smoothing `R_op` is controlled with two input derivatives for this quantitative estimate. The transposition factor 1/2 and cosine factor 1/2 yield the stated 1/4 in (6.6), with the correct sign after surface integration by parts. The total-profile compensator in unchanged §5 includes all cross terms before any limit.

7. **The whole X norm, not just a pointwise test, is controlled.** P §7 writes the near-field and FF4 kernels explicitly. Moving Λ in these representations uses its outgoing bilinear transpose, so the operator appearing in the kernels is Λ_+, not the incoming Hermitian adjoint. The fixed clearance gives the holomorphic source family; the complex quadric observation set is compact. Source C11 bounds, the fixed `H11→H10` DtN map, and the two-dimensional embedding `H10→C8` give one bounded C8 family. Supported division by conjugate(q) is legitimate on the fixed larger annulus. Thus (6.6) controls both defining suprema of X simultaneously. Repeated integration by parts uses a separate finite source budget for each fixed decay order L, as required for superalgebraic smallness; it claims no uniformity in L.

**Check of every unchanged conclusion.** These are checks of the complete proof's implications, not separately certified lemmas.

| Statement obligation | Whole-proof check |
|---|---|
| Actual source and geometry | `710f3a7e2925744b` supplies a fixed finite body before N varies. Its q is the original-plane conormal, not a free density. The inverse-function coordinate uses its actual transverse zero. |
| Annular circulation and supported lift | P §§1–2 use the actual density μ and exact identity `J^flat=R²dθ`. The periodic primitive exists precisely because the physical-area mean of r vanishes. The radial integral cancels beyond A1, and smooth supported r has vanishing edge jets. The linear lift has the stated C^m bounds without derivative gain. |
| Every fixed supported r, both tensor signs | The positive baseline has a uniform margin on A1. The finite tensor bases and smooth squared partition give positive coefficients on a small C0 ball; fixed finite λ(r) extends this to every smooth r in the stated class. The original phase list works for all such r. Higher amplitude norms may depend on derivatives of that fixed r. |
| Complete physical forward map | P §4 retains metric and mass, the complete outer-sphere outgoing map, and the unchanged original p load. The fixed Fredholm inverse and its local analytic graph ball supply the full X Taylor remainder. This is a forward inverse only. |
| Two actual signs from one U_D | The two amplitude lists produce separate real total profiles and separate real compensators. Each actual physical increment is normalized relative to the same U_D. No subtraction of two physical responses defines the negative direction. |
| Exact scales and normalized error | Positive profile L² limits and outgoing injectivity give positive m_N for large N. With the same maximum for the two signs, `t_N=sqrt(Nm_N)` and `ε_N=m_N=t_N²/N`. The repaired (7.1), first-variation bound, and full cubic estimate retain exactly `C_r/N+t_N+C_r t_N N^6`. |
| All smooth geometry seminorms | The unchanged order-one map gives `∥g_N∥_C^m=O_r(N^(m+3))`; fixed finite phases give `∥h_N∥_C^m=O_r(N^m)`. Superalgebraic t_N therefore gives the original bounds and convergence for every fixed m. No phase count or exponent is changed. |
| Complete lawful materials and fixed B | The small smooth graph extends to a compactly supported ambient diffeomorphism, identity near B and off the chosen wall patch. Material, complete wall, complete own exterior, and the shell retain connectedness and topology; fixed positive separation remains. |
| Actual conormal zero persists | The wall is unchanged near x*. The fixed-domain solution converges in H¹, and boundary estimates on this common smooth patch give C¹ conormal convergence. The transverse-zero/degree argument concerns the actual perturbed conormal and allows the zero to move. |
| Nonzero full output for r≠0 | The datum r/conjugate(q) is nonzero. Outgoing uniqueness and continuation give nonzero field and far field. Zero entire observer value would first annihilate the field outside B, then throughout connected G_D, a contradiction. X supplies the complete observer Cauchy convergence. |
| Actual normalized physical-cost lower bound | The positive asymptotic L² norm of h_N and `∥g_N∥_L²=O_r(N³)` give a lower bound on the actual graph by a positive multiple of t_N, because t_NN³→0. Dividing by ε_N gives the stated divergent `c_r N/t_N`. This does not infer a lower bound from an upper estimate. |

**History and consumer boundary.** C127's original fixed-profile reviewed result retains its historical credit. Its frozen S/P/dependencies have SHA256 `a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7`, `d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074`, and `c50c559ccbc872ec23e02c9d9bb80cdfffdd851989e4938af553a7cdc8a6cc7e`, respectively. These equal the preserved historical bindings. Revised P 20–28 identifies the old analytical appeals supplied for this new use. It does not rewrite the old manuscript or transfer its review to new finite-phase conclusions.

No concrete internal gap was identified in this whole repaired S/P pair. The exclusions in S 134–141 remain real exclusions: no actual mismatch membership, bounded shape inverse, moving-body or moving-observer uniformity, Gevrey budget, cumulative iteration, second complete zero wall, or strict original equal-FF4 pair follows. The endpoint countertest in P §9 is consistent with the fresh accepted c9 statement. None of these excluded consumers is being called a defect in the fixed-body theorem. R2A14's completed gap report remains unchanged; r2a15 was not audited.

This helper made no author-text repair, new proof, mathematical computation, native gate/fact submission, successor/actor launch, external message/upload, or change to worker-private memory, strategy, models, account, Goal, or 2D. Primary-source retrieval, document rendering, hashes, and text/JSON equality checks were reading and provenance operations. Main alone decides any later native gate; the 06:15:31 UTC macro anchor is unchanged.
