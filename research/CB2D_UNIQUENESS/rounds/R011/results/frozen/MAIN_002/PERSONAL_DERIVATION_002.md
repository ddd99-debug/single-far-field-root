# R011 MAIN002：互补电流的实际壁交叉项与完整出射图的胞腔零通道

2026-10-19；AUTHOR_RESEARCH；阶段 verdict **CHECKPOINT**。同一 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，problem `cb2d/CB2D-R001-20261016`，activation `CB2D-R011-20261019T112534Z-f3360c5e`；T0=11:25:34Z，HARD_END=17:25:34Z。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra，backend weights UNKNOWN。001 原件不修改。本稿不是 A/B/C 的独立非作者审查，也不把本阶段返回当成本轮结束。

## 1. 同一实际对象与本次承重输入

原固定 k>0、d∈S¹、系数一 p=exp(ik d·x)、两张完整原壁 Γj、两个实际密度 qj、两相及全部核保持不变。假设原合法不同非嵌套同数据对另满足 X0：G1∩G2=E。真实 V 在 O=G1∪G2 上粘合，s=V−p 是同一个实际出射散射场在这个真域的限制。材料交集不被填充成新合法材料。

R001 完整几何和 MAIN001 已付的入口是：Ω 为填充包络，Qj=Gj\cl E 为有限个完整 Lipschitz Jordan 胞腔；X0 下 Q1、Q2 不交，Qj⊂D(3−j)。每个真胞腔 C 上 V∈H¹₀(C)，LV=0，两个真实实相位独立。所有实际光滑边界的正常零点有限，顶点及角保持原范围；不把隐藏接触全改成有限横截。

本次全文读的是最终冻结版本：

* A001：SHA256 `f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131`，32152 bytes，含最后的 X0/谱范围限定。
* B001：`47958dc5b428fa3336436183815da7a41e64720e02039b119a39a8fc143d7bfc`，40511 bytes，含完整 §5.7，而非较早草稿。
* C001：`33a57356002a6ed6b358f2c2a1f25766bb21aaca791eda8a46ef50c66f06f794`，26876 bytes。

全部三个 manifest 的 39 个条目实际 hash/bytes 相符。准确阅读和仅核字节分列于 READ_LEDGER_002；原件目录外的 source 字符串未被访问。

本稿亲自使用的三项入口为 A 的全胞腔正相位能量、B 的真实商缺陷及相位平均系数、C 的全胞腔散射相位 Hodge 式；下文重新展开需要的公式。A §§5–7 的交点计数/谱候选正在新 R1 限定审查，当前仍 **PENDING**，不是完整 X0 两审。本稿不依赖其谱界来证明下面的电流或源公式。

## 2. 第一攻击：互补场确切恒等式，原 p 在哪里进入

在同一 C 内设

\[
w=\bar p V=a+ib,\quad z=1-w=-\bar p s,
\quad r=|w|^2=|V|^2,\quad \sigma=|z|^2=|s|^2,
\quad j_f=\Im(\bar f\nabla f).
\tag{2.1}
\]

这里 z 是标量场记号，不是 MAIN001 的物理复坐标。原系数一保证 z=1−w 和两壁 z=1，不能换成一个自由参考幅值。由 L(pf)=p(Δf+2ik d·∇f)，

\[
\Delta w+2ikd\cdot\nabla w=0,
\qquad \Delta z+2ikd\cdot\nabla z=0.
\tag{2.2}
\]

特别地，如果 h 本身满足 Lh=0，则 L(ph)=p(2ikd·∇h−k²h)，不为零。下面没有删掉这个体强迫。

直接算

\[
j_w=a\nabla b-b\nabla a,\quad
j_z=(a-1)\nabla b-b\nabla a,
\quad j_w-j_z=\nabla b,
\]
\[
j_V=j_w+krd,\qquad j_s=j_z+k\sigma d,
\quad r-\sigma=2a-1.
\]

所以建议式的确正确：

\[
\boxed{j_V-j_s=G:=\nabla b+k(2a-1)d.}
\tag{2.3}
\]

其散度恰为 Δb+2k d·∇a=0，即 (2.2) 的虚部；不是额外 PDE。w=0 与 z=0 当然互斥，而且 r+σ=2|w−1/2|²+1/2≥1/2，但这是任何复数 w 的代数事实，不是实际源实现的额外约束。

### 2.1 完整真边界和任意合法连续测试

用 n=nC 表示胞腔外法向、Qn=∂nV。自己原壁上 Qn=−qj，另一原壁的暴露弧上 Qn=q(3−j)，且各自的 n 也按真实方向取。完整边界上

\[
w=0, z=1,
\quad\nabla b=\Im(\bar p Q_n)n,
\quad j_V=0,
\quad j_s=kd-\Im(\bar p Q_n)n=-G.
\tag{2.4}
\]

这包括正常零点的连续极限；不除以 q。对任意实 H¹ 测试 H，有

\[
\int_{\partial C}H\,\partial_n b
 =\int_C\nabla H\cdot\nabla b+2k\int_C a\,d\cdot\nabla H.
\tag{2.5}
\]

推导是将 (2.3) 与 ∇H 配对，用两个电流的散度零和 (2.4)，再将常向量项用完整边界散度公式相消。右侧不是新的无符号余项，它就是虚部漂移方程的弱式。H=1 给 ∮∂n b=0；更强的完整 Helmholtz Green 式给

\[
\int_{\partial C}\bar p Q_n=0
 =-\int_{\partial C\cap\Gamma_j}\bar p q_j
    +\int_{\partial C\cap\partial\Omega}\bar p q_{3-j}.
\tag{2.6}
\]

所有端点按弱迹处理，不遗漏其他真壁弧。原**整张** Γj 的散射通量却是 R=||F||²/(8π)>0；不能把这个整壁量冒充一个胞腔整边界的通量。包络通量也是 R，故胞腔弧差为零与之相容。

### 2.2 合法零迹测试并不产生强制正性

在 (2.5) 取 H=b，并对实部方程 Δa=2k d·∇b 取 H=a。由于 a=b=0 于整边界，得到

\[
\int_C|\nabla a|^2=\int_C|\nabla b|^2
 =-2k\int_C a\,d\cdot\nabla b,
\]
\[
\boxed{\int_C|\nabla w|^2+2k\int_Cd\cdot j_w=0.}
\tag{2.7}
\]

这正是完整磁性形式

\[
\mathfrak q(w)=\int_C|\nabla w+ikdw|^2-k^2|w|^2=0
\tag{2.8}
\]

的单位规范变换版本；它等于 V 的实际 Dirichlet 本征能量。没有额外零能量被产生。该形式在整个 H¹₀(C) 甚至不是非负的：旧两相入口及连通胞腔基态简单性给 λ1(C)<k²，取数学测试 w0=bar p h1，则 qfrak(w0)=(λ1−k²)||h1||²<0。这不是另一物理入射或散射场。互补零集的代数分离不改变这个谱事实。

## 3. 真正把 A/B 正缺陷与 C 的散射相位代入同一式

### 3.1 全零集、两种正则化全部保留

设 ε>0，Aε=jV/(r+ε²)，A 的实际相位能量为

\[
E^V_\varepsilon(C)=\int_C\frac{|j_V|^2}{r+\varepsilon^2}.
\tag{3.1}
\]

用 MAIN001 的 ∇Ψ=JjV 和全边界 Ψ=c，直接分部积分得到 A001 的

\[
E^V_\varepsilon
 =\int_C(\Psi-c)\frac{2\varepsilon^2\det(\nabla\Re V,\nabla\Im V)}{(r+\varepsilon^2)^2},
\quad E^V_\varepsilon\uparrow E^V>0.
\tag{3.2}
\]

限值由 |jV|²/r≤|∇V|² 及真实两相非平凡性给出；不需要有限涡点假设。它比 MAIN001 的有限涡点写法有更大零集覆盖，但仍不把密度的极限断言成有限 signed measure。

另取 η>0，tη=σ+η²。C001 的真胞腔构造保留完整散射零集：

\[
\omega_\eta=\operatorname{curl}(j_z/t_\eta)
 =\frac{2\eta^2\det(\nabla\Re z,\nabla\Im z)}{t_\eta^2},
\quad\Delta\psi_\eta=\omega_\eta,\ \partial_n\psi_\eta=0,\ \int_C\psi_\eta=0,
\]
\[
j_z/t_\eta=\nabla\varphi_\eta+J\nabla\psi_\eta,
\qquad\varphi_\eta|_{\partial C}=0.
\tag{3.3}
\]

∫ωη=0 因 z=1 在完整单边界上；弱 Neumann 问题以 mean-zero 归一，胞腔单连通给势的单值性。这里只使用已付真胞腔，不造 annulus，不给相邻边不连续的 0/1 边界值，不求逆 Helmholtz 核。η>0 下这些是合法弱构造。

把 (2.3) 与 Aε 配对，代入 js=tη(∇φη+J∇ψη)+kσd，再保留全部项：

\[
\begin{split}
E^V_\varepsilon
={}&-\int_C\varphi_\eta\operatorname{div}(t_\eta A_\varepsilon)
     -\int_C b\operatorname{div}A_\varepsilon\\
 &+\int_Ct_\eta J\nabla\psi_\eta\cdot A_\varepsilon
     +k\int_C r\,d\cdot A_\varepsilon.
\end{split}
\tag{3.4}
\]

此式的关键系数是 σ+2a−1=r，不能改成 σ 或 0。各分部积分的边界项为零，因为 b=φη=0 且 Aε=0 在完整真壁上；顶点以 H¹ 弱迹处理。所有实际正常零点留在域内，不作无证明删洞。

式 (3.4) 是所要求的跨稿代入。C 的容量式只杀掉与 **tη-harmonic 梯度** 的 φη 配对；Aε 不是这样的测试，div(tηAε) 无理由为零。正 Eε 被四个没有所需符号的完整项支付。删除任一个潜势/旋度/漂移项都不是原数据的新限制。

还可直接看旋度的差别：因 z=1−w，Jac(z)=Jac(w)，但

\[
\det D V=\det D w+\frac k2\,\nabla r\times d.
\tag{3.5}
\]

所以 A 的 total-field 正则化旋度与 C 的 gauge-scattered 旋度既有不同分母，也有原平面带来的 (3.5) 项。总场零集与散射零集分离，至多给出局部不同时奇异，不能使 Neumann 解 ψη 的全域贡献为零。

### 3.2 B §5.7 的准确连接

B 的最终稿对同一个 V 的实相位投影作数学平均，不增加物理入射，得到

\[
\lim_{\delta\downarrow0}\delta\int_0^\pi
   E^{\rm quotient}_\delta(\alpha)\,d\alpha
 =\frac\pi2\int_C\frac{|j_V|^2}{|V|}>0.
\tag{3.6}
\]

本人核对其系数：若 R=|V|、sδ=√(δ²+R²)，平均后 |jV|²/R² 的系数是

\[
B_\delta(R)=\frac{\pi(s_\delta-\delta)(s_\delta+2\delta)}{2\delta(s_\delta+\delta)};
\quad \delta B_\delta(R)\to\pi R/2.
\]

其余梯度系数乘 δ 趋零，且用 R|∇V|² 可积支配，故不需要全局有限零点。不能把 (3.6) 的权重 |V| 与 (3.2) 当成同一个常数权。将 (2.3) 代入 (3.6) 必须保留 js·G 的交叉项；下一节在真实原壁上计算这个项，避免仅口头说“缺少符号”。

## 4. 新的实际壁计算：互补平方的负交叉项是强制的

### 命题（准确作者范围）

固定任何真实胞腔 C，取其一段光滑边界弧 I，避开有限正常零点和顶点，使 Qn≠0。令 t≥0 是向 C 内的正常距离，χ 是支撑于这段小领圈的非负光滑截断，χ(s,0) 不恒零。设

\[
J_0(s)=kd-\Im(\bar p Q_n)n\quad\hbox{于 }I,
\quad
L_I=\int_I\frac{\chi(s,0)|J_0(s)|^2}{|Q_n(s)|}\,ds.
\tag{4.1}
\]

则

\[
\begin{aligned}
\lim_{\varepsilon\downarrow0}\varepsilon
 \int_C\frac{\chi|j_s|^2}{r+\varepsilon^2}&=\frac\pi2L_I,\\
\lim_{\varepsilon\downarrow0}\varepsilon
 \int_C\frac{\chi|G|^2}{r+\varepsilon^2}&=\frac\pi2L_I,\\
\lim_{\varepsilon\downarrow0}\varepsilon
 \int_C\frac{2\chi j_s\cdot G}{r+\varepsilon^2}&=-\pi L_I,\\
\lim_{\varepsilon\downarrow0}\varepsilon
 \int_C\frac{\chi|j_V|^2}{r+\varepsilon^2}&=0.
\end{aligned}
\tag{4.2}
\]

每个真胞腔都能选到这样的弧和 χ 使 LI>0。这里常数依赖实际胞腔，未断言跨几何的统一正下界、统一零集距离或统一 q 界。

### 证明

实际单侧光滑性和 V=0 给 V(s,t)=−t Qn(s)+O(t²)。因此 |V|=t(|Qn(s)|+O(t))，且在选定紧弧上对 t 的导数有正下界。可将内法向坐标换成 u=|V|；面积 Jacobian 在 u=0 为 1/|Qn(s)|。对任一连续领圈被积系数 f，

\[
\lim_{\varepsilon\downarrow0}\varepsilon
 \int\frac{f(s,t)}{|V|^2+\varepsilon^2}\,dx
 =\frac\pi2\int_I\frac{f(s,0)}{|Q_n(s)|}\,ds.
\tag{4.3}
\]

这是代换 u=εv 后 ∫₀^∞(1+v²)^(−1)dv=π/2 的一侧近似恒等核；远离壁的小片贡献乘 ε 趋零。代入 (2.4) 的 js=J0、G=−J0 得前三式。第四式由全域 |jV|²/(r+ε²)≤|∇V|² 可积界得到，或由前三式精确相加得到。

最后 J0·τ=k d·τ 与 q 无关。闭 Jordan 胞腔的全部光滑边不可能处处满足 d·τ=0，否则 d·x 在每段常数且在所有有限顶点连续，整个边界在同一直线上，不能围成非空域。所以存在一条光滑开弧 d·τ≠0；再避开已付的有限正常零点并缩成紧弧，即有 LI>0。

以上 q 的符号在自己原壁和另一暴露原壁分别是 Qn=−qj、Qn=q(3−j)，但 Qn n=∇V 在两者都准确；完整两壁相容从未替换成任意密度。

### 准确含义

这不是实际物理矛盾，而是对拟议 coercivity 步骤的**实际源内反检查**：原 p 的切向导数使两个单独正项各产生非零 1/ε 壁层，而实际负交叉项恰抵消它们。总场的正能量仍是有限的 (3.2)。总场零点上散射场非零并不允许删去交叉项，恰相反，该点态结构在完整实际图上强制了抵消。

本命题只在已选择的规则紧弧陈述显式渐近；全部其他正常零点和顶点仍留在全域 (3.4)，不声称其余区域没有更强的分项发散。它是新的作者 D 诊断，不是新的实际配置排除 I/S；未独立审查。

## 5. 第二攻击：使用完整 outgoing Cauchy graph，而非有限矩

前一接口精确回到漂移方程并留下 (4.2)，故换一个真实原数据输入：包住两壁的同一个物理圆上的**全部 Dirichlet 与法向迹**。不使用 C 的非物理环域样本，也不把有限矩代替完整出射条件。

### 5.1 真胞腔源的所有符号与真实闭合

对每个 C⊂Qj，令 vC=V|C，eC 为其全平面零延拓。因为 vC∈H¹₀(C)，

\[
Le_C=\lambda_C:=-Q_n\,ds_{\partial C}
 =q_j\,ds_{\partial C\cap\Gamma_j}
    -q_{3-j}\,ds_{\partial C\cap\partial\Omega},
\quad e_C=-S\lambda_C.
\tag{5.1}
\]

这是**给定实际场**的边界源，不选择额外密度。零值迹使没有双层或顶点原子；正常零点保留。其他未进入这张胞腔边界的原弧也没有从原完整源中删掉。

令 μj=qj dsΓj，μ*=q*ds∂Ω。由 Wj−W* 在 Qj 恰等于原场、其他地方为零，完整分布恒等式给

\[
W_j-W_*=\sum_{C\subset Q_j}e_C,\quad
\mu_j-\mu_*=\sum_{C\subset Q_j}\lambda_C,
\]
\[
Z=W_*+\sum_{C\subset Q_1\cup Q_2}e_C,
\quad\Sigma=\mu_*+\sum_C\lambda_C.
\tag{5.2}
\]

这个分解使用两张**完整**原壁和所有有限胞腔。它不靠假设每个 normal density 同号，也不靠重合弧法向相反就消源。

### 5.2 完整图中确切的零通道

取一个共同物理圆 CR 严格包住 Ω。由于 eC 紧支于 cl C，(5.1) 给

\[
\big(S\lambda_C,\partial_rS\lambda_C\big)|_{C_R}=(0,0),
\quad
\langle\lambda_C,e^{-ik\theta\cdot x}\rangle=0
\quad\hbox{对全部 }\theta\in S^1.
\tag{5.3}
\]

这比只核 optical moment 更强，是完整 outgoing Cauchy graph 的零元素；全部 signed Hankel 模同时为零，没有谱截断。用 LPhi=−δ 验证 (5.1) 也可直接取得此式：eC+SλC 全平面齐次出射，故为零；其中 eC 是紧支分布解，不是额外物理散射。

将原平面完整代入同样有

\[
\langle\lambda_C,\bar p\rangle
 =\langle Le_C,\bar p\rangle
 =\langle e_C,L\bar p\rangle=0.
\tag{5.4}
\]

于是实际两源的所有 outgoing Cauchy 数据满足

\[
\mathcal T_R(\mu_1)=\mathcal T_R(\mu_2)
 =\mathcal T_R(\mu_*)=\mathcal T_R(\Sigma),
\quad\mathcal T_R(\lambda_C)=0,
\tag{5.5}
\]

其中 TR(λ)=(Sλ,∂rSλ)|CR。保留下来的完整辐射仍是原 F≠0，而不是零：Im〈Σ,bar p〉=Im〈μ*,bar p〉=−||F||²/(8π)。胞腔零通道与包络非零通道不同；二者不能相减成正辐射矛盾。

### 5.3 把 A/B 正缺陷放进这个完整图，而不是仅列表示式

对紧支截断的大圆内定义

\[
\mathcal P_\varepsilon(Y;B_R)
  =\int_{B_R}\frac{|\Im(\bar Y\nabla Y)|^2}{|Y|^2+\varepsilon^2}.
\]

W*、Z 的弱梯度和当前使该式合法；真零壁处没有表面能量原子。X0 保证 C 互不重叠，且 Z=W* 在 E、W*=0 在 Ω。因此是精确的区域相减：

\[
\boxed{\mathcal P_\varepsilon(Z;B_R)
 -\mathcal P_\varepsilon(W_*;B_R)
 =\sum_C E^V_\varepsilon(C)>0.}
\tag{5.6}
\]

差值与 R 无关，只要 R 包住 Ω；不用减两个未经证明有无穷极限的积分。ε↓0 后差值仍为有限严格正的 ΣC EV(C)。B 最后相位平均系数也满足对应的严格正区域差

\[
\frac\pi2\sum_C\int_C\frac{|j_V|^2}{|V|}>0.
\tag{5.7}
\]

同时 (5.5) 的**全部**外部 Cauchy 数据不变。这是真正计算出的交界：已知正缺陷位于紧支胞腔场的内部，它不等于全部出射图上一个强制正的新增范数。用“outgoing graph 的差为零”强迫 (5.6) 零，需要一个排除这些实际胞腔零通道的额外假设；普通完整辐射正性不提供它。

这不是物理同数据对的构造或反例：本段全在假想原同数据对内作推导。W* 是包络零延拓，不被当成新的原合法光滑材料；eC 也不是自由的可添加物理散射场。结果指出第二攻击的**实际失败式**，不能由兼容推导声称原对存在。

### 5.4 仍然未消失的完整原源实现条件

(5.2) 没有丢弃 Sj qj=p 在各自原材料内的完整条件。事实上 Qj 在 Gj，故 Σ(C⊂Qj)eC 在 Dj 为零；μj=μ*+ΣλC 使

\[
S\mu_j=p\quad\hbox{于 }D_j.
\tag{5.8}
\]

只在对相应原材料的正确配对上使用此式。Σ 在 D1 或 D2 内不一般满足 SΣ=p，因为那里可能有另一颜色的真实胞腔；不能把交材料源当成 D1 或 D2 的源。

尚未支付的点是**实际法向匹配**：在每个原包络暴露接口 AC=∂C∩∂Ω，同一个给定单位平面的外部场法向 q* 必须等于同一个胞腔 Dirichlet 场的全部单侧 ∂nC vC；在其余原壁弧 BC，必须同时为 −qj。全边界值虽都是零，任意选一个 Dirichlet 本征向量并不满足这些点态法向条件。所有共振向量保留，并不使这匹配自动成立。式 (5.3)–(5.7) 仅说明原出射图不能**直接**用正能量把已假定匹配的紧支部分杀掉，没有证明实际匹配必可实现或必不可能。

把最早的源残余直接写出：只为分析错误拼接的支持集，令 φC 表示各完整核中的符号性测试向量，而不是新的物理场/自由密度。若把 W* 与这些零延拓拼在一起，则在原 Γj 以外、位于 Gj 内部的 AC 上，分布源残余为

\[
\mathscr E_j\big|_{A_C}
   =\big(q_* -\partial_{n_C}\phi_C\big)\,ds_{A_C}.
\tag{5.9}
\]

这是由 Lφ̃C=−∂nφC δ∂C 与 L W*=q*δ∂Ω 的真实方向直接相加得到。它不影响包住 Ω 的全部 outgoing Cauchy 数据，却使拼接场在 Gj 内不是齐次 Helmholtz 解。只有每条 AC 的完整残余消失，才允许把该表示称为原物理解。符号性核向量没有被选取、优化或当成原 q；对本稿的实际 vC，这个残余当然已由假想同数据条件给零。未证的是这种**全部内部源片同步消失**与原单位平面能否共存，而不是几个矩或外圆通量能否配平。

## 6. 跨稿数学裁定和复现边界

1. A 的 (4.1)/(4.2) 给完整零集正缺陷，补足 MAIN001 有限涡点写法的覆盖；由 §3 已重新验证，仍是作者计算。其 §5–7 交点计数/严格谱 packing 给违反类的 S 候选：N_<(Dj;k²)≥3m、N_<(Ω;k²)≥6m。本人核对其 missing-open-ball/UCP 等号处理不删核，未发现用于当前合流的断裂；但新 R1 首报尚未提供，保留 PENDING，不提升为完整 X0 或新最终接受。
2. B 的标量双全壁非延拓例缺少原独立两相/原 p+s，不推翻实际局部继续。§5.4 的实际 nodal-domain 反证、§5.7 的平均系数确实保留正缺陷；不能把其商极点当作原物理源不相容。本次 (3.6) 使用准确终稿，非早版。
3. C 的 annulus 结论含真实 relative integer/curl/drift；当前 X0 使用其 §7 的**同一个真胞腔**版本，不造 annulus 或把常数半壁测试强加到角点。§3.4 中新增的 div(tηAε) 项正是把 C 容量测试错误扩大后会漏掉的项。
4. MAIN001 的 Qcal_barz=−(k²/4)∂z|V|² 保留；没有把其 degree 变成全纯正指数，也不以 A 的新计数相加消掉该 forcing。

全部新展开是本 main 的作者证明，没有通过另一位独立检查。没有新外部 theorem，基础是已全文读且当前 hash 复核不变的原题/R001 真实有限阶、完整胞腔和完整单层约定；本阶段没有重放检索/记忆拒绝。没有辅助物理照明或密度匹配。

## 7. 第一未付箭头与一个下一决定

**唯一第一开放箭头：原单位平面在同一完整包络上的实际 Cauchy 数据，是否禁止两色全部真胞腔同时满足 §5.4 的点态法向匹配；目前补相漂移、正缺陷及完整 outgoing Cauchy graph 都没有禁止这个同步匹配。**

这是对本阶段具体失败处的定位，不把一个新残余名注册为进展。§4 已证明只凭互补零集删除交叉项会错；§5 已实算全部出射图仍容纳条件性实际胞腔零通道。因此下一单一决定是：**将“补相正能量或出射图的零差直接迫使胞腔缺陷为零”这一路准确冻结为 D；后续实质工作只能使用尚未由这些预算包含的点态法向同步实现信息，而不是再换正则化/矩/相位商。**本次不宣布整轮结束；新 R1 的有限范围裁决及外层后续任务另行处理，不预期其通过。

新 main 排除类=0；新 T/S/I=0，本稿 D。A 的一个谱违反类候选是本轮已有作者候选而非本稿新接受。完整 X0、一般 X2、N2、M、原 CB2D 均 UNPROVED。R005 C 的同源/S/原 μ 见证、R007/R008 和旧 R010 S 范围均不扩张。一般 X2 的隐藏共同流体不由本稿 X0 粘合删掉。

复现：逐乘 (2.3)，以 a,b 的合法 H¹₀ 测试得到 (2.7)；在固定 ε,η 上核 (3.4) 的各分部项；沿真实正常距离作 (4.3) 一侧积分并检查负交叉项系数；逐胞腔作零延拓分部积分得到 (5.1)，在同一个外圆核两个 Cauchy 分量都零；最后按互不交的真实区域作 (5.6) 相减。全部是解析计算，没有数值证书、whole verifier、Lean 或控制层操作。
