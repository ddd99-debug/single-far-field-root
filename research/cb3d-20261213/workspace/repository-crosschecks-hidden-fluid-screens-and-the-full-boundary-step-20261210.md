# 2026 年 12 月 10 日的原题核对

本轮以 192 个远端分支头的逐一比对和保存的 Git 对象为索引。最近的提交、归档的 Rethlas/Horizon/Pharos 证明和本地历次独立审核各按原来的假设使用。数学解题与新证明审核运行原生 Rethlas。

## 已在旧稿完成的推导

- compatible-fiber-common-material-interior.md 已证明任意有限个同列物体在所有重叠流体上取同一真实解时有共同开材料。whole-fiber-intersection-and-convex-lattice.md 还处理了全部凸包的公共开球和凸候选的粗壁交并。C033 及其完整 N/X 入口已经证明每对不同的原题物体有开材料重叠。重建一个两物体开交结论或单独证明凸情形不会推进这个问题。
- spectral-budget-of-the-entire-single-column-fiber-v2.md 的 \(3(m-1)\le n_H(k^2)\) 不要求隐藏腔相容。以两个实相位和有限秩 Green 型再给一个较弱的总数界没有增加结论。
- discrete-symmetry-hidden-orbits.md 在轨道有至少三个实际物体时已证明 \(N<2kr\)，且不假设隐藏腔相容。两物体情形的相容阈值和 \(N>4kr\) 时的隐藏圆轨道体积下界也在那里。C086/C097 已有按完整列和 Bessel 零点的有限群阈值。当前独立通过的有限群证明另含单一观测角色、群阶变化时的一致估计、球面拓扑的合法逼近和受隐藏边界作用限制的轨道矩阵。旧阈值保留原归属。
- two-phase-wall-tensor-and-interior-direction-recovery-for-arbitrary-fixed-pairs-v2.md 已从真实两相位的边界切向流得到散射强度二阶矩、其精确惯性和双重模的入射轴。displaced-wronskian-strict-gap-and-first-wall-contact-full-review-packet.md 处理任意平移、严格通量差及首次接触。rigid-motion-flux-recovers-the-incoming-angular-measure-up-to-one-amplitude.md 已从无标记的实二平面恢复规定的有向入射和归一化完整复列。只对平移公式作高阶微分或改换转轴，仍使用同一信息。壳域本征空间本身一般不能保证其某一向量有规定的入射原子且没有漫射修正。
- planar-screen-rim-burial-and-homology.md 处理光滑平面屏的整个边缘怎样嵌入一个可能的光滑物体。one-physical-plane-characterizes-hard-space-convergence-to-an-analytic-screen-v2.md 处理一列完整远场与硬空间收敛。新薄屏证明考察真实流体中的二阶空间导数以及任意紧子集，直接把几何极限上单点处的零值传给极限场。

## 目前在一般拓扑得到的结果

four-real-physical-germs-in-hidden-fluid-and-continuation-across-a-thin-common-core.md 的签名审核为 20261210T123602Z_f8ac52af4f60。对每个有界共同流体腔，两个真实二维实解空间的公共维数受该腔恰在 \(k^2\) 处的 Dirichlet 重数控制。若重数为零，两对物理实相位线性无关。全族各处实解空间相同则物体共同包含一个开球；在不同腔可以使用完全不同的可逆实换基。证明显式处理了相切边界、接触点的两组全阶导数、基变换沿小环路的一致性和穿过薄公共材料的可去性。

loss-of-two-derivatives-for-physical-solids-collapsing-toward-a-cylindrical-screen.md 已另送完整审核。使用同一束规定平面波，考察物体塌缩到平移不变柱面或球面局部时真实导数的增长。所有有限物体保持原题拓扑条件；极限的硬屏是比较对象。

## 文献与尚待解决的问题

2026 年 12 月 4 日的 Wang–Liu 预印本研究二维等效可穿透介质定位，2026 年 10 月的 Liimatainen–Lin–Ola 预印本为不同平面配置选择能区分它们的边界输入。前者的等效介质和后者依照配置构造的输入都没有推出本题任意预定三维单位平面波的唯一性。[Wang–Liu](https://arxiv.org/abs/2612.07683) [Liimatainen–Lin–Ola](https://arxiv.org/abs/2610.12206)

一般原题仍须排除或实现两种物理情形。严格嵌套时，真实内物体的同一个平面波总场须在完整外壁上为零，两个实相位的完整外法向导数须等于真实外部散射解的法向导数。相交时需要在共同无界流体上匹配，并允许两支在真正的有界共同流体内线性无关。频率导数、附加入射、介质涂层和附加远端物体不属于规定数据。长期目标保持 OPEN，主问题的完成需要完整独立全链核验。
