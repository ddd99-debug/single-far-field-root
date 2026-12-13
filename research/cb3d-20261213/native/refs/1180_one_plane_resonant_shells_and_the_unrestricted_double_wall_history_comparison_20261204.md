# 共振薄壳与三维单远场原题的历史对照

香港时间 2026 年 12 月 4 日。三维 CB 原题保持开放。给定 \(k>0\) 和 \(d\in S^2\)，每次实验只有系数为一的 \(e^{ikd\cdot x}\) 和其完整复远场。每个原题候选的材料、整张光滑单侧嵌入边界和自身外域均连通。候选体的亏格没有限制，两体共同流体可以含有有界分支。

## 本次查到并实际使用的旧证明

本地裸仓库 trees.git 的 192 个分支头与 192 个远端分支头再次逐项比对，相异项为零。main 的提交为 dfe8aca4e31a26fcec01e2a7ee17e499f373e384。历史索引覆盖 1,019 个可达提交和 45,886 个文本对象。索引另配超大原始记录和分节检索。下表列出本次回到数学正文核对的部分。归档覆盖数只用于说明检索范围。[累计原件阅读记录](./reading-ledger.md) · [上轮证明及回执](./original-cb-history-and-proof-status-20261204.md)

| 原有结果 | 与本次研究的关系 |
| --- | --- |
| M13，Git 对象 256c516bce5d15af3434f1d5926d0f954a733d3b | 利用双孔驱动的极限场，排除固定内部紧集中的有界零边界区。收缩观察到腔内紧集时，不能由此判断非零分支能否穿过孔口通向无穷远。 |
| M16、M22，Git 对象 0d194de6fea24fd8b950d33732f991fe2cf3a9c8、44fc2b3af80cd2785701a842955da3382b26a675 | 第二个 \(j_1\) 零点附近的双孔和失谐已被研究。M16 的径向线段排除了指定薄环中的闭零壁。本次径向共振证明固定 \(kR=n\pi\)，需处理每一张内部零球面、穿过孔口的中间尺度和外侧非零分支。 |
| C139，Git 对象 fa0f19f0edd7bb0c12aa9c95128b6c926b7b0b87；C142，Git 对象 c466ae4eac3653b03fb737d5d8f8d77c54ec2354 | 实心球外的物理复零集局部维数至多为一，因此球外的非零集合道路连通。证明在穿出小孔后直接调用该结论。 |
| [一般硬屏及其光滑逼近](./arbitrary-hard-carriers-and-generic-thin-obstacle-uniqueness.md) | 已知一个零体积屏的真实非零集连通，即可用厚度、法向覆盖、能量空间收敛和有界节域体积下界传给三维实体。此前的一般定理在每个方向保留有限个例外频率。 |
| [真实壳层二重特征值与固定球的近相等](./fixed-sphere-resonant-asymmetric-interior-near-equality.md)；[一个小孔的固定相位与散射核](./2026-12-03-a-single-shrinking-hard-port-realizes-every-rank-one-phase-at-the-prescribed-plane.md) | 完全相同的壳层谱参数可以伴随不同的真实远场。旧的单孔反馈构造可实现给定共振相位，不能用作两个实体在指定入射下精确相等的证据。 |
| C135，原题参考 14；C095/J10 的混合入射；原题参考 15 与 24 | C135 证明内外壁真实法向导数产生指定自由单层势与嵌套匹配等价。J10 保留额外的光滑入射分量，纯平面波在其小参数分支上有正的远场差下界。C101 和 C116 还分别记录了有限内壁控制、重启时解析宽度损失等问题。 |
| C023；Pharos e069ec44db95bf21，原题参考 27 | 不同候选精确匹配只可能严格嵌套或在无界共同流体的边界上横截相交。在后一情形，每个物体的自身外域内应保留全部私有腔室，包含其中的隐藏共同流体。 |

关于公开文献，AIM 问题 054 的原始条目明确固定频率和入射方向，记载了 2026 年 9 月的开放状态。Liimatainen、Lin 与 Ola 研究二维有界域，对每一对不同配置构造能够区分它们的边界数据。Diao、Liu 与 Tao 的单远场工作使用多面体外露平面片。以上两篇论文的量词和几何条件均未覆盖本题的三维任意光滑体。[AIM 原始条目](https://github.com/MColbrook/AIM/blob/a153f469ee0ea64e876b2ad97c79d252c19a3e22/problems/054-single-wave-obstacle.md) · [二维原文](https://arxiv.org/abs/2610.12206) · [多面体原文](https://arxiv.org/abs/2604.12835)

## 新证明对反例路线的约束

在严格嵌套的候选体间给外壁开若干小孔，保持真实内体和原频率。设壳层特征值重数为 \(m\)，\(Q\) 为壳层全部模态的外法向导数在各孔中心的取值矩阵。原外壁在指定平面波下的真实法向导数取值组成 \(G_d\)。三阶远场差测量的是 \(G_d\) 对 \(Q\) 列空间的加权投影残差。恰好 \(m\) 个满秩孔会使这一阶对所有方向消失。若原始两体确有差异，保留这 \(m\) 个位置并另选一处就可检出。对真正的原题匹配，因原物理场在整张外壁上为零，任何这种未闭合外屏都会给出完全相等的远场。[证明](./several-shrinking-windows-at-the-exact-shell-eigenfrequency-detect-the-original-plane.md) · [原生独立核验](./finite-window-exact-resonance-detects-the-true-two-wall-plane-review-01/binding.json)

若选择孔径使主阶分裂为单根，则开放腔的实际共振实部在 \(k^2\) 附近发生三阶位移，虚部在六阶为负。对假定的原题嵌套匹配，同一入射方向在至少一个失谐分支上有非零的阶一远场响应。单孔的另一个读数通过已知背景远场消除交叉辐射项，可读出真实法向导数与壳层模态首次失配的切向阶数。原题只给一个频率，小孔或失谐都属于对已给候选的附加正问题检验。[共振证明](./frequency-splitting-and-unavoidable-radiation-of-an-exact-pure-plane-shell.md) · [共振核验](./spectral-poles-linewidth-and-prescribed-plane-matched-shell-review-01/binding.json) · [单孔证明](./one-shrinking-opening-reads-the-order-of-contact-of-the-true-shell-conormal.md) · [单孔核验](./one-window-sharp-conormal-jet-order-and-optical-reactive-test-review-01/binding.json)

边界相交时分别处理两侧自身外域及其完整私有腔室。在所有可能成为精确匹配的外露横截构型上，可以选定有限多个孔，使按孔径三次方缩放的两侧辅助远场差之和与原始两体远场差互相控制。所选位置可对所有入射方向共用，且在相等方向附近仍有相对估计。两侧的场只在无界共同外域中由数据确定。[相交证明](./finite-aperture-comparison-on-the-exposed-faces-of-arbitrary-original-matching-candidates.md) · [相交核验](./exposed-hard-aperture-comparison-for-both-original-own-exteriors-review-01/binding.json) · [嵌套的阵列核验](./one-fixed-mask-all-directions-relative-original-far-comparison-review-01/binding.json)

## 原题条件下的实体唯一性

最强的结论允许预先选取球内**任意有限个**正 Dirichlet 特征值，包括角向重数 \(2l+1\) 任意大的层级。一组固定孔位和相对半径同时适用于这些层级和所有入射方向。对非径向层级，离散拟合的主模态只有 \(o(1)\) 的收敛保证，误差可能盖过三阶孔径效应。比较同一角节点两个不同半径处的虚部可以消去这项误差。这给出了跨越角节点的非零线段。再跨越径向零球面并通过孔口，就能证明三维实体的唯一性。频率邻域在孔径固定后取得，不能由有限层级的结论推出整条频段的结论。[完整证明](./one-aperture-array-for-all-selected-spherical-dirichlet-levels-and-every-plane.md) · [原生独立核验](./all-spherical-dirichlet-levels-uniform-one-plane-original-shells-review-01/binding.json)

取 \(R>0\) 和任意有限多个正整数 \(n\)。同一组固定的小孔可使带孔球面在每个 \(k=n\pi/R\) 和每个 \(d\in S^2\) 的真实非零集连通。其内部径向主项随 \(n\) 增大可有任意多张零球面。证明用下一个真实相位的一阶球谐分量，通过每一张零球面，再利用孔口近场及中间尺度估计把内腔连到球外。固定孔后，所有在其足够薄邻域、几乎覆盖整个剩余球面的原题光滑实体，分别由上述每一个单波实验唯一确定。竞争体不受薄度和拓扑限制，结论在各频率的小邻域也成立。[完整证明](./one-plane-uniqueness-for-perforated-spherical-shells-at-arbitrarily-high-radial-resonances.md) · [原生独立核验](./perforated-sphere-all-radial-shells-connected-and-smooth-body-uniqueness-review-01/binding.json)

对预先给定的单一实验，一个小孔就已足够，其中心只须有非零的实心球物理法向导数。证明改用一个谱矛盾。若某些内部节域仍无法沿复总场的非零集通到无穷远，就保留真实流体内这些区域之间的内部零面，在所得开集上取两个正交的实场极限。两者会落到一个单重的 Dirichlet 特征值上。由此得到的光滑实体可选为实解析、拓扑上为球的正厚度薄壳，其体积趋于零，容量趋于 \(4\pi R\)。当 \(kR=n\pi\) 很大时，经典的小容量假设不成立。单孔筛查的三阶远场差在这里也消失，真实场的非零连通性仍能排除所有竞争体。[完整证明](./a-single-opening-at-a-simple-interior-resonance-and-the-two-real-physical-eigenfunctions.md) · [原生独立核验](./one-disk-simple-resonance-fills-hidden-sheets-and-true-one-plane-uniqueness-review-01/binding.json)

## 原题尚缺的环节

对孤立固定的嵌套候选，仍需排除或精确实现 \(S_{\partial D}(\partial_\nu h)=e^{ikd\cdot x}\) 在整个外体内的恒等式，其中 \(h\) 是真实壳层在 \(k^2\) 的 Dirichlet 特征函数。任意候选的壳层可在给定频率有至少两个独立实模态，也无需靠近球面。对相交候选，逐个腔室匹配外露面上的真实法向导数仍是未排除的可能。这两种情形目前均未给出完整的一般唯一性证明或合法精确反例。

原生生成稿另有命题 141 至 146，分别涉及最近点缩放的公共调和因子、局部喷射拟合和解析壁内的测定集。其中解析面上的稠密解析曲线和正容量探针都是测试真实迹的办法。对未知一对实体，完整远场数据本身没有提供这些额外探针的响应。这些生成命题的证明状态以各自实际回执为准。[原题生成稿](./upstream-rethlas/agents/generation/results/cb3d/original/blueprint.md)

本轮使用已有的 Rethlas 原生生成会话和独立书面核验器。生成端提交与其上游相同，核验端与 Horizon 本地提交和各自上游存在差异。Horizon 两个账户的原生检查仍为认证失败。已列出的书面核验和 Lean 形式化分别记录，原题尚无 Lean 证书。[运行记录](./native-round14-runtime.json)

