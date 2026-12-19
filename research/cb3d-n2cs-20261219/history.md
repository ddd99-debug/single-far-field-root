# 冻结前件与查重

这是接续说明。基线为 [58a07cc](https://github.com/ddd99-debug/single-far-field-root/tree/58a07cca764548aefdba7c7519983566d4cab2be)。逐文件位置和 SHA-256 见 [sources.tsv](sources.tsv)。旧稿所附回执只标明原版本的核验范围。

## 原题至谱反设

取转轴与 $d^\perp$ 交点为原点，以 $d$ 为 $e_z$，单位平面波保持系数一。A 的材料对称性和外域唯一性使 $U_A$ 轴对称。相同完整复远场由 Rellich 引理和解析延拓推出 $U_B=U_A$ 于连通的 $G_B$。绕该轴的旋转生成元在 $G_B$ 消去总场，连续至 B 壁。法导非零点处生成元切壁。如果一个开片同时有零迹和零法导，向内零延拓在该片附近分布意义解 Helmholtz 方程，唯一延拓迫使整个外域总场为零，与远处的单位平面波矛盾。故法导非零点稠密，切性处处成立，旋转流保持紧壁及有界侧。由包含关系 B 的开材料也碰轴。

$u=U_A|_\Omega$ 是双壁零迹的轴对称壳本征函数。两实分量独立，否则某个单位实相位在 $G_A$ 恒为零，与轴上无穷远的入射正弦相矛盾。壳连通，基态正且简单，至少有一个更低轴对称谱值。上述沿用 [G4 引理 1](../cb3d-n2-20261217/review-g4/manuscript.md)。恰一低值时，同稿引理 6、8 和末定理给出完整实双重与单涡旋。由[边界定理](../cb3d-n2sv-20261217/review-boundary/manuscript.md)，以基态除得的边界商在整个子午边界方向走一周，任意非零实投影恰有两异零。开壁材料法向 $\nu$ 与南到北切向 $(-\nu_z,\nu_\rho)$ 下，两压力相位严格单调且方向相反，绝对跨度之和小于 $2\pi$。这不指定哪一壁短。所有声明使用这组前件的送审稿都限定在对应条件下。

## 实秩一的先决条件

- 实秩指壳的实二维空间到整角远场变换的秩。[实秩一旧稿](../cb3d-n2of-20261218/review-rank/manuscript.md)和[上轮伴随场](../cb3d-n2vc-20261218/review-companion/manuscript.md)给出 $g_W=0$、单位端点原子、$W=P+\beta J_Ds_D$ 以及伴随场比例判据。$\beta$ 的校准见[联合稿末定理](../cb3d-n2vc-20261218/review-jointv2/manuscript.md)。本轮完备性稿明列校准前提，从层势重证所用比例等价。
- [R413](../cb3d-20261213/native/refs/413_opposite_entire_quadratures.md)及[回执](../cb3d-20261213/workspace/opposite-entire-quadratures-review-01/verification.json)已经排除**任一**材料单独有反转 $d$ 的刚体对称却在指定入射下产生整实投影的情形。无须两壁有共同镜面。[R430](../cb3d-20261213/native/refs/430_standing_wave_line_and_diffuse_nullspace.md)及[回执](../cb3d-20261213/workspace/standing-wave-diffuse-nullspace-review-01/verification.json)已给同一闭壁上双原子加实解析角密度零入射的直线唯一性及纯实解析弥散零入射排除。完备性稿引理 3 自证轴对称同端点特例。这里由紧支撑有限阶壁分布产生的密度在角余弦上整，未把结论扩至一般 $L^2$。
- [光学稿引理 6](../cb3d-n2of-20261218/review-opticalv2/manuscript.md)说明有序混合条目能检验密度与补模态远场的实比例。该旧稿的精确双重谱壳可通过指定原子及光学校验，仍因缺少这一比例被排除，不能当作本轮 (D1) 已满足的实例。本轮几何例没有声称达到双重谱位。

## 新旧检验逐项对照

|先前材料|本轮所用或增加的限制|
|---|---|
|[F-cross-wall 失败记录](../cb3d-n2sv-20261217/F-cross-wall.md)|旧混合核包含一内一外压力，涉及相位差的正弦。即使各壁有序，跨壁行列式仍会换号。旧实传递对所有壳模态成立。本轮将另一壁移入光滑观测核，压力行列式只取同一源壁两点，另用去相位后的单位常数。没有证明旧混合核具有新符号。|
|[旧有序实部核](../cb3d-n2sw-20261218/review-kernelv2/manuscript.md)|旧式把有序压力行列式与 $\Re(g_1\bar g_2)$ 配对，来自流函数面积及外场修正。本轮用 $\Im(\bar F_1F_2)$，来自两个复矩平方差。后者在指定零矩子空间为半正定秩至多一，内点列表两壁相同，实秩一跨壁列表为零。前者没有在这里被假设等于后者。|
|[旧四矩](../cb3d-n2sv-20261217/review-moments/manuscript.md)|原先用权乘 $1,t^2,t^4,t^6$ 检查交替符号，已有 B 的近球夹逼排除。本轮用 $1,t,t^2$ 给带柱空间常数的定量下界，另对真实内部差行证明逼近。非球相位面族用弱场收敛传递闭半平面排除。没有把球上的逼近本身列为新的球唯一性结果。|
|[旧 (P)、椭球和四层条件](../cb3d-n2rm-20261218/review-geometryv2/manuscript.md)|旧 (P) 使用 $\rho^2=G(z)$ 的单图及导数界，另有允许回折的四层条件和邻域。新极点差及有限纬圈构造直接取整条弧的距离带，存在高度反转、非椭球且单体无反转对称的解析例。回折使这些例子不属于 (P) 的单图前提。未证明它们避开旧库每个四层或夹逼邻域。|
|[前轮半径阈值](../cb3d-n2vc-20261218/review-fieldv3/manuscript.md)|旧界含真实内壁压力质量或前向量。实变号几何稿的两类排除不要求这些数据。新例可取任意大无量纲半径，不能由此推断旧阈值对该例失效。|
|[原载体稿](../cb3d-n2vc-20261218/review-source/manuscript.md)、[R1747](../cb3d-20261213/native/refs/1747_exact_complex_zero_curves_and_all_frequency_uniqueness_for_embedded_annuli_of_both_rotational_topologies.md)、[N-punctures](../cb3d-nested-20261216/N-punctures.md)|旧结论允许共同同轴圆或轴区间。新稿用简单零点带和单族贯穿，再用带标记圆核周期处理绕路，考察所有零面积载体的交与厚体截面。存在薄载体始终是附加前提。|

[上一轮导读](../cb3d-n2vc-20261218/README.md)和[缺口 J](../cb3d-n2vc-20261218/physical-gap.md)用于划清边界。此次没有重复逐高度倏逝尾估计。
