# 前件、查重与符号说明

本文件是作者的阅读与依赖记录。数学核验范围取各送审稿明列的假设。冻结点为 [5470be9](https://github.com/ddd99-debug/single-far-field-root/tree/5470be9b8d1fb3d2994d5fd1aa5dbeba6bec05aa)。[清单](sources.tsv)给出原文件在该点的路径和 SHA-256。历史证明沿用该点版本，未重新送审旧队列。

## 从原问题到反设

1. 取轴与 $d^\perp$ 的交点为原点。这样旋转坐标后唯一平面波仍为 $e^{ikz}$。沿用 [G4 引理 1](../cb3d-n2-20261217/review-g4/manuscript.md)。A 的旋转对称性和外域唯一性给 $U_A$ 轴对称。Rellich 和连通性使 $U_B=U_A$ 在 $G_B$ 成立，故绕轴的无穷小旋转在整个 B 壁消去总场。在 $q_B\ne0$ 处旋转向量切壁。若有一个开片压力为零，零延拓跨片满足 Helmholtz 方程，迫使整个总场为零，与远处单位平面矛盾。切性由稠密性延至全壁，旋转流保持紧壁和有界侧。由包含关系 B 开材料碰同轴。此步无需谐振或压力处处非零。
2. $u=U_A|_\Omega$ 的两实分量线性无关，否则向外延拓至轴上远处会消去一个单位振幅正弦。壳连通，轴对称基态正而简单，至少有一个低值。G4 引理 2、3、6、8 和末定理在恰一低值时给出严格双重、每个投影一条节点线、单符号流函数，流的内部临界点恰为唯一简单涡旋。这里谱隙来自谱位。无须假定第四级分离的定量下界。
3. [边界方向定理 Part III](../cb3d-n2sv-20261217/review-boundary/manuscript.md) 将开壁符号强化为严格符号，给出极点在内的非零压力与全边界连续非零商 $Tu=u/v_1$。在自由轴段用 $v_1>0$。这一步使零迹试函数的归一化及外壁最大点的正则性成立。子午谱按 $2\pi\rho$ 积分，不能使用无权二维谱代替。

## 同一平面下的物理条件

- [N29](../cb3d-nested-20261216/N-current.md)、[流平方](../cb3d-nested-20261216/N-stream-squares.md)、[NQS31](../cb3d-nested-20261216/NQS31-index.md) 已研究一阶导数、流和相应平方。当旧式切向为 $(b,-a)$ 时，本轮 $(-b,a)$ 使压力相位导数反号。两支各除以 $k$，壁积分用完整面积，无 $1/(4\pi)$。本轮增加符号支的统一谱代价和与通量检验函数无关的正扣除。
- [有序矩阵](../cb3d-n2of-20261218/review-orderedv2/manuscript.md)与[实秩一表示](../cb3d-n2of-20261218/review-rank/manuscript.md)给核模态、真实两层表示、极点与谱前件。[光学校准稿引理 6](../cb3d-n2of-20261218/review-opticalv2/manuscript.md) 在给定整实表示后用混合矩检测校正密度与补模态远场的实比例，不包办剩余对角项。光学相容的精确双重谱壳并未实现原平面匹配。冻结的 pressurev2、small、kernel、local 说明低阶、核与局部变形检验的边界，本轮没有沿形变队列继续。
- [旧出射算子](../cb3d-n2sv-20261217/review-outgoing/manuscript.md)及[联合实残差](../cb3d-n2sv-20261217/review-rank/manuscript.md)已有完整判据。后者作用于实四维输入，本轮实秩只指 $v\mapsto g_v$ 在实双重空间上的秩。在已定向、定标的情形只剩一个实伴随层势，可在单壁取一条全迹并加 $m_D-1$ 个实约束。单重时无需额外标量。此结论使用 B 内正则性及开集唯一延拓，不在共振点调用 Dirichlet 唯一性。
- [R413](../cb3d-20261213/native/refs/413_opposite_entire_quadratures.md)与[回执](../cb3d-20261213/workspace/opposite-entire-quadratures-review-01/verification.json)已排除任一材料具有反转 $d$ 的刚体对称时的真实整实投影。[R430](../cb3d-20261213/native/refs/430_standing_wave_line_and_diffuse_nullspace.md)及[回执](../cb3d-20261213/workspace/standing-wave-diffuse-nullspace-review-01/verification.json)在同一整壁上给出两原子加实解析密度零入射的复直线唯一性并排除非零纯解析弥散零入射。不能把这个结论改用到所有 $L^2$ 角密度，也不能由一条整实零壁实现推断原平面匹配。

## 接触与延拓

- [R1320](../cb3d-20261213/native/refs/1320_complete_atomic_plane_contact_cost_and_unbounded_outer_calibration_review_packet.md)处理实际源锥接触与保留平面原子的角校正。主陈述取 $n\perp d$，$0<g'<h_B(n)-h_A(n)$，给 $x\cdot n>h_A(n)+g'$、$(x-y_*)\cdot d=0$ 及 $T=|x-y_*|>g'$。不能由此指定 $T$，也不能把一个源点的距离写成 $\rho-R_A$。R41、R368 属相关接触方法，R424 已有固定参考体的横向范围限制。[R2277](../cb3d-20261213/native/refs/2277_boundedness_of_all_common_meridian_curves_without_an_analytic_or_natural_edge.md)控制双叶子午积域上一维公共分支不逃逸，排除范围不包括孤立公共点。本轮用正则管内同一实半径变量的局部解析乘积另证投影，分别处理指定高度、连通分支的管边极限及单独 W 的外侧重根。
- 47-HC1 在冻结档案 [proof_steps.jsonl](../cb3d-20261213/native/recovery/proof_steps.jsonl) 中按记录 id 定位。该记录已用两原子驻波的复化路径给紧载体的一维 Hausdorff 内容正下界。R913 的有限复多极子、R982 的极点接触、R1089、R1123、R1125 的代数壁情形以及既有轴源研究有各自前件。本轮载体论证沿用矩形与简单根延拓，另考察避开无区间轴集、旋转后的延拓拼接及所有零面积载体的交。不能预设真实压力有这种稀薄载体。

四个重点旧条目 R413、R430、R1320、R2277 的核验文件均在清单中。旧回执只标明原版本的审核范围。对本轮送审稿作独立核验时，明列作输入的冻结前件仍是输入。
