# 实际双源共同分量：小增长与函数独立性的有界筛查

2026-10-21 UTC；sub2，同一 helper home。执行项目 `tasks/helper_actual_source_common_factor_screen_20261021.md`。固定 PROBLEM／GUIDANCE、单个系数为一的平面波、完整实际源与全部隐藏流体不变。本文是 **advisory**；文献与本轮接口分析均未取得新 fact_id。

**结论：合格的新探针为 0；另提原目标方向也为 0。** 本轮核读的结果分别控制同一全局参数上的小增长系数、预先互素的多项式共同零点，或指数图的代数闭包维数。它们没有把实际双源的固定坐标切片增长变成沿原分量的增长，也没有从完整源与物理弧上非恒定的 \(\bar q/q\) 推出所需互素性／代数约束。这个判断只针对下列具体文献接口，不是“任何共同分量定理都不可能有用”，更不是原唯一性目标的否定结果。

上一份 240 行 `paired_source_finite_coordinate_ends.md` 的零探针裁决、偏离等模方向的原 \(\mu\) 尾部消费者及所有旧报告均保留。本文不会把已有失败改称新的“源刚性”或“Jacobian 机制”。

## 1. 已付入口与确切筛查对象

本轮通过 pinned `fact_get` 回读四项**完整接受陈述**，没有重读或重提它们的证明。

| fact_id | 本轮保留的正范围 | 不从中推出的内容 |
|---|---|---|
| `0e9e4b0317bb0e20` | 单坐标整个有界盘的指数平方根主控；原覆盖带 \(E_B(T)\) 的尾界；附条件的转移消费者。 | \(E_B(T)\) 的无条件充分衰减、原半次矩。 |
| `e4c1af8963ee1d40` | 原规范 \(R\)，同一原盘上两份全部奇异 Herglotz 测度相等。 | 原坐标有有限投影次数。 |
| `45afb76ace565c1e` | 两份奇异测度为零；上一报告已核过其完整双行联合无穷机制。 | 有限坐标端的统一横截性、源后复合的一致可积性。 |
| `62d3bf00a06845a8` | 任意假想不同等数据原对的实际入口，包括嵌套／非嵌套、选定分量与正规化、原盘、有限端点、同一实际整数、源边缘支配、零对数损失、两面的正 Green 均值。 | 整平面图、永久端、原半次矩或零 Mixed。 |

下文固定 62 的一次选定的 \(\Gamma,q,S,R,\pi,\mu\)。\(q=\partial_\nu U\) 来自原单位平面波；反射行使用同一物理问题的 \(\bar q\)。令
\[
\lambda=\frac{ik}{2}e^{-i\alpha},\quad
\eta=\frac{ik}{2}e^{i\alpha},\quad
p=e^{\lambda z+\eta w},\quad t_a=(z-a)(w-\bar a).
\]
在合法的有限源坐标图与大 \(w\) 扇区上选参考对数
\[
L_0=\log(z-a_0)+\log(w-\bar a_0),\qquad R=L_0+2\pi i n.
\]
同一连通图中 \(n\) 固定；不同原到达的整数不统一，跨图要同时转换参考对数。保留 62 的完整 \(J,E_k,E_k^c=E_k-iJ/2,l_a,l_a^*\)，记
\[
\begin{split}
S_\pm(z,w)&=\int_\Gamma\left[E_\pm(t_a)
 -\frac{J(t_a)}{4\pi}(L_0+l_a+l_a^*)\right]f_\pm(a)\,ds_a,\\
(f_+,f_-)&=(q,\bar q),\qquad(E_+,E_-)=(E_k,E_k^c),\\
H&=-\int_\Gamma J(t_a)q(a)\,ds_a,\qquad
H^\#=-\int_\Gamma J(t_a)\bar q(a)\,ds_a.
\end{split}
\]
两条实际恒等式为
\[
P_n=S_++\frac{in}{2}H=p,
\qquad M_n=S_-+\frac{in}{2}H^\#=p^{-1}.                 \tag{1}
\]
没有有限指数和替换连续密度，没有删除远端弧、隐藏流体、\(H\) 或 \(H^\#\) 的任何零点。

R008 MAIN003 §3 与上一报告的合法图估计给出，固定有限坐标范围内，完整系数至多为多项式／对数因子乘 \(e^{C\sqrt{1+|w|}}\)，而 (1) 还带 \(1+|n|\)。这里的“阶不超过 \(1/2\)”是固定参数切片／合法扇区的增长尺度；带对数的完整源不是自动定义在整 \(w\) 平面的整函数。把这个区别抹掉，已经会误用下面的小函数定理。

## 2. 两行兼容性真正留下的接口

用一个形式变量 \(X\)，记
\[
A_n=e^{-\lambda z}P_n,\qquad B_n=e^{\lambda z}M_n.
\]
两行可准确写作
\[
X-A_n=0,\qquad B_nX-1=0,\qquad X=e^{\eta w}.           \tag{2}
\]
消元恒等式是
\[
(B_nX-1)-B_n(X-A_n)=A_nB_n-1=P_nM_n-1.                \tag{3}
\]
这只识别两行的代数兼容性，没有用乘积替代原平面方程。它也不除以任何 Hankel 系数。

**本轮最具体的停止点是限制映射。** 在原共同分量上，(2) 强制
\[
A_n|_S=e^{\eta w},\qquad B_n|_S=e^{-\eta w}.           \tag{4}
\]
这里的限制均在与实际 \(n\) 配对的合法图上；(4) 不宣称存在全 \(S\) 共用的固定 \(n\)。若改用含原 \(R\) 的全局源函数，恒等式仍在，但切片估计中的层代价不能因此消失。
因此，若引入一个可使用 Nevanlinna 理论的共同全局参数 \(\tau\)，且 \(T_{e^{\eta w(\tau)}}\) 无界，则 (4) 中第一个系数的特征函数与指数完全相同。它不可能同时已经是该指数的小函数。要从实际源证明限制后仍有 \(T_{A_n}=o(T_{e^{\eta w}})\)，就是要支付一个排除输入；固定 \(z\) 的平方根增长没有支付它。

也不能先把所有解析 \(z\)-系数放进某个系数域，再无条件“代入 \(z=z(w)\)”。在环境中非零的 \(A_nB_n-1\) 可以在被研究曲线上恒为零；含其逆元的域无法如此特化。对固定 \(z\) 的函数独立性，不等于对变化的原 \(z(w)\) 的独立性。缺少的是实际源对这种特化／共同因子的限制，不是一个更响亮的独立性术语。

任务给出的 \(P=z,M=1/z,p=e^w\) 图，只用作上述逻辑检查：删去 \(z=0\) 的域允许由参数变化承载指数，而固定 \(z\) 切片看不到它。它不是实际 Helmholtz 源，也不是反例或本轮新构造。本轮所读定理没有提供一条假设，能从已付的实际源信息排除对应的补偿结构。

物理正规 \(q\ne0\) 弧上 \(\bar q/q\) 非恒定，真实排除了该弧上的常数相位密度比例。这是 R007／R008 的正输入。它尚不排除完整变换沿另一条复曲线满足非线性关系：两行有不同完整核、远端积分与共同对数层。沿图微分同时出现 \(z'(w)\) 和完整源导数；并不会自动成为对全体独立核测试的密度比例。非零的局部跳跃项也不等于完整导数无相消。

## 3. 三种参数域不能互换

| 对象 | 文献可能处理的正范围 | 原对象仍欠的输入 |
|---|---|---|
| 整平面亚纯图 \(z=z(w)\) | 若拉回系数确在共同参数上亚纯／整且为小函数，可使用小增长独立性；若有代数闭包约束，可用 Ax–Schanuel。 | 亚纯图本身不保证任意完整源复合仍亚纯或增长小；极点、源域与对数分支都要处理。若图在所有充分大 \(w\) 方向均留在同一有限合法图、同一层，才可用增长平面的射线比较；原入口没有这些条件。 |
| 一个永久端 | 可在已给参数域内使用单端估计或适当的局部代数定理。 | 端可以只覆盖等模方向附近；一个扇区／条带不提供整平面圆周特征函数，也不支付全部到达、跨图层数与原测度。 |
| 原正规化 \(S\) 及 \(\pi:\Delta\to S\) | 62 保留原分量、实际对数与原端点分布；局部可在非临界处取图。 | 局部图不推出坐标投影 proper、有限分歧、整平面参数或永久端。正规化在环境紧集上的 proper 性不等于 \(w\)-投影 proper。返回路径与不同到达层仍须保留。 |

这并不意味着“所有文献都需要全局图”：§4.3 的 Ax–Schanuel 本来可以作用于解析芽／解析分量。它在这里缺的是代数上界，而非先验 proper 投影。小增长类与代数类的缺口必须分别说明。

## 4. 新 primary 的具体接口

以下用 \(K_g=\{a\text{ 亚纯于 }\mathbb C:T_a=o(T_g)\}\) 表示小函数域，\(R_g\) 为其整函数部分；增长总在文献的**同一全局参数**上比较。各条只列本轮实际检查的定理，不把检索命中当作已读证明。

### 4.1 Guo：允许小增长系数，但限制后的小增长仍须先证

[Ji Guo, *Quotient Problem For Entire Functions with Moving Targets*, arXiv:1902.07879v2](https://arxiv.org/abs/1902.07879v2)，2020-01-30。

Lemma 3.2：整平面无零整函数 \(f_0,\ldots,f_m\)，\(f=[f_0:\cdots:f_m]\)。若每个非零系数 \(\gamma_j\in R_f\) 且 \(\sum\gamma_jf_j=0\)，则每个 \(i\) 均有 \(j\ne i\) 使 \(f_i/f_j\in K_f\)。证明在文中略去，注明由 Lemma 3.3 改写；本轮读了 3.3 的最小消失子和、约去公共零点及截断第二主定理步骤，未把“略去”记作已读完整证明。

Theorem 1.2 则处理由有限个非恒定整函数幂组成的两串有限和：两组生成元最大特征函数可比，系数在 \(R_g\)，除一个允许为零的常数项系数外均非零。若商对无穷多个正整数幂为整函数，或全部生成元无零且一次幂的商为整函数，则存在非零整数指数向量使生成元单项式属于 \(K_g\)。

**预期消费者：** 用指数与小系数的关系排除共同分量。**第一未付处：** 为原分量上的完整 \(A_n,B_n\) 建立所需参数域和小增长；(4) 表明这正是承重排除输入。用 \(p,p^{-1}\) 作两生成元时，结论还可能只重复 \(pp^{-1}=1\)。文献的幂指标不是源对数整数 \(n\)；连续源也没有变成有限指数和的已付表示。因此没有得到新探针。

### 4.2 Levin–Wang：共同零点估计使用互素性，不能供应它

[Aaron Levin–Julie Tzu-Yueh Wang, *Greatest common divisors of analytic functions and Nevanlinna theory on algebraic tori*, arXiv:1903.03876v1](https://arxiv.org/abs/1903.03876v1)，2019-03-09。

Theorem 5.1(a)：\(g_1,\ldots,g_m\) 是整平面无零整函数，\(g=(1,g_1,\ldots,g_m)\)；非恒定 \(F,G\in K_g[x_1,\ldots,x_m]\) **互素**，且每个非零整数向量 \(I\) 满足 \(g^I\notin K_g\)。则任意 \(\varepsilon>0\) 有
\[
N_{\rm gcd}(F(g),G(g),r)\le_{\rm exc}
\varepsilon\max_i T_{g_i}(r),
\]
例外半径集测度有限。(b) 的更强 \(T_{\rm gcd}\) 结论另需整小系数及 \(F,G\) 不同时在原点恒为零。5.2 的亚纯版本还要求足够大幂，不能把它换成实际层数。

本轮追读 5.7 的证明：共同理想的有限次数部分、由互素性取得的余维二／Hilbert 维数控制、系数乘积有限空间及移动目标估计。**互素性在证明起点，绝非证明产物。**

**预期消费者：** 让两行不能共享正维分量。**第一未付处：** (2) 在候选系数域上的限制合法性及互素性。形式上的 resultant 是 (3)，恰在实际分量上消失；(4) 又阻止免费的小系数声明。把两个互逆平面当作独立生成元还违反乘法非退化假设。该定理控制一变量函数的共同零点计数，不自动处理任意投影的二维源方程共同分量。没有新探针。

### 4.3 Ax–Schanuel：解析分量接口是真正的正项，代数上界尚无来源

[Jacob Tsimerman, *Ax-Schanuel and o-minimality*, 作者四页稿](https://www.math.toronto.edu/~jacobt/ASsketch.pdf)，全篇读完。

令 \(D_m\subset\mathbb C^m\times(\mathbb C^*)^m\) 为逐坐标 \(e^{2\pi ix}\) 的图。Theorem 1.2：不可约复解析 \(U\subset D_m\) 的乘法投影若不落在真子环面的陪集中，则
\[
\dim\overline U^{\rm Zar}\ge\dim U+m.
\]
Theorem 1.3 等价地令 \(U\) 为**代数**不可约 \(V\) 与 \(D_m\) 的连通不可约交分量，得到 \(\dim V\ge\dim U+m\)。其局部幂级数版本要求指数参数模常数的 \(\mathbb Q\)-线性独立，并给超越次数下界。

**正范围：** 不需先把原曲线变成整平面图。**预期消费者：** 两条源方程若给出足够低的代数维数上界，则与上述下界比较。**第一未付处：** 完整 \(J/E\) 积分给的是解析关系，并非这些指数坐标中的代数关系。切片阶 \(1/2\) 不等于代数性；新增完整源积分作为坐标，也会新增尚未受控的超越次数。\(p,p^{-1}\) 对应的两个指数本身线性相关。

作者的证明利用代数 \(V\) 的基本条带可定义性、整数平移计数和代数平移不变性；不能把其中的 \(V\) 无声替换成任意源解析集合。没有来自非恒定 \(\bar q/q\) 的代数上界，故这条确实适合解析分量的定理仍未产生本题消费者。

### 4.4 Huang–Ng：更贴近“解析依赖”的结果仍有前提与版本问题

[Jiaxing Huang–Tuen-Wai Ng, *Ax-Schanuel Type Theorems on Functional Transcendence via Nevanlinna Theory*, arXiv:1909.01018v1](https://arxiv.org/abs/1909.01018v1)，2019-09-03。

Theorem 3.3 的数据均在 \(\mathbb C^m\)：非恒定亚纯 \(g\)，\(\mathbb Q\)-线性独立的亚纯 \(\psi_i\)，\(T_{\psi_i}=o(T_g)\)，各 \(\psi_i g\) 整；若选定一组 \(\psi_i g\) 代数独立，则它们与全部 \(e^{\psi_i g}\) 代数独立。它仍需相同全局参数与增长输入。

3.5 试图把解析关系化为代数关系，另外要求各非恒定整 \(f_i\) 满足 \(m(r,f_i/f_1)=S(r,f_1)\)，且关系的整个幂级数系数和满足相应小增长。**本次实见的版本问题：** v1 第 9 页印作 \(\delta(0,f_1)=0\)；第 12 页证明在未获得多项式恒等式时推出同一等式，第 13 页却在 \(\delta(0,f_1)>0\) 下引用它。已用 PDF 页面图像确认，非文本提取丢失斜杠。本文不擅自把该条修成可调用定理；正式版全文未取得，不能断言正式版也有此问题。

即使获得可靠的正亏值版本，原 \(S\) 也未支付这些全局整性、比值邻近函数及全系数和条件。直接选互逆指数，其比值在整平面上仍有同阶增长；选固定切片系数则又遇到 (4)。它没有将“解析源关系”无条件升级为 Ax–Schanuel 所需代数关系。停止在这一具体接口，不再扩展泛函数超越性调查。

## 5. 原消费者与历史正项如何保留

上一报告 §§3–4 的两项区分完全保留。

* 对固定 \(\delta>0\) 及合法紧源弧 \(I\)，原 \(\mu\) 中
  \(b\in I,|c|>T,|\Re(\eta c)|\ge\delta|c|\) 的集合有指数尾界。这来自两行完整增长、被迫的大实际整数与原正实部 \(Q=1+R-2\log\rho\) 的 \(0<\theta<1\) 次矩，涵盖所有实际层；是旧接口的 advisory 消费者，不是新事实。
* 困难仍在随尺度收缩的等模方向邻域。令 \(\delta\downarrow0\) 不提供统一可积常数，也不控制原返回或 \(E_B(T)\)。本轮函数独立性文献没有补上这一步。

native45 的双行 Jacobian 成功使用 \(v\) 位于远离实际角零点的固定紧集、两坐标同时趋大及其奇异满测集上的层约束。有限 \(z\to b\)、\(|w|\to\infty\) 时，\(|E|\asymp\sqrt{|w|}\)、\(v\asymp E^{-1}\)，源偏移比 \((a-a_0)/(r_*v)=(a-a_0)/(z-a_0)\) 不再一致小。其零角处理也保留两坐标同时趋大的条件。已经消去的奇异满测集不能反过来供应大有限端点集合的层界。本轮没有重开 45，也没有把“证明这里 Jacobian 非零”当作机制。

| 历史正项 | 在本轮的实际作用 | 仍未支付的接口 |
|---|---|---|
| R002 实际 incoming Hardy 类／access | 原单位平面波的非零 incoming 类；合法中心／分支变换只加内禀 Hardy 项。 | 同数据内侧差会消去该类；尚无对任意假想不同原对强制保留非零总系数的全局访问关系。把此处再命名为“共同因子 obstruction”不是新方向。 |
| R007／R008 | 完整 Cauchy 历史、合法解析弧继续、两坐标均有限时的实际层界及物理密度非恒定相位；支持 §1–2 的准确源对象。 | 一坐标无穷时的全源刚性、限制后小增长或原层占据。局部跳跃不能删掉远端完整反馈。 |
| R012 一色全核 | 一色有限几何点源测试能消去该色全部核并固定原平面矩。 | 另一色的完整法向／体积项仍有成本；两色测试不能直接视作同一测试。已审过的交叉配对没有由此消去隐藏流体。 |
| C093–C095 | 局部输入、同一平面实际实现和全反馈的历史机制，提醒局部非零输入不能替代全局补偿排除。 | 不把三维的实现事实移植为二维结论；本轮未重证原语料，也未作物理构造。 |
| 实际源 annihilator／global architecture | 完整两条边界方程已识别实际源线、指标及辐射正性；旧架构已区分这些正项。 | 与完整环域核法向像的分离仍未建立；重述“找全局余核泛函”只是旧接口。 |

所以不另提一个只有名称不同的原目标方向。这里的零是有界筛查的停止裁决；不修改路线分配，也不主张停掉原项目。

## 6. 读取、版本与保存台账

### 6.1 项目证据

项目根目录为 `/home/ddd/src/Pharos/runtime/projects/sff2d-connected`；同一 helper home 为其 `subagents/sub2`。所读内容均限此项目、允许的部署技能和公开数学来源。

| 材料 | 本轮读取范围 |
|---|---|
| 固定控制文件 | 指定任务、项目根 PROBLEM、GUIDANCE 全文；OPERATOR 中报告语言偏好。home 内未置 PROBLEM／OPERATOR，使用同项目根文件，未创建或改写目标。 |
| 六份去重报告 | `paired_source_finite_coordinate_ends.md` 240 行；`full_source_joint_infinity_feasibility.md` 339 行；`source_curve_end_geometry_audit.md` 125 行；`angular_zero_control_audit.md` 252 行；`plane_annihilator_boundary_source_audit.md` 317 行；`global_source_architecture_1845.md` 191 行，均完整读取，截断段分次补读。 |
| 四项 native | §1 所列完整接受陈述；本轮不声称重读 native45 证明，其精确适用域取自已完整读过证明的上一报告。 |
| 历史辅助材料 | 本 home `reading_inputs/local_continuation_consumer/r8_main003.md` 1–120、180–282 行；`reading_inputs/r002_focal_transfer/hardy_intrinsic.md` 全 89 行；项目 `c093_c095_positive_interfaces.md` 的正接口段；`zero_loss_original_source_consumer_audit.md` 1–80 行；`two_color_joint_source_pairing_audit.md` 1–90 行及定向 R012 段；`planar_positive_history_coverage.md` 的 R012／E12 索引。后三类不标作全文重读。 |
| 检索边界 | 围绕 moving small coefficients／Borel、analytic gcd、Ax–Schanuel 的解析分量、analytic dependence to algebraic dependence 定向检索及版本核对；没有重做通用有限阶、Cartan、DCA、tract 或 Brownian/Hardy 调查。 |
| 工具边界 | 只读 fact／GM／检索及文件、下载与文档提取／渲染；未进行数学计算、提交事实、编辑 GM、增加 actor、分配工人或操作 Goal／模型／账户。一次带多余 project 参数的 GM 查询报错后以 pinned 参数读取，未把参数错误解释成数学或服务结论。 |

### 6.2 新 primary 与版本缺口

所有新 PDF、提取文本及 Huang–Ng 第 9 页核对图保存在本 home 的 `literature/papers/`；以下不把出版元数据当作已读正式全文。

| 文献 | 精确所读版本／页段与机制 | 正式版核对与限度 |
|---|---|---|
| Guo | arXiv v2，2020-01-30；开头至 Thm 1.2／Cor 1.3，§3.2 Lemmas 3.2–3.3（后者证明完整），unit 情形证明结尾。 | [Houston J. Math. 46(3) (2020), 627–650 官方目录](https://www.math.uh.edu/~hjm/Vol46-3.html)；正式 PDF 未取得，应用编号严格指 v2。 |
| Levin–Wang | arXiv v1，2019-03-09；§5.1 Thms 5.1–5.2／Cor 5.3，§5 的 Thm 5.7 陈述与证明，5.8 开头。 | [J. reine angew. Math. 767 (2020), 77–107，DOI 10.1515/crelle-2019-0033](https://doi.org/10.1515/crelle-2019-0033)，并核作者书目；正式下载失败，已移除本轮生成的零字节占位文件，未改旧文献。 |
| Tsimerman | 作者站当前无日期四页 `ASsketch.pdf`，Thms 1.1–1.3 及整个 §2 证明。其致谢说明早稿证明曾修订；本轮不使用未知早稿。 | [2015 书章，pp.216–221，DOI 10.1017/CBO9781316106839.010](https://doi.org/10.1017/CBO9781316106839.010) 仅核元数据；不把四页稿称正式六页版。Ax 1971 原论文仅核 [Annals 93, 252–268 记录](https://annals.math.princeton.edu/1971/93-2/p03)，没有声称读其原证明。 |
| Huang–Ng | arXiv v1，2019-09-03；Thms 1.2–1.5，3.3–3.5 及 §3.2 至 1.3 证明结束；3.6 证明、3.7 陈述与 3.5 证明已读。第 9 页条件经图像复核，见 §4.4。 | [Math. Z. 300 (2022), 1639–1656，DOI 10.1007/s00209-021-02848-x](https://link.springer.com/article/10.1007/s00209-021-02848-x)，online 2021-08-28；出版社仅开放预览，[HKU 记录](https://hub.hku.hk/handle/10722/322263) 无全文附件。不能确认预印本印刷问题在正式版中的状态。 |

检索未找到上述问题的单独公开更正；这只记录本次检索结果，不担保不存在后续修订。未读的被引定理、未取得的正式全文不列为已验证数学输入。

新 PDF SHA-256：

```text
d77951b21173ec820c3fed92ac9de0fb4b1148a3979bcdb193cf1f16c5211a93  guo-1902.07879v2.pdf
604ec0d5df64bbee3b424afb6653c57744f1d8775a5dc6a36abe6bb917747c83  levin-wang-1903.03876v1.pdf
2de685ebc5dad580437fa1efee45236f7eb9b847a2b008fdbc04c35d60a08cbc  tsimerman-2015-ax-schanuel-author.pdf
064af1c74ecf684efdfd970c07bda31c89003e8d3845b7a8a91b6dbaec041c91  huang-ng-ax-schanuel-1909.01018.pdf
```

六份指定旧报告在本轮读取前后哈希一致：

```text
ece82e90c27a8c3ce7de5e0b8dd5f392a7030c0bd5f4fe5fc04f1441617ae175  paired_source_finite_coordinate_ends.md
9ad7db19c6c71f3298e8e896b596f884d8eee2b2fd3e140338e0cbb4d6ad9dd2  full_source_joint_infinity_feasibility.md
2b690b0ae63682c1e0eb793dea86815a87c1643bc508f9bc53f3670609b1ae3f  source_curve_end_geometry_audit.md
e95f445ee8aeacedb831150e003777c278dfc8b7425bdcbd430dce0c1d82d81c  angular_zero_control_audit.md
d6e89aef591057fd9b66fc208a880fd1c2e2c0c845c0417d5177a812494659ad  plane_annihilator_boundary_source_audit.md
ddb3396e2d4a139c79ff50d7f0b8abeb23114cd3c53326556e27adde95d4fdcf  global_source_architecture_1845.md
```

本文新增于同一 home，并在项目 `literature/notes/` 保存同文副本供主线程读取。无旧结果覆盖，无外发。按指定任务在此停止本分支筛查。
