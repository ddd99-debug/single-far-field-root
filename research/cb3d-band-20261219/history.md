# 冻结材料和推理依赖

基线为 [1373d06 的研究地图](https://github.com/ddd99-debug/single-far-field-root/blob/1373d06f57b2c1befb27d01acbba505819c1a408/map.md)。原路径、SHA-256 和本地副本分别在 [sources.tsv](sources.tsv) 与 [baseline/files.tsv](baseline/files.tsv)。后者保留订正前后重要稿件和旧回执。前一轮的[带源通量结论](https://github.com/ddd99-debug/single-far-field-root/blob/1373d06f57b2c1befb27d01acbba505819c1a408/research/cb3d-global-20261219/physical-gap.md)计算被困代价，尚无反向严格上界。镜像双帽也缺任意数据全迹逆。本轮改在两张严格分离的完整物理壁上直接改变入射。

## 送审命题的历史前件

1. [C095 订正原文](baseline/C095-blob.txt) 的 Git blob 为 `aad2488611d5e0b451474284eecbd49bc3db2687`。SHA-256 为 `cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff`。先固定几何宽度，后定足以控制所需复空间紧集的 $L$。采用 Module I 的 R2、R7–R10、J、K 以及 Module II 第 1–5 节。第 1631–1648 行将局部入射界用于全模态投影逆和连续解选择。R8 的内外宽度相差 $\log(1/Q)$，随构形改变。J3 重建共形图和实模数，J5 的高阶导数估计需要额外减宽。用 [R13](baseline/R13.md) 对应的订正，不能只使用 [R5](baseline/R5.md) 第 1364 行旧句。
2. 送审稿 Lemma 1 明列所需的历史分析和数值前件，包括解选择、绕数的符号、减宽 Taylor 界、选定解处的变形后实投影同构及重建估计。对精确截面作差、插值和证明入射导数是本轮工作。没有在本轮独立重建全部旧区间算术和解析估计。即使分项回执通过，结论也以这些前件为条件。
3. [D0949](baseline/D0949.md) 的[回执](baseline/D0949-verification.json)与[绑定](baseline/D0949-binding.json)对应运行 `20261129T140006Z_42833426163b`。它用已给的中央截面及端圈绕数实现单前带光滑密度。原子系数先取小正 $t$，最后全场除以 $t$。本轮重新证明两带实稠密、切向可控和实参数取根。没有在解出两行之前把它们当成零。其余一实常数的消去依赖真实壳通量，已包含在所假设的整面截面中。
4. 特殊函数公式分别见 [NIST DLMF 10.60.7](https://dlmf.nist.gov/10.60.E7)、[固定参数的大阶渐近](https://dlmf.nist.gov/10.19)及[球贝塞尔函数的定义](https://dlmf.nist.gov/10.47)。解算子的邻域一致有界性由主稿 (21) 附近的外球截断与拉回论证。远场约定采用 FF4。

## 用于推翻过强结论的历史材料

- [R998](baseline/R998.md) 的双壁允许非零角修正。[R1521](baseline/R1521.md) 中校准源的主陈述和前带版本要分别看。[R315](baseline/R315.md) 的球壳有三个较低轴向值，不能强行放进 N₂。主稿重新证明二重窗和轴向 $L^1$ 单射性。两壁固定时，有限组实线性测试无法代替全迹。
- [R267](baseline/R267.md) 的小帽代价和 [R2491](baseline/R2491.md) 的局部刚性分别带有几何和基点条件。近球存在的匹配可随入射改变。刚性没有给任意入射存在性。
- [R1461](baseline/R1461.md)、[驳回的 R1463](baseline/R1463.md)、[订正的 R1468](baseline/R1468.md) 的相位、对极原子和被固定的导数见[单独核查](seed-review.md)。不能由指定仿射路径的三阶障碍推出这里的相位路径同样失败。
- [75-C1](baseline/proof_steps.jsonl) 与 [75-CF](baseline/failed_paths.jsonl) 分别摘自冻结 proof_steps.jsonl 第 2993 行与 failed_paths.jsonl 第 758 行，完整文件哈希见来源表。纯平面处平移给核。混合处要把平移对角密度的作用计入 (17)。[R1320](baseline/R1320.md) 在规定内体收敛、角隙等条件下的外体逃逸和体积判据不能代替两壁合法紧性。
- [R6](baseline/R6.md) 的原审查针对允许多个分离分量的版本。共同远端环面是正管径额外材料，中央体与远端体的并不满足本题材料与整壁连通。零容量细线不能把并集变成合法的开材料。正半径管改变了外域问题。[R1365](baseline/R1365.md) 第 2 项对其规定的固定有限构造和充分大参数更给出最少 $M+1$ 分量。这里不使用该多分量方案的远端合成。

原始稿、回执及原生绑定的字节一致性由打包脚本与离线脚本核对，不能由此推出任何新数学结论。
