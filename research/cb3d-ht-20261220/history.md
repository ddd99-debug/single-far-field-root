# 一次指定平面波的完整复远场能否确定所有三维合法声软材料？

## 历史核对与适用范围

唯一冻结基线为 [7321a5d2](https://github.com/ddd99-debug/single-far-field-root/tree/7321a5d2aca6ced62a99476d2f90f97a220bf9c5)。下文的 R 和 P 编号均以该提交的 [map](https://github.com/ddd99-debug/single-far-field-root/blob/7321a5d2aca6ced62a99476d2f90f97a220bf9c5/map.md) 与 [map-index](https://github.com/ddd99-debug/single-far-field-root/blob/7321a5d2aca6ced62a99476d2f90f97a220bf9c5/map-index.tsv) 为准。未把历史标签当作数学假设。

[输入目录](sources.tsv)记录冻结路径和文件 SHA-256。[索引摘录](baseline-index.tsv)另存旧行，其中 digest_of 一栏的 file 表示原文件摘要，proof 表示该审核行所指的证明摘要，line 表示旧蓝图行号。八个 R 号的原生回执行使用 proof。相应 binding 中另有回执本身的摘要。完整性脚本对两种摘要分别核对。没有重写仓库原索引的含义。

### 与上一轮的区别

先看 [FIX 题面](baseline/fix-problem.md)、[导读](baseline/fix-README.md)、[物理缺口](baseline/fix-physical-gap.md) 和 [修订稿回执](baseline/fix-verification.json)。[修订证明](baseline/fix-manuscript.md)与 [binding](baseline/fix-binding.json) 配对，使用了修正后的 (P4) 支撑。此前的实体是先给有限个实条件，再选取布局和正孔宽。固定盒内有整面正误差，包含盒约束极小点的分离检验和中心仿射像的分离检验。其小孔结论保留母体、孔、净距、腔体、迹或相应谱条件。本轮横截构形不能直接代入。这里没有把重新选择盒子或高阶数列当作同一紧族的极限。

### 旋转、拓扑与交线

* [R69](baseline/R69.md) 与 [回执](baseline/R69-verification.json) 处理有限旋转。若二元轨道在每个共同流体分支均同场，则旋转阶 $N<2k\rho_{\max}$。不能把此二元论证移给两个真实场不同的隐藏腔室。
* [R1421](baseline/R1421.md) 与 [回执](baseline/R1421-verification.json) 用零延拓的真实总场构造循环 Hermitian 交叉功矩阵。若两个模板的远场相等，轨道长与转动阶数均为 2，共同外域连通，矩阵为零，非平凡角特征必满足 $k\rho_{\max}>j_{1,1}$。本轮 [core](author/core.md) 还从实差室函数减去旋转像直接证明了严格不等式。紧支撑使轴向导数能量严格为正。轴平移时须使用中心化的远场相位。
* [R27](baseline/R27.md) 是暴露接触的原证明，索引为 reference。它比较无界共同流体边界上的接触。异体时相交处横截，交线为有限个光滑闭圈，每圈夹角为常数且是 $\pi$ 的有理倍数。该结论不把隐藏壁面也变成横截。两套主模板通过图坐标直接核对了连通、横截和界面拼接，不需把任意障碍物化为这些模板。
* 采用 [R806](baseline/R806.md) 的第二版[回执](baseline/R806-verification.json)，排除误用 R797。定向暴露链环 $L$ 的连通 Seifert 亏格给出整壁亏格下界 $2g(L)$，附加环绕条件下才可加 $r-1$。球面上的单圈为平凡结，环面模板的两条平行本质圈取相反边界定向。几何可实现性只核到几何及相应首个输运条件。
* [R147](baseline/R147.md) 及 [回执](baseline/R147-verification.json) 针对正交交线。其记号下第一项满足 $2\omega A'+(\omega'+2(m+1)J)A=0$，在简单扭转零点有相应整数条件。采用 [R151](baseline/R151.md) 的修订版[回执](baseline/R151-verification.json)，不用 R146。扭转非零连通弧上才用常相位和非消失结论。两实相位可有不同首阶，未规定处处二阶。在恒无扭转情形，本轮 [edge](author/edge.md) 的 (24) 是 [R1401 的命题 177](baseline/R1401.md) 的特化，贡献在于代入模板及后续检验。[旧计算](author/superseded/edge.md)与[现行计算](author/edge-identity.py)分别保存。
* [R154](baseline/R154.md) 为 reference，适用于共同流体开角 $\pi p/q$ 且分数既约的整条暴露交圈。法向首阶是 $q$ 的正倍数，首次共振有至多 $q-1$ 阶实线性算子，系数退化时不能除。以后各阶有强迫项。两个实际相位的分次维数之和为 2，不能由此认定每个周期核均一维。

### 物理压力、实形变与出射表示

* [R252](baseline/R252.md) 与 [回执](baseline/R252-verification.json) 保留两个完整壁面、全部本征空间和每个隐藏腔室的两个真实场。固定非嵌套几何的 Hermitian 矩阵准则使用真实齐次延拓。这里直接复算的连通版本见 [core](author/core.md)。室场零延拓的界面分布在内面和上面相反，故两完整单层之差恰为相应室场。全包络单层在内部等于系数一的指定平面波，才得到完整匹配。入口 (1) 的开片需要连通室及同向法导，入口 (2) 的外侧拼接保留整面。
* [R1299](baseline/R1299.md) 的 v2 [回执](baseline/R1299-verification.json) 替代 R1295。给定一个埋藏内片的实形变，在某个外露分支，对每个可测相位的垂直投影有无限实秩。固定有限多个点可有实插值。整个函数空间上可解、逆的频率代价、对称配对及非线性误差不由秩推出。本轮外面主符号及内面传递按[压力比较](author/pressure.md)和[交线压力](author/pressure-edge.md)分别处理。
* [R132](baseline/R132.md) 与 [回执](baseline/R132-verification.json) 涵盖有限实或复中心点多极、局部选支远离特征集合的光滑实零片，以及有限指数多项式远场。其解析独立性前件是函数型 Ax–Schanuel。有限截断只用于搜索。实际七个系数球排除另由 [fit §3](author/fit.md) 的复路径检验完成，不依赖限制出射表示。
* [R193](baseline/R193.md) 需要非平行入射与球谐双阶乘界。[one-patch](author/one-patch.md) 对非轴向线先在辅助包络上估计全系数，再把充分方向用于已有光滑物理实现者。[R1989](baseline/R1989.md) 需要外露横截圆的整圈邻域内两壁都局部旋转不变，推出解析可去性。不能从孤立轴对称点使用。[R464](baseline/R464.md) 中的解析参考体条件由 [bend](author/bend.md) 另行处理。
* [R998](baseline/R998.md) 的入射含非零光滑带密度。保留单位原子或局部角谱并不消除该密度。[R5](baseline/R5.md) 是作者候选，保留其他公共环体，未给出本题所需的一件连通材料和一张完整连通壁。[R1005](baseline/R1005.md) 和 [R2285](baseline/R2285.md) 在冻结索引均为 wrong，作为失败资料保留，不作承重前件。

### 原文、摘录与回执的范围

[原账本行号对照](baseline/ledger/excerpts.tsv)列出 35-phase、39-filter、45-ball-threshold、50-orbit-transfer、50-orbit-check、71-CNA、72-M-parent 等相关分支，以及题名直接涉及 half-turn 的记录。可按原行号查找 [proof_steps](baseline/ledger/proof_steps.jsonl)、[failed_paths](baseline/ledger/failed_paths.jsonl) 与 [counterexamples](baseline/ledger/counterexamples.jsonl) 节选，摘要含行尾。第 133、286、472、737、749、2552 行分别联系相位秩、轴向卷积、包围球、两项轨道传递及单侧角系数。原始三份大账本及旧地图两文件以冻结路径和摘要提供，离线包不重复存储整份。[P177.md](baseline/P177.md) 和 [P-all.md](baseline/P-all.md) 是同一旧蓝图的两个本地别名，前者也含其他命题。另两份更早档案 [C097](baseline/C097.md) 与 [C121](baseline/C121.md) 按 [Git 对象与提交表](archived-refs.tsv) 回查，不混入冻结提交中的同名文件。

本轮唯一送审的[径向必要条件](review-tilt/manuscript.md)在正文内重建所需的射线、场、压力和截止估计。以上历史成果主要用于核对模板、查重与反检验。旧回执不覆盖本轮扩展，本轮回执也不替其他作者稿背书。
