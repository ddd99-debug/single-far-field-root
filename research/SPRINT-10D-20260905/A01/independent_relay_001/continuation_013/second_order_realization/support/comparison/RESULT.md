# continuation_013：形状路线旧材料精确比较

项目终端判词：**CHECKPOINT**。本轮层级：**AUDIT_FINDING_ONLY**，限定旧材料分析比较。

结论：已读的旧包没有解决固定系数一平面波下的完整非线性额外零边界问题。它们已经给出真正的无限维一阶构造、特定方向的一阶阻碍、可见接触刚性和同一等数据对的隐藏外部分支隔离；这些结论的对象与量词不同，不能相互替换。下文给出各自可用范围、完整依赖核对及发现的旧措辞问题。

遵照 root 的收窄指令，本轮没有开发新的形状导数或薄层唯一性证明，没有启动新数值研究、native、B、Goal、Git、发布、安装或其他 agent。此前仅在进度中提出扩展计划，收窄后撤回；未形成新定理或新证明稿。M8/M11 未在本轮读取，其是否另有更强结论由 root 已完成的比较负责。

## 1. 实际覆盖与可追溯性

先列实际文件，再保存独立读取字节。34 个旧包顶层文件捕获于私有 `.runtime/c013_shape_prior_comparison/snapshot_01`，包括下列完整材料；另将完整 M61 依赖和两篇主来源 PDF/文本复制至同一私有运行根的 `dependencies/`。逐文件 SHA、字节数及时间见本目录 `SOURCE_MANIFEST.json`；原始快照未改动。不是原子源树冻结。

完整阅读并分析：

| 旧目录 | 正文和依赖覆盖 |
|---|---|
| continuation_006/shape_incidence_continuation | STATEMENT；RADIAL_FIRST_ORDER_OBSTRUCTION 的 V1、V2 及精确差异；COMPLEX_L1_FIRST_ORDER_CONSTRUCTION 全文；FAR_FIELD_TOPOLOGY_ADDENDUM 全文；HIGHER_ORDER_ASYMPTOTIC_NOTE 全文；certify_complex_dipole.py 全部；complex_dipole_certificate.json 的根区间及两个 64 行逆范数记录；原 replay 源码和记录；SOURCE_AUDIT、SOURCE_ACCESS_SUPPLEMENT |
| continuation_011/hidden_overlap/uniform_physical_collar | STATEMENT、PROOF 全文；包括 PROOF 中完整嵌入的 M61；单独依赖副本的字节一致性 |
| continuation_010/visible_contact | STATEMENT 全文；PROOF 通过上述完整嵌入正文逐段读取，并核对其与单独依赖实际 SHA 相同；覆盖 Lemmas 1–7、精确反模型及终端 theorem |
| Kirsch 1993 主来源 | 完整 printed pp.82–88：Theorem 2.1 的定义、三维固定域证明、拓扑备注和 Lemma 2.2；另外实际渲染检查 pp.83、88，排除 OCR 对条件的误读 |
| Kenig–Zhao 2102.07281v1 | 完整 printed pp.10–18：Section 3 全部假设、Proposition 3.10 及其 Rellich 恒等式证明、Corollary 3.28 与 (3.31)；核对 M61 使用的具体特例 |

未重跑旧 Arb 证书。本轮独立工作是完整静态源码/输出和数学依赖审查，不能称为新的 Arb 运行或 native 复核。旧 replay 记录了 exit 0 和字节相等，但其 PASS 标签未替代本轮数学审查。NumPy 探索程序不在定理依赖链中，未审查其数值算法。第三方全文、提取文本与页图均只留私有运行目录；本目录只含原创比较、元数据和依赖图。

关键捕获 SHA-256：

| 文件 | SHA-256 |
|---|---|
| c006 STATEMENT.md | `2d5c72b4af9d7f66dc795878d8c0dcf57f17b6654c86d0474e77be87af5e66b5` |
| c006 RADIAL V1 | `fff28175dc093a5664b6c971a3d2112687037fe5fd0af04f2ac0c970f0b20730` |
| c006 RADIAL V2 | `e9d71c26e7075cbf5a65df933366bd1b795689086f99c38f0b95f8641a314091` |
| c006 COMPLEX_L1 proof | `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11` |
| c006 far-field topology addendum | `ec36c0ffb4d012f474f4e50b2a11e23ba972ece88c4361cc508d09a2f6143545` |
| c006 higher-order note | `ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3` |
| c006 certificate source / output | `43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00` / `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436` |
| c011 STATEMENT / PROOF | `6c9289add177e2bb25a90b46d3d8cc86d9381acb092961393dfea0b65ffd6a07` / `77e8257f2e09a07bfbce780d12aeac1f230b77147c2c7163fc15a192962607d2` |
| c010 PROOF = c011 单独 M61 dependency | `98601b88ab2b6960d97b5828d7e5b912dd39a81f123d658cd11d59d026103bb3` |

## 2. 最重要的对象比较

| 问题 | 旧材料实际覆盖 | 未覆盖的加强 |
|---|---|---|
| 固定入射的单障碍形状导数 | Kirsch Theorem 2.1 给出 outgoing 导数，边界值为 −(a·ν)∂νU。其证明中的零核论证在纯法向变量中可用 | 不是任意向量变量的注入性；不提供有界逆、满射性或完整非线性逆函数定理 |
| 两障碍联合变化 | c006 在两个不同的嵌套球基点，同时改变 incidence 和两边界，求导数远场相等 | 不能称为固定 plane 下的形状分支；也不是某个单障碍导数为零 |
| 固定物理场边界近旁额外零图 | M61 Lemma 4 排除一个具有明确无限平坦性和可达开集条件的第二零图；Lemma 5 排除等数据对的可见切触非重合 | 没有声明整个 collar 内无零点、无任意零曲面或无任意分离的闭零边界 |
| c011 uniform collar | 同一等数据对中，所有隐藏共同外部分支 H_all 到 G∞ 的距离均有一个正下界，依赖该 pair | 不存在已证明的 family-uniform 下界；没有隐藏分支上的场相等、gluing 或谱下界 |
| 环域谱控制 | c006 精确证明大角阶不共振：共振只可能满足 l(l+1)<b²（k=1） | 不排除低阶 Dirichlet 共振；不是薄层 λ1>k² 定理 |
| 完整非线性 | 实 standing-wave 路径有小参数精确零面控制；复杂 Herglotz 路径只到一阶 | 没有 ε≠0 的复杂路径精确等远场；没有 ε=1 固定 plane 终点；没有任意原始障碍对唯一性 |

尤其，c006 的球及其小参数形变严格嵌套。因此两外部的交就是较大障碍的外部，**H_all=∅**；c011 的非空隐藏分支结论在这条路线中为空条件。两边界严格分离，M61 的可见接触限制也没有可作用的接触点。不能把这两份结果拼接成对嵌套额外零边界的排除。

## 3. c006：两种一阶结果的完整核对

### 3.1 径向和常相位实角基点

RADIAL V2 §§1–4 的必要与充分线性边界方程都保留了 incident 变化项 w。径向基点 `U_R=e^(−iR)sin(r−R)/r` 在 b=a+nπ 时确实给出相同散射场。实法向速度强制两球上的 `Im(γ^−1(w+V))=0`；逐实球谐取系数后，是 j/y 的两行系统，不能把 Im V 本身当作 outgoing。

环域能量恒等式使所有足够大 l 非共振；非共振行强制 c_lm=−(b_lm−γ² conjugate(b_lm))/2。plane-minus-base 的高阶系数由此产生两个不同方向上的非零 Dirac 远场奇性，而物理 outgoing 场有光滑远场。这条矛盾覆盖无限所有高阶，不依赖有限截断或环域谱单重性。常相位实球谐版本没有除以其角向零点。未发现 V2 的这条证明链有实质缺口。

精确阻碍对象是这个 Herglotz 基点上的指定入射方向，不排除其他方向、驻止的一阶、非可微路径或更远基点。§6 的实 cosine 控制确实是实标量隐函数定理给出的完整零边界和零散射场；入射是 standing wave，不能作为原始 plane 反例。

### 3.2 真正复偶极基点

COMPLEX_L1 proof 的 11 节均已读。入射基点 `j1(r)(θx+iθy)` 为复 Herglotz，两个半径是 j1 的不同零。实速度要求的完整边界条件由 m=0、m=2 两扇区耦合实现，不能套用径向实相位的两行系统。

核对要点：

1. Q_l 的 Legendre 展开符号、首项和低阶尾正确；两球条件给出的矩阵交换式 (3.6) 正确保留共轭。
2. 尾和 S_j 的三对角化中，`L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j)` 正确；后续 L_j→0 回收 j=0、1 行，没有删除极点或低阶兼容。
3. 正 Hankel 模方式给出所有阶的上下界；j_l 的积分界、e_j 下界、δ_j/e_j 的 15/40 常数和 tail row 的 `30jH*_(j−2)` 均与其推导方向一致。
4. 768-bit Arb 源码对真根完整区间组装两个 64×64 Acb 矩阵并调用球矩阵逆；保存的 128 行范数包围均远低于 1000。无限 tail 行和两条 finite-to-tail 边被同时控制，因此 H0 的有限逆确实通过 ℓ∞ Neumann 估计连接到完整 H，不能仅看有限 inverse 的标签。
5. 有界逆先给 S∈ℓ∞，逐 tail 行再给超几何衰减；这支持 BY、X、Y 的所有角导数和 outgoing 球外解。没有不合法地交换无穷和与远场渐近。
6. 极点用全球 Cartesian 恒等式 `Wp=2Ψ Re(ΨK)` 处理，速度 `−2Re(ΨK)/κ` 在极点也光滑并为零，未除以 Ψ 掩盖条件。
7. 物理导数是 `W=plane+V−U0`。topology addendum 在固定包围球上由 H¹ 收敛、DtN 和光滑方向核导出每个固定 C^m 范数下 o(|ε|)，没有宣称各 m 的常数统一。

这是一条完整的一阶可解性论证；本轮静态审查未发现其中实质缺口。**其可逆 H 是特殊基点、特殊扇区的一阶系数算子，不是原始完整非线性等远场映射的可逆导数。** 两边界分别有非零导数响应，要求的是它们相等，不是每个响应为零。

### 3.3 已有二阶研究信息的限度

HIGHER_ORDER_ASYMPTOTIC_NOTE 给出实际一阶 Y_j 的非零高阶渐近和真实二次 load 的 (3)–(5) 分解。已核对常数、相位、azimuth 扇区和 additive/interpolation 路径之差。正文自己明确未证明两半径二次组合的非零下界，不能从产品上界或一阶非零渐近推出不存在抵消。

该 note 关于“root 的 m=1 resonant compatibility 是守恒 flux”的末尾提醒没有在此文件附完整 flux 证明。本轮未追读其外部历史依赖，不将此提醒升级成已经独立复核的额外定理；它也不是 Theorem C 一阶证明的必要前提。

## 4. M61 与 c011 collar：完整物理依赖核对

M61 的有限阶边界唯一延拓不是任意光滑边界的解析跨越。它对 Helmholtz 的一个非平凡实分量作四维 harmonic lift，再用边界法坐标。拉回矩阵实、对称、正定，A(0)=I；平直边界上混合切法项为零，所以 Kenig–Zhao 的边界符号项恰为零，系数模量可取 Cr。其频率与 H'/H 关系给出多项式下界，排除无限阶消失。已在主来源 Section 3 全文核对这些实例化条件，没有把文中一般 Dini 结论套到错误边界条件。[Kenig–Zhao v1, Proposition 3.10 and Corollary 3.28](https://arxiv.org/pdf/2102.07281v1)

随后 M61 的链逐项成立于所写范围：

- 仅沿 G∞ 序列取得所有一侧边界 jets 相等；没有声称隐藏外部内场相等。
- 切触时 formal power series 的整环消去和非零首阶法向多项式，排除有限阶图形分离，不要求 Taylor 级数收敛。
- 对单一 infinitely-flat 第二图，只有在开放可达投影上有完整零迹时，逐阶微分才迫使 Cauchy jets 全零。这个可达性是假设链的组成部分。
- 同向切触用上方共同外部局部连通性；反向切触专门用 G∞ 可达 gap 的投影。两者都没有把 trapped component 擅自接到 G∞。
- 有理横切角由首阶谐和多项式的反射/旋转有限频率推得；同向可见切触的整边界分量重合由 open-and-closed 推得。精确有理角和两层 j1 零球反模型的 Helmholtz 计算也已检查；这些反模型没有原始 plane+outgoing 的物理归一化。

c011 的几何 Lemma 2.1 在每个可见边界点分三种局部连通模型：单边界 half-box、横切 quadrant、同向切触上方 max-graph。反向切触由 M61 排除。对紧的 ∂G∞ 取有限覆盖，才得到这个 pair 的统一 collar。该证明没有假设隐藏分支数有限，未发现实质缺口。

这里的“uniform”只统一**固定 pair 内的所有 hidden components**。它不统一随形状改变的一族 pair，更不直接给固定单场 U 的一个无零 collar；定理的集合是 H_all 和 G∞，不是 U 的零集。

## 5. 固定 plane 注入性：可用旧步骤与原文陷阱

Kirsch 的 fixed-incidence Theorem 2.1 及其 fixed-domain 证明确实覆盖 c006 所用三维 C² 形状导数。Herglotz 与 incident 变化是 c006 明示的线性推广；不是 Kirsch 的非线性延续定理。[Kirsch 1993, Theorem 2.1, pp.83–87](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)

printed p.88 的 Lemma 2.2 字面表述带有 a·ν 只有有限零点的条件，却把 F' 称为某个向量场集合上的 one-to-one。这个字面说法不能当作任意向量形变注入性引用：即使在球上，a=ν 与 b=ν+T（T 为非零光滑切向场）均有法向分量恒为 1，导数公式仍给 F'[a]=F'[b]。这是该来源表述的切向不可辨识问题；其证明实际使用的是零远场推出 **a·ν=0** 的步骤。c006 的 SOURCE_ACCESS_SUPPLEMENT 明确不借用 Lemma 2.2，因此这一问题不破坏 c006 的 Theorem C。

限制为纯法向变量时，上述旧证明中的步骤可直接读取为法向零核结论；不要写成新发现，也不要将其当成有界逆或非线性全局注入。旧步骤只用 ∂νU 不能在任何边界开片恒零，**没有证明 ∂νU 处处不为零或存在正的全边界下界**。在零导数的特殊边界点，不能直接用一个全局非退化隐函数定理跳过它们。

本节没有另行发展新的 shape derivative 定理；它只界定已经读取的来源证明可以支持的内容，并指出其字面表述必须收窄。

## 6. 谱和薄层问题：哪些没有在旧包出现

RADIAL V2 的环域能量等式只将可能共振阶限制到有限集合。它不排除 k² 是该环域的 Dirichlet 特征值。事实上旧基点主动使用了共振：径向两球间存在 l=0 零边界模态；复偶极两零球间存在 l=1 的三个独立实球谐模态。这是旧明确公式的直接内容，不是新数值测试。

在本次限定材料中，没有一个完整定理声称“固定物理场附近所有完整额外闭零曲面被统一 collar 排除”，也没有给出“某个明确几何薄层的第一 Dirichlet 特征值严格大于 k²”的定理。不能把有限高阶排除、边界有限消失阶、pair-dependent collar 或线性化注入性改名为这些结论。此处只是标记旧包覆盖空白，不判断 root 已读的 M8/M11 或当前原生主研究是否另外闭合它们。

## 7. 已发现的旧问题及处理要求

1. **径向 V1 的范围句过宽，V2 已修正。** V1 §5 称 §§3–4 全部原样适用于任意 γ；但其中 L² parity weights |sin a|、|cos a| 只属于 γ=e^(−ia)。V2 改为 γ=e^(−iα) 时用 |sin α|、|cos α|，并明确独立的 Dirac 证明适用。Theorem R' 本身没有被反驳。c006 STATEMENT 仍指向 V1 文件名；后续引用应绑定 V2 或同时携带已保存差异，不假装 V1 原字节就是修正文。
2. **Kirsch Lemma 2.2 的一般向量 one-to-one 表述不可直接引用。** 见上一节明确切向例子。应引用 Theorem 2.1 的导数公式及 p.88 证明实际得到的法向零核步骤，不引用错误的任意向量注入性或未提供的 bounded inverse。
3. **量词/对象误读风险。** c006 incidence 变化、c011 pair 依赖、M61 visibility 条件都写得明确；将它们移除会改变原定理。本轮没有发现这些限定定理本身的相应错误。
4. **证据等级。** 没有本轮新的 Arb run 或 native 结果；不能将本报告用作某个未知后续版本的证书。高阶 note 的未附 flux 依赖仍单独标为未覆盖。

## 8. 交给同一原生主研究的精确接口

在 root 选择的安全会话边界，可传递本目录的 `NEXT_NATIVE_BRIEF.md`。对新的拟议证明，旧结果要求至少分清：固定 U 寻第二完整零边界、固定 plane 但随 D 改变 U_D、同时改变 incidence 的 Herglotz 延续，三者是不同问题。

若新的论证只复得法向导数零核，旧来源已支持该层，仍需它自己指出何种**非线性**信息处理分离的第二完整复零边界。若论证只复得 pair collar，它对严格嵌套候选仍为空条件。若论证使用薄层谱排除，必须由该论证自己给出实际几何区域、完整零迹/能量空间与排除 k² 的界；本轮不代写该证明。

原问题唯一首个开放箭头仍为：对原允许的固定系数一平面波物理问题，排除或精确实现非空有界完整复 Dirichlet discrepancy region。旧包提供的局部限制尚不处理所有正距离分离或允许有理角接触的候选。
