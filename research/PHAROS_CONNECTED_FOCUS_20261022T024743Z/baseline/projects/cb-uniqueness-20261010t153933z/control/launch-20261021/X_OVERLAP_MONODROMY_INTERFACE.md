**X 的完整流体重叠与 germ 传播｜2026-10-21｜原生 sub58｜ADVICE_ONLY**

结论：**“只有两个单值实际场”不支付全路径延拓，也不支付至多两个分支。** 本次未取得一般实际 CB 对的有限分支定理，更未反证它。已知连接性确有完整壁传播和源支撑约束，但没有新输入迫使 hidden overlap 上两场相等；不推荐新 worker 首命题。固定原单位 $p$、FF4、全部原壁与 hidden fluid；以下逻辑综合未经 gate。

**完整重叠图。** 记
\[
\Omega=G_1\cup G_2,\qquad
I=G_1\cap G_2=E\sqcup\coprod_{\alpha}H_\alpha,\qquad
\Delta_\alpha=(U_1-U_2)|_{H_\alpha}.
\]
两个自身外域各作一个顶点，每个共同流体分量作一条平行边：

```mermaid
graph LR
  A["G₁：实际 U₁"] ---|"E：已知同值"| B["G₂：实际 U₂"]
  A ---|"每个 Hα：同值未证"| B
```

e069 只识别 E 及已证明属于 E 的全圈小邻域；有限的是暴露横截圈 T，**不是全部 hidden 分量**。每条 hidden 边与 E 边形成图循环。图只记重叠，不等同于整个 \(\pi_1(\Omega)\)。依 Brown 的群胚 van Kampen 公式，杀去两自身外域内部环路的正规闭包后，所得商为 hidden 边生成的自由群；这是本次从原公式作的推论，未以同调代替基本群。因此额外的“\(\pi_1(\Omega)\) 有限”会排除 hidden，但 CB 未给此前件。[Brown，§3，尤其 Corollary 3.8](https://groupoids.org.uk/pdffiles/brownvk.pdf)

先查旧源所得的最小纯域检查就是 T030/B001：两材料均为三球，自身外域连通，而 \(I=E\sqcup H\)。它已经有上述循环；完整壁上，暴露片到 hidden 片之间隔着埋入另一材料的带。**它没有同远场实现**，只能否定纯拓扑捷径，不反证实际匹配蕴涵；不另造或改尺度。

**循环在哪一步失去合法转换。** 取 \(b\in E,h\in H_\alpha\)，各选 \(\gamma_j:b\to h\) 完全位于 \(G_j\)。共同 germ 沿两条路径分别到达 \([U_1]_h,[U_2]_h\)。几何闭路 \(\gamma_1\gamma_2^{-1}\) 存在，却不能在 h 无条件把第一条延拓切换成 U₂。合法切换要求**邻域 germ 相等**，等价于 \(\Delta_\alpha\equiv0\)；仅在 h 取值相同不够。若该差不恒零，则 Hα 内任何点均无这种 germ 切换。

继续携带 U₁ 的 germ 走第二段，可能需要尚未提供的新分支，甚至在离开 G₁ 时失去延拓。两张原图没有覆盖所有路径提升。即使新分支返回 E，也未证明它仍有原入射、原壁条件和出射余项，不能再次用 Rellich 把它识别成原 U。

“两代表⇒有限分支”的抽象推理本身是假的：经典 log 在负、正实轴切口域上的两个单值代表，分别取辐角 \((-\pi,\pi)\)、\((0,2\pi)\)，在上半平面相等，在下半平面相差 \(2\pi i\)。绕圈后的继续需要 \(\log+2\pi i n\)，并非只在原两代表间置换。这仅是解析延拓的逻辑检查，不是三维障碍模型。Monodromy 定理预设沿域内**每条路径**可继续；自身域连通只给每个终点至少一条已知路径。实解析性也只先保证真实流体内部的局部延拓。Douglas–Sun–Zheng 的有限分支例另有固定次数代数方程，不能由图表数替代。[原文 §2 Theorem 2.1、§3](https://arxiv.org/pdf/0901.3787v1)

**CB 与完整零壁已经支付什么。** C033/e069 的同侧共壁集合 C 是 clopen，故 CB 中 C 非空即两体相同；当 T 为空，C044/e069 才使 \(\Gamma_j\cap\partial E\) clopen，导出原对严格嵌套。X 中在横截点的坐标 \(\Gamma_1=\{a=0\},G_2=\{b>0\}\) 下，暴露壁片在 b=0 终止，所以不能再宣称整个可达壁集合开闭。

历史 T030 §4 还有准确增量：对**任何已经证明相等的共同分量 J**，包括 bounded J，只要存在贴着 J 的同材料侧共壁开片，就能以同一 clopen 机制推出两体相同。故不同实际 CB 对若有这种 hidden 共壁片，其相邻分量不能被无条件识别；§6 还给该片 \(q_1-q_2\) 不在任何开子片恒零。这是消费已知相等的刚性，不是从 E 生成相等的传播。

**源与转换缺陷必须保留。** 令 \(W_j=\mathbf1_{G_j}U_j\) 为自身零延拓，\(V=W_1-W_2,L=\Delta+k^2\)。4cd51 的完整源式及实际出射 DtN 定义给
\[
LV=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2},\qquad
\Delta_\alpha=(\mathcal S_2q_2-\mathcal S_1q_1)|_{H_\alpha},
\quad q_j=\partial_{\nu_j}p-\Lambda^{out}_{G_j}(p|_{\Gamma_j}).
\]
其中单层核为 \(e^{ik|x-y|}/(4\pi|x-y|)\)，\(\nu_j\) 及 DtN 法向均从材料指向流体。V 在 E、共同材料内为零，在 \(D_2\cap G_1\) 为 U₁，在 \(D_1\cap G_2\) 为 −U₂，在每个 Hα 为 Δα。T030 的完整壁支撑、支撑连通性没有把这个带源方程变成齐次方程。

例如 hidden 的光滑面 \(P\subset\Gamma_1\cap G_2\) 上，从 Hα 侧取迹：
\[
\Delta_\alpha|_P=-U_2|_P,\qquad
\partial_{\nu_1}\Delta_\alpha|_P
=q_1-\partial_{\nu_1}U_2.
\]
完整零壁只给 U₁ 的零值，没有把这两项同时消掉。T030/B007 在其有限横截、Lipschitz 分域范围保留全部 hidden Cauchy 数据后，只得到两交叉配对互为共轭，没有正性或消失；这不能重新命名成拓扑约束。

**较小接口与边界。** 精确接口是
\[
\exists\,\widetilde U\text{ 在 }\Omega\text{ 上单值解 }L\widetilde U=0,
\ \widetilde U|_E=U
\quad\Longleftrightarrow\quad
\forall\alpha,\ \Delta_\alpha\equiv0. \tag{*}
\]
左推右用各连通 Gⱼ 上 UCP；右推左直接按相等重叠粘合。每个 Hα 内一个非空开球的相等，或其合法开壁片上差场的完整零 Cauchy 数据，足够支付对应一项；现有输入没有给它们。用解层语言，差值是已给 0-上链 \((U_1,U_2)\) 的 Čech 差，因此其上同调类本来就是零；粘合固定实际场要求差值本身为零，不能借换代表修改实际场。这里没有调用 Runge，也没有把一复变量定理当三维全域存在定理。

图无循环即没有 hidden，此时 (*) 已自动成立；但共同材料仍不属于 Ω，X 未因此被排除。故 (*) 形式上较小，仍无新输入强制它，不值得原样重派。2c982 的局部不延拓诊断不是全局闭圈反例。C093—C095 最终模型虽非 CB，却有真实自洽的原单位源；全部共同远材料 C 及其响应必须保留，不能删去 C 后援引“共同场必为自由平面”。本次结论是**未获得新的 X 全局实域传播桥**，不是宣布这种桥不可能。

---

**真实读取来源与范围（不计正文）**

下列历史路径均在本项目固定材料中；历史证明、作者诊断、native 事实与本次 advice 不互换身份。

| 来源 | 本次实际阅读与用途 |
|---|---|
| [PROBLEM](../../PROBLEM.md)、[GUIDANCE](../../expert_guidance/GUIDANCE.md) | 全文；OPERATOR 当前授权及偏好。两个 launch/history START_HERE 已读。没有改问题、指导或共享控制。 |
| [e069ec44db95bf21](../../fact_graph/facts/e069ec44db95bf21.md) | `fact_get` 完整 statement；事实图 proof §§0–9 全文，含 hidden 限界、暴露圈全邻域、T 空时的实际 gluing。显式 project 参数初查失败；省略后取到绑定项目，失败不计证据。 |
| [4cd51a75ed22d09d](../../fact_graph/facts/4cd51a75ed22d09d.md)、[2c98210dc59fde04](../../fact_graph/facts/2c98210dc59fde04.md) | 前者 `fact_get` statement，实际使用 §§1、3、6；后者原生 statement §6 及事实图 proof §10。未重读二者其余完整证明。 |
| [C033_COMPLETE](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md)；[C044 S](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/S.md)、[C044 N](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/N.md) | 三份全文；C033 为携带的准确前件稿，C044 全文区分 T 空的真实粘合与一般 X。没有把旧 hybrid 数量误当 germ 分支数。 |
| [T030 statement](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/STATEMENT.md)、[proof](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md) | 全文；特别 §§4–7 的 bounded equality component 条件、同侧共壁源差及完整源分离。这里只按历史原证明复用机制，不声称新 native 验收。 |
| [B001 旧纯域检查](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/B/001_LAWFUL_EXPOSURE_HIDDEN_CONFIGURATION.md)、[B007 完整 hidden 配对](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/B/007_COMPLETE_HIDDEN_ENERGY_PAIRING_TEST.md) | 两份全文；均保留 AUTHOR_RESEARCH 身份。B001 明示非同数据对；B007 还记载 B001 固定尺寸另被已有强制性排除，本文只复用域结构，不重启其几何或物理实现。 |
| [C088 hidden defect](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C088_HIDDEN_DEFECT.md) | statement、开头几何及 §§4–5 定向读；hidden-only 密度不能充当完整实际源，不能因此删除带暴露/材料源的耦合缺陷。未重读 §3 全部 Sobolev 证明。 |
| [X_ACTUAL_FIELD_COVARIANCE](X_ACTUAL_FIELD_COVARIANCE.md) | 全文；仅用于不重复已解协变特例。packet RESEARCH_REVIEW 实读 §§1–4、5.4–10，SOURCE_MAP 定向 R028–R037；未冒称全部 source map 或所有旧路线重读。GM 两次定向搜索只用于去重，未写 GM。 |
| [C093 原送审 S](../../materials/history-preservation-20261021/counterexample-evidence/C093_SUBMITTED_STATEMENT_REQ1.md)、[R014](../../materials/history-preservation-20261021/by-id/R014.md)、[R019](../../materials/history-preservation-20261021/by-id/R019.md) | S 全文；R014 终端范围与原 fresh 绑定；R019 Module IV §4 原单位场识别。结合既有 [C093—C095 正面复用卡](C093_C095_POSITIVE_REUSE.md) 的完整模型/修订边界；本次未重读 R019 全2044行或重新审查 fresh 链。嵌入中间稿的 conditional 字样不覆盖最终完整模型。 |
| R. Brown, *Groupoids and Van Kampen’s Theorem*, Proc. LMS (3) 17 (1967), 385–401，[原文](https://groupoids.org.uk/pdffiles/brownvk.pdf) | 下载并读 §§3、5及§6证明主体，特别 Corollaries 3.6–3.8 与 p.395 自由群 retract；基点集合须命中每个重叠分量，开集内部须覆盖并域。用的是基本群胚，不是 H₁。保存 [PDF](../../literature/papers/Brown_1967_Groupoids_van_Kampen.pdf)／[文本](../../literature/papers/Brown_1967_Groupoids_van_Kampen.txt)。未声称通读全文。 |
| R. G. Douglas, S. Sun, D. Zheng, *Multiplication operators on the Bergman space via analytic continuation*, [arXiv:0901.3787v1](https://arxiv.org/abs/0901.3787v1) | 原生 theorem search 找到 Theorem 2.1 后获取原稿；arXiv 页面只列 v1。读 pp.3–5 的 continuation chain、全路径 admissibility 及组合；pp.6–7 的代数次数与分支计数。该文重述经典 Monodromy，并非本题 Helmholtz 延拓证明。保存 [PDF](../../literature/papers/Douglas_Sun_Zheng_0901.3787v1.pdf)／[文本](../../literature/papers/Douglas_Sun_Zheng_0901.3787v1.txt)。 |
| [Kress 教程本地文本](../../literature/papers/kress-sapporo1.txt) | §2 开头、Theorem 2.1 及其后 disconnected-complement 勘误段（文本201–242行）。不由旧教程判断今天的一般唯一性状态。Berkeley 2026 lecture 18 网页只作检索线索；正文未依赖其论证。 |

使用 prior-work 技能作限定原始理论核查；遵照本次任务，不派 actor、不提交事实、不作数学计算、不访问私有记忆，不改 ROUTES／SURVEY／事实图／GM／Goal，也不接管 C158 或兄弟任务。新增写入仅本文及两份公开理论原文的 PDF/text；新推论不能作为 fact 前件。
