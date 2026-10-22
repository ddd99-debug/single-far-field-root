**强解析近球已知体、任意竞争体：准确先前范围比较**

2026-10-21 UTC；既有 sub58；execution_backend: PHAROS；**ADVICE_ONLY / SOURCE_SCOPE / UNIQUENESS_ONLY**。执行[指定任务](../../tasks/launch-20261021/helper_strong_analytic_neighborhood_prior_scope.md)。本文只比较定理范围，不审查、重导或预先认可 FC、条件内壁消费者或 a22 的整合证明。

**判定：复用的历史结果与本次有限公开检索，没有提供一条已经核实、直接蕴含所问完整量词的来源链。** 可以确认的拟议增量是：对每个独立固定的球半径与正频率，在一个预先固定复角域的强解析小邻域内，排除 f0504 仍留下的任意严格内竞争体。这个判断不是世界新颖性结论；未读原文的范围仍为未知。C029 已有一类无限维近球已知体对任意竞争者的完整唯一性，C139 已有精确球的任意固定频率结论，均不能重新领取为新成果。

**比较对象的完整量词。** 沿用任务和[FC 规格](../../tasks/launch-20261021/N_FIXED_ANALYTIC_INNER_EXTENSION_PROBE.md)，设

\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\},
\]

其中点积为双线性点积。拟议结论为

\[
\begin{split}
&\forall k>0,\ d\in\mathbb S^2,\ a>0,\ c\in\mathbb R^3,\quad
  \exists\,0<\sigma<\infty,\ \varepsilon>0,\\
&\forall f\text{（在 }\overline{Q_\sigma}\text{ 的邻域全纯、在 }\mathbb S^2
  \text{ 上实值、}\|f\|_\sigma<\varepsilon\text{）},\\
&D_f=\{c+r\omega:\omega\in\mathbb S^2,\ 0\le r<a+f(\omega)\},\\
&\forall B\text{（原题任意合法光滑 CB）},\qquad
 [F_B(\cdot;d,k)=F_{D_f}(\cdot;d,k)]\ \Longrightarrow\ B=D_f.
\end{split}
\tag{A}
\]

范数是上述固定复角域上的 supremum；小量须保证正半径与合法光滑嵌入。数据始终是系数严格为一的 \(p=e^{ikd\cdot x}\) 与完整复 FF4，未增加任何物理入射。所有宽度、阈值及辅助固定半径必须在 \(f,B\) 之前选定，可依赖固定 \(k,d,a,c\)。这里的“任意频率”是**逐个固定频率**，不表示一个正邻域同时适用于所有频率，也不排除原问题允许的内部共振。

“竞争体任意”保留其原合法 CB 条件，包括自身有界、材料与完整边界连通、完整外域连通；取消的是额外的统一尺寸、近参考、解析性、球形、星形、属数、响应范数或谱先验。已知 \(D_f\) 则确实受径向近球限制，不能把它的拓扑自由度说成一般 CB。

固定正复宽度及其 sup 小量通过实球附近的 Cauchy 估计控制每个预先固定的有限阶实导数。这说明它能进入适当小的通常 \(C^1\) 或 \(C^3\) 邻域；反向并非其定义的内容。“每个壁各自解析且 \(C^1\) 小”没有给出共同 \(Q_\sigma\) 或该域上的小 sup 范数。因此 (A) 是一个无限维、但强解析拓扑下的已知侧邻域，不是全部 \(C^1\)-小解析形变。

**历史来源的直接包含、重合及未付部分。** 下表沿用已完成的原稿／原审来源卡，不把卡作者的原件阅读记成本轮新阅读。

| 来源 | 准确既有结论／前件 | 对 (A) 的比较 |
|---|---|---|
| [C029 最终 S5/P5](../../control/launch-20261021/C020_C029_POSITIVE_SCOPE_INTERFACE.md)，卡 §3 | 规范化 \(k=1,d=e_z\) 后，\(D=\Phi(B_4)\)，\(\Phi\) 为光滑全局微分同胚，在 \(|x|\ge6\) 恒等，\(\|\Phi-I\|_{C^3}\) 足够小。每个这样的 D 对所有原 admissible 竞争体唯一，竞争者甚至不要求 CB 的额外连通性。原证明已支付完整外域无零点及 \(\lambda_2(D)>1\)，允许非球、非解析 D。恢复原数据得到 \(B_{4/k}(c)\) 的相应邻域。 | **直接重合且在该尺度的正则性范围更宽。** 在 \(ka=4\)，缩小 (A) 的 \(\varepsilon\) 后，固定复角范数的小径向图属于这个既有 \(C^3\) 类；最短链是“Cauchy 实导数控制／固定径向环境延伸 → C029 S5”。旧邻域本身也包含其允许范围内的邻近半径，不能说它仅识别一个孤立半径。它没有给出独立任意 \(ka\) 的邻域。新结论不能称首次近球、首次非球、首次无限维或首次任意竞争者结果。 |
| [C139 B_all、P1/P2](../../control/launch-20261021/N_REFERENCE_WEAK_NODAL_BRIDGE.md) | 任意固定 \(k,d,a,c\) 的精确 \(B_a(c)\)，对任意合法 CB 竞争者完整唯一；不要求竞争者含球心、预先嵌套或满足第二谱隙。P1 是同一实际球场的完整去中心延拓，P2 排除起于其他正实半径的非恒定共同零曲线 germ。 | **(A) 的 \(f=0\) 已被直接覆盖。** 精确球唯一性与球场延拓都不是此次增量。原定理未给非零 f 的统一解析邻域；不能由精确球的 singleton fiber 自动推出其开放性。 |
| **原生接受 f0504a2b98a31670，parts 0–5** | 任意光滑参考的实际材料零延拓场有通常 \(C^1\) 形变下的 \(H^1\) 连续性。若参考满足独立 (W)：其实际复非零外域的每个完整连通分量无界，则实际响应／材料体积小量及其 \(C^1\) 实现迫任意不同匹配 CB 的 \(\overline B\Subset D\)，并令完整已知侧填充区 \(O_D\) 为空。球应用用准确 P1/P2 取得 (W)。同一阈值下，**已知 D 的真实嵌入壁至少一处非解析**才由 part 3 得完整唯一性。 | **提供 (A) 的完整外部竞争者归约，但不提供解析内壁分支的最终排除。** 强解析小量进入该 \(C^1\) 邻域的环境微分同胚接口须在整合中落实；这不是未知 B 的近邻假设。对 (A) 的解析 \(D_f\)，NA 条件不成立。因此不能仅以 f0504 已接受就宣称 (A) 已接受。 |
| **f0504 part 6／788781 的独立谱出口** | 参考另有 \(\lambda_2(A_0)>k^2\)，且已知 D 在准确的**闭对称差容量**邻域内，才有不需要 NA 的完整唯一性。f0504 明确未把这个谱出口扩到其新响应或通常 \(C^1\) 邻域。 | **有条件重合，不覆盖任意 \(ka\) 的 (A)。** 不能把小解析／小 \(C^1\) 位移直接替换成闭对称差容量小，也不能删掉严格谱前件。独立谱方法在其真实适用子类仍归旧成果。 |
| [C137 packet002](../../control/launch-20261021/C137_REMAINDER_AND_INNER_BUDGET_SCOPE.md) | 近某一固定单体的完整 outgoing 弱逆、原单位 p 的全部外球载荷与响应预算，只需该**单体**近参考。全核源误差及严格分离证书另需固定双体参考，同一个小 \(C^4\) 环境微分同胚移动两体与完整壳，并保留核／法向误差和方程残差两项。 | **单体正问题方法可复用；全纤维结论不被蕴含。** 不能错误地说外逆也需要双近邻；同样不能用已知外体的单体预算替未知内体取得预算，或取消全壳证书的双体前件。该来源未给 (A) 的任意 B 量词。 |
| [C142 主件](../../control/launch-20261021/C142_MAXIMAL_CONTINUATION_INTERFACE.md)与[完整 C0–C4 准则](../../control/launch-20261021/C142_WEAK_REFERENCE_SCOPE.md) | 精确椭球已知体对任意 CB 的结果已完成。可转移准则另要求准确坐标／例外集、整个复径向切口域乘全复二次曲面的单值实际延拓、全角增长、合法 ruling 切片及独立整层非零证书 C4，再消费实际可达墙与全边界。 | **已认证参考子类归旧；没有全体小 f 的直接包含。** 单靠小 \(\|f\|_\sigma\) 尚未支付 C0–C4。此次 FC 的固定有限复管不是旧准则的全乘积域，不能直接当成 C1/C2；旧四次壁指定全乘积延拓障碍也不否定有限复管或 (A)。 |
| [C043 phase031(B)](../../control/launch-20261021/C043_PLANE_DISTANCE_SOURCE_BUDGET.md) | 固定包围球内，已知障碍的**绝对容量**足够小，即对任意原合法竞争体唯一；原材料质量、完整源与换锚机制已经完成。 | **另有小体子类与下游机制重合。** 这里的小量是障碍本身的容量，不是任意正半径球周围的解析形变量；不能把它写成全部固定 \(ka\) 的近球结论。其在新消费者中的实际调用仍须按原范围归属。 |

由这些已读陈述，最短的**现有部分链**是

\[
\text{固定 }Q_\sigma\text{ 的小解析图}
\ \longrightarrow\ \text{f0504 的已知侧 }C^1\text{ 邻域}
\ \longrightarrow\ [B\ne D_f\Rightarrow\overline B\Subset D_f].
\]

在 \(ka=4\) 的充分小旧邻域，可以改用 C029 直接结束；在 \(f=0\) 可以改用 C139 直接结束。对一般固定 \(ka\) 的整个解析小球，**最后的严格内竞争体排除不是这条旧链已有的一步**。这是来源适用范围判断，不是重做该排除，也不判断新作者证明能否完成它。

**公开原始结果：复用已读版本，不为改换名称重读全文。** 完整原文的阅读位置及版本绑定见[先前 one-known 卡](N_one_known_shape_neighborhood_prior_scope_20261021.md)、[局部唯一性／稳定性卡](N_local_source_budget_literature_20261021.md)与[容量比较卡](N_one_body_capacity_uniqueness_sources_20261021.md)。下面是它们已经核准的原始定理范围，不由本轮搜索片段补写细部。

| 原始来源与精确定位 | 假设、结论与不包含 (A) 的原因 |
|---|---|
| Stefanov–Uhlmann, *Local uniqueness for the fixed energy fixed angle inverse problem in obstacle scattering*, Proc. AMS 132 (2004), 1351–1354；[作者稿](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)，Theorem 1，p.2，证明 p.3 | 任意固定 \(k,d\)，\(C^2\) 障碍且补集连通；**双方** \(O_-\subset O_j\subset O_+\)，\(|O_+\setminus O_-|<\omega_n k^{-n}\)，则同单波完整远场迫相等。三维阈值 \(4\pi/(3k^3)\)。法向图推论只需图高度 \(L^\infty\) 小，障碍仍属 \(C^2\)。没有小 \(ka\) 限制，却有双方共同包络限制；仅 \(B\Subset D_f\) 没有支付小差层。 |
| Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, Inverse Problems 28 (2012), 035007；[2012 final 的 arXiv v1 存档](https://arxiv.org/abs/1912.05139v1)，Theorem 1.2，p.3 | \(m=2,3\)，有界 \(C^2\) 声软障碍、完整外域连通；**双方闭包**包含于同一个连通开集 O，O 上有实 \(v>0\)、\((\Delta+k_0^2)v\le0\)。每个固定 \(0<k\le k_0,d\) 的单波完整数据在此类中唯一。O 可以无界，但比较域／正 supersolution 前件仍在；没有任意竞争体的先验自由。 |
| Sincich–Sini, *Local stability for soft obstacles by a single measurement*；[RICAM 2007-23 原稿](https://www.ricam.oeaw.ac.at/files/reports/07/rep07-23.pdf)，Theorem 2.3，pp.5–7；[2008 出版记录](https://doi.org/10.3934/ipi.2008.2.301) | 已读原稿在共同 \(C^{1,\alpha}\) 图册／直径控制、共同包络及 \(|D_+\setminus D_-|<4\pi^4/(3k^3)-h\)、\(h>0\) 下给单波完整远场误差到边界 Hausdorff 距离的对数稳定性。这是实际非线性结果，且只用一个波；缺的是任意 B 的比较类前件。没有读过 2008 排印版，原稿公式不冒称已逐字核对出版版。 |
| Elschner–Hu–Yamamoto, *Single logarithmic conditional stability in determining unknown boundaries*，Applicable Analysis 99 (2020), 725–746；[正式在线排印稿](https://my.nankai.edu.cn/_upload/article/files/b7/86/e529188948769fd00179fc2a96be/25a84742-ce78-48e3-8d2f-9681adb66590.pdf)，Theorem 1.2，p.4，证明 pp.14–15 | 采用已读正式收窄版：两壁为同一原点的星形 \(C^4\) 壁、有统一先验界，并有小尺寸或差层条件。去掉相应条件的后续出口增加入射方向或频率。不能把受限单波稳定性、或额外数据出口，换成 (A)。 |
| Honda–Nakamura–Sini, *Analytic extension and reconstruction of obstacles from few measurements for elliptic second order operators*，Math. Ann. 355 (2013), 401–427；[出版记录](https://doi.org/10.1007/s00208-012-0786-0)，Definition 2.1，p.405；Theorem 2.12，p.420 | 在论文的已知椭圆背景／共同环境域及完整外域连通条件下，**两候选完整壁均处处非解析**的 Lipschitz 障碍由固定方向、固定正频率的数据识别；自由背景对应原单位 p。本题 \(D_f\) 解析，且 B 无这项限制，故该定理不能支付 (A)。它也不能取代 9777 的准确整外壁解析性输入。 |
| Kirsch 1993 的形状微分接口与既读 Kress 说明；[原出处](https://doi.org/10.1088/0266-5611/9/1/005)、[读取卡](Kirsch_1993_shape_interface_20261021.md) | 导数由实际 outgoing 解及整壁迹 \(u'=-(a\cdot\nu)\partial_\nu U\) 给出。导数单射、有限参数局部可识别、正问题的解析依赖，都不是 (A) 的非线性全纤维唯一性；原有无限维局部结果仍不能取消 B 的邻近前件。 |

公开文献的常用远场归一化与 FF4 的固定非零因子不改变“完整复远场相等”。本次比较不以归一化差异制造虚假的未覆盖范围。

**仍未知的准确原文范围，以及本次检索边界。**

- Gintides 2005，[DOI](https://doi.org/10.1088/0266-5611/21/4/001)，全文此前未取得，本轮未重试。出版社摘要与既读 Ikehata 转述能确认共同球的严格第二谱机制、二维局部结果及有限入射方向的其他结果；不能代填该文全部定理编号、证明和未读推论，不能断言其全文绝无相关加强。其已核共同球／谱范围不是任意 \(ka\)、任意 B 的 (A)。
- Bruno–Reitich 1992、Bruno–Laurence 1996、Bruno–Reitich 1998 的正文仍依[既有原文访问卡](N_Bruno_original_joint_analytic_scope_20261021.md)记 **ACCESS_LIMITED / MISSING**。2001 作者章节的联合空间／形状解析性正面内容保留；三篇原文中的解析空间、深度、统一常数及证明页仍未核。本轮没有重启受阻来源搜寻，也没有把无法读取说成不存在 FC 估计或数学反证。即使一个正问题延拓定理适用，也还需独立核准其如何通向全纤维结论。
- 有限参数球／圆盘、阻抗球识别的检索命中，没有被登记为任意光滑竞争体定理。例如 [Liu–Zou 2007 的作者机构摘要](https://research.cuhk.edu.hk/en/publications/zeros-of-the-bessel-and-spherical-bessel-functions-and-their-appl-2/)讨论共振区域中的球／圆盘与单个观测数据；此次没有读其原定理，故不凭题名或摘要补签任意竞争类或解析邻域范围。单点源球识别也保留其点源数据，不能换成原单位平面。
- 公开检索中的全算子／多入射、多频、phaseless 附加参考球、介质／传输、角点／多面体及非紧周期表面结果均未当成 (A)。关于过定定解／Pompeiu 的近球结果也未被混同为当前散射测量定理。旧记录已有的 withdrawn 或已具体审出缺口的全局捷径不重新作为正面来源。

本轮做了 **2 次 arXiv theorem-search 与 5 组共 15 条公开网页检索**。两次 theorem-search 正常返回，主要命中多数据周期曲线、介质全远场算子或其他方程，不是服务故障，也不是本问题的否定答案。网页词组包括 `inverse obstacle scattering uniqueness single plane wave near sphere analytic arbitrary frequency`、`sound-soft sphere local uniqueness single`、`inverse scattering analytic obstacles local uniqueness`、`uniqueness obstacle near a sphere scattering`、`single far-field near-spherical uniqueness`、`obstacle uniqueness small perturbations single`、`single plane wave nearly obstacle uniqueness sphere`；另以 Schiffer／sphere／perturbation 筛查相邻表述。仅使用公开数学词，没有发送内部证明或作者稿。

没有出现有据可判断可能直接包含 (A)、值得在本轮展开的新原始论文。因此**新增全文阅读为 0 篇**，没有为凑够上限另读两篇无关论文；本轮原始摘要筛查与既有来源复用分别记账。此有限检索没有覆盖所有专著、未索引论文、付费全文或所有后续引文，不支持优先权／世界新颖性声明。

**可以向 main 报告的定性增量与限制。** 若整合证明最终通过完整审核，合适的表述是：“在每个固定任意 \(ka\) 下，已知体属于一个固定复角域上的充分小解析近球类时，其原单位平面完整远场在所有合法光滑 CB 竞争体中有 singleton fiber。”相对 C029，增量在独立任意 \(ka\) 的该类，而非更弱正则性或首次全竞争类；相对 f0504，增量在解析已知壁的严格内竞争体排除，而非其已付 \(C^1\) 响应连续性、外部竞争者归约或 NA 出口。

它与 f0504 的通常 \(C^1\) 邻域中非解析已知壁结论互补，却仍没有覆盖整个通常 \(C^1\)-小邻域的解析部分。没有频率一致半径、稳定性误差率、一般拓扑已知体、一般 CB/SC 闭合或密度／泛型结论。不能把局部邻域沿形状路径串接成一般 CB；相同远场的远隔端点没有附带一条同数据路径。

**本轮实际读取账本。**

| 对象 | 实际范围与信用 |
|---|---|
| 当前规格 | 指定 helper 任务、固定 PROBLEM、OPERATOR 的当前授权／偏好、GUIDANCE 当前优先级与 do-not-cite；FC 任务及整合任务全文，只用其目标、范数、参数顺序与分工。没有打开 FC、r2b23 或 a22 的证明。 |
| 旧比较笔记 | `N_one_known_shape_neighborhood_prior_scope_20261021.md` 正文及补读末尾 ledger；`N_one_body_capacity_uniqueness_sources_20261021.md` 1–70 与此前合并输出可见的 Ikehata／Stefanov–Uhlmann 范围；`N_local_source_budget_literature_20261021.md` 的完整比较／版本记录；Kirsch 来源卡；Bruno 原文访问卡。没有继承成个人原论文全文阅读。 |
| 历史卡 | C020_C029 的 81–131；N_REFERENCE_WEAK_NODAL_BRIDGE 的 1–85；C137_REMAINDER_AND_INNER_BUDGET_SCOPE 的预算表、单／双体边界及来源 ledger；C142_WEAK_REFERENCE_SCOPE 的 1–115；C142_MAXIMAL_CONTINUATION_INTERFACE 的 1–50；C043_PLANE_DISTANCE_SOURCE_BUDGET 的 1–46。未打开这些卡背后的历史 git 原 S/P/review，未运行证书。 |
| 原生已接受对象 | `fact_get(f0504a2b98a31670, with_proof=false)`；重点完整读取 theorem parts 0–6、物理／NA／形变定义与 predecessor 列表。旧 AUTHOR_UNVERIFIED 标头不覆盖原生 fact 身份。没有读取其 proof 或作新的门禁判断。GM 只作定位；大返回中未显示的内容不计阅读。 |
| 外部检索 | 上述 2 次 theorem-search、5 组网页检索；新题名只筛查可见原始摘要／记录，第三方片段不承重。没有新增全文下载、重复提取旧论文或新来源可用性保证。 |

唯一写入是本笔记。没有 fact／gate、actor／Goal、数学计算、私有工人记忆访问、根策略／阅读账本／GM／事实图修改、模型账户变更或对外发布。本有界来源比较自然完成。
