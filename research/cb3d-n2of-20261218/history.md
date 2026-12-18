# 适用范围与冻结前件

冻结提交为 `37c63bf7bcfd6666e0fee4da4db6db54a229c45a`。以下对照由作者整理。全部输入的仓库路径、版本与 SHA-256 见 [sources.tsv](sources.tsv)。本页不具有独立全链回执。

## 实际量词和归一化

原题见 [problem.md](problem.md)。对任意指定 $k>0$ 及单位方向 d，只有系数一的 $p=e^{ikd\cdot x}$。固定原点在轴线上且轴向高度为零，以 d 为正 z 方向。平移坐标时不能把入射的常相位遗失。正文采用 $e^{ikr}f/r$，旧文 FF4 用 $e^{ikr}F/(4\pi r)$，故 $F=4\pi f$。新稿的壁括号含 $1/(4\pi)$，末次变分记录中的物理总流则不含这一因子。轴对称问题保留三维体积和面积，轴上用光滑三维解的正则分支。仅计零方位角阶本征值。

1. [G4](../cb3d-n2-20261217/review-g4/manuscript.md) 和 [完整边界结论](../cb3d-n2sv-20261217/review-boundary/manuscript.md)是本轮反证起点。Rellich 与 $G_B$ 连通性使两外场在 B 外相同。绕内体轴的无穷小转动消去 $U_A$，故也消去 $U_B$。B 壁压力非零点稠密，否则开片上的零柯西数据使总场消失。转动向量场因此处处切于 B 壁，流保持壁和有界侧。严格包含保证 B 开材料碰轴。实虚部在壳内独立，否则外域延拓至轴上远端与入射正弦项矛盾。连通壳基态简单正，目标反例只能在恰有一个低值的情形。冻结的轴向重数和节点定理进一步给出精确双重、第四级严格较高、每个实投影在开子午域只有一条正常嵌入的节点线及边界商两异零。这里没有重证其完整链。
2. 商是用正基态除法得到的边界值。在 A 壁是 $q_A/\partial_{\nu_A}v_1$，在 B 壁是 $q_B/\partial_{\nu_B}v_1$，两分母符号相反。若流函数按 $S_\rho=\rho\Im(\bar u u_z)$、$S_z=-\rho\Im(\bar u u_\rho)$ 取向，内域符号为 $\varepsilon$，则商的归一化方向沿正向边界次数为 $-\varepsilon$。以材料法向、南到北切向取 W 有 $\varepsilon W_A>0,\ \varepsilon W_B<0$。两条压力弧跨度之和小于 $2\pi$。这些信息没有给出任意带符号权的二次矩的行列式。
3. [真实出射检验](../cb3d-n2sv-20261217/review-outgoing/manuscript.md)及[联合实核](../cb3d-n2sv-20261217/review-rank/manuscript.md)使用外域算子和完整残差。旧文中两体联合算子的实秩与本轮 $v\mapsto g_v$ 的实秩不是一个量。单层满足外减内法导的跳跃为负密度。壳零延拓给 $\xi^0=S_B^+\gamma_B\xi-S_A^+\gamma_A\xi$。通常 $S_B^+\gamma_B\xi$ 只保证在 B 内正则，不能擅自视作整波。

## 有序矩阵补充了什么

- [R892](../cb3d-20261213/native/refs/892_rigid_motion_resolves_incidence_up_to_far_amplitude.md)及[回执](../cb3d-20261213/workspace/rigid-motion-flux-unlabelled-modes-and-angular-measure-review-01/verification.json)处理整角测度加非零出射波，使用刚体运动通量芽、线性平面检验及额外标量。固定 F 的双线性核为 $\mathbb C F\,d\sigma$。该文已有真场实二维空间中的定向恢复。本轮 (D)–(F) 已给方向，使用两项有限次数的微分算子及**完整**角积分。秩亏不影响基点存在性。未声称 (K) 充分或以有限个角样本代替函数。
- [R1590](../cb3d-20261213/native/refs/1590_complete_bounded_doublet_angular_intensity_and_local_differential_wall_integrals.md)及[回执](../cb3d-20261213/workspace/bounded-wall-jets-at-an-actual-doublet-and-complete-normalized-angular-intensity-review-01/verification.json)按全空间实二重前件使用纯平移奇偶矩，已有完整对称矩阵、归一化强度以及奇部非零时的定向与射影恢复。本轮仅限轴向实双重。增加转动混合矩，消除偶强度与反射相位律之间的歧义，保留非对称项及出射 Gram 核。角函数的反射共轭实秩和矩阵列恢复都须用同一实基。
- [R1603](../cb3d-20261213/native/refs/1603_complete_odd_wall_tests_for_arbitrary_one_sided_smooth_return.md)及[回执](../cb3d-20261213/workspace/finite-local-wall-detection-of-a-smooth-half-sphere-return-in-a-matched-doublet-review-01/verification.json)要求真实共同场的非零光滑绝对连续入射密度支撑在闭半球中，允许附加奇异测度。五个奇检验的有限化有其专门前件。这里整实投影的平面与 Herglotz 表达不是给原实验加一次入射。对混合入射 T 一般保留光滑密度，转动后的纯出射配对及仅有两个端点的交叉项不再适用。
- [上一轮 jets](../cb3d-n2rm-20261218/review-jets/manuscript.md) 用同点交替积分的全阶极限读出复前向各阶导数及行列式，无需线性平面探测。这里有限阶选择增加了 $g_i$ 作为输入。真实的 $J=k^3\int w|f|^2$ 仍等于基底的 $J_\Phi$ 乘 $\det C$。前轮 [子类几何](../cb3d-n2rm-20261218/review-geometryv2/manuscript.md) 已排除 (P) 及固定参考对的包含邻域，jets 还排除共同水平反射。[回折松弛](../cb3d-n2rm-20261218/review-folds/manuscript.md) 对象是预定有限点的正测度。这里的精确壳例检验同一双重空间，未宣称都在旧排除范围之外。
- [N225](../cb3d-nested-20261216/N-projection-trap.md) 是历史研究稿。它用圆柱交叉、侧壁三速度和缩孔腔体证明出射投影的近似条件不足，晚期几何另有排除。新稿对所用圆柱交叉与谱调谐重新证明，K 稿采用缩球孔，small 稿另处理长轴材料。没有把 N225 的近似值当成等数据。
- N145、N147 和 N223 只用于核对既有流函数、全场与导数场的区别。末次变分检验使用完整流量，单独记录消迹能量与去方位角因子的代价，未从流函数的一阶导数猜测正号。

三份旧原生回执明确为各自命题的 correct。历史审核既未替代数学前件，也未转写为本阶段的全链审核。
