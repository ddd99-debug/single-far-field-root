# 冻结输入、承重依赖和增量

本阶段以 [7719f7e](https://github.com/ddd99-debug/single-far-field-root/tree/7719f7e23b17d41fba027105a40035fef4d4c543) 的 N₂ 压力反射阶段为基线。[来源表](sources.tsv) 记录本轮抽取的 24 份冻结材料的路径、逐文件 SHA-256 及提交。原题 [problem.md](problem.md) 保持字节不变。下文是作者的依赖说明，旧回执仅标定旧稿的实际范围。

## 严格嵌套的接口

* 从 [基线导读](../cb3d-n2pr-20261219/README.md)、[历史](../cb3d-n2pr-20261219/history.md)、[物理缺口](../cb3d-n2pr-20261219/physical-gap.md) 和 [状态](../cb3d-n2pr-20261219/status.json) 确认现行六稿。使用其中修订的 [orderedv2](../cb3d-n2pr-20261219/review-orderedv2/manuscript.md)，不采用其被驳回的前身。
* 同远场给出整个外体连通外域上的相同总场。旋转生成元在外场上为零，外壁非零法导点稠密，故生成元处处切向。内体开材料碰轴及包含关系保证外体也碰轴。壳中两个实分量线性独立，第一轴对称本征值单重，因而至少一个低值。这部分可读本轮 [合并稿](review-combined/manuscript.md) 末定理。
* 恰一低值反设下，沿用 [G4](../cb3d-n2-20261217/review-g4/manuscript.md) 的谱位和 [Boundary phase of the axial doublet](../cb3d-n2sv-20261217/review-boundary/manuscript.md) 的真实双壁结论。按零方位阶计重，$\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$。沿两条南至北的完整母线，材料外法导均不消失，相位提升严格单调、方向相反，跨度和严格小于 $2\pi$。任一固定非零实投影的三个相继零点至少消耗 $2\pi$。这才使单壁四个交替严格符号能排除匹配。
* 两种实秩指壳层实二重空间到题定复远场的实线性映射的秩。[normal 末定理](../cb3d-n2pr-20261219/review-normal/manuscript.md) 分辨单壁余项核与共同整波；[local 引理 1](../cb3d-n2pr-20261219/review-local/manuscript.md) 给出实秩一整实投影和实际远场的归一化。本轮 V 重新推导线限制。没有把任一壁必有正余项当作前提。[sphere](../cb3d-n2pr-20261219/review-sphere/manuscript.md) 与 [analytic](../cb3d-n2pr-20261219/review-analytic/manuscript.md) 的参考球及解析参数族结论保持原范围。

## 两份通量前件

1. [R2467 原文](../cb3d-20261214/native/refs/2467_uniform_exterior_bounds_and_pressure_zeros_for_bodies_of_revolution.md) 及 [R2468 绑定](../cb3d-20261214/native/refs/2468_uniform_exterior_bounds_and_pressure_zeros_for_bodies_of_revolution_review_01_binding.json)、[R2469 回执](../cb3d-20261214/native/refs/2469_uniform_exterior_bounds_and_pressure_zeros_for_bodies_of_revolution_review_01_response_body.json)，run 20261214T031358Z_bbbee84cabc7。外球一致界和无界极限流体紧性用于 C，实方向远场界用于 V，换算旧远场振幅为 $4\pi f$。G 使用原证式 (5) 在自由子午圆盘上的反向估计。每个中心以首次大值以前的自身局部上界为起点，仅扩大一次。没有在趋零半径上迭代出较低幂次，也没有在任意窄腔假设统一界。
2. [R2470 原文](../cb3d-20261214/native/refs/2470_an_interior_zero_barrier_cannot_collapse_onto_a_regular_axial_interval.md) 及 [R2471 绑定](../cb3d-20261214/native/refs/2471_an_interior_zero_barrier_cannot_collapse_onto_a_regular_axial_interval_review_01_binding.json)、[R2472 回执](../cb3d-20261214/native/refs/2472_an_interior_zero_barrier_cannot_collapse_onto_a_regular_axial_interval_review_01_response_body.json)，run 20261214T033224Z_eddaf7c70c01。旧稿用逐点同号且上下受控的通量，处理非零正则轴向极限。F 重新从流映射导出正权长度界，给出首次返回对负通量的扣除、增长的总变差和深层阈值下的有限检验。I 以两权通量差读出可能只是分布的轴源。G 给单体极限场对数增长的例外高度计数。W 的引理 5 对外侧延伸直接用旧屏障，对内侧延伸还要独立证明假想外壁在同一窗口塌缩。
3. **去重。** [轴向非扁平定理第二版](../cb3d-axial-20261215/nonflatness-v2.md) 及其 [审核记录](../cb3d-axial-20261215/audit.md) 已给出真匹配填充子午面的全尺度非扁平性。其第二部分第 5、6 节有另一套局部能量及子段正则化论证。在严格嵌套中填充集合就是闭外体。若它在一个固定圆柱内贯穿且收缩到轴，在中间高度的贯穿点取固定小圆盘，旧定理的线距离下界已失败。旧结论甚至允许缩小窗口，无需先有非零极限。因此 C 的几何后果与旧结果重叠。新增内容在带符号定量检验、单体极限估计、分布提取及其组合。旧外体几何界本身不能把内体的细延伸直接当作外体的细延伸。

## 壁压与竖线的比较

* [moments 引理 3](../cb3d-n2sv-20261217/review-moments/manuscript.md) 的正域截断、[跨壁阶段 K4](../cb3d-n2cs-20261219/review-ordered/manuscript.md) 的有序传递和基线 orderedv2 引理 4 的四个厚瓣用于比较。消失轴窗的极限壁源为零，不能重复厚壁检验。W2 转用完整小球上径向权及可达分量的质量不等式，能传递自由轴上的真实总场值、相位方向和预算。B 是单纯平面波的严格输入。R 使用非球背景的两处反向轴向流。D 用固定光滑凹腔侧壁上的真实法导，最后的排除不需要再加细延伸。
* 基线 [rows 引理 2](../cb3d-n2pr-20261219/review-rows/manuscript.md) 容许靠近等距轴样本的误差。V 代价是要求精确的交点或已知消失阶，收益是允许任意聚集及偏轴平行线。[R1868 命题 314–315](../cb3d-20261213/native/refs/1868_native_author_propositions_314_to_317_line_height_and_coalescence.md) 在半直线 Laplace 空间处理高度和重合节点。本轮使用紧角区间上的两端点原子、Legendre 矩和真实远场范数，倾线另取投影估计。松弛角密度达到的渐近常数没有物理实现结论。
* 特殊函数记号可同 NIST DLMF 的 [柱函数零点](https://dlmf.nist.gov/10.21)、[大参数渐近式](https://dlmf.nist.gov/10.17)、[球函数有限展开](https://dlmf.nist.gov/10.49)、[Wronskian](https://dlmf.nist.gov/10.50) 及 [幂级数](https://dlmf.nist.gov/10.53) 对照。球例的尾界、整数区间算法和北极展开在本轮球稿内给出。

历史文件可用来源表在冻结提交逐项提取。离线包保留本轮全文、回执和来源表，不复制整个旧仓库。
