# Stage10 accepted whole-object checkpoint

## 1. Header and fixed goal

Timestamp: 2026-10-13T13:53:23.648761+00:00
Trigger: native acceptance and completed single scoped task; final mathematical checkpoint before local terminal handoff. Same original main/thread and actual successor Goal.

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

The single Stage10 mathematical task is complete: native fact49bf9327e2f93d1d is accepted/correct, with empty critical_errors/gaps and no write_error. General N/X/CB/SC remain OPEN. The result is a conditional original-pair exclusion on the exact exposed orthogonal closed-loop D0 setting; no unconditional nonempty global D0 family is asserted. The content gate was completed, not used as an early-stop substitute.

The complete architecture is actual common one-sided finite jets -> the full forced first-row state -> degree n+6 bulk and both-wall compatibility -> exact descent through the previous constant -> complete all-even rational second period -> explicit finite coefficient conditions -> contradiction with two actual distinct real origins. No formal tower is promoted to an actual scattering field.

## 3. Key accepted statements and dependencies

Direct predecessor5c672a0e2a039ba2 gives O_n^(1)=n(n+3)/(n+2)[J5+Z+Knew/(2(n+1)(n+3))], the full forced periodic state and actual two-origin entrance. Its inherited predecessors are e134fee5ad2d6fa8 and2c98210dc59fde04, at their precise common-jet and finite-order scopes. All31 original fact graph hashes remain unchanged.

Accepted49bf9327e2f93d1d now proves, for ALL positive even n including2:

    Theta_n/[n(n+5)/(n+4)] = J7+B_n^(2),
    J7 = integral (w^2/tau)(f17+f27),
    DeltaTheta_n = eta O_(n+2)^(1)=0 on D0.

B2 is the explicit finite prescription in STATEMENT(1)--(7): Q0--Q4, both walls through seventh order, complete z_n(C), every derivative and all five intermediate sections. The new y remains governed by L_(n+4)y=-(n+6)h_n E_n(C). Sixth-wall load is4 integral(w^2/tau)(e f16-a f26). Every legal periodic representative change integrates to zero.

The full period times d(n)=(n+1)(n+3)(n+5) is polynomial of degree<=8. Nine even values recover its coefficients AFTER the denominator/growth/residue proof. The shifted-coefficient monotonicity test or the explicit dominance epsilon_Q J7>C_Q/105 gives at most one positive even zero. Two actual distinct origins under equality of original complete far fields contradict either test. Origin changes multiply every scalar/coefficient by the same positive factor. Relative seventh-jet freedom proves compatibility on an already admitted geometry, without claiming its existence or modifying the original pair in the contradiction.

## 4. Route board and allocation decision

The one authorized route has reached its target whole accepted result. The integration author max2/39 is finishing natural terminal evidence; independent new native sub38 froze and exited before review. One native call was issued and is now terminal. No reassignment, second call, portfolio expansion, built-in helper, n+8 continuation or next stage is authorized. The reserved rootops actor and actual model PID audits kept the total<=4.

Broader N, general X, twist-zero, other-angle, nested and residual D0 directions remain unresolved and outside this stage allocation. They are neither refuted nor abandoned. Counterpair/root-search routes remain human-closed. Revisit the unexcluded D0 remainder only upon a new human-authorized task using this exact accepted interface; absence of H2 alone is not evidence that equality can occur.

## 5. Genuine progress and carrying mechanisms

Relative to the accepted Stage09 checkpoint, this is substantial progress on the specifically authorized second-row task: a previously unpaid complete row and its constant/representative transfer are now accepted, and a finite geometry-only sufficient consumer is proved. The new content is not an identity rewrite or a count of facts. Main personally developed and audited the full constant descent, finite coefficient dominance, relative jet compatibility, pointwise and integrated cancellations, basepoint scaling, and sixth-wall interface in MAIN01--07.

The nontrivial carrying steps are full fifth-section two-wall cancellation, Laurent residue descent at n=-2 AFTER combining signed modes, and use of two actual real origins rather than formal columns. The physical entrance and complete first forced row from5c are essential; removing them destroys the consumer or the whole load. Different real-harmonic and complex-monomial implementations supply error detection but are not proof premises. Progress toward general CB remains limited by the conditional geometric hypotheses and does not settle the broad theorem.

## 6. Evidence, source scope and corrections

Final source85d149adfe82b106, statementSHA caf68b6de4c5ca541bfb8e3c2eb79c6a5e295733eba71a0c552c4bc9af4caf6e, proofSHA5b59a61b3676766475281beb86d7295cc6b81fadf47dcd5a679f344d0a8099a7, payloadSHA3b31ccce823bfb8b1ba56b893a7a4669cff820ef5489849bc3801d942af2c0ca. Whole native run20261013T133921Z_caf68b6de4c5 is terminal/correct. Native S/P trim exactly one terminal LF each; no internal changes. Main's actual graph copy and full248393-byte/5048-line log bind exactly; see ACCEPTANCE_BINDING.json. Source metadata still says unverified, transparently distinct from the real accepted fact.

Sub38's entire different-implementation proof, final scripts/outputs and28 actual tool calls were inspected;24 frozen file hashes matched. It froze before author/note exposure. This is read discipline, not OS isolation. It proved the full pointwise row and denominator; the additional integrated n=-2 cancellation/H2/geometry consumer were paid by author/main and whole native review, not falsely attributed to the helper. All mathematical compute used pharos compute default tier. The probes are local algebra only. No new external-paper premise is imported; DEPENDENCIES.md details the inherited and internally derived ingredients.

Earlier immutable author freezes, the arithmetic harness first error, stale author statuses, and actor-scan correction are preserved. Old Stage09 archive repair is separately complete; it was not a re-review. The active Goal is the genuine successor ddcd5d7a-b27f-4124-8db4-a3fe1c405f47; this stage did not create/reset it or its counters.

## 7. Exact remaining mathematical scope

No further mathematical step remains to establish the accepted Stage10 theorem. What remains outside it is whether arbitrary original CB pairs have the required exposed orthogonal nowhere-zero-twist geometry, whether a given D0 pair satisfies either H2, and how to exclude the remaining D0 sequence cases. Unconditional starting D0 geometry, genericity/density, every other angle, twist zeros and nested pairs are not established. No claim that methods for those cases are impossible is made.

Operationally, the author's actual natural terminal, final local index and independently evidenced stop/archive remain to be collected. These cannot change mathematical acceptance and are not grounds to repeat fact_submit.

## 8. Finite-stage closure and immutable controls

T0=2026-10-13T12:29:57.8941994Z; ALLSTOP=2026-10-13T15:29:57.8941994Z. All preparation counted. The authorized task is complete before the cap; this is not stopping for lack of a theorem or exhaustion of ideas. Once local terminal/index/handoff files are complete, write CLOSE_READY and cease model reasoning. Existing nonmodel watchdog then pauses the exact current Goal and stops owned actors/service, followed by prepared archive/readback. Broad Goal completion is NOT asserted. No automatic next stage, account/model switch, paid fallback or reset is allowed.

## 9. Operator handoff and publication limit

SECOND_OBSTRUCTION_DERIVED=YES; NEW_SCOPED_EXCLUSION=YES conditional; NATIVE_ACCEPTED=YES49bf9327e2f93d1d; ARCHIVE_COMPLETE remains pending actual final authenticated readback. Latest main-observed confirmed snapshot is13:22UTC;13:31 incremental transport failed after commit f6eb4f7ac207fe61d453900c225c9ff01d326cb7. Main records this and does not duplicate ops Git writes. The prepared post-stop archive inventories every unbound current-stage byte and preserves original mathematics. Exact actual Goal pause, local PID stop and provider cancellation status must be read from ops receipts; provider cancellation remains UNKNOWN absent observation. No new user permission is required.
