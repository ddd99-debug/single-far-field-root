# 固定环面实际场的延拓障碍：定向来源审查

**Status: ADVICE_ONLY — conclusion (b).**  
作者：sub63。日期：2026-10-22 UTC。  
执行任务：[HELPER_TORUS_CONTINUATION_BARRIER_SOURCE.md](../../tasks/focus-review-1200-20261022/HELPER_TORUS_CONTINUATION_BARRIER_SOURCE.md)。

**本次没有定位到一个有现成来源支持、属于这个固定环面实际总场、并被当前完整腔道流体域必然暴露的实延拓障碍。** 已有来源给出了正波数的环源波函数、一般延拓研究方法及骨架源表示；它们没有在已读范围内给出所需的实际环面场不可去性证书。结论只限本次明确列出的检索与阅读范围，不是文献不存在定理的断言，也不是该实际场能够穿过腔体的断言。

目前可用的原场延拓仍是 accepted **be009316fe50f7a8** 所付的完整 \(G_C\) 延拓。当前深腔及通道中的首个真实障碍位置，在本次证据中未知。没有因此推翻任意精度种子，也没有排除或建立精确终点。

## 1. 固定对象与所检验的接口

保留原 \(k>0,d\)、系数恰为一的 \(p(x)=e^{ikd\cdot x}\)。取 \(e_3=d\)，

\[
R_0=32/k,\qquad a=8/k,\qquad
B=\{(\rho-R_0)^2+x_3^2<a^2\},\qquad x_0=R_0e_1.
\]

保留 be009 的薄内偏移 \(C\)、参考腔体 \(K_0=B_{z_1/k}(x_0)\)（\(z_1\) 为 \(j_1\) 的第一正零点）及已选有限实际通道。当前正 \(h\) 的腔体调谐、实际管径、弯曲路线和圆滑孔口也属于被检验的对象，不能换成只有中心线的极限图。

| 对象 | 已有输入 | 本问题没有得到的输入 |
|---|---|---|
| 实际 \(U_B=p+s_B\) | 定义于完整 \(G_B\)；解析边界给出正宽内侧延拓；be009 将它固定为完整 \(G_C\) 上的 \(W\) | 延拓穿过 \(C\) 的深部、到达当前腔体及全部通道的域和分支 |
| be009 的实际 \(U_{D_h}\) | 每个所选正 \(h\) 都是原单位平面波的实际场，定义于其自身完整 \(G_{D_h}\)；在固定复观测领圈及完整远场范数中逼近 \(W\) | 逼近并不提供 \(W\) 在深腔中的值，也没有提供精确匹配 |
| 假设的精确匹配 \(D\) | 任务要求检验的必要接口是：原 \(U_B\) 的共同外域解析芽须在整个 \(G_D\) 中由同一个单值齐次 Helmholtz 场实现，并在完整 \(\partial D\) 上为零 | 一个确实破坏该接口的实障碍及其与当前 \(G_D\) 的交会证书 |

第三行只是本次任务给定的条件接口，没有在这里提交新命题或证明。固定 \(B\) 和其原场的轴对称性可以使用；一般非轴对称 \(D_h\) 的实际场没有被假设为轴对称。

此前 [JOINT_DESIGN_QUADRATURE_COST_SOURCE.md](JOINT_DESIGN_QUADRATURE_COST_SOURCE.md) 的筛查已完成。本次保留固定 Gram/load 正面结果以及尚未支付的同设计费用，不再增加节点、改变节点或重做预算；上界证书不足没有被改写成不可能性。

## 2. 旧来源实际支付了什么

这里恢复的是各来源的正面机制，承认其原审与 native accepted 范围；不是重新审核历史结果。

| 来源 | 真正承重的延拓／切口机制 | 对当前环面不能直接给出的结论 |
|---|---|---|
| **C139：精确球** | 原单位平面波的完整球模态级数、全导数正常收敛、与实际物理场识别；物理延拓域为 \(\mathbb R^3\setminus\{c\}\)。完整共同零曲线刚性及后续比较排除另一完整壁。 | 这不是“球心必为不可去奇点，所以唯一”的拓扑论证；其完整场机制没有给出环面内的某条奇异环。 |
| **C140：轴向精确 prolate** | 所有模态的阶乘尾界；复径向域 \(\mathbb C\setminus[-1,1]\) 上的组合单值性；实际物理域 \(\mathbb R^3\setminus\Sigma\)，\(\Sigma\) 为焦线段；再付完整相位增长、共同曲线刚性和整层排除。 | 选定复切口不等于完整实际场的最小奇异集。焦线段结论不能换名为环面的“焦环”。 |
| **C142：原椭球结果及 transferable criterion** | 判据 C0–C4 要求真实的整个物理坐标域、完整场的联合全纯延拓、原相位与全和增长、合法复直线以及独立的整层排除；每项均须在实际原场上实现。 | 这是一套有待支付的解析输入，不是“属为零”判据。现成球面叶坐标也不直接覆盖环面。quartic 对指定乘积延拓域的否定不定位实奇点，更不否定其他延拓域。 |
| accepted **c9b870abbc056ca4** | 每个固定球的强解析图形邻域：完整球模态径向商估计与角向指数控制共同支付固定复管中的全和延拓，随后识别实际场。 | 范围是所声明的强解析邻域及任意 CB 竞争体；不能把“有解析边界”替代所需完整延拓估计。 |
| accepted **536348d713ad1b11** | 强解析 prolate 邻域：避开径向端点的固定复矩形、全部 \(n,m\) 模态一致控制、角向衰减支付径向增长，再识别整个物理场。 | 不提供当前环面原场的模态系数或深部延拓，也不使非轴对称竞争体成为轴对称体。 |
| accepted **c20a00c4648e849b** | oblate 的完整场延拓到焦盘外；在焦盘内部环带分别构造实际上下侧解析迹。原平面波的奇模态载荷与非零径向系数给出完整场的非零值跳跃，进而提供真正不能用一个环境场填平的输入。 | 此处非延拓性有额外的实际全和跳跃证明；不是因为图上画了焦盘。不能把焦盘跳跃转授给环面。 |

C140 的区别尤其关键。原件 `DOMAIN_AND_ENDS.md` 明确写道：

> No conclusion about a minimum singular set of the summed actual field is drawn.

其同一段还说明：所选切口的内部点不因切口选择本身成为额外物理奇点；证明不预设切口上的完整和收敛、迹或可去性。因此，恢复 C139/C140/C142 的正面信用，不需要将它们加强成各自没有声称的“最小实奇异集定理”。

c20 则给出了更强而不同的输入：两个物理侧面对应不同角向分支，整个级数的实际迹之差非零。所读证明用全部奇模态的非零总载荷保证存在有效项，没有押注某个低模态在全部参数上不为零；也没有要求焦盘边缘本身必须为奇点。这是当前环面若采用切口障碍语言，真正需要仿照的“实际分支不能相容”证书类型。

## 3. 新查到的原始文献及可用范围

以下是文献来源及其适用范围，不是新增 native facts；本次没有提交验证。

### 3.1 Weston：确有正波数环源波函数，但尚未识别当前实际场的障碍

V. H. Weston, **“Toroidal wave functions,” Quarterly of Applied Mathematics 16 (1958), 237–257**, [DOI 10.1090/qam/104001](https://doi.org/10.1090/qam/104001)；以及 **“On Toroidal Wave Functions,” Journal of Mathematics and Physics 39 (1960), 64–71**, [出版方](https://onlinelibrary.wiley.com/doi/10.1002/sapm196039164)、[机构原件](https://deepblue.lib.umich.edu/handle/2027.42/113750)。

1958 摘要给出 Helmholtz 环源辐射的完整解系。1960 原文 pp.64–65 明确处理正波数、出射条件及有环奇点的基函数，同时说明环坐标下 Helmholtz 方程不分离；p.71 讨论用非正交边界匹配处理较厚环面的可能性。这里有真实的 Helmholtz 技术入口。

但所读内容没有给出固定 \(kR_0=32,\ ka=8\)、轴向单位平面波、Dirichlet 环面的实际无限系数解及其向深腔延拓的正常收敛域，更没有证明完整物理和在基函数环上不可去。基函数环的位置不能直接当作实际奇异位置。轴对称只减少方位模态，仍须处理全部有效子午模态及实际边界系数。

**访问范围：** 1958 仅原出版信息及摘要；1960 亲读原 PDF 索引所暴露的 p.64 引言与 §1、p.65 §2 开头及 p.71 §6 结论和参考文献。直接 PDF/机构下载尝试返回 403 或缓存访问失败，未取得可本地完整阅读的全文。没有把索引片段记成整篇证明已读。

### 3.2 Argatov–Sabina：薄声软环面的渐近构造没有定位固定体的精确障碍

I. I. Argatov and F. J. Sabina, **“Acoustic diffraction by a thin soft torus,” Wave Motion 45(6) (2008), 846–856**, [出版方原文页](https://www.sciencedirect.com/science/article/abs/pii/S0165212508000231)，DOI 10.1016/j.wavemoti.2008.03.001。

亲读的摘要、引言及章节预览处理固定波数下的薄环面渐近，使用匹配渐近／改进匹配模型并讨论远场主项。引言也指出 Weston 环源波函数与非正交边界匹配的关系。中线上的渐近源分布没有因此成为精确散射场的奇异支撑。

当前两个无量纲半径已经固定，不能引入新的薄度极限。所暴露结果未支付该固定体、当前腔道所需的精确延拓与不可去性。全文没有取得；不对未读误差定理作不存在断言。

### 3.3 Kyurkchan–Sternin–Shatalov：延拓理论给出方法，尚无直接可套的三维原场定位

A. G. Kyurkchan, B. Yu. Sternin and V. E. Shatalov, **“Singularities of continuation of wave fields,” Physics–Uspekhi 39(12) (1996), 1221–1242**, [出版方](https://ufn.ru/en/articles/1996/12/b/)，DOI 10.1070/PU1996v039n12ABEH000184；[本地 PDF](../../literature/papers/Kyurkchan_Sternin_Shatalov_1996_Continuation.pdf)。

这是作者对波场延拓及其特征几何方法的综述。所读 §§2.1–2.4 的可执行构造重点是给定整解析体源的 sweeping-of-charge 问题；§2.6 Theorem 1 保留该前件。转到边值问题的 Theorem 2 则明确限于二维反射构造。§2.5 还指出 \(k>0\) 时即使圆边界也有不可省略的反射积分项。

因此，边界代数几何或特征包络本身尚未给出当前声软环面原场的实际非零奇异系数。也不能将三维轴对称方程直接当成该二维常系数 Helmholtz 边值定理。该文提供后续理解工具，没有在已读范围内交付本任务所需的具体障碍。

### 3.4 Lamprianidis–Rockstuhl–Fernandez-Corbaton：源骨架与实际奇异集必须分开

A. G. Lamprianidis, C. Rockstuhl and I. Fernandez-Corbaton, **“Transcending the Rayleigh Hypothesis with multipolar sources distributed across the topological skeleton of a scatterer,” JQSRT 296 (2023), 108455**, DOI 10.1016/j.jqsrt.2022.108455；[机构出版记录](https://publikationen.bibliothek.kit.edu/1000154194)、[本地 PDF](../../literature/papers/Lamprianidis_2023_Transcending_Rayleigh.pdf)。

§3 pp.5–6 构造移心多极表示，使表示在整个物理外域有效；p.6 明确区分几何骨架与真实延拓奇异位置，骨架不必经过后者。选择内置表示源的位置不能反过来证明实际场在那里奇异。

该文主要处理电磁场。本报告只使用其明确的表示／奇异性区别，没有将其转换成标量声软环面的定位定理。它也没有给出当前深腔中的实际场延拓。

## 4. 结论 (b) 的精确缺口

缺少的不是另一个几何命名或更多截断模态，而是下面这组**原场输入**。这是问题规格说明，不是新引理、证明任务或 gate 请求。

1. **原场识别。** 任何候选表示须对应这一个 \(B,k,d,p\) 的实际解。必须由完整声软边界条件确定系数或源密度，并在共同外域识别其全和；不能自由选一个环源场替代 \(U_B\)。
2. **到候选实障碍的合法延拓。** 须说明从共同外域出发、沿当前 \(G_D\) 内路径可达的实际解析芽、正常收敛／解的正则性以及重叠分支的识别。若采用切口，须说清切口两侧对应哪些物理延拓，而非仅选一个方便的坐标分支。
3. **完整实际场的不可去性。** 须有实际非零奇异系数、不可相容的物理侧迹，或其他足够的非延拓证书，并排除全模态相消。单个基函数极点、一个展开失去收敛、几何焦集或人为源支撑均不单独支付这一项。
4. **当前完整流体域的暴露。** 该真实障碍必须落在当前实际腔体／通道所包含的 \(G_D\) 内，并保持所需的外域可达性；量词须对应当前有限设计及实际正 \(h\) 调谐和圆滑几何。“在 \(B\) 内有某个障碍”仍不够，因为它可能留在 \(D\) 的材料里。

不必先求出完整最大延拓域或最小奇异集。若有来源已经支付了一个可达实点或实面片上的真实不可去性，再检验它是否被当前完整 \(G_D\) 暴露，就可能形成窄而明确的检验。本次没有找到前半项，故没有把未经支持的“焦环交会”包装成后续工人命题。

| 已知／未知 | 本次可作的陈述 |
|---|---|
| **已知** | be009 的实际原场 \(G_C\) 延拓与任意精度实际同体种子保留；没有因深腔延拓未付而受损。 |
| **已知** | 球、prolate、ellipsoid 与已接受强解析邻域结果各有完整物理延拓和后续消费者；c20 的实际焦盘跳跃是额外实证输入。 |
| **文献层面的已知** | 原始文献报告正波数环源波函数、薄环面渐近与内部多极源表示；本次只确认其声明范围与指定原文内容，没有转为新 fact。 |
| **未知** | 当前 \(U_B\) 在深材料中第一个实际不可去障碍的位置、类型及从当前 \(G_D\) 的可达分支。 |
| **未知** | 当前完整腔道是否必然暴露这样的障碍；当前精确终点是否因这一机制而不可能。 |
| **没有得到** | 一般环面唯一性、该设计的精确同远场终点、或无已知障碍能够保证存在的机制。 |

## 5. 亲读覆盖、版本与检索边界

### 5.1 项目内来源

路径均相对本项目根目录。行号只标本次亲读部分，不代表整件复审；native 行号按本次工具返回的对应文本计。

| 来源 | 本次亲读范围／取得方式 |
|---|---|
| 固定 `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、`OPERATOR.md` | 固定问题全文；GUIDANCE 当前指令及历史范围；OPERATOR 当前偏好。沿用原目标、原模型／账户、原 Goal 与二维停止状态。 |
| 当前 task；`control/focus-review-1200-20261022/JOINT_DESIGN_QUADRATURE_COST_SOURCE.md` | task 全文；已完成 joint-design 卡全文（1–194 行），只作去重和固定结果继承。 |
| `C001_C151_READ_COVERAGE.md` | 定位 C139–C142 的相关行及 C048 相关条目；不是重读全库。 |
| `control/launch-20261021/C139_INNER_STABILITY_ARCHITECTURE.md` | 延拓、原球机制及精确比较相关部分。 |
| `control/launch-20261021/C140_COMPACT_CUT_ORIGINAL_REVIEW_SCOPE.md` | 实际原审范围、单值切口、全和物理识别及 common-curve 接口。 |
| `control/launch-20261021/C142_MAXIMAL_CONTINUATION_INTERFACE.md` | 全文（71 行）。 |
| `control/launch-20261021/C142_WEAK_REFERENCE_SCOPE.md` | 1–100 行，原椭球／criterion／quartic 的分开范围。 |
| C139 原 `N_FIXED_ANALYTIC_EXTENSION_REVIEW_SNAPSHOT/candidate/sources/C139_PROOF.md` | 1–70、168–206 行：P1/P2 完整场接口及实际竞争外域比较。路径前缀为 `control/launch-20261021/`。 |
| C140 原 `c140_original_sources/candidate_001/PROOF.md` | 153–158、216–249、359–423 行：径向域、组合 monodromy／flux、正常收敛和实际场识别。路径前缀同上。 |
| 同目录 `DOMAIN_AND_ENDS.md` | 全文 65 行；本次再次核读其“不声称最小奇异集”及切口端点限定。 |
| C142 `TRANSFERABLE_CRITERION.md` | 1–105、126–151 行；C0–C4 的 16–51 行另行完整核读。路径 `workers/stage11a/results/launch-20261021/N_INTEGRATED_REFERENCE_RESPONSE_CONSUMER/sources/C142/`。 |
| accepted c9b870abbc056ca4 | native `fact_get(with_proof=true)`：statement；proof 631–800 行，固定复管上的完整模态支付与实际场识别。 |
| accepted 536348d713ad1b11 | 同方式：statement；proof 699–836 行，固定径向矩形、全部 \(n,m\) 控制、物理识别。 |
| accepted c20a00c4648e849b | native statement 的 forward／module O／consumer／最终定理相关部分；没有把全部 821 行声明为已精读。native proof 只返回前缀，后按下述公开绑定补读相关证明。 |
| c20 公开绑定与证明 | `workers/stage11a/results/launch-20261021/N_OBLATE_FULL_FIBER_GATE/TERMINAL_BINDING.json` 全文；同目录 `AUTHOR_PROOF.md` 3838–4035 行，module O §§4–7：两物理侧、全模态非零跳跃和不填平输入。 |
| c20 forward 公开作者原件 | `workers/stage11a/results/launch-20261021/N_OBLATE_ACTUAL_FORWARD/P.md` 600–710、780–804 行：全模态正常收敛、实际边界系数和焦盘外分支粘合。不是另立 native fact。 |
| accepted be009316fe50f7a8 | native statement 全文 168 行；proof 1–125 行，实际内领圈及 \(G_C\) 延拓范围。其余已有种子证明没有重审。 |

**c20 读取限制已按实际公开绑定处理。** `TERMINAL_BINDING.json` 记录 getter 的 proof 为 41,210 字符前缀，完整提交为 597,697 字符；这不构成数学缺口。该公开绑定记录 accepted/correct、run `20261021T231143Z_662ab3ec6ea8` 和完整图绑定。本次核对 `AUTHOR_PROOF.md` 文件 SHA256 与其中 `author_proof_sha256` 相同，只读上述相关模块，没有重新 gate 或手改图。冻结作者文本中的 `AUTHOR_UNVERIFIED` 旧标题没有被误作当前 native 状态。

历史 review 身份从已读 source cards 继承，没有声称本次通读其整个原审日志：C139 `20261015T093527Z_1fc153a9c375`；C140 `20261015T114133Z_bedc304362fe`；C142 原椭球 `20261015T174455Z_bf98fee39a42` 与 criterion 扩展 `20261015T183053Z_461eca6eceb8` 分开保留。

本次实际计算文件哈希（文件身份校验，非数学计算）：

| 原件 | SHA256 |
|---|---|
| C139 原 `C139_PROOF.md` | `638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a` |
| C140 原 `PROOF.md` | `9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0` |
| C140 原 `DOMAIN_AND_ENDS.md` | `c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f` |
| C142 `TRANSFERABLE_CRITERION.md` | `80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7` |
| c20 公开 `AUTHOR_PROOF.md` | `2a2b36b889502ccec70d1fbd481aba4c27348eb5a1d859223ce7444cf79e353a` |

这些哈希固定本次阅读文件，不扩大所读行范围，也不替代原审。

### 5.2 外部原件的实际覆盖与本地留存

| 文献版本 | 亲读覆盖 | 未读边界／留存 |
|---|---|---|
| Weston 1958，正式期刊版本，16:237–257 | 原摘要及出版记录 | 未取得全文；没有声称阅读其完整构造与收敛证明。 |
| Weston 1960，正式期刊版本，39:64–71 | 原 PDF 索引的 p.64、p.65 §2 开头、p.71 §6／references | PDF 下载未成功；pp.66–70 未作为已读证明。 |
| Argatov–Sabina 2008，45(6):846–856 | 出版方摘要、完整暴露引言、§§2–8 预览片段 | 无完整 PDF；预览无可靠逐页定位，故不虚填 proof 页码。 |
| Kyurkchan–Sternin–Shatalov 1996，英文正式版本，39(12):1221–1242 | 摘要；pp.1224–1228 §§2.1–2.4；§2.5 反射公式及 §2.6 Theorem 1/2 的 pp.1228–1231 相关段落 | 已下载全部 PDF，但没有通读全篇或其参考文献；本地 layout 文本相关 210–780 行。 |
| Lamprianidis et al.，2022-12-08 上线、2023 卷 296:108455 正式版本 | §2.2 pp.3–4；§3 pp.5–6，尤其完整物理外域表示及骨架／奇异集区分 | 已下载全部 PDF；未把 appendices 的完整证明或全篇记为已读。 |

新增原件留存在同一 `literature/papers/`，各只抽取一次同名 `.txt`：

- `Kyurkchan_Sternin_Shatalov_1996_Continuation.pdf`  
  来源：[出版方 PDF](https://ufn.ru/ufn96/ufn96_12/ufn9612b.pdf)。  
  SHA256 `5303fd07159791e9fa3b30f7713dfcf2b04eac3b94d436f22209fe7b3b2df115`。
- `Lamprianidis_2023_Transcending_Rayleigh.pdf`  
  来源：[机构 PDF](https://publikationen.bibliothek.kit.edu/1000154194/149922694)。  
  SHA256 `a0a1a454477e8b03d3689c2b36b0b5f5133fa399f480ce7fdd9f5eaf8c1091e0`。

### 5.3 检索经过与结论的限度

先用项目 MCP 查历史线索及 native facts，再做窄范围定理检索和公开文献检索。显式传项目名的首批 MCP 调用报路由错误；改用本会话已固定项目的调用成功。native statement/proof 以上述成功返回为依据。

`search_arxiv_theorems` 查询“声软环面、轴向平面入射、内部延拓、环奇点”成功返回，但候选不贴合；不是以工具失败代替搜索结论。公开检索使用了如下几组实际词组：

- `sound soft torus scattering axial plane wave analytic continuation singularities`
- `Helmholtz toroidal wave functions ring singularities acoustic scattering torus`
- `torus acoustic scattering analytic continuation Rayleigh hypothesis`
- `Weston "toroidal wave functions"`；`"Acoustic diffraction by a thin soft torus"`
- `"torus" "Kyurkchan" singularities`；`"toroidal" "analytic continuation" scattering`
- `"Singularities of continuation of wave fields" pdf`
- `"Transcending the Rayleigh Hypothesis" pdf`
- `"sound-soft" "torus" "continuation"`；`"toroidal" "singularities of continuation"`

检索中出现的静电环面、刚性 Neumann 长波环面和二维 Sommerfeld 曲面线索没有被当作当前正波数声软三维实际场的证据；没有展开新的二维任务。下载限制、只读摘要和只读指定页的边界如上保留。任何“没有找到”的表述只指这一范围。

本次交付只新增本来源卡及两篇 PDF／对应提取文本。未创建 actor、proof、gate、数学计算或参数扫描；未发送外部消息、上传、读取 worker-local memory 或更改根策略、模型、账户、Goal、二维状态。a42、r2b34、r2a16、n43 及 sub62 的独立任务没有被重做。此卡自然返回，无自动后继。
