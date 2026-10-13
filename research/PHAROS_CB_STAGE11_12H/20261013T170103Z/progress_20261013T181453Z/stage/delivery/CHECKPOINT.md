# Stage11 mathematical checkpoint
Timestamp: 2026-10-13 18:12:36 UTC

## 1. Header and fixed goal

Trigger: first completed three-line probe and a real method change in N, with two coherent new X objects under whole-object preparation/check. This is a continuous-stage checkpoint, not Stage11 closure. Sole authority bbbeeaa447a7e291404a203bec96ceb1c7b72dd1; immutable T0 2026-10-13T17:01:03.796838Z and ALLSTOP2026-10-14T05:01:03.796838Z. Original logical main/thread and actual current successor Goal are unchanged by this stage.

Verbatim fixed PROBLEM follows:

# PHAROS_CB_UNIQUENESS_01 固定目标


固定任意给定的 $k>0$ 和 $d\in\mathbb S^2$，二者在选取两障碍之前确定。唯一入射为
$$
p(x)=e^{ikd\cdot x},
$$
系数严格为 $1$。

每个障碍 $D\subset\mathbb R^3$ 是非空有界开集，具有光滑一侧嵌入的完整 $C^\infty$ 边界 $\Gamma_D$，自身完整外域
$$
G_D=\mathbb R^3\setminus\overline D
$$
连通。CB 另要求材料路径连通、整个边界连通，允许柄及一般满足上述条件的嵌入；不能额外假定它是球、handlebody、凸体、星形体、解析壁或无共振体。

令 $U_D=p+s_D$，满足
$$
(\Delta+k^2)U_D=0\quad\text{于完整 }G_D,\qquad
U_D|_{\Gamma_D}=0,
$$
且 $s_D$ 为出射散射场。统一采用 FF4：
$$
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
$$

**主目标：对全部这样的 CB 对，**
$$
F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\quad
\forall\theta\in\mathbb S^2
\quad\Longrightarrow\quad D_1=D_2.
$$

SC 保留为推论目标：材料路径连通且 $\pi_1(D)=0$，自身外域仍连通。在本光滑嵌入类中，用 C096 的实际拓扑证明落实 SC $\subset$ CB；不能用 $H_1=0$ 代替单连通。一般 CB 定理覆盖 SC，但 SC 特例不覆盖一般 CB。

不得新增入射方向、频率、近场或 Cauchy 测量。证明中可对已知场施加微分算子或使用数学测试函数；它们不构成额外物理入射数据。不得从一个入射列取得未给出的入射角导数或完整 Green 核。


## 操作者持续约束（执行包原文）


你在用户已经安装的 Pharos 环境中执行本文件。用户的方向原话是：

> 现在在攻克猜想的连通边界版本，并且我希望直接尝试证明它的正确性而不是找反例。

最新归档进一步明确：

> DECISION.json 已登记 SWITCH_TO_UNIQUENESS。后续只推荐一般 CB 唯一性证明，不再补开构造试验。

只有操作者明确要求“读取并执行本文件”时，才开始下面的一个有限研究阶段。届时，按该执行请求及当前会话判断已有授权，不为已具体给出的同一目标反复索取通用确认。仅收到链接、阅读请求或文件上传不算启动命令。

本轮活动方向固定为 **UNIQUENESS_ONLY**。这约束 main、worker、helper、reviewer，以及 worker 完成 TASK 后的自主工作：

- 推进一般 CB 的正向证明；允许发现候选引理错误、证明循环或缺少假设，并据此修正路线。
- 原固定族、二阶匹配、新半径、新模态、新供体、环面/材料管改造、近根搜寻和以目标反例为交付物的路线均由操作者关闭。在 `ROUTES.md` 中记为 `human-closed` 并引用本节；不得因空闲、任务结束、Goal 恢复、默认技能建议或某条证明路线失败而重开。
- 对候选引理作最小逻辑反检验属于证明审查；不得扩展为新的物理反例构造项目。选择证明方向不等于预先认定命题成立。
- 保留固定单位平面波、完整散射响应、全部原壁、全部真实流体分支和全部共振内核。不得把有限模态、辅助入射或自由指定密度当作原问题。
- 本轮运行写入明确归属的 Pharos 项目目录；Git 归档只向新建的本轮研究目录和独立分支写结果；C064、原分叉及其 index、旧作者分支、`control/**`、canonical、PR91 和不属于本轮的 Goal 均保持原状态。不得 merge、强推或自动开启下一阶段；不得发送 issue/PR 评论、邮件、Slack 或联系专家。
- 用户明确升级到 Pharos。因此旧 RH 工作流只作为历史，不伪造 `RH_MODE`、旧 Rethlas UUID 或不存在的 Pharos API。结果写 `execution_backend: PHAROS`，另记实际安装版本和真实调用证据。


## 固定来源

完整执行细则：materials/task_packet/TASK.md；先读 RESEARCH_REVIEW.md 和 SOURCE_MAP.json。数学输入固定为 5afeef3da02a27edf671e3b35f90083fd504ec03，任务包固定为 3cef8efa54115b3bfcade59d865b98e7bcd4f0f9。材料索引：materials/INDEX.md；哈希与原始路径：materials/INPUT_MANIFEST.json。


## 2. Verdict and global architecture

GENERAL CB IS NOT PROVED. General N, general X and SC consequently remain OPEN. The central missing input is an original-field exclusion on the surviving N/X geometries, not a missing definition of their residual spaces. The complete road remains: original distinct equal-data CB pair -> original strict N or actual exposed rational-angle X -> exclusion of every such case -> equality of obstacles. C044's historical complete S/P gives the geometric entry at its true scope; it is not currently a native fact by that label and cannot silently become a final graph predecessor.

Current strongest X developments are the complete finite cross-origin formal kernel in the nowhere-zero-twist D0/P-nonzero branch and the finite-order-twist-zero residue candidate. Both have precise conditional physical consumers. Neither forces its nondegeneracy on general geometry. N's first two complete implementations leave the exact same-e source endpoint open and have been replaced by a source-sensitive real-adjoint probe. No local theorem, natural report or missing general bridge ends this authorized stage.

## 3. Key theorems, inherited and expected

**Established at exact native scopes.** There are32 entry accepted facts, all graph identities bound at entry. e134fee5ad2d6fa8 and2c98210dc59fde04 supply the actual exposed one-sided common jets, finite boundary order of every nonzero constant real phase, and physical real-phase independence. Their specialized conclusions retain their geometric hypotheses.5c672a0e2a039ba2 gives the full first forced row and periodic obstruction on nowhere-zero-twist geometry.49bf9327e2f93d1d, direct predecessor5c, gives the complete second row on D0, old-constant invariance and P(n) of degree<=8 together with its stated H2 sufficient exclusions. These are the inherited Stage10 key results; no scope was broadened by Stage11 entry.

ccec61f8b1a236b2 and9777c4cd61c4e2fd supply the exact original nested real-control/adjoint and analytic-source/radiation interfaces. They do not prove all phase controls lift or that a matching pair is impossible.2abf707933a28273 preserves the matching-source zero-mode obstruction in full-operator monotonicity. The accepted cap, modulation, phase and complete-source results elsewhere in the32-node baseline remain tools and method limits at their original hypotheses. No favorable local source quantity is a reverse full-source estimate.24e75b775030b033 specifically rules out the formerly proposed all-finite-sum short-arc bound in its exact single-field model; it does not close general X. The abstract4438cebb4584682f theorem has no automatic physical transfer or novelty implication.

**Expected, unaccepted current objects.** A01/A02 proposes a complete exact finite matrix M with the real smooth periodic FORMAL tower space isomorphic to ker M when P is nonzero, not merely dim<=8; its explicit rank<=1 consumer would exclude the actual real two-phase image. Rank>=r-1 is not proved. B02 proposes a full finite-order zero theorem: ord(delta)=ord(tau)-1 with exact indicial parity, and under integer exponent gap two complete first-successor residue equations whose nonzero pair excludes the actual original pair. B01's simple-zero specialization has favorable targeted nonauthor advice only. N02 asks whether the two actual real-adjoint equations force zero radiation, initially in the complete smooth lambda=i r phi sector, with the full shell kernel retained. Even success there would require a separate fixed-pair consumer. The three objects are not accepted facts and are not predecessors of one another.

## 4. Complete live route board

# Stage11 live route board, 18:06UTC

The fixed GENERAL CB goal is unchanged. Stage11 authority is the sole bbbeeaa447a7e291404a203bec96ceb1c7b72dd1 packet and LIVE_STAGE; old stage stop rules are history. No route is declared dead because its latest theorem is conditional. All new claims below without a native fact_id remain unverified.

## Expert routes with current standing allocations

**A — orthogonal nowhere-zero twist, full cross-origin compatibility (primary).** Origin: Stage11 TASK/MATH_TARGETS. Accepted5c672a0e2a039ba2 gives the full first period;49bf9327e2f93d1d gives the complete second period P of degree<=8 on D0. One author round now supplies the full third residual, exact shifted-constant laws and complete nonadjacent elimination. The stronger candidate constructs the full formal tower space as ker M when P is nonzero. Its conditional rank/nonzero test excludes actual two-phase data, but rank>=r-1 is not paid. Current stage11a round02 prepares ONE whole native-check object and attacks the actual physical image in the rank-deficient case. Do not append higher non-root rows expecting a new constraint after the last root. P identically zero remains a separate live degenerate branch. Assessment: modest but real structural progress, no accepted Stage11 gain yet. Revisit allocation after the whole finite-kernel check and the actual-image probe.

**B — actual orthogonal twist zeros (primary).** Origin: Stage11 geometry expansion instruction. Baselinee134fee5ad2d6fa8 already gives the leading simple-zero arithmetic;2c98210dc59fde04 gives actual phase independence/finite order. B01 pays a new full first-successor local residue candidate: every origin n obeys J+2R/((n+1)(n+3))=0, so two actual origins force J=R=0 at the stated odd-integer simple-zero ratio. Native sub39's complete exposed-author nonauthor advice found no gap; no native fact yet. B02 now removes the simple-zero condition via full-tower flatness and a finite-order residue statement, then computes the delayed denominator3 block. Simultaneous flat tau/delta, zero residues, other rational ratios and nonorthogonal angles remain open. Assessment: modest but real scope progress. Continue one author because the mechanism reaches an untested geometric class with a concrete actual-phase consumer.

**N — actual strict nested two-wall source exclusion (primary, protected seat).** Origin: Stage11 fixed-source target and earlier expert N priority. The known endpoint is same e in the whole shell eigenspace and S_plus r_e=p throughout D_plus. N01 completed both normalized spherical and complex-exponential implementations; neither supplied the needed opposite estimate. Its all-degree actual one-ball diagnostic specifically defeats support-height noncancellation based only on a physical outer source. It does not refute same-e regularity or N. N02 changes method to the complete physical real-adjoint radiation kernel of ccec/9777, retaining lambda=i r and every shell mode. Main05 supplies exact linked kernels and shows the apparent jump-energy weight changes sign. Current target: derive a new linked source constraint, preferably K_phi=0 => zero radiation, with the tangent-control versus isolated-pair distinction explicit. Assessment: modest method clarification, no reduction of the decisive source exclusion; the new adjoint attack is untested. Preserve the N seat through23:01UTC except real resource limits or actual closure; do not repeat homogeneous moments as new progress.

**Global original-pair consumer (main).** Origin: fixed goal and Stage11 synthesis duty. Exact cached C044 S/P read in full: connected original CB materials specialize its no-transverse-contact reduction to the ORIGINAL strict nested pair; exposed X can have any permitted rational angle and arbitrary twist zeros. C044 remains historical source, not a new current fact. Main01--05 check finite filtration, full singular-source solvability, this original-pair entrance, delayed resonance and the complete real-adjoint quadratic. Need every N/X residual branch, not the union of favorable sufficient conditions. Main handles physical phase rank, own-fluid domains, source arrows and honest scope comparison continuously.

## Retained secondary and parked mechanisms

| Route and origin | Inherited paid mechanism / current barrier | Status and revisit input |
|---|---|---|
| Other rational angles, expert X | Accepted9f920/f240 only at their exact third-angle/planar hypotheses; old B1 is unverified | Secondary within B's wider portfolio; switch only after a concrete all-source nonplanar or new-angle probe is framed |
| N abstract angular generator/atom test, expert |4438cebb4584682f classifies the abstract positive functional; physical boundedness/transfer unproved | Parked until an actual same-e estimate pays those hypotheses; external-source audit still required if used in final chain |
| Common rigid symmetry, classical covariance |b94bf5a4f5a56f58 gives exact orbit/representation exclusions | Scoped complete; revisit for an actual geometry implication, not more sector examples |
| Full-operator monotonicity, Albicker–Griesmaier / Xu–Zhang–Zhang |2abf707933a28273 preserves the matching source in the zero-mode defect | Parked absent a new source-sensitive spectral restriction; strict-coercivity projection cannot preserve the given plane |
| Inside–outside spectral duality, Eckmann–Pillet | Earlier source reading is2D/single obstacle/L2 angular | Parked pending exact relative distributional-plane transfer |
| N phase/load positive gaps and full conormal | Source14 N37 and earlier accepted method results retain a nonzero complete source | Available to N, not a second source residual by naming; need a proved map between the two spaces |
| Complete cap/filled-domain/full-source budgets | Accepted cap/rim, modulation and source-cost facts retain resonance/current/compensation | Parked until an independent opposite full-source estimate; no far-cutoff replay |
| N scalar sign / second-eigenvalue / capacity | C029/Ikehata and C043 need actual spectral or geometric inputs | Parked; do not substitute a reference ball or invent a same-data deformation |
| Whole Green rank and localization | C054 local/open-fluid rank does not give full-wall rank; C125 localization has fixed positive commutator cost | Revisit only for a concrete actual trace or gluing estimate |
| X Cauchy/analytic continuation | Physical uniqueness of an already existing field is not a bounded arbitrary-input inverse | Parked until exact actual trace class and radius/loss are proved |
| Curved nodal escape/reflection | Alessandrini–Rondi flat reflection and Savina planar analytic transfer do not cover general smooth3D walls | Parked pending lawful smooth curved-wall mechanism |
| Nodal quotient / nowhere-analytic subclass | Logunov–Malinnikova requires common ambient nodal equality; analytic-extension obstructions cover only stated subclasses | Parked until those hypotheses follow for actual walls |
| Hidden finite-perimeter aggregation | Earlier literature is2D/pair-dependent; hidden fluid not automatically connected | Parked pending correct original own-fluid/full-source gluing |
| SC topology | C096 actual pi1=0 implication, not H1=0 substitution | Use only after a carrying general CB theorem; SC does not replace CB |

All historical versions and detailed probe history remain in the dated root ROUTES and prior checkpoints. C020 radial-ball scope, separate C087 REQ3/REQ4 packets, revised C088/C095, C111 approval denial and unaccepted C121/WEB labels remain binding source cautions.

## Human-closed and precise retired inferences

Physical counterpair construction, new roots/radii/modes/donors, material-tube repairs and fixed-family optimization remain human-closed under PROBLEM.md UNIQUENESS_ONLY. No idle slot reopens them. Retired method claims include automatic zero-mode-removing source transfer, arbitrary-input analytic inverse, unrestricted finite-sum short-arc lower bounds in the accepted24e75 model, and propagation of real boundary phase into a collar (actual translation test0432). New N01 support-only characteristic growth lower bound is refuted as an auxiliary inference; the whole N route is not.


## 5. Progress against the last checkpoint

Baseline checkpoint: stages/20261013T122957Z/delivery/checkpoints/20261013T135323Z.md, the accepted Stage10 second-obstruction object. Its restricted-task stop decision is historical; the new Stage11 authorization opens the broader A/B/N work without changing the fixed mathematical goal or graph. It recommended no unauthorized n+8 extension then; the present explicit task now authorizes complete cross-origin coupling and the other two general branches.

A moved from independent finite possible origins to a fully written candidate cross-origin recurrence, exact delayed constant responses and constructive finite-kernel classification. The third row's non-root case fixes an old constant rather than excluding an origin, and the complete nonadjacent elimination retains this effect. This is modest but real structural progress; no native Stage11 fact or unconditional rank result yet.

B moved beyond accepted leading arithmetic to a complete local source residue with an actual two-origin consumer, then a whole finite-order-zero enlargement. The original leading full-loop test allows zero or infinitely many origins, so it cannot isolate one. sub39 read all carrying proofs and found no gap in the frozen simple-zero object, but its ongoing enlarged-object check and native acceptance are distinct. This is modest but real scope progress, not general X closure.

N calculated both proposed first implementations in full. Incoming reconstruction retains a factorial Hankel weight; homogeneous complex tests remove the incident plane exactly and measure the outgoing channel. The new actual one-obstacle all-degree check invalidates the support-height lower-bound shortcut. Inhomogeneous testing retains the plane and leaves an unbounded signed physical-source term. This is modest method clarification and no progress yet on the decisive general source exclusion. The replacement real-adjoint task is untested; selecting it is not itself mathematical progress.

Main01--05 personally pay/check finite filtration and the physical image distinction, the smooth singular-germ inverse, the actual original-pair C044 specialization, delayed denominator3 resonance, and the full signed adjoint radiation kernel. These are unverified tools/analyses. Project assessment: modest but real advances on scoped X and method clarity, with the main general N/X exclusions still unresolved. File count, actor activity and prospective acceptance are not used as progress measures.

## 6. Dangerous inferences and exposed limitations

A polynomial with degree<=8 need not have at most one positive even root, and P=0 has no finite-root bound. A formal kernel classification does not construct an actual scattering field. Smooth own-wall regularity does not imply convergent boundary Taylor series. Later non-root rows can consume their own constants; they are not automatically independent constraints. Every complete shifted constant response must include old forced descendants, especially Delta_C y.

At a twist zero, an individual leading coefficient can be flat. Only the complete tower argument followed by actual full boundary order can contradict total flatness. A one-dimensional homogeneous kernel at each index does not bound the number of possible indices. Higher-order-zero sources require divisibility and extra negative-power conditions; the residue alone is not a sufficient smooth-solution test there. Reduced denominator3 requires two complete intermediate forced germs before its next resonance.

N smooth separated-wall kernels do not control normalized incident tails; all angular m and resonances remain. Homogeneous complex plane tests have a nonzero outgoing sphere term. Characteristic moments of a full-support actual plane-wave conormal need not grow at its wall support height. The full adjoint radiation quadratic is nonnegative as a Gram, but its difference-square kernel has a negative near-diagonal weight. C_lambda=0 is only half of the joint adjoint condition; real boundary phase need not extend through a collar. Tangent lifting does not exclude an isolated fixed matching pair.

Historical source and acceptance cautions persist: C020 radial scope is not arbitrary CB; C087 REQ3/REQ4 are distinct; C088/C095 revisions override old labels; C111 approval denial and C121/WEB are not current accepted facts. Native correctness, source binding, external-source audit, scope coverage and novelty are separate claims. None of the previous built-in-helper exceptions counts as a fresh review.

## 7. Smallest current missing bridges

A: for the exact remaining original nowhere-zero-twist D0 geometry, either prove rank M>=r-1 by an independent geometric/source consequence, or show the actual two-phase image cannot occupy a rank-deficient formal kernel. With exactly two roots and zero Schur pairing, later formal rows alone do not provide this. The P-identically-zero branch requires a separate full mechanism.

B: complete and verify the full finite-order-zero theorem, then evaluate the first delayed denominator3 resonant load using Q0--Q6, both walls through9 and both uniquely forced intermediate states. A geometric condition that is not forced by the original pair is a scoped exclusion, not the full bridge. Simultaneously flat coefficients, zero residues and nonorthogonal rational angles remain to be treated.

N: at the same actual pair, use the linked kernels A(y,x)=Im[q(y)conjugate(r(x))P(x,y)] and C(x,z)=ImG(x,z)Re[conjugate(r(x))r(z)] to prove a new real-adjoint source restriction. The concrete first target is K_phi=0 on the whole inner wall => Q(phi)=0 for the whole outer smooth family lambda=i r phi. Its full-class extension and its implication for the original fixed source must then be proved separately. No arbitrary-input inverse is made a prerequisite; no source-range inclusion is asserted from its notation.

Global: assemble actual ORIGINAL N/X alternatives and all remaining cases, with complete original q/r, own-fluid paths and accepted source hypotheses, before any general CB claim. A new general candidate requires a fresh nonauthor whole-chain reconstruction.

## 8. Current reasoning and next comparison

The strongest current mathematics is useful enough to send whole local objects through the native gate early, in serial, while the other lines continue. Prefer the coherent finite-order B enlargement over submitting its narrower version first; A's complete formal classification is the next substantial review object. Do not serialize research behind publication. The N adjoint probe has a concrete linked-kernel structure and a known sign obstacle; it gets sustained proof work rather than more equivalent moment identities.

At the19:01UTC two-hour comparison, judge what each exact source/kernel/compatibility calculation changed. Preserve N through the first6h. The next short control is18:31UTC. All earlier-stage timing and quota-only labels are historical. Keep completed bodies and exact version/status indices ready throughout, and model-written final checkpoint/result complete before the last30minutes. No new long review in the final90minutes unless its actual bound fits. ALLSTOP is independent of theorem, acceptance or upload.

## 9. Operator decisions and archival boundary

No new permission is needed for the authorized research, targeted native checks or serial whole-object verification within the six-actor cap. No request to change the goal, models, account, protected branches or physical scope is pending. The user retains any decision to declare the general problem solved or authorize another stage; neither is inferred here.

Ops owns Git publication and byte readback. The latest confirmed earlier payload is514f05f60f51c3c3eb43e33eb10c02e40ae12125 with receipt6925db85c909c7ab92ec7b1d74b446e925b9347c; it contains the startup mathematics, not every later byte. This snapshot is a complete local mathematical record; a publication request and exact unuploaded index follow separately. Do not guess publication hashes. Preserve the historical successor-Goal UUID/counter incident honestly; this stage has not reset them. At cutoff the existing native watchdog pauses the exact current Goal and cancels only owned actors/services; provider cancellation remains UNKNOWN unless actually observed. There is no automatic next stage.
