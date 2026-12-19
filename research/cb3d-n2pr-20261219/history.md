# 冻结前件、原题推论与旧库比较

基线为 [a5cd555e](https://github.com/ddd99-debug/single-far-field-root/tree/a5cd555e364c93837cc4a87e15f60db5b4953edb/research/cb3d-n2cs-20261219)。[清单](sources.tsv)记录从该提交取用的文件及哈希，包含定位和查重材料。未将旧审核标签当作证明。以下接续说明未另行送审。

## 从原题得到的确定结论

取转轴与 $d^\perp$ 交点为原点，再旋转使 $d=e_z$，保留平面波系数一。由于 A 不变且入射不变，外域唯一性使 $U_A$ 轴对称。完整复远场相同，由 Rellich 引理及连通性知两总场在 $G_B$ 相同。旋转向量场对 $U_B$ 的导数在 $G_B$ 为零，连续至壁面。凡法导非零处，它都切于 B 的壁。如果法导在开片上为零，零迹与零法导使局部零延拓满足 Helmholtz 方程，唯一延拓与远处入射项矛盾。因此切性成立于稠密子集，从而成立于整壁。紧壁在旋转流下不变，其有界侧也不变。B 同轴，开材料因包含 A 而碰轴。

在连通壳中，$u=U_A|_\Omega$ 是双壁零迹的轴对称本征函数。壳的连通性可从 $G_A$ 内任一点通向无穷的路径看出，在首次退出 B 前能接到 B 的连通内领。任一非零实线性关系若在壳中消去 $\Re u,\Im u$，就延续到整个 $G_A$，与远轴上的单位入射正弦项矛盾。故实维数至少二。三维基态正且简单并由旋转不变性落在轴对称子空间，故至少有一个低值。这里未推出第二个。

若恰一低值，沿用 [G4](../cb3d-n2-20261217/review-g4/manuscript.md) 引理 1、6、8 及末定理对完整双重与子午节点的结论，以及[边界定理](../cb3d-n2sv-20261217/review-boundary/manuscript.md)对基态商、压力次序和跨度的结论。归一化面积微元是 $|\partial D|dt=2\pi\rho\,dl$。南至北次序可以穿过高度回折。两张壁的复压力处处非零，开弧相位严格单调且方向相反，绝对跨度之和小于 $2\pi$。不能指定短壁。局部稿的极点论证另用[实秩稿引理 3](../cb3d-n2of-20261218/review-rank/manuscript.md)的端点阶数并写出所需节点依据。所有分项核验均按各稿明示前提进行。

## 本轮使用的接口

1. [上轮完备性引理 1](../cb3d-n2cs-20261219/review-density/manuscript.md)以及[伴随场稿](../cb3d-n2vc-20261218/review-companion/manuscript.md)提供配准的实秩一设置。[联合稿](../cb3d-n2vc-20261218/review-jointv2/manuscript.md)记载 $\beta$ 的定标。旧稿第二列在此记作 $s_D^0$。本轮法向稿重证匹配等价于 $E=\gamma W$，并逐项核算法向跳跃及余项。没有以跨壁差的失配分支闭包证明失配。
2. [上轮 K1、K2](../cb3d-n2cs-20261219/review-ordered/manuscript.md)对去相位差行使用双线性零矩和平方差。本轮同壁行含法导跳跃贡献的恒等算子。实秩二也有复零矩，只有实秩一可用静默列反射。上轮的[三矩](../cb3d-n2cs-20261219/review-moments/manuscript.md)和[几何](../cb3d-n2cs-20261219/review-geometry/manuscript.md)给的是其他行与误差门槛。
3. [R413](../cb3d-20261213/native/refs/413_opposite_entire_quadratures.md)给出单体整实投影与对跖远场的判据，且任一材料反转 d 的刚体对称已排除例外方向。球体原先就被排除。本轮球面工作的内容是定量全空间谱界和一条常数行的作用。[R430](../cb3d-20261213/native/refs/430_standing_wave_line_and_diffuse_nullspace.md)关于同一完整壁上双原子加实解析角密度零入射的直线唯一性，是共同 W 时比较两个物理相位的外部数学前件。物理散射远场由紧壁表示给出实解析角密度。没有将 R430 用于任意 $L^2$ 密度，也没有从两张无共同 W 的例外壁推出匹配。
4. [准确双重壳与光学校准](../cb3d-n2of-20261218/review-opticalv2/manuscript.md)构造的试探角函数通过若干单列检验，但不满足本轮所需的全部密度比例。不能把它算作满足 (3) 的反例。[旧局部形变](../cb3d-n2of-20261218/review-local/manuscript.md)在匹配处构造多个独立附加约束。本轮 (L7)、(L8) 同时比较两个变动的真实匹配对。(A4) 针对一个材料，保持指定材料谱位，未保持双壁匹配或壳的重谱。
5. [R880](../cb3d-20261213/native/refs/880_local_shape_rank_relations_finite_receivers.md)、[R1157](../cb3d-20261213/native/refs/1157_surface_area_and_the_exceptional_planes_at_a_closed_resonant_wall.md)、[R1222](../cb3d-20261213/native/refs/1222_full_angular_data_finite_interpolation_and_the_persistent_wall_jump_20261204.md)及 [R1250](../cb3d-20261213/native/refs/1250_common_shape_deformation_angular_retuning_complete_review_packet.md)分别涉及局部接收形变、壁片法导、有限插值和共同形变。这里只作范围比较，未以有限插值恢复整列，也未以形变路径取代任意候选。单层势符号按 $\Delta+k^2$ 的源项及球面 Wronskian 双向检查。

## 新几何族与历史范围

[有限行稿](review-rows/manuscript.md)的例子在任意固定 $L>0$ 下有不消失的轴向延伸，离开轴线后回到球体。极点与赤道所要求的镜面高度不同，故不由 R413 的反向对称结论排除。这里没有先构造 R430 的单极修正零壁。缩放后，北端相对参考球仍有正距离 $c_*L$，不能直接用收缩至该球的双侧平行体夹逼。证明用零容量轴段的截断、单体真实远场有界和轴向差分。[四瓣族](review-orderedv2/manuscript.md)的薄连接极限是四个分离球，直接检测同壁四段压力。旧工作已有弱收敛与小接触集工具，本轮没有声称首次使用它们，也未证明新族与旧库每个充分条件都不相交。材料精确谱位与壳精确谱位是两项不同要求。

## 复核资料

大阶球函数渐近与递推可对照 [NIST DLMF 10.19](https://dlmf.nist.gov/10.19)、[10.51](https://dlmf.nist.gov/10.51)。解析 Fredholm 定理见 [Grande 的定理 1.1](https://r-grande.github.io/Expository/Analytic%20Fredholm%20Theory.pdf)。解析参数稿另用闭值域分解直接给出穿过秩变化点的相对估计。原生检索的命中记录保存在 native/pr 下，不作为未经证明的额外数学前提。
