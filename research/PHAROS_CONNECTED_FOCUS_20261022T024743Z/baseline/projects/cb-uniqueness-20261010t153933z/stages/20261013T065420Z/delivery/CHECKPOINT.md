# Stage09 B2 whole-object checkpoint


## 1. Header and fixed goal

Timestamp: 2026-10-13T08:10:03.231195+00:00
Trigger: the whole Stage09 target is natively accepted and independently byte-bound by main; final scoped closure. This is a Stage09 snapshot; it does not edit the global route board or earlier checkpoints. Stage09 T0=2026-10-13T06:54:20.2648752Z; ALL STOP=2026-10-13T08:54:20.2648752Z. Same logical thread and real successor Goal ddcd5d7a-b27f-4124-8db4-a3fe1c405f47, without reset.

Fixed PROBLEM.md, quoted verbatim:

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

## 2. Verdict and present proof skeleton

The broad fixed CB goal remains unproved. The exact Stage09 nondegenerate exposed orthogonal original-pair exclusion is established as accepted fact5c672a0e2a039ba2. Main fresh fact_get binds its whole S/P, predecessors and actual graph to the sole accepted/correct receipt and full verifier log. No second call was made.

The completed proof chain is actual two-wall finite jets -> exact leading transport -> complete finite column through n+4 -> normalized forced periodic row -> all-even-n scalar identity -> two distinct actual real origins -> contradiction to (Knew,J5+Z)!=(0,0). Every hypothesis and scalar is defined in delivery/STATEMENT.md.

## 3. Key theorems and exact status

Established inputs remain e134fee5ad2d6fa8 (precise orthogonal transport and common jets) and2c98210dc59fde04 (every-real-projection finite boundary order and actual physical phase entrance). Their fresh identity/scopes are in baseline/MAIN_DEPENDENCY_NATIVE_BINDING.json.

New established scoped theorem: fact5c672a0e2a039ba2 proves for every positive even n the actual-row identity O_n/[n(n+3)/(n+2)]=J5+Z+Knew/[2(n+1)(n+3)] and the complete original-pair exclusion from (Knew,J5+Z)!=(0,0), under the exact exposed orthogonal, nowhere-zero-twist, zero cubic-period hypotheses. No pending expected theorem remains within Stage09.

All30 earlier graph versions remain unchanged; current count31 adds only this fact. The source memory entry95d102cae3552677 retains its unverified/null-fact label even though its complete S/P is exactly the accepted payload. That label is honestly preserved; native graph/receipt is the correctness gate. No external theorem beyond the two accepted scopes is newly imported.

## 4. Authorized route board and allocation

B2 closure is the only live Stage09 route, explicitly selected by the human. Origin: the fixed prior author proof at commit a04bac7f1089b04db26615b25d0355a0743fa2b5, blob a6a2a63617c82a462483bc068c7106dfd3e2db0b; its formula is not newly discovered in Stage09. max2/38 integrated the exact whole proof. New sub37 reconstructed it independently by complex-monomial rows and direct graph substitution, froze and naturally ended. Main paid the frame/consumer interface and compared both entire bodies. The sole whole native review through max2/38 has terminated accepted. The worker is finishing its natural receipt/report boundary; no live review remains. No second author task, exposed helper restart, portfolio or retry is authorized.

General N; general X; orthogonal double degeneracy; twist zeros; other angles; general CB and SC remain unresolved and outside this stage. They are neither refuted nor newly parked by this record. Physical counterpair/root-search directions remain human-closed. Earlier global history is preserved unchanged in the root ROUTES and prior stage evidence; it is not a current allocation order.

## 5. Progress assessed against the fixed baseline

The baseline already contained the candidate formula. This stage has supplied the complete normalized forced equation with every free constant, expanded full two-wall/PDE tables, exact source and factorial interfaces, a finite-order consumer preserving the later real phase, and a fresh different implementation for all positive even n. The independent Q1 equals tau V_aux exactly; WQ0=Lcal and WQ1=S_der. Thus the density matches pointwise; the raw residuals differ only by the explicitly checked nonzero factor -(n+4)A. The two full forced equations agree after zeta=z/A.

Classification: modest but real progress in closing the existing scoped candidate as accepted fact5c672a0e2a039ba2, with fresh independent reconstruction and complete actual-field interfaces. No new mathematical mechanism or novelty is claimed. No progress toward coverage of the excluded general geometries is claimed. File count, actor activity and prospective acceptance are not the basis of this grade.

## 6. Dangerous shortcuts and limitations

The potential terms nV0a/nV0e and W_(n+3)'s wall derivative cannot be discarded; B contains -ae tau^2. The next resonant state obeys a forced equation, not a homogeneous one; its integration constant and next even harmonic function remain. A leading kernel being one-dimensional does not make the whole tower one-dimensional: real cancellation and accepted finite boundary order are needed to obtain the later physical phase. No analytic wall, convergent tower, hidden-fluid equality or material-side PDE extension is used.

The independent reader was blind to the current author proof, not to the candidate or expressly accepted basis. No OS isolation existed. Main audited22 actual tool cells and35 frozen hashes; no forbidden read was observed. Symbolic calculations are supporting evidence; the full written finite algebra is the native review object. No Lean or human expert review is claimed.

Operational exceptions remain transparent: the accidental old-TASK round37 launch was natively interrupted and is not Stage09 mathematics. The later release guard initially omitted thread-bound main from its project-name filter, then a syntax typo prevented execution; neither attempt issued a release. The corrected real actor/hash/service gate issued exactly one release. No worker status or old report was fabricated.

## 7. Missing bridges

No unresolved step remains in the exact accepted Stage09 proposition. Native acceptance and the complete main binding are in comparison/MAIN_ACCEPTANCE_BINDING_5C672.json; all23 recorded checks pass. The complete221027-byte verifier log is preserved, with its whole S/P input and terminal correct/errors[]/gaps[] verdict. This is native textual verification, not Lean or a human expert verdict.

The general goal still needs treatment of pairs without the stipulated nondegenerate exposed orthogonal loop, including nested pairs, double degeneracy, twist zeros and other intersections. No claim of nonemptiness, genericity or density was proved. These are genuine scope limits, not contradictions or new tasks.

## 8. Current plan and stopping policy

Mathematical research and model review for this stage are complete. Finish the exact version/publication index and final natural worker report, issue CLOSE_READY to ops, and end main reasoning. No repair, new author/helper, later row or next stage is authorized. Ops natively pauses the current real successor Goal and stops the owned actors/services. General CB is not marked complete.

The original hardstop08:54:20.2648752Z remains immutable, although this scoped task finishes earlier. Upload/readback and actual stop evidence are nonmodel ops work and do not delay closure. Actual process-stop and archive times are recorded separately when observed.

## 9. Parked for the operator

No additional user permission is required for this already authorized stage. Ops owns native Goal pause, scoped shutdown and immutable GitHub publication/readback; main does not duplicate its Git writes or manipulate lifecycle. The general Goal is not to be marked complete from a scoped pair-exclusion theorem. Final publication and actual stop evidence remain distinct from mathematical/native status.
