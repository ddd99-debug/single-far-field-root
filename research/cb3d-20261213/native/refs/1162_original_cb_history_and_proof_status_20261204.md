# 三维单远场 CB 问题的研究接续记录

香港时间 2026 年 12 月 4 日。原题仍然开放。只给定一个事先固定的 \(k>0\)、一个单位方向 \(d\) 和入射波 \(e^{ikd\cdot x}\) 的完整复远场。候选体的材料、整张光滑单侧嵌入边界和自身外域均连通，允许任意亏格。两个候选体的共同流体可以有隐藏的有界连通分支。

## 仓库核对

本地裸仓库为 trees.git。香港时间约 04:53 对远端所有 192 个分支重新逐项比较，提交标识全部一致，main 为 dfe8aca4e31a26fcec01e2a7ee17e499f373e384。历史检索覆盖 1,019 个可达提交和 45,886 个已索引文本对象，并保留超大原始记录。分支比对检验镜像覆盖范围。下列数学比较另行读取了相应的证明正文和核验记录。

| 既有工作 | 后续研究复用的结论 |
| --- | --- |
| C142，证明对象 c466ae4eac3653b03fb737d5d8f8d77c54ec2354 | 实心椭球的角向模和复直线分类。焦椭圆处的退化径向估计须另证。 |
| [圆盘与正厚度薄体](./flat-solids-over-circular-disk.md)，[椭球硬散射实现](./ellipsoid-hard-realizers-and-convex-stability-v2.md) | 对圆盘已有薄体结论。实心椭球数据对一般硬集合的包含要求排除了新证明中可能出现的共焦闭壁。 |
| M2 定量有限歧义、C023 私有流体分支、[外伸厚度下界](./filled-private-chambers-and-sharp-normal-thickness-for-any-outward-overshoot.md)、[近包围体的材料间隔](./exact-one-plane-wall-clearance-for-arbitrary-nearly-contained-bodies.md) | 有限歧义证明含成对共同外域假设。外伸厚度和内核容量的已知估计已经排除某些薄领匹配。 |
| [平面屏整条边缘的埋入定理](./planar-screen-rim-burial-and-homology.md) | 一般平面屏若有同数据的光滑实体，其整条边缘必须处于材料内部，并且满足同调限制。 |
| [弱耦合的远距离组分](./separated-strong-lobes-and-connected-array-one-plane-uniqueness.md) | 多个彼此分离的强散射模板可通过细管连接。历史定理已给出跨所有入射方向的非零集连通性，以及排除竞争体所需的谱条件或边界条件。 |
| [四个固定接收方向](./four-fixed-receivers-control-complete-physical-differences-v2.md)、[有限动量矩阵](./a-finite-momentum-pencil-for-all-original-plane-directions-and-angular-contact-orders.md)、[频率一阶通量](./frequency-crossing-flux.md) | 四个一般位置的接收方向对固定体对已能控制整列差。固定频率的方向计数和相等点的一阶频率导数均已有完整论证。 |
| C095、原始双壁构造与 Pharos 的源同伦记录 | 混合入射的双壁仍含附加入射场。道口封闭、弱收敛和室内二重特征值都不足以给出系数为一的行波。 |

[逐项证明比较](./repository-comparison-elliptical-screen-and-the-unrestricted-two-wall-step-20261204.md)和[双壁历史核对](./history-crosschecks-and-the-remaining-two-wall-question-20261204.md)保留了证明对象与反检验理由。2026 年的两项公开工作也有不同适用条件。Liimatainen、Lin 和 Ola 在二维有界域为每一对待比较的配置构造边界数据，Diao、Liu 和 Tao 研究具有棱角的多面体障碍物。[二维论文原文](https://arxiv.org/html/2610.12206v1) · [多面体论文原文](https://arxiv.org/abs/2604.12835)

## 已核验的三维子类

令 \(K\) 为任意填充的平面椭圆，两条半轴为正。给定 \(k_{\max}>0\)，存在 \(\epsilon=\epsilon(K,k_{\max})>0\)。原题允许的三维参考体 \(A\) 满足
\[
 \bar A\subset\{x:\operatorname{dist}(x,K)<\epsilon\},\qquad
 |K\setminus\pi(\bar A)|_2<\epsilon
\]
时，对每个 \(0<k\le k_{\max}\) 和每个 \(d\in S^2\)，一束该方向的单位平面波唯一确定 \(A\)。这里 \(\pi\) 为到椭圆平面的正投影。定理对所有原题竞争体成立，包括非凸、有把手以及可能形成隐藏共同流体的竞争体。薄度容限和投影遗漏的面积容限均为存在性结论。[证明](./an-elliptical-dirichlet-screen-and-arbitrary-three-dimensional-solids-close-to-it.md) · [独立核验](./elliptical-screen-all-incidences-and-thin-original-hard-solids-review-01/binding.json)

在远离零频的任意紧频带上，参考体仍位于足够薄的邻域时，也可用实测单列与椭圆屏单列的 \(L^2(S^2)\) 误差足够小代替投影覆盖条件。证明先由一个实验的收敛推出全部零迹能量空间的 Mosco 收敛，再应用屏外非零集合的连通性。推广到非解析光滑屏时，原稿遗漏了紧集内每个实验的跳量条件。修订稿已补齐，初稿和退回意见均保存。[修订证明](./one-physical-plane-characterizes-hard-space-convergence-to-an-analytic-screen-v2.md) · [修订后核验](./single-plane-far-limit-forces-full-hard-space-analytic-screen-review-02/binding.json) · [初稿核验](./single-plane-far-limit-forces-full-hard-space-analytic-screen-review-01/binding.json)

## 其他已核验结论

| 对象 | 结论和适用条件 | 独立核验 |
| --- | --- | --- |
| 同一个真实场的完整 \(C^1\) 零壁 | 非解析点局部孤立。在这些点两个实相位的二阶导数列及某个相位的四阶导数列消失。 | [1138](./c1-physical-wall-two-quadrature-quartic-jet-and-rotation-review-01/binding.json) |
| 固定光滑内体与外包围壁 | 相切迫使两张完整壁相同。一般光滑外包围壁的最近距离若趋零，局部曲率有反比下界。 | [1140](./enclosing-minimum-clearance-local-curvature-quadratic-jet-review-01/binding.json) |
| 外包围凸体 | 精确弱凸实现及其光滑成员形成有限可定义族。一个实验给出到整族的对数 Hausdorff 估计，需有界容纳区和正体积余量。 | [1142](./full-convex-physical-enclosure-selection-and-spherical-corner-gap-review-01/binding.json)、[1144](./convex-outer-stability-to-exact-weak-single-measurement-fiber-review-01/binding.json) |
| 一般拓扑的完整壁 | 已知共同延拓和容纳区时，同一真实场的超水平分支约束近似外壁。定量结论保留相应紧性条件。 | [1147](./nonconvex-complete-walls-superlevel-components-single-column-review-01/binding.json) |
| 椭圆屏附近的数据 | 两个不同合法实现要求已知测试椭球的远场延拓迹付出定量增长代价。单独的误差值不提供延拓迹上界。 | [1151](./elliptical-screen-one-column-quantitative-ambiguity-cost-review-01/binding.json) |
| 固定光滑闭壁附近的薄材料 | 在解析闭壁或至多单重内共振时，一列收敛推出全部硬壁能量空间收敛。多重内共振时，对同一固定闭壁，跨所有正频率、入射方向和壁上膜，具有正面积内外法向导数吻合的实验至多可数。 | [1155](./closed-wall-one-column-mosco-and-trapped-mode-review-01/binding.json)、[1159](./closed-resonant-wall-countable-experiments-all-membranes-review-01/binding.json) |

## 任意精确体对与原题的缺口

[频率、复入射方向重数与边界形变的证明稿](./frequency-coordinate-and-local-multiplicity-of-a-physical-equal-far-field-pair.md)从任意假定的原题精确体对出发。对未求导的两个频率做 Green 恒等式，得到私有流体分支上的交叉积分。若某个有界分支的 Dirichlet 特征值重数为 \(m\)，固定频率下所有相等的复方向按局部重数计数至多为 \(m-1\)。频率偏移本身属于任意正面积观测孔径的远场差生成的全纯理想。因此，若 \(m=2\)，在任何给定的有限维解析形状族中，每组邻近形状在原实验附近至多保留一个相等的频率和方向组合。这个上界允许孤立精确体对存在。[独立书面核验](./joint-frequency-coordinate-and-complex-angular-multiplicity-review-01/binding.json)

严格嵌套时，仍须证明真实壳层特征函数的外法向导数所产生的自由单层势，无法在整个外体内恰好等于指定单位平面波，或构造达到此恒等式的合法双壁。相交时仍须容许隐藏共同流体中的两个物理解不同。一般参考体没有趋近薄屏、轴对称或凸性的假设。原生生成器当前围绕原题运行，已保存的命题 139 和 140 涉及相位下界和截面高模，尚未导出一般证明或精确反例。[原题生成稿](./upstream-rethlas/agents/generation/results/cb3d/original/blueprint.md)

原生书面审核为 Rethlas 的独立核验。核验器与 Horizon 的本地源码和上游版本存在差异。Horizon 两个账户的原生检查均返回认证失败，本轮没有 Lean 证书。[运行环境](./resume12-runtime-reconciled.json) · [账户 A](./resume-12-doctor-a.log) · [账户 B](./resume-12-doctor-b.log)

