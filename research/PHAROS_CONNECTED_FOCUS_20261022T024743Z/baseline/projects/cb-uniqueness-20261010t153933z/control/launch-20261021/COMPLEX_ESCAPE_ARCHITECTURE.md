**不依赖分离坐标的复零壁逃逸｜sub59｜ADVICE_ONLY｜2026-10-21**

本轮得到一个可追溯的**有限窗填充工具**，未得到原 CB 零壁的逃逸定理。两种机制的共同缺口是：延拓定理消费已经给出的几何通道；完整实零壁尚未产生具有完整边界预算、通向物理远端的通道。以下固定原 $k,d$、单位 $p$、全 CB／全 $E$／全部壁，不改 N 的物理入口。

**先把问题缩小。** 取实际 $U=U_-=p+s$，它本来解析于全 $G_-$。在 $\Gamma_+$ 的正规点，$dU=q\nu\ne0$；实解析隐函数定理复化两个壁参数，给出局部复二维共同零片
\[
 Z\subset\{U=U^*=0\},\qquad U^*(z)=\overline{U(\bar z)}.
\]
这里只延续该零片及其 germ，不假定两张实壁属于同一全复因子。星号是完整反射，不是 80586 的重新出射分解。

较小命题 **F**：已知域 $T\subset\mathbb C^3$ 承载原 germ，$U,U^*\in\mathcal O(T)$。设其中带边界的纯二维紧解析零片 $Z_j$，连同其**整个边界**，Hausdorff 收敛到同样为纯二维紧解析集的 $(Z_0,\partial Z_0)$，且 $\partial Z_0\Subset T$。则 $Z_0$ 在 $T$ 的全纯包络中有投影同构的提升，延拓后的 $U,U^*$ 仍为零；已知边界管上的函数范数控制有限内窗的 Cauchy 系数。[S1]

这确实小于 N：输入是一个给定的有限窗解析族，不要求任意壁产生该族，不要求走到无穷，结论也不排除壁。实际入口是上述已有局部二维零片，新增几何任务才是构造下一窗的零片族，并把**所有**人工边界留在有预算的域内。F 已有文献工具，不宜包装为新待证 N。

**机制一：归一化、包络与完整二维零片。** [S1] 的有用细节是维数门槛：在三维复环境中保留二维片，可用 $q\ge n/2$ 的单片提升结论；若先切成一维曲线，Hausdorff 连续性不足，Gromov 参数化及边界控制才提供另一充分条件。归一化可记住分支，不能补齐未知域。单片投影同构也不表示不同延拓窗口在环境投影中全局无 monodromy。

但它不生成所需曲面族。非恒定解析圆盘不可能将整个边界映入实壁：每个坐标的虚部在圆周为零，调和最大值原理使圆盘恒定。改用复化壁的截片，其边界已是未知复几何。若所有截片边界始终困在固定紧集 $K$，对每个多项式用最大值原理又把截片困在 $K$ 的多项式凸包内，不能产生无穷端。因此固定边界预算只能填有限孔；要逃逸，边界本身必须移动，并重新支付场的预算。

C142 §6.1 正是有额外支付的版本：闭包新增有限端只能在已知切口，端值比较保留非零成本。F 用受控的完整边界管支付有限端；未知最大域两者皆无，不能由“最大”抹掉端部。[H1]

**纯 $p$ 的准确入口。** 在同一共同零分支上，恰有
\[
 s=-e^{ikd\cdot z},\quad s^*=-e^{-ikd\cdot z},\quad ss^*=1. \tag{1}
\]
对已选定的物理远端提升，仅用 $r^2=z\cdot z,\ \omega=z/r$ 标记无穷方向，不把它当参考壁的分离坐标。完整实际内壁源给出核
\[
 R_y=r\sqrt{1-2\omega\cdot y/r+|y|^2/r^2},\qquad R_y/r\to1.
\]
对每个固定 $M$，紧源及该一致平方根分支直接给
\[
 \max\{|e^{-ikr}s(r\omega)|,|e^{ikr}s^*(r\omega)|\}
 \le C_M/|r|\quad (\|\omega\|\le M,\ |r|>R_M). \tag{2}
\]
常数来自完整 $q_e$ 的固定范数与核，不是未知延拓范数。[H1、H2；此处为接口推导，非新 fact] 式 (1) 与 (2) 排除该物理分支上的有界角无穷端。因此还必须证明零片到达**这一分支**，并避免仅向
\( |z\cdot z|/\|z\|^2\to0 \)
的复特征无穷方向逸出；“解析集非紧”远弱于此。两实零壁未给这种定向性。

这里的载荷区别不能省：R019 的 $f=tp+H_kh$ 给 $ss^*=ff^*$，不是常数 $1$。它的 entire 辅助 pair 仍完整保留；80586 的 $h$ 及重新出射分解中的平滑修正均未被删除。内部 entire germ 的增长也没有被赋给外出射分支。[H2、H3]

**机制二：非特征轮廓变形与特征传播。** [S2] Lemma 2.2 要求给定 proper 的光滑变形：复 Jacobian 非零、逐片单射、变形在固定紧集外不动，并且限制算子在每片上椭圆。它延拓解，不保持随意移动的壁为零，也没有给无限变形中的统一双相位常数。文中的全局法向轮廓及后续 FBI 估计另用严格凸性与高频机制，不能移到一般有柄 CB、固定 $k$。

对象错配可直接看出：Helmholtz 主符号 $P_2(\xi)=\xi\cdot\xi$，正规实零壁上
\[
 P_2(dU)=q^2\ne0.
\]
故该零片的余法向起初不在特征簇，不能让“奇性沿双特征传播”替它传播零值。局部 Cauchy 问题允许在非特征解析壁上指定零 Dirichlet 和解析 Neumann 数据；写成 $U=p+(U-p)$ 也不赋予余项全局出射性。纯 $p$ 的有效限制仍在远端分支，而非局部方程。

[S3] 更精确显示，处处简单特征支撑面可承载极点／对数型不延拓解；它是特定局部几何下的存在结论，不证明本题实际源在核锥处必奇异。反向的非特征延拓也需已知域的合法边界，未知最大域不能预设光滑。核锥接触、实际奇性、零片临界与轮廓失椭圆必须分开。

**判断与后续门槛。** 本轮不建议新增 worker。可复用的 F 已有确切来源；尚缺的是能从额外完整实零壁得到上述受控有限族的几何输入，或能排除其所有端都落入未知源前沿／特征无穷方向的量。把这一步直接写成“所有原 CB 额外零壁可逃逸”，与已付的 (1)–(2) 合起来仍重交 N。重开应先展示一个具体有限窗的**完整边界、实际 germ 和独立预算**。本轮不重做 sub55 后续接触，也不进入 sub57 微分对称／有限迹空间。

---

**精确来源与本轮真读范围（不计正文）**

- **S1：** S. Ivashkovich, *Discrete and Continuous Versions of the Continuity Principle*, [arXiv:2112.05955v2](https://arxiv.org/abs/2112.05955v2)，2022-05-02。直接读原文 Introduction 的 Theorems 1–2、Propositions 1–2、Corollary 1；§3 Proposition 3.1 证明，尤其 (3.1)–(3.4)；§3.1 维数门槛的分支相交证明末段；§3.2 全文，尤其 (3.11)–(3.12) 及 Remark 3.5；§4.2–4.3 的 Gromov 定义和开闭提升证明。对应保存文本行 1–245、385–490、765–961、1116–1244。没有声称读完 §3 路径提升的全部技术证明或 §4.1 的全部例子。F 的共同零值保留是本文对原定理的应用推导，不冒称原文有散射结论；固定紧边界不能逃逸、实边界圆盘恒定是本文的直接逻辑检查。
- **S2：** Long Jin, *Resonance-free Region in scattering by a strictly convex obstacle*, [arXiv:1208.5511v2](https://arxiv.org/abs/1208.5511v2)，2012-09-01。直接读 §2.1 的几何、符号和 Lemmas 2.2–2.3（保存文本 120–238）；§2.3 开头 293–325 行的 FBI 机制；Appendix 的 1180–1240 行及引用表。Lemma 2.2 的证明在其引文 Sjöstrand–Zworski 1991；该原论文 AMS PDF 本次返回 403，**未声称已读其证明**。这里只使用已真读的完整定理前件及 Jin 本文确实展示的凸轮廓构造；未读完高频主估计，也未把它当一般固定频率定理。
- **S3：** J. Armel, P. Ebenfelt, *Extension of Solutions to Holomorphic Partial Differential Equations*, [arXiv:1302.1227v1](https://arxiv.org/abs/1302.1227v1)，arXiv 记录 2013-02-05，下载 PDF 内页日期为 2018-08-17，二者均如实保留。直接读 §§1–1.2（pp.1–4），含 Theorem 1.1 的 Tsuno 前件、Proposition 1.2 及其将定义函数乘解析单位后用 Cauchy–Kowalevsky 的完整证明、Corollary 1.3、局部商空间含义；另读引文表。Zerner 1971、Tsuno 1974 本次没有取得原证明；不据二手引文宣称已验证本题的穿锥定理，也不把 §2 未读的充分条件用作前提。
- **版本与检索：** 当前 arXiv 页面分别列 S1 v2、S2 v2、S3 v1。先作一次公共数学 arXiv theorem 查询，再用公开关键词检索 continuity principle、normalization／Remmert–Stein、noncharacteristic deformation、characteristic holomorphic PDE，并定向查 S1/S3 的勘误线索；没有发现可据以修改上述阅读范围的条目，不宣称勘误不存在。搜索摘要和未读的 Shiffman、Jöricke、微局部书籍不作承重来源。三篇 PDF 与一次提取文本存于 `literature/papers/{2112.05955v2,1208.5511v2,1302.1227v1}.{pdf,txt}`。
- **H1：** 全文读本项目 `control/launch-20261021/C142_MAXIMAL_CONTINUATION_INTERFACE.md`。另从唯一允许的本项目 mirror `materials/rethlas-history-20261021/repository.git`，按固定提交 `f4788f132341cad3e94de5e98ab789add29b72bb` 直接读 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/candidate_001/files/math/PROOF.md` 的 438–900 行（§4 核与传播、§5 双相位、§6 compact-cut、§7 实壁至复零片）；同前缀 `extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md` 全文。没有重复声称读完 C142 联合谱证明或重验其历史接受。C143 仅使用用户给定与已读阅读卡的边界定位，没有读取／重做 sub55 的后续证明。
- **H2：** 全文读 `literature/notes/N_complex_zero_source_interface_20261021.md`；native `fact_get` 实际取得并读完 `80586ba8c9e84cbe` 的完整 statement，特别是 (H)、(1)、(4)–(6)、(9)。首次带 proof 的长返回发生输出截断，因此不宣称完成 proof 复核。本文式 (2) 是对完整层势恒等式作有界角核估计的架构推导，不是该 fact 已陈述的新条款。
- **H3：** 直接读 `materials/history-preservation-20261021/by-id/R019.md` 的 1534–1589 行，即 K8–K10、端点限制和 scoped theorem；相关定位卡 `R019_CERTIFICATE_SCOPE_AFTER_GATE.md` 仅作定向检索，未通读，未据它新增证书判断。R019 的高可信辅助存在性按原范围保留，没有重复计算、物理构造或降级整库。
- **约束阅读：** `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md` 全文；`OPERATOR.md` 当前授权／语言偏好；任务包 `RESEARCH_REVIEW.md` 的已返回开头及 N 入口部分、`SOURCE_MAP.json` 的已返回来源条目，长输出其余部分未冒称全文。应用 prior-work 技能的窄范围原文核查；本任务禁止 actor／控制改写的指令优先。

只新增本报告与上述公开文献副本；无 actor、fact_submit、数学计算、私有记忆读取、GM／事实图／路线板／运行控制改写或外部发布。
