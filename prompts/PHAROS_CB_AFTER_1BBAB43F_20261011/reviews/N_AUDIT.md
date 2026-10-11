# N 专项审读：接受命题、解析公因子与实际源余项

Status: EXPOSED MATHEMATICAL REVIEW / NEW DERIVATION CANDIDATE.
本审读读过作者稿和现有接受稿，不能算新的盲审、原生 fact 或全局唯一性证明。
没有操作本地 Pharos、Goal、预算或 GitHub 分支。
研究方向仍是证明一般唯一性；下面的代数测试只界定证明义务，不开启物理反例构造。

## 1. 本次实际读取与判断

实际全文读取：
- commit 1bbab43fdde5399998db2e784903b730a7a69aa9，
  research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/
  ACCEPTED_STATEMENT.md、ACCEPTED_PROOF.md、DEPENDENCIES.md。
- commit 0d7544b4beeba543eea292bae602392ab37bdf4e，
  research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/math-main/
  OPERATOR_N_ALL_JET_SOURCE_CRITERION.md、MAIN_09_ANALYTIC_MULTIPLIER_RANGE.md。
- 本地已固定旧源 C055 的 S.md 全文及 P.md §§1–6（工具同时返回后续段落）；
  C015/M90 的固定远场形状导数 §8；C023 的完整陈述。
  C054 的 open-fluid 源控制与 boundary-control 的区分，使用这次 accepted proof
  对实际对象的明确重建，不称重新审遍 C054 全文。

另实际打开 TIFR 原始 Malgrange 1966 PDF，读取：
- Chapter III Corollary 3.6，解析与形式除法的存在唯一性，
  印刷边码 p37、PDF zero-based page44（页脚39）；
- Chapter III Corollary 3.7 与 Theorem 3.9，Weierstrass 因子和实解析芽环的唯一分解，
  印刷边码 p38、PDF page45（页脚40），并读后续 Lemma3.10 证明；
- Chapter VI Theorem1.1' 及其后向 Theorem1.2 的归约，
  印刷边码 p82、PDF page91（页脚86）。
原文可见 prime 被文本提取为额外1，Theorem1.1' 的 φ/ψ 展示笔误也确实存在。
没有把 VI 定理全证明称为本次独立重证。

总体判断：没有在当前 accepted N 命题的核心推导中找到推翻该限定命题的错误。
全阶 jet 稿也给出了正确的条件性局部判据，但它尚未证明实际 Ah=0 强迫判据成立。
其下一步应利用真实迹已经解析这一额外条件，把无限 jet 目录压缩为
解析公因子的有限组余项函数；这些余项仍须作为完整函数恒等为零。

## 2. 接受的 m−1 维数界为什么成立，为什么还不排除 N

记完整实壳特征空间 E_R 的维数为 m，E_C=E_R+iE_R。
全 B* 非辐射核和

  E_B={e∈E_C: Re(q q_e)=0 on Γ_-，Re(r r_e)=0 on Γ_+}

之间的对应是 e=Z_λ|Ω，λ=conj(r_e)。

跳跃号数、共轭位置与空间如下：
Z_λ 的源是 −conj(λ)δ_Γ+；若它外部为零，外减壳的法向跳跃
等于 −r_e=−conj(λ)。所以 r_e=conj(λ)，两个实伴随方程确实变成 E_B 的条件。
这一步不除以 r，因而没有删掉 r 的零点，也没有把一般分布乘子冒充有限能量场。
L2 密度给 H1_loc 单层场；非辐射后壳内特征场的光滑性才进一步给 λ 光滑。

E_B∩iE_B={0}：两组外壁实条件合起来给 r r_e=0；r≠0 在稠密开集成立，
故光滑 r_e 全壁为零，再由零 Cauchy 延拓给 e=0。
因此 dim_R E_B≤m，且若等号成立，任一实基 e_1,…,e_m 是 E_C 的复基。

等号情形中，完整实壳空间的共轭用一个固定复矩阵 C 表示。
在 r≠0 的连通小壁片写

  r_(e_j)=i conj(r) f_j，f_j real analytic/smooth。

强制物理模 −i conj(U)∈E_B 保证向量 f=(f_j) 处处不全为零。
共轭基变换遂给

  C^T f=−(r/conj(r)) f。

所以连续函数 −r/conj(r) 在每一点都是同一有限矩阵的特征值，必在该连通壁片恒定。
这将使 r 局部恒相。原单位平面波却排除任何非零壁片恒相：
适当实相位分量的 U 同时有零 Dirichlet 与 Neumann 数据，
Cauchy 延拓会使该实场在整个连通外域为零，矛盾其无穷远正弦/余弦入射。
于是严格得到 dim_R E_B≤m−1。E_U 同理，用强制模 conj(U)。

这不是“把全部相容入射像当作共轭不变”的旧错误：
共轭作用在完整 E_C，等号假设才把 E_B 的实基提升为其复基。

仍未支付：
- 任意 B*λ=0 是否使其辐射能量为零；
- 即使全部非辐射，有限余维的值域闭包仍不是原同数据对排除；
- m=2 的条件性一维分类不提供 m=2 的普遍前提；
- 共同平移/轴向旋转改变共同远场，它们不是 C015 的固定远场核。

因此当前接受结果可以作为真实基础保留，却不能作为唯一性完成的标志。

## 3. 原 all-jet 判据检查

原稿 M_(p,N) 是实线性乘法映射，实余核没有丢掉复数的两个实分量。
每一截断可解推出相容的形式商，其关键不是任意选取互不相容的商：
令 a=Re r 的首非零阶数为 e，乘以首齐次项 a_e 的单射性逐阶唯一确定商的低次项。
高阶可解截断必和低阶已经确定的项一致，这一步成立。

Malgrange VI1.1' 的全点条件也用对了。
先由所有点形式可除取得 Re w=a c 的实光滑商，再用零阶条件和 a≠0 的稠密性恢复
Im w=(Im r)c，局部商唯一而可拼接。闭 Frechet 模和在兼容域上的平滑有界商亦成立：
V:L2(Γ_-)→C∞(Γ_+) 由正壁间隙得到，乘法逆的连续性只在既有兼容子空间成立。

但原稿实际拥有更强的输入：r 与 Vh 均解析。
因而局部判据可以用下一节的解析除法替代 VI1.1'，并大幅缩小真正的退化类。
VI1.1' 仍是“任意光滑靶函数下整个乘法像闭合”原论证的有效来源；
不是说全部光滑拓扑结论无需该定理。

## 4. 新的可立即核对引理：原始相位部分与共同实因子

固定 Γ_+ 的解析壁图，令 O=R{s,t} 为点 p 的实解析芽环。
写

  r=a+ib，w=u+iv，
  ρ=gcd(a,b)，a=ρ a0，b=ρ b0，gcd(a0,b0)=1。

ρ 只定义到解析单位；所有下述理想、可除性和最终匹配结论不依赖该选择。
a、b 都是非零芽：任一固定实相位分量若在壁片法向迹恒零，会与实际入射矛盾。
Malgrange III3.9 给 O 唯一分解，故上述 gcd 有意义。

### 4.1 相位约束的完整解析解

Ah=0 等价于 a v−b u=0。因为 O 是整环，约掉 ρ 后有

  a0 v=b0 u。

a0 与 b0 互素，所以 Euclid 引理给 a0|u，写 u=a0 c。
再代回并在整环中约去 a0，得 v=b0 c。于是

  w=(a0+i b0)c，c∈O real analytic。                    (N-P)

商 c 唯一。没有把 gcd=1 误写成存在解析 α,β 使 αa0+βb0=1；
在两变量局部环中，互素并不保证生成单位理想。论证只使用唯一分解的整除性。

### 4.2 平滑商自动解析

若已经有任意实光滑 g 满足 w=r g，则 c=ρ g。
对非零解析 ρ 作一个使其在 t 方向正则的实线性坐标选择，
使用 III3.6 的解析除法：

  c=ρ Q+R，R∈R{s}[t]，deg_t R<ord_t ρ(0,t)。

同一个定理也给形式除法的唯一性。
Taylor(c)=Taylor(ρ)Taylor(g)，故这个解析除法的形式余项必须为零。
解析 R 的 Taylor 系列为零意味着 R=0。因此 c=ρ Q，而在 ρ≠0 的稠密开集 g=Q，
连续性给 g=Q 处处。商实际是解析的。

由此得到精确等价：

  Ah=0 且 Vh 可被 r 实光滑整除
  ⇔ Ah=0 且 c_h∈(ρ)⊂O
  ⇔ Ah=0 且 Vh 可被 r 实解析整除。                  (N-D)

这里 g 的符号按 B(h,g)=0 取 g=−c_h/ρ。

### 4.3 这支付了哪一类旧缺口

若 gcd(Re r,Im r) 是单位，则 Ah=0 已足够给解析匹配，不需要横截零点。
例如 a=s²、b=t³ 的 Jacobian 在原点秩为零，但它们互素；
任何解析相位相容 w 仍必须为 r 的解析实倍数。
此例只是该局部代数引理的范围说明，不声称它是实际物理迹。

真正未支付的是非单位公共实解析因子 ρ。
不能默认实际 ρ 为单位，也不能把 a、b 都非零或不恒相当作互素。
例如 r=ρ(1+it) 并不恒相，却仍带公共实因子。

这个引理比继续把全部 Jacobian 退化零点都列作未知更精确，适合作为范围明确的中间结果核验。

## 5. 把实际源条件写成有限组解析余项函数

以下给出可执行的源算子，而不是仅将 (N-D) 换一种语言。

可选择同一 t 方向，使非单位的 a0、ρ 同时正则：
只须避开有限个首齐次多项式的零方向。若其中一个为单位，按零次多项式处理。
固定足够小图和适当嵌套复圆盘，作 Weierstrass 分解

  a0=e0 P0，ρ=eρ Pρ，

其中 e0,eρ 为非消失解析单位，P0、Pρ 为 t 的首一特殊多项式，
d=deg_t Pρ。保留所有真实几何系数；不把它们替换成常数模型。

### 5.1 有界且线性的除法算子

若 P(s,z) 的全部近零根位于 |z|<R 且边界上非零，对在该圆盘全纯的 f 定义

  Q_P f(s,t)=1/(2πi)∮_|z|=R f(s,z)/[P(s,z)(z−t)] dz，

  R_P f(s,t)=1/(2πi)∮_|z|=R
       f(s,z)[P(s,z)−P(s,t)]/[P(s,z)(z−t)] dz。

Cauchy 公式直接给 f=P Q_P f+R_P f。
第二个表达式是 t 的次数小于 deg P 的多项式，系数关于 s 解析。
这些算子在固定较小复域上有界；其常数由边界上 |P| 的正下界、
圆盘距离以及固定解析单位控制。源函数为实解析时余项、商也实解析，
也可由解析除法唯一性和共轭对称性验证。

设 u_h=Re Vh。对 h∈ker A，(N-P) 已知 u_h=a0 c_h=e0P0 c_h，
因而

  c_h=e0^(-1) Q_(P0) u_h。                            (N-Q)

P0=1 时 Q_(P0)=Id，公式照常成立。
第一轮除法与第二轮可使用嵌套半径，保证第二轮所需的全纯邻域在第一轮商的定义域内。

### 5.2 完整内壁 Green 源进入余项

在实图上定义

  F_y(s,t)=Re[q(y)P(x(s,t),y)]，y∈Γ_-，

再取其关于 (s,t) 的全纯复化。这里的 Re 在实变量层面完成；
复化后不能把它误写为对复变量取非全纯实部。
正壁间隙、实际解析图和 Green 核在流体变量中的解析性，
在足够小固定复域上给关于完整紧内壁 y 的一致界。
内壁本身不必解析，y 仍是原完整光滑实壁变量。

由实际源公式

  u_h(s,t)=−∫_(Γ_-) h(y) F_y(s,t) dS_y。

令

  C_y=e0^(-1) Q_(P0) F_y，
  R_(Pρ) C_y(s,t)=Σ_(j=0)^(d−1) K_j(s,y)t^j。

核 K_j 关于 s 实解析、关于 y 光滑，保留 q(y) 和完整 P(x,y)。
因为是固定有界轮廓算子且 y 积分绝对受控，可以和完整源积分交换。由 (N-Q) 得

  R_(Pρ)c_h(s,t)
      =−Σ_(j=0)^(d−1) t^j ∫_(Γ_-) h(y)K_j(s,y)dS_y。   (N-R)

故在该图，实际 h∈ker A 可以光滑匹配的充要条件是

  ∫_(Γ_-) h(y)K_j(s,y)dS_y=0
  对 j=0,…,d−1 及整个小实 s 区间成立。                 (N-M)

这是一组有限条“一变量解析函数恒等式”，不是有限个数值标量条件。
等价地，可在一个 s0 处检验每个 j 的全部 s 导数。
不能用有限采样、有限阶导数或残差小替代恒等零。
ρ 为单位时 d=0，条件为空，正好恢复自动可除的情形。
覆盖紧外壁可取有限图；每个图仍须保持对应解析域和完整余项函数。

(N-M) 比逐点逐阶新建余核矩阵更适合真正求解：
下一次作者推导应固定实际公因子，算出最早非平凡 Pρ 与 K_j，
再研究完整 Green 结构为何会让它们在 ker A 上消失。

## 6. 能从实际物理基础立刻得到的检验，以及它们的限度

### 6.1 已有几何方向必须全部通过余项条件

共同平移 h_b=b·ν_- 的实际响应在外壁为 −r(b·ν_+)。
轴向旋转同样给 w_h=−r((Kx)·ν_+)。
因为 Γ_+ 解析，其法向量和这些外壁速度解析，故对应

  c_h=−ρ(b·ν_+)；
  c_h=−ρ((Kx)·ν_+)。

它们的全部余项为零。对每一个 (N-M) 的核，必有

  ∫_(Γ_-) (b·ν_-)K_j(s,y)dS_y=0，

以及轴向旋转版本。这个完整向量检验可直接核对新 kernel 的符号与背景项。
它不证明所有 h∈ker A 都通过，也不删掉这些方向。

### 6.2 两个完整壳配对仍不支付局部公因子

Green 对 U 与 conj(U) 分别给

  ∫_(Γ_+) r Vh=−∫_(Γ_-) h q²，
  ∫_(Γ_+) conj(r)Vh=−∫_(Γ_-) h|q|²∈R。

第一式也与 accepted backward far-field 公式校准。
这些是全壁积分约束。对局部表达 r=ρr0、Vh=r0 c_h，
它们不会自行推出 c_h 带每个局部因子 ρ；不应再把一个全局标量守恒式
解释为所有解析余项同时消失。

### 6.3 所有高阶壁 jet 由 PDE 可恢复，但没有自动的相位除法

给定解析墙和任意解析正常迹 r，非特征 Cauchy 问题局部决定解析 Helmholtz 场。
因此仅仅“PDE 是解析的且 U=0”不能作为公因子排除的证明；
须额外使用实际指定平面波、完整内壁控制以及出射条件。
这说明新全局信息必须出现在哪里，不构造新的物理目标反例。

## 7. 第一项真正未证明任务及建议的原轮次执行方式

建议先把 §§4–5 整理成精确范围的候选命题并核验。
这是支付现有全部原始零点类、替代冗长 jet 目录的中间进展，不是新一般唯一性桥。

随后保留两条具体证明任务，避免形成没有消费者的无限任务队列：

N-local:
在实际非单位 ρ 的图上，利用完整 Green 双壁问题证明 (N-M) 对 h∈ker A 恒成立。
必须直接控制这些实际余项函数，或给出足够强、已证明的全局物理条件使它们消失。
仅写
  K_j(s,·) ∈ closure(range A*)
是标准 Hilbert 对偶下的等价重述（还须说明域与拓扑），不是新估计。
不以建立这条形式等价替代实际控制。

N-global:
明确当前原对排除所需的新必要条件。现有非辐射核维数上界、常数模式、
边界秩和局部 lifting 均能与一个孤立同数据原对共存。
如果继续辐射伴随问题，真正未控制的是

  k||Z_λ^∞||²/(16π²)=Im∫_(Γ_+) λ Z_λ

在 B*λ=0 下能否必为零。
即使证明为零，输出还需承认这只支付余维问题，不直接成为唯一性消费者。
不要重复 C015 的固定远场导数单射；不要从 C023 的有限纤维推出同数据路径；
不要把 C054 的开流体源相位延拓直接搬到一张壁面。

在没有新原对必要条件时，继续正向发现该条件，但如实说明 N 尚未产生全局桥；
不能因局部工具丰富就把一般 N 的关闭距离表述为“只剩 jet 技术”。

## 8. 引用链接

接受陈述：
https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/ACCEPTED_STATEMENT.md

接受证明：
https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/ACCEPTED_PROOF.md

全 jet 原稿：
https://github.com/ddd99-debug/single-far-field-root/blob/0d7544b4beeba543eea292bae602392ab37bdf4e/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/math-main/OPERATOR_N_ALL_JET_SOURCE_CRITERION.md

Malgrange 原始出版物：
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf

旧 C055：
https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_055/phase045/native_phase_045/P.md

旧 C015：
https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/proof.md

旧 C023：
https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/S.md

