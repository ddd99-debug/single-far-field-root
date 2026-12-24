# 三维单远场 CB 唯一性问题 · 接手 AI 的研究地图

**PAUSED · OPEN · NOT_LEAN_FORMALIZED**

[径向能量、点心与纯入射代价](#un-20261225) · [交缝 Robin 与双相匹配](#cr-20261221) · [真实镜面迹与整圈校准](#mt-20261221) · [隐藏腔与镜像匹配](#hm-20261220) · [半转横截与径向临界区](#ht-20261220) · [纯平面波与固定几何](#fix-20261219) · [两带相位与有限衰减](#band-20261219) · [完整原题与通量检验](#global-20261219) · [闭合流线与散射分量](#n2sa-20261219) · [双壁外域辐射与壁压方向](#n2er-20261219) · [轴向通量与壁压次序](#n2af-20261219) · [压力反射与有限观测](#n2pr-20261219) · [跨壁层势与有限变号](#n2cs-20261219) · [零迹试函数与共同复零点](#n2vc-20261218) · [有序通量矩阵与精确谱壳](#n2of-20261218) · [转动通量与正压力矩](#n2rm-20261218) · [单壁积分与真实远场](#n2sw-20261218) · [轴上连续点源](#n2ax-20261217) · [单涡旋与纯入射](#n2sv-20261217) · [N₂ 起始阶段](#n2-20261217) · [严格嵌套 N](#nested-20261216) · [轴向结果](#axial-20261215) · [历次归档](#archive-20261214) · [合并索引](map-index.tsv)

<a id="un-20261225"></a>
## UN · 完整三维 CB 的径向能量与点心检验（2026-12-25）

**INCOMPLETE — OPEN，已暂停。** 一般 N、一般 X 均开放，无原题精确反例。冻结起点 607ef9a。只用预定系数一平面波，保留完整室谱和全部隐藏流体。

[本轮导读](research/cb3d-un-20261225/README.md) · [已审定理与证明](research/cb3d-un-20261225/radiation.md) · [第一条未证上界](research/cb3d-un-20261225/physical-gap.md) · [原始回执及订正](research/cb3d-un-20261225/audit.md) · [离线包](research/cb3d-un-20261225/CB-UN-20261225.zip)

1. 径向能量与奇异点心乘子把真实纯出射送回完整压力空间。在远场型的核上用内部 Rellich 恒等式证明正性，再用光学等式处理变号壁面权。任一上界违反严格必要条件即可排除匹配。实际排除族包括外壁任意充分小的光滑法图变化配内壁六参数调节、保持三重共振的严格嵌套体。共同附加入射有定量下界 (Q)。这份限定范围的整稿复审核验通过。
2. [闭链导数与循环](research/cb3d-un-20261225/flux.md) · [点心和外部动量](research/cb3d-un-20261225/point.md) · [种子修正量](research/cb3d-un-20261225/correction.md) · [内在距离与容量](research/cb3d-un-20261225/transport.md) · [埋壁比较](research/cb3d-un-20261225/authors/comparison.md)。这些是作者稿。独立优化后的埋壁余量朝不利于反证的方向增加。三叶、多叶试探态仅用于检查估计，不是物理反例。
3. 接手时直接看 (G)。不要把单片球波发散、等价矩阵、解析领圈内的第二个接触或正误差下降当作普遍排除。分离公共反射体少一份对侧室压力，混合入射则多一支入向通量。

<a id="cr-20261221"></a>
## CR · 交缝 Robin、两相压力与实际下降的代价（2026-12-21）

**INCOMPLETE — OPEN，已暂停。** 完整 CB、一般 N、一般 X、镜像、半转 T、轴向 N₂ 均未判定。只有下列各自范围内的数学结论。没有终局全链验收或 Lean 形式化。

[阶段首页](research/cb3d-cr-20261221/README.md) · [物理拼合及未证公式](research/cb3d-cr-20261221/physical-gap.md) · [按依赖阅读](research/cb3d-cr-20261221/reading-guide.md) · [审核边界](research/cb3d-cr-20261221/audit.md) · [逐次回执](research/cb3d-cr-20261221/review-index.md) · [离线包](research/cb3d-cr-20261221/CB-CR-20261221.zip)

本轮从冻结的 MT 接续，固定任意预定频率和方向、系数一的唯一平面波。只在单条正交交缝、没有隐藏共同流体的镜像构造中，将外包络的实际压力与同一个连通差室匹配。不要把该构造的几何条件推广到一般 X。最值得复用的是下列几组结论。

1. [robin](research/cb3d-cr-20261221/review-robin/manuscript.md) 的 R1–R13 给出实际整面两相误差与全复远场相等的双向等价。在任意重共振仍可求解。真实曲边上十个和次分辨 $V^2$，故每个正误差都能用一次实埋面形变下降，重算后仍能继续。斜率下界直接积分不足以支付全部费用。
2. [edge](research/cb3d-cr-20261221/review-edge/manuscript.md) 的指定五阶处理推迟首个可能的对数至十阶。径向试验起图本身的实际系数未定。[outer](research/cb3d-cr-20261221/review-outer/manuscript.md) 在另一件有完整二重谱的非旋转实体上检出非零项，排除该外包络的所有光滑单室补全。
3. [unattained](research/cb3d-cr-20261221/review-unattained/manuscript.md) 的 FA、WC、FBX 最直接检验无限代价。对一个先固定的外包络，实际全阶无对数，完整二重本征压力对整缝全阶相合。对任意有限步数，Robin、全模态压力、真切面迹和全远场四个平方损失可同时精确减半，非对称体积保正。允许改起始室。局部两相零图的失败仍排除该外包络的一切合法单室零点。
4. [actual-string](research/cb3d-cr-20261221/review-actual-string/manuscript.md) 的 JA、KA 在同一件实际材料上同时取得真单体场两相和完整模态对的整圈全阶校准，保持任给有限点的模态压力导数及任意长有限四项减半。起值可随路径变。勿与 [joint](research/cb3d-cr-20261221/review-joint/manuscript.md) 的交集外场 $Y$ 混同。
5. [motion-02](research/cb3d-cr-20261221/review-motion-02/manuscript.md) 的首个路径缺口为 HF.21。在一件尚未排除的安全几何上，令 $\tau=\sqrt\Phi$，需每次都能在 HF.18 的带宽费用内使真实加权迹在可控像空间的投影范数至少为 $c\tau^{1+\beta}$，$\beta<1$。若成立，非线性余项和分层求和给出光滑极限，拼合即可成为 CB 反例。[price-02](research/cb3d-cr-20261221/review-price-02/manuscript.md) 排除了由两个压力投影直接控制总误差的普遍做法。
6. **仅作者稿**。[DB](research/cb3d-cr-20261221/author/cr-20261221/distortion.md) 对同一个 FBX 外包络的任意有限畸变预算给出四个正下界和有限反查。[AB](research/cb3d-cr-20261221/author/cr-20261221/annular-bending.md) 在另列的局部环带条件下给显式累计代价。两者均未获原生独审。

历史回执中 minimum 和 price 的原版已停用。RI5 需 [reentrant-03](research/cb3d-cr-20261221/review-reentrant-03/manuscript.md) 的实际增量投影。工作进程未绑定、额度中断及修订未复审的材料见[问题表](research/cb3d-cr-20261221/findings.md)。[复现说明](research/cb3d-cr-20261221/reproducibility.md)列出计算与原始材料。旧 MT 及更早章节的路径、范围和索引行均保留。

<a id="mt-20261221"></a>
## MT · 2026-12-21 · 真实镜面法导、整圈复射流与临界预算

**INCOMPLETE — OPEN。** [本轮入口](research/cb3d-mt-20261221/README.md) · [物理缺口](research/cb3d-mt-20261221/physical-gap.md) · [证明导读](research/cb3d-mt-20261221/reading-guide.md) · [逐稿回执](research/cb3d-mt-20261221/review-index.md) · [离线包](research/cb3d-mt-20261221/CB-MT-20261221.zip)

* [整圈复射流](research/cb3d-mt-20261221/review-circle-03/manuscript.md)在一件真实非对称材料上实现全圈复压零、绕数一的横向斜率、全阶镜像射流、完整二重差室谱和无穷稀疏双端点复零。同一解的暴露镜像壁上仍有场值模大于 $1/2$，故远场严格不同。
* [单点预算与角质量](research/cb3d-mt-20261221/review-atom-02/manuscript.md)给出非匹配材料能承担的预算、共同起点采样表和极限权重。若一件合法非对称材料在可见直角交点处满足固定实相法导的全阶零条件 (9)，且壁的余项常数使 $\sum_j1/(j C_{2^j}^2)$ 发散，即能反证完整 CB。尚未实现。[临界源下界](research/cb3d-mt-20261221/review-cost-02/manuscript.md)限于特定返回算子。
* [整圈单实相与差室](research/cb3d-mt-20261221/review-rooms-04/manuscript.md)已通过独审。在真实单平面波下同时支付可和的零圆及横向余项预算。三重谱版本中第二相和差室角矩可到预定有限阶，下一角矩可给出独立的严格远场失配。
* [正侧壁限制](research/cb3d-mt-20261221/review-normal/manuscript.md)在整圆可达、正侧无额外交点及开弧条件下排除一类镜像等数据。抛物面形式射流相容仍允许非零平坦偏差。另有已审的[正侧对数律](research/cb3d-mt-20261221/review-log-02/manuscript.md)，不要求整圆通路，能辨别两壁均超出旧整盘估计的非旋转例。
* [差室导读](research/cb3d-mt-20261221/room-guide.md)和[审核与勘误](research/cb3d-mt-20261221/audit.md)区分可和动圆、有限第二相、差室角失配及全阶复构造。各版本分读。未作 Lean 形式化，归档暂停。

<a id="hm-20261220"></a>
## 2026-12-20 · 镜像交叠、隐藏腔与完整物理压力

**INCOMPLETE — OPEN，已暂停。** [本轮概览](research/cb3d-hm-20261220/README.md) · [证明阅读次序](research/cb3d-hm-20261220/reading-guide.md) · [第一条未证式](research/cb3d-hm-20261220/physical-gap.md) · [独审与勘误](research/cb3d-hm-20261220/audit.md) · [全部作者稿](research/cb3d-hm-20261220/author-index.md) · [计算复现](research/cb3d-hm-20261220/computations.md) · [离线包](research/cb3d-hm-20261220/CB-HM-20261220.zip)

本轮在一间有界共同流体和一个无界分支并存时检验整张外露面上的压力和孔口双迹。先读[题面](research/cb3d-hm-20261220/problem.md)。$M$ 翻转 $x$，$J$ 翻转 $y$，入射为系数一的 $e^{iz}$。以下四个范围分别使用各自的材料和定理。

* **入射直线。** [双室定理及证明](research/cb3d-hm-20261220/review-rooms/manuscript.md)通过[原生独审](research/cb3d-hm-20261220/review-rooms/verification.json)。对一类 $J$ 偶的半转材料，完整回返空间至少有两个实偶方向。对外露面上任意正面积集，实际压力传递已迫使入射测度与孔输入落在唯一一条复直线上。它需要反向单位原子和光滑修正，即使在正向球帽与全部预先给定的有限阶矩上表现得与纯波相同。纯波压力的 Picard 逆代价无穷。
* **整圈全阶仍不足。** [同一有限球树的零曲线](research/cb3d-hm-20261220/review-loops/manuscript.md)通过[原生独审](research/cb3d-hm-20261220/review-loops/verification.json)。放开 $J$，保留 $M$，入射恰是指定纯波，真正半腔接入混合边值问题。反射图上一个实分量精确消失，另一个在边缘平坦，有无穷条实秩二的精确复零曲线。每条子午线上仍有异号值。真实远场不等。
* **远端另有整面代价。** [全局检验](research/cb3d-hm-20261220/review-tree/manuscript.md)通过[原生独审](research/cb3d-hm-20261220/review-tree/verification.json)。分别处理正侧脱离室和真实打孔后与原孔盘连通的正室。必须同时核对负侧外压、正侧外压和返回。固定单球半径、稀疏相互作用和相应选参次序不能省略。范围见[审核记录](research/cb3d-hm-20261220/audit.md)。
* **固定实投影。** [原始 W5 全壁形导](research/cb3d-hm-20261220/review-w5/manuscript.md)通过[原生独审](research/cb3d-hm-20261220/review-w5/verification.json)。在该有限半转实体上，任意可见镜面开片和任意固定单位相位都能区分原始场的实标量倍与任意光滑实速度的形导。不存在精确的一步实修正。这一排除没有假设任何隐藏场相等。

[同体修订证明](research/cb3d-hm-20261220/review-same-02/manuscript.md)经[原生复审](research/cb3d-hm-20261220/review-same-02/verification.json)确认，局部无穷条零曲线和正室压力分离能同时出现在同一件打通正室的亏格一材料上。须在钻孔后重做混合求解。首稿驳回和改动见审核页。

仍需在另一合法装置上令 (Y24*) 的剩余实分量在整个开领圈恒零，并使其余暴露面的两迹与全部真实返回同时相容。在无界分支上的 (8) 只允许常相位。隐藏盘不能代替可见开片。更早 HT 的 [coverage 强弱误差复算](research/cb3d-hm-20261220/author/coverage-audit.md)为作者结论。完整 CB、一般 N、一般 X、半转 T 和轴向 N₂ 均未判定。

<a id="ht-20261220"></a>
## 2026-12-20 · 半转横截、两深度试验与近半波长径向匹配

**INCOMPLETE — OPEN，已暂停。** [本轮导读](research/cb3d-ht-20261220/README.md) · [第一条未证式](research/cb3d-ht-20261220/physical-gap.md) · [选参表](research/cb3d-ht-20261220/parameters.md) · [原生受审稿](research/cb3d-ht-20261220/review-tilt/manuscript.md) · [回执](research/cb3d-ht-20261220/review-tilt/verification.json) · [作者文档索引](research/cb3d-ht-20261220/author-index.md) · [离线包](research/cb3d-ht-20261220/CB-HT-20261220.zip)

任意预定 $k>0,d\in S^2$ 和系数恰为一的 $p=e^{ikd\cdot x}$。若两件不同的**共中心光滑正径向图**具有相同完整复远场，设 $W=k\max|a-b|$ 为归一化最大径向差，$V=k^3\min(|A|,|B|)$。则 $W>\pi$。当 $R=(1-\pi^2/W^2)^{-1}$ 充分大时，

$$
 \min\left\{\log V,\ \log\left(\max_{D=A,B}\sup_y k^3
 \int_{G_D\cap B_{1/k}(y)}|U_D|^2\,dx\right)\right\}\ge cR^{.01}\log R .
$$

[受审定理及核对](research/cb3d-ht-20261220/theorem-check.md)还在 §6 指定的每个倾斜极大点附近强迫真实自身场大值。包括嵌套和交叉，**不要求半转**。没有得到与尺度无关的宽度余量。作者后续的[共同场极限](research/cb3d-ht-20261220/author/directed-limit.md)仍缺真实外域放大上界，未纳入回执。

用 $\mathscr R$ 表示绕入射轴的半转。仍未给出合法 $A\ne\mathscr RA$ 且 $F_A(\omega)=F_A(\mathscr R\omega)$ 的例子，也未普遍排除。查阅反例工作请沿以下三条线索，均按作者材料处理。

* [两圈环室](research/cb3d-ht-20261220/author/spectrum-evidence.md)两次构造真双重谱，局域盒和整段带的完整模态空间仍有正压力失配。[形导](research/cb3d-ht-20261220/author/pressure-evidence.md)只有一条实主方向，不能代付正交实行。
* [共同内球出射级数](research/cb3d-ht-20261220/author/roots.md)达到整圈并根与统一围道，同一试验场在实性或外帽整壁条件上失败。[七个解析形状邻域](research/cb3d-ht-20261220/computations.md)另有区间证书和真场否决。
* [两深度构形](research/cb3d-ht-20261220/author/roots-evidence.md)在同一件有限实体上实现真双重谱和纯入射双相激发。[共侧修正](research/cb3d-ht-20261220/author/roots-side.md)使全远场差满足 $0<\|F_A-F_{\mathscr RA}\|_2\le P(L)e^{-5\sigma L/2}$。几何随深度扩大，严格正误差不能取成同一合法紧族的零点。

本段以 [7321a5d2](https://github.com/ddd99-debug/single-far-field-root/tree/7321a5d2aca6ced62a99476d2f90f97a220bf9c5) 为基线，见[历史版本核对](research/cb3d-ht-20261220/history.md)和[本轮状态](research/cb3d-ht-20261220/status.json)。原生 Rethlas 仅审核合并后的径向定理。CB、一般 N、X、轴向 N₂ 及半转等式均 OPEN。索引中的 HT- 前缀定位文件，HT: 前缀定位各原生账本行。未恢复长期 Goal。

<a id="fix-20261219"></a>
## 2026-12-19 · 指定纯平面波与固定正孔宽的实迹检验

**INCOMPLETE — OPEN，已暂停。** [本轮导读](research/cb3d-fix-20261219/README.md) · [整合定理](research/cb3d-fix-20261219/review-comparisonv2/manuscript.md) · [分项独审](research/cb3d-fix-20261219/review-comparisonv2/verification.json) · [物理断点](research/cb3d-fix-20261219/physical-gap.md) · [选参次序](research/cb3d-fix-20261219/quantifiers.md) · [离线包](research/cb3d-fix-20261219/CB-FIX-20261219.zip)

在非球外壁附近，真实三腔内体可对预先选定的任意有限块精确校准，且真实形变在该块满秩。但每次选定并冻结的这个紧盒都留下严格正的整面误差。实际高阶全局极小点不能满足 (8)，中心已经不满足 (11)。还没有另一组固定紧族满足 (4)。**先给有限块再选布局，不能换成一套布局覆盖所有阶数。**

本轮也排除了一类真实严格嵌套匹配。给定正净距、有限孔帽数及各项界，对一类开稠密的光滑母体，若内体保留母体壁面而只在充分小的这些面帽内开口，且口迹总变差受预定幂次控制，则任意合法包围体整壁上的总场模上确界有统一正下界。对接薄领圈且各腔开口组相隔的情形，可将迹假设替换为第二级起的谱距离界，或逐腔体积比两个半径 $\pi/k$ 的球的总体积小固定正量。各腔第一模允许共振。阈值依赖所列量和母体邻域。详见整合稿 (N)、(Q)、(V)，**不推出一般 N**。

首稿 (P4) 的外部体载荷支撑不充分，[驳回原件](research/cb3d-fix-20261219/review-comparison/verification.json)保留。以本轮最终稿明确的限制为准。CB、N、X、轴向 N₂ 均未决，没有终局候选或终局审核。

<a id="band-20261219"></a>
## 2026-12-19 · 两带相位与有限衰减

**INCOMPLETE — OPEN，暂停。** [本轮导读](research/cb3d-band-20261219/README.md) · [送审原稿](research/cb3d-band-20261219/review-pathv2/manuscript.md) · [分项回执](research/cb3d-band-20261219/review-pathv2/verification.json) · [断点](research/cb3d-band-20261219/physical-gap.md) · [离线包](research/cb3d-band-20261219/CB-BAND-20261219.zip)

在 [C095 订正估计](research/cb3d-band-20261219/history.md)的明确前件下，每个预定的有限 $S>0$ 都能选择初始两带密度，在同一 $[0,S]$ 内只调相位、按 $e^{-s}$ 衰减并移动两张完整物理壁，保持每一时刻的混合整列精确相等。固定壁则任意有限组连续实线性观测可解而整面失败。允许实形变时的全行估计来自减宽后的真实截面导数。首稿漏写实线性而被驳回。修订稿通过原生 Rethlas 条件性分项独审，未重审全部历史前件。

**接手时先核对量词。** 固定近球区和路长预算时，初始范数的必要与可达阶均为 $e^S$。更换初始密度延长时间，终点附加场仍不消失。首个未证步骤是固定起点走出近球禁区并保持真实整面等式。没有排除新的合法材料类。完整 CB、一般 N、X、轴向 N₂ 仍开放。见[状态](research/cb3d-band-20261219/status.json)和[量词](research/cb3d-band-20261219/quantifiers.md)。

<a id="global-20261219"></a>

## 回到完整三维 CB · 带源通量与真实零面 · 2026-12-19

**INCOMPLETE — OPEN · 已暂停。** 同列异体必使差异区单位源受困。尚缺任意异体对至少一侧能突破被困下界的独立物理上估。若能证明，即可排除同列。本轮未缩小尚开放的合法材料范围。

[本轮导读](research/cb3d-global-20261219/README.md) · [完整题面](research/cb3d-global-20261219/problem.md) · [量词对照](research/cb3d-global-20261219/quantifiers.md) · [分项证明](research/cb3d-global-20261219/review-network/manuscript.md) · [审稿范围](research/cb3d-global-20261219/status.json) · [第一缺口](research/cb3d-global-20261219/physical-gap.md) · [镜像反查](research/cb3d-global-20261219/reflection.md) · [离线包](research/cb3d-global-20261219/CB-GLOBAL-20261219.zip)

1. 通量稿 (12) 计算 $\lim_{\epsilon\downarrow0}\epsilon\mathcal R_\epsilon(g)$。真实非零分量作节点，正则内零面给边权 $\pi^{-1}\int|q|\,dS$，外球自由输出，真壁无通量。单体负部源下，零代价等价于非零集连通。
2. 指定纯平面给出出射辅助场的反向点值标定。引理 3 的 (11) 描述齐次总场修正的实零化子，包含被困室的截断总场。任意无散修正仍须满足各室净需求。没有由此得到 R2506 中附加入射的严格正值。
3. 双帽反射只检验一个暴露横截方案。整面局部控制的正交尾项未能反演。一般 N、X 及轴向 N₂ 均开放。历史 [反检验及订正链](research/cb3d-global-20261219/history.md) 区分多件材料的纯入射匹配与连通材料的混合入射匹配。

<a id="n2sa-20261219"></a>

## N₂ 的闭合流线与散射振幅超水平分量 · 2026-12-19

**INCOMPLETE — OPEN · 已暂停。** 同远场迫使 B 同轴碰轴，至少有一个低值。能否提高为两个仍开放。实秩一、实秩二均未整体排除。

[本轮导读](research/cb3d-n2sa-20261219/README.md) · [冻结题面](research/cb3d-n2sa-20261219/problem.md) · [历史范围](research/cb3d-n2sa-20261219/history.md) · [独审清单](research/cb3d-n2sa-20261219/status.json) · [剩余缺口](research/cb3d-n2sa-20261219/physical-gap.md) · [复算](research/cb3d-n2sa-20261219/checks.md) · [离线包](research/cb3d-n2sa-20261219/CB-N2SA-20261219.zip)

1. [单分量与能量](research/cb3d-n2sa-20261219/review-component/manuscript.md) 给出对每条闭流线的有向覆盖。唯一涡旋 O 旁的同一个真实 $|v_A|>1$ 分量承担严格超额下界，不能按未知块数平摊。由 A 壁外邻接的非零流函数分量选定整个壳子午域，故固定 A 至多有一个恰一低值的匹配 B。
2. [单曲线与真实层势](research/cb3d-n2sa-20261219/review-physical/manuscript.md) 用 O 固定复比例。指定双重谱位和内共同零点下，任一围 O 且闭盘紧含于正半径壳子午域的光滑简单闭曲线上，复差 $T-K$ 有非零核当且仅当完整复远场相等。共振由 O 处零值处理。一般严格单射仍待证明。
3. [带载圆盘与固定内体](research/cb3d-n2sa-20261219/review-example/manuscript.md) 在构造的正隙精确谱壳上给出 $\|K\|<0.99\,s_{\min}(T)$。[小圆口实秩二壳](research/cb3d-n2sa-20261219/review-aperture/manuscript.md) 给出相反的检验情形，二次型不定，保留相位的 $s_{\min}(T-K)$ 仍严格为正。不能从这些模型传给任意原壳。
4. [盲腔物理反检验](research/cb3d-n2sa-20261219/review-vortex/manuscript.md) 区分 R1697 的分层分离与新构造的任意多涡旋共用一块。判别使用分隔截面和抵达真实内壁的路径。球例只作浮点校准。

各分项独审均限于稿件明示条件。没有一般判定，也没有精确反例。

<a id="n2er-20261219"></a>

## N₂ 的双壁外域辐射与壁压相位方向 · 2026-12-19

**INCOMPLETE — OPEN · 已暂停。** 同远场必同轴碰轴，至少有一个低值。恰一低值时的实秩一、二均未整体排除。

[本轮导读](research/cb3d-n2er-20261219/README.md) · [冻结题面](research/cb3d-n2er-20261219/problem.md) · [历史去重](research/cb3d-n2er-20261219/history.md) · [独审范围](research/cb3d-n2er-20261219/status.json) · [原位缺口](research/cb3d-n2er-20261219/physical-gap.md) · [复算](research/cb3d-n2er-20261219/checks.md) · [离线包](research/cb3d-n2er-20261219/CB-N2ER-20261219.zip)

* [两壁矩阵](research/cb3d-n2er-20261219/review-matrix/manuscript.md) 取每条实模导数迹的独立出射解，匹配要求同一复结构。[平台腔与小孔](research/cb3d-n2er-20261219/review-shellv2/manuscript.md) 在精确谱位上比较两壁辐射。
* **任意精确双重谱基点。** [固定外体](research/cb3d-n2er-20261219/review-novel/manuscript.md) 可在任意内壁开片上作保谱形变，使横向行列式在至多八阶内非零。[固定内体](research/cb3d-n2er-20261219/review-outer/manuscript.md) 有六矩阵的二次下界。这些邻近非零参数可为实秩二。另见 [保持实秩一的条件与例子](research/cb3d-n2er-20261219/review-rank/manuscript.md)。邻近点排除不能回推起点。
* [完整压力核与单壁方向](research/cb3d-n2er-20261219/review-kernel/manuscript.md) 将整壁法向收缩与有限投影分开。方向结论有监测面或几何条件。

<a id="n2af-20261219"></a>

## N₂ 的轴向通量与壁压次序 · 2026-12-19

**INCOMPLETE — OPEN · 已暂停。** 同远场推出同轴碰轴及至少一个低值。恰一低值的实秩一、二都仍开放。

[本轮导读](research/cb3d-n2af-20261219/README.md) · [题面](research/cb3d-n2af-20261219/problem.md) · [独审范围](research/cb3d-n2af-20261219/status.json) · [依赖与去重](research/cb3d-n2af-20261219/history.md) · [缺口与止损](research/cb3d-n2af-20261219/physical-gap.md) · [复算](research/cb3d-n2af-20261219/checks.md) · [离线包](research/cb3d-n2af-20261219/CB-N2AF-20261219.zip)

* **先看固定单体。** [光滑凹腔](research/cb3d-n2af-20261219/review-direct/manuscript.md) 的实际侧壁压力有四个依序交替符号，能排除其作为任一壁的恰一低值匹配。[轴向流反向](research/cb3d-n2af-20261219/review-reversal/manuscript.md) 给非球背景。
* **通量与极限。** [合并证明](research/cb3d-n2af-20261219/review-combined/manuscript.md) 串接 [首返负通量配对](research/cb3d-n2af-20261219/review-flux/manuscript.md)、[分布轴源](research/cb3d-n2af-20261219/review-integrable/manuscript.md) 和 [单体有限例外高度](research/cb3d-n2af-20261219/review-growth/manuscript.md)。外壁轴向塌缩的几何排除与旧非扁平定理重叠。
* **有序窗口。** 用 [修订稿](research/cb3d-n2af-20261219/review-windowsv2/manuscript.md)，初稿因回折正则性被驳回。配合 [球例](research/cb3d-n2af-20261219/review-ball/manuscript.md) 的北轴下界，细延伸内体可迫使外壁塌缩，进而排除所有谱位。[任意竖线交点及贴近弧长](research/cb3d-n2af-20261219/review-vertical/manuscript.md) 仅用于实秩一。

<a id="n2pr-20261219"></a>
## 2026 年 12 月 19 日 N₂ 的单壁法向算子、压力反射与有限观测

**INCOMPLETE — OPEN**。[本轮导读](research/cb3d-n2pr-20261219/README.md) · [完整题面](research/cb3d-n2pr-20261219/problem.md) · [版本与审核](research/cb3d-n2pr-20261219/status.json) · [物理缺口及止损](research/cb3d-n2pr-20261219/physical-gap.md) · [复算](research/cb3d-n2pr-20261219/checks.md) · [离线包](research/cb3d-n2pr-20261219/CB-N2PR-20261219.zip)

- 两种实秩先看[有序稿修订版引理 4](research/cb3d-n2pr-20261219/review-orderedv2/manuscript.md)。四个小球瓣用细轴管连接，四个有序赤道带的压力实部交替。任一壁满足条件即可排除恰一低值匹配。复行的正确展开见引理 1，[初稿误号](research/cb3d-n2pr-20261219/review-ordered/verification.json)已单列。
- 实秩一先看[法向稿](research/cb3d-n2pr-20261219/review-normal/manuscript.md)的实核刻画及共同 W 推论，再看[有限行稿](research/cb3d-n2pr-20261219/review-rows/manuscript.md)的构造与任意指定材料谱序号的解析回折族。[球面反检验](research/cb3d-n2pr-20261219/review-sphere/manuscript.md)在首个 $j_1$ 根给出全实核，增加常数行后拼接下界 $1/5000$。
- [解析形变](research/cb3d-n2pr-20261219/review-analytic/manuscript.md)给出紧参数段上的统一有限行相对估计，并在假设存在单体例外时构造任意有限维的保持材料共振的排除族。[局部两两比较](research/cb3d-n2pr-20261219/review-local/manuscript.md)证明有限复角系数控制内壁面积积分与外壁上确界，内壁上确界另保留可能的极点值。
- 对任意幸存的已校准双重壳，尚不能迫使一壁的真实 $Z_D$ 严格正定。两个实秩分支都未判定。各分项回执仅覆盖明示范围，没有 N₂ 全链审核。旧长期 Goal、旧队列和 X 均保持暂停。

<a id="n2cs-20261219"></a>
## 2026 年 12 月 19 日 N₂ 的跨壁层势、压力次序与有限变号

**INCOMPLETE — OPEN**。[本轮导读](research/cb3d-n2cs-20261219/README.md) · [题面](research/cb3d-n2cs-20261219/problem.md) · [审核状态](research/cb3d-n2cs-20261219/status.json) · [缺口 U 与停机记录](research/cb3d-n2cs-20261219/physical-gap.md) · [离线包](research/cb3d-n2cs-20261219/CB-N2CS-20261219.zip)

- [精确闭包定理](research/cb3d-n2cs-20261219/review-density/manuscript.md)在实秩一已校准前提下给出匹配与失配的两种零化子。失配等价于两张源壁分别存在至多一次变号的非零有限组合。多重内域共振时保留两组有限补充行。长壁即使匹配也允许正组合。
- [显式构造](research/cb3d-n2cs-20261219/review-geometry/manuscript.md)用双极差与有限非极观测排除两类几何，含任意多次回折。[有序复核](research/cb3d-n2cs-20261219/review-ordered/manuscript.md)给两种实秩共用的非球相位面及其夹逼邻域排除。[三矩稿](research/cb3d-n2cs-20261219/review-moments/manuscript.md)给长壁也可用的误差门槛和内部有限差的构造。
- [载体加强](research/cb3d-n2cs-20261219/review-carrier/manuscript.md)把上轮的共同圆或轴区间加强为共同非退化轴区间，仍须零面积紧载体族非空。另有厚内体截面条件。
- 没有排除任一完整实秩分支。未证的 U 是在任意已校准幸存候选上独立构造所需有限组合。见[前件与查重](research/cb3d-n2cs-20261219/history.md)。两次返回同一缺口后停机，未开启 X 或旧 Goal。

<a id="n2vc-20261218"></a>
## 2026 年 12 月 18 日 N₂ 的两支试函数与共同复零点

**INCOMPLETE — OPEN**。[本轮导读](research/cb3d-n2vc-20261218/README.md) · [完整题面](research/cb3d-n2vc-20261218/problem.md) · [审核状态](research/cb3d-n2vc-20261218/status.json) · [缺口 J 与停机记录](research/cb3d-n2vc-20261218/physical-gap.md) · [离线包](research/cb3d-n2vc-20261218/CB-N2VC-20261218.zip)

- [固定高度与半径](research/cb3d-n2vc-20261218/review-fieldv3/manuscript.md)及[联合代价](research/cb3d-n2vc-20261218/review-jointv2/manuscript.md)适用于两种实秩。每个 $0<T<R_B-R_A$ 都要在 $\rho>R_B$ 出现实际总场的共轭高度零点。由同一内壁的真实压力、前向量及倏逝谱得半径排除区间。实秩一还要支付伴随场两行的角谱代价。
- [零迹试函数](research/cb3d-n2vc-20261218/review-trial/manuscript.md)给出异号支的定量谱下界和通量的严格扣除。[复接触](research/cb3d-n2vc-20261218/review-contact/manuscript.md)区分管边共同零值与更外侧仅属整实投影的实重根。
- [实伴随层势](research/cb3d-n2vc-20261218/review-companion/manuscript.md)把已对齐的匹配检验化为任一壁全迹及有限个标量，另有单点压力排除。[载体定理](research/cb3d-n2vc-20261218/review-source/manuscript.md)要求所有零面积紧延拓载体共有同一圆或轴区间，前提是该族非空且存在所述整实零壁。
- [原始依赖及旧结果](research/cb3d-n2vc-20261218/history.md)按冻结点 5470be9 核对。没有排尽任一实秩分支，未得合法精确反例。连续两次回到同一伴随零值缺口，按指令停机。没有开启 X 或恢复长期任务。

<a id="n2of-20261218"></a>
## 2026 年 12 月 18 日 N₂ 的有序通量矩阵与精确谱壳

**INCOMPLETE — OPEN**。[本轮导读](research/cb3d-n2of-20261218/README.md) · [完整命题](research/cb3d-n2of-20261218/problem.md) · [独审与版本](research/cb3d-n2of-20261218/status.json) · [离线包](research/cb3d-n2of-20261218/CB-N2OF-20261218.zip)

承接 37c63bf7。先读[有序 Gram、相位退化与绝对恢复](research/cb3d-n2of-20261218/review-orderedv2/manuscript.md)及[低阶转动压力](research/cb3d-n2of-20261218/review-pressurev2/manuscript.md)。将完整实模态角函数作为输入，可在候选相关的有限阶恢复复系数。实秩二有[长内体同时不定](research/cb3d-n2of-20261218/review-small/manuscript.md)及[回折外壁不超过 14 次的核违反](research/cb3d-n2of-20261218/review-kernel/manuscript.md)。实秩一见[整实模态、谱计数与单壁反射](research/cb3d-n2of-20261218/review-rank/manuscript.md)及[有精确双重谱位和光学等式仍违反混合项的构造](research/cb3d-n2of-20261218/review-opticalv2/manuscript.md)。上述实际壳族均被排除。

[局部形变证明](research/cb3d-n2of-20261218/review-local/manuscript.md)在任一假想匹配处给出任意多条独立有限阶通量约束，维持精确谱位，容许回折及降秩。仍允许原基点存在。[最后未证比较 (Q)](research/cb3d-n2of-20261218/physical-gap.md)需要同一分隔函数下的出射 Gram 下界超过完整消迹代价。按两次返回规则暂停。请保留[历史对照与归一化](research/cb3d-n2of-20261218/history.md)，不要把局部余维、数值复算或必要条件包装成 N₂ 判定。

<a id="n2rm-20261218"></a>
## 2026 年 12 月 18 日 N₂ 的转动通量与正压力矩

**INCOMPLETE — OPEN**。[阶段导读](research/cb3d-n2rm-20261218/README.md) · [完整命题](research/cb3d-n2rm-20261218/problem.md) · [独审范围](research/cb3d-n2rm-20261218/status.json) · [离线包](research/cb3d-n2rm-20261218/CB-N2RM-20261218.zip)

承接 6692e9f4。[转动通量 (R1)–(R2)](research/cb3d-n2rm-20261218/review-rotationv2/manuscript.md)给出三项真实压力矩的绝对值。先看[几何定理 P1–P3 和 G1–G4](research/cb3d-n2rm-20261218/review-geometryv2/manuscript.md)。四个轴向高度迫使同一二次多项式三次变号，排除满足一阶条件 (P) 的双壁及固定对的双侧包含邻域。精确椭球已有覆盖，见[历史比较](research/cb3d-n2rm-20261218/history.md)。[同点微分积分](research/cb3d-n2rm-20261218/review-jets/manuscript.md)在假设匹配的完整实轴对称二重空间上恢复绝对复振幅。

一般壁看[全纯矩和有限对偶](research/cb3d-n2rm-20261218/review-upperv2/manuscript.md)、[角方差](research/cb3d-n2rm-20261218/review-angular/manuscript.md)及[按壳模态标定的截面上界](research/cb3d-n2rm-20261218/review-link/manuscript.md)。[回折反检验](research/cb3d-n2rm-20261218/review-folds/manuscript.md)中几何依赖预定有限轴点，放宽的正测度没有实现物理场。仍缺[对所有候选的比较 (G-R)](research/cb3d-n2rm-20261218/physical-gap.md)。转动初稿漏列公共壳解轴对称条件，包括该句的旧合并稿均已被替代。保持暂停。

<a id="n2sw-20261218"></a>
## 2026 年 12 月 18 日 N₂ 的单壁有序积分与真实远场

**INCOMPLETE — OPEN**。[阶段导读](research/cb3d-n2sw-20261218/README.md) · [完整命题](research/cb3d-n2sw-20261218/problem.md) · [审核范围](research/cb3d-n2sw-20261218/status.json) · [离线包](research/cb3d-n2sw-20261218/CB-N2SW-20261218.zip)

承接 5edff6c3。先读[单壁公式 (1)–(4)](research/cb3d-n2sw-20261218/review-wall/manuscript.md)，再读[逐壁余量和同一远场的格点下界](research/cb3d-n2sw-20261218/review-grid/manuscript.md)。[尺度排除](research/cb3d-n2sw-20261218/review-size/manuscript.md)的式 (21) 要求两壁相位跨度和至多为 $\pi$。其余情形须保留 (19) 或 (20) 的相应条件。[多源核修订稿](research/cb3d-n2sw-20261218/review-kernelv2/manuscript.md)给出单源全部失效时仍成立的连续核判据。[长壁和整圈检验](research/cb3d-n2sw-20261218/review-long/manuscript.md)区分向量锥条件和跨壁非负性。

[偶极子与双壁修订稿](research/cb3d-n2sw-20261218/review-extrav2/manuscript.md)保留真实远场、压力相位导数和两个单壁余量，在上一阶段 (16) 右侧增加除孤立点外严格为正的一项。只引用 kernelv2 和 extrav2 对应的修订结论，勿引用 kernel、dipole 或 extra 旧稿。[未证比较 (G)](research/cb3d-n2sw-20261218/physical-gap.md)仍缺相反方向的物理上界，有限网格的符号不够。没有 N₂ 全链证明或合法精确反例。保持暂停。

<a id="n2ax-20261217"></a>
## 2026 年 12 月 17 日 N₂ 的两壁相位与轴上连续点源

**INCOMPLETE — OPEN**。[本阶段导读](research/cb3d-n2ax-20261217/README.md) · [命题](research/cb3d-n2ax-20261217/problem.md) · [独审范围](research/cb3d-n2ax-20261217/status.json) · [离线包](research/cb3d-n2ax-20261217/CB-N2AX-20261217.zip)

承接 5f6557a6 的单涡旋分支。[整圈二次型](research/cb3d-n2ax-20261217/review-circle/manuscript.md) 保留两壁混合项和自由轴补偿原子。[物理远场](research/cb3d-n2ax-20261217/review-physical/manuscript.md) 与[单体检验](research/cb3d-n2ax-20261217/review-sweep/manuscript.md) 给出联合采样、移动圆盘和长壁惯性限制。重点读[跨半圆的统一不等式](research/cb3d-n2ax-20261217/review-jet/manuscript.md)和[两端角区间修订稿](research/cb3d-n2ax-20261217/review-capv2/manuscript.md)，角度下界初稿已驳回。

[两组源的下确界](research/cb3d-n2ax-20261217/review-trace/manuscript.md) 为零。[固定内体出射迹的余量](research/cb3d-n2ax-20261217/review-graph/manuscript.md) 则有正下界，依赖几何和归一化。两种测试空间不能互换。[最后两次物理代入](research/cb3d-n2ax-20261217/physical-gap.md) 均未证明真实纯入射必违反这些必要条件。没有合法反例，保持暂停。

<a id="n2sv-20261217"></a>
## 2026 年 12 月 17 日 N₂ 单涡旋分支与指定纯入射

**INCOMPLETE — OPEN**。[本阶段导读](research/cb3d-n2sv-20261217/README.md) · [命题](research/cb3d-n2sv-20261217/problem.md) · [审核范围](research/cb3d-n2sv-20261217/status.json) · [离线包](research/cb3d-n2sv-20261217/CB-N2SV-20261217.zip)

[边界相位同胚](research/cb3d-n2sv-20261217/review-boundary/manuscript.md)和[完整出射判据](research/cb3d-n2sv-20261217/review-outgoing/manuscript.md)已独审。[有序远场矩](research/cb3d-n2sv-20261217/review-moments/manuscript.md)排除了外壁按包含关系足够接近任一固定球的目标壳，无须互补边界符号条件。[双壁实残差](research/cb3d-n2sv-20261217/review-rank/manuscript.md)的秩为二当且仅当发生匹配。一般壳仍缺少[指定方向的严格排除](research/cb3d-n2sv-20261217/EF-gap.md)。本阶段独立归档，保持暂停。

<a id="n2-20261217"></a>
## 2026 年 12 月 17 日碰轴严格嵌套 N₂

**INCOMPLETE — OPEN**。[本轮导读](research/cb3d-n2-20261217/README.md) · [完整命题](research/cb3d-n2-20261217/problem.md) · [四次尝试的缺口](research/cb3d-n2-20261217/native/n2/failed_paths.jsonl) · [离线包](research/cb3d-n2-20261217/CB-N2-20261217.zip)

若同远场且恰有一个较低轴对称本征值，[强化二分](research/cb3d-n2-20261217/review-g4/manuscript.md)推出 $k^2$ 恰为二重，每个实投影在开子午域内都没有闭合节点线。变号双涡旋分支已排除。[结构定理独审](research/cb3d-n2-20261217/review-g4/verification.json)通过。严格同号的单涡旋分支仍未排除，[两壁出射检验](research/cb3d-n2-20261217/P2-radiation.md)尚未给出矛盾。N₂ 和一般 N 均暂停。

<a id="nested-20261216"></a>
## 2026 年 12 月 16 日一般轴向严格嵌套 N

**INCOMPLETE — OPEN**。按操作者要求暂停。固定系数一的单平面波，$\overline A\subset B$，A 绕平行入射方向的轴旋转不变。B 的同轴性从真实场推出。覆盖碰轴和离轴的合法障碍物。一般 N 仍未判定，没有精确反例，没有完整候选进入独立全链审核。旧长期目标和 X 均未启动。

| 优先阅读 | 本轮研究原稿的范围 |
|---|---|
| [完整压力与出射配对](research/cb3d-nested-20261216/NPJ57-exact-pair.md) · [严格差值](research/cb3d-nested-20261216/NPJ57-strict.md) | 双壁间正则化辐射代价的差值有严格量级。这个量不同于实际纯入射压力到壳层法迹像的距离。 |
| [共同修正的抵消](research/cb3d-nested-20261216/NPJ57-all-orders.md) · [交叉检验](research/cb3d-nested-20261216/NPJ57-mixed.md) | 共同光滑修正对上述差值的影响小于任意固定负幂阶。离开极点的交叉配对仍能测出附加入射，缺少从壳层条件迫使该量为正的证明。 |
| [真实壁面扰动](research/cb3d-nested-20261216/NVP56-actual-corrugation.md) · [有限点反检验](research/cb3d-nested-20261216/NHC56-finite.md) | 远场收敛与任意有限点的精确检验仍不足以得到两张真实完整零壁。 |
| [条件性延拓估计](research/cb3d-nested-20261216/N-exponential.md) · [路径长度限制](research/cb3d-nested-20261216/N-discount-record.md) | 单叶有限扩张等前件只在特定延拓情形下使用。长路径和频率相消仍未排除。 |

[详细导读与未证步骤](research/cb3d-nested-20261216/README.md) · [57 轮失败归因](research/cb3d-nested-20261216/rounds.md) · [原稿索引](research/cb3d-nested-20261216/manuscripts.tsv) · [暂停状态](research/cb3d-nested-20261216/STATE_DELTA.json) · [离线包](research/cb3d-nested-20261216/CB-nested-N-20261216.zip)

在合并索引按路径前缀 `research/cb3d-nested-20261216/` 筛选。下方的独立核验结论属于先前各自的数学命题。

<a id="axial-20261215"></a>
## 2026 年 12 月 15 日轴向独立阶段

固定任意 $k>0$、单位方向 $d$，唯一入射为系数一的 $e^{ikd\cdot x}$。参考体绕平行于 $d$ 的轴旋转不变，竞争体的同轴性由真实方程推出。两体保留原题的连通材料、完整光滑单侧边界与连通自身外域。历史数学基线为 [c6c6416 的导读](https://github.com/ddd99-debug/single-far-field-root/blob/c6c6416a2a35d112d3bf56412c0e37d8910d69b1/map.md)。

| 建议阅读顺序 | 结论和适用范围 | 对应原件 |
|---|---|---|
| 1. 轴向环窗排除 | 允许窗口缩小、不受限的内侧增益以及极限自由区被困。证明从真实场取得局部轴正则性，再用两套下降流产生矛盾。 | [完整证明](research/cb3d-axial-20261215/axial-annulus.md) · [独立回执](research/cb3d-axial-20261215/annulus-review-01/verification.json) |
| 2. 全尺度子午面非扁平 | 不同同列对的闭子午截面在任意位置、方向与允许尺度都有统一相对宽度下界。严格嵌套检验外层材料，暴露横截把隐藏共同流体计入截面。 | [修订稿](research/cb3d-axial-20261215/nonflatness-v2.md) · [独立回执](research/cb3d-axial-20261215/nonflat-review-02/verification.json) |
| 3. 两类参考体唯一性 | 参考体有足够长且细的轴向延伸部，满足实心截带或带贯通轴孔的截带条件。排除任意合法竞争体，包括从外部包住突出部的竞争体。 | [精确几何条件和完整证明](research/cb3d-axial-20261215/reference-theorem.md) · [独立回执](research/cb3d-axial-20261215/reference-review-01/verification.json) |

离轴初稿的下降流可能在无界共同外域内提前停止。修订稿利用右侧分支上的统一界同时缩放两套实检验场，证明负停止值在首次过壁后才可达到。[失败回执](research/cb3d-axial-20261215/nonflat-review-01/verification.json) · [逐项审核](research/cb3d-axial-20261215/audit.md) · [其他失败路线及反检验](research/cb3d-axial-20261215/countertests-and-gaps.md)

一般严格嵌套 N 和暴露横截 X 仍为 OPEN。第一条未证推论是从一般合法双壁的整壁数据与指定纯入射得到独立于薄窗的矛盾。R2506 的纯入射检验在 X 中仍分别用于两侧。真实场只在无界共同外域和已证的局部重叠区域识别。[依赖与纯入射核对](research/cb3d-axial-20261215/dependencies-and-purity.md) · [暂停状态](research/cb3d-axial-20261215/STATE_DELTA.json)

本阶段条目可在 [map-index.tsv](map-index.tsv) 按路径前缀 `research/cb3d-axial-20261215/` 筛选。原稿和回执由 `AX-ANNULUS`、`AX-NONFLATNESS`、`AX-REFERENCE` 串联。检索原生研究项可用 `AXF1` 至 `AXF3`。条目中的摘要是对应文件的 SHA-256。[22 页合订报告](research/cb3d-axial-20261215/output/pdf/CB-axial-stage.pdf) · [完整归档 ZIP](research/cb3d-axial-20261215/CB-axial-stage.zip)

<a id="archive-20261214"></a>
## 2026 年 12 月 14 日冻结研究导读

**仓库研究导读 · PAUSED · OPEN · NOT_LEAN_FORMALIZED**  
本次归档的索引生成时间为 2026-12-14T12:09:58+00:00。当前目标状态以本页页首及 [STATE.md](research/cb3d-20261214/workspace/STATE.md) 为准。见[接续记录](research/cb3d-20261214/workspace/resume-exact-20261213.md)和[运行与审核清单](research/cb3d-20261214/workspace/resume-exact-20261213.json)。下半部属于 12 月 13 日早先的[冻结版本](https://github.com/ddd99-debug/single-far-field-root/blob/47c37915b946b0c0c6643b77aefab4506d40908d/map.md)，保留当时的状态。

[自设定目标以来的新增成果](#since-goal) · [恢复后查重](#live) · [新增原稿及回执](#reviewed) · [分支与失败记录](#memory) · [冻结导读全文](#frozen) · [原题与符号](#problem) · [历史归档](#history) · [推理主干](#spine) · [设定目标后的成果](#new) · [蓝图全表](#blueprint) · [合并索引](map-index.tsv)

<a id="since-goal"></a>
## 自 2026 年 11 月 29 日设定目标以来的新增成果

2026 年 12 月 14 日 20:08 HKT 操作者暂停目标。三维 CB 原题仍为 **OPEN / NOT_LEAN_FORMALIZED**。

| 阅读顺序 | 入口及核对要点 |
|---|---|
| 11 月 29 日至 12 月 13 日的冻结批次 | 先读[设定目标后的第一批成果](#new)，再查[失败与修订](#fail)及[冻结蓝图全表](#blueprint)。这批材料牵涉完整双壁的几何入口、压力传递、自然解析延拓区域、复接触及轴向逃逸。原稿、作者推导和独立裁决按实际范围区分。 |
| 12 月 13 日冻结之后至 12 月 14 日暂停 | [58 份当前稿及独立回执](#reviewed)，共 61 次保留的审核，含三份早期版本。编号 R2335–R2508 同时含稿件和绑定材料。[作者记录与反检验](#memory)提供失败机制和原始行号。 |
| 反例路线的三组对照 | [R5][R5]、[R6][R6]、[R13][R13] 给出非连通纯波精确构造与订正。[R998][R998] 给出材料连通的混合入射匹配。[R1365][R1365] 检验同列连通化。[R2353](research/cb3d-20261214/native/refs/2353_local_control_by_one_distant_thin_sound_soft_solid.md) 与 [R2356](research/cb3d-20261214/native/refs/2356_exact_real_and_complex_contact_circles_on_one_connected_physical_wall.md) 分别覆盖近似控制与给定有限阶的精确接触。 |
| 新增的实域机制 | [R2476](research/cb3d-20261214/native/refs/2476_exact_identification_against_all_solids_at_a_dense_two_mode_resonance.md) 对选定真双模共振参考体证明全类识别。[R2491](research/cb3d-20261214/native/refs/2491_nonlinear_axial_rigidity_and_exclusion_of_tilted_atoms_at_the_double_wall.md) 在指定双球附近建立非线性孤立性和斜入射排除。 |
| 新增的复延拓机制 | [R2398](research/cb3d-20261214/native/refs/2398_sparse_radial_bands_for_common_surfaces_over_every_cleared_nonaxial_line.md) 给出紧直线参数集上的统一稀疏回返带，[R2419](research/cb3d-20261214/native/refs/2419_no_nonpolar_escape_in_any_clear_axial_chart.md) 处理规定的避障轴向图，[R2503](research/cb3d-20261214/native/refs/2503_boundary_profiles_from_a_return_band_over_a_measurable_set.md) 在有限高带和非零 Levi 形式条件下得到几乎处处的边缘极限。 |
| 新增的纯入射定量判据 | [R2506](research/cb3d-20261214/native/refs/2506_the_sharp_radial_window_of_the_geometric_isometry_and_the_missing_incident_wave.md) 用真实切开算子的幂分别恢复入射与出射，扣除齐次模态后得到最小附加入射量。一般严格嵌套的核心未决是该量能否为零。暴露横截仍须检验实际两侧并保留隐藏流体。 |

检索全时段请用[合并索引](map-index.tsv)。后续快照含[当前蓝图](research/cb3d-20261214/native/blueprint.md)、[P514–P547 行号表](research/cb3d-20261214/index/PROPOSITIONS.tsv)、[审核索引](research/cb3d-20261214/index/REVIEWS.tsv)和[检验范围与接续位置](research/cb3d-20261214/README.md)。

<a id="live"></a>
## 恢复后先读这几条

1. 打开[任务原文](research/cb3d-20261213/native/original.md)。任意预先给定实数 \(k>0\)、单位方向 \(d\)，系数严格为一的 \(e^{ikd\cdot x}\)，完整复远场采用 \(e^{ikr}/(4\pi r)\) 约定。材料、完整单侧嵌入的光滑边界、自身完整外域各自连通。允许把手、打结和有界共同流体分支。任何归一化都要给出返回原实验的变换。
2. 从 [R17][R17] 的几何入口和 [R4][R4] 的壳层问题出发，对照 [R252][R252]、[R985][R985]、[R1240][R1240]。在严格嵌套中要同一个壳层模态提供内外两面的真实压力，外面须与给定纯波的真实出射场匹配。交叉时分别在两个有界比较区域取本征态，在共同材料内的小球上检验两套单层是否准确再现指定平面波。无界共同流体上的相等不能直接传入隐藏流体。
3. 想得到全局矛盾时，先检查推导在哪一步使用了纯入射、整壁和连通性。按 [R5][R5]、[R6][R6]、[R13][R13] 的订正版本检验非连通精确匹配，再用 [R998][R998] 检验连通的混合入射，用 [R1365][R1365] 检验直接加连接管的设想。下文 R2353、2356 还会检验有限个接触圈和任意有限阶的论证。
4. 反例必须给出两件完整合法的真物体。不能保留外露的共同控制器，不能留下角谱修正，不能把数值误差、极限夹层或有限阶的零迹当成第二张物理零壁。原题仍缺少独立全链核验过的一般证明或精确反例。

<a id="reviewed"></a>
## 恢复后的独立核验稿

下表的 58 份当前稿均有独立 Rethlas 回执，裁决为 correct，所列缺口和关键错误均为空。每行的 R 号指原稿，随后两号依次是绑定文件和原始应答。核验范围止于相应稿件的陈述及论证。阅读时检查各稿 Statement，尤其是新增几何条件、复延拓的选支和增长假设。

| 入口 | 内容 | 对原题的用途与限制 | 独立记录 |
|---|---|---|---|
| [R2335](research/cb3d-20261214/workspace/one-cone-recovery-of-the-incoming-hemisphere.md) | 单锥识别入射半球 | 以辛傅里叶对称和 Cauchy 跳跃恢复入射。适用于规定延拓类，不能由单个锥上的性质推出第二张壁。 | [绑定](research/cb3d-20261214/workspace/one-cone-recovery-of-the-incoming-hemisphere-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/one-cone-recovery-of-the-incoming-hemisphere-review-01/response-body.json) |
| [R2338](research/cb3d-20261214/workspace/separated-outgoing-sources-on-the-opposite-cone.md) | 分离源在相反锥上的增长 | 两侧真分离时能检测另一侧的非零控制。连成一个材料之后，不能假设存在这样的分离平面。 | [绑定](research/cb3d-20261214/workspace/separated-outgoing-sources-on-the-opposite-cone-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/separated-outgoing-sources-on-the-opposite-cone-review-01/response-body.json) |
| [R2341](research/cb3d-20261214/workspace/intrinsic-travel-of-the-plane-subtracted-gradient.md) | 平面波扣除后的内在距离界 | 单壁估计严格加强。相减后的必要条件却由任意非零壳层 Dirichlet 模态满足。 | [绑定](research/cb3d-20261214/workspace/intrinsic-travel-of-the-plane-subtracted-gradient-review-02/binding.json) · [审核原文](research/cb3d-20261214/workspace/intrinsic-travel-of-the-plane-subtracted-gradient-review-02/response-body.json) |
| [R2344](research/cb3d-20261214/workspace/capacitary-gap-in-the-intrinsic-travel-test.md) | 容量、曲率与调和延拓 | 扣掉两项调和代价仍不能区别一般模态。原稿与增加相减反检验的第二稿各有独立回执。 | [绑定](research/cb3d-20261214/workspace/capacitary-gap-in-the-intrinsic-travel-test-review-02/binding.json) · [审核原文](research/cb3d-20261214/workspace/capacitary-gap-in-the-intrinsic-travel-test-review-02/response-body.json) |
| [R2347](research/cb3d-20261214/workspace/angular-correction-for-the-null-plane-packet.md) | 特征平面能量的角向修正 | 两种有限部差一个含对数权的角向项。用相同球截断和同一复远场时修正抵消。 | [绑定](research/cb3d-20261214/workspace/angular-correction-for-the-null-plane-packet-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/angular-correction-for-the-null-plane-packet-review-01/response-body.json) |
| [R2350](research/cb3d-20261214/workspace/one-sided-decay-at-two-heights-of-a-radiating-edge.md) | 两个高度的单侧衰减 | 无界边缘模型的频带缺失与远端单位波矛盾。紧双壁的局部平行极限不提供另一端。 | [绑定](research/cb3d-20261214/workspace/one-sided-decay-at-two-heights-of-a-radiating-edge-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/one-sided-decay-at-two-heights-of-a-radiating-edge-review-01/response-body.json) |
| [R2353](research/cb3d-20261214/workspace/local-control-by-one-distant-thin-sound-soft-solid.md) | 一个远处连通薄体的局部控制 | 真实入射近似合成局部波并控制反馈。近似成本和外露控制壁仍在，不能换成无源精确双壁。 | [绑定](research/cb3d-20261214/workspace/local-control-by-one-distant-thin-sound-soft-solid-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/local-control-by-one-distant-thin-sound-soft-solid-review-01/response-body.json) |
| [R2356](research/cb3d-20261214/workspace/exact-real-and-complex-contact-circles-on-one-connected-physical-wall.md) | 一个真物体上的精确接触圆 | 实纬圈、复接触圆及任意指定有限阶可以同时精确匹配，下一阶可分离。杆和反射面仍露在外面。 | [绑定](research/cb3d-20261214/workspace/exact-real-and-complex-contact-circles-on-one-connected-physical-wall-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/exact-real-and-complex-contact-circles-on-one-connected-physical-wall-review-01/response-body.json) |
| [R2359](research/cb3d-20261214/workspace/ordinary-contact-projections-and-arbitrary-nested-real-ovals.md) | 多重接触与任意多个实卵形线 | Green 互易和普通出口的唯一性允许任意多层几何模型。没有给出物理双壁。 | [绑定](research/cb3d-20261214/workspace/ordinary-contact-projections-and-arbitrary-nested-real-ovals-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/ordinary-contact-projections-and-arbitrary-nested-real-ovals-review-01/response-body.json) |
| [R2362](research/cb3d-20261214/workspace/contracting-contact-trees-in-physical-meridian-coordinates.md) | 收缩接触树的解析延拓 | 物理子午坐标也可作为未知量。需验证秩、解析对应、收缩及迹不延拓等条件。 | [绑定](research/cb3d-20261214/workspace/contracting-contact-trees-in-physical-meridian-coordinates-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/contracting-contact-trees-in-physical-meridian-coordinates-review-01/response-body.json) |
| [R2365](research/cb3d-20261214/workspace/closed-zero-cycles-and-rotation-of-the-incident-drift.md) | 闭零周期与入射漂移旋转 | 排除虚部全局参数化且通量对所有局部解同号的方案。有折叠的投影和只对指定解同号的方案未定。 | [绑定](research/cb3d-20261214/workspace/closed-zero-cycles-and-rotation-of-the-incident-drift-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/closed-zero-cycles-and-rotation-of-the-incident-drift-review-01/response-body.json) |
| [R2368](research/cb3d-20261214/workspace/uniqueness-at-a-smooth-natural-sphere-via-analytic-grazing.md) | 光滑自然球与解析相切 | 在 R1776 的自然球条件下去掉联合接触面积为零的假设。P388 说明一般极小球并不自动满足这些延拓条件。 | [绑定](research/cb3d-20261214/workspace/uniqueness-at-a-smooth-natural-sphere-via-analytic-grazing-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/uniqueness-at-a-smooth-natural-sphere-via-analytic-grazing-review-01/response-body.json) |
| [R2371](research/cb3d-20261214/workspace/two-sign-transport-across-distinct-growth-sectors.md) | 双符号在不同增长区的传递 | 两张共同零图可在不同根层，两符号可在不同区域取得增长差。一般实双壁未被证明给出这类图。 | [绑定](research/cb3d-20261214/workspace/two-sign-transport-across-distinct-growth-sectors-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/two-sign-transport-across-distinct-growth-sectors-review-01/response-body.json) |
| [R2374](research/cb3d-20261214/workspace/no-fixed-axial-line-limit-over-an-open-scaled-patch.md) | 固定轴向直线上的单图逃逸 | 允许多处源接触，无需预定收敛率。须有完整复扇区、固定缩放开片、共同连续根及恒定极限偏移。 | [绑定](research/cb3d-20261214/workspace/no-fixed-axial-line-limit-over-an-open-scaled-patch-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/no-fixed-axial-line-limit-over-an-open-scaled-patch-review-01/response-body.json) |
| [R2377](research/cb3d-20261214/workspace/near-exponential-growth-does-not-restore-the-marked-radial-end.md) | 任意接近指数型仍失去联合延拓 | 光滑紧支源可满足精确光学恒等式、(M) 及所有单阶延拓。没有建立零点图或声软壁，只排除一项增长推断。 | [绑定](research/cb3d-20261214/workspace/near-exponential-growth-does-not-restore-the-marked-radial-end-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/near-exponential-growth-does-not-restore-the-marked-radial-end-review-01/response-body.json) |
| [R2380](research/cb3d-20261214/workspace/a-real-line-integral-for-the-full-radial-continuation-and-its-axial-obstructions.md) | 真实直线积分与完整双层径向场 | 直线积分与双层径向场的联合延拓等价。逐参数有限覆盖零图给出每阶倾角导数的延拓。恢复联合延拓另需有限指数型控制。首稿漏证参数正则性，复审稿已补足。 | [绑定](research/cb3d-20261214/workspace/a-real-line-integral-for-the-full-radial-continuation-and-its-axial-obstructions-review-02/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-real-line-integral-for-the-full-radial-continuation-and-its-axial-obstructions-review-02/response-body.json) |
| [R2383](research/cb3d-20261214/workspace/characteristic-plane-traces-force-unbounded-angular-orders-at-a-moving-axial-end.md) | 固定复特征平面与移动图的无界方位阶 | 任一符号不能在固定平面上整片消失。共用移动零图若使所有平面迹在某个共同有限覆盖上单值，则其中出现的负整数阶无界。未排除本性奇点和无限分支。 | [绑定](research/cb3d-20261214/workspace/characteristic-plane-traces-force-unbounded-angular-orders-at-a-moving-axial-end-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/characteristic-plane-traces-force-unbounded-angular-orders-at-a-moving-axial-end-review-01/response-body.json) |
| [R2386](research/cb3d-20261214/workspace/no-persistent-moving-zero-surface-of-bounded-transverse-square-at-a-clear-axis.md) | 移到固定物理高度后的系数消去 | 中心轴避开闭材料且平方根可连续选取时，不存在横向平方有界、覆盖轴向零参数邻域的共同全纯零图。不能假定一般零面具有该覆盖或增长界。 | [绑定](research/cb3d-20261214/workspace/no-persistent-moving-zero-surface-of-bounded-transverse-square-at-a-clear-axis-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/no-persistent-moving-zero-surface-of-bounded-transverse-square-at-a-clear-axis-review-01/response-body.json) |
| [R2389](research/cb3d-20261214/workspace/endpoint-separation-for-arbitrary-finite-zero-surfaces-at-a-clear-axis.md) | 任意速率的有限多值轴向零面 | 中心轴避开闭材料且根可连续选取。每一重根仅用零值。单个物理符号的消失即迫使同一目标换根后仍消失，两符号不能共用这族零面。需要中心处横向纤维有限。 | [绑定](research/cb3d-20261214/workspace/endpoint-separation-for-arbitrary-finite-zero-surfaces-at-a-clear-axis-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/endpoint-separation-for-arbitrary-finite-zero-surfaces-at-a-clear-axis-review-01/response-body.json) |
| [R2392](research/cb3d-20261214/workspace/endpoint-separation-on-shrinking-annuli-with-arbitrary-central-degeneration.md) | 收缩环域上的换根分离与中心退化 | 不同环域可有不同次数、不同的有限分支族。中心纤维允许含整盘。排除两物理符号在整列环域中同时消失。仍需中心轴避开闭材料、有根标记并有绕中心的整圈参数。 | [绑定](research/cb3d-20261214/workspace/endpoint-separation-on-shrinking-annuli-with-arbitrary-central-degeneration-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/endpoint-separation-on-shrinking-annuli-with-arbitrary-central-degeneration-review-01/response-body.json) |
| [R2395](research/cb3d-20261214/workspace/a-triangle-test-for-unbounded-separation-of-sublinear-axial-zero-branches.md) | 三条高度零图的复三角形检验 | 同一物理符号同一标记。在有限覆盖零图的归一化高度趋零而实际高度无界时，首项幂次至少为 1/4。没有排除有界根、临界幂或全部次线性情形。 | [绑定](research/cb3d-20261214/workspace/a-triangle-test-for-unbounded-separation-of-sublinear-axial-zero-branches-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-triangle-test-for-unbounded-separation-of-sublinear-axial-zero-branches-review-01/response-body.json) |
| [R2398](research/cb3d-20261214/workspace/sparse-radial-bands-for-common-surfaces-over-every-cleared-nonaxial-line.md) | 非轴向避障直线上的统一空窗 | 在任一紧参数片，所有直线的公共零面在 [R,2R] 的平方根径向坐标中合计只占 o(R) 个单位带。任意移动纤维的计数弱极限奇异且无原子。给出整片通用的切口和有限分支组。不能排除无穷稀疏组或推出双壁必有逃逸。 | [绑定](research/cb3d-20261214/workspace/sparse-radial-bands-for-common-surfaces-over-every-cleared-nonaxial-line-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/sparse-radial-bands-for-common-surfaces-over-every-cleared-nonaxial-line-review-01/response-body.json) |
| [R2401](research/cb3d-20261214/workspace/a-single-center-rate-from-nonaxial-returns-around-an-axial-line.md) | 轴向避障线附近非轴回返的单中心增长率 | 无须预设单值图，两个校正场的对数模在同一子列上具有相反的单中心增长率，乘积在指定径向窗口中依测度趋于一。须有同一区域内的非极逃逸和清楚的轴向线。不能把增长率当作真实点源。 | [绑定](research/cb3d-20261214/workspace/a-single-center-rate-from-nonaxial-returns-around-an-axial-line-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-single-center-rate-from-nonaxial-returns-around-an-axial-line-review-01/response-body.json) |
| [R2404](research/cb3d-20261214/workspace/simple-holomorphic-returns-on-the-punctured-tilt-cover-and-their-pole.md) | 穿孔倾角覆盖上的孤立简单回返图 | 在 R2401 的逃逸及避障假设下，逐个紧集可取到简单全纯回返图，每个固定大小的径向窗口最终只有该交点。中心化极限在零倾角有一阶极点，留数平方为 (a−P)/(2σ)。该结论不提供每张图各自在零点的延拓。 | [绑定](research/cb3d-20261214/workspace/simple-holomorphic-returns-on-the-punctured-tilt-cover-and-their-pole-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/simple-holomorphic-returns-on-the-punctured-tilt-cover-and-their-pole-review-01/response-body.json) |
| [R2407](research/cb3d-20261214/workspace/how-all-high-returns-enter-the-axial-region-and-accumulate-with-multiplicity.md) | 所有高回返进入轴向区域后的重数和横向集中 | 在 R2401 的逃逸假设下，高处标签有相对间隔。每条充分远的径向纤维上，中心区的交点总重数趋于无穷，且至多对数增长。在选定尺度上，除有界个外，交点趋向同一个横向坐标。75-AGX 有不满足完整方程的仿例，75-AG3 给出它缺少的系数关系。 | [绑定](research/cb3d-20261214/workspace/how-all-high-returns-enter-the-axial-region-and-accumulate-with-multiplicity-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/how-all-high-returns-enter-the-axial-region-and-accumulate-with-multiplicity-review-01/response-body.json) |
| [R2410](research/cb3d-20261214/workspace/a-characteristic-disk-test-and-the-two-physical-growth-rates-at-every-axial-scale.md) | 全尺度的特征圆盘与双符号增长率 | 在 R2407 的非极逃逸假设下，每个径向尺度序列都有单中心子列，包括相邻标签比无界的空档。非零极限标签给单图并精确到达 Z=0。中心可依子列而变，尚未由实双壁推出逃逸。 | [绑定](research/cb3d-20261214/workspace/a-characteristic-disk-test-and-the-two-physical-growth-rates-at-every-axial-scale-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-characteristic-disk-test-and-the-two-physical-growth-rates-at-every-axial-scale-review-01/response-body.json) |
| [R2413](research/cb3d-20261214/workspace/a-fixed-measured-axis-for-all-scales-of-nonpolar-return.md) | 所有尺度共用一条实测轴 | R2410 的假设下，从整组根的 Laurent 一次系数得到可求和的平均斜率改变量，固定带符号斜率和实测轴。接上 75-RIG1–3 证明全偏移平面的增长率及 R2324 的完整角阶估计 M。未设轴向有限分歧图。 | [绑定](research/cb3d-20261214/workspace/a-fixed-measured-axis-for-all-scales-of-nonpolar-return-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-fixed-measured-axis-for-all-scales-of-nonpolar-return-review-01/response-body.json) |
| [R2416](research/cb3d-20261214/workspace/transverse-radius-and-unbounded-height-gaps-for-an-escaping-common-divisor.md) | 实测横向半径和回返高度的无界比值 | 在 R2413 假设下，近最高权系数给出的半径必须覆盖偏移盘到轴心的距离，74-BOR2 的 (515.1) 必须失效。按绝对值排序的标签相邻比值无界。仍需判定哪些实壁会产生这样的逃逸。 | [绑定](research/cb3d-20261214/workspace/transverse-radius-and-unbounded-height-gaps-for-an-escaping-common-divisor-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/transverse-radius-and-unbounded-height-gaps-for-an-escaping-common-divisor-review-01/response-body.json) |
| [R2419](research/cb3d-20261214/workspace/no-nonpolar-escape-in-any-clear-axial-chart.md) | 排除避开实壁的轴向图中所有非零倾角逃逸 | 整片含轴向的偏移和倾角乘积避开实壁，且距离可连续选支时，共同零因子在非零倾角的每个紧集上有界。用同一实测半径的严格正性与消失相矛盾。未含仅向零倾角的逃逸、孤立零点或不经过轴向的分支。 | [绑定](research/cb3d-20261214/workspace/no-nonpolar-escape-in-any-clear-axial-chart-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/no-nonpolar-escape-in-any-clear-axial-chart-review-01/response-body.json) |
| [R2422](research/cb3d-20261214/workspace/finite-axial-graphs-require-full-opposite-rate-on-the-same-marking.md) | 有限轴向图在同一选支上须有反向增长 | 非零首项时，至少一套标记层须出现两个相反的最大增长率。每个偏移处的根号凸包都须包含两个端点。零首项和实壁到共同零图的桥梁仍待解决。 | [绑定](research/cb3d-20261214/workspace/finite-axial-graphs-require-full-opposite-rate-on-the-same-marking-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/finite-axial-graphs-require-full-opposite-rate-on-the-same-marking-review-01/response-body.json) |
| [R2425](research/cb3d-20261214/workspace/sharp-two-marking-estimates-through-occupied-offsets-at-every-power-small-tilt.md) | 穿过材料投影的双选支估计 | 在非零首项的共同轴向图假设下，任意固定幂次收缩的倾角上有保持两选支之和的全纯近似，带任意高指数精度与尖锐增长上界。固定开集上的精确延拓和真实双壁仍未得到。 | [绑定](research/cb3d-20261214/workspace/sharp-two-marking-estimates-through-occupied-offsets-at-every-power-small-tilt-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/sharp-two-marking-estimates-through-occupied-offsets-at-every-power-small-tilt-review-01/response-body.json) |
| [R2428](research/cb3d-20261214/workspace/green-transfer-of-common-graph-constraints-through-occupied-offsets.md) | 格林势传递同一选支的两相约束 | R2422 与 R2425 的对接取 b=a。对数偏移的例外集有容量上界，近似的一相总场可精确为零、另一相指数小。反射扇区里一个固定符号的修正自身有零点超代数贴近初始真实零图。未得到新偏移上的真实零图。附录 II 末段交叉编号 (1) 有误，所需 L_* 为零见 (S)。 | [绑定](research/cb3d-20261214/workspace/green-transfer-of-common-graph-constraints-through-occupied-offsets-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/green-transfer-of-common-graph-constraints-through-occupied-offsets-review-01/response-body.json) |
| [R2431](research/cb3d-20261214/workspace/an-exponential-trace-obstruction-to-meromorphic-continuation-of-a-finite-axial-graph.md) | 非零轴向零图不能亚纯延拓到倒数偏移原点 | R2425 的图改写为 x=1/b，w=ikt/g，Y=u/g。在 w 的负分次幂等于零处沿固定路径作联合解析延拓，即使 x 再取固定有限次根，也不能与联合原点处的亚纯函数芽相合。允许移动极点和不定点。未强迫任意匹配产生此图或其延拓。 | [绑定](research/cb3d-20261214/workspace/an-exponential-trace-obstruction-to-meromorphic-continuation-of-a-finite-axial-graph-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/an-exponential-trace-obstruction-to-meromorphic-continuation-of-a-finite-axial-graph-review-01/response-body.json) |
| [R2434](research/cb3d-20261214/workspace/a-far-field-lower-bound-for-separation-of-unlocated-first-jets-at-zero.md) | 近零一阶数据分布的远场分离下界 | 对总场除以入射波，在近零值处只记数值及梯度。两物体若不互为平移，分布差的总变差下极限至少为两份远场压力之和。匹配时只需有界非零分支，允许隐藏流体。未证明远场决定该分布。 | [绑定](research/cb3d-20261214/workspace/a-far-field-lower-bound-for-separation-of-unlocated-first-jets-at-zero-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-far-field-lower-bound-for-separation-of-unlocated-first-jets-at-zero-review-01/response-body.json) |
| [R2437](research/cb3d-20261214/workspace/joint-meridian-exits-on-a-true-hard-wall-force-analytic-arcs.md) | 真实内壁上的双端复子午接触 | 轴向入射且旋转体与轴相交。一次双端零值接触区间迫使两个真实壁面参数在同一稠密开集解析。无需收缩或简单根。自然延拓边缘若没有真实 Dirichlet 条件，不能套用。 | [绑定](research/cb3d-20261214/workspace/joint-meridian-exits-on-a-true-hard-wall-force-analytic-arcs-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/joint-meridian-exits-on-a-true-hard-wall-force-analytic-arcs-review-01/response-body.json) |
| [R2440](research/cb3d-20261214/workspace/rigidity-of-marked-meridian-contact-paths-on-smooth-edges.md) | 光滑边缘有普通出口的双端接触路径 | 两端各有一个普通出口时，双端偏导和普通出口的偏导在共同稠密开集线性无关。恒等回路迫使两列的传递乘积为单位矩阵。各端满秩的不动点返回导数为一。无需物理坐标解析对应，不能删去普通出口或固定点的秩条件。 | [绑定](research/cb3d-20261214/workspace/rigidity-of-marked-meridian-contact-paths-on-smooth-edges-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/rigidity-of-marked-meridian-contact-paths-on-smooth-edges-review-01/response-body.json) |
| [R2443](research/cb3d-20261214/workspace/no-joint-meridian-edge-with-analytically-related-ordinary-exits.md) | 排除普通出口解析相连的两端接触 | 在光滑自然子午核上，若两个边缘点之间有共同零点，且各有一个内端普通零点，则两内端不能由解析映射相连。特别排除恰有两个相邻边缘顶点、其余为正则内点的闭链。三个及以上相邻边缘顶点仍待处理。 | [绑定](research/cb3d-20261214/workspace/no-joint-meridian-edge-with-analytically-related-ordinary-exits-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/no-joint-meridian-edge-with-analytically-related-ordinary-exits-review-01/response-body.json) |
| [R2446](research/cb3d-20261214/workspace/exceptional-rotations-and-centers-for-zero-contours-with-plane-drift.md) | 旋转角与横向中心的可数限制 | 对保留真实平面漂移且在所有局部解上通量同号的积分曲面，允许实部和虚部投影折叠。边界落在指定波的全纯延拓零集时，旋转角与横向中心至多有可数对，固定有限紧图册时只有有限对。未排除只对实际解同号的通量。 | [绑定](research/cb3d-20261214/workspace/exceptional-rotations-and-centers-for-zero-contours-with-plane-drift-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/exceptional-rotations-and-centers-for-zero-contours-with-plane-drift-review-01/response-body.json) |
| [R2449](research/cb3d-20261214/workspace/overshoot-at-the-first-fractional-displacement-of-a-finite-axial-graph.md) | 轴向零图的首个分数幂偏移与超出该尺度的增长 | 单一物理符号在同一选支上的所有覆盖根若都消失，在任意扇区和任意慢扩大的偏移带中，校正后的对数增长必超过该偏移指数的量级。R2425 的较宽上界仍容许这种增长，尚未由物理双壁推出图的存在。 | [绑定](research/cb3d-20261214/workspace/overshoot-at-the-first-fractional-displacement-of-a-finite-axial-graph-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/overshoot-at-the-first-fractional-displacement-of-a-finite-axial-graph-review-01/response-body.json) |
| [R2452](research/cb3d-20261214/workspace/propagation-of-logarithmic-growth-on-a-collapsing-characteristic-graph.md) | 特征面上增长沿横向变量传播 | 只假定有限圆盘上的对数上界和缩到中心的全纯零图。圆心的上极限沿固定 z 的连通 l 切片为常数，退化尺度时各子盘最大值也如此。还未从真实双壁推出这些条件。 | [绑定](research/cb3d-20261214/workspace/propagation-of-logarithmic-growth-on-a-collapsing-characteristic-graph-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/propagation-of-logarithmic-growth-on-a-collapsing-characteristic-graph-review-01/response-body.json) |
| [R2455](research/cb3d-20261214/workspace/sign-balance-of-lifted-translation-energies-at-every-distant-focus.md) | 远中心下平移能量差的正负等分 | 对按 s 缩放的任意固定有界正测度频率窗，s=o(中心距离的平方根) 时，严格正负的体积占比各趋一半。严格嵌套下未滤波总能量增加，平移滤波后两种符号都能实现。所需谱仍含有实际壁面压力。 | [绑定](research/cb3d-20261214/workspace/sign-balance-of-lifted-translation-energies-at-every-distant-focus-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/sign-balance-of-lifted-translation-energies-at-every-distant-focus-review-01/response-body.json) |
| [R2458](research/cb3d-20261214/workspace/arbitrarily-short-translations-reverse-both-lifted-energy-orders.md) | 任意小的平移也能双向颠倒能量顺序 | 真实壁上的跳跃、角像折叠及余法向确定实脚。两张不交非球壁可取同一远锥内几乎处处中心，任意小平移球里两种能量比均无上界。无需相同远场。 | [绑定](research/cb3d-20261214/workspace/arbitrarily-short-translations-reverse-both-lifted-energy-orders-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/arbitrarily-short-translations-reverse-both-lifted-energy-orders-review-01/response-body.json) |
| [R2461](research/cb3d-20261214/workspace/recognizing-one-pure-plane-by-repeated-intensity-extrema-at-infinity.md) | 从远处强度在平行线段上的极值辨认指定入射 | 无需预设候选场的入射和辐射类型。允许连续有界位移和强度 o(1/r) 误差。结论至常相位和共轭，不能替代壳层向整个外域的延拓。 | [绑定](research/cb3d-20261214/workspace/recognizing-one-pure-plane-by-repeated-intensity-extrema-at-infinity-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/recognizing-one-pure-plane-by-repeated-intensity-extrema-at-infinity-review-01/response-body.json) |
| [R2464](research/cb3d-20261214/workspace/rigidity-of-bilipschitz-transport-of-one-physical-end.md) | 无界端的双 Lipschitz 变换 | 整个远端满足复值误差 o(1) 及强度误差 o(1/r) 时，换坐标不能混合两种辐射符号。固定双壁匹配解的此类连续路径仅可改变共同常相位，精确复合时场恒定。不排除孤立匹配。 | [绑定](research/cb3d-20261214/workspace/rigidity-of-bilipschitz-transport-of-one-physical-end-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/rigidity-of-bilipschitz-transport-of-one-physical-end-review-01/response-body.json) |
| [R2467](research/cb3d-20261214/workspace/uniform-exterior-bounds-and-pressure-zeros-for-bodies-of-revolution.md) | 旋转体的一致外场界与全壁压力零点 | 固定包围球，任意方向的单位平面入射，对所有旋转体同时控制远场和稍大球外场，同列对手也统一有界。轴向入射时每一实相位的法向导数在完整母线上的零点数有统一上界。子午面平面分离承重，不控制近闭腔增益。 | [绑定](research/cb3d-20261214/workspace/uniform-exterior-bounds-and-pressure-zeros-for-bodies-of-revolution-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/uniform-exterior-bounds-and-pressure-zeros-for-bodies-of-revolution-review-01/response-body.json) |
| [R2470](research/cb3d-20261214/workspace/an-interior-zero-barrier-cannot-collapse-onto-a-regular-axial-interval.md) | 排除轴向坍缩零壁屏障 | 轴对称且轴向入射，允许严格嵌套或暴露横截。若收缩圆柱外侧满足指定通量界，内侧不能有贯穿固定区间的屏障。跨轴光滑非零极限足够。内部增益无需设界。附录式 (A3) 前的 o(A1) 应读为 o(1)，见接续记录勘误。 | [绑定](research/cb3d-20261214/workspace/an-interior-zero-barrier-cannot-collapse-onto-a-regular-axial-interval-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/an-interior-zero-barrier-cannot-collapse-onto-a-regular-axial-interval-review-01/response-body.json) |
| [R2473](research/cb3d-20261214/workspace/a-local-array-of-ports-prevents-even-a-moving-second-zero-patch.md) | 局部孔组排除任意移动的第二张复零片 | R849 的内板障碍推进到实际可移动的零壁。在真实解析参考体压力相位变化处，内板迹弱收敛，局部网格间隔 h、孔组直径及变差 O(h²)，中心组净质量至少 ch²，其他组合计相位满足加权 Dini 条件。取一行消去中心项来继续公共复零点，另一行在偏移 h^(3/2) 处单项压倒其余。没有推出任意几何具备这样的局部迹。 | [绑定](research/cb3d-20261214/workspace/a-local-array-of-ports-prevents-even-a-moving-second-zero-patch-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/a-local-array-of-ports-prevents-even-a-moving-second-zero-patch-review-01/response-body.json) |
| [R2476](research/cb3d-20261214/workspace/exact-identification-against-all-solids-at-a-dense-two-mode-resonance.md) | R848 双模共振体可选成对所有合法竞争者均唯一 | 精确二重本征值 k²、整个法向导数逼近、两相增益发散与严格单列可识别并存。局部孔组阻碍经极限公共因子传播到整球，竞争体只能在球内留正间隔，第二本征值严格单调性与完整内板解析性分两向排除。含一般零片极限引理及实际采样、平滑、激励全链。限制落在参考序列，竞争体允许任意拓扑和隐藏共同流体。 | [绑定](research/cb3d-20261214/workspace/exact-identification-against-all-solids-at-a-dense-two-mode-resonance-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/exact-identification-against-all-solids-at-a-dense-two-mode-resonance-review-01/response-body.json) |
| [R2479](research/cb3d-20261214/workspace/no-local-kelvin-contact-at-positive-frequency.md) | 正频率反演图上的孤立移动奇点可去 | 排除整个球环上逐变量满足 Helmholtz 方程的局部反演 Green 核。允许非对称核及任意阶奇性。不排除额外射线奇性，也不排除真实双壁。 | [绑定](research/cb3d-20261214/workspace/no-local-kelvin-contact-at-positive-frequency-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/no-local-kelvin-contact-at-positive-frequency-review-01/response-body.json) |
| [R2482](research/cb3d-20261214/workspace/opposite-circulations-on-one-asymmetric-analytic-double-wall.md) | 同一非对称解析双壁上的相反转动量 | 精确二重本征空间内的共轭模态在两壁上有相同的压力模长及反射流，复场值平面转动量严格异号。其整域层势空间不含任何实方向纯平面波。只排除先验符号论证。 | [绑定](research/cb3d-20261214/workspace/opposite-circulations-on-one-asymmetric-analytic-double-wall-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/opposite-circulations-on-one-asymmetric-analytic-double-wall-review-01/response-body.json) |
| [R2485](research/cb3d-20261214/workspace/logarithmic-control-of-parallel-escapes-on-the-true-silhouette.md) | 横向投影轮廓上的平行逃逸对数控制 | 填补 P333 在入射赤道上的一个缺口。对唯一支撑且正曲率的横向法向，可能逃逸的坏集相对闭且长度零。无压力非零假设，含 P256–260 全证明。尚未给出实际零壁的存在性结论。 | [绑定](research/cb3d-20261214/workspace/logarithmic-control-of-parallel-escapes-on-the-true-silhouette-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/logarithmic-control-of-parallel-escapes-on-the-true-silhouette-review-01/response-body.json) |
| [R2488](research/cb3d-20261214/workspace/short-real-continuation-on-both-sides-of-an-exact-shell-doublet.md) | 保持精确二重谱时的实延拓障碍 | 固定内壁，任意给定二重壳层都能用任意小的实解析外壁扰动保留整个二重谱，同时让 R1240 入射空间与所有非零整入射分离。构造中延拓障碍覆盖每一个外壁点。距离尺度须预先指定，不能直接用于未扰动的原壁。 | [绑定](research/cb3d-20261214/workspace/short-real-continuation-on-both-sides-of-an-exact-shell-doublet-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/short-real-continuation-on-both-sides-of-an-exact-shell-doublet-review-01/response-body.json) |
| [R2491](research/cb3d-20261214/workspace/nonlinear-axial-rigidity-and-exclusion-of-tilted-atoms-at-the-double-wall.md) | 非线性双壁孤立与任意小斜角的排除 | C095 同心双球的指定参数段附近，每个固定整入射至多有一对近邻精确匹配，壁面差由入射的有限阶范数控制。任意近邻轴对称整背景加小的非零平面波若精确匹配，方向必为轴向，双壁亦必轴对称。倾角可任意快趋零，位移无比例限制。用全方向母线延拓、正交换子和 24 组区间证书补上 69-AR1–9 的有限阶缺口。背景仍在，不排除远离此构型的纯波匹配。 | [绑定](research/cb3d-20261214/workspace/nonlinear-axial-rigidity-and-exclusion-of-tilted-atoms-at-the-double-wall-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/nonlinear-axial-rigidity-and-exclusion-of-tilted-atoms-at-the-double-wall-review-01/response-body.json) |
| [R2494](research/cb3d-20261214/workspace/control-of-inner-traces-by-a-moving-zero-patch-without-a-sampling-scale.md) | 移动零片控制无固定采样尺度的内侧振幅 | 内平行面的迹弱收敛，且每个 h × h² 小盒中的质量为 O(h^(2+γ))。若一组实虚部组合有高阶控制，满足全方向判据时，任意小的移动零片都会强制内侧迹局部一致收敛，连一个趋近的内侧零点都被排除。包括任意尺度的实振幅调制，不要求按格点采样。条件尚未从任意实际双壁推出。 | [绑定](research/cb3d-20261214/workspace/control-of-inner-traces-by-a-moving-zero-patch-without-a-sampling-scale-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/control-of-inner-traces-by-a-moving-zero-patch-without-a-sampling-scale-review-01/response-body.json) |
| [R2497](research/cb3d-20261214/workspace/logarithmic-compactness-from-exact-zero-patches-in-the-presence-of-concentration.md) | 允许平方积分集中的内侧迹紧性 | 只需内侧一组实虚部组合有对数权重，外部零片即迫使内侧迹在局部强收敛于参考场，指数小于 2。可排除面积不消失的接触。孤立接触和任意相位尚未覆盖。 | [绑定](research/cb3d-20261214/workspace/logarithmic-compactness-from-exact-zero-patches-in-the-presence-of-concentration-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/logarithmic-compactness-from-exact-zero-patches-in-the-presence-of-concentration-review-01/response-body.json) |
| [R2500](research/cb3d-20261214/workspace/mean-displacement-and-offset-rigidity-at-a-sparse-radial-return.md) | 稀疏远端根的平均位移与偏移方向的增长率 | 对任意次数的有限回返族，增长率若在一个偏移圆盘上变化，就固定同一序列上的平均虚位移极限。两侧均无局部恒定段时控制所有同尺度同时零点。未证明一般双壁必须产生回返。 | [绑定](research/cb3d-20261214/workspace/mean-displacement-and-offset-rigidity-at-a-sparse-radial-return-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/mean-displacement-and-offset-rigidity-at-a-sparse-radial-return-review-01/response-body.json) |
| [R2503](research/cb3d-20261214/workspace/boundary-profiles-from-a-return-band-over-a-measurable-set.md) | 正测度回返集与边缘极限 | 在光滑且 Levi 形式非零的延拓边缘，固定有限高带内每条近边直线只需有一个有界值。可只覆盖正测度紧集的非等方接近区域。无需预设场的增长界。不能从 75-EC2 的到达子列直接推出这个条件。 | [绑定](research/cb3d-20261214/workspace/boundary-profiles-from-a-return-band-over-a-measurable-set-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/boundary-profiles-from-a-return-band-over-a-measurable-set-review-01/response-body.json) |
| [R2506](research/cb3d-20261214/workspace/the-sharp-radial-window-of-the-geometric-isometry-and-the-missing-incident-wave.md) | 从真实切开算子的幂恢复最小附加入射量 | T=(log n)/(π√(m²+k²)) 上分别恢复两种辐射振幅。普通平方范数还有等量能量移到无穷高频。齐次投影扣除多重共振的自由度。严格嵌套检验内侧，横截在每个非空侧各检验纯波。仍需决定最小量能否为零。 | [绑定](research/cb3d-20261214/workspace/the-sharp-radial-window-of-the-geometric-isometry-and-the-missing-incident-wave-review-01/binding.json) · [审核原文](research/cb3d-20261214/workspace/the-sharp-radial-window-of-the-geometric-isometry-and-the-missing-incident-wave-review-01/response-body.json) |



[距离稿第一版](research/cb3d-20261214/workspace/intrinsic-travel-of-the-plane-subtracted-gradient-v1.md)的[退稿记录](research/cb3d-20261214/workspace/intrinsic-travel-of-the-plane-subtracted-gradient-review-01/response-body.json)保留。第一版未交代完整复远场经 Rellich 推至非零壳层模态的步骤。R2341 已补齐。R2344 增订前的[第一版](research/cb3d-20261214/workspace/capacitary-gap-in-the-intrinsic-travel-test-v1.md)也有[单独回执](research/cb3d-20261214/workspace/capacitary-gap-in-the-intrinsic-travel-test-review-01/binding.json)。[壳层相减短稿](research/cb3d-20261214/workspace/shell-harmonic-subtraction-16.md)和[轴对称数值筛查](research/cb3d-20261214/workspace/axial-screen-status-16.md)另存。48 个数值终点均未给出合法精确反例，重拟合后的误差不能当成理论下界。

<a id="memory"></a>
## 如何查作者原文与失败机制

下面各项属于原生作者记录，除上表有对应原稿和回执的具体结论外，须分别查明核验状态。@ 后是原始 JSONL 的一基行号。分支、文件、行号共同定位一条记录。特别注意 75-T1 两次出现，75-wall 在第 2992 行讨论平移负指标，75-phase 在第 3012 行讨论临界相位提升。75-ZG1 首式另见 75-ZG1a。模型反例只检验相应推理。

- **实域压力和双壁传递**　75-wall、75-stress、75-cut、75-normal 检查纯波端点形状核、所有中心的应力、阈值态和双向传递。壳层有真正二重态也能使单项估计成立。要留意 75-NX 系列的放大和 75-JX 的混合项。75-charge 中 75-TH1、TH2 说明 R2356 的杆会暴露，沿轴线的局部符号可排除所述近邻候选。
- **入射分量与相位**　75-ray、75-phase、75-coupling、75-angular、75-phase-fit、75-weight 追踪斜通量的周期、连续移频、角向原函数、临界相位提升与带复权的路径。不能把出射条件换为共轭条件，也不能把复振荡平均换成正平均。相关反检验见 75-F7、F8、F11–F13。
- **共同复零面的接触**　75-hull、75-analytic、75-tie 讨论有限方向覆盖与压力秩，75-transport 的 OC3 配合 OC4 阅读。R2359 解释为何只数普通接触不够。R2362、2368 的解析性结论各要独立检查接触树和自然球的适用条件。
- **逃逸和边缘**　先读 P256–257、P503–508。75-UE 和 RI 的增长条件不能在每个真实源片直接使用。75-end 的 EA1–3 给任意开片内任意高截断以上的有限到达，参数可以随截断改变。EB1–3 使用连续径向剖面。EC1–4 在光滑、Levi 非零等条件下用局部一致有界性替代连续性。继续越过材料后不保证这些界。75-EDX 是单张图反演的方程层面障碍。R2312、2317、2324、2327 和 R2374 分别处理不同的极向逃逸情形。查重细节见[接续笔记](research/cb3d-20261214/workspace/resume-exact-20261213.md)。

| 原生分支 | [证明及推导](research/cb3d-20261214/native/memory/proof_steps.jsonl) | [反检验](research/cb3d-20261214/native/memory/counterexamples.jsonl) | [失败记录](research/cb3d-20261214/native/memory/failed_paths.jsonl) |
|---|---|---|---|
| 75-wall | 75-T1@2992、75-C1@2993、75-N1@2994 | 75-NX1@412、75-NX2@413、75-NX2i@414、75-NX3@415 | 75-TF1@755、75-NF@756、75-XF1@757、75-CF@758、75-XF@759、75-F1@760 |
| 75-cone | 75-cone-H1@2995、75-cone-H2@2996 | — | 75-cone-F1@762 |
| 75-ray | 75-Y1@2997、75-Y2@2998、75-H1@2999 | — | 75-YF@761、75-HF@763、75-F2@764 |
| 75-stress | 75-M1@3000、75-L1@3001 | 75-MX@416、75-LX@417 | 75-MF@765、75-LF@766、75-F3@767 |
| 75-cut | 75-I1@3002、75-R1@3003 | 75-IX@418 | 75-IF@768、75-RF@769、75-F4@770 |
| 75-travel | 75-travel-I1@3004、75-travel-I2@3005、75-travel-I3@3007 | — | — |
| 75-hull | 75-D1@3006 | 75-DX@419、75-QX@420 | 75-DF@771、75-QF@772、75-F5@773 |
| 75-normal | 75-O1@3008、75-O2@3009、75-J1@3010 | 75-JX@421 | 75-OF@774、75-JF@775、75-F6@776 |
| 75-edge | 75-edge-H1@3011 | — | — |
| 75-phase | 75-T1@3012、75-G1@3013、75-G2@3014 | — | 75-TF@777、75-GF0@778、75-GF@779、75-F7@780 |
| 75-coupling | 75-V1@3015、75-DG1@3016 | 75-UX@422 | 75-UF@781、75-VF@782、75-DGF@783、75-F8@784 |
| 75-analytic | 75-RG1@3017、75-reflector-J1@3018、75-ZG1@3019、75-ZG1a@3020、75-reflector-J2@3021 | 75-RGX@423 | 75-RGF@785、75-ZGF@786、75-F9@787 |
| 75-charge | 75-SQ1@3022、75-SQ2@3023、75-TH1@3024、75-TH2@3025 | — | 75-SQF@788、75-THF@789、75-F10@790 |
| 75-angular | 75-AM1@3026、75-AM2@3027、75-PM1@3028 | 75-AMX@424、75-PMX@425 | 75-AMF@791、75-PMF@792、75-F11@793 |
| 75-phase-fit | 75-PS1@3029、75-KF1@3030、75-KF2@3031 | 75-PSX@426、75-KFX@427 | 75-PSF@794、75-KFF@795、75-F12@796 |
| 75-weight | 75-BM1@3032、75-WC1@3033、75-WC2@3034 | 75-BMX@428 | 75-BMF@797、75-WCF@798、75-F13@799 |
| 75-tie | 75-tie-J1@3035、75-tie-J2@3036 | — | — |
| 75-transport | 75-OC1@3037、75-OC2@3038、75-OC3@3039、75-OC4@3040、75-OC5@3041、75-OC6@3042、75-OC7@3043、75-OC8@3044、75-OC9@3046、75-OC10@3047、75-OC11@3048 | 75-OCX@429、75-OCX2@430 | 75-CRF@800、75-OCF@801、75-F14@802 |
| 75-cycle | 75-cycle-J1@3045 | — | — |
| 75-escape | 75-UE1@3049、75-UE2@3050、75-UE3@3051、75-UE4@3052、75-UE5@3053、75-RI1@3054、75-sphere-J1@3055、75-RI2@3056、75-RI3@3057、75-RI4@3058、75-TW1@3059 | — | 75-UEF@803、75-RIF@804 |
| 75-end | 75-EA1@3060、75-EA2@3061、75-EA3@3062、75-EB1@3063、75-EB2@3064、75-EB3@3065、75-AXG1@3066、75-EC1@3067、75-EC2@3068、75-EC3@3069、75-EC4@3070 | 75-EDX@431 | 75-EDF@805、75-F16@806 |
| 75-run | 75-ON1@3071、75-ON2@3072、75-ON3@3073、75-ON4@3074、75-H21@3075、75-H22@3076、75-H23@3077、75-VO1@3078、75-VO2@3079、75-VO3@3080、75-VO4@3081、75-VO5@3082、75-SP1@3083、75-SP2@3084、75-SP3@3085、75-PK1@3087、75-PK2@3088、75-PK3@3089、75-PK4@3091 | — | 75-H2F@808、75-ONF@809、75-VOF@810、75-SPF@811、75-PKF@812、75-F18@813 |
| 75-line | 75-line-G1@3086、75-line-J1@3090、75-line-X1@3108、75-line-X2@3113、75-line-X3@3120、75-line-X4@3121、75-line-X5@3123、75-line-X6@3133、75-line-X7@3137、75-line-X8@3139、75-line-X9@3147、75-line-X10@3162、75-line-X11@3165、75-line-X12@3170、75-line-X13@3177、75-line-Q14@3179、75-line-X14@3181、75-line-Q15@3187、75-line-X15@3188、75-line-Q16@3195、75-line-Q17@3201、75-line-X16@3202、75-line-X17@3205 | — | — |
| 75-rim | 75-WG1@3092、75-JC1@3093、75-JC2@3094 | 75-WG2@432 | 75-JCF@814、75-CBF@815、75-F19@816 |
| 75-guide | 75-GR1@3095、75-GR2@3096、75-GS1@3097 | — | 75-GRF@817、75-GSF@818、75-GPF@819、75-F20@820 |
| 75-analytic-free | 75-AT1@3098、75-AK1@3099、75-AK2@3100、75-AL1@3101、75-AL2@3102、75-AL3@3103、75-AL4@3104、75-AL5@3105、75-D516@3106、75-D517@3107 | — | 75-F21@821 |
| 75-power-field | 75-PW1@3109、75-PD1@3110、75-PO1@3111、75-PO2@3112 | — | 75-POF@822、75-PWF@823、75-PDF@824、75-F22@825 |
| 75-axial-split | 75-AXS1@3114、75-AXS2@3115、75-AXS3@3116、75-AXS4@3117、75-AXM1@3118、75-AXM2@3119 | — | 75-AXUF@826、75-F23@827 |
| 75-whole-ports | 75-WS1@3122、75-WS2@3124、75-WR1@3125 | 75-WSX@433 | 75-WSF@829、75-WRF@830、75-F24@831 |
| 75-reflect | 75-RFO1@3126、75-RFO2@3127、75-RFO3@3128、75-RFC1@3129 | 75-RFCX1@434 | 75-RFCF@832、75-RFOF@833、75-F25@834 |
| 75-heat | 75-HQ1@3130、75-HQ2@3131、75-HQ3@3132 | 75-HTX1@435 | 75-HTF@835、75-HQF@836、75-F26@837、75-Pressure-Recheck@838 |
| 75-hardy | 75-HE1@3134、75-HE2@3135、75-HBXr@3136 | 75-HBX@436 | 75-HEF@839、75-HBF@840、75-F27@841 |
| 75-plateau | 75-TR1@3138、75-TR2@3140、75-TR3@3141、75-TR4@3142、75-TR5@3143、75-AG1@3144、75-AG2@3145、75-AG3@3146 | 75-PLX@437、75-AGX@438 | 75-PLF@842、75-TRF@843、75-AGF@844、75-F28@845 |
| 75-transverse | 75-BE1@3148、75-HO1@3149 | — | 75-HOF@846、75-BEF@847、75-F29@848 |
| 75-critical | 75-ADJ1@3150、75-ADJ2@3151、75-CT1@3152、75-ADJ3@3153、75-ADJ4@3154、75-RIG1@3155、75-RIG2@3156、75-RIG3@3157、75-LOW1@3158、75-LOW2@3159、75-LOW3@3160、75-LOW4@3161、75-PAR1@3163 | 75-PARX@439、75-LOGX@440 | 75-ADJF@849、75-CTF@850、75-RIglobF@851、75-LOWF@852、75-LOGF@853、75-PARF@854、75-F30@855 |
| 75-interaction | 75-WIG1@3164、75-WIG2@3166、75-IP1@3167 | — | 75-F31@856 |
| 75-Laurent | 75-LC1@3168、75-ZM1@3169、75-ZM2@3171、75-ZM3@3172、75-ZM4@3173、75-ZM5@3174、75-DR520@3175 | — | 75-LCF@857、75-JPF@858、75-ZMF@859、75-F32@860 |
| 75-finitewall | 75-FTC1@3176、75-RCM1@3178 | — | 75-FTCF@861、75-RCMF@862、75-F33@863 |
| 75-marked | 75-MD1@3180、75-MZ1@3182 | — | 75-MZF@864、75-MDF@865、75-F34@866 |
| 75-leaf | 75-LT1@3183、75-LT1c@3184、75-LT2@3185、75-LT3@3186 | — | 75-LTF@867、75-F35@868 |
| 75-transfer | 75-GP1@3189、75-GP1s@3190、75-GP2@3191、75-GP3@3192、75-GP4@3193、75-DR521@3194、75-EG1@3196、75-EG2@3197、75-EG3@3198、75-EG4@3199、75-DR522@3200、75-GP4c@3203 | 75-EG5@441 | 75-EG0@869、75-EG6@870、75-F36@871 |
| 75-realpair | 75-MP1@3204、75-QR1@3206、75-QR2@3207、75-HTR1@3208、75-HTR3@3209、75-HTR4@3210、75-real-X18@3211、75-joint-X19@3217、75-joint-X20@3228、75-joint-X21@3231、75-cycle-J2@3241、75-line-X23@3250、75-line-X24@3253 | 75-QR3@442、75-HTR2@443、75-HTR5@444 | 75-MPF@872、75-QRF@873、75-HTRF@874、75-F37@875 |
| 75-current | 75-JC1@3212、75-JC2@3213、75-JC3@3214、75-KS1@3215、75-KS2@3216、75-KS3@3218、75-KS4@3219、75-KS5@3220、75-KS6@3221、75-KS3c@3222、75-DR523@3223 | — | 75-JCF@876、75-KSF@877、75-F38@878 |
| 75-link | 75-CL1@3224、75-CL2@3225、75-CL3@3226、75-CL4@3227、75-DR524@3229、75-DR525@3230、75-PSL1@3232、75-PSL2@3233、75-PSL3@3234 | — | 75-CLF@879、75-PSLF@880、75-F39@881 |
| 75-point | 75-EXP1@3235、75-EXP2@3236、75-EXP3@3237、75-EXP4@3238、75-EXP5@3239、75-EXP6@3240、75-EXP7@3242、75-CAU1@3243、75-CAU2@3244、75-CAU3@3245、75-DR526@3246、75-DR527@3247 | — | 75-EXPF@882、75-CAUF@883、75-F40@884 |
| 75-mobility | 75-GMOV1@3248、75-GMOV2@3249、75-GLAY1@3251、75-GLAY2@3252 | — | 75-GMOVF@885、75-GLAYF@886、75-F41@887 |
| 75-focal | 75-FH1@3254、75-FH2@3255、75-FH3@3256、75-FH4@3257、75-FH5@3258、75-focus-FT1@3262、75-DR528@3263、75-focus-FT2@3276、75-focus-FT3@3283、75-focus-FT4@3289、75-focus-FT5@3294、75-focus-FT6@3299、75-focus-FT7@3306、75-focus-FT8@3307 | — | 75-FHF@888、75-XCLF@889、75-F42@890 |
| 75-rapid | 75-RAP1@3259、75-RAP2@3260、75-RAP3@3261 | 75-RAPX@445 | 75-RAPF@891、75-F43@892 |
| 75-filter | 75-FIL1@3264、75-FIL2@3265、75-FIL3@3266、75-FIL3b@3267、75-FIL4@3268、75-ACL1@3269、75-ACL2@3270 | — | 75-FILF@893、75-ACLF@894、75-F44@895 |
| 75-sweep | 75-SCL1@3271、75-CAL1@3272 | — | 75-SCLF@896、75-CALF@897、75-F45@898 |
| 75-join | 75-HRN1@3273、75-HRN2@3274、75-HRN3@3275、75-HRN4@3277、75-HRN5@3278、75-HRN6@3279、75-SEW1@3280、75-SEW2@3281、75-SEW3@3282 | — | 75-HRNF@899、75-SEWF@900、75-F46@901 |
| 75-parwave | 75-PWM1@3284、75-PWM2@3285、75-PWM3@3286、75-PWM4@3287、75-PWM5@3288、75-PWM6@3290 | — | 75-PWMF@902、75-F47@903 |
| 75-screen | 75-SCR1@3291、75-SCR2@3292、75-SCR3@3293 | — | 75-SCRF@904、75-F48@905 |
| 75-portspin | 75-PSP1@3295、75-PSP2@3296、75-PSP3@3297、75-PSP4@3298、75-DR529-530@3302、75-DR531@3303 | 75-PSPX1@446 | 75-PSPF@906、75-F49@907 |
| 75-poleact | 75-PACT1@3300、75-PACT2@3301 | 75-PACTX1@447 | 75-PACTF@908、75-F50@909 |
| 75-hitorder | 75-HIT1@3304、75-HIT2@3305 | — | 75-HITF@910、75-F51@911 |
| 75-clamp | 75-CL1@3308、75-CL2@3309 | 75-CLX1@448 | 75-CLF@912、75-F52@913 |
| 76-focal | 76-focus-FT9@3310、76-focus-FT10@3315、76-focus-FT11@3323、76-focus-FT12@3335、76-focus-FT13@3348、76-focus-FT14@3362、76-focus-FT15@3367、76-focus-FT16@3377、76-focus-FT17@3383、76-focus-FT18@3389 | — | 76-focus-FTF1@920、76-focus-FTF2@929 |
| 76-kd | 76-KD1@3311、76-KD2@3312、76-KD3@3313 | 76-KDX1@449 | 76-KDF@916、76-F2@917 |
| 76-im | 76-IM1@3314 | 76-IMX@450 | 76-IMF@918、76-F3@919 |
| 76-release | 76-RL1@3316、76-SD1@3317、76-SD2@3318、76-SD3@3319、76-TR1@3320、76-TR2@3321、76-TR3@3322、76-TR4@3324、76-TR5@3325 | — | 76-RLF@921、76-SDF@922、76-TRF@923、76-F4@924 |
| 76-seg | 76-SEG1@3326、76-SEG2@3327、76-SEG3@3328 | — | 76-SEGF@925、76-F5@926 |
| 76-spatial | 76-MOR1@3329、76-MOR2@3330 | — | 76-MORF@927、76-F6@928 |
| 76-envelope | 76-ENV1@3331、76-ENV2@3332、76-ENV3@3333、76-ENV4@3334、76-ENV5@3336、76-DR532-535@3337 | — | 76-ENVF@930、76-F7@931 |
| 76-ampl | 76-LOG1@3338、76-LOG2@3339、76-LOG3@3340 | — | 76-LOGF@932、76-F8@933 |
| 76-gauss | 76-GA1@3341、76-GA2@3342、76-GA3@3343、76-GA4@3344 | — | 76-GAF@934、76-F9@935 |
| 76-Weyl | 76-WY1@3345、76-WY2@3346、76-WY3@3347、76-WY4@3349、76-WY5@3350、76-WY6@3351、76-WY7@3352、76-WY8@3353、76-WY9@3354、76-WY10@3355、76-WY11@3356、76-DR536@3357、76-DR537@3358、76-DR538@3359、76-DR539@3360 | 76-WYX@451 | 76-WYF0@936、76-WYF@937、76-F10@938 |
| 76-switch | 76-SW1@3361 | 76-SWX@452 | 76-SWF@939、76-F11@940 |
| 76-critical | 76-CA1@3363、76-CA2@3364、76-CR1@3365、76-CR2@3366、76-CR3@3368、76-DR540@3369、76-DR541@3370、76-DR542@3371、76-DR543@3372 | 76-CAX1@453、76-CRX@454 | 76-CAF1@941、76-CRF@942、76-F12@943 |
| 76-Hankel | 76-HK1@3373、76-HK2@3374、76-HK3@3375、76-HK4@3376、76-HK5@3378、76-DR544@3379、76-DR545@3380、76-DR546@3381、76-DR547@3382 | — | 76-HKF@944、76-F13@945 |
| 76-spinorbit | 76-SO1@3384、76-LC1@3385、76-LC2@3386、76-LC3@3387 | 76-SOX@455 | 76-SOF@946、76-LCF@947、76-F14@948 |
| 76-chirp | 76-CO1@3388 | 76-COX@456 | 76-COF@949、76-F15@950 |
| 74-BOR | — | — | 74-BORF@754 |
| 75-physical-recheck | — | — | 75-F17@807 |
| 75-ground | — | — | 75-pre-field@828 |
| 76-support | — | — | 76-SPF@914、76-F1@915 |

### 两个时间范围的索引

[合并索引](map-index.tsv) 共 13,612 行数据。前 12,201 行与[旧索引](https://github.com/ddd99-debug/single-far-field-root/blob/47c37915b946b0c0c6643b77aefab4506d40908d/map-index.tsv)逐字节相同，按下半部第 10 节解释。旧记录的路径从对应提交的仓库根目录计算。本分支根目录保留两批归档的路径。原始历史提交须按各自 SHA 提取。

追加 1411 行，其中 174 份编号资料，61 份文稿版本，61 次审核，1110 条作者记忆和 5 项其他记录。追加行的 commit 为空，路径相对此提交的仓库根目录，M 的 digest 是不含换行的原始行的 SHA-256，其余是文件字节的 SHA-256。新增的 D 编号用于定位稿件。V 指向绑定文件，完整请求与应答在同一目录。原始内部运行日志以散列定位。各类计数有交叠。原生事件流水见[记忆目录](research/cb3d-20261214/native/memory)。可按 related 检索作者的分支和 id，也可直接按 group 与 key 检索。[原本地导读生成器](research/cb3d-20261214/workspace/build-live-map.py)随档案保存。

---

<a id="frozen"></a>
## 冻结导读全文

以下保留早先的研究状态与指令语境，历史归档自述中的“当前”均指冻结时点。研究包链接按仓库相对路径定位，旧索引链接指向其冻结提交。

### 三维单远场 CB 唯一性问题 · 给接手 AI 的研究地图

**2026-12-13（香港时间）｜PAUSED · OPEN · NOT_LEAN_FORMALIZED**

这个仓库研究一个固定平面波能否区别任意两个合法三维声软障碍。当前成果已经把许多大类、几乎所有参数和多种假想反例机制分开处理。**任意给定的那一个实验仍可能落在例外集内。** 归档中没有一般唯一性的完整证明，也没有满足题设的精确反例通过独立全链核验。操作者已暂停研究。阅读、定位、复查历史状态不代表恢复目标。

这份导读站在 2026-11-29 设定长期目标之后回看全库，重点是截至 12 月 13 日暂停时的增量。与本文配套的 [map-index.tsv](https://github.com/ddd99-debug/single-far-field-root/blob/47c37915b946b0c0c6643b77aefab4506d40908d/map-index.tsv) 有 **12,201 行数据**，覆盖冻结时的 193 个分支头、历史来源、全套本轮目录和主要研究记忆。可先读本文，再按键取原件。历史工作保留各自的命题范围、版本与审核身份。

[快速接手](#quick) · [问题与符号](#problem) · [历史图谱](#history) · [推理主干](#spine) · [本轮成果](#new) · [最后前沿](#frontier) · [失败与修订](#fail) · [蓝图全表](#blueprint) · [容易漏检的稿件](#extra) · [索引与命令](#search) · [接续清单](#resume)

<a id="quick"></a>
## 1　先找对快照和证据

仓库为 [ddd99-debug/single-far-field-root](https://github.com/ddd99-debug/single-far-field-root)。本页在 `author/cb3d-rethlas-20261213` 的仓库根目录。以下相对路径从这个分支的根目录算起，研究包在 `research/cb3d-20261213/`。数学内容冻结于 [c178985242cc](https://github.com/ddd99-debug/single-far-field-root/tree/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213)，其父提交为 [当时的 main][H32]。本文与索引是其后的导读增补。索引中的 HEAD 是冻结时点，故本分支该行指向上述原始提交。

### 只有几分钟时

1. 读 [原题][S33] 和 [R2334][R2334]。确认实验、障碍和终点。机器记录使用 UTC，香港时间 11 月 29 日的首批请求始于 UTC 11 月 28 日。
2. 读第 4 节，把“给定一对”“给定参考体”“给定数据”“允许改变参数”分开。研究严格嵌套先打开 [R4][R4]，研究交叉先打开 [R17][R17]，准备构造反例先打开 [R5][R5]、[R6][R6]、[R13][R13]。
3. 读第 5–7 节，先核对与你的设想量词相同的最强结果，再看失败稿。只读最新的轴向工作会遗漏通用的有限性、泛型、尺度、参数例外集和共振约束。
4. 读 [R2329][R2329] 的比较，再用 [R2330][R2330]、[R2331][R2331]、[R2332][R2332]、[R2333][R2333] 和暂停记录校正当时的待审字样。没有新的研究授权时到此为止。

### 要复用证明时

| 问题 | 第一入口 | 追到哪一步 |
|---|---|---|
| 这个结论的精确量词是什么 | [文稿表][S45]、[蓝图目录][S46] | 读正文的 Statement、依赖、附录和证明，查原文里 any、fixed、among、if、assuming |
| 这个版本实际交给谁审过 | [原生审核表][S47]、[重试对应][S48] | 按证明散列取同一目录的 `request.json`、绑定文件和完整裁决，再核陈述散列 |
| 哪些旧工作已经做了 | [阅读记录][S49]、[12 月 4 日回顾][S50] | 前者分别记录本轮直接阅读、历史复核、机器比对。继续取历史提交中的原始证明和反检验 |
| 哪些方向走过且为什么停 | [失败记录][S51]、[模型反例][S52]、[裁决为 wrong 的稿件][S53] | 分辨命题为假、证明有缺口、某方法不足、条件未验证、数值上逼近这五种状态 |
| 现在可以引用什么 | [归档说明][S54]、[当前状态][S55]、[本轮结果说明][S56] | 核对日期。旧稿里的 ACTIVE、pending、CHECKPOINT、NO_NEW_INPUT 均有其当时语境 |

**编号约定**　C023 等是历史 continuation，W 是后期任务线，Pharos 用十六进制事实号。本文记 P6 为蓝图第 6 项，R6 为原生资料编号 6，D 为本导读给顶层文稿分配的检索号，V 采用实际审核目录名。它们互不等价。链接后的 `correct` 或 `wrong` 直接通往相同证明字节的回执。没有附标签的 R 可能是历史原文、分析笔记、提交记录或回执本身。P 链接指向冻结蓝图的行号，文件很大，网页不显示正文时用第 10 节的本地取段命令。

<a id="problem"></a>
## 2　数学合同与读文献时的换算

- 先任取并固定 $k>0$、$d\in S^2$。唯一入射为 $p(x)=e^{ikd\cdot x}$，系数严格为一。每个 $D$ 是非空、有界、路径连通开材料。**整个**边界是一侧嵌入的紧致连通 $C^\infty$ 曲面，$G_D=\mathbb R^3\setminus\overline D$ 连通。可有任意合法亏格、结和嵌入。
- $U_D=p+s_D$ 在整个 $G_D$ 满足 $(\Delta+k^2)U_D=0$，完整壁上 $U_D=0$，对 $s_D$ 施加出射 Sommerfeld 条件。仓库常用 FF4 约定

$$
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
$$

- 比较的是所有 $\theta\in S^2$ 的同一个**复函数**。远场算子的一列、整台算子、模方、有限传感器、若干入射的组合都要区分。用互易、时间反演或解析延拓导出的辅助对象须从现有信息推得。
- $E$ 表示 $G_A\cap G_B$ 的无界连通分支。Rellich 和唯一延拓给出 $U_A=U_B$ 于 $E$。共同流体的有界分支上，两边仍各有物理解，不能直接令它们相等。只把 $U_D$ 在材料内延零时会产生壁上分布源。做 Green 公式前写明法向取材料指向流体还是所在积分域的外法向。
- 归一化见 [P7][P7]。若 $Oe_3=d$，取 $D=k^{-1}O\widehat D$，则 $F_D(\theta;d,k)=k^{-1}F_{\widehat D}(O^T\theta;e_3,1)$。平移 $a$ 还带来 $e^{ik(d-\theta)\cdot a}$。同模不自动同相。

**成功条件**　证明对每一合法 $A,B$，相同列必有 $A=B$，或给出不同的合法 $A,B$，连同完整物理场和精确相等的复列。完成还要求独立核对整条证明链。两种终点都不能略去拓扑、隐流体、出射性、给定入射和全部量词。

<a id="history"></a>
## 3　设定本轮目标以前的仓库

### 3.1　从分支到原稿

本轮之前的 [源清单][S58] 统计 192 个分支头、1,019 个提交、45,886 个已索引的不同文本对象，另列 12 个大文本。[证明段统计][S59] 中 77,516 个证明段含重复、转载和修订。它们描述检索范围，不能据此声称逐行审完。加上本轮原始归档后，快照有 82 个 `author/`、79 个 `root/`、19 个 `infra/`、12 个 `archive/` 和 `main`。先在索引的 HEAD 组查名字与提交，再按内容定位。一个分支常携带许多前代的副本。

| 阶段 | 直接入口 | 应当保留的区别 |
|---|---|---|
| 早期 Sprint、A01、B01 | [早期与 B01][H60]、[B01 存档][H61] | 模型、独立反检验、形式化局部核、完整声软问题分层使用 |
| C001–C064 | [阶段表][H62]、[命题][H63]、[完整证明分组][H64] | C001 的目录后来滚动更新。C064 在固定表里缺原目录，完整历史路径复查也没有定位到 continuation_064。C063 的第二进程不能补作 C064。索引 C-src 给出表内证据落点 |
| C065–C121 | [逐项结论及未闭合推论][H65] | 先读范围及修订栏，尤其留心早期带前提的物理实现和后来真正建立的结论 |
| C122–C133 | [A01 原件][H66]、[续接目录所在提交][H67] | 在 A01 组按 `continuation_` 查 79 个证据位置，配合 12 个 archive 分支和后续修订。编号空档不据相邻序号补写 |
| C135–C158 | [C135][H68]、[C139][H69]、[C142][H70]、[C158][H71] | 逐目录看 activations 下的归档。C142 有待审和后续两个头。球、旋转椭球、三轴椭球和指定四次曲面的入射及证书条件不同 |
| Pharos 与后续 Rethlas | [3D 及 2D 原始载体][H72]、[Pharos 暂停复查][H73]、[后续研究][H74] | 选 3D 支路。CB2D、周期介质、多波实验和别的边界条件只能按原范围比较 |
| W 系列与十月末整理 | [W1][H75]、[W2][H76]、[W3][H77]、[W4][H78]、[W6][H79]、[W8][H80]、[W9][H81]、[外部定理迁移][H82]、[R1][R1] | 分别追踪恢复、有限实现、端点块、冻结源缩减、受迫领层和实补偿。W9 的六个实控制没有给出完整反馈代价下的有限步改善，见 [R11][R11] |

### 3.2　历史成果怎样接到本轮

1. **从条件有限到全纤维有限。** 早期有限多极、缺陷和条件有限结果有不同前提。固定一个可实现的完整列时用 C023 的 [R25][R25]、[R26][R26]。无界分支决定的二元编码、粗糙胞腔的下界和规则开集恢复都要保留。某参考体的上方只有有限候选，单凭这一点还缺覆盖全纤维的论证。
2. **暴露壁和几何分型。** 早期 C030 在后期携带稿常称 C033_COMPLETE，勿与 continuation_033 的轴对称局部延拓混淆。连读 [R17][R17]、[R18][R18]、[R19][R19] 和 [Pharos e069ec44][PHe069ec44db95bf21]。暴露共壁开片足以触发刚性，相切、平坦分离、横截交圈和有理角各有局部证明。只有把结论沿完整壁传播，才能转到严格嵌套或暴露横截两类。
3. **非零域、卫星和形变。** C054(B) 与 [78878123][PH788781237016f43a] 约束在参考体外增加小部件的竞争者，C055 涉及解析壁与响应的额外条件，C067 是真实 DtN 二阶形变。[ccec61f8][PHccec61f8b1a236b2] 的开稠密秩二与 [9c6765db][PH9c6765dbbdd8695f] 的原壁横截性作用不同。任意指定的另一壁未必经过流体中的开稠密集。新稿 R31 在一阶退化处另外处理二阶型。
4. **双相、填充、全壳迹。** C081 的 [R2][R2] 处理粗糙非零域，C084 的 [R3][R3] 处理填充分块，C088 的 [R4][R4] 给出严格嵌套的精确测试。有些基础稿允许更多连通分量，回到目标时逐项收回。C096 的 [R7][R7]、[R8][R8] 和 C108 的限定连接问题是反例设计的必读材料。
5. **最容易误报的反例。** C093–C095 实际研究分离环面、局部解析修正和同时全壁反馈。一起读 [R5][R5] 的证明、[R6][R6] 的冻结审查和 [R13][R13] 的 J1 乘积微分勘误。原构造使用分离部件。连成一个材料会改变所有壁上的场，公共正厚连接还可能制造暴露共壁。精确的放宽类别构造不能直接带入 CB。
6. **角谱与实际入射。** [R14][R14] 的 C135、[R16][R16] 的时间反演、[2abf7079][PH2abf707933a28273] 的正交补和 [bac853be][PHbac853bef83a2581] 的抽象酉路径先限定空间。本轮 [R15][R15] [correct][V15] 检验带光滑修正的原子入射。$\delta_d+h$ 的匹配、两个相反方向原子和 $L^2$ 密度核都不能自行消去 $h$。
7. **显式几何与近似。** C139 处理球对任意合法竞争者。C140–142 进入椭球与叶面证书，C143–158 有指定曲面、频带和轴向等限定。[b94bf5a4][PHb94bf5a4f5a56f58] 用于旋转问题。[BE009][PHbe009316fe50f7a8] 和 [R30][R30] 构造真实环形住房中的有限设计逼近，后接 R35 的能量代价。
8. **外部论证。** [R9][R9]、[R10][R10]、[R23][R23]、[两篇外部原件的出处][S109] 和阅读记录区分固定方向、变频与改变实验。原档对 Ramm 论证、局部恒等式及移植方案的检查须回到具体被检步骤。本文不提供新的文献裁定。

### 3.3　历史审核的三套口径

- **Rethlas**　[历史请求及返回][S110] 有 415 组不同陈述与证明、383 个不同返回正文，后者 352 correct、31 wrong。部分只能按同目录候选对照。[强绑定子集][S111] 有 104 次具备完整提示与散列绑定的运行，99 correct、5 wrong。两套统计不能相加。
- **Pharos**　[历史事实图][S112] 的 78 项事实与 101 条返回记录，按 [原始提示绑定][S113] 还原出 87 次不同运行，78 correct、9 wrong。[W4 的三份另列记录][S114] 单查。用 PH 的前驱事实号递归，再用 PH-run 找 [裁决][S115] 及 [整份事实][S116]。阅读末段说明无法替代核查被引用前驱。
- **Horizon / Lean**　[RHKernel][H117] 与 [公理检查][H118] 涉及指数多项式，[N18FlatGap][H119] 与 [公理检查][H120] 涉及平坦间隙和 Taylor 迹。核对导出的 Lean 命题和实际假设，整体 CB 未形式化。历史工作流作为来源保存，数学研究及证明审核的当前默认工具为原生 Rethlas。

### 3.4　另外几批容易被分支名遮住的工作

- R000 的 [Rellich 与延拓候选稿][H121]、[本征域链及反检验][H122] 可用来追踪早期符号。回到三维主线时用与本文物理合同相容的后续整稿。
- [MATH-001](https://github.com/ddd99-debug/single-far-field-root/blob/f1cff638b5f8b0a847f7bfd1e6d0d97c5aa7b4d4/research/MATH-001-UA-GLOBAL/RESULT.md) 留下全局口袋问题。[MATH-002](https://github.com/ddd99-debug/single-far-field-root/blob/3e05c322e461dbe87871c1a94f37a3ba430e2702/research/MATH-002-RADON-CROSSWALL/RESULT.md) 给出 Radon 跨壁方案的反模型，切片消去可能只重述流守恒。[MATH-003](https://github.com/ddd99-debug/single-far-field-root/blob/906872c30c8c4ab25caa52f94c4ba993ec9e27a4/research/MATH-003-PLANEWAVE-ANNIHILATOR/RESULT.md) 的平面波零化子仍遇到既有 Gram 矩阵。[MATH-004](https://github.com/ddd99-debug/single-far-field-root/blob/4bc7c0e47461d577816489d7b6bb8dc39d4b51f4/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/RESULT.md) 指出物理外迹替换漏掉外域 DtN 项。[MATH-005](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/RESULT.md) 和阅读记录所引更正件给出保持双重本征值却有正的实际迹距离的族。这解释了为什么重数还要配合迹空间。
- [C134][H123] 的 `publication/archives` 同时有增量、停止和最后交接。看 `stop_001/files/math/roles` 下的填充定位、双源变换、相位秩、谱限制与反检验，最后按 `user_stop_final_001` 确定状态。十月末另见 [原目标路线重估][H124]、[探索材料][H125]、[专家简报归档][H126]。
- [二维 CB 分库 R001–R017](https://github.com/ddd99-debug/single-far-field-root/tree/a3331d9111f12cbdccee1ec8171929016b26866d/research/CB2D_UNIQUENESS/rounds) 可按源边界、作用量尾、混合源、双壁、层源、全局交、暴露迹、非线性、谱几何与秩二源追溯。先读同级上层 PROBLEM，再查各轮 `results/frozen`。同名 author 头可能只有任务输入。二维的零集维数、核和拓扑必须重新论证后方可用于三维。

<a id="spine"></a>
## 4　把证明拼起来之前，先找到所处的分支

### 4.1　四种固定对象

| 先固定什么 | 可以问什么 | 不能交换的量词 |
|---|---|---|
| 两个不同材料 $A,B$ | 匹配入射有多大、接收方向怎么选、频率零点有多密 | 换入射或频率后，原问题允许换竞争者 |
| 一个参考 $A$ 和一个实验 | 对任意 $B$ 能否判等 | 若只排除了伸出 $A$ 的 $B$，还要查严格内含 |
| 一个可实现的列 $F$ | 全部实现 $\mathscr D(F)$ 的数目、包围球、对称性、公共源 | 有限个仍可能有两个，候选的公共性质未必唯一指定材料 |
| 一条序列、曲线或一个紧族 | 极限约束、例外集的大小、一致常数 | 一般题没有先验紧性或可变实验，单点可能是例外 |

### 4.2　从相等到几何，再到完整边值问题

**第一步，找到真实差异区域。** 固定相等列。$E$ 上相等，暴露在 $E$ 的另一壁给出零迹。检查 [R27][R27] 及 C033/C044 的传播论证，先排除可判等的共壁或接触情形。余下的严格嵌套和暴露横截在下两段使用不同的边界条件。[R180][R180] [correct][V180] 讨论所有相关共同流体分支上场均兼容时的共同材料开集，使用前要另证那个条件。

**严格嵌套 N。** 取 $\overline A\subset B$，$W=B\setminus\overline A$。令 $E_k(W)$ 为整个 $W$ 上频率 $k^2$ 的 Dirichlet 本征空间，复线性化。$q_B$ 是从 $G_B$ 侧读到的实际总场 $\partial_{\nu_B}U_B$，$\nu_B$ 指出 $B$。C088 的测试可写作

$$
F_A=F_B\quad\Longleftrightarrow\quad
q_B\in\{\partial_{\nu_B}v|_{\partial B}:v\in E_k(W)\}.
$$

正向取 $U_A|_W$。反向在 $\partial B$ 上用同方向的值与导数接合 $v,U_B$，消掉界面分布项，再用 $G_A$ 中物理解的唯一性。这里的关键是**指定平面产生的完整函数 $q_B$**。本征值存在、重数够大、若干矩相符、可调入射下相等都还缺这一步。取相反法向时先统一符号。

**暴露横截 X。** 从 [R17][R17]、[R18][R18] 到 [R252][R252] [correct][V252]。分别标出真实壁、对方壁、面向 $E$ 的部分、隐藏共同流体和交圈。要核对分片的完整余法向、符号、可拼接性以及双方各自在自身完整外域的方程。交圈局部的有理夹角、消失阶和解析延拓只控制相邻胚。[R151][R151] [correct][V151] 给出扭转直角情形的相位约束，[R621][R621] [correct][V621] 的局部 Helmholtz 交圈反检验提醒同样的局部零几何可以存在。不能把 X 人为截成一个光滑嵌套壳。

**共同的谱代价。** 对实际总场的有界非零连通域 $V$，用截断及延零证 $U|_V\in H^1_0(V)$，不要求人工边界光滑。若两实相位线性相关，该关系沿整个自身外域延拓，与单位行波和出射修正的远处行为冲突。于是存在两个独立实本征方向。非零绕数、流量、第三本征值或更精细的体积约束，须看各稿对 $V$、比较腔及填充域的确切定义。不能把 $\{U\ne0\}$ 的一个分支与 $G_A\setminus\overline E$ 整体互换。

### 4.3　怎样从有限走到更强的约束

- [P1][P1] 固定不同体对，在共同大球上匹配 Cauchy 数据，得到有限维解对空间。[P81][P81] 的方向计数为 $2M-\lfloor s/6\rfloor\le N$，其中 $M$ 是相同列的实入射方向数，$s$ 是其中也有反向匹配的方向数，$N$ 是所取真实比较腔的 Dirichlet 重数。先核实这三个量属于同一固定体对。
- C023 → [P6][P6]。选全纤维中一个按包含极小的 $D_*$，记 $N_*$ 为其自身外域内有界非零分支数，得到 $1\le|\mathscr D(F)|\le 2^{N_*}$。极小不要求它包含于所有候选。若连续对称群作用保持该实验及数据，轨道连续且有限，于是每个候选各自固定。有限循环群仍可能置换候选。
- [P67][P67] 把不同的 $B\not\subset A$ 单射到不同的有界非零分支，并要求在 $B$ 上有朝 $E$ 的正则片。极小参考下改进为 $1+r$ 型计数。[R120][R120] [correct][V120] 的第三本征值体积常数、[R1306][R1306] [correct][V1306] 的统一住房进一步控制 $r$。如果 $A$ 不是极小的，严格内部竞争者要另查。
- [R206][R206] [correct][V206] 提供一条特别实用的组合。$\mathcal N(A,k,d)=\{x\in G_A:U_A(x)\ne0\}$ 连通时，不同竞争者只能有 $\overline B\subset A$。若 $A$ 的整壁上有一个非实解析胚，严格内含要求的解析性也被排除。若 $A$ 本身解析，最后这步不能照搬。

<a id="new"></a>
## 5　设置目标以来的新增结果

下文按能解决的子问题排列。每一个带裁决的入口都可以独立打开原稿和回执。某些原稿把前人成果列为前提，例如 C095 或 Pharos 的构造。单稿接受的范围只到它所声明的依赖边界。第 8 节按蓝图次序补足路线，第 9 节覆盖在 R 表里找不到同字节文本的已通过文稿。

### 5.1　形状、尺寸与局部变化

| 入口 | 可以复用的结论 | 对一般题还缺什么 |
|---|---|---|
| [R31][R31] [correct][V31]、[R33][R33] [correct][V33] | 可只动指定壁片。前者在固定实验的光滑形变中使流体里的复零横截，结合非解析壁片得到泛型唯一。后者在指定片附近构造唯一体，控制 Hausdorff 距离、容量和远场收敛 | 两种逼近拓扑不同。近邻数据唯一不推出极限数据唯一 |
| [R95][R95] [correct][V95]、[R224][R224] [correct][V224] | 每个光滑环境同痕类有同一个剩余子集，对所有正频率和所有方向同时唯一。R95 通过四点与伴随处理不可数参数，R224 另研究局部形变的去心直线 | 不能把固定参数的剩余集作不可数交。剩余集外可能仍有特定参考体 |
| [R206][R206] [correct][V206]、[R804][R804] [correct][V804]、[R845][R845] [correct][V845] | 非零集连通性在文中 Mosco 收敛下稳定。在紧正频带全部方向下连通的形状构成开稠密类。R804 处理与轴相交的旋转体解析近似，R845 在各光滑壁类中构造给定频带内可识别的解析参考 | 连通性对解析壁仍允许严格内含。存在稠密的解析例子不覆盖全部解析体 |
| [P106][P106]、[R57][R57] [correct][V57] | 参考体容于半径 $1/k$ 的闭球时可排除任意大小对手。另一判据按 $k\bar A$ 的格点局部 Newton 容量 $c_i$ 要求 $\sup_x\sum_i c_i/(1+\lvert x-i\rvert)$ 足够小，允许总容量和直径无界 | 不能用总容量或直径直接替代局部加权判据 |
| [R445][R445] [correct][V445]、[R820][R820] [correct][V820]、[R1306][R1306] [correct][V1306] | 在指定频率范围内，足够靠近参考体且未显著外伸的不同竞争者必须退入有正间距的内部。固定光滑 $A$ 有一个只依赖 $A$ 的球包住全部频率与方向的所有实现，每个实验的纤维大小为 $O_A((1+k)^3)$ | 统一有界没有提供竞争壁的统一曲率、拓扑或紧性 |

**复核建议**　R31 中首阶秩退化要读带极点的真实 Green 伴随和一阶核上的 Hessian。R95 的同时结论要看如何在四条不同平行线上选择观测。R206 的稳定性要检查共同包围球和闭材料的准处处零约束。只抄结论会漏掉从点态到同时量词的主要工作。

### 5.2　几何可识别类与可直接用数据检查的条件

1. **旋转体的非轴向入射。** [R191][R191] [correct][V191] 的参考体可以是任意光滑旋转体，只要 $d$ 不平行于旋转轴，竞争体完全不要求有对称性。证明利用方位变量 $\xi=e^{i\phi}$，入射的横向项含 $c\xi+\bar c/\xi$，$c\ne0$，再研究复化和紧曲线。$c=0$ 时关键步骤消失。[R193][R193] [correct][V193] 更给出判据。相对所测非平行轴过点 $o$ 中心化 $e^{ik\theta\cdot o}F$，若且唯若有正的有限常数使
   $$|f_{nm}|\le C A^n L^{|m|}/\big((2n+1)!!\,|m|!\big),$$
   材料绕该轴旋转不变，此时唯一。这个估计与第 6 节的轴向估计不同。
2. **环面和椭圆子午线。** [R81][R81] [correct][V81] 的实心圆环面族、[R218][R218] [correct][V218] 的水平椭圆和 [R220][R220] [correct][V220] 的倾斜情形到 [R602][R602] [correct][V602] 的径向及轴向对齐椭圆截面，逐步改变可比较的形状。R602 包含圆截面和两种长短轴次序，轴向结论须保留比较类。非轴向对任意对手已有 R191。
3. **球的完全识别。** 从 C139 到 [R336][R336] [correct][V336] 的有限解析邻域，另看 [P224][P224]、[P225][P225]。若以 $c$ 为中心的球谐投影 $f_\ell$ 满足 $\limsup ((\ell!)^2\|f_\ell\|_\infty)^{1/\ell}<\infty$，则材料为以 $c$ 为心的球，半径 $a$ 对应值为 $(ka)^2/4$。P225 将假设放宽到每个 $\epsilon>0$ 的接近二次阶乘衰减，见原文参数范围。
4. **测量强度的增长阶。** [R1627][R1627] [correct][V1627]、[R2076][R2076] [correct][V2076] 用复单位二次曲面上 $I=FF^\#$，$F^\#(z)=\overline{F(\bar z)}$ 的增长阶。后者给出球为 $1/2$、其余为 $1$ 的间隙。强度能识别球这一类别，中心仍需利用复列的平移相位。不要把 $I$ 的阶直接改成未中心化 $F$ 的阶。
5. **代数曲面与群作用。** [R137][R137] [correct][V137]、[R1532][R1532] [correct][V1532]、[R1548][R1548] [correct][V1548]、[R2058][R2058] [correct][V2058]、[R2092][R2092] [correct][V2092] 分别引向反射轨道、局部微分轨道、仿射作用、点状凸源支撑与代数壁片、给定次数内的开类。R2092 有双曲性、复射影光滑性及横截条件。[R2232][R2232] [correct][V2232] 在附录指定的双曲参考及普通结点比较类中至多一个不同对手，允许总共两个。
6. **高阶循环对称。** [R69][R69] [correct][V69]、[R2199][R2199] [correct][V2199]、[R2201][R2201] [correct][V2201] 从列的有限旋转到任意高阶对手。对所列紧代数族或有限参数紧解析族及频带，高阶轴与 $d$ 有任意小的非零夹角仍可排除不同对手。严格平行、一般无限维紧族均须单查。

### 5.3　改变参数来描述例外集

这是防止重复研究最有用的一组。下表中每个被测点都只用一列。即使每个例外点允许不同的竞争体，也有很强的限制。

| 已固定 | 新结论 | 仍允许 |
|---|---|---|
| 给定 $A,k$ | [R2111][R2111] [correct][V2111] 的坏方向包含于复单位二次曲面的局部多极集，实球面面积为零。每条实代数曲线的正则弧上又有逐曲线的极集结论，含每条大圆与非退化纬圈 | 指定 $d$ 本身在其中 |
| 给定 $A,d$ | [R2114][R2114] [correct][V2114] 的坏正频率包含于频率平面的极集。证明区分平稳零片与跨竞争者的延拓比较 | 极集未必离散或为空 |
| 给定 $A$ 及一条代数波矢曲线 | [R2149][R2149] [correct][V2149] 允许 $k,d$ 同时变。用紧 Riemann 面的亚纯参数且 $p\cdot p=\lambda^2$，实弧取 $\lambda>0$ | 不能用曲线方向的结论代替某点上的排除 |
| 给定 $A$ 及带指定端部增长的超越曲线 | [R2239][R2239] [correct][V2239]、[R2265][R2265] [correct][V2265] 借平移对数推广至所列三角方向曲线和代数方位角，须读端部条件 R1 | 任意光滑参数曲线未自动满足增长与实性条件 |
| 给定 $A$ 及紧频带 | [R2153][R2153] [correct][V2153] 有一个不含非常数半代数弧的紧次解析例外集，在其外非零集连通，不同竞争者只能严格在内，且参考壁要解析 | 此处控制的是外伸和有界非零域，严格内部情形需另证 |

**证明入口**　R2111 的章节依次给出公共图册、排除移动共同超曲面、在公共图上得到静止性，再比较来自不同竞争者的延拓路径。R2114 对频率变量单独处理，不能默认一般复频率下有相同的指数型。R2149 与 R2265 要重新核对曲线的极点和端部。沿一族几乎处处成立不足以在固定坏点作极限，因为竞争者可以变化。

**另一个经常混淆的量词**　[R529][R529] [correct][V529] 先固定一对体。几乎处处选定的四个接收方向可同时控制这对体的所有正频率与方向，紧频带有范数估计。这没有给出一组对所有未知体通用的四个接收器。[R1574][R1574] [correct][V1574]、[R1587][R1587] [correct][V1587] 允许未知平移或仿射放置，仍保留固定模板。模板退化还需检查平面屏极限。

### 5.4　固定频率、两相与谱流

按 [R107][R107] [correct][V107]、[R109][R109] [correct][V109]、[R1263][R1263] [correct][V1263]、[R1267][R1267]、[R1271][R1271] [correct][V1271] 的顺序读。先前两稿已经有固定频率填充、指定列有向面积、时间反演、逐腔重数。R1267 专门校正优先次序。随波数改变的物理散射与固定 $k$ 增加障碍势是两条不同路径。

- 若嵌套匹配，任一非平凡相位要在有限正填充强度出现。对逐腔的双重性须避开硬端点的例外相位。逐腔迹积分至少 $4\pi$，说明所需谱代价。
- R1271 对任意严格嵌套 $A,B$，$W=B\setminus\bar A$，在 $G_A$ 增加 $tw\mathbf1_W$，$w\in L^\infty$ 有正下界。把 $S_A^*S_B$ 的非平凡本征值写成 $e^{-i\beta_j}$，$0<\beta_j<2\pi$。$P_w(\alpha)$ 按重数计有限正强度上 $S_A^*S_t$ 穿过 $e^{-i\alpha}$ 的次数，则对 $0<\alpha<2\pi$，
  $$P_w(\alpha)=N^D_W((0,k^2])+\#\{j:\alpha<\beta_j<2\pi\}.$$
- **这个公式无须发生单列匹配。** 壳层本已有所需双重共振时，相应计数门槛会自动满足。改填充权、加相位采样、加端点迹范数余量，都不能仅凭这些数找出指定行波。还要检验列本身的轨迹、完整余法向或相位之间的耦合。[R1240][R1240] [correct][V1240] 是有界域 Hermitian 算子束的另一入口。

### 5.5　构造、退化与数值拟合

| 哪一项可以做到 | 原文 | 逐个有限阶段还要检查什么 |
|---|---|---|
| 环形住房中真实逼近，固定角扇区的隐藏能量增长 | [R35][R35] [correct][V35]、[R30][R30] | 外部观察领上很接近与全角列精确相等有别。跟踪是否出现能量失控 |
| C095 输入下的严格嵌套、完整外壁迹趋零、有限指定喷射或接收点精确符合 | [R348][R348] [correct][V348]、[R519][R519] [correct][V519] | 连通化之后剩余无限多个条件和全部互反馈 |
| 有限接收点完全相等而另一个接收点可保留差异，及双重壳谱下整列趋近固定球 | [R1211][R1211] [correct][V1211]、[R1213][R1213] [correct][V1213] | 即使两实相位投影都保留下界且谱隙不退化，极限相等也没有给出有限阶段的 CB 对 |
| 紧双壁对光滑角照明确切匹配，入射局部趋向单位平面 | [R926][R926] [correct][V926]、[R1063][R1063] [correct][V1063]、[R1081][R1081] [correct][V1081] | 每个有限指标处的入射分布；单实相位的完整壁与复总场的完整零壁 |
| 缩孔、腔室和分离模块，弱极限中留下有限秩效应或共振 | [R269][R269] [correct][V269]、[R300][R300] [correct][V300]、[R410][R410] [correct][V410]、[R989][R989] [correct][V989]、[R1164][R1164] [correct][V1164]、[R1178][R1178] [correct][V1178]、[R1025][R1025] [correct][V1025]、[R1029][R1029] [correct][V1029] | 区分固定真壁、屏、极限测度、Robin 响应和真实 Dirichlet 材料。实轴处不能无条件交换极限与逆算子 |
| 真实材料上的涡旋、相位与测量盲区 | [R859][R859] [correct][V859]、[R895][R895] [correct][V895]、[R1697][R1697] [correct][V1697]、[P238][P238] | 零曲线的维数、符号选择、两相同时为零及是否形成分离的闭曲面 |

**需要反例时先作四次验算。** 每个有限阶段的几何是否合格，所用入射是否严格为 $\delta_d$，差场是否在整张物理界面满足相容条件，远场相等是否是逐方向的解析恒等式。只要有一项需要取极限，写出极限对象的材料、整壁、外域、迹与辐射条件，再讨论它是不是原题对象。

### 5.6　源支撑、隐藏分支、实叶与能量

- **等效源不唯一。** 用 [R123][R123] [correct][V123]、[R167][R167] [correct][V167]、[R289][R289] [correct][V289]、[R317][R317] [correct][V317]、[R647][R647] [correct][V647]、[R1123][R1123] [correct][V1123]、[R1149][R1149] [correct][V1149]、[R2058][R2058] [correct][V2058] 分清所有紧支分布源的凸包交、能取到的支撑、点奇性、焦盘或平面屏和真实材料。区分某支撑上能产生该列与每个支撑必须碰到某条线。用已知测试体反求出射迹的有界性时，超出值域要保留无穷值。
- **有界共同流体。** [R274][R274] [correct][V274]、[R1671][R1671] [correct][V1671] 引入固定曲面的单、双层远场值域来检验选中的隐藏分支。先核对曲面的相对位置和选取的分支，核对是否同时有两边的 Cauchy 数据。不能先把隐流体填死再宣称从实测列恢复了内部。
- **实接触和持续匹配。** [R1952][R1952] [correct][V1952]、[R1979][R1979] [correct][V1979]、[R1950][R1950]、[R1982][R1982]、[R1997][R1997] 是解析叶、沿叶输运、通量原函数、带符号根和分支指标的入口。读清沿一片持续相等、单点零、有限阶喷射、沿闭轨返回四种假设。一个面积积分不能随意升级为整个壁上的恒等式。
- **复特征线与角代价。** [R1772][R1772] [correct][V1772]、[R1801][R1801] [correct][V1801]、[R1825][R1825] [correct][V1825]、[R1889][R1889] [correct][V1889]、[R1923][R1923] [correct][V1923]、[R2007][R2007] [correct][V2007]、[R2032][R2032] 依次指向焦盘外接触根、旋转球面、逆共形二次曲面、自由第三变量、赤道接触、复锥横截与角系数。逐项查核心的形状、延拓域、分支数及特征例外。[P465][P465] 所用的正系数是否由实验提供，是动用重建前必须另证的前提。
- **势能和压力。** [P509][P509]–[P513][P513] 将 Airy 势、模能量和边缘值关联。最后一项给出有界能量、列趋向同一固定体却留下额外腔模的序列。这能反检验从列收敛推出内部能量唯一的步骤，尚不能反驳精确同列的唯一性。

### 5.7　高频和共振

1. 先看 [R464][R464] [correct][V464]、[R479][R479] [correct][V479]、[R492][R492] [correct][V492]、[R1051][R1051] [correct][V1051]、[R2144][R2144] [correct][V2144]、[R2211][R2211] [correct][V2211]，分别定位横向支撑差、固定体对、受限孔径或阵列、解析极限、上游图与凸成员。不同结果的常数可能依赖参考体、整个紧族、频带及投影间隙。
2. [R2223][R2223] [correct][V2223]、[R2227][R2227] [correct][V2227]、[R2229][R2229] 从一个好的横向支撑推进到紧光滑族。在同一个 $C^\infty$ 法向图紧族中，高频有不同成员同列时，对每个成员看 $(a,b)\mapsto a\Re U+b\Im U$ 到共同球内自身流体的实 $L^2$ 映射。两体合计四个奇异值中至少两个不小于 $e^{ck}$，合计至少两个按重数计的出射 Dirichlet 波数共振在 $e^{-ck}$ 邻域。若一方次指数有界，另一方的最小实相位范数也必须指数大。
3. [R2269][R2269] [correct][V2269] 允许两个移动的 $C^1$ 极限，要求 Hausdorff 收敛、带材料侧的整壁局部 $C^1$ 图收敛且无附加片，$k_j\to\infty,\ d_j\to d$。两侧局部总场 $L^2$ 范数有界时，极限的支撑函数在单位法向 $d\cdot N\le0$ 上相同。仅有次指数界时只在 $-\epsilon<d\cdot N\le0$ 的带上相同。既不能去掉单位法向，也不能从极限支撑函数直接恢复每个有限指标的非凸体。

<a id="frontier"></a>
## 6　暂停前的前沿，按逻辑依赖阅读

### 6.1　从实子午线到复乘积

读 [R1416][R1416] [correct][V1416]、[R1724][R1724] [correct][V1724]、[R1747][R1747] [correct][V1747]、[R1760][R1760]、[R1883][R1883] [correct][V1883]、[R1891][R1891]。取带符号半径 $r$ 和高度 $z$，把 $\alpha=r+iz,\ \beta=r-iz$ 作为独立复变量。要区分端部旋转不变、单值实延拓、辅助核心、与轴相交的圆盘型截面及环形核心。所谓自然核心还要求原文规定的不可越壁延拓性。核上没有自动给定零迹。取实对角线时要恢复根的标记和物理侧。

- [R2246][R2246] [correct][V2246] 在实空间去掉一点后有单值延拓的假设下研究非对称子午线束。[R2253][R2253] [correct][V2253] 处理轴向穿孔，强调闭的纯一维复解析集。未证明每个列都有这样的孤立奇性。
- [R2272][R2272] [correct][V2272] 对该稿的光滑轴向自然核心，把普通接触推前成测度，控制所有实现超出核心的总体积。文中量 $B$ 有限时，数目至多 $1+\lfloor B/V_k\rfloor$，$V_k=(4\pi/3)(\pi/k)^3$，故 $B<V_k$ 足以唯一。$B$ 来自接触数据的指定积分。不能把它换作未知本体的体积。
- [R2277][R2277] [correct][V2277] 在所设轴向子午线乘积上排除共同曲线向无穷远逃逸，给普通接触支撑有界性。[R2296][R2296] [correct][V2296] 借 Green 互易从普通接触恢复约化的共同复曲线并，忘掉平方根标记。实对角线候选集合里仍需选出完整物理闭曲线。
- [R2293][R2293] [correct][V2293] 放宽旋转要求，在指定投影端排除共同曲线逃逸，仍可有孤立同时零点。[R2300][R2300] [correct][V2300] 对凸体的共同超曲面把相应逃逸限制到掠射轮廓。[R2288][R2288] 是这批工作的比较记录，修订状态以回执为准。

### 6.2　最后四个结果为何要分开

[R2310][R2310] [correct][V2310] 给出缩放片上 Borel 奇性输运。下面的坐标第三轴取 $d$，$b$ 在避开指定实体投影的开盘中，核根按原稿连续选择。令

$$
Z_1-i Z_2=t^2,\qquad Z_1+i Z_2=b-u^2,\qquad Z_3=tu,\qquad
u=G(t^{-1/h},b),\quad g(b)=G(0,b).
$$

这里 $h$ 是有限覆盖次数。共同零图的两种有符号总场、核根的两个选取、覆盖旋转后得到的不同图是三类对象。复平方为双线性平方。下面只在各稿的延拓域和图假设内使用。

| 原稿和原生回执 | 得到的约束 | 不能省掉的条件 |
|---|---|---|
| [R2312][R2312] [correct][V2312] | 允许任意有限 Puiseux 分歧，首项满足 $g\equiv0$ 或 $g^2=b-P$。排除附近的非零极限倾角后有有限的投影中心列表 | 共同超曲面有正维除子结构，孤立根不够。断言 $P$ 落在原实体投影还有填充像条件 |
| [R2317][R2317] [correct][V2317] | 两符号的 Laguerre 障碍排除文中一类共同非零首项 | 变换在相应点具有限极部和正则对数余项，即条件 (L)。本性奇性及 $g\equiv0$ 仍在 |
| [R2324][R2324] [correct][V2324] | 对同一实测列，一切合格的非零首项中心对应至多一条平行于 $d$ 的实轴，跨覆盖次数、图、选根、延拓实体与实现统一 | 非零条件加在 $g$ 上，允许 $P=0$。结论不保证有这样的图，也不要求原体已轴对称 |
| [R2327][R2327] [correct][V2327] | 对次线性高度 $z=o(t)$ 的全纯零图，在每个较小开集内可找到一些纤维，任意固定管宽下只有所给单根。于是同符号同选根、相距有界的两张图不能保持不同 | 这些纤维所在开集可以缩小。不能交换两个根选取，也未排除次线性但差距无界的分支 |

R2324 的可观测约束值得单独保存。把轴写成 $o+\mathbb R d$，$o\cdot d=0$，$o_1+io_2=P$，取 $e^{ik\omega\cdot o}F(\omega;d)$ 在极轴 $d$ 下的正交球谐系数。对任意 $\delta>0$，

$$
 |f_{nm}|\le C_\delta\,\delta^n\frac{n!}{(n+|m|)!},\qquad |m|\le n .
$$

证明入口是两根求和后的整函数表示、沿偏移参数延拓、零指数型和中心唯一性。R2327 则由增长极大处的正规族和垂向剖面控制根。把这个界代入非轴向 R193 会同时改变轴的方向条件和衰减要求。

**还缺的推论**　没有证明每一对不同的物理实现都通向上述复逃逸图。即使进入这一情形，也要处理零首项、更复杂的奇性和不同选根。有限目标接触、受困直线、真实交叉壁、隐藏共同流体仍可能绕过这一路。暂停前关于非轴向受困分支的径向零点分布只有设想。[R2329][R2329] 写作时尚待的 R2324、R2327 已分别在 R2330–2331、R2332–2333 取得回执。

<a id="fail"></a>
## 7　如何识别反例、失败稿和修订稿

### 7.1　先按失败机制检索

| 想采用的推理 | 已有的压力测试 | 重用前必须补的论证 |
|---|---|---|
| 同一远场使所有共同流体里都相等 | C011、[R2][R2]、[R1671][R1671] [correct][V1671] | 证明所选分支上的真实延拓或值域条件 |
| 两个独立本征函数足以构造匹配 | MATH-005、[R4][R4]、[R955][R955] [correct][V955]、[R1213][R1213] [correct][V1213] | 指定行波余法向落入完整外壁迹空间 |
| 连接已知分离构造只产生小误差 | [R5][R5]、[R7][R7]、[R13][R13]、[R348][R348] [correct][V348] | 连通后整壁的精确同时反馈，排除暴露共壁和隐藏界面漏项 |
| 所有角原子都只能占一维 | [R14][R14]、[R15][R15] [correct][V15]、[R28][R28] | 区分原子投影秩与无平滑尾的纯入射，追踪反向原子 |
| 相位整圈数足够大便逼出指定入射 | [R107][R107] [correct][V107]、[R109][R109] [correct][V109]、[R1271][R1271] [correct][V1271] | 说明谱计数以外的哪一项识别指定列 |
| 四个接收器或任意多阶有限数据已经足够 | [R529][R529] [correct][V529] 与 [R1211][R1211] [correct][V1211] 并读 | 说明接收器是否依赖未知体对，处理阵列外的整列 |
| 一列趋于另一列且有防退化谱隙，就能取极限 | [R35][R35] [correct][V35]、[R1213][R1213] [correct][V1213]、[P513][P513] | 确保材料、边界、场、能量和不同性都在同一极限中保留 |
| 极小异常集可由连续性消除 | [R2111][R2111] [correct][V2111]、[R2114][R2114] [correct][V2114]、[R2153][R2153] [correct][V2153] | 排除个别孤立参数和随参数换体，证明足够的紧性及闭性 |
| 所有复零点都按同一逃逸规律 | [R199][R199] [correct][V199]、[R2253][R2253] [correct][V2253]、[R2293][R2293] [correct][V2293] | 明确维数、不可约分支、根的标记、投影端与孤立点 |
| 找到唯一轴即可判定唯一材料 | [R193][R193] [correct][V193]、[R2324][R2324] [correct][V2324]、[R2327][R2327] [correct][V2327] | 证明旋转对称、轴向情形下的唯一性以及图的存在和覆盖性 |

### 7.2　按真实退稿原因复核

左栏链接的 wrong 指该次送审。右边的结论需重新读其 Statement，可能补了假设、缩小了范围或改写了论证。两稿同题也不能将右栏的裁决填回左栏。

| 先读错误报告 | 再读的文本 | 核对点 |
|---|---|---|
| [R196][R196] [wrong][V196] | [R199][R199] [correct][V199] | 全体共同零点与一维成分上的点 |
| [R351][R351] [wrong][V351] | [R379][R379] [correct][V379] | 出射展开需要完整可用的外球壳及几何包含条件 |
| [R518][R518] [wrong][V518] | [R529][R529] [correct][V529] | 接收器等价定理的末句不能越过全列唯一性本身 |
| [R796][R796] [wrong][V796] | [R804][R804] [correct][V804] | 复延拓的第二对数奇性及附录引用范围 |
| [R1268][R1268] [wrong][V1268] | [R1271][R1271] [correct][V1271] | 早期双重穿越在端点谱上的例外与新公式的精确端点 |
| [R1463][R1463] [wrong][V1463] | [R1468][R1468] [correct][V1468] | 标题也发生变化，逐项比较三阶谱测试与实际双壁变分 |
| [R1691][R1691] [wrong][V1691] | [R1697][R1697] [correct][V1697] | 定义每个竞争体的真实入射、迹与辐射条件 |
| [R2034][R2034] [wrong][V2034]、[R2064][R2064] [wrong][V2064] | [R2042][R2042]、[R2070][R2070] | 有后续文本，两份后续稿均为 NO_DIRECT_MATCH，不能因文件后缀 v2 就称其已通过 |
| [R2243][R2243] [wrong][V2243] | [R2253][R2253] [correct][V2253] | 纯一维闭解析集，混入孤立点后不能沿用曲线的增长论证 |
| [R2258][R2258] [wrong][V2258] | [R2269][R2269] [correct][V2269] | 法向限为单位向量，区分局部范数有界和次指数增长 |
| [R2283][R2283] [wrong][V2283]、[R2285][R2285] [wrong][V2285] | [R2293][R2293] [correct][V2293]、[R2300][R2300] [correct][V2300] | 外域共形映射、Green 函数、边缘 Lipschitz 估计及权重比较 |

全文索引中 108 个 wrong 的 V 行有 103 个能找到标题完全相同的 correct 文稿，标在 `related` 的 `same-title=` 后。这个字段仅供比稿，生成时没有断言先后、修复关系或命题等价。其余五份是 D0064、D0066、D0327、D0547、D1013。前两份的近名后稿 [R1000][R1000] 也没有直接匹配回执。请搜索证明散列和关键假设，尤其注意整合送审稿可能另有标题。

<a id="blueprint"></a>
## 8　原生蓝图的连续编号导航

[蓝图全文][S404] 为作者工作稿。共 504 条 Proposition、8 条 Lemma、4 条 Corollary。数字 1–513 加 [P8a][P8a]、[P8b][P8b]、[P13a][P13a] 共 516 项。下面是按邻接编号整理的检索主题，各行内可能跨多条支线。点首尾编号可找原文，单项标题和起始行以 P 组为准。**P513 之后的研究还要查 R 和 D。**

| 段落 | 适合检索什么 | 首先检查 |
|---|---|---|
| [P1][P1]–[P7][P7] | 有限维匹配、球与共焦比较、全纤维、归一化 | 固定体对和固定数据的区别 |
| [P8][P8]–[P24][P24] | 方向延拓高度、支撑、可见平片、有限设计 | 表观支撑是否实际取到 |
| [P25][P25]–[P38][P38] | 匹配空间、带符号根、缺陷源与下游端 | 源和辐射条件 |
| [P39][P39]–[P53][P53] | 共享材料容量、隐腔接触、相位、复径向与局部变换 | 真实 Cauchy 迹 |
| [P54][P54]–[P70][P70] | 对称微分算子、平移、有限控制、候选与胞腔单射 | 能否由一次实验得到 |
| [P71][P71]–[P81][P81] | 首个包围半径、压力集中、谱阈值、匹配方向计数 | 重数及反向方向 |
| [P82][P82]–[P94][P94] | 复路径所遇的源、角范数、代数压力与正混合 | 一般分布源和正源有别 |
| [P95][P95]–[P106][P106] | 重数二、谱斜率、住房与单侧尺寸唯一性 | 参考体的条件是否足够 |
| [P107][P107]–[P126][P126] | 透射流、埋藏侧、压力、Green 测试 | 法向与通量符号 |
| [P127][P127]–[P141][P141] | 互补相位、端口极限、开口与公共谐因子 | 极限材料和有限阶段 |
| [P142][P142]–[P159][P159] | 角插值、接触喷射、实源空间、时间反演 | 有限阶与整列 |
| [P160][P160]–[P178][P178] | 复水平集、总场和散射场、扭转交圈周期 | 零的是哪一个场 |
| [P179][P179]–[P197][P197] | 互易、积聚核、零室和修正入射的代价 | 修正是否真正消失 |
| [P198][P198]–[P213][P213] | 困陷、阵列与共振窗口、角阶乘估计 | 紧性和频率一致性 |
| [P214][P214]–[P229][P229] | 反射积分、对称、球判据和集中源 | 中心化与临界阶 |
| [P230][P230]–[P238][P238] | 符号域、相位临界、涡旋环 | 一维零集与完整壁 |
| [P239][P239]–[P255][P255] | 平移子空间、卷积、内部解与成对比较 | 检验是否闭合 |
| [P256][P256]–[P269][P269] | 角环带、投影凸包、逃逸与接触测度 | 逼近和真正接触 |
| [P270][P270]–[P285][P285] | 短根、交叉、方向计数、Gevrey 性和通量 | 标记方向与解析性 |
| [P286][P286]–[P297][P297] | 全纯水平集、终端切口、两张零壁 | 切口是否可越过 |
| [P298][P298]–[P313][P313] | 应力尺度、能量变分、谱坐标、Radon 损失 | 可控的入射空间 |
| [P314][P314]–[P330][P330] | 振荡拟合、直线及角窗检验、双模入射出射 | 混合照明与指定平面 |
| [P331][P331]–[P343][P343] | 解析壁、双接触、共同符号与多分支 | 局部到整体的传播 |
| [P344][P344]–[P350][P350] | 有限边界测度、标记图、临界弧 | 投影重数与标记恢复 |
| [P351][P351]–[P363][P363] | 径向损失、Newton 能量、最远壁和旋转端点 | 支撑和实际材料 |
| [P364][P364]–[P378][P378] | 流矩阵、压力、单标量消失、非零留数 | 有限标量能否推出向量恒等式 |
| [P379][P379]–[P385][P385] | 原子方程、谱转移与实现 | 抽象实现和物理实现 |
| [P386][P386]–[P398][P398] | 零直纹、全纯迹、光滑面与分支 | 解析延拓区域 |
| [P399][P399]–[P409][P409] | 相位能量、线场、临界压力、负指标 | 相位奇点与函数空间 |
| [P410][P410]–[P427][P427] | 轴向变换、传输延迟、退化核与滤波导数 | 端点和漏掉的区域 |
| [P428][P428]–[P439][P439] | 加权面积、平衡通量、复零乘子与极点 | 代价与完整性 |
| [P440][P440]–[P451][P451] | 平移二次曲面、角孔径、平方根值域与插值 | 是否需要额外数据 |
| [P452][P452]–[P460][P460] | 无界区域横向导数、稀疏双壁、薄部件和下游极限 | 能量逃逸 |
| [P461][P461]–[P470][P470] | 实解外积、压力面、三阶导数、Green 测试 | 所需正系数是否已知 |
| [P471][P471]–[P490][P490] | 乘积 Green 恒等式、遗漏区域、刚体通量、傅里叶平面 | 正负部分与看不见的迹 |
| [P491][P491]–[P502][P502] | 正环流、水平集能量、移动极点、暴露面积测度 | 数据是否可由单列确定 |
| [P503][P503]–[P508][P508] | 共形核、受困直线、普通返回、可去性和通向无穷远 | 普通返回前提是否满足 |
| [P509][P509]–[P513][P513] | Airy 势、模能量、倾斜与隐藏腔模 | 有界能量下的极限差异 |

<a id="extra"></a>
## 9　仅按原生 R 编号会漏掉的完整送审文本

将本轮文稿与原生资料按完整文件 SHA-256 作差，下列 **16 份** correct 文稿在 R 组中没有相同字节的副本。它们可能包含已在其他地方拆开讨论的结论或附录。此表补足检索，不重复计作新定理。

| 文稿 | 送审标题 | 裁决 |
|---|---|---|
| [D0020][D0020] | The physical field has no finite regular orthogonal Helmholtz expansion | [correct][VD20] |
| [D0057][D0057] | A finite-rank exterior defect for unordered limits of hard resonators | [correct][VD57] |
| [D0079][D0079] | Uniform detuning law and recovery of a shrinking aperture from one physical column | [correct][VD79] |
| [D0266][D0266] | Bounded-power limits on arbitrary nested walls and a two-family test for a pure incident plane | [correct][VD266] |
| [D0481][D0481] | Simultaneous closure of a physical quadrature and its complete far field at finite power | [correct][VD481] |
| [D0524][D0524] | Prescribing the entire wall measure of a single ground-state resonator | [correct][VD524] |
| [D0800][D0800] | An exact orthogonal decomposition for independent phase tests on arbitrary CB walls | [correct][VD800] |
| [D0824][D0824] | A fixed-plane volume exclusion test and the sharp failure of a universal trapped-volume argument | [correct][VD824] |
| [D0872][D0872] | Splitting every comparison resonance on a prescribed band by one outward deformation | [correct][VD872] |
| [D0897][D0897] | Local density of one true quadrature and arbitrarily many exact enclosing nodal walls | [correct][VD897] |
| [D1018][D1018] | Radiation cost of two nearly concentric zeros of one physical quadrature | [correct][VD1018] |
| [D1028][D1028] | Three periodic phase-current regions for a simply connected sound-soft obstacle with one incident plane | [correct][VD1028] |
| [D1031][D1031] | Local access to a physical sound-soft wall from one anchored energy estimate | [correct][VD1031] |
| [D1041][D1041] | The complementary trace on each nearly spherical real nodal wall | [correct][VD1041] |
| [D1099][D1099] | Three separate resonant rooms and the closure of genuine one-plane far fields | [correct][VD1099] |
| [D1120][D1120] | The transverse outline of a polynomially bounded collision sequence and the finite exceptional incidence set for analytic limiting walls | [correct][VD1120] |

<a id="search"></a>
## 10　给 AI 的精确检索方法

### 10.1　统计单位与时间

[文件清单][S477] 给出归档文件的路径和对象。[资料目录][S478] 中 R0–R2334 有 2,333 个包内文件，R12 和 R22 在 [外部来源页][S479] 给出出处与提取件散列。R 可指一篇证明、一次 dispatch、一个 binding、一个返回、历史副本或比较说明。编号相邻不保证属于同一审核。

本轮 1,202 份顶层文稿中，742 份不同证明文本有终局回执，[634 份 correct][S480]，[108 份 wrong][S481]。其余 460 份为 NO_DIRECT_MATCH，包含笔记、方案、比较、拆分稿和没有直接回执的证明。762 次请求中另有 [20 次未取得本次终局回执][S482]，11 次只到暂停凭据，9 次只到派发。另一次相同陈述和证明的送审已有结果，[逐一对应][S483]。从这些数无法推算出数学定理条数。

下表按审核表 `utc` 转为香港日期，再按各次请求最终记录分组。它用于定位批次，不表示定理完成时间，也未将历史回执累加。

| 香港日期 | correct | wrong | 本次无终局回执 | 共计 |
|---|---:|---:|---:|---:|
| 11-29 | 157 | 15 | 7 | 179 |
| 11-30 | 50 | 8 | 1 | 59 |
| 12-02 | 78 | 19 | 2 | 99 |
| 12-03 | 66 | 30 | 7 | 103 |
| 12-04 | 91 | 12 | 1 | 104 |
| 12-10 | 17 | 3 | 0 | 20 |
| 12-11 | 44 | 7 | 2 | 53 |
| 12-12 | 46 | 3 | 0 | 49 |
| 12-13 | 85 | 11 | 0 | 96 |
| 总计 | 634 | 108 | 20 | 762 |

**跨日阅读捷径**　先查 [分轮工作记录][S484] 和 12 月 4 日回顾，再查 [R1481][R1481] 的外部量词核对。12 月 12–13 日可按 [R1760][R1760] → [R1829][R1829] → [R1863][R1863] → [R1891][R1891] → [R1921][R1921] → [R1950][R1950] → [R1982][R1982] → [R1997][R1997] → [R2032][R2032] → [R2074][R2074] → [R2124][R2124] → [R2160][R2160] → [R2204][R2204] → [R2229][R2229] → [R2248][R2248] → [R2288][R2288] → [R2329][R2329] → [R2334][R2334] 阅读比较与暂停记录。核对每条主张时仍回到原稿。

### 10.2　索引的行和列

[map-index.tsv](https://github.com/ddd99-debug/single-far-field-root/blob/47c37915b946b0c0c6643b77aefab4506d40908d/map-index.tsv) 使用 UTF-8、制表符分隔、无 CSV 引号转义。每个条目一行。长标题或记忆摘录会截短，数学原文以 `commit`、`path`、`line` 所指内容为准。全部 10 列如下。

- `group` 是来源组，`key` 是检索键。多重记录可共用键，例如 C142 的两个分支，故筛选时保留全部命中。D 号只对这份快照有效。
- `status` 按来源填入标签。blueprint、reference、historical-source、record 仅说明文档身份。旧目录中的自评和本轮原生审核属于不同来源。
- `path` 是相对仓库根的路径，HEAD 组为 `.`。`line` 从 1 起计，空白表示读文件或目录。`title` 为原题、短摘录或路径提示，`related` 提供关联键、范围、前驱、运行号、散列或同题候选，视组而定。
- `digest` 在 D、R、PH、PH-run 中为对应文件的 SHA-256，在 V 中为送审证明的 SHA-256，**不等于回执文件的散列**。历史 Git 对象用 40 位对象号。`commit` 是取件提交，`utc` 仅在有对应记录时填入。

| 组 | 条数 | 用法 |
|---|---:|---|
| HEAD | 193 | 枚举冻结分支名、当时的提交与摘要，包括历史控制、二维分支和作者归档 |
| C、C-src、A01、C-late | 121、185、79、32 | 从早期阶段表到证据路径、C122–133 及交接、C134–158 与 W 目录 |
| RH-in、RH-out、RH-bound | 415、383、104 | 历史请求、返回和严格绑定。前两组定位一个实际载体，完整别名查历史 JSON。不要只按同目录自动配对 |
| PH、PH-run、PH-W4 | 78、87、3 | 事实、原生裁决、后续 W4 绑定 |
| P | 516 | 蓝图题号、行号和类型 |
| R、EXT | 2,333、2 | 原生资料与两篇外部来源 |
| D | 1,202 | 顶层文稿与精确匹配的 V 键 |
| V | 762 | 请求目录、送审证明散列、回执类型和同题查找指针。无终局回执时路径指派发等记录 |
| M | 5,706 | 9 类数学记忆的行号、短摘录和原始分支或计划号。事件流另存，不再重复展开 |

**M 组**　证明步骤 2,991、失败路径 753、模型反例 411、分支状态 975、子目标 399、重大决策 23、即时结论 132、玩具例 20、验证摘要 2。模型反例针对记录中的 target_claim，绝非 411 对 CB 反例。两条验证摘要也不代表原生审核总数。

批量解析优先读 [恢复后的证明步骤][S494] 和 [6,390 条事件][S495]。[恢复说明][S496] 记录证明步骤原第 2268 行的 71-REB2 如何由提交恢复且与末尾 1,743 字节吻合，原写入时间未知。事件原第 2103 行只有损坏的两个字节，恢复副本略过它。其他记忆读 [原始目录][S497]。引用事件时标明是原行号还是恢复副本行号。

### 10.3　不用切换已有工作目录也能读历史

如果本地尚未取库，在新短路径执行下面的 Git 命令。保留所有远端分支，避免只取 main 或浅克隆。已有完整克隆可略过这一步。为保留冻结散列，在检出前关闭本次克隆的自动换行转换。

```sh
git clone --no-single-branch --no-checkout https://github.com/ddd99-debug/single-far-field-root.git single-ff
cd single-ff
git -c core.autocrlf=false switch --detach origin/author/cb3d-rethlas-20261213
git show c178985242cc781e5b72cb79bdd325b642d9e696:research/cb3d-20261213/native/original.md
git show cb3d24a12ba770941f11dcb6dbf1c13a84d0815f:prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C065_C121.json
```

同一工作目录内检索可用下列命令。没有 ripgrep 时用下一段 Python。

```sh
rg -i 'conormal|annihilator|hidden chamber|trace range' map-index.tsv
rg -i 'puiseux|laguerre|sublinear axial|finite projected' map-index.tsv
rg 'NO_FINAL_RECEIPT|same-title=|71-REB2' map-index.tsv
```

下面的 Python 3 示例在含有本文和索引的目录运行。它按 P 的边界取整段，按 R 的散列反查对应文稿、陈述、回执和失败报告的位置。读取 V 的 `related` 时留意重试或同题提示。

```python
from pathlib import Path
import csv, hashlib, json
with open("map-index.tsv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))

def lookup(group, key):
    return [r for r in rows if r["group"] == group and r["key"] == key]

def section(key):
    pp = [r for r in rows if r["group"] == "P"]
    j = next(i for i, r in enumerate(pp) if r["key"] == key)
    body = Path(pp[j]["path"]).read_text(encoding="utf-8-sig").splitlines()
    lo = int(pp[j]["line"]) - 1
    hi = int(pp[j+1]["line"]) - 1 if j+1 < len(pp) else len(body)
    return "\n".join(body[lo:hi])

def evidence(key):
    r, = lookup("R", key)
    assert hashlib.sha256(Path(r["path"]).read_bytes()).hexdigest() == r["digest"]
    print(key, r["path"])
    for a in rows:
        if a["group"] in ("D", "V") and a["digest"] == r["digest"]:
            print(a["group"], a["key"], a["status"], a["path"], a["related"])
            if a["group"] == "V":
                print(Path(a["path"]).with_name("request.json"))

print(section("P6")[:800])
for key in ("R1268", "R1271", "R2324", "R2327"):
    evidence(key)
for r in lookup("M", "proof_steps#2268"):
    line = Path(r["path"]).read_text(encoding="utf-8-sig").splitlines()[int(r["line"])-1]
    record = json.loads(line)["record"]
    print(record.get("id") or record.get("plan_id"), record.get("branch_id"))
```

历史行按 `commit:path` 获取。例如接着执行下面的代码，在有完整 Git 对象的克隆中取出 C088 的历史原件和 Pharos 前驱。直接读取 Git 字节可避开检出换行差异。

```python
import subprocess
def frozen(row):
    spec = row["commit"] + ":" + row["path"]
    return subprocess.check_output(["git", "show", spec])

for row in lookup("C", "C088") + lookup("PH", "e069ec44db95bf21"):
    data = frozen(row)
    print(row["key"], row["related"], data.decode("utf-8-sig")[:400])
```

离线完整性检查可在 `research/cb3d-20261213` 内运行 `python verify_archive.py`。它核对归档散列、审核绑定、重试和恢复副本。它不验证数学推理，也不把导读和外层索引纳入原冻结清单。

<a id="resume"></a>
## 11　后续 AI 的接续清单

**状态入口**　[恢复状态][S498]、[暂停记录][S499]、[最后一轮清单][S500]。本页是研究资料，不能据此自动启动新运行、恢复目标或改动历史裁决。

若操作者日后明确恢复，可先用以下顺序查重。它不限定证明或反例路线。

1. 写出要解决的一个精确推论。哪些量固定，哪些可变，参考体和竞争者分别有什么限制。指出若该推论成立，如何回到第 4 节的 N、X 或另一条覆盖所有情形的论证。
2. 用中英文同义词检索 P、R、D、历史 C 与 PH，再查 M 的失败记录。以最强相同量词的结果为起点，区分已经有的方向、逆命题、端点、真实物理版和模型版。
3. 为每个关键依赖记录原文路径、提交、陈述和证明散列、调用段落、回执、尚未证明的假设。沿附录和前驱追到底。若使用错误稿中的局部引理，独立证明所需部分。
4. 对候选证明尝试在分离材料、两个真实相位、可变入射、孤立复零、隐藏共同流体、无统一紧性的序列上反检验。对候选反例按第 5.5 节逐项回代。凡反检验改变了题设，明确它只能推翻哪一步。
5. 只有完整解决原问题并经独立全链核验才能更新数学终局。保存原文、反检验、失败原因与剩余缺口，保留旧版本和旧回执。任何局部突破都按真实范围引用。

**最短交接语**　目前知道给定列的实现有限，有很强的几何、泛型、谱和参数限制。一般情形仍须解释指定行波的完整物理边界迹如何排除或实现第二张合法壁，并覆盖暴露交叉与隐藏流体。末批轴向结果提供条件性约束，尚未建立一般竞争对到那些复图的必经推论。

<!-- 本页的版本、原稿、回执及历史路径 -->

[D0020]: research/cb3d-20261213/workspace/2026-12-02-no-finite-regular-orthogonal-mode-expansion-in-three-dimensions.md
[VD20]: research/cb3d-20261213/workspace/three-dimensional-regular-separation-full-physical-modes-review-01/verification.json
[D0057]: research/cb3d-20261213/workspace/2026-12-03-finite-rank-exterior-defect-for-unordered-multicavity-limits-review-packet-v2.md
[VD57]: research/cb3d-20261213/workspace/finite-rank-unordered-real-resonant-room-exterior-limit-review-03/verification.json
[D0079]: research/cb3d-20261213/workspace/2026-12-03-uniform-single-port-detuning-law-and-recovery-from-one-physical-column-review-packet-v2.md
[VD79]: research/cb3d-20261213/workspace/single-port-detuning-full-phase-classification-fixed-true-plane-review-03/verification.json
[D0266]: research/cb3d-20261213/workspace/bounded-power-limits-of-two-enclosing-phase-walls-and-exact-test-for-two-independent-families-review-packet.md
[VD266]: research/cb3d-20261213/workspace/bounded-power-nested-phase-walls-and-independent-pair-test-review-01/verification.json
[D0481]: research/cb3d-20261213/workspace/finite-power-closure-of-one-true-quadrature-and-its-complete-column-review-packet.md
[VD481]: research/cb3d-20261213/workspace/finite-power-closure-of-one-true-quadrature-and-complete-column-review-01/verification.json
[D0524]: research/cb3d-20261213/workspace/ground-resonators-with-prescribed-wall-measure-at-one-fixed-wavenumber-review-packet.md
[VD524]: research/cb3d-20261213/workspace/prescribed-wall-probability-hard-room-physical-plane-realizability-review-01/verification.json
[D0800]: research/cb3d-20261213/workspace/orthogonal-far-field-identity-for-independent-quadrature-tests-on-arbitrary-cb-walls-review-packet.md
[VD800]: research/cb3d-20261213/workspace/orthogonal-two-phase-real-wall-tests-and-unrestricted-geometry-review-01/verification.json
[D0824]: research/cb3d-20261213/workspace/physical-phase-current-volume-test-and-countercheck-full-chain.md
[VD824]: research/cb3d-20261213/workspace/phase-current-volume-test-and-identifiable-high-volume-reference-review-01/verification.json
[D0872]: research/cb3d-20261213/workspace/positive-outer-perturbations-full-band-shell-splitting-packet.md
[VD872]: research/cb3d-20261213/workspace/positive-outer-wall-perturbation-splits-shell-entire-band-review-01/verification.json
[D0897]: research/cb3d-20261213/workspace/real-quadrature-density-and-arbitrarily-many-actual-enclosing-nodal-walls-review-packet-v2.md
[VD897]: research/cb3d-20261213/workspace/many-exact-nested-one-phase-physical-nodal-spheres-and-density-review-02/verification.json
[D1018]: research/cb3d-20261213/workspace/sharp-radiation-cost-of-two-nearly-concentric-physical-phase-walls-review-packet.md
[VD1018]: research/cb3d-20261213/workspace/sharp-cost-two-nearly-concentric-true-phase-walls-review-01/verification.json
[D1028]: research/cb3d-20261213/workspace/single-aperture-three-vortex-tori-full-native-packet-v2.md
[VD1028]: research/cb3d-20261213/workspace/single-aperture-three-physical-vortices-genus-zero-review-02/verification.json
[D1031]: research/cb3d-20261213/workspace/single-obstacle-anchored-wall-access-full-review-packet.md
[VD1031]: research/cb3d-20261213/workspace/anchored-energy-visibility-and-Mosco-protrusions-review-01/verification.json
[D1041]: research/cb3d-20261213/workspace/size-of-the-complementary-trace-on-each-nearly-spherical-real-wall-review-packet.md
[VD1041]: research/cb3d-20261213/workspace/complementary-trace-near-spherical-true-nodal-walls-review-01/verification.json
[D1099]: research/cb3d-20261213/workspace/three-ground-rooms-and-the-optical-theorem-for-the-closure-of-one-plane-columns-review-packet.md
[VD1099]: research/cb3d-20261213/workspace/three-ground-rooms-all-optically-admissible-true-plane-column-closure-review-01/verification.json
[D1120]: research/cb3d-20261213/workspace/transverse-silhouettes-of-all-smooth-high-frequency-collision-limits-v3.md
[VD1120]: research/cb3d-20261213/workspace/true-transverse-silhouette-circle-finite-analytic-exceptions-review-04/verification.json
[H32]: https://github.com/ddd99-debug/single-far-field-root/tree/dfe8aca4e31a26fcec01e2a7ee17e499f373e384
[S33]: research/cb3d-20261213/native/original.md
[R2334]: research/cb3d-20261213/native/refs/2334_pause_20261213_1415.md
[R4]: research/cb3d-20261213/native/refs/04_trace_annihilator_proof.md
[R17]: research/cb3d-20261213/native/refs/17_C033_exposed_contact_full.md
[R5]: research/cb3d-20261213/native/refs/05_disconnected_construction_full_proof.md
[R6]: research/cb3d-20261213/native/refs/06_disconnected_frozen_review.md
[R13]: research/cb3d-20261213/native/refs/13_C095_J1_erratum.md
[R2329]: research/cb3d-20261213/native/refs/2329_comparison_20261213_axial_transport_finite_centers_and_height_graphs.md
[R2330]: research/cb3d-20261213/native/refs/2330_one_center_measured_azimuthal_minimal_type_from_axial_puiseux_escape_review_01_binding.json
[R2331]: research/cb3d-20261213/native/refs/2331_one_center_measured_azimuthal_minimal_type_from_axial_puiseux_escape_review_01_response_body.json
[R2332]: research/cb3d-20261213/native/refs/2332_sublinear_axial_graph_simple_isolation_by_a_normal_family_at_maximizers_review_01_binding.json
[R2333]: research/cb3d-20261213/native/refs/2333_sublinear_axial_graph_simple_isolation_by_a_normal_family_at_maximizers_review_01_response_body.json
[S45]: research/cb3d-20261213/index/MANUSCRIPTS.csv
[S46]: research/cb3d-20261213/index/PROPOSITIONS.csv
[S47]: research/cb3d-20261213/index/REVIEWS.csv
[S48]: research/cb3d-20261213/index/RETRIES.csv
[S49]: research/cb3d-20261213/workspace/reading-ledger.md
[S50]: research/cb3d-20261213/workspace/original-cb-history-and-proof-status-20261204.md
[S51]: research/cb3d-20261213/native/memory/failed_paths.jsonl
[S52]: research/cb3d-20261213/native/memory/counterexamples.jsonl
[S53]: research/cb3d-20261213/index/wrong.csv
[S54]: research/cb3d-20261213/README.md
[S55]: research/cb3d-20261213/STATE_DELTA.json
[S56]: research/cb3d-20261213/RESULT.md
[P7]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L228
[S58]: research/cb3d-20261213/workspace/source-inventory.json
[S59]: research/cb3d-20261213/workspace/proof-sections-summary.json
[H60]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/EARLY_B01_AUX.json
[H61]: https://github.com/ddd99-debug/single-far-field-root/tree/7a0e1423a4ee468bb715884724e70793f1a06f0c
[H62]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C001_C064_STAGE_MAP.json
[H63]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C001_C064_ALL_NAMED_STATEMENTS.json
[H64]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C001_C064_FULL_PROOF_GROUPS.json
[H65]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C065_C121.json
[H66]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/A01_C122_C133_EVIDENCE.json
[H67]: https://github.com/ddd99-debug/single-far-field-root/tree/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f
[H68]: https://github.com/ddd99-debug/single-far-field-root/tree/3de7b9a1c6c6122a311a12768fd0a25bb47a7029/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135
[H69]: https://github.com/ddd99-debug/single-far-field-root/tree/7cc51ec9ce79bf19e49b0514fa8bfce5756096df/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139
[H70]: https://github.com/ddd99-debug/single-far-field-root/tree/f4788f132341cad3e94de5e98ab789add29b72bb/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142
[H71]: https://github.com/ddd99-debug/single-far-field-root/tree/a1691284a4b4899f28ed8ba9a17641e08512f269/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_158
[H72]: https://github.com/ddd99-debug/single-far-field-root/tree/4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f
[H73]: https://github.com/ddd99-debug/single-far-field-root/tree/c2fb6fdc56f5e53530de8ff9a8502481790ec644
[H74]: https://github.com/ddd99-debug/single-far-field-root/tree/c207ee8e8d811b3f01bd59aea960ed97370ef84d
[H75]: https://github.com/ddd99-debug/single-far-field-root/tree/f0e088fd664918ac11ad03f7df84b9dad96bf3dd/research/RETHLAS_CB_W1_RECOVERY_20261024
[H76]: https://github.com/ddd99-debug/single-far-field-root/tree/6db849de6a0735417abfafca3e16f70d9d44684e/research/RETHLAS_CB_W2_FINITE_REALIZATION_20261024
[H77]: https://github.com/ddd99-debug/single-far-field-root/tree/19224315feb51d6b204955bed550b5f1e1ff8461/research/RETHLAS_CB_W3_ENDPOINT_BLOCKS_20261024
[H78]: https://github.com/ddd99-debug/single-far-field-root/tree/d68d92e7002754e506af4020c375e754e913e7b5
[H79]: https://github.com/ddd99-debug/single-far-field-root/tree/c99ef21fdab230d635b05ddf7fc6e34e00525da5/research/RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026
[H80]: https://github.com/ddd99-debug/single-far-field-root/tree/bf62350cab488d2e43c6fdc51e2435e742d62580/research/RETHLAS_CB_W8_ACTUAL_FORCED_COLLAR_001_20261027
[H81]: https://github.com/ddd99-debug/single-far-field-root/tree/f5063703da6ab276a668a916aed5bd438b1b30ef/research/RETHLAS_CB_W9_REAL_COMPENSATION_001_20261028
[H82]: https://github.com/ddd99-debug/single-far-field-root/tree/bf4f0dc6f72cca13c8e7d8487d547fe8209ef2da
[R1]: research/cb3d-20261213/native/refs/01_CB_expert_mathematical_brief.md
[R11]: research/cb3d-20261213/native/refs/11_six_control_actual_failure.md
[R25]: research/cb3d-20261213/native/refs/25_C023_complete_finitedata_theorem.md
[R26]: research/cb3d-20261213/native/refs/26_C023_full_bound_proof.md
[R18]: research/cb3d-20261213/native/refs/18_C044_exposed_components_topology.md
[R19]: research/cb3d-20261213/native/refs/19_C044_bound_statement.md
[PHe069ec44db95bf21]: research/cb3d-20261213/workspace/pharos/facts/e069ec44db95bf21.md
[PH788781237016f43a]: research/cb3d-20261213/workspace/pharos/facts/788781237016f43a.md
[PHccec61f8b1a236b2]: research/cb3d-20261213/workspace/pharos/facts/ccec61f8b1a236b2.md
[PH9c6765dbbdd8695f]: research/cb3d-20261213/workspace/pharos/facts/9c6765dbbdd8695f.md
[R2]: research/cb3d-20261213/native/refs/02_actual_bounded_component_proof.md
[R3]: research/cb3d-20261213/native/refs/03_filled_component_proof.md
[R7]: research/cb3d-20261213/native/refs/07_shared_wall_proof.md
[R8]: research/cb3d-20261213/native/refs/08_contact_report.md
[R14]: research/cb3d-20261213/native/refs/14_C135_exact_source_proof.md
[R16]: research/cb3d-20261213/native/refs/16_C017_time_reversal.md
[PH2abf707933a28273]: research/cb3d-20261213/workspace/pharos/facts/2abf707933a28273.md
[PHbac853bef83a2581]: research/cb3d-20261213/workspace/pharos/facts/bac853bef83a2581.md
[R15]: research/cb3d-20261213/native/refs/15_rank_transfer_for_review.md
[V15]: research/cb3d-20261213/workspace/rank-review-01/verification.json
[PHb94bf5a4f5a56f58]: research/cb3d-20261213/workspace/pharos/facts/b94bf5a4f5a56f58.md
[PHbe009316fe50f7a8]: research/cb3d-20261213/workspace/pharos/facts/be009316fe50f7a8.md
[R30]: research/cb3d-20261213/native/refs/30_Pharos_approx_toroidal_exact_source.md
[R9]: research/cb3d-20261213/native/refs/09_fixed_frequency_derivative_scope.md
[R10]: research/cb3d-20261213/native/refs/10_pharos_actual_return_scope.md
[R23]: research/cb3d-20261213/native/refs/23_actual_Ramm_checks.md
[S109]: research/cb3d-20261213/index/EXTERNAL.md
[S110]: research/cb3d-20261213/workspace/rethlas-history.json
[S111]: research/cb3d-20261213/workspace/rethlas-receipt-bindings.json
[S112]: research/cb3d-20261213/workspace/pharos-history.json
[S113]: research/cb3d-20261213/workspace/pharos-prompt-bindings.json
[S114]: research/cb3d-20261213/workspace/pharos-later-bindings.json
[S115]: research/cb3d-20261213/workspace/pharos/returns
[S116]: research/cb3d-20261213/workspace/pharos/facts
[H117]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/RHKernel.lean
[H118]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/KernelAxioms.lean
[H119]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/horizon/artifacts/lean/RHNative/N18FlatGap.lean
[H120]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/horizon/artifacts/lean/N18FlatGapAxioms.lean
[H121]: https://github.com/ddd99-debug/single-far-field-root/tree/ebf317c6667f8d7ad8734cb84f494166ac73d3d2
[H122]: https://github.com/ddd99-debug/single-far-field-root/tree/d7285ce64ef61af8b7ffc36bb63c2d76207f6d66
[H123]: https://github.com/ddd99-debug/single-far-field-root/tree/951a1ddf61c636f3f07cbeea3ba279670844c6c9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_134
[H124]: https://github.com/ddd99-debug/single-far-field-root/tree/71332d4de0cf795ea4210d7dec5f30dcf706d214
[H125]: https://github.com/ddd99-debug/single-far-field-root/tree/06caa072f7ed6a2c5a828a9cdad46cdcb859321a
[H126]: https://github.com/ddd99-debug/single-far-field-root/tree/952758cae5bc190436b03c6e1e082c9771cffc3b
[R27]: research/cb3d-20261213/native/refs/27_Pharos_original_NX_full.md
[R180]: research/cb3d-20261213/native/refs/180_compatible_fiber_common_material_author.md
[V180]: research/cb3d-20261213/workspace/compatible-common-interior-review-01/verification.json
[R252]: research/cb3d-20261213/native/refs/252_crossed_wall_pencil_author.md
[V252]: research/cb3d-20261213/workspace/crossing-wall-plane-matrices-review-01/verification.json
[R151]: research/cb3d-20261213/native/refs/151_orthogonal_edge_helicoid_corrected_author.md
[V151]: research/cb3d-20261213/workspace/twisted-orthogonal-edge-review-02/verification.json
[R621]: research/cb3d-20261213/native/refs/621_closed_nonremovable_seam_local_draft.md
[V621]: research/cb3d-20261213/workspace/closed-seam-flat-local-countertest-review-01/verification.json
[P1]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9
[P81]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2530
[P6]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L179
[P67]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2141
[R120]: research/cb3d-20261213/native/refs/120_convex_hull_deficit_volume_gap_author.md
[V120]: research/cb3d-20261213/workspace/convex-hull-deficit-review-01/verification.json
[R1306]: research/cb3d-20261213/native/refs/1306_complete_all_frequency_housing_and_filled_transverse_projection_review_packet.md
[V1306]: research/cb3d-20261213/workspace/all-frequencies-one-fixed-ball-and-filled-planar-projections-for-unrestricted-rivals-review-01/verification.json
[R206]: research/cb3d-20261213/native/refs/206_stable_connected_nonzero_sets_author.md
[V206]: research/cb3d-20261213/workspace/stable-connected-nonzero-review-01/verification.json
[R31]: research/cb3d-20261213/native/refs/31_smooth_generic_singletons.md
[V31]: research/cb3d-20261213/workspace/generic-review-01/verification.json
[R33]: research/cb3d-20261213/native/refs/33_local_singleton_density.md
[V33]: research/cb3d-20261213/workspace/density-review-01/verification.json
[R95]: research/cb3d-20261213/native/refs/95_every_plane_generic_author.md
[V95]: research/cb3d-20261213/workspace/all-planes-generic-review-01/verification.json
[R224]: research/cb3d-20261213/native/refs/224_punctured_affine_families_author.md
[V224]: research/cb3d-20261213/workspace/punctured-affine-planes-review-01/verification.json
[R804]: research/cb3d-20261213/native/refs/804_axis_touching_precise_two_target_correction.md
[V804]: research/cb3d-20261213/workspace/axis-touching-analytic-profiles-all-single-planes-review-02/verification.json
[R845]: research/cb3d-20261213/native/refs/845_all_topologies_analytic_singletons_on_a_band.md
[V845]: research/cb3d-20261213/workspace/all-topologies-analytic-all-experiments-on-band-full-chain-review-01/verification.json
[P106]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3194
[R57]: research/cb3d-20261213/native/refs/57_distributed_capacity_singleton.md
[V57]: research/cb3d-20261213/workspace/distributed-capacity-review-01/verification.json
[R445]: research/cb3d-20261213/native/refs/445_uniform_interior_full_band_clearance.md
[V445]: research/cb3d-20261213/workspace/uniform-complete-inner-clearance-review-01/verification.json
[R820]: research/cb3d-20261213/native/refs/820_mandatory_thickness_for_any_protruding_match.md
[V820]: research/cb3d-20261213/workspace/filled-private-chambers-sharp-outward-overshoot-review-01/verification.json
[R191]: research/cb3d-20261213/native/refs/191_nonaxial_arbitrary_revolution_singleton_author.md
[V191]: research/cb3d-20261213/workspace/nonaxial-revolution-singleton-review-01/verification.json
[R193]: research/cb3d-20261213/native/refs/193_measured_rotational_factorial_criterion_author.md
[V193]: research/cb3d-20261213/workspace/measured-factorial-symmetry-review-01/verification.json
[R81]: research/cb3d-20261213/native/refs/81_round_torus_all_incidences_author.md
[V81]: research/cb3d-20261213/workspace/full-round-torus-review-01/verification.json
[R218]: research/cb3d-20261213/native/refs/218_horizontally_elliptic_ring_tori_all_incidences_author.md
[V218]: research/cb3d-20261213/workspace/elliptic-ring-tori-axial-review-01/verification.json
[R220]: research/cb3d-20261213/native/refs/220_tilted_meridian_foci_vertical_comparison_author.md
[V220]: research/cb3d-20261213/workspace/tilted-foci-vertical-review-01/verification.json
[R602]: research/cb3d-20261213/native/refs/602_elliptic_family_combined_full.md
[V602]: research/cb3d-20261213/workspace/elliptic-meridian-ring-family-combined-chain-review-01/verification.json
[R336]: research/cb3d-20261213/native/refs/336_fixed_band_capacity.md
[V336]: research/cb3d-20261213/workspace/fixed-analytic-band-capacity-review-01/verification.json
[P224]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6027
[P225]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6088
[R1627]: research/cb3d-20261213/native/refs/1627_the_minimal_complex_growth_of_one_physical_intensity_characterizes_balls_v2.md
[V1627]: research/cb3d-20261213/workspace/minimum-complex-angular-order-of-a-single-intensity-and-polynomial-wall-degree-review-02/verification.json
[R2076]: research/cb3d-20261213/native/refs/2076_the_angular_order_gap_for_any_one_measured_direction_and_frequency_entire_chain.md
[V2076]: research/cb3d-20261213/workspace/complex-angular-order-gap-synthesis-of-centering-puncture-and-real-wall-results-review-01/verification.json
[R137]: research/cb3d-20261213/native/refs/137_atomic_orbits_physical_count_author.md
[V137]: research/cb3d-20261213/workspace/atomic-orbits-comparison-count-review-01/verification.json
[R1532]: research/cb3d-20261213/native/refs/1532_complete_local_differential_orbits_and_specular_tests_for_hidden_and_cornered_rooms.md
[V1532]: research/cb3d-20261213/workspace/local-differential-orbits-and-internal-specular-rooms-for-a-single-plane-review-01/verification.json
[R1548]: research/cb3d-20261213/native/refs/1548_complete_affine_group_orbits_of_a_single_outgoing_hard_field_v2.md
[V1548]: research/cb3d-20261213/workspace/all-affine-groups-with-finite-orbit-span-of-one-original-field-review-02/verification.json
[R2058]: research/cb3d-20261213/native/refs/2058_all_degrees_geometry_uniform_point_source_exclusion_by_one_algebraic_wall_patch.md
[V2058]: research/cb3d-20261213/workspace/all-degrees-point-support-uniform-forbidden-balls-adversarial-chain-review-01/verification.json
[R2092]: research/cb3d-20261213/native/refs/2092_one_prescribed_plane_separates_hyperbolic_algebraic_solids_by_recovering_an_isotropic_tangent_curve.md
[V2092]: research/cb3d-20261213/workspace/all-degrees-real-zero-solids-via-radial-continuation-and-derivative-orders-review-01/verification.json
[R2232]: research/cb3d-20261213/native/refs/2232_at_most_one_nodal_projective_rival_by_parity_on_the_characteristic_cover.md
[V2232]: research/cb3d-20261213/workspace/at-most-one-ordinary-node-rival-via-reality-parity-and-the-first-unmatched-coefficient-review-01/verification.json
[R69]: research/cb3d-20261213/native/refs/69_finite_rotation_hidden_rings_author.md
[V69]: research/cb3d-20261213/workspace/discrete-symmetry-review-01/verification.json
[R2199]: research/cb3d-20261213/native/refs/2199_arbitrarily_small_nonzero_tilts_one_cyclic_wall_and_one_regular_polynomial_wall.md
[V2199]: research/cb3d-20261213/workspace/nonaxial-uniform-one-cyclic-other-polynomial-and-complexified-tilt-review-01/verification.json
[R2201]: research/cb3d-20261213/native/refs/2201_one_arbitrarily_rough_high_cyclic_rival_against_every_compact_analytic_family.md
[V2201]: research/cb3d-20261213/workspace/high-cyclic-rival-general-analytic-family-nodal-passages-and-tilt-interpolation-review-01/verification.json
[R2111]: research/cb3d-20261213/native/refs/2111_one_plane_uniqueness_for_every_fixed_smooth_solid_and_frequency_outside_a_pluripolar_direction_set.md
[V2111]: research/cb3d-20261213/workspace/any-smooth-reference-any-fixed-frequency-generic-one-plane-uniqueness-all-competitors-review-01/verification.json
[R2114]: research/cb3d-20261213/native/refs/2114_generic_frequency_one_plane_identification_of_any_smooth_solid_at_each_fixed_incident_direction.md
[V2114]: research/cb3d-20261213/workspace/fixed-direction-polar-frequency-exclusion-any-solid-log-strip-and-resolvent-review-01/verification.json
[R2149]: research/cb3d-20261213/native/refs/2149_polar_exception_set_on_every_algebraic_curve_of_physical_wavevectors.md
[V2149]: research/cb3d-20261213/workspace/joint-frequency-direction-pole-orders-and-slit-traces-for-every-algebraic-curve-of-illumination-review-01/verification.json
[R2239]: research/cb3d-20261213/native/refs/2239_one_plane_identification_on_transcendental_rotational_arcs_by_a_strip_barrier.md
[V2239]: research/cb3d-20261213/workspace/arbitrary-smooth-rivals-on-transcendental-rotational-arcs-by-a-strip-barrier-review-01/verification.json
[R2265]: research/cb3d-20261213/native/refs/2265_one_plane_identification_on_arbitrary_algebraic_azimuths_and_trigonometric_curves_by_translating_the_logarithm.md
[V2265]: research/cb3d-20261213/workspace/translated-logarithm-at-every-finite-strip-exponent-and-trigonometric-directions-review-01/verification.json
[R2153]: research/cb3d-20261213/native/refs/2153_a_compact_subanalytic_exception_set_with_no_algebraic_arc_for_all_protruding_rivals.md
[V2153]: research/cb3d-20261213/workspace/finite-exception-counts-for-physical-rooms-on-every-polynomial-curve-no-bounded-degree-in-common-core-review-01/verification.json
[R529]: research/cb3d-20261213/native/refs/529_four_fixed_receivers_v2.md
[V529]: research/cb3d-20261213/workspace/four-fixed-receivers-full-and-near-field-review-02/verification.json
[R1574]: research/cb3d-20261213/native/refs/1574_complete_variable_frequency_direction_and_moving_translation_with_uniform_separation_v3.md
[V1574]: research/cb3d-20261213/workspace/meromorphic-experiment-curves-and-uniform-frequency-windows-under-changing-translations-review-03/verification.json
[R1587]: research/cb3d-20261213/native/refs/1587_complete_physical_affine_orbits_including_all_singular_placements_and_high_frequency_v2.md
[V1587]: research/cb3d-20261213/workspace/all-affine-copies-of-a-physical-template-and-recovery-of-singular-planar-limits-review-02/verification.json
[R107]: research/cb3d-20261213/native/refs/107_nested_relative_phase_turn_author.md
[V107]: research/cb3d-20261213/workspace/nested-phase-turn-review-01/verification.json
[R109]: research/cb3d-20261213/native/refs/109_all_chambers_relative_phase_multiplicity_author.md
[V109]: research/cb3d-20261213/workspace/chamber-phase-multiplicity-review-01/verification.json
[R1263]: research/cb3d-20261213/native/refs/1263_complete_nested_volume_filling_phase_and_single_column_area_review_packet.md
[V1263]: research/cb3d-20261213/workspace/full-nested-filling-signed-column-area-and-strict-phase-turn-review-01/verification.json
[R1267]: research/cb3d-20261213/native/refs/1267_what_the_fixed_frequency_archive_already_proves_and_why_to_leave_the_phase_count_route.md
[R1271]: research/cb3d-20261213/native/refs/1271_the_exact_filling_phase_count_is_automatic_from_the_shell_spectrum_at_fixed_frequency_v2.md
[V1271]: research/cb3d-20261213/workspace/fixed-k-exact-all-positive-profile-passage-count-from-the-shell-spectrum-review-02/verification.json
[R1240]: research/cb3d-20261213/native/refs/1240_complete_bounded_data_angular_pencil_review_packet.md
[V1240]: research/cb3d-20261213/workspace/bounded-data-complete-angular-collision-pencil-review-01/verification.json
[R35]: research/cb3d-20261213/native/refs/35_true_toroidal_sector_energy.md
[V35]: research/cb3d-20261213/workspace/energy-review-01/verification.json
[R348]: research/cb3d-20261213/native/refs/348_finite_strict_nesting_v2.md
[V348]: research/cb3d-20261213/workspace/strict-nested-finite-observations-review-01/verification.json
[R519]: research/cb3d-20261213/native/refs/519_fixed_sphere_resonant_asymmetric_inner_balls.md
[V519]: research/cb3d-20261213/workspace/fixed-sphere-resonant-asymmetric-inner-balls-review-01/verification.json
[R1211]: research/cb3d-20261213/native/refs/1211_physical_doublet_and_finite_exact_samples_complete_review_packet_v2.md
[V1211]: research/cb3d-20261213/workspace/exact-finite-original-data-with-an-independently-driven-double-shell-mode-review-02/verification.json
[R1213]: research/cb3d-20261213/native/refs/1213_fixed_ball_uniformly_driven_doublet_complete_review_packet.md
[V1213]: research/cb3d-20261213/workspace/complete-fixed-sphere-column-and-uniformly-driven-exact-doublet-review-01/verification.json
[R926]: research/cb3d-20261213/native/refs/926_closed_walls_near_a_fixed_width_plane_reflection.md
[V926]: research/cb3d-20261213/workspace/exact-dipole-two-walls-fixed-plane-reflection-limit-review-01/verification.json
[R1063]: research/cb3d-20261213/native/refs/1063_two_relative_scattering_channels_forbid_complementary_phase_walls_at_macroscopic_separation.md
[V1063]: research/cb3d-20261213/workspace/two-resonant-angular-tests-macroscopic-nested-walls-review-01/verification.json
[R1081]: research/cb3d-20261213/native/refs/1081_one_prescribed_plane_admits_at_most_one_complete_spherical_real_phase_wall_v2.md
[V1081]: research/cb3d-20261213/workspace/at-most-one-spherical-real-phase-wall-for-any-true-source-review-02/verification.json
[R269]: research/cb3d-20261213/native/refs/269_hard_satellite_author.md
[V269]: research/cb3d-20261213/workspace/hard-satellite-removal-review-01/verification.json
[R300]: research/cb3d-20261213/native/refs/300_isolated_module_resonances_author.md
[V300]: research/cb3d-20261213/workspace/isolated-module-resonances-review-01/verification.json
[R410]: research/cb3d-20261213/native/refs/410_two_trapped_states_for_nonanalytic_wall_imitation.md
[V410]: research/cb3d-20261213/workspace/two-traps-nonanalytic-wall-review-01-resumed07/verification.json
[R989]: research/cb3d-20261213/native/refs/989_one_sided_room_opening_at_exact_multi_resonance.md
[V989]: research/cb3d-20261213/workspace/one-sided-room-cluster-physical-real-resolvent-and-match-exclusion-review-01/verification.json
[R1164]: research/cb3d-20261213/native/refs/1164_frequency_splitting_and_unavoidable_radiation_of_an_exact_pure_plane_shell.md
[V1164]: research/cb3d-20261213/workspace/spectral-poles-linewidth-and-prescribed-plane-matched-shell-review-01/verification.json
[R1178]: research/cb3d-20261213/native/refs/1178_one_aperture_array_for_all_selected_spherical_dirichlet_levels_and_every_plane.md
[V1178]: research/cb3d-20261213/workspace/all-spherical-dirichlet-levels-uniform-one-plane-original-shells-review-01/verification.json
[R1025]: research/cb3d-20261213/native/refs/1025_2026_12_03_a_single_shrinking_hard_port_realizes_every_rank_one_phase_at_the_prescribed_plane_review_packet_v2.md
[V1025]: research/cb3d-20261213/workspace/true-rank-one-exterior-phase-circle-same-fixed-plane-port-review-02/native-verification.json
[R1029]: research/cb3d-20261213/native/refs/1029_2026_12_03_distributed_small_apertures_force_positive_measure_and_identifiable_one_plane_resonance_review_packet_v2.md
[V1029]: research/cb3d-20261213/workspace/distributed-hard-ports-positive-source-measure-and-recovery-review-03/verification.json
[R859]: research/cb3d-20261213/native/refs/859_true_phase_rank_and_symmetry.md
[V859]: research/cb3d-20261213/workspace/physical-local-phase-rank-free-boundary-rigidity-review-01/verification.json
[R895]: research/cb3d-20261213/native/refs/895_physical_coordinate_sheet_intensity_result.md
[V895]: research/cb3d-20261213/workspace/arbitrary-true-enclosing-wall-normal-intensity-infinite-rank-review-03/verification.json
[R1697]: research/cb3d-20261213/native/refs/1697_a_signed_vortex_test_and_arbitrarily_many_strict_reversals_in_one_identifiable_axial_solid_v2.md
[V1697]: research/cb3d-20261213/workspace/signed-meridian-current-test-and-annular-window-reversals-full-review-02/verification.json
[P238]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6509
[R123]: research/cb3d-20261213/native/refs/123_fermat_source_core_revised_author.md
[V123]: research/cb3d-20261213/workspace/fermat-source-core-review-02/verification.json
[R167]: research/cb3d-20261213/native/refs/167_nonisotropic_algebraic_ends_source_author.md
[V167]: research/cb3d-20261213/workspace/nonisotropic-algebraic-ends-review-01/verification.json
[R289]: research/cb3d-20261213/native/refs/289_entire_line_spectrum_author.md
[V289]: research/cb3d-20261213/workspace/entire-line-prolate-threshold-review-01/verification.json
[R317]: research/cb3d-20261213/native/refs/317_focal_disk_blocking.md
[V317]: research/cb3d-20261213/workspace/ellipsoid-focus-blocking-review-01/verification.json
[R647]: research/cb3d-20261213/native/refs/647_analytic_collar_revised.md
[V647]: research/cb3d-20261213/workspace/analytic-wall-uniform-equivalent-source-collar-review-02/verification.json
[R1123]: research/cb3d-20261213/native/refs/1123_zero_length_equivalent_sources_and_the_intrinsic_finite_singularities_of_an_algebraic_wall_datum.md
[V1123]: research/cb3d-20261213/workspace/zero-length-arbitrary-carriers-equivalent-to-finite-isolated-punctures-review-01/verification.json
[R1149]: research/cb3d-20261213/native/refs/1149_quantitative_one_column_uniqueness_near_an_elliptical_screen_without_a_realizer_prior.md
[V1149]: research/cb3d-20261213/workspace/elliptical-screen-one-column-quantitative-ambiguity-cost-review-01/verification.json
[R274]: research/cb3d-20261213/native/refs/274_hidden_gluing_v2_author.md
[V274]: research/cb3d-20261213/workspace/hidden-branch-gluing-review-02/verification.json
[R1671]: research/cb3d-20261213/native/refs/1671_a_single_test_solid_with_one_tunnel_per_hidden_chamber_recovers_the_exact_physical_branch_agreements.md
[V1671]: research/cb3d-20261213/workspace/an-explicit-genus-one-boundary-source-operator-for-the-rank-of-true-hidden-branches-review-01/verification.json
[R1952]: research/cb3d-20261213/native/refs/1952_analyticity_along_the_curves_of_physical_conormal_matches_by_fixed_covector_variation.md
[V1952]: research/cb3d-20261213/workspace/analytic-leaves-and-both-shape-derivative-cancellations-entire-proof-review-01/verification.json
[R1979]: research/cb3d-20261213/native/refs/1979_a_single_area_integral_of_oriented_link_fluxes_determines_the_entire_component.md
[V1979]: research/cb3d-20261213/workspace/area-integral-and-singular-indicial-recovery-in-arbitrary-physical-components-full-proof-review-01/verification.json
[R1950]: research/cb3d-20261213/native/refs/1950_comparison_20261213_elliptic_section_and_transport_on_real_matching_leaves.md
[R1982]: research/cb3d-20261213/native/refs/1982_comparison_20261213_real_matching_leaves_hidden_fluxes_and_two_root_branching.md
[R1997]: research/cb3d-20261213/native/refs/1997_comparison_20261213_branching_signed_configurations_rim_filters_and_physical_index.md
[R1772]: research/cb3d-20261213/native/refs/1772_analytic_removal_at_two_contacts_anywhere_outside_the_focal_disk_of_a_spherical_core.md
[V1772]: research/cb3d-20261213/workspace/analytic-two-root-spherical-core-transfer-kelvin-wkb-entire-ordinary-range-review-01/verification.json
[R1801]: research/cb3d-20261213/native/refs/1801_two_real_walls_force_an_analytic_timelike_patch_at_the_rotated_sphere_by_transfer_between_frames.md
[V1801]: research/cb3d-20261213/workspace/timelike-analytic-patch-transfer-of-simultaneous-exits-entire-chain-review-01/verification.json
[R1825]: research/cb3d-20261213/native/refs/1825_all_jordan_types_and_every_corner_order_for_a_pair_of_inverse_quadrics.md
[V1825]: research/cb3d-20261213/workspace/all-spectra-seam-identity-and-real-rigidity-for-inverse-quadrics-review-01/verification.json
[R1889]: research/cb3d-20261213/native/refs/1889_two_independent_roots_on_a_complex_characteristic_line_with_an_unrestricted_third_variable.md
[V1889]: research/cb3d-20261213/workspace/complex-null-line-eikonal-edge-with-a-free-third-variable-two-root-removal-proof-review-01/verification.json
[R1923]: research/cb3d-20261213/native/refs/1923_single_prescribed_plane_equatorial_rigidity_without_any_symmetry_of_the_core_by_complex_sphere_sections.md
[V1923]: research/cb3d-20261213/workspace/equator-preserving-conformal-slices-stationary-germs-and-analytic-cycle-multiplicity-full-proof-review-01/verification.json
[R2007]: research/cb3d-20261213/native/refs/2007_a_single_transverse_null_line_and_localized_harmonic_control_at_an_isolated_source.md
[V2007]: research/cb3d-20261213/workspace/one-radial-null-line-localized-binary-estimate-and-arbitrary-small-source-ball-full-proof-review-01/verification.json
[R2032]: research/cb3d-20261213/native/refs/2032_comparison_20261213_critical_angular_cost_algebraic_ends_and_null_trace.md
[P465]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18653
[P509]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20721
[P513]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20951
[R464]: research/cb3d-20261213/native/refs/464_transverse_support_pressure_and_resonances.md
[V464]: research/cb3d-20261213/workspace/transverse-analytic-cap-resonance-review-02/verification.json
[R479]: research/cb3d-20261213/native/refs/479_upstream_support_all_fixed_pairs.md
[V479]: research/cb3d-20261213/workspace/all-fixed-pairs-upstream-resonance-review-01/verification.json
[R492]: research/cb3d-20261213/native/refs/492_exponential_aperture_and_array.md
[V492]: research/cb3d-20261213/workspace/exponential-aperture-finite-array-separation-review-01/verification.json
[R1051]: research/cb3d-20261213/native/refs/1051_upstream_analytic_outline_excludes_polynomially_bounded_high_frequency_collisions_v2.md
[V1051]: research/cb3d-20261213/workspace/analytic-upstream-outline-all-smooth-high-frequency-pairs-review-02/verification.json
[R2144]: research/cb3d-20261213/native/refs/2144_one_front_graph_suffices_for_nonconvex_competitors_at_large_frequencies.md
[V2144]: research/cb3d-20261213/workspace/one-graph-pressure-flux-via-two-finite-plane-transforms-no-convexity-of-rival-review-01/verification.json
[R2211]: research/cb3d-20261213/native/refs/2211_exponential_energy_on_each_intermediate_band_for_convex_collisions_and_one_cap_rivals.md
[V2211]: research/cb3d-20261213/workspace/exponential-necessity-each-band-by-positive-stress-and-ray-localization-review-01/verification.json
[R2223]: research/cb3d-20261213/native/refs/2223_two_exponentially_strong_real_quadratures_and_two_resonances_from_one_good_transverse_support.md
[V2223]: research/cb3d-20261213/workspace/one-good-transverse-support-real-polarization-and-two-resonances-review-01/verification.json
[R2227]: research/cb3d-20261213/native/refs/2227_every_smooth_compact_family_forces_two_exponential_modes_and_two_resonances.md
[V2227]: research/cb3d-20261213/workspace/two-exponential-modes-and-resonances-in-arbitrary-smooth-compact-families-review-01/verification.json
[R2229]: research/cb3d-20261213/native/refs/2229_comparison_20261213_pressure_transfer_shortest_reflection_and_real_quadratures.md
[R2269]: research/cb3d-20261213/native/refs/2269_matching_of_illuminated_supports_at_two_arbitrary_C1_limits_by_local_ray_flux_v2.md
[V2269]: research/cb3d-20261213/workspace/arbitrary-C1-support-identification-by-local-ray-flux-and-area-review-02/verification.json
[R1416]: research/cb3d-20261213/native/refs/1416_complete_meridian_zero_graph_and_one_mode_filled_limit_recovery.md
[V1416]: research/cb3d-20261213/workspace/meridian-common-zero-graph-and-one-mode-geometric-limits-review-01/verification.json
[R1724]: research/cb3d-20261213/native/refs/1724_coprime_on_the_full_complex_meridian_product_by_separation_at_infinity_and_two_root_evolution.md
[V1724]: research/cb3d-20261213/workspace/full-complex-meridian-coprimality-two-roots-and-hard-core-full-review-01/verification.json
[R1747]: research/cb3d-20261213/native/refs/1747_exact_complex_zero_curves_and_all_frequency_uniqueness_for_embedded_annuli_of_both_rotational_topologies.md
[V1747]: research/cb3d-20261213/workspace/all-embedded-analytic-annuli-torus-and-axis-regular-abel-inversion-full-review-01/verification.json
[R1760]: research/cb3d-20261213/native/refs/1760_comparison_20261212_meridian_annulus_polar_inversion_compact_slices_and_three_dimensional_moments.md
[R1883]: research/cb3d-20261213/native/refs/1883_uniqueness_at_a_natural_toroidal_axial_core_by_brownian_exit_charge_and_analytic_path_rigidity_v2.md
[V1883]: research/cb3d-20261213/workspace/natural-toroidal-core-regular-almost-everywhere-analytic-brownian-transport-full-proof-review-02/verification.json
[R1891]: research/cb3d-20261213/native/refs/1891_comparison_20261212_two_natural_axial_topologies_and_transverse_null_lines.md
[R2246]: research/cb3d-20261213/native/refs/2246_radial_count_or_nearly_linear_escape_on_every_pencil_for_general_punctured_columns.md
[V2246]: research/cb3d-20261213/workspace/radial-moments-or-maximal-logarithmic-escape-on-each-pencil-review-01/verification.json
[R2253]: research/cb3d-20261213/native/refs/2253_radial_envelope_dichotomy_on_pure_curves_at_an_axial_puncture_v2.md
[V2253]: research/cb3d-20261213/workspace/radial-envelope-dichotomy-pure-one-dimensional-components-at-axial-puncture-review-02/verification.json
[R2272]: research/cb3d-20261213/native/refs/2272_ordinary_contacts_alone_control_all_excess_volumes_at_an_axial_natural_core.md
[V2272]: research/cb3d-20261213/workspace/ordinary-contact-area-domination-and-sharp-volume-packing-at-a-smooth-axial-core-review-01/verification.json
[R2277]: research/cb3d-20261213/native/refs/2277_boundedness_of_all_common_meridian_curves_without_an_analytic_or_natural_edge.md
[V2277]: research/cb3d-20261213/workspace/no-unbounded-common-curve-on-the-entire-meridian-product-ordinary-shadow-review-01/verification.json
[R2296]: research/cb3d-20261213/native/refs/2296_reconstruction_of_the_whole_simultaneous_meridian_divisor_from_the_two_ordinary_edges.md
[V2296]: research/cb3d-20261213/workspace/green-recovery-and-reciprocity-without-joint-edge-loss-meridian-review-01/verification.json
[R2293]: research/cb3d-20261213/native/refs/2293_no_escape_of_common_curves_in_arbitrary_nonnormal_plane_products_by_polynomial_image_limits_v2.md
[V2293]: research/cb3d-20261213/workspace/simultaneous-plane-curve-escape-for-arbitrary-nonrotational-data-polynomial-images-review-02/verification.json
[R2300]: research/cb3d-20261213/native/refs/2300_confinement_of_full_complex_common_hypersurfaces_to_the_grazing_outline_at_infinity_v2.md
[V2300]: research/cb3d-20261213/workspace/whole-complex-continuation-infinity-separation-at-convex-cores-review-02/verification.json
[R2288]: research/cb3d-20261213/native/refs/2288_comparison_20261213_illuminated_supports_ordinary_volume_and_escape_at_infinity.md
[R2310]: research/cb3d-20261213/native/refs/2310_transport_of_the_borel_singularity_of_an_axial_common_sheet_over_a_projection_hole.md
[V2310]: research/cb3d-20261213/workspace/axial-borel-propagation-and-leading-slope-on-an-unramified-scaled-sheet-review-01/verification.json
[R2312]: research/cb3d-20261213/native/refs/2312_axial_escape_transport_after_arbitrary_puiseux_ramification_and_finite_transverse_centers.md
[V2312]: research/cb3d-20261213/workspace/puiseux-axial-escape-transport-and-finite-centers-review-01/verification.json
[R2317]: research/cb3d-20261213/native/refs/2317_opposite_laguerre_obstructions_to_a_common_axial_center_at_a_finite_pole_with_logarithmic_tail.md
[V2317]: research/cb3d-20261213/workspace/opposite-laguerre-and-finite-center-singularities-review-01/verification.json
[R2324]: research/cb3d-20261213/native/refs/2324_one_global_axis_detected_by_the_measured_column_for_all_nonzero_axial_escape_centers.md
[V2324]: research/cb3d-20261213/workspace/one-center-measured-azimuthal-minimal-type-from-axial-puiseux-escape-review-01/verification.json
[R2327]: research/cb3d-20261213/native/refs/2327_at_most_one_zero_in_growing_vertical_tubes_along_some_fibers_of_every_sublinear_axial_graph.md
[V2327]: research/cb3d-20261213/workspace/sublinear-axial-graph-simple-isolation-by-a-normal-family-at-maximizers-review-01/verification.json
[R955]: research/cb3d-20261213/native/refs/955_inner_wall_doublet_descent.md
[V955]: research/cb3d-20261213/workspace/true-doublet-shape-descent-and-six-moment-control-review-02/verification.json
[R28]: research/cb3d-20261213/native/refs/28_Pharos_pure_atomic_regularization.md
[R199]: research/cb3d-20261213/native/refs/199_point_core_ruling_zero_curves_corrected_author.md
[V199]: research/cb3d-20261213/workspace/point-core-ruling-escape-review-02/verification.json
[R196]: research/cb3d-20261213/native/refs/196_point_core_sublinear_ruling_escape_author.md
[V196]: research/cb3d-20261213/workspace/point-core-ruling-escape-review-01/verification.json
[R351]: research/cb3d-20261213/native/refs/351_hard_feedback_pole_distance.md
[V351]: research/cb3d-20261213/workspace/bounded-hard-feedback-resonance-review-01/verification.json
[R379]: research/cb3d-20261213/native/refs/379_feedback_pole_v2.md
[V379]: research/cb3d-20261213/workspace/bounded-hard-feedback-resonance-review-02/verification.json
[R518]: research/cb3d-20261213/native/refs/518_four_fixed_receivers_full_norm.md
[V518]: research/cb3d-20261213/workspace/four-fixed-receivers-full-and-near-field-review-01/verification.json
[R796]: research/cb3d-20261213/native/refs/796_axis_touching_sector_controls_submission.md
[V796]: research/cb3d-20261213/workspace/axis-touching-analytic-profiles-all-single-planes-review-01/verification.json
[R1268]: research/cb3d-20261213/native/refs/1268_the_exact_filling_phase_count_is_automatic_from_the_shell_spectrum_at_fixed_frequency.md
[V1268]: research/cb3d-20261213/workspace/fixed-k-exact-all-positive-profile-passage-count-from-the-shell-spectrum-review-01/verification.json
[R1463]: research/cb3d-20261213/native/refs/1463_complete_cubic_pure_plane_obstruction_and_invisible_phases_on_the_actual_axial_doublet.md
[V1463]: research/cb3d-20261213/workspace/true-doublet-pure-plane-cubic-test-and-meridian-pole-review-01/verification.json
[R1468]: research/cb3d-20261213/native/refs/1468_complete_cubic_pure_plane_obstruction_and_invisible_phases_on_the_actual_axial_doublet_v2.md
[V1468]: research/cb3d-20261213/workspace/true-doublet-pure-plane-cubic-test-and-meridian-pole-review-02/verification.json
[R1691]: research/cb3d-20261213/native/refs/1691_a_signed_vortex_test_and_arbitrarily_many_strict_reversals_in_one_identifiable_axial_solid.md
[V1691]: research/cb3d-20261213/workspace/signed-meridian-current-test-and-annular-window-reversals-full-review-01/verification.json
[R2034]: research/cb3d-20261213/native/refs/2034_sectorial_null_asymptotics_and_the_two_sign_stationary_test_at_a_wall_vertex.md
[V2034]: research/cb3d-20261213/workspace/weighted-pointwise-null-asymptotics-and-exact-two-sign-vertex-saddle-test-review-01/verification.json
[R2064]: research/cb3d-20261213/native/refs/2064_integer_order_and_concentrated_large_roots_at_maximal_null_growth.md
[V2064]: research/cb3d-20261213/workspace/quantization-of-the-order-of-a-punctured-physical-field-by-moving-fibre-traces-review-01/verification.json
[R2042]: research/cb3d-20261213/native/refs/2042_sectorial_null_asymptotics_and_the_two_sign_stationary_test_at_a_wall_vertex_v2.md
[R2070]: research/cb3d-20261213/native/refs/2070_integer_order_and_concentrated_large_roots_at_maximal_null_growth_v2.md
[R2243]: research/cb3d-20261213/native/refs/2243_radial_envelope_dichotomy_at_an_axial_physical_puncture_with_no_growth_assumption.md
[V2243]: research/cb3d-20261213/workspace/one-meridian-radial-envelope-for-arbitrary-order-punctured-physical-columns-review-01/verification.json
[R2258]: research/cb3d-20261213/native/refs/2258_matching_of_illuminated_supports_at_two_arbitrary_C1_limits_by_local_ray_flux.md
[V2258]: research/cb3d-20261213/workspace/arbitrary-C1-support-identification-by-local-ray-flux-and-area-review-01/verification.json
[R2283]: research/cb3d-20261213/native/refs/2283_no_escape_of_common_curves_in_arbitrary_nonnormal_plane_products_by_polynomial_image_limits.md
[V2283]: research/cb3d-20261213/workspace/simultaneous-plane-curve-escape-for-arbitrary-nonrotational-data-polynomial-images-review-01/verification.json
[R2285]: research/cb3d-20261213/native/refs/2285_confinement_of_full_complex_common_hypersurfaces_to_the_grazing_outline_at_infinity.md
[V2285]: research/cb3d-20261213/workspace/whole-complex-continuation-infinity-separation-at-convex-cores-review-01/verification.json
[R1000]: research/cb3d-20261213/native/refs/1000_2026_12_03_quadratic_two_phase_rigidity_at_an_exact_inner_shape_endpoint_v3.md
[S404]: research/cb3d-20261213/native/blueprint.md
[P8a]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L299
[P8b]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L324
[P13a]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L580
[P8]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L238
[P24]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L890
[P25]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L904
[P38]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1273
[P39]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1287
[P53]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1749
[P54]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1784
[P70]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2229
[P71]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2258
[P82]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2544
[P94]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2875
[P95]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2897
[P107]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3229
[P126]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3716
[P127]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3743
[P141]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4066
[P142]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4082
[P159]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4495
[P160]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4529
[P178]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4935
[P179]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4968
[P197]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5358
[P198]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5377
[P213]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5748
[P214]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5767
[P229]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6241
[P230]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6290
[P239]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6542
[P255]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L7353
[P256]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L7397
[P269]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L8222
[P270]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L8291
[P285]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9176
[P286]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9209
[P297]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9873
[P298]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9921
[P313]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L10779
[P314]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L10828
[P330]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L11535
[P331]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L11580
[P343]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12179
[P344]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12225
[P350]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12564
[P351]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12603
[P363]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L13360
[P364]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L13397
[P378]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14225
[P379]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14255
[P385]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14543
[P386]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14598
[P398]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15128
[P399]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15163
[P409]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15728
[P410]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15774
[P427]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L16584
[P428]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L16618
[P439]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17249
[P440]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17275
[P451]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17944
[P452]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17994
[P460]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18426
[P461]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18478
[P470]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18835
[P471]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18868
[P490]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L19831
[P491]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L19877
[P502]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20322
[P503]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20378
[P508]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20662
[S477]: research/cb3d-20261213/index/FILES.csv
[S478]: research/cb3d-20261213/index/REFERENCES.csv
[S479]: research/cb3d-20261213/index/EXTERNAL.md
[S480]: research/cb3d-20261213/index/correct.csv
[S481]: research/cb3d-20261213/index/wrong.csv
[S482]: research/cb3d-20261213/index/NO_FINAL_RECEIPT.csv
[S483]: research/cb3d-20261213/index/RETRIES.csv
[S484]: research/cb3d-20261213/workspace/STATE.md
[R1481]: research/cb3d-20261213/native/refs/1481_literature_check_20261210_single_incidence_equivalent_media_and_original_quantifiers.md
[R1829]: research/cb3d-20261213/native/refs/1829_comparison_20261212_analytic_recovery_spherical_core_general_contacts_and_inverse_quadrics.md
[R1863]: research/cb3d-20261213/native/refs/1863_comparison_20261212_ordinary_exit_rim_tests_and_persistent_characteristic_arcs.md
[R1921]: research/cb3d-20261213/native/refs/1921_comparison_20261213_free_azimuth_and_coaxial_cores_through_1920.md
[R2074]: research/cb3d-20261213/native/refs/2074_comparison_20261213_all_degrees_at_a_puncture_transformed_powers_and_order_gap.md
[R2124]: research/cb3d-20261213/native/refs/2124_comparison_20261213_incident_parameters_real_paths_and_null_curve_contacts.md
[R2160]: research/cb3d-20261213/native/refs/2160_comparison_20261213_convex_and_nonconvex_caps_joint_curve_and_phase.md
[R2204]: research/cb3d-20261213/native/refs/2204_comparison_20261213_collar_of_centers_high_characters_and_narrow_passages.md
[R2248]: research/cb3d-20261213/native/refs/2248_comparison_20261213_winning_branches_transcendental_directions_and_radial_projections.md
[S494]: research/cb3d-20261213/native/recovery/proof_steps.jsonl
[S495]: research/cb3d-20261213/native/recovery/events.jsonl
[S496]: research/cb3d-20261213/native/recovery/README.md
[S497]: research/cb3d-20261213/native/memory
[S498]: research/cb3d-20261213/workspace/resume-20261129-research.json
[S499]: research/cb3d-20261213/workspace/pause-20261213-1415.md
[S500]: research/cb3d-20261213/workspace/native-round27y-vertical-isolation-verdict-and-operator-pause.json

[R1365]: research/cb3d-20261213/native/refs/1365_complete_minimum_component_count_and_c095_nonrealizability_review_packet.md

[R985]: research/cb3d-20261213/native/refs/985_real_common_sphere_and_exact_momentum_pencil.md

[R998]: research/cb3d-20261213/native/refs/998_audit_20261203_exact_c095_zero_decaying_sector_and_all_real_gain_neighborhood.md
