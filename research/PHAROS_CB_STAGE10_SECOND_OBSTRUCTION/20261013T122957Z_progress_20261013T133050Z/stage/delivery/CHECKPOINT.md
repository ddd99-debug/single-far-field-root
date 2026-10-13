# Stage10 second-obstruction checkpoint

## 1. Header and fixed goal

Timestamp: 2026-10-13T13:24:34.328255+00:00
Trigger: new authorized stage and substantive next-row/finite-consumer architecture, before native review. Same original main/thread and successor Goal ddcd5d7a-b27f-4124-8db4-a3fe1c405f47; no reset. T0=2026-10-13T12:29:57.8941994Z, ALLSTOP=2026-10-13T15:29:57.8941994Z.

Fixed PROBLEM.md quoted verbatim:

> # PHAROS_CB_UNIQUENESS_01 固定目标
> 
> 
> 固定任意给定的 $k>0$ 和 $d\in\mathbb S^2$，二者在选取两障碍之前确定。唯一入射为
> $$
> p(x)=e^{ikd\cdot x},
> $$
> 系数严格为 $1$。
> 
> 每个障碍 $D\subset\mathbb R^3$ 是非空有界开集，具有光滑一侧嵌入的完整 $C^\infty$ 边界 $\Gamma_D$，自身完整外域
> $$
> G_D=\mathbb R^3\setminus\overline D
> $$
> 连通。CB 另要求材料路径连通、整个边界连通，允许柄及一般满足上述条件的嵌入；不能额外假定它是球、handlebody、凸体、星形体、解析壁或无共振体。
> 
> 令 $U_D=p+s_D$，满足
> $$
> (\Delta+k^2)U_D=0\quad\text{于完整 }G_D,\qquad
> U_D|_{\Gamma_D}=0,
> $$
> 且 $s_D$ 为出射散射场。统一采用 FF4：
> $$
> s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
> $$
> 
> **主目标：对全部这样的 CB 对，**
> $$
> F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\quad
> \forall\theta\in\mathbb S^2
> \quad\Longrightarrow\quad D_1=D_2.
> $$
> 
> SC 保留为推论目标：材料路径连通且 $\pi_1(D)=0$，自身外域仍连通。在本光滑嵌入类中，用 C096 的实际拓扑证明落实 SC $\subset$ CB；不能用 $H_1=0$ 代替单连通。一般 CB 定理覆盖 SC，但 SC 特例不覆盖一般 CB。
> 
> 不得新增入射方向、频率、近场或 Cauchy 测量。证明中可对已知场施加微分算子或使用数学测试函数；它们不构成额外物理入射数据。不得从一个入射列取得未给出的入射角导数或完整 Green 核。
> 
> 
> ## 操作者持续约束（执行包原文）
> 
> 
> 你在用户已经安装的 Pharos 环境中执行本文件。用户的方向原话是：
> 
> > 现在在攻克猜想的连通边界版本，并且我希望直接尝试证明它的正确性而不是找反例。
> 
> 最新归档进一步明确：
> 
> > DECISION.json 已登记 SWITCH_TO_UNIQUENESS。后续只推荐一般 CB 唯一性证明，不再补开构造试验。
> 
> 只有操作者明确要求“读取并执行本文件”时，才开始下面的一个有限研究阶段。届时，按该执行请求及当前会话判断已有授权，不为已具体给出的同一目标反复索取通用确认。仅收到链接、阅读请求或文件上传不算启动命令。
> 
> 本轮活动方向固定为 **UNIQUENESS_ONLY**。这约束 main、worker、helper、reviewer，以及 worker 完成 TASK 后的自主工作：
> 
> - 推进一般 CB 的正向证明；允许发现候选引理错误、证明循环或缺少假设，并据此修正路线。
> - 原固定族、二阶匹配、新半径、新模态、新供体、环面/材料管改造、近根搜寻和以目标反例为交付物的路线均由操作者关闭。在 `ROUTES.md` 中记为 `human-closed` 并引用本节；不得因空闲、任务结束、Goal 恢复、默认技能建议或某条证明路线失败而重开。
> - 对候选引理作最小逻辑反检验属于证明审查；不得扩展为新的物理反例构造项目。选择证明方向不等于预先认定命题成立。
> - 保留固定单位平面波、完整散射响应、全部原壁、全部真实流体分支和全部共振内核。不得把有限模态、辅助入射或自由指定密度当作原问题。
> - 本轮运行写入明确归属的 Pharos 项目目录；Git 归档只向新建的本轮研究目录和独立分支写结果；C064、原分叉及其 index、旧作者分支、`control/**`、canonical、PR91 和不属于本轮的 Goal 均保持原状态。不得 merge、强推或自动开启下一阶段；不得发送 issue/PR 评论、邮件、Slack 或联系专家。
> - 用户明确升级到 Pharos。因此旧 RH 工作流只作为历史，不伪造 `RH_MODE`、旧 Rethlas UUID 或不存在的 Pharos API。结果写 `execution_backend: PHAROS`，另记实际安装版本和真实调用证据。
> 
> 
> ## 固定来源
> 
> 完整执行细则：materials/task_packet/TASK.md；先读 RESEARCH_REVIEW.md 和 SOURCE_MAP.json。数学输入固定为 5afeef3da02a27edf671e3b35f90083fd504ec03，任务包固定为 3cef8efa54115b3bfcade59d865b98e7bcd4f0f9。材料索引：materials/INDEX.md；哈希与原始路径：materials/INPUT_MANIFEST.json。

## 2. Verdict and current proof architecture

The fixed general CB goal remains unproved. General N/X/CB/SC are OPEN. The new user-authorized Stage10 addresses only D0={psi(L)=Knew=J5+Z=0} in the previously accepted exposed orthogonal closed-loop, nowhere-zero-twist setting. The current whole second-obstruction candidate is derived by the author but UNVERIFIED. No new native fact or physical nonempty D0 family is asserted.

The architecture is actual common one-sided jets -> full inhomogeneous first-row state -> complete n+6 PDE and both-wall residual -> descent of its period through the previous free constant -> a rational sequence with a finite coefficient criterion -> contradiction with two distinct actual real origins. Main01--07 pay normalization, the finite consumer, denominator audits, basepoint scaling, and sixth-wall interface. Full whole-object comparison and native review remain.

## 3. Key theorems, established and expected

Established5c672a0e2a039ba2: in its exact original-pair exposed orthogonal geometry, for all positive even n, O_n/[n(n+3)/(n+2)]=J5+Z+Knew/[2(n+1)(n+3)]. It retains all forced constants and proves two distinct actual real origins; hence nondegeneracy excludes equal complete far fields. Its direct predecessors are e134fee5ad2d6fa8 (exact transport/common finite jets) and2c98210dc59fde04 (finite boundary order and actual real phase entrance). Main's fresh exact native/graph binding is baseline/MAIN_BINDING.json; all31 entry objects unchanged.

Expected new whole theorem: for every positive even n on D0, the complete normalized second period is Theta_n/[n(n+5)/(n+4)]=J7+B2_n. B2 is a fixed finite prescription using Q0--Q4, explicit wall-binomial sums, five complete corrections and the full periodic primitive. Changing C by eta gives exactly eta O_(n+2), hence no period change. The proposed sharper denominator is(n+1)(n+3)(n+5) and polynomial degree bound8, not a generic degree claim. Two explicit finite H2 conditions are printed in author/STATEMENT.md: shifted-coefficient monotonicity, or epsilon_Q J7>C_Q/105 with coefficients of the complete lower polynomial. Either yields a scoped original-pair exclusion; none excludes unrestricted D0.

The C1-small seventh-jet perturbation is a relative compatibility lemma on an already admissible geometry, not a construction of an equal-data pair or proof of global D0 nonemptiness. Every new statement in this paragraph remains AUTHOR_UNVERIFIED until a real native receipt binds the whole payload.

## 4. Route board and allocation

# Stage10 scoped route board

Only live route: complete second periodic obstruction on D0 in the accepted exposed orthogonal original-pair setting. Source: human fixedTASK f6b6bb340ab6994e54991c70ac205b3e89e85e01 and accepted5c672a0e2a039ba2. It is genuinely the next finite row, not a repeated first obstruction.

Mechanism: actual finite common jets -> full forced lower state -> C-descending degree n+6 period -> rational all-even formula -> finite coefficient H2 -> contradiction with two actual distinct origins. Main01 pays the C/physical interface; author real-harmonic row and new sub38 complex monomial reconstruction are being compared. Main03's bounded rational form makes an explicit finite H2 executable. Main04 supplies a coefficient dominance criterion and relative seventh-jet compatibility, with actual nonempty D0 geometry still unproved.

State at13:25UTC: AUTHOR_UNVERIFIED, no new native call. The complete real/complex finite rows have both been drafted. The author additionally derives pointwise n+4-pole cancellation and integrated n+2-pole cancellation, leaving d_odd=(n+1)(n+3)(n+5) and degree<=8; main has checked the carrying algebra and its scope, while the full independent comparison is still pending freeze. A finite coefficient-dominance H2 and a monotonicity H2 are explicit; relative seventh-jet compatibility does not assert an existing global D0 family. Continue the exact author/helper assignments. Revisit implementation if independent normalization/low-n/denominator checks expose a defect; repair the same object rather than reopen out-of-scope routes. Freeze a whole mature object no later than14:34:57UTC; review only with actor slot/time available.

General N, general X, CB, SC remain OPEN. Twist-zero, nonorthogonal and other double-degenerate mechanisms are not resolved. They are not current allocations. Counterpair/root-search directions remain human-closed. No inference that all alternative methods are exhausted.


## 5. Progress relative to the prior accepted checkpoint

The previous Stage09 checkpoint closed only the first obstruction and explicitly left D0 open. Its exact acceptance is inherited unchanged; Stage09 archive repair is now separately complete. Stage10 has produced a complete next-row finite scalar formula, independent complex-monomial reconstruction, precise previous-constant descent, and finite geometry-only sufficient conditions. These are statements and calculations, not a fact-count or process-activity metric.

Classification: modest but real progress in reducing the D0 frontier to an explicit all-even second-row criterion; native correctness and exact whole comparison remain unpaid. No progress in covering all general N/X/CB/SC cases is claimed. Changing authority from Stage09 to Stage10 was a human instruction, not mathematical progress by itself. The deadline is unchanged and the broader route portfolio is neither abandoned nor automatically reopened.

## 6. Dangerous shortcuts and operational lessons

Do not discard z_n or its homogeneous constant; only its complete propagated period is constant-independent on D0. Do not delete W_(n+5), the sixth/seventh wall terms, potential terms, zero/negative signed harmonics, coincident n2 monomials, or derivatives of the full coefficients. Seventh entry is a SUM; sixth entry is4(e f16-a f26). A finite-n test does not prove a rational identity; the denominator/growth proof must precede interpolation. The optional n=-2 residue is algebraic continuation of coefficient formulas, never a negative physical origin. Do not mix105 with coefficients computed using another denominator.

No field equality is assumed in hidden fluid and no material-side PDE extension or analytic wall is introduced. Relative seventh-jet compatibility must not replace the original given pair in the exclusion argument. Advice/source labels do not become facts. Helper independence is read discipline, not OS isolation. The first actor scan's false shell match was corrected before dispatch and is transparently preserved; actual worker assignment/hash readback succeeded before targeted round39 start. No old queue, built-in helper, status edit or repeated accepted-fact submission occurred.

## 7. Exact remaining bridges

Finish a self-contained whole author S/P, including the finite arrays and pole-cancellation proofs, and correct the small statement-definition issues recorded in AUTHOR_FOLLOWUP. Freeze the independent full proof/scripts/output/exposure record and compare the same normalized whole row, including n2 and current y transport. Confirm the finite H2 consumer and relative geometry proof at their actual scope. Only then release one whole native call with the actual fourth model slot free; retain every rejection/error if it occurs and allow at most one precise whole repair. No separate small-lemma submissions.

Outside this stage, the broad goal still needs all pairs not covered by the conditional orthogonal criteria, including nested pairs, twist zeros, other angles and the remaining D0 cases. These are unresolved scopes, not refuted methods or new author assignments.

## 8. Current plan and immutable limits

Main continues substantive mathematics and exposed comparison while max2/39 finishes the integration and fresh sub38 finishes its different implementation. No portfolio refill is authorized. The70-minute formula decision is13:39:57UTC; mature whole freeze by14:34:57UTC; after15:04:57UTC no new long review. Any new native call currently needs at least1830 seconds before the absolute15:29:57.8941994UTC stop. Stop all model research/revision/review at that endpoint regardless of theorem, review or upload. Quota/native hard limit/user stop can end earlier. If the entire scoped task completes sooner, prepare CLOSE_READY and cease reasoning; do not consume time for quota or launch a next stage.

## 9. Parked for the operator

No new permission is needed. Ops owns immutable branch publication/readback and the exact current Goal pause/scoped lifecycle stop. Main preserves complete source/proof/acceptance/index records and does not duplicate Git writes. Native acceptance, SECOND_OBSTRUCTION_DERIVED, NEW_SCOPED_EXCLUSION and ARCHIVE_COMPLETE are separate statuses. The broad Goal must not be marked complete for a conditional local result. No account/model/Goal/counter changes or automatic subsequent stage are authorized.
