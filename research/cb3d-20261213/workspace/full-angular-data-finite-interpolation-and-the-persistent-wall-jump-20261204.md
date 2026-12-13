# 单个预设平面波下的有限精确插值、完整远场极限与壁面跳跃

2026 年 12 月 4 日香港时间。三维 CB 原题仍为 OPEN。所有下述物理实验都取预先给定的 \(k>0\)、\(d\in S^2\) 及系数为一的 \(e^{ikd\cdot x}\)，远场归一化为 \(e^{ikr}F/(4\pi r)\)。辅助构造的极限屏、共振模与附加测试量均另行标明。

## 已有历史及本轮使用的位置

镜像比对得到远端 192 个分支头逐一一致，主分支头为 dfe8aca4e31a26fcec01e2a7ee17e499f373e384。分支可达历史共 1019 个提交。文本索引及大文件路径用于定位原证、反检验与失败记录，索引计数不代表逐项完成数学审阅。

- Git blob edb210d3262acd32c7e016b582842f8a88c5c247 与 Pharos 的 3aaec07a154e4694027b749527dbf6c65501a540 区分了固定源的谱正性与两个真实物体之差。实频处的前向复差允许精确消失。虚频可见壁面的通量正性可用于带宽估计。
- 6036a8d1a6495ebac93acc2e7d4093a0a4496ede 的固定源/边界层讨论、b8d61003d0811ce6d7777cdb49288b47abb7c3c3 的近零体积收容条件及 51d04bc6e3cc6cb3c2e09efdc85bdac16c139cf5 的环面内层结论各有自己的几何或激励条件。已有 frequency-crossing-flux.md 给出斜率恒等式。本轮的实频全边界层下界允许一般严格嵌套体，并保留真实两相位与可测远场的依赖。
- physical-connected-finite-angular-interpolation.md 处理避开前向点的有限观测与矩。axial-sources-two-phase-finite-circles-full-review-v3.md 使用带符号的辅助体源及附加照明。新的严格嵌套旋转体以其真实声软响应，在任意指定有限组纬圈和其任意有限阶导数上精确一致，包括两个极点。
- fixed-sphere-resonant-asymmetric-interior-near-equality.md 中的旋转对称极限使轴向入射对横向二重模的投影为零。several-shrinking-windows-at-the-exact-shell-eigenfrequency-detect-the-original-plane.md 给出了单频小孔问题的加权最小二乘公式。本轮以此为输入，把实际光滑实体的壳层谱精确调到 \(k^2\)，同时保持两个真实相位投影有统一正下界。
- one-plane-recovery-of-a-closed-hard-wall-with-possible-interior-resonance.md 已处理仅在收缩闭壁附近分布材料时的单照明恢复，包括内域共振和场能无界。one-physical-plane-characterizes-hard-space-convergence-to-an-analytic-screen-v2.md 的极限屏有边，外部连通。plane-column-local-multiplicity.md 已证明与负共轭方向不重合时的双倍重数界。上述三条均作为已有结果保留。
- Git blob 3e624aec73127ec04a8f3c29af38673e45c04b43 证明共轭散射算子即使固定入射原子，也可能改变该原子的完整输出，并给出保平面波有限群的限制。76c799c9564fa21462c026f84396acc08a20fb9a 证明两份反射供体的有限分块移植在填充包络内若成功，供体已给出原题匹配。后者假设整条人工接缝满足弱方程。不可从相邻块数值一致推出这一条件。
- 原生 Rethlas 当前作者稿第 147–149 项给出两端射线、亚临界球面强度和五张相切等强面上的平面波判别。第 149 项的构造还需在真实层势上实现等强面条件。原作者仍将原题列为 OPEN。

## 可逐项核查的本轮结论

|对象与条件|结论|原生独立回执标识|
|---|---|---|
|两个严格嵌套解析旋转实体，一组预先任给的纬度与导数阶数|复远场在全部这些整条纬圈及相应角导数上精确一致，仍有其他方向能区分|f2174688e202|
|固定预设平面波，厚壳孤立二重特征值|两真实相位在二重空间的投影线性无关|f21947012e16|
|厚壳、任意有限接收点及一个额外接收点|同一对严格嵌套实体精确匹配指定点，在额外点有指定的非零复差，且两个真实相位均激发精确二重模|99bd146c60e8|
|一个固定外球与有统一正体积差的内实体序列|整个球面的复远场在任意固定阶 \(C^a\) 中收敛；壳层二重特征值严格等于 \(k^2\)，两侧谱隙及两相位投影有统一正下界|4ef359c4affe|
|允许比较对随接收方向列表改变|同一对实体可精确匹配指定有限方向、在保留点不同、全角度一致范数任意小，并保有统一正体积差、谱隙和两相位投影下界。此项没有共同收容球结论|c1dc9e81e8f9|

原厚壳有限插值稿 47c161994454 及引用该初稿的组合稿 0dfac239f6fc 都收到了 wrong。原因是把移动区域中的特征函数作零延拓后，投影换基矩阵的已有估计不足以推出任意阶光滑性。修订稿在固定参考域的光滑谱基中选参数，仅用连续正交换基得到 \(O(y)^\mathsf{T}yO(y)=y+o(|y|)\)，再应用拓扑度。新旧证明、独立意见、原始请求及相应哈希分别保存。

## 一般嵌套体真正需要的等式

设 \(C\Subset D,\ \Omega=D\setminus\bar C\)，取 \(\Gamma=\partial D\) 的同一向外法向。由 Rellich 引理、Dirichlet 唯一性及界面弱拼接，原题在这对物体上的远场相等，等价于存在同一个壳层 Dirichlet 特征函数 \(\phi\)，使
\[
             \partial_\nu\phi=\partial_\nu U_D(k,d)
                          \quad\hbox{在整个 }\Gamma\hbox{ 上成立}.
\]
在固定外球的已核验构造中，右端关于入射轴旋转不变，两维壳层模的法向导数分别具有 \(\cos\varphi,\sin\varphi\) 的方位角依赖。对任意线性组合，两者在 \(L^2(\Gamma)\) 正交。因而
\[
 \|\partial_\nu U_D-\partial_\nu\phi\|_2^2
       =\|\partial_\nu U_D\|_2^2+\|\partial_\nu\phi\|_2^2>0 .
\]
这一具体的分布源解释了为什么已有完整远场收敛和两相位条件仍无法给出不同原题实体的精确等场。一般的光滑非球面对没有这样的方位角正交关系。非嵌套体还须保留交叉壁面及有界共同流体的各自实际场。

## 可接续的进一步证明

all-complex-interior-doublet-amplitudes-at-one-fixed-ball-column.md 使用同一个球、同一个腔体及极区八个开口。对任意给定的两个复数，以四个实孔径偏置确定加权最小二乘系数，再用三个内壁参数与四个偏置同时调节真正光滑实体，使其两个物理投影精确等于给定值。远场误差正且任意小。该稿与先前只能激发某个线性无关相位对的结果分别存储。其独立全文回执须从 arbitrary-physical-complex-doublet-coordinates-in-a-fixed-resonant-ball-review-01/binding.json 读取。

球函数归一化可查 [NIST DLMF §10.50](https://dlmf.nist.gov/10.50) 与 [§10.52](https://dlmf.nist.gov/10.52)。开口缩放用到内外 Helmholtz Dirichlet-to-Neumann 算子的主符号，可查 [Girouard、Karpukhin、Levitin、Polterovich 原文 §4](https://arxiv.org/abs/2102.06594)。

独立 Rethlas 回执通过原生请求全文及响应原文绑定。本轮原生 Archon Horizon 两个账户的 doctor 都未通过 WSL 鉴权，诊断原文已保留。上述结果没有 Lean 全链形式化。原题尚无完整证明或合法精确反例。

