ADVICE_ONLY — sub68 — 2026-10-23 UTC — execution_backend: PHAROS.

The undivided diagnostic has an explicit first-transport formula, but no established affordable correction. Its **outer** response vanishes with the wall trace; its **inner** response has no established residual factor. The optical mean is quadratic, whereas the spatial phase need not be. These distinctions prevent an order-R inverse conclusion. All new deductions below are exploratory, not facts. Native first H `ac6edaca56e3ddfa` and deep W `b0d83d237e1e7fff` remain accepted; the exact endpoint remains open. Fixed k,d, coefficient-one plane, complete FF4 and master X/Yplus are unchanged.

For a current strictly nested pair put Γ=∂D, Σ=∂B, q=q_B, T=U_D|Σ, Λ=Λ_B^+, H=divΣN, and
\[
 R=\operatorname{Obs}(U_B-U_D)=-\operatorname{Obs}E_BT,
 \quad e=\|R\|_X,\quad \Phi=\Im(\bar qT).
\]
Here “small R” means small residual, not a geometric radius. Let the actual outer velocity be f_BN+τ, with real normal velocities f_D,f_B. Dots and density derivatives mean material pullbacks. Using accepted 9c's physical scalar transport,
\[
 C=E_D(q_Df_D)|_\Sigma,\qquad Q=\partial_NU_D=q+\Lambda T,
\]
\[
 \dot T=-C+f_B(q+\Lambda T)+\tau\cdot\nabla_\Sigma T,
 \qquad
 \dot q=-\Lambda(qf_B)-Hf_Bq+\tau\cdot\nabla_\Sigma q.
\tag{1}
\]
The changing normal contributes \(-\nabla_\Sigma f_B\cdot\nabla_\Sigma U_B=0\) because the actual outer trace is zero; its second normal derivative is −Hq. The analogous inner normal/area laws still govern subsequent states. No inner source is replaced by an independent density.

Consequently the **full first derivative** is
\[
 (\partial_t-\tau\cdot\nabla_\Sigma)\Phi
 =-\Im(\bar qC)+f_B\Im(\bar q\Lambda T)
   -\Im[T\overline{\Lambda(qf_B)}]-Hf_B\Phi.
\tag{2}
\]
The direct outer term f_B|q|² is real and disappears. Both DtN terms remain. With physical area,
\[
 \dot{dS}=(Hf_B+\operatorname{div}_\Sigma\tau)dS,\qquad
 \partial_t(\Phi dS)
 =[\mathcal A(f_D,f_B)+\operatorname{div}_\Sigma(\tau\Phi)]dS,
\tag{3}
\]
where \(\mathcal A\) is (2)'s first three terms. Curvature cancels only in this density convention. Tangential motion transports the diagnostic; it is not a new physical actuator. Norm comparisons still pay derivatives of both ambient maps, normals, areas, inverses and regraphs, plus complete forward/trace constants.

**What degenerates.** In a paid smooth chart, for s≥4,
\[
 \|\mathcal A_Bf\|_{H^{s-1}}
 \le C\|T\|_{H^s}\|f\|_{H^s}.
\tag{4}
\]
Estimate (4) yields O(e) after paying an actual-family bound such as \(\|T\|_{H^s}\le Ce\); a different physical cancellation needs its own proof. Master X does not supply inward trace stability. Accepted deep W concerns one fixed torus field, not this relative estimate for moving pairs.

There is a further distinction between residual scaling and differential order. Since 9c gives \(\sigma_1(\Lambda)=-|\xi|_\Sigma\), the real outer phase operator has
\[
 \sigma_1(\mathcal A_B)=\Phi|\xi|_\Sigma.
\tag{5}
\]
If the actual phase is quadratic, its order-one coefficient is O(e²), while lower-order mixed terms may be O(e). It vanishes at every q-zero. No order-e elliptic inverse follows. Conversely, the separated inner transfer is smoothing in wall variables but has coefficient q_D, not T. Even formally at T=0, (2) retains \(-\Im(\bar qE_D(q_Df_D)|_\Sigma)\). No supplied identity makes that pointwise operator O(e); no hypothetical exact pair is presumed to exist.

**Optical mean versus local phase.** The complete source/optical identities in edce imply
\[
 \int_\Sigma\Phi\,dS=\Pi=\gamma\|F_R\|_2^2,
 \qquad \gamma=k/(16\pi^2),
\]
\[
 \int_\Sigma\mathcal A(f_D,f_B)dS
 =2\gamma\Re\int_{S^2}F_{L_0(f_D,f_B)}\overline{F_R},
 \quad L_0=\operatorname{Obs}[E_D(q_Df_D)-E_B(qf_B)].
\tag{6}
\]
The mean response is O(e) for both walls under paid forward bounds, without estimating T. Cancellation of positive and negative spatial phase can produce this small mean. Subtracting \((\Pi/m_B)|q|^2\), \(m_B=\int|q|^2\), centers Φ but changes an analysis target only; it proves no pointwise O(e²) bound. Its evolving subtraction also differentiates Π,m_B,q. Setting the actual Φ identically zero would force Π=0 and, by Rellich, R=0.

**A concrete physical test.** On the entire walls, with physical H^s control norm \(\mathcal U\), the density derivative (3) has the following real dual densities for real smooth ψ:
\[
 g_D^\psi(x)=-\Im\!\left[q_D(x)\int_\Sigma
       P_D(y,x)\psi(y)\bar q(y)dS_y\right],
\]
\[
 g_B^\psi=\psi\Im(\bar q\Lambda T)
                  +\Im\{q\Lambda(\psi\bar T)\}.
\tag{7}
\]
Here P_D is the complete physical-area Poisson kernel; transpose symmetry, not Hermitian self-adjointness, gives the second formula. For the scalar convention add −HψΦ. These expressions retain all zeros and resonant contributions.

More specifically, with the complete radiative operator \(J_B=(\Lambda-\Lambda^-)/(2i)\),
\[
 g_B^\psi=2\psi\Re(\bar qJ_BT)
                  +\Im\{q[\Lambda,\psi]\bar T\}.
\tag{7a}
\]
For ψ=1 this is −b_opt of AUTHOR48ce, controlled by full radiation. Spatially varying tests retain the commutator and its actual T; optical positivity does not remove it.

For an actually established quadratic Φ, a necessary bound for correction error at most ηe² in \(Z=H^{s-1}(\Sigma;\mathbb R)\) and cost Ce is
\[
 |\langle\Phi,\psi\rangle|-\eta e^2\|\psi\|_{Z'}
 \le Ce\,\|(g_D^\psi,g_B^\psi)\|_{\mathcal U'}.
\tag{8}
\]
The next substantive estimate must bound these **actual pair kernels** on the independently specified source family, or produce an actual ψ violating this price. High-frequency tests near phase/conormal zeros are counterpressure candidates, not constructed witnesses. Equation (8) itself is only a dual inequality, not progress on its required bound.

If independently proved physical coercivity gave inverse cost O(e⁻¹) on that actual defect, an O(e²) defect would have linearized cost O(e). None of the sources supplies this. Moreover, an O(e) displacement has generic quadratic remainder O(e²), the same size as the defect. A damped step θe needs a uniform O(θ²e²) remainder and a paid contraction margin. It must simultaneously control the original R through L₀; reducing Φ alone does not ensure residual descent.

**Zeros and full remainder remain essential.** At q=0, Φ=0 regardless of T, while in normal coordinates \(\dot\Phi=-\Im[T\overline{\Lambda(qf_B)}]\). For fixed κ>0 the undivided diagnostic
\[
 f_\kappa=-\frac{\Re(\bar qT)}{|q|^2+\kappa^2},\qquad
 z_\kappa=-T-qf_\kappa
\]
still has zκ=−T at zeros. A bound for Φ does not bound \(\operatorname{Obs}E_Bz_\kappa\), its updated relative remainder, or the real profile's cost. Inner q_D-zeros likewise stay inside (1),(7). Equation (2) is not an autonomous equation for Φ alone.

In a qualified source chart, \(T=(v+\widehat Hc)|_\Sigma\), \(c=M^{-1}b\), so differentiation retains \(\dot v+\dot{\widehat H}c+\widehat HM^{-1}(\dot b-\dot Mc)\): all three coefficients, load, Gram, receiver and complement. Any retuning enters the total physical f_D with its six-column chain rule. Closureprice R1's P35–P38 absolute quadrature/finite-h allowances do not become shrinking relative bounds by differentiating Φ.

AUTHOR `48ce06dec26a6d49` retains the true ordinary adjoint equations \(\Re(q_D\bar a_D)=\Re(q\bar a_B)=0\), including variable phase multipliers. Its radiative factorization explains (6) and the O(e²) scalar projection; neither positivity nor its augmented phase slot proves (8). Boundary tests ψ here are not automatically continuous master-X duals. This probe qualifies the proposed scaling argument through actual transport structure; it supplies no ordinary annihilator classification, source-renewal proof, or accepted coercivity.

---

Exact source/read ledger — outside the synthesis word limit. Reading credit is sub68's alone. Let P be `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`, A be `P/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022`, and J be `P/workers/closureadjoint/actual_adjoint_round1`. These prefixes specify absolute locations. Earlier reports do not confer their original-source reading credit. The requester supplied receipt `bbc4d94362fa6afe`; that receipt was not independently fetched here.

| Source | Exact scope personally read in this return |
|---|---|
| `P/PROBLEM.md` | Complete 1–74, restored in an untruncated display. Fixed problem unchanged. |
| `P/OPERATOR.md`; `P/expert_guidance/GUIDANCE.md` | Guaranteed bounded readings 1–45 and 1–55 respectively. Initial combined whole-OPERATOR display was truncated; no complete historical-body reading claimed. |
| `P/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md` | Complete 1–251: 1–130 restored separately; 131–239 displayed continuously; 240–251 restored separately after an oversized combined display clipped the ending. |
| `A/INTERFACE.md` | Complete 1–44. Historical “H open” wording is superseded by accepted ac6, not a reset of status. |
| `A/EXACT_SOURCE_RENEWAL_METHOD_ADVICE.md` | Complete 1–128, including its entire ledger. Advice only. No primary-proof credit inherited. |
| `A/ACTUAL_ADJOINT_WHOLE_ADVICE.md` | Complete 1–95, including entire ledger, restored in a standalone untruncated return. Advice only; its listed source reads are not mine. |
| `P/subagents/sub68/PHASE_DOMAIN_REPAIR_ADVICE.md`; `RENEWAL_REFERENCE_COUNTERPRESSURE_ADVICE.md` | Initial combined display was truncated. Visible portions were orientation only; neither is relied upon as a newly reviewed complete source. Their prior external papers were not reread or imported. `PARALLEL12_GLOBAL_AUDIT_ADVICE.md` was filename-discovered only. |
| `P/fact_graph/facts/9c6765dbbdd8695f.md` | Complete header/statement 1–132; proof 393–675 (actual shape/normal transport, complete Green/Poisson/FF4, transpose symmetry, imaginary kernel and start of local DtN analysis); 734–800 (actual exterior DtN sign/order and local principal term). No whole-proof reread: 133–392, 676–733, and 801–2491 were not substantively read, except isolated search hits. |
| `P/fact_graph/facts/edce6d1507222d53.md` | Complete header/statement 1–291. Only one-obstacle complete source and optical identities used. Proof and external papers not reread. |
| Native `ac6edaca56e3ddfa` | Successful fresh `fact_get(with_proof=false)`, without project override: complete statement and ordered predecessors read. Proof not retrieved/read in this return. Frozen candidate wording is not current native status. |
| Native `b0d83d237e1e7fff` | Successful fresh `fact_get(with_proof=false)`, without project override: complete statement and predecessors read. Proof not retrieved/read. Its actual fixed-torus continuation does not supply moving-pair trace stability or physical coercivity. |
| `A/R30_MAIN_NATIVE_BINDING.json`; `A/DEEP_MAIN_NATIVE_BINDING.json` | Both complete, 27 and 29 lines. Used with the successful native statement retrievals and supplied acceptance status; native verdicts were not replayed and no new gate occurred. |
| `J/S.md`; `J/P.md` | Complete AUTHOR S 1–219 and complete AUTHOR P 1–396, through consecutive proof reads 1–80, 81–250, 251–396. Scope/mechanism review, not correctness certification. Ancestors listed there were not all independently re-reviewed. |
| `J/GM_RECEIPT.json` | Complete 1–15. Records AUTHOR_RESEARCH_UNVERIFIED, GM48ce and zero fact submissions. The entire GM evidence was not freshly fetched here. |
| `P/workers/closureprice/results/full_source_price/P.md` | Complete §7, 489–557, including P35–P38 and current-state obligations; heading/keyword hits elsewhere only. S and the rest of P were not reread. AUTHOR scope retained. |
| Searches and failed read | Filename searches were restricted to this native home and the named activation. Text searches targeted the named canonical/public documents. An attempted `wc` included nonexistent `J/PUBLICATION.json`; it exited 1 and the chained binding read did not run until a subsequent successful call. No nonexistent publication was credited. Initial combined outputs marked truncated are not complete reading evidence. |
| External sources / skills | No new external theorem or literature applicability assertion. No external PDF, web page, skill, worker-private memory, other project or private actor history was read. Mathematical ingredients were local native statements/proof passages; new deductions are explicitly advice. |

Observed documentary SHA-256 bindings; hashes do not imply full-file reading:

```text
PROBLEM                5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb
OPERATOR               ddbd1045e4a4e3f0838ade252dbbe3b37b9853fb52ba29c5b1b4ed7bfd522eb8
GUIDANCE               2a133165a00a1572ac32b020138777ceecf89d32e19b084e8a3d3cf8bc5b932c
Pinned long task       d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5
INTERFACE              10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971
Previous exact-source  e1e881cdc86945dfd44be989de8f9f9ed4669f4fdc6c35c333b28585c09f705d
Adjoint whole advice   a789d67462730f48144d50877ed56395f84df4e2b8a496be40aacfd13d15b974
Adjoint S              a1e7ae2d4d0d9029d9f254c6fc20968e9cf47e9a31d797c3c2484dc36d225748
Adjoint P              c8053f1834fee67a496540e6edd496bee0c62a7cb138e34130a64ab2a96ceae0
Adjoint GM receipt     4b44dc0162068c7f142f39d829d57090e4c4aaf5bd7740decaad806fec9d7840
Price R1 P             bc8d2d73e189e29148e852af8679872d9992407749626cb89df136d5a33b082b
9c canonical graph     80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736
edce canonical graph   ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c
R30 main binding       e6fd86b9e13752f535f257d54c0d52869bd79bd13b69d51ee7ff9389424b0012
Deep main binding      ab2b6819b1cbc5d507ae3305e977688ca638b9f9075ef7f6267c82a4cbf7c77a
```

Only this requested new report was written. No mathematical computation, fact submission, truth-store write, gate, actor/successor, Goal/model/account change, frozen edit or outward publication occurred. One bounded ADVICE_ONLY return.
