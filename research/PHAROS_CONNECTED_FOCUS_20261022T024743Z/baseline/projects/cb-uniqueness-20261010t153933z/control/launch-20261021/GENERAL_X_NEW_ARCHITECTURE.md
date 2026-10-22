**一般 X 的下一分解：完整有界谱源像与恒模松弛｜2026-10-21｜sub57｜ADVICE_ONLY**

本轮只保留一个试探架构，不凑第二条。尚无成熟的一般 X 排除命题；下面的新有限信息问题，是检查**完整谱源像的恒模正半定松弛**是否有独立分离力。其存在性、迹域及消费者均待 worker 核验，不是新 fact，也不建议把“普遍找到分离矩阵”直接作为长期任务。

**已解入口与保留范围。** 对每个预先固定的 $k>0,d\in S^2$，考虑原 PROBLEM 的不同 CB 对及同一单位 $p$。e069 已完整支付 N/X 二择；X_HISTORY 中“尚缺原生整体入口”的旧状态已过时。97a 支付每个互素 $0<p_0<q$、每个实际起源的完整首行、强迫和两相过滤；没有全起源核上界。[1]

三扇区 flat 诊断已经完整；两个实际单值场不支付全路径或有限分支，hidden 差值也未消失。P=0 周期式不是开片 Cauchy 关系；普通 Green 有限部为零，奇异对偶保留 forcing；低态 flat 不能借全场 doubling 获得上界。这些失败不再包装为探针。[2] 本架构不使用局部延拓、共同对称或增加共振阶数。

**改用已有的全局有限空间。** 写
\[
 O_j=G_j\setminus\overline E,\qquad
 \mathcal E_j=\ker(-\Delta_{D,O_j}-k^2).
\]
4cd51 第1项已给每个非空 $O_j$ 上的实际 $u_j=U_j|_{O_j}\in\mathcal E_j$，以及整个变分本征空间的有限维性；不要求 hidden 有限或全局 $H^2$。X 使两侧均非空。这是旧事实复用，不是新有限维定理。hidden 上的 $u_1,u_2$ 分别保留，绝不相等化。[3]

拟核的源接口如下。令 $\Sigma=\partial E$，$A_j=(\Gamma_j\cap\Sigma)\setminus T$，法向指向 E。不同 CB 对无暴露共壁，故 $\Sigma$ 的面由 $A_1,A_2$ 覆盖。对**全部** $e=(e_1,e_2)\in\mathcal E_1\oplus\mathcal E_2$，拟定义
\[
 r_e|_{A_1}=\partial_{\nu_1}e_2,\qquad
 r_e|_{A_2}=\partial_{\nu_2}e_1,\qquad
 g_e=\mathcal S_\Sigma^+r_e.
 \tag{1}
\]
任取球 $B\Subset D_1\cap D_2$。对实际 $e=u$，这些面源是共同外场的完整 conormal，Green 表示应给 $g_u=p$ 于 B。对任意本征态，(1) 的整面弱迹、edge 延拓及源像核须先支付；不得只给光滑实际向量定义，再称已覆盖全谱。局部 $O_j$ 楔角为 $\pi-\alpha$，这是核查迹域的入口，不在本文冒认一般角域正则性定理。源像若有精确零核，须记明其去向，不反演它。

只有 (1) 仍然是源重写。新的检验从 $|p|^2=1$ 开始：取完整源像的一组基 $g=(g_a)_{a=1}^M$，实际匹配蕴含
\[
 \exists A\succeq0,\quad \operatorname{rank}A=1,
 \qquad g(x)^*A g(x)=1\quad(x\in B).
 \tag{2}
\]
先**放弃秩一和指定方向**，检验这个更大的正半定可行集。实函数空间
\[
 \mathcal W=\operatorname{span}_{\mathbb R}
 \{1,\ |g_a|^2,\ \Re(\bar g_a g_b),\ \Im(\bar g_a g_b):a<b\}
\]
维数至多 $M^2+1$。因此 (2) 的松弛由一个有限实 Gram 矩阵决定；不是截断 q、起源或源模态。

一个具体、可证伪的独立输入是：由几何和全 $\mathcal E_j$ 得到实 $h\in C_c^\infty(B)$，使
\[
 \int_B h>0,\qquad
 H_{ab}=\int_B h\,g_a\bar g_b,\qquad H\preceq0. \tag{3}
\]
恒模式会给 $\operatorname{tr}(AH)=\int_Bh>0$，与 (3) 矛盾，故它排除整个松弛。可限定 $h=\chi v$，其中固定非零 $0\le\chi\in C_c^\infty(B)$、$v\in\mathcal W$，得到有限矩阵可行性问题。**没有证明任意 X 几何满足 (3)**；不能把所求距离正数化命名便算独立估计，也不宣称无此证书就必有秩一解。

这里实际源代价没有消失：$H$ 包含两侧全部模态及全部交叉项，其核是
\[
 K_h(y,z)=\int_B h(x)\Phi_k(x-y)\overline{\Phi_k(x-z)}\,dx.
\]
两面间项不能删，远壁和 hidden 的反馈已经进入完整本征态及其 conormal。$h$ 通常变号；并无正能量自动给 (3)。这些是数学测试，不是测得完整 Green 核。

**首探针应查松弛的结构，先不求普适证书。** 在支付 (1) 后，核查下述有限秩命题：对每个满足恒模式的 $A\succeq0$，$A^{1/2}g$ 的每个分量有 entire 延拓；其系数空间不能含非零的“只来自一侧”的源像。机制是令 $F=A^{1/2}g$，由
\[
 (\Delta+k^2)F=0,\quad |F|^2=1
 \quad\Longrightarrow\quad |\nabla^r F|^2=k^{2r}
\]
其中 $\nabla^r$ 按全部有序 Cartesian 导数计数；逐阶界给待核的 entire 延拓。此处延拓的是辅助源像，不是把实际 U 补进共同材料。

后一断言需另核：单侧源仅支撑在原完整连通壁的一个真子集 $\overline{A_j}$；X 留下非暴露开片。若其补集确连通，则单侧 entire 延拓会与该层势的出射支相等，迫其为零。必须同时核清面源核、两侧源像直和及每个 $O_j$ 分量的暴露接触。若成立，恒模矩阵的有效值域投影到两侧源像均单射，秩至多两侧像维数的较小者，尤其不能是非零块对角矩阵。**这个秩界仍容许秩一，不是原题排除。** 它回答松弛是否确实需要两侧完整干涉，比直接排除 X 小；若迹域、补集或源核任一步失败，就停止该版本，而不补设有限 hidden。

真正新缺口随后才是：这种两侧干涉是否受到足以产生 (3) 的独立限制。目前没有。若只返回 $g_u=p$、正辐射或与同数据等价的矩阵条件，本探针无中央进展；若松弛已有合法正半定常值表示，也不能再靠加权复制同一分离。保留秩一及固定 d 的问题，禁止把高秩可行解当物理反例。

**历史反压与覆盖。** C093—C095 在同一单位 p 下真实闭合照射、全部远材料和反馈；其最终模型有完整共同暴露边界分量。那些源不由上述两侧有界谱迹决定，删掉它们会使 (1) 错误。这正是此处必须使用 CB 的位置；旧模型没有 X 圈，不反驳本 X 探针。其中央辅助 entire 入射也不能换成模一的 p。[4] C136/C142 的可借架构是先支付完整空间、域及实际源，再获得排除；有限维性本身不给不变算子、延拓预算或 (3)。[5]

若证书成立，它一次覆盖该原对的全部有理角、twist 零弧、平坦端点及多圈，不需挑正交圈。没有证书的所有分支继续开放；sub58 的 P=0 周期谱边路、已有 polyhedral／nowhere-analytic 子类及全 q 结果保留。本轮不接 N 新分解、不接管 C158，不把上述接口审查算作一般 X 已有进展。

---

**真实来源与读取范围（不计正文）**

- [1] 原生 `fact_get(with_proof=false)` 完整读取 [e069ec44db95bf21](../../fact_graph/facts/e069ec44db95bf21.md)、[97a3c2ad3e87809a](../../fact_graph/facts/97a3c2ad3e87809a.md)、[2c98210dc59fde04](../../fact_graph/facts/2c98210dc59fde04.md) 的陈述和前件；未重读其旧证明。固定 [PROBLEM](../../PROBLEM.md)、[GUIDANCE](../../expert_guidance/GUIDANCE.md)、[ROUTES](../../ROUTES.md)（读取版本更新于14:06 UTC）及 OPERATOR 已读。
- [2] 全文读取 [X_HISTORY_AUDIT](X_HISTORY_AUDIT.md)、[X_THREE_SECTOR_EXTENSION_INTERFACE](X_THREE_SECTOR_EXTENSION_INTERFACE.md)、[X_OVERLAP_MONODROMY_INTERFACE](X_OVERLAP_MONODROMY_INTERFACE.md)、[X_ACTUAL_FIELD_COVARIANCE](X_ACTUAL_FIELD_COVARIANCE.md)、[X_ALL_ANGLE_GREEN_INTERFACE](X_ALL_ANGLE_GREEN_INTERFACE.md)、[部分 jet 定量传播卡](../../literature/notes/X_partial_jet_quantitative_transfer_20261021.md)。它们是 advice；不继承其背后原文的本人阅读记录。
- [3] 原生完整陈述：[4cd51a75ed22d09d](../../fact_graph/facts/4cd51a75ed22d09d.md)，实际调用第1、3、6项；未重证全谱入口。去重命中 GM `825ff5353e2da758` 后读取其完整载荷，含 [A03 statement](../../stages/20261013T170103Z/authors/A/round03/STATEMENT.md) 与 [proof](../../stages/20261013T170103Z/authors/A/round03/PROOF.md)：全场／entire 输入对应、完整时反演及 Green 闭合已在旧作者稿中；其有限维估计有正交、非零 twist、非零 P 前件，不能冒称一般 X。本文不把源分类重计为新机制。
- [4] 全文读取 [C093_C095_POSITIVE_REUSE](C093_C095_POSITIVE_REUSE.md)，使用其完整最终模型、全源闭合及修订范围；本轮未重读 R019 的2044行原证明、未重算证书。
- [5] 全文读取 [C136_ACTUAL_TRACE_SYMMETRY_INTERFACE](C136_ACTUAL_TRACE_SYMMETRY_INTERFACE.md)、[C142_MAXIMAL_CONTINUATION_INTERFACE](C142_MAXIMAL_CONTINUATION_INTERFACE.md)，仅复用明确标明的历史机制与范围，不称本轮读过其全部原审查包。
- 已读 [SURVEY](../../literature/SURVEY.md) 并作 native fact/GM 定向去重；没有命中上述恒模松弛的完成消费者，不据此声称新颖性。本文未调用新外部定理，故没有新增论文下载或原文读取。式 (1) 的全谱接口、(2)–(3) 的用途及首探针均为本次未验证架构。

唯一写入为本文；无 actor、fact_submit、数学计算、私有记忆、共享控制／Goal 修改或外部发布。
