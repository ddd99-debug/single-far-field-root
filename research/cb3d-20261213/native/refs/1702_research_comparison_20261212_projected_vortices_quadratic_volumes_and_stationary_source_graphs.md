# 2026-12-12 复核与路线记录

## 题目和历史差异

固定任意 k>0 和 d，入射为系数一的平面波，两物体各自满足完整的外域 Helmholtz 方程、声软零迹及 Sommerfeld 出射条件。CB 三项连通性全部保留，不能预设共同流体没有有界室。远端 192 支与本地归档一致，记录见 resume15-origin-heads-20261212T062355Z.json。原题 OPEN，NOT_LEAN_FORMALIZED。

1. 旧稿 winding-cover-propagating-shell-bands-and-exterior-flux-splitting.md 已包括有涡线时对有界非零分支的扭曲谱计数。未把该推广当作新成果。P237 对不同相位的等值曲线作角平均并比较边界测度。本轮 1685–1687 取单一标架、目标平面的直线积分以及每一条定向闭曲线的投影面积，给出完整外域上的前向项及不可见室的单圈长度下界。若单靠室内等式，普通本征场也满足，不能得出唯一性。
2. all-observation-nonlinear-shell-sources-and-virtual-pole-calibration.md 给出零迹时非线性体源的全观察方向消失。1688–1690 首次在本轮对任意实权重做逆推，用交换两个方向得到的散度与旋度确定完整核，给出闭外域奇异测度分类，并以有限个实多项式在多支延拓中分开不同场。已知物理场时它给出可检验等价条件。把未知室内场当成可测量输入会循环论证。
3. meridian-shape-hessian-and-stable-axial-exterior.md 已有保持旋转的局部形变可破坏公共零弧，其核心证明在符号与反例稿的附录内复用。P107 钻通轴心的环面与 P238 的远处圆形涡线不控制接触轴的实心体内部盲槽流量。1691 号稿中必须明确所有竞争者的齐次 Dirichlet 边界条件，见第一个返回及 v2。
4. one-plane-uniqueness-for-perforated-spherical-shells-at-arbitrarily-high-radial-resonances.md 用球的两处或多处开口处理径向重数一共振。one-shrinking-opening-reads-the-order-of-contact-of-the-true-shell-conormal.md 考察固定壳的一处开口与余法向导数的有限阶接触。此处的新问题是任意光滑壁上一处开口的非零集连通性。新方法在非共振时抓住单极和一阶切向响应，在简单共振时除掉真实模态振幅后仍抓住一个非零切向响应。任意开口形状的极限协方差并不固定，所以需要在同一点同时对所有切向量成立的零图结论。收尾同时压缩两个归一化实本征函数，可以避免假设存在一致的穿孔非零路径。
5. 上述任何局部效应均未解决一般题。多重本征空间允许两支独立极限，故最后的压缩论证不能平移到高重数。方向切向微分分离也不表示实测有第二列。

## 外部核查

- [Liimatainen、Lin、Ola 的平面 Schrödinger 结果](https://arxiv.org/abs/2610.12206)为不同候选构造可区分的边界输入。此量词不提供任意预设平面波的三维结论。
- [Wang、Liu 的等效介质方法](https://arxiv.org/abs/2612.07683)研究二维多体定位，支撑相交不足以说明完整边界一致。
- [Krantz 的 Poisson 核估计](https://arxiv.org/pdf/math/0608648)第 1 定理给有界光滑域的 Laplace 核双侧界。开口稿在小的次临界辅助域内比较算子，随后用局部光滑修正项回到原域。
- [Rond 的 Artin 逼近综述](https://arxiv.org/abs/1506.04717)第 2.1 定理给解析逼近。本轮用一元首一多项式的有限个形式根推出图函数 Taylor 级数收敛，再单独排除光滑平坦差。
- [Garofalo 和 Lin](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf)提供强唯一延拓的基本背景。边界应用要先取法向坐标并按奇偶性反射，核对主系数 Lipschitz 和零阶项有界。
- [局部线性化 Calderón 问题](https://arxiv.org/abs/0905.0530)和[调和梯度张量积的稠密性](https://arxiv.org/abs/2009.11217)提供相关背景。本轮的紧支撑 Fourier 核推导直接写在 1688 号稿内，并未假设测得多入射响应。

