# 冻结证明和本轮依赖

冻结 [b0241b7](https://github.com/ddd99-debug/single-far-field-root/tree/b0241b785e8002340fd677fca24438bf403a7f4b)。[来源表](sources.tsv) 列出此次提取的 53 份原件的路径、字节哈希与提交。当前 [problem.md](problem.md) 与基线题面逐字节一致。以下为作者的范围对照。实际送审稿采用的数学前提及审结状态见各稿与 [status.json](status.json)，不能单凭旧审核标签推导新命题。

## 已有前件

1. 阅读 [上轮导读](../cb3d-n2af-20261219/README.md)、[历史](../cb3d-n2af-20261219/history.md)、[状态](../cb3d-n2af-20261219/status.json)、[缺口](../cb3d-n2af-20261219/physical-gap.md)。[F3](../cb3d-n2af-20261219/review-flux/manuscript.md) 的原常数要求细长比，[固定凹腔引理 5](../cb3d-n2af-20261219/review-direct/manuscript.md) 有直筒和主模条件，[竖线成本](../cb3d-n2af-20261219/review-vertical/manuscript.md) 要求实秩一。[窗口修订稿](../cb3d-n2af-20261219/review-windowsv2/manuscript.md) 的正域可达方法只按实际适用条件比较。弃用窗口初稿。
2. [G4](../cb3d-n2-20261217/review-g4/manuscript.md) 与 [双重空间的边界方向](../cb3d-n2sv-20261217/review-boundary/manuscript.md) 给出恰一低值匹配下完整二重谱、单涡旋、非零壁压和相反的严格方向。两壁南至北相位跨度和小于 $2\pi$。矩阵和谱形变稿直接从精确谱位出发，通常不需要单涡旋。单壁方向用于排除匹配的最后一步才借助方向结论。实秩一稿对旧例还使用边界稿指定的纯谱部分。
3. [出射逆推](../cb3d-n2sv-20261217/review-outgoing/manuscript.md) 已用纵向整壁方程的实算子、公共复结构和全残差恢复指定入射。本轮以未经纵向求逆的两组导数迹作有限投影，另以完整的法向收缩 N 选取压力线。前者可检验但没有充分性。旧稿的实算子将实部送向虚部，本轮 $Qx=-y$ 以保证 $Qc=ic$。[压力反射](../cb3d-n2pr-20261219/review-normal/manuscript.md) 的实核对应一个实投影有整空间延拓，与每个单体都有的复压力核完全不同。
4. [两支场](../cb3d-n2vc-20261218/review-trial/manuscript.md) 的局部流及真实远场强度公式已知，旧稿导数还除以 k。[有序通量](../cb3d-n2of-20261218/review-orderedv2/manuscript.md) 及 [低阶压力](../cb3d-n2of-20261218/review-pressurev2/manuscript.md) 已保留 Green 括号的顺序和纯平面消去后的角矩。[旋转矩](../cb3d-n2rm-20261218/review-upperv2/manuscript.md) 和 [单壁有序积分](../cb3d-n2sw-20261218/review-wall/manuscript.md) 是另外的压力约束。此轮实迹各自的辅助出射场只在 Dirichlet 值上与壳导数相接，法导之差产生可计算矩阵。横向一阶极化的壳端一次项原本就为零。

## 几何增量与交叠

* [S1、S2](../cb3d-n2of-20261218/review-small/manuscript.md) 已有尖角极限附近的精确调谱和不定矩阵排除，亦有长内体版本。本轮保留小孔作校准，核对固定光滑近似体上三参数满秩，再在正孔径重调。另一个几何输入是平顶大内体上方的活动腔与下领圈。外体可有稳定光滑极限，内体可含任意大球。证明不需要把整个内体缩小。旧全尺度非扁平性约束的是填充外材料，这里收缩的是局部夹缝。没有对每个实例验证所有旧判据都失效。
* 旧 [任意秩局部有序检验](../cb3d-n2of-20261218/review-local/manuscript.md) 假定基点匹配后选择有限个有序微分条件。旧 [两对的局部比较](../cb3d-n2pr-20261219/review-local/manuscript.md) 对实秩一匹配基点给出有限远场观测估计。[解析族](../cb3d-n2pr-20261219/review-analytic/manuscript.md) 的单体调谱对象是材料共振。[有序行修订稿](../cb3d-n2pr-20261219/review-orderedv2/manuscript.md) 有四瓣参考体。此轮对任意准确壳层谱位考察一壁不动、另一壁指定小片变化，无需假定基点匹配。几何量可保持在原正间距附近。局部结论不会把未移动点排掉。
* [实秩一结构](../cb3d-n2of-20261218/review-rank/manuscript.md)、[R413](../cb3d-20261213/native/refs/413_opposite_entire_quadratures.md)、[R430](../cb3d-20261213/native/refs/430_standing_wave_line_and_diffuse_nullspace.md) 对整实投影、反向平面、两原子驻波有专门限制。它们没有给出任意实秩二双重谱壳的横向行列式障碍。[光学校准修订稿](../cb3d-n2of-20261218/review-opticalv2/manuscript.md) 已有受其他判据排除的实秩一交叉实例。此轮实秩一方向检验能否在精确保持沉默模和谱位时使辅助矩阵非奇异。旧交叉点提供正则前件，不能把原实例再算成新的排除。B 内本征函数的延续与指定整实平面投影仍有区别。
* [R2467](../cb3d-20261214/native/refs/2467_uniform_exterior_bounds_and_pressure_zeros_for_bodies_of_revolution.md) 的固定包围球远端估计及零点数界不确定相位方向。单壁稿用独立监测面和夹层谱隙限制每个实投影的零点重数与次序。小围径类或正向参考体邻域的方向结论不等于任意反向单体不存在。

## 按旧索引定位的研究稿

[严格嵌套研究日志](../cb3d-nested-20261216/native-memory/proof_steps.jsonl) 的 NOB-1 至 NOB-5 见 235、237、239、246、247 行，涉及径向转置、极点喷流及虚部传播缺陷。NUT-01 至 NUT-07 见 354 至 368 行，涉及非零复横移。两组在索引里是研究稿。[反检验](../cb3d-nested-20261216/native-memory/counterexamples.jsonl) 第 10 行 NOB-6 和 [失败记录](../cb3d-nested-20261216/native-memory/failed_paths.jsonl) 第 115、166 行分别说明缺陷计数和非零位移为什么不能解决原点。此轮也不作这种回推。

[NPJ57-4](../cb3d-nested-20261216/NPJ57-strict.md) 是物理压力正则化代价研究稿。[R1052](../cb3d-20261213/native/refs/1052_sharp_radiation_cost_of_two_nearly_concentric_physical_phase_walls.md) 讨论近同心实投影零壁。两者与本轮将每个实模的 Dirichlet 导数迹独立送进两张真实外壁的出射问题不同。

## 外部资料

外域唯一性和远场约定可参照 [Colton 的散射理论综述](https://library2.msri.org/books/Book47/files/colton.pdf#page=14)。球谐 Wronskian 参见 [NIST DLMF 10.50](https://dlmf.nist.gov/10.50)。单壁稿在边界局部除以正 Helmholtz 解、展平和反射后使用 [Garofalo–Lin 定理 1.2(i)](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf#page=3) 的 Lipschitz 系数散度型强唯一延拓。原生检索输出仅供定位，没有把检索命中作为证明。
