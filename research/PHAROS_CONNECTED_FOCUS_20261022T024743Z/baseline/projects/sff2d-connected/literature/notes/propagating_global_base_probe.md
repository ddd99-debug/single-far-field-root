# 固定阈值以上宽度的全局基点探针

2026-10-22，sub2；任务：tasks/helper_propagating_global_base_20261022.md。

**状态：原反例方向的一次有界可行性探针；全文新增推导均为 ADVICE，未提交事实、未经过 verifier。**
本报告不更改 PROBLEM、路线分配或事实状态。未启动 actor、worker 或 gate。

## 0. 结论与本次唯一候选

考察一个固定物理宽度的有限圆环回路，以及保持该宽度的小解析形变。
在原固定 k 下，可以明确得到完整实双核、完整补空间逆、八个完整端口的拼接系统，
以及三个实形状控制的满秩锁谱矩阵；还可以破除全部公共欧氏对称。
但同一个族不能满足单位原平面波的全壁面源条件：
圆形基点的实际源有非零零阶 Fourier 分量，完整双核法向像没有该分量。
这一严格分离在小形变和精确锁谱后继续成立。

所以本次排除的是下述明确的局部回路修补架构，不是所有阈值以上回路。
它没有产生可接入 native b878 远部材料的原反例全局基点。
相较 523 行的薄臂基线，本次支付了另一种具体几何的完整谱和端口代价，
并确定“变宽、锁双核、破对称”仍未支付原源兼容性。
中央—远部连接这一核心困难没有降低；本次不提出下一条 worker 定理。

## 1. 继承接口及严格边界

固定原问题的 k>0、方向 d、系数为一的 p(x)=exp(ik d·x)。
以下转动坐标使 d 为第一轴，只是坐标选择，不是换入射或改系数。
候选为 D 严格包含于 Ω 内的情形，C=Ω\overline D。
Γ=∂D、Σ=∂Ω；两壁均采用各自障碍物的外法向：

\[
 B_\Gamma\phi=\partial_{\nu_D}\phi,\qquad
 B_\Sigma\phi=\partial_{\nu_\Omega}\phi .
\]

Γ 上这与 C 的外法向相反。所有法向函数均保留整条物理壁面。
记 K_C 为 k² 处的完整实 Dirichlet 核，q_D、q_Ω 为同一原平面波产生的实际总场法向源。
R016/R002 的源拼接接口给出

\[
 U_D|_\Sigma=0
 \quad\Longleftrightarrow\quad
 q_D\in B_\Gamma K_C^{\mathbb C}
 \quad\Longleftrightarrow\quad
 q_\Omega\in B_\Sigma K_C^{\mathbb C}.
 \tag{1}
\]

这里是完整复场、完整核、完整壁面的关系，不是有限输出行的拟合。
正常拼接消去全部界面分布后，外部唯一性才给出原全远场相等。
双方实际相位独立的历史接口及 R017 的核计数限制继续保留。

项目已接受的 native b878930cfbe3181a，唯一前驱 7408e92180c4a7e1，
及 max2 的 20261022T005024Z 全 910 行报告，给出：
同一原 p 照明的真实光滑连通远部障碍、两个物理相位控制、
原源响应 −m_tilde(P1+P2)+O(R^{-1/2})、完整 outgoing W_a 回传估计，
以及固定有限 R 后的正厚度转移；严格余量在所有 Fourier 截断之前支付。
这不是中央连通附件定理，也不是完整 M=2N+4 控制图。
本探针复用其原照明、全算子和有限几何的接口标准，不重证该已接受定理。

native 1a8e9272aeee0a0b 的精确圆环 SECTION 使用其自身完整核和源假设。
其 m=0 径向第二支与 m=3 径向第一支的完整实核为三维，不能称为双核；
其自由实正则输入也不能替代本次原平面波。
本报告不将 SECTION 延拓到未支付的切口或新回路。

C093–C095 的已审阅正向机制保持原有可信度：
一般局部解析双壁接口、同一原入射的有限远部材料、联合反馈与 degree 闭合。
本次没有重审全部三维证明，也不把三维公式移植到二维。
历史中的一般公共区域不必是本次严格嵌套的圆环，故下述圆环排除不反驳该基线。

## 2. 三篇原始文献实际提供什么

原文已保存到 literature/papers，逐篇读记录见：

| 文献 | 可复用之处 | 本次不能由它推出的结论 |
|---|---|---|
| [Goodwill–Jiang–Rachh–Sugita v1](propagating_port_goodwill_2509.20695v1.md) | 完整阻抗接口与界面连续性 | 传播系数唯一不等于完整场逆；有限投影系统不能排除剩余陷获场 |
| [Chesnel–Pagneux v1](propagating_port_chesnel_1812.04964v1.md) | 幺正结构及增广散射的机制 | 所证主问题是 Neumann；陷获构造调频，不是本题固定宽度 Dirichlet 双核构造 |
| [Delitsyn–Nguyen–Grebenkov v1](propagating_port_delitsyn_1112.1160v1.md) | 有限支路完整 DtN 与共振的反压力 | 阈值以下局域化条件不是阈值以上补空间逆 |

缩放需区分两个问题。完整几何若已在 κ 构造，取 x=s y、s=κ/k，
则 p_κ(y)=p_k(x)，系数仍为一；法向源乘 s^{-1}，
本项目二维远场规范下 F_k=s^{1/2}F_κ。这种整体转频是合法的存在性转移。
但它不补出尚未构造的 Dirichlet 双核或原源匹配。
若 κ 随控制变化，s 也变，固定物理宽度及控制导数须重新证明。
下面始终固定 k 和 w，不通过调频制造结果。

针对完整 Dirichlet 双核、形状锁谱、全模态阻抗逆作了窄范围原始文献检索。
没有把返回的简单本征值形导数材料用于本探针，也不据检索结果宣称不存在相关定理或本推导具有新颖性。

## 3. 一次具体有限回路：全谱双核与定量补空间

固定

\[
 w=\frac{3\pi}{2k},\qquad m=10,\qquad
 C_0=\{a<r<b\},\quad b=a+w.
 \tag{2}
\]

因此 π/w<k<2π/w；相同宽度的直条带只有一个传播模态，
其传播常数为 √5 k/3，下一横模的衰减常数为 √7 k/3。
这里的 C_0 本身是有限光滑圆环，Γ、Σ 是完整圆，
D_0、Ω_0 及它们的完整外部均满足所需连通性。

选择 a 为径向第一支 λ_{10,1}(a,w)=k² 的唯一解。
以 v(s)=√(a+s)R(a+s)，0<s<w，径向算子为

\[
 -v''+\frac{n^2-\frac14}{(a+s)^2}v,\qquad v(0)=v(w)=0.
 \tag{3}
\]

n=10 的第一本征值关于 a 严格递减。在 a=6/k 时 b<11/k，
故 λ_{10,1}>k²(4/9+399/484)>k²；
在 a=15/k 时 λ_{10,1}<k²(4/9+399/900)=799k²/900。
因此

\[
 6/k<a<15/k,\qquad b<20/k .
 \tag{4}
\]

对所有径向 j≥2 和所有角频 n，

\[
 \lambda_{n,j}\ge\lambda_{0,2}>
 \left(\frac{16}{9}-\frac1{144}\right)k²
 =\frac{85}{48}k².
 \tag{5}
\]

对径向第一支，比较 (3) 的势能给出
λ_{10,1}−λ_{n,1}≥(100−n²)/b²（0≤n≤9），
λ_{n,1}−λ_{10,1}≥(n²−100)/b²（n≥11）。
这检查了全部角频和全部径向支，而非截取双模。
所以完整实核恰为

\[
 K_0=\operatorname{span}_{\mathbb R}
 \{R(r)\cos10\theta,\ R(r)\sin10\theta\},
 \qquad
 \operatorname{dist}(k²,\sigma(-\Delta_{C_0})\setminus\{k²\})
 >\frac{19}{400}k² .
 \tag{6}
\]

R 可取
J_{10}(kr)Y_{10}(ka)−Y_{10}(kr)J_{10}(ka) 的实倍数；
它是第一径向函数，内部无零，端点导数均非零。
不存在被删除的第三个核方向。

在 H=H_0^1(C_0)，范数
∥u∥_H²=∫(|∇u|²+k²|u|²)，令 T_0 表示 Helmholtz 型，
P 为 K_0 的 H 正交投影，Q=I−P。
(6) 给出完整能量空间估计

\[
 \mu:=\frac{19}{819},\qquad
 \|(QT_0Q)^{-1}\|_{QH\to QH}\le \mu^{-1}.
 \tag{7}
\]

这来自各全谱方向上的比值 |λ−k²|/(λ+k²)，不是有限矩阵条件数。

## 4. 八端口完整拼接，含全部消逝模态

用 t=log(r/a)，0<t<L=log(b/a)，则方程为

\[
 u_{tt}+u_{\theta\theta}+k²a²e^{2t}u=0.
\]

令 ℒ=−∂_t²−k²a²e^{2t}，横向 Dirichlet 本征对为 (μ_j,χ_j)，
χ_j 在 L²(0,L;dt) 正交规范。χ_1 与 R(ae^t) 成比例，μ_1=−100。
对物理 m=0 径向第一函数的 r dr 正交补，(5) 给出横向二次型下界；
以 min–max 转回 dt，得到

\[
 \mu_2\ge a²(\lambda_{0,2}-k²)>\frac{111}{4}>25.
 \tag{8}
\]

故这个弯曲回路在该精确分离表示中也只有一个振荡横向支。
将角度分成八段 α=π/4；这些只是人工接口，没有切去任何物理域。
端口空间采用

\[
 X=H_{00}^{1/2}(0,L),\quad
 \|f\|_X²=\sum_{j\ge1}s_j|f_j|²,\quad
 s_j=(1+|\mu_j|)^{1/2},
 \tag{9}
\]

其中采用等价的谱范数；X' 使用权 s_j^{-1}。
该等价性由 |ℒ|+1 的形式域 H_0^1(0,L) 及半阶插值得到，
保留端点的 H_{00}^{1/2} 兼容条件。
端口处自然通量为 ±∂_θ u，配对测度 dt。
实际法向导数为 ±r^{-1}∂_θ u，物理线元 dr=r dt，故上述配对正好保留物理通量。
弱迹不能无条件改写成无权系数 ℓ²。

每段两端的完整 DtN 是各横模的直和：

\[
 D_1=10
 \begin{pmatrix}\cot(10\alpha)&-\csc(10\alpha)\\
 -\csc(10\alpha)&\cot(10\alpha)\end{pmatrix}
 =\begin{pmatrix}0&-10\\-10&0\end{pmatrix},
 \tag{10}
\]

\[
 D_j=\kappa_j
 \begin{pmatrix}\coth(\kappa_j\alpha)&-\operatorname{csch}(\kappa_j\alpha)\\
 -\operatorname{csch}(\kappa_j\alpha)&\coth(\kappa_j\alpha)\end{pmatrix},
 \quad \kappa_j=\sqrt{\mu_j},\quad j\ge2.
 \tag{11}
\]

10α=5π/2 避开局部 Dirichlet 极点；其余支由 (8) 避开。
同一完整迹 f_l 在相邻两段使用，相邻外向通量之和为零。
若 D_j 的对角、非对角元素记 d_j,e_j，则闭合算子为

\[
 (\mathcal A_j f)_l=2d_j f_l+e_j(f_{l-1}+f_{l+1}),\qquad l\bmod8.
 \tag{12}
\]

离散角频 ℓ=0,…,7 上，第一支为 −20cos(2πℓ/8)，
只在 ℓ=2,6 为零，其他绝对值至少 10√2。
其余无限多支的本征值为

\[
 2\kappa_j\{\coth(\kappa_j\alpha)
 -\cos(2\pi\ell/8)\operatorname{csch}(\kappa_j\alpha)\}
 \ge2\kappa_j\tanh(\kappa_j\alpha/2)>0 .
 \tag{13}
\]

因此完整端口补空间 X'^8→X^8 的逆范数由下列显式常数控制：

\[
 C_{\rm port}:=
 \max\left\{\frac{\sqrt{101}}{10\sqrt2},
 \frac{\sqrt{26}}{10\tanh(5\pi/8)}\right\}.
 \tag{14}
\]

这里没有 Fourier 截断，也没有未估计的消逝尾项。
两个端口核方向恰重建 (6) 的完整双核。

若采用阻抗写法，令 J:X→X' 为 L² 配对嵌入、η 为非零实数，
F=(D+iηJ)f，G=(D−iηJ)f，
I=(D−iηJ)(D+iηJ)^{-1}。
局部 Robin 问题由能量虚部、Cauchy 唯一延拓和 Fredholm 性可逆。
界面上 F_side=−G_neighbor，故完整拼接为 F+ΠIF=0。
(14) 仍在正确的值—通量空间上使用，不声称无权 I+ΠI 存在一致逆。
局部角点只是矩形分区的迹兼容问题；物理圆壁本来解析，不存在待补的角点光滑化。

## 5. 两条完整法向迹、零点与绕数

对 (6) 的实基，记 c_a=R'(a)、c_b=R'(b)，则

\[
 \Psi_\Gamma=c_a(\cos10\theta,\sin10\theta),\qquad
 \Psi_\Sigma=c_b(\cos10\theta,\sin10\theta).
 \tag{15}
\]

c_a c_b≠0。每个标量分量有 20 个简单零点，两列零点交错；
两个法向向量对在整条壁面均无共同零。
按两圆均逆时针参数化，它们的绕数都是 10；
若改用环域诱导的内壁顺时针定向，内壁绕数相应反号。
任何可逆实相位组合给出绕数 ±10；秩一组合保留零点。
不能通过删去分量零点或只检查端口节点得到相位兼容性。
两法向映射均单射、秩二；它们没有覆盖全体壁面函数。

圆形基点有将 d 送至 −d 的共同反射。
R017 的精确原源匹配核计数要求这时至少四维实核，
故完整双核基点也被该历史检验排除。
下一节实际消除这项对称性，检验失败是否仅来自圆对称。

## 6. 固定物理宽度下的真实三控制秩

令 R_c=a+w/2。取解析中心线及其外侧单位法向

\[
 \gamma_h(\theta)=(R_c+h(\theta))e_r,\qquad N_h(\theta),
 \quad
 \Gamma_h=\gamma_h-\tfrac w2N_h,\quad
 \Sigma_h=\gamma_h+\tfrac w2N_h .
 \tag{16}
\]

对 C² 范数充分小的实解析 h，中心线 reach>w/2，
两条曲线均为分离、嵌入、解析的完整 Jordan 壁面。
这是精确固定法向带宽 w 的同一个几何族。
令 F_h(r,θ)=γ_h(θ)+(r−R_c)N_h(θ)，给出整个环域的解析拉回。
基点处两物理壁面的法向速度都等于 h。

取 K_0 的 H 正交规范实基，其法向幅度仍记 c_a,c_b。
完整 Schur 矩阵的一阶导数为

\[
 DM(0)[h]_{ij}
 =\int_\Gamma h(B_\Gamma\phi_i)(B_\Gamma\phi_j)\,ds
 -\int_\Sigma h(B_\Sigma\phi_i)(B_\Sigma\phi_j)\,ds .
 \tag{17}
\]

置 γ=π(a c_a²−b c_b²)，h=1、cos20θ、sin20θ 分别给出

\[
 \gamma I,\qquad
 \frac{\gamma}{2}\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 \frac{\gamma}{2}\begin{pmatrix}0&1\\1&0\end{pmatrix}.
 \tag{18}
\]

两壁同时运动可能产生抵消，不能以“通常满秩”略过。
这里常数 h 正好使 a,b 同增而保持 w，(3) 的 Hellmann–Feynman 导数为

\[
 \lambda'_{10,1}(a)=
 -\frac{399}{2}
 \frac{\int_0^w (a+s)^{-3}|v(s)|²\,ds}
 {\int_0^w|v(s)|²\,ds}<0,\qquad
 \gamma=\frac{\lambda'_{10,1}(a)}{2k²}\ne0 .
 \tag{19}
\]

因此这是实际的三维 Sym_2 秩，而非借用一般性。
使用完整 H 空间的拉回 T_h=T_0+E_h。
若 ε=∥DF_h−I∥_∞≤1/2，则二维系数满足
∥G_h−I∥≤2ε/(1−ε)、|det DF_h−1|≤2ε+ε²，
从而 ∥E_h∥≤4ε。
取 ε<μ/8，完整 Q 块逆有界于 2/μ。
精确 Schur 方程是

\[
 M(h)=P E_hP-P E_hQ(QT_hQ)^{-1}QE_hP=0.
 \tag{20}
\]

这使用已经由 (7) 支付的实际补空间，不假设所求基点的逆。
令

\[
 h=t(\cos3\theta+\sin5\theta)
 +\alpha_0+\alpha_c\cos20\theta+\alpha_s\sin20\theta .
 \tag{21}
\]

(18) 及有限维隐函数定理给出唯一小实解析 α(t)，
α(0)=α'(0)=0，使 (20) 精确成立。
核向量完整重建为 c−(QT_hQ)^{-1}QE_hc；没有遗弃额外核或尾模。
此外，沿从 T_0 到 T_h 的小扰动，半径 μ/2 的复圆周始终在预解集中，
其 Riesz 投影秩保持二；(20) 使这两个谱值都精确为零。
故在变形后实际核的 H 正交补上，完整逆同样有界于 2/μ，
并非只有原来固定 Q 块可逆。
这一锁谱机制是 R016 的具体适配，不是新的原源 SECTION。
不声称给出了数值可用的 t 半径或任意长回路的一致常数。

完整法向算子同样拉回：
若 j_{R,h}=|∂_θF_h(R,θ)|/R，
G_h=(det DF_h)DF_h^{-1}DF_h^{-T}，则两壁的障碍物外向法向均为

\[
 \widetilde B_{R,h}u
 =j_{R,h}^{-1}e_r\cdot G_h\nabla u\big|_{r=R},\qquad R=a,b .
 \tag{22}
\]

全算子与边界椭圆正则性给出这些法向函数的 C¹ 连续性。
因此充分小 t 时，(15) 的简单标量零点移动而不消失，两个法向对仍无共同零，
绕数仍为 10。变形后的完整端口矩阵包含全部横模耦合，
不再错误使用圆形的对角公式；局部 Poisson 逆的稳定性和全 Q 估计保持有效。
更具体地，局部无极点的变分问题给出 DtN 在 X→X' 算子范数下连续。
将邻域缩小至完整拼接算子的扰动小于 1/(2C_port)，
以 X 的 Riesz 映射识别 X' 后使用自伴谱扰动，
其完整两维零核之外的逆可取 2C_port。
这里的核维数由完整域和局部 Poisson 唯一性确定，未从有限图维数猜测。

对称性确实可以去除。以 D_t 的面积重心 o_t 为原点，定义复中心矩
M_n(t)=∫_{D_t}(z−o_t)^n dxdy。
一阶形导数及 α'(0)=0 给出

\[
 o_t=O(t²),\qquad
 M_3(t)=\pi a^4t+O(t²),\qquad
 M_5(t)=i\pi a^6t+O(t²).
 \tag{23}
\]

任何保 D_t 的旋转须同时满足 exp(3iβ)=exp(5iβ)=1，只能是恒等。
任何反射须使 M_3^5/M_5^3 为实数，但

\[
 M_3(t)^5/M_5(t)^3=i\pi²a²t²+O(t³)
\]

在充分小非零 t 时非实。
有界域的任何欧氏等距均固定其重心，故这排除了 D_t 的所有非平凡欧氏对称，
从而也排除了两壁的公共非平凡对称。此结论不是“泛型破对称”的假设。
然而，消除 R017 的对称性阻碍不等于通过原源测试。

## 7. 第一个精确失败：完整原源不在完整法向像

圆盘半径 R 的同一单位平面波实际源，按 R002/R016 的完整圆源公式为

\[
 q_R(\theta)=\sum_{n\in\mathbb Z}
 \frac{-2i\,i^{|n|}}{\pi R\,H_{|n|}^{(1)}(kR)}e^{in\theta},
 \qquad
 (q_R)_0=\frac{-2i}{\pi R H_0^{(1)}(kR)}\ne0 .
 \tag{24}
\]

H_0 在正实轴非零由 J_0,Y_0 的 Wronskian 得到。
(15) 的完整法向像只有 ±10 角频，故零阶严格正交，给出

\[
 \operatorname{dist}_{L²(R\,d\theta)}
 (q_R,B_RK_0^{\mathbb C})
 \ge\sqrt{2\pi R}\,
 \frac{2}{\pi R|H_0^{(1)}(kR)|}
 =\frac{4}{\sqrt{2\pi R}|H_0^{(1)}(kR)|}>0,
 \quad R=a,b .
 \tag{25}
\]

这是完整原源的不相容，不需要删除高频、选择自由输入或假设 q_R 点态无零。
也可从入射部分看出：任意核场只有 ±10 模态，
减去 p 后的零阶 −J_0(kr) 含有 incoming Hankel 分量，不可能是纯 outgoing。
单位原入射的零阶不能用重标振幅消除。

必须区分 (15) 的核法向零点与 q_R 的零点。
旧 R016 特定半径的全圆非零数值证书不适用于这里的新 a,b，本探针没有挪用。
(24) 给出完整实际源；它解析且不恒零，可能的点零不被删去。
若它处处非零，反射 θ↦−θ 使其绕数为零；若有零，则该绕数论证不可用。
(25) 在这两种情况下均成立，所以本次不需要另作实际源零点计算。

排除也覆盖 (21) 的非对称精确锁谱族。
以下 h 限于 (20) 的零集；所说小邻域是该零集内的相对邻域，
包含已经构造的 (21) 曲线，并不声称任意小形变都保留双核。
将移动壁面源以乘 √j_{R,h} 的方式酉拉回固定 L²(R dθ)，记为 q̃_{R,h}。
将 (22) 的两个完整核法向也如此拉回，令 P_{R,h} 为其复像的正交投影，
并取

\[
 w_{R,h}=(I-P_{R,h})1 .
 \tag{26}
\]

它消去所有核系数，包括任意大的复系数，而不是只对一个拟合解有效。
在 h=0，w_{R,0}=1 且
⟨q_R,1⟩=−4i/H_0^{(1)}(kR)。
原外部 Dirichlet 问题在固定 k 下唯一；在包含两壁的固定圆上使用完整 outgoing DtN，
该 Fredholm 逆与光滑边界正则性给出小形变下 q̃ 的连续性。
这里使用真实圆盘外问题的有限逆，未借用有共振的有界 Dirichlet 逆。
完整核及其正定法向 Gram 也由 (7)、(20)、(22) 连续。
故可同时选取一个小邻域，使两壁均满足

\[
 |\langle \widetilde q_{R,h},w_{R,h}\rangle|
 \ge \frac{2}{|H_0^{(1)}(kR)|},\qquad
 \operatorname{dist}(\widetilde q_{R,h},
 \operatorname{ran}P_{R,h})
 \ge\frac{2}{\sqrt{2\pi R}|H_0^{(1)}(kR)|}>0 .
 \tag{27}
\]

用了 ∥w_{R,h}∥≤√(2πR)。这个邻域还可满足此前全部几何、完整补空间、
精确双核与破对称条件，因此是所选架构的真实源分离邻域。
它不是把尚未证明的源事件或全局逆写成假设。
并未给出大形变或长附件方向的半径；(27) 不排除非局部离开此邻域后的别种几何。

## 8. 为什么尚不能接入真实中央—远部连接

在包含最终全部障碍的外圆 C_H 上，原总场必须满足完整问题

\[
 (\Delta+k²)U=0,\quad U|_{\Gamma_{\rm whole}}=0,\qquad
 (\partial_r-\Lambda_H^{\rm out})U
 =(\partial_r-\Lambda_H^{\rm out})p\quad\hbox{于 }C_H,
 \tag{28}
\]

其中 Λ_H^{out} 保留全部 Hankel 模态。
此外，拟作第二障碍的完整外壁必须满足 U|_{\Sigma_{\rm whole}}=0。
端口表示只是 (28) 在内部的重排，不能把原 p 换成任意单个传播端口输入。
对本次回路，(1)、(25)、(27) 已经在连接远部材料之前失败。

若将 native b878 的远部连通障碍再以真实材料连至中央，
新的 Γ_whole 包括全部桥、端部、转弯和背面；
Ω 的候选零壁也必须包含相应完整外围部分。
实际源和完整核随之改变，不能保留旧中央圆源同时只添加两个端口系数。
b878 支付的是与中央控制区分离的远部材料、原照明及全 outgoing 返回；
它没有支付这个新增全局连接后的 (28)、完整双核或两壁全源匹配。

本次小形变族的尺度是 O(k^{-1})。
将其拉长到远部 R 尺度不在已支付的变形范围内，
而将波导人为 Dirichlet 切开又回到 523 行基线已经指出的 form-domain 改变。
固定阈值以上宽度确实免除了该薄臂论证使用的亚阈值传播衰减，
但这一个区别不足以使全域原源条件成立。
本报告没有重新证明薄臂失败，也没有另建局部多控制图或短边传播任务。

## 9. 难度判断、下一步与范围

按 assessing-genuine-mathematical-progress 的标准：

- 新明确之处：一个完全具体的固定宽度回路确实能支付完整谱、无限端口余项、
  固定宽度三控制秩和破对称；障碍不是“弯曲必然没有双核”。
- 第一失败接口：原 p 的完整法向源与整个双核法向像严格分离；
  锁谱和破对称仍在该分离邻域中。
- 与已有工作的关系：完整 Schur/形导数/圆源测试沿用 R016 的机制，
  不是凭新的局部谱控制便声称全局反例有进展。
- 对主问题的等级：**核心困难未降低；本次属 lack of progress，
  附带一个明确的可行性澄清。** 上述新增推导没有 fact_id，不能列为已验证成果。

**下一条 worker 定理：不提出。**
仅把 (6)、(14) 或 (18) 单独送审会重复支付局部工具，
没有使尚缺的原照明连通全局基点变小。
重访这一架构需要具体、非局部的连通几何及其原源兼容机制，
同时重新支付完整核、补空间和法向图；本报告未找到这样的较小桥梁。
这不是关闭所有有限宽度路线，也不改变其他座位的任务。

## 10. 完整读记录与执行边界

以下列出实际读到的范围；“全文”只用于确实读完的文件。

| 材料 | 实际阅读及用途 |
|---|---|
| PROBLEM.md；expert_guidance/GUIDANCE.md；OPERATOR.md | 固定目标、当前约束及中文汇报要求；OPERATOR 按本任务相关方向读取 |
| tasks/helper_propagating_global_base_20261022.md | 全文；本次唯一任务及释放份额 |
| control/FINITE_WIDTH_PROPAGATING_PORT_LEAD_20261022T0042.md | 全文；其文献读取原为摘要级，且 lead 未验证 |
| literature/notes/common_nodal_cut_connected_seed_probe.md | 全部 523 行；切口、薄臂失败及 §§6–8 原源/全核检验 |
| worker_report/max2/20261022T005024Z.md | 全部 910 行，补读曾截断的 450–490 行；完整原定理、证明、自检和 verdict，不重证 |
| native b878930cfbe3181a、7408e92180c4a7e1 | 通过现有公开事实记录及上述完整报告核对已接受接口与唯一前驱 |
| native 1a8e9272aeee0a0b | 公开 statement 1–166 行；完整三维核及输入 SECTION 的限制，未声称重读全证明 |
| literature/notes/history_r017_interfaces.md | 全部 163 行；完整双核、源等价、法向零点和 R017 对称性限制 |
| literature/notes/c093_c095_positive_interfaces.md | 全部 115 行；已审阅正向机制及维数适用范围 |
| literature/notes/planar_positive_history_coverage.md | 全部 142 行；历史覆盖及锁谱接口定位 |
| materials/history-preservation-20261021/README.zh-CN.md；USER_CONTEXT.md | 全部 43、9 行；保留材料的角色和可信度 |
| 同目录 by-id/R016.md、R017.md | 全文 57、53 行；它们是三维 C094 的 guide/ledger，不能冒充平面 R016/R017 |
| counterexample-evidence/C093_SUBMITTED_STATEMENT_REQ1.md | 全文；原目标和提交范围 |
| C093_RETURN_BINDING_REQ1.json；C093_reviews__ANALYSIS__candidate_001__REVIEW_BINDING.json；C093_reviews__PHYSICS__candidate_001__BINDING.json | 全文；原审阅绑定。未从 correct 标志虚构本次新验证 |
| C095_revision__MINIMAL_CORRECTION.diff | 全文；输入导数的完整 Leibniz 修正 |
| C095_reviews__REVISION_EQUIVALENCE.md | 承载修正及等价性段，含 33–58 行；不声称全文重读 |
| C095_reviews__COMPLETENESS_AND_PACKAGE.md | 1–28 行；最终版本与审阅绑定 |
| 平面 R017 快照 input/references/R016_C001.md | 全部 400 行；原完整双核、Schur、源/输出界面及未闭合边界 |
| 同快照 input/references/R002_INTERFACE_CHECK.md | 全部 137 行；全源拼接与圆源全 Fourier 公式 |
| 同快照 results/COORDINATOR_ANTIPODAL_SCREEN_001.md | 全部 45 行；移动入射方向的等距屏障 |
| 同快照 results/frozen/R_002/R002/TARGETED_REVIEW.md | 全部 228 行；相应非作者审阅的确切范围 |
| helper reading_inputs/propagating_R016_controls.md | 全部 50 行；原 supplied git 的 COORDINATOR_EVENT_LOCK_CONNECTION_007，条件式内壁 Sym_2 控制，不把其未付 source event 当事实 |
| helper reading_inputs/propagating_R016_review.md | 609 行文件中的 91–223、352–414、571–609 行；原 supplied git 的 TARGETED_REVIEW_002，复核源接口、圆源、非零证书范围、延拓及 no-go 边界 |
| literature/papers/2509.20695v1.pdf/.txt | 文本 1–65、160–1035；§§2–4 承载部分；详见独立阅读笔记 |
| literature/papers/1812.04964v1.pdf/.txt | 引言、§§2–3 承载部分，结论 1080–1135、附录 1200–1275；不声称全附录读完 |
| literature/papers/1112.1160v1.pdf/.txt | 1–120、190–445；引言和 §2 承载部分 |
| prior-work 与 assessing-genuine-mathematical-progress 技能 | 本次窄文献读取及上述进展判断；未据技能派生 actor 或改主分配 |

平面 R017 快照根为
materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/。
两个 helper 阅读副本来自同一 supplied repository.git 的精确历史对象：
43412bc6f74a28d98507c17b6289978d88bbb53f 的 R016 TARGETED_REVIEW_002，
以及 a3331d9111f12cbdccee1ec8171929016b26866d 的 R016 COORDINATOR_EVENT_LOCK_CONNECTION_007。
未访问其他项目、旧运行目录或 worker 私有记忆。

本次原始文献下载及文本转换仅为文件读取，没有运行数学计算。
未使用截断实验、未提交事实、未触发新 verifier、未改 Goal、路线板或共享事实存储。
fact_get/gm_search 的本次调用报工具错误；helper cwd 的原生命令恢复读取又被角色边界拒绝，
因此未绕过角色限制，改用允许的项目公开文件读取。
当前工具表没有 gm_add；本报告本身作为正确标注的 ADVICE 交回，未手写 GM 存储。
此前读取截断处均按上述范围补读；不把未读的 C093/C095 全证明或论文数值章节列为已读。

本次 C2 份额在这份有界报告交付后自然结束。
