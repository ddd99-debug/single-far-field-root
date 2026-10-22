# 实际暴露横截角点：同一 Helmholtz 场的满邻域解析延拓核查

2026-10-21 UTC（北京时间2026-10-22）；sub2，SAME-home 有界来源／适用性调查。固定 PROBLEM、当前 GUIDANCE、完整176行 crossing_common_germ_rigidity_audit.md 已读。本文为 **ADVICE / HYPOTHESIS AUDIT**，不是原生事实或新验收。

**结论：该接口尚未由已读历史或本次原始文献支付。** R007/R008 的正面继续定理确实存在，但其实际 mixed collar、另一坐标在流体内部、开区间恒等式及非退化条件，不能直接用于两条真实原壁的暴露横截点。本次也**没有证明这种强化局部配置容许非解析 germ**；单相、调和、变量势或一特征面模型均不能冒充它的反例。准确结论是：现成定理的直接接入失败，原配置的延拓命题仍未决。

可以精确恢复一个正面接口：在实际配置下，**任一原壁的完整 germ 在交点解析，即足以取得所需延拓；反过来，所需延拓会使两壁完整 germ 都解析。** 因而未付部分可定位为交点本身的壁解析性／原场的统一解析估计。这是缺口的等价定位，不是向固定目标添加解析壁假设。

## 1. 精确配置：三个扇区，不是去掉一个点的圆盘

设 \(x_0\in\partial D_1\cap\partial D_2\) 是实际暴露横截点。保持原固定 \(k>0,d\)，\(p=e^{ikd\cdot x}\)，\(U_j=p+s_j\)，且完整复远场相同。取足够小的圆盘 \(B\) 和光滑定义函数 \(r_j\)，使

\[
H_j=B\cap G_j=\{r_j>0\},\qquad
\Gamma_j=B\cap\partial D_j=\{r_j=0\},\qquad
dr_1(x_0),dr_2(x_0)\text{ 线性独立}.
\]

\(H_j\) 各自是原场的真实光滑单侧域；\(x_0\) 不是任何 \(G_j\) 的内点。暴露性保证局部共同流体扇区 \(E_0=H_1\cap H_2\) 属于共同无界外域，故 \(U_1=U_2\) 于 \(E_0\)。于是可粘合

\[
U\quad\hbox{于}\quad
\Omega=H_1\cup H_2=B\setminus\{r_1\le0,r_2\le0\},\qquad
(\Delta+k^2)U=0\quad\hbox{于 }\Omega .
\]

被删去的是有内部的共同材料扇区，且其闭包含 \(x_0\)。它不是可直接作孤立奇点处理的集合。

| 已有信息 | 准确含义及边界 |
|---|---|
| 两个真实场 | \(U_j\) 在 \(H_j\) 实解析，从流体侧 \(C^\infty\) 到自身完整原壁，并在原壁为零；没有额外入射或 Cauchy 数据。 |
| 两条暴露零半弧 | \(\Gamma_1\cap H_2\)、\(\Gamma_2\cap H_1\) 是粘合域内部的零弧，除端点外可用真实内部解析场。每条原壁的另一半弧邻接缺失材料扇区。 |
| 完整共同形式 jet | 所有 \(D^\alpha U_j(x_0)\) 相等，由共同开扇区和单侧连续极限取得；共同形式级数满足 Helmholtz 递推，在两条完整光滑壁的形式 germ 上为零。没有收敛半径结论。 |
| 真实两实相 | 每个非零常数实投影 \(\Re(\eta U_j)\) 非平凡且在壁点有限阶；不以 \(U,iU\) 的形式独立冒充 \(\Re U,\Im U\) 独立。 |
| 角点退化 | 共同梯度消去两条不同壁切向，故 \(\nabla U_1(x_0)=\nabla U_2(x_0)=0\)，从而两原 \(q_j(x_0)=0\)。每个实相也如此。这不等于开弧上的零 Neumann 数据。 |
| 所求 CE | 存在 \(\varepsilon>0\)、\(V\in C^\omega(B_\varepsilon(x_0))\)，使 \((\Delta+k^2)V=0\)，且 \(V=U_j\) 于每个 \(B_\varepsilon\cap G_j\)。必须是同一原场、同一欧氏常系数算子。 |

共同 jets、有限阶和两相输入沿用 R001/R010 的高可信历史。未识别隐藏共同流体中的两场，也未添加 X0。

## 2. 已付历史与 CE 的准确分界

原件均来自供应镜像 materials/rethlas-history-20261021/repository.git 的固定树 **a3331d9111f12cbdccee1ec8171929016b26866d**。下表省略路径前缀 research/CB2D_UNIQUENESS/rounds/。保留原审查等级及限定采用，不因尚未成为本项目 native fact 而否认其数学基线。

| 正面历史 | 原假设、消费者 | 对实际 T 角点的核查 |
|---|---|---|
| R002 I/INTERFACE_CHECK.md §I；R007 A001 §1、§6 复用的临界零壁解析性 | 非零平面 Helmholtz 场在**满开邻域**存在；光滑嵌入零曲线处于真内部。signed-radius 与解析 IFT 处理临界点。严格嵌套时完整外壁确在内场的真实外域内。 | 支付暴露半弧上 \(x\ne x_0\) 的解析性，不支付端点。原文明确不由外壁解析推出内壁解析。 |
| R007 A001 §§4–6；R1_CONTACT_001/FIRST_REPORT.md | 原严格嵌套对，同一 \(S\) 的 good regular mixed collar，\((b,c)\in\Gamma_-\times G_-^*\)，原图、实际 lift/整数及非零 detector 导数。图跨 \(b\) 全纯、两完整 mixed 相跨接点全纯、物理场跨 \(b\) 解析三者等价；两特征臂按实际整层修正匹配。 | 这是**条件等价**，不从光滑 collar 自动得到三个性质。T 交点没有提供这样的 source-separated collar。其 physical corner 是复坐标 \((b,\bar b)\) 接点，不是两原壁交叉。 |
| R007 B002 §1；R1_B_CONTINUATION_003/FIRST_REPORT_003.md | 实际 regular mixed collar，另一坐标 \(c\in G_-^*\) 严格在内部，完整 fixed-end 历史，\(\Delta=qQ_{\bar q}-\bar qQ_q\ne0\)。支付壁、原图、密度、两相与物理场继续，包含实秩退化但 \(\Delta\ne0\) 的范围。 | 没有 T 到该 collar 的映射。即便试图在物理对角评价，\(q(x_0)=0\) 也不给非零 \(\Delta\)。原审查明确把两坐标同时到源壁的 corner 排除在 collar 构造外；半径不在 \(\Delta\to0\) 时统一。 |
| R007 A_DEGENERATE_004 §6；C_SINGULAR_004 §7 | **实际开区间**上 \(\Delta\equiv0\)、\(qABvh'\ne0\)，再分 \(P\ne0\) 或整个较小区间 \(P\equiv0\)；完整历史给 Schwarz 函数及原图继续。 | 保留成功的开弧机制；一个点的全 jets 或非孤立零集不等于开区间恒等式。角点 \(q=0\) 也不合非退化条款。 |
| R008 OPEN_P_ZERO_THEOREM_002 §§1、6–8；R2 PZERO_AUDIT_002 首报 | 原 regular mixed collar，固定 cut/END/整数；两相零式在整个源开区间成立；\(P\equiv0\)，且 \(q,A,v,\rho=\phi(b)-\bar b\ne0\)。全历史矩阵支付原壁、原图、密度和物理场继续。 | 物理对角有 \(\rho=0\)，角点还有 \(q=0\)；另一坐标内部性也缺失。§8 搬运保持的是已付正横向半径，不是从收缩邻域中产生统一半径。 |
| R008 E08；R1 FINITE_BASE_AUDIT_002 首报全文 | 原严格嵌套对的 \(S,R,\mu\)：每个有限 \(B\) 上 \(\max(\lvert z\rvert,\lvert w\rvert)\le B\Rightarrow \lvert R\rvert\le C_B\)，指定有限基底加权缺陷趋零。高层反证确实产生实际区间并取得一个解析源点。 | 已付有限基底对数界，不是所有物理边界点解析。其 regular/critical corner 是源乘积域端分类；不支付 CE，也不等于普通 corner 质量消失。 |
| R010 E10 | 真实两相有限阶、共同形式 jets、已审三／五阶正交几何条件；保留 \(C^\infty\) 壁与隐藏流体。 | 形式阶条件不升级为共同解析 germ。本次不重算。 |

R007 两臂机制已经解决了：**有实际 mixed 双臂延拓时**，如何保留正横向半径、完整非局部数据与实际层，把继续搬到物理点。本次不重复领取该机制为新发现。这里缺的是产生适用的双臂。

## 3. Primary theorem／hypothesis 表

| 原始来源、版本与读到的结果 | 真正要求与机制 | 本题适用性 |
|---|---|---|
| Costabel–Dauge–Nicaise，2010 Part I，Theorem 2.7.1(i)，pp.104–107；同作者 [1002.1772v3](https://arxiv.org/abs/1002.1772v3)，2011，Proposition 2.1 | 边界片本身解析，系数、边界算子和数据解析，系统椭圆并覆盖边界条件。嵌套开集估计及解析换坐标给统一阶乘界。纯 Dirichlet 的 \(\Delta+k^2\)、零边界值满足算子／数据部分。 | **条件正面接口。** 任一原壁的完整 germ 在交点解析，就可直接在其原单侧域应用；不必先处理粘合角域。缺的是该壁解析性。 |
| CDN，1002.1772v3，Definition 3.1、Theorem 3.2，pp.14–17；§8.1 | 直边扇区控制 \(r^{\beta+\lvert\alpha\rvert}D^\alpha u\)，证明按 dyadic 环片缩放。正文模型为齐次常系数系统，§8.1 说明解析系数／低阶项的多边形推广。 | **加权解析性不是顶点满圆盘解析性。** 权重允许解析尺度随距顶点缩小；原光滑曲壁展平也只给光滑系数。没有由 \(C^\infty\) 自动删除权重的结论。 |
| Savina，[1009.1262v1](https://arxiv.org/abs/1009.1262v1)，2010，Theorem3.1/(3.2)、§4.1–4.2、Remark5.6 | 所反射点附近需要解析 Schwarz germ 及其逆；Helmholtz 曲壁公式保留 \(V_1-V_2\) 决定的路径积分。§3开头另用 algebraic 一词；无论取该较窄表述还是引言的非奇异实解析设定，都不能省掉解析曲线 germ。 | 不从原 \(C^\infty\) 壁制造 Schwarz germ。另一零弧不令完整积分自动消失；各点已有反射邻域不保证端点统一半径。本文不依赖更强的 point-to-point 分类措辞。 |
| Kinderlehrer–Nirenberg，[1977](https://numdam.org/item/ASNSP_1977_4_4_2_373_0/)，Theorem2，p.377，证明pp.386–387 | \(C^1\) 自由边界、到壁 \(C^2\) 解、解析椭圆方程、Dirichlet 及**额外**解析边界律 \(g(x,Du)=0\)，基点 \(\nabla u\ne0\)、\(g_{p_n}\ne0\)。hodograph 固定自由壁。 | 实际交点所有实相梯度为零，额外解析边界律也未给出。Theorem1′ 的开弧零 Cauchy 数据及零 jet 上 \(F\ne0\) 同样不合齐次 Helmholtz 配置。 |
| Kinderlehrer–Nirenberg–Spruck，[1979 Part II](https://numdam.org/item/ASNSP_1979_4_6_4_637_0/)，Appendix Theorem A，pp.680–682 | 有限未知量的局部解析椭圆系统及完整覆盖边界算子；线性化冻结边界问题须无非零指数衰减模态。边界 coercive 估计给解析导数界。 | 尚无包含移动壁、两原场和全部原源响应的等价有限局部系统及覆盖估计，角点退化也未消解。不能把函数值完整历史直接当有限系统。 |
| Harvey–Polking，[Acta Math.125 (1970),39–56](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6102-11511_2008_Article_BF02838327.pdf)，Theorems4.2(b)、5.1–5.2 | 连续函数对局部有限 \(H^{n-m}\) 奇集的移除；或跨薄集合 \(C^{m-1}\)，且两侧已有 PDE；或整个光滑接口上至正常阶 \(m-1\) 的分布迹匹配，消去 Green 跳跃。 | 共同材料扇区有内部。三个扇区加一个点的全 jets，没有第四侧解及沿开接口的完整 Cauchy 匹配。不能先称其为 point defect 再移除。 |
| Hörmander，[Remarks on Holmgren’s uniqueness theorem](https://aif.centre-mersenne.org/article/AIF_1993__43_5_1223_0.pdf)，1993，§1，(1.2)–(1.4)，pp.1223–1224 | 完整开域上已有分布／超函数解，解析系数下 \(Pu=0\Rightarrow WF_A(u)\subset\operatorname{Char}P\)。椭圆性给内部解析；支撑余法向关系给唯一性。 | 这里缺的是满邻域上的同算子解。唯一性／microlocal regularity 不产生缺失扇区中的解，也不把点上相同无穷 jets 变成存在性。 |

这里的“两实相”不是 Bernoulli 两相自由边界问题中已给定的通量跳跃律；固定入射也不是一个额外的局部解析 Neumann 边界律。没有把此前 mixed-source/free-boundary audit 未付的覆盖条件宣称已解决。

## 4. 四种必须区分的继续

本节以 \(L=\Delta+k^2\) 记物理算子。

**有界变量势反射。** R001/R010 的保角半图奇延拓可用于有限阶／唯一继续。换坐标后势为 \(k^2|f'|^2\)，跨光滑壁反射后的系数一般不解析。这不是原欧氏平面的同一个 \(\Delta+k^2\) 穿壁延拓。

**Whitney 延拓。** 即使由兼容 jets 得到满圆盘上的 \(C^\infty\) 函数 \(\widetilde U\)，也只知道 \(L\widetilde U=0\) 于三个已有扇区。残余可支撑在缺失扇区闭包；点上全 jets 只给顶点平坦性，不给其在开扇区中为零。解析椭圆正则性需要后者。

**零延拓与接口匹配。** 把 \(U\) 向缺失区零延拓，在远离顶点的光滑边界段，零 Dirichlet 消掉双层项，但局部 Green 公式仍给

\[
L(\mathbf1_\Omega U)
=-\partial_{\nu_\Omega}U\,\delta_{\partial\Omega},
\]

其中 \(\nu_\Omega\) 指向缺失区。角点 \(q_j(x_0)=0\) 未消掉邻接开弧上的单层源。若另有第四扇区同算子解及两个开边上的完整 Cauchy 匹配，才可用上述移除／粘合定理；该解不存在于当前输入中。

**去心／sectorial-cut 移除。** 若已取得满去心圆盘解并能连续补到顶点，Harvey–Polking Theorem4.2(b) 的 \(n=m=2\)、有限 \(H^0(\{x_0\})\) 情形及内部解析性确能结束。当前缺失的却是一个开扇区。沿暴露半弧各点的解析继续，可能只给越来越薄的邻域；没有证明其覆盖缺失区的去心部分。复解析 edge-of-the-wedge 所需公共实边／复楔域，也不能直接从三个物理实扇区认领。

有限消失阶只控制最低非零 jet，不控制高阶导数的阶乘增长。即便单独证明形式级数收敛，仍须识别其和实际场；待排的平坦差不一定满足原壁 Dirichlet 条件，不能未经检查套 R001 的单侧有限阶结论消掉它。

## 5. 正面接口与第一未付箭头

在 §1 配置中，下列是已读标准定理和历史 signed-radius 条款的**条件性接口归纳**，没有另行登记为事实：

\[
\boxed{
\mathrm{CE}
\ \Longleftrightarrow\
\text{至少一条原壁的完整 germ 在 }x_0\text{ 实解析}
\ \Longleftrightarrow\
\text{两条原壁的完整 germ 在 }x_0\text{ 实解析}.}
\]

充分方向：直接在解析的那条原壁上用 Dirichlet 解析正则性。此时 \(x_0\) 是该原单侧域的光滑解析边界点。零 Dirichlet 数据解析，\(\Delta+k^2\) 的低阶项不改变覆盖条件。所得解析延拓在原开单侧域解 PDE，故在满邻域解同一 PDE；它在 \(E_0\) 与另一原场一致，再由局部连通域的唯一继续识别另一场。

必要方向：延拓不恒为零，至少一实投影有非零解析 germ。原壁零迹和 R002 I 的 signed-radius 结论使两条完整光滑零壁穿过临界点仍解析。没有推断两相成比例，也没有删去另一壁。

因此首个未付箭头为

\[
\boxed{\text{实际等全远场的三扇区场、共同全 jets、两真实实相及有限阶}
\ \Longrightarrow\
\text{至少一原壁在 }x_0\text{ 有完整解析 germ}.}
\]

一个足够而尚未取得的估计接口是在固定小原单侧邻域中对实际场证明

\[
\sup_{x\in H_j\cap B_\varepsilon(x_0)}|D^\alpha U_j(x)|
\le C A^{|\alpha|}|\alpha|!\qquad(\forall\alpha),
\]

其中 \(C,A,\varepsilon\) 固定，不随趋近顶点或导数阶改变。CDN Part I §1.1 解释了这类统一界怎样给收敛半径及原函数识别。每个有限阶各有一个界、或每个非顶点各有一个解析半径，都不足以代替它。对原光滑非解析壁，本次没有找到产生该估计的适用定理，也未证明两相约束给出一个退化自由边界系统的覆盖条件。

## 6. 非解析可能性与 worker probe

R007 A001 §7 已有**正 \(k\)** 下的光滑、不可全纯延拓 mixed-graph 诊断，原 contact 审查也覆盖它；不应重做。它只有一特征面接触，两反射相相同，缺少此处独立两实相及真实三扇区交叉。因此它反驳较弱口号，**不回答 CE 真伪**。本次没有构造新局部或物理反例。

已完成的共焦曲两相解析模型也不否定 CE：它恰有满邻域解析性。它表明即便 CE 成功，仍有真正弯曲交叉零弧与独立解。本次不重做模型，也不作有理角文献调查。

**没有得到新的、有明确正面机制支撑的 worker-ready 证明探针。** “证明 CE”或“证明壁在顶点解析”可以写成精确命题，但重述缺口不是新可行路线。再验收有条件的解析壁延拓也不会支付实际前件。因此不建议据本报告重派旧反射证明或为填补角色而派工。

若后续另有具体机制，合格的有界 probe 应瞄准 §5 的统一阶乘界，或缺失第四扇区的同算子解及两条开边上的完整 Cauchy 匹配。若做反压力检验，局部 witness 须同时保留固定 \(k>0\)、两独立实相、每个非零实投影有限阶、三个局部扇区、两完整光滑壁零迹与全共同 jets。仅调和、单相、变量势或形式模型不够；局部 witness 即便成立，也不自动实现原单位平面波及全外域出射条件。此段仅列验收边界，**没有发出任务或请求构造**。

## 7. 下游收益与保留历史

CE 若取得，T 角点可合法使用满邻域解析 nodal 结构、解析除法／局部理想，以及要求内部解析点的工具；两原壁可在该点作为真正解析零弧，而非只有形式 jets。

**CE 本身不会消灭交点。** 已知曲两相模型保留完整零集一致而不成比例的情形。后续仍需与原完整两源／全壁条件相关的排除，不能重新使用简单局部比例性或欧氏反射。

R001 完整单元、隐藏流体、有限阶实相及涡旋，R010 已审三／五阶条件，以及上述 R007/R008 正面机制均保留。C093–C095 的一般局部解析输入逆、同单位平面波下有限共同远材料照射及联合闭合，继续反对过强“任意局部两相输入不可能”断言；它们是三维、无横截点，不是平面角点实例。本次不重读其完整包，不重复椭圆 ACCESS／Hardy 审读，也不提 rationality 新假设。

## 8. 精确来源与阅读账本

### 项目和固定历史

GM 首次显式传 project 名的调用返回工具错误；使用本助手已固定项目、略去该参数后正常。未把失败调用视为没有历史。实际 gm_get 读 56d75b34a59f9ba7（crossing audit）及 929b0d854055c6f7（mixed/free-boundary applicability），两者是方向记录，不是事实。两次定向 fact 搜索未给 CE 精确命中；返回的源归一化／权重事实未冒充 CE，搜索也不视为穷尽事实图。

SURVEY 定向读解析壁、反射、R007/R008、T 和后续补记；planar_positive_history_coverage 读开头及 E07/E08/E10 范围／原件索引；mixed_source_free_boundary_applicability 读 §§4–6。固定问题、GUIDANCE 全文；OPERATOR 当前授权／语言偏好已读，长旧历史输出截断，不计未显示部分。完整 crossing audit 的末尾阅读账本另作未截断补读。

以下固定树副本在 subagents/sub2/reading_inputs/actual_corner/，由 git show 导出；未改历史原件。前缀均为 research/CB2D_UNIQUENESS/rounds/，行号指导出文件。

| 原对象 | 实际读段 | SHA256 |
|---|---|---|
| R002/results/lanes/I/INTERFACE_CHECK.md | §I全部，13–43；§II Cauchy 唯一性段定位 | 82b26f58160a90051dbec1908afb752260b5b0a3645b7dd232d411afd61fdb72 |
| R007/results/frozen/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md | 1–65、170–310；307–357检查弱诊断范围，不重新验证构造 | 7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5 |
| R007/results/frozen/R1_CONTACT_001/FIRST_REPORT.md | 1–80，限定对象、两臂半径挑战、准确 collar 等价 | 206f53a390c3ab852a5143d8688fdf158a986e71c3a7e8d047663bce9e6de39e |
| R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md | 1–70，非零 Delta 和完整域前提 | 8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb |
| R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md | 1–130，精确条件、排除双坐标 corner、点依赖半径 | 5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b |
| R007/results/frozen/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md | 255–325、430–445，有限根范围及开弧前提 | 1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633 |
| R007/results/frozen/C_SINGULAR_004/FIRST_REPORT_004.md | 307–350，两个开弧分支和非零条件 | 7a1ad3b659e18a5fcf26481ea98dfa1429b46e81746a851d2c0e02396c1125fa |
| R008/results/frozen/B_SINGULAR_002/OPEN_P_ZERO_THEOREM_002.md | 1–85、290–433，假设、Schwarz匹配、密度、两臂、首未付推广 | d5373fad84b5d187128b842472ddd1db52ee6674e79c22b8b4d0601f56216b96 |
| R008/results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/FIRST_REPORT_002.md | 1–80，审查绑定、条件范围、逐段重建定位 | 49f545ff0b1249347d1717a5d156852af88dff77ce975d41e5c438beb863564b |
| R008/results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/FIRST_REPORT_002.md | 全105行，有限基底链、取得解析点的实际机制、未覆盖范围 | a1ba2014bde2f08f702e260c6dd563bc4330ba45b64d9f1b7e8e205d56002e13 |

R001/R010 长链沿用完整 crossing audit 和指定高可信基线；没有重读全部五阶代数或运行脚本。上述是适用性阅读，不是全库重新审查。

### 公开 primary 来源与版本

新 PDF 和一次提取的同名 txt 在本项目 literature/papers/。既有 Savina、KN、KNS 直接复用。文件 hash 仅绑定来源，不是数学验收。

| 来源／精确版本 | 本次实际阅读与版本边界 | PDF SHA256 |
|---|---|---|
| CDN，Part I，2010作者稿，[原PDF](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf) | §1.1 (1.16)–(1.19)；Theorem2.7.1陈述与证明全文，pp.104–107。未重读其整章先行估计。文件 costabel-dauge-nicaise-2010-part-I.pdf。 | 768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c |
| CDN，1002.1772 **v3，2011-10-28**；M3AS22(2012),1250015 | arXiv版本页核对；Proposition2.1；Definition3.1、Theorem3.2及dyadic证明Step1–2；§8.1。先读作者站46页较早稿，发现v3为54页后重读对应段；正文采用v3编号，未混用旧Theorem1.1。 | 3cf557972809253c6d902fce3146741b1ce07de7c7786d16dc8674374a5a8182 |
| Savina，1009.1262 **v1，2010-09-07** | 版本页仅v1；§1、§3完整陈述与定义、§4.1–4.2机制、§5 Helmholtz说明。未重审全部核证明。发现2012正式版 DOI 10.1090/S0002-9947-2012-05462-6，AMS PDF访问403，故未声称读到正式版。 | 0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5 |
| Kinderlehrer–Nirenberg，1977正式扫描，ASNSP4(4),373–391 | Theorems1′/2 p.377原图实际查看；Theorem2证明pp.386–387；边界条件据原§1及已存note核对。没有把缺字OCR当公式。核对图 actual-corner-kn-p377.png。 | 0e2260f7f78ca3f6267cc3cfcfd77d13e96e39ea7c38ed2e1a7431411c9a4832 |
| Kinderlehrer–Nirenberg–Spruck，1979正式扫描，ASNSP4(6),637–683 | Appendix Theorem A及证明pp.680–682；Definitions3.1/4.1匹配条件通过已存applicability note核对，未冒称本次重读两定义原页全部公式。 | a4494f2a32e3163d7a302b2300f53c93fdb5707f909f36625d0d09a9d48309b9 |
| Harvey–Polking，1970正式扫描，Acta125,39–56 | §1定义；§4 Theorems4.1/4.2及证明；§5 Theorems5.1/5.2和Green跳跃证明至Lemma5.3，pp.48–50。不调用未读§6精细结果。文件 harvey-polking-1970-removable.pdf。 | ff0b50eac59d61b4878132848b49e550366b62b252eefd76309d8a869f0905e7 |
| Hörmander，1993正式扫描，AIF43(5),1223–1251 | §1全部、§2 Theorem2.1及随后角点余法向讨论，pp.1223–1226；只用§1明确写出的microlocal regularity条件，不声称重建整篇超函数证明。文件 hormander-1993-holmgren.pdf。 | f45c11d5d35193e635da5c60b66381f8ed089e0938f4d1318030ba6fe1d2e59c |

检索先 GM／SURVEY／固定历史，再作 theorem search：three-sector Helmholtz smooth crossing Dirichlet continuation；analytic continuation smooth crossing arcs。没有精确目标命中，主要相关返回以解析边界为前提的解析正则性转引。公开查询限定 smooth-corner continuation、matching jets、Schwarz完整反射、KNS、Harvey–Polking移除、analytic wavefront/Holmgren、CDN角点解析估计；弱命中不等于文献不存在。定向 correction/erratum 检索未找到影响所用条款的新勘误，不等于证明没有勘误。GUIDANCE禁用／修订文献没有被恢复使用。

本轮没有新actor、Goal、事实提交、数学计算、物理构造、角色分配、对外消息或发布。文件操作限于固定来源读取、公开文献下载／文本提取／单页查看及本说明写入。max/max2/max3/sub1/sub3的其他接口未进入。
