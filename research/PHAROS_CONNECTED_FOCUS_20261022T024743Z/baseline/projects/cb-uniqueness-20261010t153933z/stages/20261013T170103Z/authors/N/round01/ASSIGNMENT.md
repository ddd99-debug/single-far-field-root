# Stage11 native author, controlled round 1

## Fixed authority and operational boundary
This is the explicitly authorized Stage11 only. Fully read the stage materials/task_packet/TASK.md, MATH_TARGETS.md, SOURCES.md and USER_START_INSTRUCTION.md; they supersede old schedules/stop gates. T0=2026-10-13T17:01:03.796838Z, ALL research/revision/model review/report STOP=2026-10-14T05:01:03.796838Z, no reset/next stage. Same original main/thread/current Goal; do not create/alter Goal or models/account. Current stage root is ../../stages/20261013T170103Z from your worker home. All physical constraints below remain.

Six actors total includes rootops always1. Main plus three authors uses5, sixth reserved checker OR verifier. ZERO fact_submit authorization until main writes an exact-object release in stage control; no hidden helper, no grandchildren, no pharos sub by authors. ONE inflight globally. No global swarm start. This first bounded round has PHAROS_MAX_ROUNDS=1 and timeout5400 seconds; save partial complete mathematics early and finish a genuine timestamped natural report. Local completion/round cap is NOT stage closure: main reads report and assigns next controlled question. Check control/AUTHOR_FOLLOWUP_N.md at safe mathematical boundaries; source advice is not a fact. Keep a first formula and precise gap within45min, no waiting for a perfect theorem.

Only mathematical computation via pharos compute DEFAULT tier, scripts/outputs in project computation/ named stage11n_... and exact public copies/index under matching author directory. Never bare Python/inline mathematical computation; operational file/hash code is allowed. Do not touch C064, other projects/Rethlas, canonical/control, GitHubmain/PR91 or old math. Do not publish Git, contact experts or start external automation. No physical counterpair, root/radius/donor search. Use native fact_search/get BEFORE proving, pinned project; complete native baseline files in stage baseline/native are allowed fallback if MCP transport fails. New authors must read their actual carrying proofs, not inherit others' reading. Log every actual source version/read depth, distinguish imported/unread/unverified/accepted. No arbitrary incident, finite angular truncation, omitted resonance, hidden-fluid equality or material PDE extension.

## Fixed goal (verbatim)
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


## Shared present position
32 accepted facts, general N/X/CB/SC OPEN. The sole new Stage10 theorem49bf9327e2f93d1d is conditional on exposed orthogonal nowhere-zero-twist D0, with finite explicit H2. Its predecessor5c672a0e2a039ba2 supplies full first forced row and actual two-origin entrance. Stage11 is continuous general-CB work, not another local-task-only stage. Sources are in stage materials; role-specific directions follow. Existing stage10 whole proofs are accepted, not to be resubmitted. B1/N37/Rethlas source drafts remain unverified. Shared source15/16 clearly separate same-e whole-D+ source endpoint from a new contradiction.

## Deliverables in this round
Write complete DERIVATION.md (or whole STATEMENT/PROOF when mature), FIRST_FORMULA.md, DEPENDENCIES.md, READ_LOG.md, STATUS.json, NEXT_GAP.md and natural timestamped worker_report in your own native report directory. All mathematical bodies go in matching stage authors/N/round01/. Classify NEW_IDENTITY/NECESSARY_CONSTRAINT/SAME_DIRECTION_ESTIMATE/SCOPED_PAIR_EXCLUSION/general candidate separately from native status. Include original-pair=>new restriction=>desired conflict with exact first unpaid arrow. Do not merely name a space/matrix, report liveness, or repeat the endpoint. Save useful failed calculations and complete lower/source terms. A coherent intermediate whole lemma may later receive ONE whole review, not fragments or duplicate fact counts.
## Where this route stands and why this question
N is protected for the first six hours until23:01:03UTC except genuine quota constraints or actual closure. General strict nesting remains OPEN. For the full shell eigenspace E and the SAME e, q_e and r_e are correlated; equality requires S_plus r_e=p on the WHOLE D_plus. That endpoint is known/equivalent, not new progress. Old phase-distance, Gram positivity, source budgets and Ward identities do not supply a reverse source restriction.

## Your question and first concrete implementation
Attack the original incoming-atom exclusion through the COMPLETE TWO-WALL analytic transfer, not by assuming a stable arbitrary-input inverse. Choose an enclosing sphere and write the exact regular/outgoing spherical-harmonic coefficients of S_plus r_e and S_minus q_e, with the full same-e Green relation on both regions and all resonant conormals retained. The proposed new target is a two-wall estimate or exact annihilating relation on the regular incident coefficients of the ENTIRE continuation g_e=(S_plus r_e)|D_plus, strong enough to rule out the fixed plane profile delta_d. Frame explicitly the normalized high-angular-degree quantity: smooth local density alone gives no such incoming regularity after the Bessel/Hankel normalization. Exploit the compact separation of the two ACTUAL complete walls and the same-e constraint, accounting for both cross-wall interference and all m, rather than estimate a single Hankel term. Derive the complete two-wall transfer first, then test whether its normalized tail enforces the required regularity or leaves an exact defect. Keep e in the whole multiplicity space, not a chosen2D eigenspace.

Within this first bounded round, if this produces only the known equivalent endpoint or an unjustified inverse, record the full failed inequality and switch to a concrete complex Green/Laplace pairing: zeta.zeta=k^2, test h_zeta=exp(i zeta.x), keep outer and inner conormals, original p term and any enclosing-sphere/outgoing terms. Seek a genuinely independent source restriction (not merely equal two-wall moments). Write exactly which sign/growth/range statement would contradict the plane and what actual computation supports it. Main will work on the global source interface and compare your pairing. No assertion that finite dimensionality/analyticity eliminates atomic angular profiles.

## Materials and exact status
Fully read source15_DERIVATION_003_EXACT_GERM_CRITERION.md and source16_DERIVATION_003_RESONANT_CONORMAL_AND_SOURCE_RANGE.md; both AUTHOR_UNVERIFIED, must be proved internally if used. They pay the exact endpoint and identify the unpaid atom exclusion. Read source14_PROOF.md (N37 whole phase-separation candidate) to avoid mistaking its auxiliary phase-circle distance for the directional-sphere source residual; no automatic submission of that old candidate. Read source11/12 and use current native fact_search/get to locate accepted full shell controls ccec61f8b1a236b2,9777c4cd61c4e2fd and any source/symmetry fact actually used. Roles may use exact current baseline/native files as native proof readback fallback. Full original C044 N/X and C055 outer-wall analyticity sources are mapped in historical catalog; use exact complete proof if invoked, do not treat the map as a fact. No access to the live Rethlas project: imported files suffice.

## Already tried / failure guard
Earlier high Hankel modes lost their growth after the full correlated cross-wall integral: no termwise-growth shortcut. The entire-continuable real subspace A+iA is known, not a bridge. Positive finite Gram only solves source projection and does not make its residual positive. Reduced resolvent has the exact negative derivative direction, so no guessed positivity. Smooth own-wall data or an L2-input theorem do not exclude delta_d; angular direction S2 and wall phase S1 are distinct. A complete new limitation is allowed, but after it use the next explicit implementation rather than ending all N research. This is a fresh worker with no old report.
