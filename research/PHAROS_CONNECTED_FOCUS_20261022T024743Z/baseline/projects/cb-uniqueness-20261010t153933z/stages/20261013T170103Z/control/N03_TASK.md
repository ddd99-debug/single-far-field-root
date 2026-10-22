# Stage11 native author, controlled round 3

## Fixed authority and operational boundary
This is the explicitly authorized Stage11 only. Fully read the stage materials/task_packet/TASK.md, MATH_TARGETS.md, SOURCES.md and USER_START_INSTRUCTION.md; they supersede old schedules/stop gates. T0=2026-10-13T17:01:03.796838Z, ALL research/revision/model review/report STOP=2026-10-14T05:01:03.796838Z, no reset/next stage. Same original main/thread/current Goal; do not create/alter Goal or models/account. Current stage root is ../../stages/20261013T170103Z from your worker home. All physical constraints below remain.

Six actors total includes rootops always1. Main plus three authors uses5, sixth reserved checker OR verifier. ZERO fact_submit authorization until main writes an exact-object release in stage control; no hidden helper, no grandchildren, no pharos sub by authors. ONE inflight globally. No global swarm start. This bounded continuation has PHAROS_MAX_ROUNDS=3 and timeout5400 seconds; save partial complete mathematics early and finish a genuine timestamped natural report. Local completion/round cap is NOT stage closure: main reads report and assigns next controlled question. Check control/AUTHOR_FOLLOWUP_N.md at safe mathematical boundaries; source advice is not a fact. Keep a first formula and precise gap within45min, no waiting for a perfect theorem.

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
Write complete DERIVATION.md (or whole STATEMENT/PROOF when mature), FIRST_FORMULA.md, DEPENDENCIES.md, READ_LOG.md, STATUS.json, NEXT_GAP.md and natural timestamped worker_report in your own native report directory. All mathematical bodies go in matching stage authors/N/round03/. Classify NEW_IDENTITY/NECESSARY_CONSTRAINT/SAME_DIRECTION_ESTIMATE/SCOPED_PAIR_EXCLUSION/general candidate separately from native status. Include original-pair=>new restriction=>desired conflict with exact first unpaid arrow. Do not merely name a space/matrix, report liveness, or repeat the endpoint. Save useful failed calculations and complete lower/source terms. A coherent intermediate whole lemma may later receive ONE whole review, not fragments or duplicate fact counts.


## Actual return and method decision

Main has fully read worker_report/stage11n/20261013T184550Z.md, all round02 DERIVATION Sections1--9 and ORIGINAL_SOURCE_PROBE. Both the adjoint quotient and resonant-complement automatic consumers now have explicit complete terms defeating their proposed sign argument. This is useful method clarification but no progress on the decisive original-source exclusion. Do not rederive the same phase-current source or positive gap as another candidate. The general N route remains open, and its protected seat continues through23:01:03UTC.

## Controlled round03: actual common-input source constraints

Work on the SAME original strict nested pair, fixed k,d, coefficient-one p, full shell eigenspace, q/r, actual own fluids and all resonances. No new observation, physical counterpair, parameter/root search or wall deformation. Two connected parts below share the actual common incident space; distinguish the scoped count from the nonsymmetric source task.

Your closing ADVICE_CHECK.md already reconstructed main09/10 completely at the nested scope. Main has read it in full. Reuse that completed reading rather than repeat a20min advice audit. Preserve its exact full-kernel proof and scope in the new source-interface ledger; no ceremonial resubmission or expansion into many symmetry examples. A02 MAIN09_10_RECONSTRUCTION.md independently supplies the A necessary-filtration consumer as exposed author mathematics, not an accepted premise. For nonsymmetric original input these counts give only the old m>=2.

Then attack a genuinely different nonsymmetric original-source interface through the COMPLETE angular operators of accepted2abf707933a28273. Read its carrying full proof/definitions and actual-source kernel statements before use. Let F_± be the full mathematical far-field operators (not new measured data), Delta=F_- -F_+, and F=F_+delta_d=F_-delta_d the original common full column. Main08 supplies the elementary exact identity

    Delta F=[F_-,F_+]delta_d.

The concrete target is whether the ORIGINAL two-wall source/kernel constraint yields a useful independent restriction on this complete commutator column, or on a precisely defined repeated source response. Do not assume commutation, finite-dimensional invariance, or F in kerDelta. In accepted notation Delta=T B T*, q_d=T*delta_d, B q_d=0; the explicit pending source is B(T*F), not Bq_d again. Read A02 COMMUTATOR_DEBT.md, which ALREADY gives the exact full new sources q_j[F]=-(16pi²/k)(partial_nu-Lambda_j)(Im S_j)q_j and complete angular difference. Do not rederive that file as your main result. Exploit strict N and its separated two-wall transfer in the next comparison: with P mapping inner outgoing Dirichlet data to the actual outer trace, the complete residual is c_a=a|Gamma+ -P(a|Gamma-). For a=H_F, compare incoming and outgoing transfers and then use the full accepted2abf factor B and source q_d. Pay a new cancellation, sign or finite-shell relation for this ACTUAL correlated source, with every source/resonant term retained. Keep the real-frequency full kernels and the actual source-sensitive exceptional space; the already disproved automatic coercive projection does not return under another name.

A useful concrete start to check, rather than import as fact: H F=-(16pi²/k)(Im S_j)q_j, with H the full sphere Herglotz map and S_j the outgoing single layer. This follows by inserting the actual complete far-field source F(omega)=-int exp(-ik omega.y)q_j(y). Its boundary value is known, but the response to it requires the full new source q_j[H F]; do not replace that source by q_j or a differentiated old trace. Pay that response or locate the exact additional opposite-direction/incoming term. Compare the exact time-reversed common incident alpha_sharp=delta_-d-i k/(8pi²)bar F(-.) with this different regular density F. They are not the same input.

The intended original-pair chain is original matching plane -> complete actual-source restriction on the commutator/response -> a conflict with a fixed-source or finite-shell condition. If the first calculation only returns an equivalent endpoint, explicitly identify why and use the remaining bounded time to test the particular retained source term, not to declare a bridge or quit all N work. A scoped complete result may be useful; no symmetry-only count is claimed to settle general N. Do not use unaccepted A or main notes as established predecessors; reconstruct any used step.

## Evidence and bounds

Save FIRST_FORMULA early, complete DERIVATION and any whole source-count theorem separately, DEPENDENCIES, READ_LOG, STATUS, NEXT_GAP and a real timestamped natural report in authors/N/round03. Main will compare with A's actual source work at19:01 and continue within the same stage. All new mathematics remains AUTHOR_UNVERIFIED unless later submitted by an explicit exact-object release. Zero fact_submit authority now; A owns the sole next native call. No helper/descendant/model/account/Goal/Git change. PHAROS_MAX_ROUNDS is absolute3; timeout bounded5400 seconds, immutable ALLSTOP2026-10-14T05:01:03.796838UTC. Mathematical computation only pharos compute DEFAULT when genuinely needed, exact input/output in computation with public index.
