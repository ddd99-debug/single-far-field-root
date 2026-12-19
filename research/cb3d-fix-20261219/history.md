# 冻结依据与本轮实际使用范围

基线为 [8b0a0a7 的研究地图](https://github.com/ddd99-debug/single-far-field-root/blob/8b0a0a7456fc1024b91e46c040507d9575748af6/map.md)，题面见 [problem.md](problem.md)。[来源全表](sources.tsv)列仓库路径与 SHA-256。[离线原件对照](baseline/files.tsv)列原路径、哈希和短文件名。[行号表](baseline/excerpts.tsv)给出三份原生日志的原始行号、摘录哈希与条目标识。按冻结的 map-index.tsv 定位，未以编号或状态词代替数学前件。

| 前件 | 实际使用 |
|---|---|
| [上轮修订稿](baseline/band-manuscript.md)、[独审](baseline/band-verification.json)、[断点](baseline/band-physical-gap.md) | 引理 1 以三组历史估计为前提。(20)–(24) 的初始密度依赖有限时长，近球最优代价增长如 $e^S$，末端附加场不消失。仅作换路线依据。本轮没有引入两带路径。 |
| [71-SW9 和 SW10 所在摘录](baseline/proof_steps.jsonl) | 历史方案还能控制相位扇区。这里仅需全壁非零和两个实线性独立方向，由半径 8 的有理证书、非球扰动及解析领圈直接给出。 |
| [R1029](baseline/R1029.md)、[R1030 的 D0524 全稿](baseline/D0524.md)、[R1040 的 D1099 全稿](baseline/D1099.md) | 孔口正份额、三腔相互作用、光学归一化及近共振标度。全稿分别与 [R1030 回执](baseline/R1030-binding.json)、[R1040 回执](baseline/R1040-binding.json)的 proof_sha256 一致。R1030.md 和 R1040.md 本身只是对应的较短原件。复核用腔室变分式、简单第一模、谱隙、份额和频率的联合调谐、完整补空间消元。 |
| [71-WS1 和 72-FQC3](baseline/proof_steps.jsonl) | 前者涉及正间距近场，后者避免连续选根。送审稿重新在固定双侧管内使用分离的 Poisson 核估计到二阶，先选有限布局，后用参数积上的度得到实体现象。未从远场小误差反推近场。 |
| [R31](baseline/R31.md)、[R95](baseline/R95.md) | 参考壁面 Hessian 和有理平行线切片。原来的一般位置结论只涉及障碍物本身，不能直接排除其被挖去任意腔室之后的第二壁。本轮重新处理任意固定阶边界点分布及其合并，进一步取真正物理场极限。 |
| [R1293](baseline/R1293.md) | 远处整面实响应的无限秩。送审稿重建传递与辐射项，不从有限点一般位置推出所有实际极值或任意阶可逆。 |
| [R1451](baseline/R1451.md)、[R1452](baseline/R1452.md)、[审核范围](baseline/R1459.json) | R1459 绑定的是 R1452 的完整文本，非 R1451 单文件。该结果给真实一支正则零壁及足够的壳层重数，另一支有异号。 |
| [实际驻点及受约束下降](baseline/proof_steps.jsonl)、[失败](baseline/failed_paths.jsonl)、[反例](baseline/counterexamples.jsonl) | 72-U2B1 至 U2B6 中 U2B5 在反例表。结合 72-U2B-F1、71-RCAF1 与 71-RCAX1/2，区分全形状空间驻点、紧盒边界极小、全导数有像和实际支持不等式。 |

有理证书所用大阶球函数公式可查 [DLMF 10.19](https://dlmf.nist.gov/10.19)、[球函数定义](https://dlmf.nist.gov/10.47)、[递推](https://dlmf.nist.gov/10.51)。体积检验用 [Burchard，A Short Course on Rearrangement Inequalities，定理 1.13](https://www.math.toronto.edu/almut/rearrange.pdf) 的 Faber–Krahn 不等式，把它分别用于接上同一薄领圈的第二模态的两个符号部分。领圈体积也计入。此处没有使用任何全三维单波唯一性的外部断言。
