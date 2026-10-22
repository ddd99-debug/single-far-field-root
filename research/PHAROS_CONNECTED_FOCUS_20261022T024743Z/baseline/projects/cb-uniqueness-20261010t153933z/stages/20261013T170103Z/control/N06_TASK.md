# Stage11 N06 — canonical source weighted-energy test, bounded continuation

Same original Stage11/main/Goal. Original ALLSTOP2026-10-14T05:01:03.796838UTC, no reset. Main fully read natural report20261014T034907Z and N05 complete recovery Sections11–16 including11.1 and final full-E clarification. Preserve the entire N05 and interrupted sources. Write new body authors/N/round06. Zero fact_submit and zero helpers.

The completed centered-Poisson consumer evaluates the actual full return as delta², not a contradiction. Do not repeat that kernel or arbitrary-load/positive-inverse test. The specific next input to consume is the SAME g=p-e_* being Helmholtz with |g|=|p|=1 on BOTH original walls, together with your newly proved canonical phi in W1,infinity with BV derivative and complete mixed angular equation. All original regular nodal sheets and critical wall sets remain. This is a 25-minute test of the full weighted-energy route, not a demand that an unavailable sign be asserted.

Main's NEW exposed MAIN21_PHASE_RESPONSE_SPLITTING.md combines N05's uniform theta_*(rho a dx) with MAIN20 to obtain an exact phase/high-mode Q-orthogonal split, full F_H/F-F_H forcing and explicit NONZERO transverse outer derivative. Scrutinize this short derivation first; it is advice, not a fact. Correct any domain/sign/normalization issue transparently. Do not spend the turn merely endorsing it.

Concrete new calculation: for your canonical psi=g-phi(theta), derive the COMPLETE rho-weighted Dirichlet identity using Lg=0, Lrho=a+regular-sheet measure and the actual two-wall values g=p. Keep all terms from differentiating phi(theta), its BV angular second derivative, regular nodal-sheet two-sided phases and the ORIGINAL source on both walls. Psi is not assumed globally H1; use justified nodal cutoffs/weighted limits and retain any residual if needed. Compare with (a_T² phi')'=-a_T[W_g-phi W_phase+k²phi M_phase] and with the SAME actual forced response's outer cancellation. Determine whether these combined source identities supply an independent bound on the complete real inner return, or instead evaluate an explicit signed compensation. Do not substitute a favorable reference geometry, remove E, drop the transverse wall response or replace unit |p| on the walls by zero.

A genuinely derived same-direction estimate may be useful if it identifies a new controlled term, but is not an opposite source bound. Do not present a formal definition, another positive Gram or F(p)=delta² again as progress. If the calculation does not close, save the FULL identity and exactly which original coefficient/source pairing remains rather than only naming a remainder. General N/X/CB/SC remain OPEN. No physical counterpair/root/radius/donor/deformation, new measured data, source prescription, hidden-fluid assumption or account/model/Goal/Git change.

Use the accepted facts already fully read only at their exact scopes; fact_search/get before a new claim. Existing unchanged same-session proof reading may be reused by identity. Computation, only if genuinely needed, uses pharos compute DEFAULT and computation/ files; no bare mathematical scripts. No new helper or review.

Controlled absolute PHAROS_MAX_ROUNDS=7, highest actual log6+1; PHAROS_ROUND_HARD_TIMEOUT=1500. Save whole proof/partial proof, dependency/read ledger and genuine natural report by04:20UTC (earlier if ready), with absolute cutoff independently binding. Main+three authors+one checker OR verifier+rootops<=6. Your local return never closes the stage.

## Fixed PROBLEM.md verbatim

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
