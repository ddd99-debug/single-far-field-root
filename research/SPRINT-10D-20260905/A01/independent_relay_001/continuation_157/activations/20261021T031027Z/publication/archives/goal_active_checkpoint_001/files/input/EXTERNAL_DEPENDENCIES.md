# C157 外部一手输入与使用边界

## E1：star-combined 全频率强制性

E. A. Spence, S. N. Chandler-Wilde, I. G. Graham, V. P. Smyshlyaev, *A New Frequency-uniform Coercive Boundary Integral Equation for Acoustic Scattering*, Communications on Pure and Applied Mathematics 64 (2011), 1384–1415, DOI [10.1002/cpa.20378](https://doi.org/10.1002/cpa.20378)。

- [作者全文版本](https://people.bath.ac.uk/eas25/scom.pdf)
- [Bath 官方机构书目及稿本入口](https://researchportal.bath.ac.uk/en/publications/a-new-frequency-uniform-coercive-boundary-integral-equation-for-a/)
- [机构存档稿本](https://researchportal.bath.ac.uk/files/229518/scom.pdf)

本轮实际读取作者版的物理约定与 (1.4)–(1.18)、Theorem 1.1、Assumption 4.3、Theorem 4.4 及其证明结构、§4.3 的实现提示。该作者版为 23 页；机构另一个稿本页面数不同。不能混用页号而不核对内容。网页解析读取不等于下载并哈希整份 PDF；本包不声称 PDF 原字节绑定。

**精确外部输入摘要：** 对有正径向 Lipschitz 参数化的有界星形障碍物，采用出射 Helmholtz 核及外法向，论文的特殊 star-combined 算子在边界 L² 上有界可逆，其实部强制常数为边界支撑函数本质下确界的一半，适用于所有正波数。三维取 η=κ|y|+i。实际总场法向密度满足论文 (1.18) 的入射右端。精确算子与本题强迫写在 MATHEMATICAL_PROGRAM (A)、(F)。

使用者须在本地冻结前重新核对这些定义、假设与符号；不能仅引用摘要或本包的评估。无需把它当成本轮新定理宣称创新。它没有给出任何原四次体双壁非碰撞，也没有支付本轮连续残差的实际积分误差。

## 本题独立实例化与新候选

K 的凸性、Br* 内接球、最小支撑距离 r*、观测源间隔 (ρ⁻¹−1)r* 来自本题多项式几何的短推导。2/r* 连续逆界是 E1 的实例化。实际缩放和源公式来自已冻结 C152/C156；原始—伴随误差恒等式由当前 Hilbert 代数直接推导。

这些接口必须进入本地冻结稿，审查其符号和函数空间。它们均未证明 CERT 的严格正号。群角色备选也是待证明候选；没有通过本包给其正确接受。

## 不作为新承重前提的材料

C153 的定性 H(d) 只作全局状态背景，未用于选择 B0 或其认证误差。C155 的旋转条带不自动控制新 star 算子的主值项。C156 的 FT.19 全壁中心级数有严格几何条件，不作为本轮直接光滑输出核的默认前提。

没有使用非原始综述、搜索摘要、未见全文定理或概率 almost-sure 结论来排除某个固定原障碍物对。局部数值近零和一般位置谱结论也不作承重假设。
