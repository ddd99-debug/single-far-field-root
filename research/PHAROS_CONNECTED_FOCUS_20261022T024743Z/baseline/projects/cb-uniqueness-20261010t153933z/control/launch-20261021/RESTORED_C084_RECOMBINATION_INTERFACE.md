**C084-R3 完整重组机制恢复与 CB 接口｜2026-10-21｜sub58｜ADVICE_ONLY**

已全文恢复 R034/R035，并找到直接绑定它们的 **C084 原 fresh correct**，不是仅凭 T030 的转述或作者标题判断状态。恢复的正面内容是：由一对既有同数据实际障碍，按完整 filled 分量产生全部合法选择，并约化到保留物理背景的单活动分量问题。对当前 e069 的不同 CB 原对，此操作只有两个原端点；这说明适用后的自由度已用尽，不是否定旧机制。

固定原 \(k,d,p=e^{ikd\cdot x}\)、系数一及完整复远场。C084 要求有界、光滑一侧完整壁、各自外域连通及实际 sound-soft 场；不要求材料或边界连通、嵌套、有限交集分解、横截性、非共振。令 \(E\) 为共同无界流体，\(K=\mathbb R^3\setminus E=\coprod_{\alpha=1}^N K_\alpha\)。原稿证明 \(N<\infty\)、各块正距分离；完整原材料分量和每个原 hidden 域 \(H\) 的闭包各归属唯一一块。选择
\[
D_\sigma=\bigcup_\alpha D_{\sigma_\alpha,\alpha},\qquad
D_{j,\alpha}=D_j\cap K_\alpha,\quad \sigma_\alpha\in\{1,2\}.
\]
若恰有 \(m\) 块的两种材料不同，得到**恰好 \(2^m\) 个不同实际同数据障碍**，保证光滑及外域连通，不保证一般输入下材料、整边界连通。至少一个原障碍非空时，所有选择都非空；否则会得到空障碍的零散射，再迫使原非空壁上的 \(p\) 为零。没有先构造第一对的存在结论。

其物理支付是完整的。取闭包互不相交的光滑包络 \(B_\alpha\supset K_\alpha\)，整张人工边界在 \(E\)。在开覆盖 \(E,\ B_\alpha\cap G_{\sigma_\alpha}\) 上分别用共同场和选中的原实际场；所有重叠都在已知相等的 \(E\)，故值及全部导数一致。沿选中原外域的路径首次离开 \(B_\alpha\) 即到 \(E\)，支付新外域连通；原整壁、法向源、单位入射及出射尾全部继承。这已支付所造场的单值粘合，无须另假设 monodromy 消失。每个原 \(H\) 整块保留，使用同一选中 \(U_j\)，没有在其内部插入新墙或独立换场。

选一活动块 \(\alpha\)，比较 \(D_1\) 与
\[
D^{(\alpha)}=D_{2,\alpha}\cup C_\alpha,\qquad
C_\alpha=\bigcup_{\beta\ne\alpha}D_{1,\beta}.
\]
其他块统一采用原 \(D_1\) 的完整材料；\(C_\alpha\) 在两成员中都真实保留。新 filled union 恰为 \(K_\alpha\cup\overline{C_\alpha}\)，只有一活动块。块内共同材料也不删除。故**一般类的唯一性等价于带任意真实共同背景的单活动块唯一性**，不是孤立块在自由平面波下的唯一性。

令 \(W_j\) 为自身零延拓，\(q_j=\partial_{\nu_j}U_j\)，法向从材料指向流体，\(L=\Delta+k^2\)。取 \(\eta_\alpha\in C_c^\infty(B_\alpha)\) 在 \(K_\alpha\) 邻域为一。原稿的紧支撑 Lipschitz 差场及完整源式为
\[
w_\alpha=\eta_\alpha(W_2-W_1),\quad
Lw_\alpha=q_2\,dS_{\Gamma_2\cap K_\alpha}
-q_1\,dS_{\Gamma_1\cap K_\alpha},\qquad
W_\sigma=W_1+\sum_{\sigma_\alpha=2}w_\alpha .
\]
\(\eta_\alpha\) 的变化区在 \(E\)，差场及其导数为零，因而没有体交换子或人工面源。两项均取完整原壁分量。活动块上 \(w_\alpha,Lw_\alpha\) 都非零，仍对每个 entire Helmholtz 测试有 \(\langle Lw_\alpha,v\rangle=0\)。这是实际紧差场的精确分解，不是删源或将它变成无源本征场。在所属 \(K_\alpha\) 内，它在共同材料为零，在 \(D_1\cap G_2\) 为 \(U_2\)，在 \(D_2\cap G_1\) 为 \(-U_1\)，在原 \(H\) 为 \(U_2-U_1\)；块外为零；hidden 的值和同向导数均保留。

当前 [e069ec44db95bf21](../../fact_graph/facts/e069ec44db95bf21.md) 已给 \(D_1\cap D_2\ne\varnothing\)。对假设不同的 CB 原对，两原材料连通，故其闭包并连通；每个补入的 hidden 闭包附着其上，遂 **\(K\) 只有一块，\(m=1\)**。于是 \(w_1=-V\)，其中 \(V=W_1-W_2\)，仍是原完整源
\[
LV=q_1\,dS_{\Gamma_1}-q_2\,dS_{\Gamma_2}.
\]
没有另一块可作为可分离背景 \(C_\alpha\)；但共同材料 \(D_1\cap D_2\) 仍在，不能删除。T030/A003、B008 早已从“连通材料＋非空选择”取得单 \(K\)，无需完整边界连通。完整边界连通另在 T030 中支付整壁传播、\(\Gamma_1\cup\Gamma_2\subset\operatorname{supp}V\)、支撑连通及实标量零交换子刚性；这些不等于 \(K=\operatorname{supp}V\)，也不给内部切割的许可。

对新 X 重叠图，所有 hidden 边都在同一 \(K\) 内，C084 只允许整块选 \(U_1\) 或 \(U_2\)，不能逐边选。它没有令 \(\Delta_H=(U_1-U_2)|_H\) 消失；\(2^m\) 数的是障碍，不是解析延拓分支。e069 的暴露全圈邻域粘合仍有效，向 hidden 传播相等或支付新的全路径延拓仍需新输入。即使补齐全部 hidden 相等，也先只得到 \(G_1\cup G_2\) 上的场，共同材料仍未延拓。因此本次没有新的 X 排除增量；已明确恢复的接口是“完整实际场—完整源—合法交换”，而非又一个有限阶条件。

C093—C095 与之应这样比较：其终端 \(D_1=A\cup C,D_2=B\cup C\)，\(\overline A\Subset B\)，共同远环面 \(C\) 全部保留。中央 \(\overline B\) 是唯一活动块，远环面各为不活动块，故 C084 对该终端也只给原两个端点。C093 的作用则是通过一般局部解析输入双壁逆、有限真实远源实现、联合紧尾/度数闭合，支付第一对的物理自洽。R019 的场为
\[
g=p+\mathcal R_C[p+w^{\rm out}],\qquad
U=p+w^{\rm out}+\mathcal R_C[p+w^{\rm out}],
\]
此处 \(\mathcal R_C[f]\) 是整组远材料上迹为 \(-f\) 的实际出射修正。**中央出射修正 \(w^{\rm out}\) 与 C084 的紧差场 \(w_\alpha\) 不是同一对象。** 共同远壁的两实际法向源相同，故相对源抵消；其各自真实源及对中央 \(g\) 的返回仍保留；中央密度不能解释成孤立 \(A/B\) 对自由 \(p\) 的密度。

因此，候选“全部 entire 矩为零就无相对源”“同一单位平面下背景自洽不可能”等普适断言，必须保留上述历史反检验。要用于 CB，须明确材料及完整边界连通在哪一步提供新的排除条件。当前真正未付的是**单 \(K\) 内完整实际源与全部 hidden Cauchy 数据的额外相容性限制**；C084 已支付重组，C093—C095 已支付其原分离材料范围的自洽机制，均不能因本次没有新 fact 而降格为失败。

---

**原来源与审查绑定（不计正文）**

全部历史读取限定于本项目镜像 `materials/rethlas-history-20261021/repository.git` 的固定提交 `5afeef3da02a27edf671e3b35f90083fd504ec03`。下称历史根 `research/SPRINT-10D-20260905/A01/independent_relay_001/` 为 \(R\)。

**恢复原件。** [SOURCE_MAP](../../materials/task_packet/SOURCE_MAP.json) R034/R035；指定路径为 \(R\) 下 `continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C084_R3_{PROOF,STATEMENT}.md`。本次读完证明 **135 行／24570 字节**、陈述 **35 行／5555 字节**；证明 Lemmas 1–7 及末尾范围均读。最初合并显示截断后，补读 55–110、111–135；没有把首段或截断输出当全文。原路径及两组 by-id 别名哈希均实际重算一致：

| 原件 | SHA256 |
|---|---|
| [PROOF / R034](../../materials/by-id/R034.md) | `b6f872f68bcd01a0e5a6ce881bc9a15778786ec68cedd71d7d81b979dfc12667` |
| [STATEMENT / R035](../../materials/by-id/R035.md) | `15c035e5eed6c9981aef0d977ac2ccfc61448c3fea51b99e0bfcfcdb63c4202d` |

旧 [X_HISTORY_AUDIT](X_HISTORY_AUDIT.md) 末尾的“当时路径不存在、未读”是历史读取边界；本报告补足它，不改写其旧记录。

**C084 直接原审查已找到。** 全文读 \(R\) 下 `continuation_084/phase078/resp1_structured.json`、`REQ1_RETURN_BINDING.json` 和上级 `ROOT_ARCHIVE_BINDING.json`。真实请求 2026-09-26 11:04:02.797 UTC，返回 11:12:53.584 UTC；`verdict=correct`，critical_errors/gaps 均空，范围明确含 **Part II(1–5)**。返回摘要逐项覆盖 filled 几何、真实粘合、连通/非空、单活动约化、完整源及矩式。原作者“no independent verifier has been called by this author”标题被原样嵌入已返回陈述，不能拿它覆盖最终审查状态。

本次读取聚合稿绑定导言及模块边界；实际提取 `SUBMITTED_PROOF_REQ1.md` **180–314 行**，SHA256 与 R034 完全相同；提取 `SUBMITTED_STATEMENT_REQ1.md` **31–65 行**，与 R035 完全相同。这支付了“接受的是不是此次 v2”的字节接口。以下也实际重算并与绑定一致：

| C084/phase078 对象 | SHA256 |
|---|---|
| 聚合 S，10054 字节 | `8ba8f01d0841bc2374f0e94298e82cd54d7b2733d0de25fcaffeb484c254882e` |
| 聚合 P，87762 字节 | `370428f00c154a295a1dec410c5f60f766768982c1e081c28d5fff967daae93b` |
| structured return | `1a3bf990ae55497d259ae7e916847241448197b03d7a6647098797fd51b97f49` |

原返回仅 echo statement，**没有 proof echo**；proof 由冻结请求绑定。未声称本轮重审聚合稿其余 Part I/III、全部基础或服务内部评审。

**T030 的实际采用范围。** 全文读 \(R\) 下 `continuation_125/CB_NEXT_03/topology_T030/` 的 `candidate002/STATEMENT.md`、`candidate002/PROOF.md`、`CLAIM_DEPENDENCIES.md`、`REVIEW_COVERAGE.md`；全文读 `authors/A/003_C084_CB_SCOPE_RECONSTRUCTION.md`、`authors/B/008_SOURCE_SEPARATION_VERSUS_C084_RECOMBINATION.md`。后两份保持 AUTHOR_RESEARCH 身份。R1/R2 `reviews/*/INITIAL_REPORT.md` 本次定向读开头、结论范围、prior 对照和尾部限制；两份中部的截断输出不计完整重读。

两原独立非作者审查支持 candidate002 的四项条件结论；R1 的 PROVED 与 R2 的 CHECKPOINT 分别是限定数学判断/阶段状态，均非 fresh-service 返回。覆盖记录明确 **NOT_SUBMITTED，0 issued/returned/pending**。该包把 C084/C088 作为前件比较，唯一非平凡完整导入模块为 C033；两审查明确“读完整历史稿不等于一揽子重新接受”。其 C084 对照恰是完整源 cutoff、非空选择及连通材料下单 \(K\)；没有接受 CB 内部重组、支撑正宽或源范围定理。本次 C084 原 fresh 的认定来自上面的直接链，不借 T030 转授。

**本轮其余真实读取范围**

| 来源 | 实际覆盖及用途 |
|---|---|
| `PROBLEM.md`、`expert_guidance/GUIDANCE.md`；`OPERATOR.md` 当前授权与偏好 | 固定 UNIQUENESS_ONLY；不采用旧阶段时钟或运行指令。历史包 README、USER_CONTEXT、history START_HERE 全文；没有访问其他项目。 |
| native `e069ec44db95bf21` | `fact_get(with_proof=false)` 完整原生陈述；本地事实正文与 proof §§0–9 分段覆盖，尤其材料交叠、完整边界及 hidden 限界。未新提交或改事实。 |
| \(R\) 下 `continuation_084/RESULT.md` | 全文；定位原审查链、v2 修订和“有源活动块不推出旋转零腔”的准确范围，随后实际读回原绑定。 |
| 历史保全包 `counterexample-evidence/C093_SUBMITTED_STATEMENT_REQ1.md`、`by-id/R014.md` | 两份全文；原终端材料形状、三段正面机制、原 fresh 范围。未把原 S 的 pending 标题当最终状态。 |
| 同包 `by-id/R019.md` | 本轮定向读 Module II §5–7（1635–1656 行）、Module IV §2–4（1960–2028 行）及末尾整合结语（2040–2044 行）；不声称本轮重读全部 2044 行。模块内旧 conditional 字样须连同最后整合结论理解。 |
| `by-id/R018.md`、`R020.md`；既有 [正面复用卡](C093_C095_POSITIVE_REUSE.md) | 定向核对修订状态、完整 Leibniz 输入域及原审查/修订边界；不重新认证 C093—C095 或执行旧程序。完整历史审查链沿用该既有复用卡的明确读取记录。 |
| `X_HISTORY_AUDIT.md`、`X_OVERLAP_MONODROMY_INTERFACE.md` | 前者定向核对缺文件记录，后者对照图接口；不重复 sub57 的一般 X 架构任务。 |

本助手仅写本文件。没有新 physical pair、actor、fact_submit、数学计算、私有记忆访问、共享控制/GM/ROUTES/Goal 修改或外部发布。以上新增接口综合为 advice；主代理可据此补 history ACK 与共享研究记录，若将旧结论用于新承重证明，再针对准确调用做必要 gate。
