# R011 MAIN003：完整源合流、两色逐点匹配及限定排除的边界

2026-10-19；同一 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`；problem `cb2d/CB2D-R001-20261016`；activation `CB2D-R011-20261019T112534Z-f3360c5e`。T0=11:25:34Z，HARD_END=17:25:34Z，未重置。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra，backend weights UNKNOWN。本稿新计算为 **AUTHOR_RESEARCH**；终端数学建议 **CHECKPOINT**，不是一般唯一性证明或控制层停止记录。

## 1. 固定对象、实际版本与依赖

假设原合法不同非嵌套同数据对，另满足 X0：其共同流体只有无界分支 E。固定原 k>0、d、系数一 p=exp(ik d·x)，原场 Uj=p+sj、完整原法向 qj=∂νjUj；νj 从材料指向流体。V 在真实开集 O=G1∪G2 粘合。没有把材料交集变为合法新障碍或齐次填充。Ω 是原填充包络，Qj=Ω\cl Dj；完整胞腔 C⊂Qj 上 vC=V|C∈H¹₀(C)，LvC=0，L=Δ+k²。

本次已全文读 R1 首报、完整重建、scope、read ledger，以及 C002 正文、挑战和 coverage；MAIN002 冻结终稿亦全文重读。三个 manifest 的实际 **54** 个条目均核对 bytes/hash：R1=16，C=23，MAIN=15。manifest 的旧 source 路径只读作字符串，不访问工作区外。此前 A/B/C 初稿的全文读取按 MAIN002 账本复用；A 原稿 §§5–7 本次重读。准确记录在 READ_LEDGER_003.json。

| 本次承重对象 | 精确 SHA256 | 使用及证据边界 |
|---|---|---|
| A001 原正文 | f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131 | §§5–7 原计数/谱/面积链；§4 不继承 R1 审查 |
| R1 FIRST_REPORT_002 | de51cf82a7b7b3e317ebd51a2bd4f85a6b4c54b6cf390ac70b9159285f60191d | 一个新非作者的限定报告 |
| R1 RECONSTRUCTION_002 | 68640f1e34749bf950a521ff0fb2fc1969db32e811a00cfe55df0e1508408810 | 上述原链及真实依赖；新增展开不是另获独立审查 |
| C002 正文 | 0baa80d1839a0dbf87c9ef6e189996172b050474c6dfe373fb002cf61e1c447a | 电流/商极点/曲率/夹持源的作者推导 |
| MAIN002 冻结正文 | ca8e5ba990d4a188f197c32292f84fdfa2a1353c3f1fb4bdbc025dbbc6d3da7c | 实际壁交叉项、完整出射零通道、未付匹配 |
| B001 最终正文 | 47958dc5b428fa3336436183815da7a41e64720e02039b119a39a8fc143d7bfc | 实际两相商、最终 §5.7；作者级 |

R001 的完整胞腔、暴露几何、源分布及修正按此前全文读取和当前不变 hash 复用。R1 实际采用的 C/BOUNDARY_ORDER_AND_TRANSFER.md 本次另全文读，核对其加权频率/调和 lift；没有声称读过其未随包提供的历史 C033 原件。经典 Dirichlet 谱、弱迹、UCP 和 Fourier 基础的假设以 R1 重建 §1 为限。本稿无需新增外部定理。

## 2. 原壁法向与互补电流：逐项复算

在同一个真实胞腔内令
\[
w=\bar pV=a+ib,\quad z=1-w=-\bar p s,\quad
r=|w|^2,\quad \sigma=|z|^2,
\quad G=\nabla b+k(2a-1)d.
\tag{2.1}
\]
这里 z 是标量函数，不是复坐标。由原单位平面恰有
\[
L(pf)=p(\Delta f+2ikd\cdot\nabla f),\qquad
\Delta a=2kd\cdot\nabla b,\quad
\Delta b=-2kd\cdot\nabla a.
\tag{2.2}
\]
展开 jw=a∇b−b∇a，jz=(a−1)∇b−b∇a，及 jV=jw+krd、js=jz+kσd，得到
\[
\boxed{j_V-j_s=G,\qquad r-\sigma=2a-1.}
\tag{2.3}
\]
系数一给出 z=1−w，而非任意参考幅值。

取 n=nC、Qn=∂nV。自己原壁弧上 n=−νj、Qn=−qj；另一原壁的暴露弧上 n=νℓ、Qn=qℓ。在全零壁 V=0 上，∇V=Qn n 且 s=−p，故直接从原场计算
\[
\bar s\nabla s=-\bar p Q_n n+ikd,
\quad j_s=kd-\Im(\bar pQ_n)n,
\quad j_V=0,\quad G=-j_s.
\tag{2.4}
\]
特别是 **js·n=−∂n b+k d·n**。协调者原笔记的负平面项错误只在其单列勘误中修正；原件不改。本稿不使用错误行。式 (2.4) 包括 q=0 的极限，不除以 q。

对任意合法实 H∈H¹(C)，保留两组边界项有
\[
\begin{aligned}
\int_Cj_s\cdot\nabla H
 &=k\int_Cd\cdot\nabla H-\int_{\partial C}H\partial_nb,\\
\int_C\nabla b\cdot\nabla H
 &=\int_{\partial C}H\partial_nb-2k\int_Ca\,d\cdot\nabla H.
\end{aligned}
\tag{2.5}
\]
加上 k∫(2a−1)d·∇H 恰为零。实际胞腔顶点以弱迹/缩小轮廓处理；没有把相邻边的 0/1 跳跃数据当作连续 H¹ 测试。

若依 C 的散射场 Hodge 分解令 t=σ+η²、jz/t=∇φ+J∇ψ、φ|∂C=0，则
\[
j_V=t\nabla\varphi+tJ\nabla\psi+\nabla b+krd.
\tag{2.6}
\]
对 div(t∇H)=0 的合法 H，第一项配对为零，余项加 (2.5) 正是原容量平衡。对 A 的非梯度测试 Aε=jV/(r+ε²) 则得到
\[
\int_C\frac{|j_V|^2}{r+\varepsilon^2}
=-\int_C\varphi\operatorname{div}(tA_\varepsilon)
 -\int_Cb\operatorname{div}A_\varepsilon
 +\int_CtJ\nabla\psi\cdot A_\varepsilon
 +k\int_Cr d\cdot A_\varepsilon.
\tag{2.7}
\]
φ 项不能借容量测试消去，因为 Aε 不是该类梯度。源漂移系数是 σ+2a−1=r，不能删除。

全平面数学零延拓 Z=W1+W2−W* 的完整源是 Σ=μ1+μ2−μ*，LZ=Σ，Z=p−SΣ；μj=qj dsΓj。令 se=Z−p，则以零迹解释源乘积，
\[
\operatorname{div}j_Z=0,\quad
\operatorname{div}j_{s_e}=-\Im(\bar p\Sigma),\quad
\operatorname{div}G_e=\Im(\bar p\Sigma),
\quad -\Im\langle\Sigma,\bar p\rangle=\mathcal R=
\frac{\|F\|_2^2}{8\pi}>0.
\tag{2.8}
\]
总场全局流函数不能自动给散射流一个零周期的全局流函数。只在真实 N2 环域可用内外两边界容量，代入仍是
\(\mathcal R+c_\eta\mathcal C_\eta+k\mathcal B_\eta+\mathcal V_\eta=0\)。相对相位、旋度、漂移及两个正确法向都保留；此式不替代 X0 胞腔，更不识别一般 X2 隐藏流体。

## 3. 两类零点与交叉项：不能合并为同一个正量

### 3.1 原零壁 V=0：负交叉项强制抵消

MAIN002 §4 的紧正规弧 I 取 Qn≠0，内向距离 t≥0 时 V(s,t)=−tQn(s)+O(t²)。令 J0=kd−Im(bar p Qn)n，χ≥0 为紧领圈截断，
\[
L_I=\int_I\frac{\chi(s,0)|J_0|^2}{|Q_n|}\,ds.
\]
直接以 u=|V| 换元，ε/(u²+ε²) 在半轴质量 π/2，故
\[
\varepsilon\int\frac{\chi|j_s|^2}{r+\varepsilon^2}\to\tfrac\pi2L_I,
\quad\varepsilon\int\frac{\chi|G|^2}{r+\varepsilon^2}\to\tfrac\pi2L_I,
\quad\varepsilon\int\frac{2\chi j_s\cdot G}{r+\varepsilon^2}\to-\pi L_I.
\tag{3.1}
\]
三项之和乘 ε 趋零，实际总相位能量有限。原平面给 J0·τ=k d·τ，闭胞腔可选到 LI>0 的弧，但不推出统一几何常数。没有删掉其他正常零点、角点或它们的可能分项发散。

### 3.2 B 的内部商极点：V 并不为零

对常相位 α，u=Re(e⁻ⁱαV)、v=Im(e⁻ⁱαV) 满足 Lu=Lv=0；它们不是 a,b。B 的规则内部片满足 u=0、∇u≠0、v≠0。此时
\[
j_s+G=j_V=-v\nabla u\ne0.
\]
若 Dη=u²+η²，
\[
P_\eta=\nabla v-\frac{uv}{D_\eta}\nabla u
=\frac{u}{D_\eta}(j_s+G)+\frac{\eta^2}{D_\eta}\nabla v.
\tag{3.2}
\]
沿内部正常坐标 u=t，完整平方的主项是 t²/(t²+η²)²。乘 η 后其全轴质量 π/2；混合项绝对积分 O(1)，最后项积分 O(η)。因此
\[
\lim_{\eta\downarrow0}\eta\int\chi|P_\eta|^2
=\frac\pi2\int_{u=0}\chi v^2|\nabla u|\,ds>0.
\tag{3.3}
\]
这与 (3.1) 不矛盾：前者是真正 V=0 的边界交叉抵消，后者是 V≠0 时实投影分母的内部极点。即使 s 在该片非零，奇异标量 u/Dη 仍在。两者都不能由“互补零集分离”消掉。

相位平均为 B 最终 §5.7 的
\(\lim_{\eta\downarrow0}\eta\int_0^\pi E_\eta(\alpha)d\alpha
=(\pi/2)\int_C |j_V|^2/|V|>0\)。分子必须整体使用 jV=js+G；分别展开的不定交叉积分不一定各自可积。

### 3.3 无零分母也没有给出闭相位

C 的 T=r+σ=2|w−1/2|²+1/2≥1/2，及
\[
\mathcal A=\frac{(2a-1)\nabla b-2b\nabla a}{T}
\]
确有
\[
\operatorname{curl}\mathcal A=\frac{2\det(\nabla a,\nabla b)}{T^2}.
\tag{3.4}
\]
复算：x=a−1/2,y=b 时分子为 2(x∇y−y∇x)，其 curl=4Jac；∇T×分子=8(x²+y²)Jac；(4T−8(x²+y²))/T²=2/T²。没有符号限制。零壁切向迹为零只给总 curl 积分零，不能给逐点零。MAIN001 的非全纯 Hopf forcing 同样没有被这个代数下界消除。

## 4. 完整体源与胞腔边界源：实际计算它们的交叉配对

### 命题及假设

以下为假想原 X0 对内的确切作者计算，非额外物理解的构造。固定真实胞腔 C，保留实际 u,v 和任意固定 η>0。令
\[
h_\eta=\frac{uv^2}{u^2+\eta^2},\qquad f_\eta=Lh_\eta.
\]
所有需要的自身侧导数在紧胞腔上有界；有限 Lipschitz 顶点采用弱分部积分。hη 和其全梯度在整个 ∂C 为零，包括 q=0。依赖只是实际零迹、原 PDE 和完整基本解 LΦ=−δ。

### 完整计算

写 Dη=u²+η²，直接两次微分得
\[
\begin{aligned}
f_\eta={}&\frac{2u}{D_\eta}|\nabla v|^2
 +\frac{4v(\eta^2-u^2)}{D_\eta^2}\nabla u\cdot\nabla v
 +\frac{2uv^2(u^2-3\eta^2)}{D_\eta^3}|\nabla u|^2
 -\frac{2k^2\eta^2uv^2}{D_\eta^2}.
\end{aligned}
\tag{4.1}
\]
最后一项来自 −k²(uh_u+vh_v−h)，不允许删掉。全平面零延拓 h̃η 没有单层/双层边界源，所以
\[
L\widetilde h_\eta=1_Cf_\eta,\qquad
S_{\rm vol}(1_Cf_\eta)=-\widetilde h_\eta.
\tag{4.2}
\]
fη 不为零：实际两相使 hη 非平凡，若 fη=0，则紧支全平面齐次 Helmholtz 解 h̃η 必为零。完整外圆的两项 Cauchy 迹和全部出射模同时为零，仍有非零内部源。

另一方面，真实胞腔场 eC=vC1C 的源是
\[
Le_C=\lambda_C=-\partial_{n_C}v_C\,ds_{\partial C},
\qquad S\lambda_C=-e_C.
\tag{4.3}
\]
这里不是 fη 体源；vC 的法向一般非零，且原两相强迫其非平凡。现在真正把两种零通道配对。完整基本解对称性给（复双线性，不改成模平方）
\[
\begin{aligned}
\langle\lambda_C,S_{\rm vol}(1_Cf_\eta)\rangle
 &=-\langle\lambda_C,\widetilde h_\eta\rangle=0,\\
\int_Cf_\eta S\lambda_C
 &=-\int_C f_\eta v_C=0.
\end{aligned}
\tag{4.4}
\]
最后的零也直接由 hη=∂nhη=0、LvC=0 的完整 Green 式得到。固定 η 下完整 Hankel 的对数奇性可积，原正则部分一同保留。更强地，对 **整个** Dirichlet 核中的任意 ξ∈ker(L:H¹₀(C)→H⁻¹(C))，弱式给
\[
\int_C f_\eta\xi
=-\int_C\nabla h_\eta\cdot\nabla\xi+k^2\int_Ch_\eta\xi=0.
\tag{4.5}
\]
不是只投影掉两个实际相位。全部共振核都被保留，但这个测试的源本来就与它们正交。

对两张完整原壁分别保留实际源，X0 中 Γℓ 不穿过 C 的内部，故
\[
\int_C f_\eta S_jq_j
=-\int_{\Gamma_j}q_j\widetilde h_\eta=0,
\qquad \int_C f_\eta p=0.
\tag{4.6}
\]
在一般 X2，j 是本胞腔的自身场时仍为零；另一张壁的完整余项却是
\[
\int_Cf_\eta S_\ell q_\ell
=-\int_{\Gamma_\ell\cap C}q_\ell h_\eta,
\tag{4.7}
\]
不能由隐藏场相等删除。在真实 N2 环域 C 的替代域上，只因两张原壁均为其边界才再次有夹持零迹；不把 X0 胞腔伪装成环域。

用原平面乘 h̃η 仍须保留
\[
L(p\widetilde h_\eta)
=p[1_Cf_\eta+2ikd\cdot\nabla\widetilde h_\eta-k^2\widetilde h_\eta].
\tag{4.8}
\]
其零出射响应只是另一个紧支夹持源，绝非齐次产品。实际商正量仍由
\[
\int_C|P_\eta|^2
=\int_C\frac{\eta^2v^2|\nabla u|^2}{D_\eta^2}
 +k^2\int_C\frac{\eta^2v^2}{D_\eta}>0
\tag{4.9}
\]
及 (4.1) 的混合项共同支付。

### 作用域与第一失败行

(4.4)–(4.6) 是本次跨稿实算，不是新的 I 源估计。它们表明将 C 夹持测试与 MAIN 胞腔源、两原壁或全部本征核再次组合仍为精确零式。错误的下一行是“这些完整出射配对为零，因此 (4.9) 或实际胞腔相位能量为零”。紧支边界源和紧支体源的完整式已经显示该推断没有依据。未构造任何物理同数据反例，也没有证明所有未来完整源方法不可能。

## 5. 完整双闭壁上真正尚未排除的两色点态匹配

### 5.1 真实胞腔边界的两种颜色和法向

令 𝒞j=π₀(Qj)，ℓ=3−j。对每个 C∈𝒞j，除有限顶点外，将完整边界分为：

* AC=∂C∩∂Ω：另一原壁 Γℓ 的暴露弧；nC=νℓ，q*=qℓ。
* BC=∂C∩Γj：自己原壁的非暴露弧；nC=−νj。

这是有限自身胞腔边界分解，不是对全部埋藏交集作有限性假设。重合片和其他原壁接触仍按两套索引保留；不从相反法向推出两套 q 相等或抵消。

在每个 C 必须有同一个实际 vC 满足
\[
\boxed{Lv_C=0,\quad v_C\in H^1_0(C),\quad
\partial_{n_C}v_C=q_*\ \text{on }A_C,\quad
\partial_{n_C}v_C=-q_j\ \text{on }B_C.}
\tag{5.1}
\]
法向式在开光滑弧逐点，在全边界按 H⁻¹/² 弱迹；q 的正常零点不被分母排除。两相分别满足这一整组条件，不容许一相另选实际场或在顶点换根。

### 5.2 分布源证明和完整核形式

对任何仅供判别逻辑的 ξC∈完整 Dirichlet 核，构造符号性拼接
\(\widehat W_j=W_*+\sum_{C\in\mathcal C_j}\widetilde\xi_C\)。此处不选择或优化 ξC，不把它作为实际密度或新的物理散射。其与原源的偏差是
\[
\mathscr E_j=L\widehat W_j-\mu_j
=\mu_*-\mu_j-\sum_{C\in\mathcal C_j}
 (\partial_{n_C}\xi_C)ds_{\partial C}.
\tag{5.2}
\]
于是
\[
\mathscr E_j|_{A_C}=(q_*-\partial_{n_C}\xi_C)ds,
\qquad
\mathscr E_j|_{B_C}=(-q_j-\partial_{n_C}\xi_C)ds.
\tag{5.3}
\]
自己暴露原壁上的项是 q*−qj=0。对真实 vC，(5.1) 正是所有这些源片为零；有限角点无额外原子。对任意符号性核向量，外部全部 Cauchy 数据仍与 W* 相同，但 (5.3) 的内部源片可以不为零，故不能称为原 Gj 上的物理解。

若 {φC,r} 是实 Dirichlet 核的完整基，mC≥2，实际 vC=Σr(aC,r+i bC,r)φC,r，则整图要求
\[
\sum_{r=1}^{m_C}(a_{C,r}+ib_{C,r})\partial_n\phi_{C,r}
=\begin{cases}q_*&A_C,\\-q_j&B_C.\end{cases}
\tag{5.4}
\]
所有 r 都在，aC,bC 为真实两相的独立系数向量。它是全弧函数等式，不是有限测试可解性。写出此式不证明它有解或无解；在假设原同数据对下，实际限制当然给出解。研究任务是排除这种由原固定 p 和两材料产生的同步实现。

同一实际原源还满足 Sμj=p 于 Dj，Wj=p−Sμj、W* =p−Sμ*，以及
\[
\mu_j-\mu_* =\sum_{C\in\mathcal C_j}\lambda_C,
\quad \mathcal T_R\lambda_C=0,
\quad\mathcal T_R\mu_1=\mathcal T_R\mu_2=\mathcal T_R\mu_*.
\tag{5.5}
\]
TR 是同一个大物理圆的完整 Dirichlet/法向数据；不是多入射 DtN。原单位 p 固定 W* 在 E 的非齐次出射条件
\((\partial_r-\Lambda_{out})V=(\partial_r-\Lambda_{out})p\)，固定 q*，并固定每个 qj。胞腔零通道既不改变这项外数据，也不自行支付 (5.3)。Σ 不能被误当成在两个 Dj 中都满足 SΣ=p 的源。

### 5.3 为什么正缺陷/零出射/严格谱界仍未消除 (5.1)

X0 下两色胞腔不交，Z=W* 于 E、W*=0 于 Ω。对包住 Ω 的固定圆内的完整非线性泛函，有
\[
\mathcal P_\varepsilon(Z;B_R)-\mathcal P_\varepsilon(W_*;B_R)
=\sum_C\int_C\frac{|j_V|^2}{|V|^2+\varepsilon^2}>0,
\quad \mathcal T_R\Sigma=\mathcal T_R\mu_*.
\tag{5.6}
\]
这是有限区域相减，不减两项可能无穷的全平面积分。由 (4.4)–(4.6)，再加入夹持测试仍对胞腔部分给零；改变为非夹持测试会保留 (5.3) 的原法向源，不能凭测试名称使它消失。

严格谱 packing 只限制完整核和低模的数量；在满足其下界的高指标几何中，它没有规定 (5.4) 的逐点法向值。也没有一个已算出的有符号泛函把 (5.3) 同时为零转为与原 p 矛盾。因而把可解投影、零出射、或正相位缺陷升级为整图排除的第一步未被支付。

## 6. A 原 S 链的合流与准确接纳范围

本次接受 A 原稿 §§5–7 在 R1 明确限定范围内的原结论，证据等级 **AUDIT_FINDING_ONLY**，详见 ROOT_ADJUDICATION_003.md。其要点可重新逐步写为：

1. |X|=2m，m≥1；每张完整原壁的暴露状态交替，m 个非暴露 proper crosscut 把 Ω 分成 m+1 块，减去原连通 Dj，故每色恰 m 胞腔。这里是暴露状态交替，不断言一般隐藏情形下一整段都在另一材料同一侧。
2. X0 另给 Q1⊂D2、Q2⊂D1、两色不交。暴露横截顶点的重叠材料扇区给一个 B⊂D1∩D2，所有胞腔均遗漏它。没有给材料交集添加光滑或连通假设。
3. 每胞腔的两实际独立相位使 k² 本征重数≥2，连通胞腔基态简单而在 k² 严格下方，故 N≤(C;k²)≥3。
4. 全部 ≤k² 胞腔谱空间零延拓到 T；若 T 的严格低模不足，则有非零试函数与所有低模正交，完整谱展开使其落入 T 的整个 k² 核。它在 B 为零，UCP 矛盾。于是
\[
\boxed{N_<(D_j;k^2)\ge3m,\qquad N_<(\Omega;k^2)\ge6m.}
\tag{6.1}
\]
5. Fourier 规范 (2π)⁻¹、Bessel cap |T|/(4π²)、二阶矩下界 2πn²/|T| 与严格 Σλ<nk² 给
\[
\boxed{k^2|D_j|>6\pi m,\qquad
k^2|\Omega|=k^2|D_1\cup D_2|>12\pi m.}
\tag{6.2}
\]

由原系数一平面在远处沿 td+Re、e⊥d 的 cos(kt),sin(kt) 不能恒线性相关，真实两相独立在第 3 步进入；没有改变入射。等号违反面积条件。原非正交星形示例也在审查范围内，是几何违反类示例，不是物理同数据构造。

这是一组准确实际配置违反类的 S 排除；一般幸存 X0 对并不被迫违反 (6.1)/(6.2)。标准谱/面积推论不是新的点态源定理，不声称文献首创。A §4、B/C/main 作者计算、R1 新写的展开都不因此取得额外独立审查。

## 7. 本轮去留的数学理由、唯一开放箭头及复现

已经完成的不同攻击保留如下失败式：MAIN001 的完整双壁流函数给 cut action 而非零能量，Hopf 图有 ∂barz Q=−(k²/4)∂z|V|²，不能使用全纯正指标；B 的单实相非延拓例没有原独立两相/出射实现；MAIN002/C002 的互补容量回到 (2.5)，完整平方有 (3.1) 的负交叉项，内部商保留 (3.3)，联合分母保留 (3.4) 曲率；不同的完整出射攻击给 (4.2)–(4.7) 及 (5.6)，零响应并不强迫正缺陷为零。这些是实算阻断，不是作者完成或审查结束的行政理由。

**唯一第一未付箭头：原预固定单位平面在完整包络上的实际 Cauchy 数据，能否禁止所有两色真实胞腔同时满足 (5.1)/(5.4) 的全弧法向匹配，即两套 (5.3) 内部源片同时为零。** 对高指标幸存配置，现有相位、出射和谱计算没有支付这个不相容；仅把它重新命名不是结果。

**单一下一决定：建议将 R011 准确冻结为 CHECKPOINT，保留 (6.1)/(6.2) 的限定 S 和全部 D 失败式；不再把互补/夹持零响应预算反复当作一般排除。** 这次合流没有产生一个尚未代入且能控制 (5.3) 的新原源量，所以不制造新小题来延长窗口。不是一般问题不可能的结论，也不是 R012 授权。未来若另获明确授权，恢复点应是已具体给出的两色完整源片；需有不同于已证 Green 零式的、针对实际 q*/qj 的约束，才有可检验的新输入。

完整 X0、一般 X2、N2、M、原 CB2D 均 UNPROVED。R005 C 仅保留其同源/同 S/同原 μ 正 mixed 见证的原审查范围；R007/R008、R010 原限定结论不扩张。一般 X2 的隐藏流体与两实际场依然分别保留。没有完整分支，不请求两份全链验收；没有完整原题 blueprint，不调用整题服务。

复现顺序：检查所有当前 hash；按 (2.4) 从 s=−p 重算法向；区分 (3.1) 的半轴壁核和 (3.3) 的全轴内部核；直接两次微分 hη 得 (4.1)，按零值/零法向证明 (4.2)，再算 (4.4)–(4.7)；最后在完整图上逐弧检查 (5.2) 的符号并保留全部核。限定 S 以 A 原稿和 R1 全重建逐行复算。所有新展开是作者级解析论证，无数值证书、形式验证或模型共识替代。控制层暂停、发布和远端回读尚由协调者执行，本稿不宣称已发生。
