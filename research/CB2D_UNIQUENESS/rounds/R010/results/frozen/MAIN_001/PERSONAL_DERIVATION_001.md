# R010 MAIN001 — 完整 X2 图上的源反应矩阵与局部化复指数检验

2026-10-19，本轮实际推导。RH_MODE=RETHLAS_ONLY；AUTHOR_RESEARCH；阶段等级 D。
原 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，problem `cb2d/CB2D-R001-20261016`。
activation `CB2D-R010-20261019T074408Z-a723e674`；T0=07:44:08Z，HARD_END=13:44:08Z，不重新计时。

这是第一阶段数学检查点，不是本轮终止决定。没有新实际配置排除；没有完整 X2/N2 候选。下文亲自执行两种不同输入的攻击：完整源的辐射/反应分解，以及完整胞腔的局部化复指数 Cauchy 检验。第二种没有重开 R009 的反射校正。

## 1. 原对象、完整读取和依赖边界

原问题全文已读，SHA256 为 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`。固定 k>0、d∈S¹、p(x)=exp(ikd·x)，系数一，不改变任何实际入射。假设原同数据对属于 X2。记自身外域 G_j、共同无界 E，及

\[
\Omega=\mathbb R^2\setminus\overline E,\qquad
Q_j=G_j\setminus\overline E=\coprod_{a=1}^{N_j}V_{ja}.
\tag{1.1}
\]

R001 完整比较几何给有限个 Lipschitz Jordan 胞腔 V_{ja}，而非有限个隐藏交点。H=Q_1∩Q_2 是全部隐藏共同流体的并；H 的分支数和边界正则性在本文不作新假定。U_1=U_2 只在 E 使用。R001 两相独立证明使用原 p 在横向无穷处的不同实相位；故每个 V_{ja} 上 U_j 非零且 Re/Im 独立，完整 Dirichlet 共振核保留。

承重正文全文新读：R001 B/BOUNDARY_JET_PROOF_001、C/EXPOSED_GEOMETRY_DRAFT、C/ACTIVE_FILLED_CELLS、ROOT_TWO_PHASE_CONTACT、ROOT_ERRATA、C/BOUNDARY_ORDER_AND_TRANSFER、C/STREAM_VORTEX_PROPOSITION、ROOT_FULL_SOURCE_RADIATION。R001 两份 FIRST_REPORT 只新读 S1–S4 及其证据/最终范围节，具体行数见账本，未把 S5–S7 记作新全读。

有限阶实际采用 B 的自含平面 Carleman 路线；C 的已展开频率证明作核对，不依赖本 cwd 未供应的历史 C033 原件或其 accepted 标签。比较几何使用完整 §§3–8，不额外导入历史三维结论。旧审查仍仅 AUDIT_FINDING_ONLY，不向本文新计算延伸。

R009 REPORT、REPORT_SCOPE_NOTE、PROOF_INVENTORY、REVIEW_SCOPE 已全文恢复。MAIN004、单源矩002及 MAIN005 按同一会话旧全文读取和本次一致 hash 复用，不假报重新全读。R008 C 应力部分及 R009 C 的实际比较域/正 resolvent 部分新读用于去重：本文不用正参数 resolvent，不重报压力矩或旧隐藏交叉能量本身为新 I 级结果。

所有源公式使用完整 \(\Phi=(i/4)H_0^{(1)}(k|x-y|)\)，LΦ=−δ，L=Δ+k²。物理切片上不拆去任何 E/Ec/J/log 项；下文没有复源切口或整数重置，也不改变旧 S 或原 μ。外包络只作 R001 已证明的 Lipschitz 中间对象，不替换原 C∞ 材料类别。

## 2. 每条实际边的法向、源与全图零延拓

令 Γ_*=∂Ω，ν_* 指向 E；q_* 是共同实际场在 Γ_* 的正常迹。暴露弧上 q_*=q_j、ν_*=ν_j；暴露顶点梯度为零，无点源。记 μ_j=q_j ds|Γ_j，μ_*=q_*ds|Γ_*，以及实际零延拓 W_j、W_*。准确源式为

\[
LW_j=\mu_j,\quad LW_*=\mu_*,\quad
W_j=p-S\mu_j,\quad W_*=p-S\mu_*.
\tag{2.1}
\]

对 V=V_{ja}，取 **胞腔外法向** n_V，定义 g_V=∂_{n_V}U_j。两类边为

\[
\begin{array}{c|c|c}
\text{边}&n_V&g_V\\ \hline
\Gamma_j\cap\partial V\cap\Omega&-\nu_j&-q_j\\
\Gamma_\ell\cap\partial V\cap\Gamma_*,\ \ell\ne j&\nu_\ell&q_\ell
\end{array}
\tag{2.2}
\]

第二行的导数相等成立于该弧：U_j 在这条另一壁的邻域内是自身真实流体解析场，在 E 一侧等于 U_ell；取真实极限即可。隐藏 Γ_ell 弧位于 V 内部时不属于第二行，绝不在那里设 U_j=0。

令 v_V=U_j 1_V，是 H¹ 的紧支撑零延拓。由完整零迹和 Green 公式

\[
Lv_V=\tau_V:=-g_V ds|_{\partial V},\qquad
v_V=-S\tau_V,\qquad
\widehat\tau_V(k\theta)=0\quad(\theta\in S^1).
\tag{2.3}
\]

符号可直接验证：\(\int_V U_j L\varphi=-\int_{\partial V}g_V\varphi\)。Sτ_V+v_V 是全平面分布齐次解且出射，因此为零；这没有删除内部本征核。等价地，对任一整个 Helmholtz 数学测试 t，\(\int_{\partial V}g_Vt=0\)。只用完整 H¹_0(V) 和源式，角点不加人工 δ。

有限求和得到

\[
v_j:=\sum_a v_{ja}=W_j-W_*,\qquad
\tau_j:=\sum_a\tau_{ja}=\mu_j-\mu_*.
\tag{2.4}
\]

这些是 R001 真实胞腔与源接口的复用组合，**不计新发现**。两相全部保留：共轭源式是 \(\overline W_j=\bar p-\overline S\,\overline\mu_j\)，用 incoming 核 \(\bar\Phi\)；并非另做 −d 的出射散射。对紧支撑 v_V，outgoing 与 incoming 表示都成立，因为其完整辐射为零。

## 3. 第一攻击：完整源的严格辐射能否排除全图的紧支撑模式？

### 3.1 所尝试的闭合与准确矩阵

原 p 确保 F≠0：否则自身连通外域的 Rellich/UCP 给 U_j=p，完整零壁与 |p|=1 矛盾。因此共同辐射严格非零。尝试把这份严格性与所有胞腔的源等式组合，强迫某个非零 v_V 消失。

为检验这一推断，先计算 **原两源及外包络源的完整复反应矩阵**，不换成正参数核。对 a,b∈{1,2,*} 定义

\[
Z_{ab}=\int_{\Gamma_a}q_a(x)\,
 \overline{S\mu_b(x)}\,ds_x,
\qquad f=F(d).
\tag{3.1}
\]

完整 log 奇性是可积的：有限分段光滑紧曲线有局部长度上界 C r，故 \(\sup_x\int_\Gamma|\log|x-y||ds_y<\infty\)；q_a 有界。所有双源积分可以绝对换序，不把两个源变量收缩成一个。

由原 p 和远场定义，\(\int\mu_a\bar p=-F(d)=-f\)。代入 (2.1)，

\[
Z_{ab}=-f-\int\mu_a\overline W_b.
\tag{3.2}
\]

W_a 在自己的 Γ_a 为零；W_* 在全部 Γ_1、Γ_2 上为零；W_1、W_2 在 Γ_* 的实际连续迹均零。因此除 a,b=1,2 的交叉项外，第二项全部为零。令

\[
c=\mathfrak a(v_1,v_2),\quad
\mathfrak a(v,w)=\int_{\mathbb R^2}
   (\nabla v\cdot\nabla\bar w-k^2v\bar w).
\tag{3.3}
\]

弱源配对给

\[
\begin{aligned}
c&=-\int_{\Gamma_1}q_1\overline W_2
  =-\int_{\Gamma_1\cap\Omega\cap G_2}q_1\overline U_2,\\
\bar c&=-\int_{\Gamma_2\cap\Omega\cap G_1}q_2\overline U_1,\\
c&=\int_H(\nabla U_1\cdot\nabla\bar U_2-k^2U_1\bar U_2).
\end{aligned}
\tag{3.4}
\]

这里不用对 H 分部积分；用全平面 H¹ 配对和原光滑壁的迹。隐藏弧可以有无限个分支，积分仍绝对可控。最后一式只作体积交叠识别，不将两场认同。

于是完整原源矩阵恰为

\[
\boxed{\quad Z=-f\,\boldsymbol1\boldsymbol1^*
 +\begin{pmatrix}0&c&0\\\bar c&0&0\\0&0&0\end{pmatrix}.\quad}
\tag{3.5}
\]

这是第一攻击实际得到的关系。相比 R009 C 已有的 \(\operatorname{Re}c\) 能量余项，本文明确保留完整复 c，并将其置于原两源/外包络的全矩阵及胞腔分块中。它仍是 D 级精确展开，未证明新的源不等式。

### 3.2 光学量与隐藏项的准确分离

由于 \(\Phi-\bar\Phi=iJ_0/2\)，且
\(J_0(k|x-y|)=(2\pi)^{-1}\int_{S^1}e^{-ik\theta\cdot x}e^{ik\theta\cdot y}d\theta\)，直接核积分给

\[
\frac{Z-Z^*}{2i}
 =-\frac1{8\pi}\left(\int F_a\overline{F_b}\right)_{ab}
 =-\frac{\|F\|_2^2}{8\pi}\boldsymbol1\boldsymbol1^*.
\tag{3.6}
\]

J_0 平均式可由指数的 Taylor 展开或角 Fourier 积分直接核对；没有用未读外部定理。取对角并用 Z_aa=−f，重得本归一化光学式 \(\operatorname{Im}f=\|F\|_2^2/(8\pi)>0\)。因此 (3.5) 的隐藏块必须是 Hermitian；其 c 的大小、实部和虚部没有由严格光学量确定。

对 (1,0,−1)、(0,1,−1) 等完整比较源方向，(3.6) 的辐射形式为零，**即使共同 F 严格非零**。这不是光学矛盾。原 p 的单位幅值确实用于 (3.2)、F≠0 及光学对角；它没有在这些零辐射方向提供严格正性。

特别地，(3.4) 中的实际 U_2 必须写为 \(p-S_2q_2\)，故

\[
c=-\int_{\Gamma_1\cap\Omega\cap G_2}
q_1\,\overline{\left(p-S_2q_2\right)}\,ds.
\tag{3.7}
\]

它含完整原 p、第二张完整壁和完整 Hankel 核；只由共同 E 数据把它设为零，恰会删去隐藏流体的未付内容。

### 3.3 细分到全部胞腔，不删共振核

对所有 V_{ja}，定义 \(C_{ab}=\mathfrak a(v_{1a},v_{2b})\)。同色不同胞腔内部不相交；同色同胞腔的两相或其任意线性组合均满足完整 Dirichlet 本征式。因此胞腔源在同频核下的矩阵为

\[
\left(\int\tau_A\overline{S\tau_B}\right)_{AB}
 =\begin{pmatrix}0&C\\C^*&0\end{pmatrix},\qquad
c=\sum_{a,b}C_{ab}.
\tag{3.8}
\]

证明：Sτ_B=−v_B，故左边等于 −〈Lv_A,\bar v_B〉=𝔞(v_A,v_B)。异色交叠只在 H；这允许 H 有无限分支。有限矩阵只是实际胞腔标签的有限性，**不是把完整本征核截成这些向量**，更不是有限全球 sheet/proper 性。

若 C≠0，该 Hermitian 矩阵有正负特征值（非零奇异值成 ± 对）；若 C=0，它可以有非零的各个 v_V。特别是 H 为空时 C 自动为零，而同色实际胞腔非零并未因此被排除。

**第一失败式 A：**
\[
\text{原共同辐射严格正}\ \not\Longrightarrow\
\mathfrak a\text{ 在完整非辐射胞腔子空间严格正}.
\tag{3.9}
\]

方程 (3.5)–(3.8) 已明确计算出失败位置。不能以光学半正定性替换反应实部的不定性，也不能仅证明 c=0 就宣布 X2 排除。

### 3.4 仅针对错误正性引理的抽象反检验

使用 R001 已有的矩形双相本征场，作一个明确的抽象重叠检验；没有构造任何原等数据材料对。固定原数值 k，取 a=k/√5、L=π/a，
\[
u=\sin(ax)\sin(2ay),\quad v=\sin(2ax)\sin(ay),\quad U=u+iv.
\]
在 Q=(0,L)² 及其平移 Q_t=(t,L+t)×(0,L)，分别取 U(x,y)、U(x−t,y)，各作 H¹ 零延拓 v_1,v_2。二者都保留独立两相、完整零壁、同频本征式，紧支撑源均不辐射。

由 y 方向的正交性，交叉虚项为零；频率 m=1,2 的贡献分别为
\[
\frac L2m^2a^2\int_t^L\cos(2max-mat)dx
 =-\frac{m\pi}{2}\sin(mat).
\]
故
\[
\mathfrak a(v_1,v_2)=-\frac\pi2\sin(at)-\pi\sin(2at),
\quad t=L/2\Longrightarrow c=-\pi/2.
\tag{3.10}
\]
矩阵对角为零、特征值 ±π/2。它精确反检验“有限 Jordan 双相本征源及零辐射足以给出正反应形式”的抽象推断。它没有原 C∞ 材料、没有原单位入射的外域实现、没有完整原 X2 图，所以 **没有反驳原题，也没有反驳附加完整实际源限制后的未知结论**。不作物理优化。

## 4. 不同机制：全图源矩能否在一个实际角点产生不消去的原平面项？

第一攻击受阻后，不再换正参数核或扩写相同矩阵。第二攻击使用精确复指数 Helmholtz 数学测试，将每个完整胞腔的原两壁源矩局部化到实际切换角点，并检查原 p 的非零值是否给出不能抵消的项。这不是选择新物理照明，也不需要原壁解析。

### 4.1 精确全胞腔式与截断体项

对任一 ζ∈C²、ζ·ζ=−k²，t_ζ(x)=exp(ζ·x) 是整个数学测试，故
\[
\int_{\partial V}g_Vt_\zeta ds=0,
\quad
\int_{\Gamma_j\cap\partial V\cap\Omega}q_jt_\zeta ds
 =\int_{\Gamma_\ell\cap\partial V\cap\Gamma_*}q_\ell t_\zeta ds.
\tag{4.1}
\]
两端都是 **原实际密度** 的有限弧集合，不是可自由选择的源。完整同频矩在逐胞腔层面成立，正是零延拓 (2.3) 的结果；不是新源排除。

取 χ∈C_c∞ 小角点邻域，χ=1 近角点。严格的局部式是
\[
\boxed{\quad
\int_{\partial V}\chi t_\zeta g_V ds
 =-\int_V U_jt_\zeta(\Delta\chi+2\zeta\cdot\nabla\chi)dx .\quad}
\tag{4.2}
\]
符号来自 \(\int_V(t\,LU-U\,Lt)=\int_{\partial V}(t∂_nU-U∂_nt)\)。不能只截取两个边而删除右端。所有隐藏源已包含在实际 U_j=p−S_jq_j 中。

### 4.2 精确同频复向量与有限阶角点计算

将角点放在0，使实际 V 的两切射线为 θ=0、β，0<β<π。令 e 指向角平分线 b=β/2，e_perp=Je，并取
\[
\zeta_\tau=\tau(-e+i e_\perp)
 +\frac{k^2}{4\tau}(e+i e_\perp),\qquad \tau>k/2.
\tag{4.3}
\]
两零向量点积为 −2，故 ζ_τ·ζ_τ=−k² **精确成立**；k 没有被改动。缩小邻域后，Re(ζ_τ·x)≤−cτ|x| 于 V。因此在 ∇χ 支持的环带上 (4.2) 右端为 O((1+τ)e^{−c₀τ})。这是所选局部楔域的截断余项估计，不是整个实际源的复方向支撑指标，也不控制无穷端或原 μ。

取任一非平凡实际实相位 u。由完整有限阶证明，最低项为
\[
u(r,\theta)=c_m r^m\sin(m\theta)+O(r^{m+1}),\quad c_m\ne0.
\]
它在第二条真实零边上也零，故 mβ=ℓπ。两边胞腔外法向相反地作用于角变量，给
\[
g_0(r)=-mc_m r^{m-1}+O(r^m),\quad
g_\beta(r)=mc_m(-1)^\ell r^{m-1}+O(r^m).
\tag{4.4}
\]
这是 (2.2) 的实际法向符号，不从自由边密度指定。曲边与弧长的 O(r²) 修正只进入下一阶。令 a_θ=e^{-i(θ-b)}，Re a_θ>0。两边 Laplace 积分的首系数为
\[
mc_m\Gamma(m)\tau^{-m}
\left[-a_0^{-m}+(-1)^\ell a_\beta^{-m}\right].
\tag{4.5}
\]
但 a_β/a_0=e^{-iβ}，所以 a_β^{-m}=a_0^{-m}e^{imβ}=(-1)^ℓa_0^{-m}，方括号 **恰为零**。

取另一对齐的独立实际相位，其首阶 n>m 时同样 nβ∈πZ，故相同计算独立给零。两相没有被模平方替换；两条射线的符号和全部实际首阶都保留。反向复特征方向也只给共轭的相同相消。

有限阶余项的逐项渐近不要求边界解析：在 r≈τ^{-1} 使用任意指定有限阶的光滑 Taylor 展开，余区指数衰减。若继续展开，(4.2) 的精确指数小右端强迫各已有渐近系数相消；不能把这件已由 PDE 支付的系数相消当成独立全局约束。本文不为扩大文件而计算无新增源信息的更高阶。

### 4.3 原单位平面并未遗留一个可单独取符号的角点常数

必须检查 p，而非只研究任意本征场。令实际 s_j=U_j−p，于该真实 V 有 Ls_j=0，完整边界值 s_j=−p，法向为 g_V−∂_np。对于 T=χt_ζ，完整 Green 公式为
\[
\int_{\partial V}Tg_V
 +\int_{\partial V}(p\partial_nT-T\partial_np)
 =-\int_V s_jLT.
\tag{4.6}
\]
原 p 本身整个且 Lp=0，所以第二个边界积分 **准确等于** \(\int_V pLT\)。代回得到
\[
\int_{\partial V}Tg_V=-\int_V(s_j+p)LT,
\tag{4.7}
\]
即完整 (4.2)。p(0)≠0 的项没有剩下：它与其真实正常导数及切断体项共同抵消。若删第二条边、把 s 的边界值写成0、或删 LT，就会伪造一个 p(0) 非零矛盾。

共轭相位用 \(\bar p=e^{-ikd\cdot x}\)、\(\bar s_j\) 重算同式。原两壁源确实进入 (4.1)、(4.4)，原单位平面确实进入 (4.6)；但此次试验没有从它们得到超出全 Cauchy 平衡的约束。

**第一失败式 B：**
\[
|p(0)|=1\quad\not\Longrightarrow\quad
\text{完整局部两壁源矩有非零未抵消首项}.
\tag{4.8}
\]
没有据此宣布原固定源机制都不可能。这里只否定本次具体“保留 p(0) 而忽略其它 Cauchy 项”的闭合。

## 5. 与相位起点、全图和旧稿的关系

网页 Θ=q/\bar q 的有限阶光滑延拓是标准局部复用。由 q=t^ra、a(0)≠0 得 Θ=a/\bar a；(2.2) 的实负号不改变投影相位。沿原同一壁方向变化或在暴露顶点跨色，完整 jet 仍需准确对齐；本文没有由此声称全图相位单调、degree 非零或共同零集无涡点。顶点两实阶只按 R001 的实际首项和 **非零实** 缩放使用，保留勘误。

本稿新增的是对两个拟议全图攻击的完整执行和残余定位：

- 完整复反应矩阵 (3.5)、逐胞腔矩阵 (3.8) 及其隐藏边表达 (3.7)；其辐射/反应分离说明原严格光学量无法直接消去胞腔。隐藏交叉项的存在是 R009 已有事实，本次不能把其矩阵化登记为新 I 级源估计。
- 精确同频复指数向量 (4.3)、两实际法向首项抵消 (4.5)、原 p 的完整截断 Cauchy 抵消 (4.6)–(4.7)。局部角度必要性是旧结果；本次不以再得到它作为主要成果。

它们都作用于 **全部实际 X2 比较图的原源**，而局部化计算只作用于选定实际切换角点邻域。任何图/矩阵的有限性都未提升为原 S 的 proper 性或零 μ 质量。

## 6. 精确结论、未付项与阶段去留

| 层次 | 本阶段结论 |
|---|---|
| T 完整分支 | 无 |
| S 新实际完整配置类排除 | 无；新增排除类数0 |
| I 新定性实际源约束 | 无；(3.5)/(3.8)是已有源/PDE约束的完整矩阵展开，未给新不等式 |
| D | 两项实算方法边界；一个明确非物理的正性引理反检验；作者级，未独立审查 |
| M | UNPROVED；本稿不使用混合 μ 路线来缩小 X2 |
| N2 | UNPROVED；直接竞争角色尚无冻结稿供本主控读取 |
| X2 | UNPROVED；隐藏项保留，即使 H为空也未排除非零胞腔 |
| 原 CB2D | UNPROVED；无完整 blueprint、无整题验证 |

R005 C 仅维持原同源、同 S、同原 μ 的条件正 Mixed 范围；没有在本稿重审其十九前件或推得零 corner 质量。R008 finite-base R 界、whole-open P_hist 继续和条件原 μ 正下界均不扩大。奇异/非正规混合、corner/无穷与隐藏流体义务不消失。

**唯一第一未证箭头：** 原系数一平面波和两张完整原壁在全部边/顶点的同时源实现，能否排除 (2.2)–(2.4) 的非零实际胞腔源系统；(3.7) 的隐藏反应量和 (4.7) 的完整 Cauchy 预算目前均与它相容。

**下一单一决定：继续本轮首轮合流，不建议阶段性全停。** 在 A/B 的准确冻结全文到达后，优先检验其全边/顶点条件是否对下列已经完全写出的、尚未被局部矩使用的非局部输入给出限制：
\[
q_* = q_j\text{ 于相应暴露弧},\qquad
S_*q_*=p\text{ 于整个 }\Omega,\qquad
U_j=p-S_jq_j\text{ 于整个 }Q_j.
\tag{6.1}
\]
具体检验量是每个异色对的 (3.7) 之局部胞腔版本，以及 H为空时仍需处理的 (2.2) 全边 Cauchy 同时实现；不能仅以 c=0、局部 jet 相消或 (4.1) 再表示作为通过。若作者提供的条件没有超出这些已展开恒等式，就准确记录这条接口未推进，而非重算更高阶 CGO 首项。这是下一次合流的可复核计算入口，**不是宣称已得到控制它的新定理，也不是本阶段已完成第二轮合流**。

## 7. 可复现性与证据限制

依次核对 (2.2) 法向、零延拓负号、(3.2) 中原 p 的 −F(d)、完整 Hankel 反Hermitian常数1/(8π)、(3.4) 的全平面弱配对、(3.10) 的一维三角积分，以及 (4.3) 的 ζ²、(4.2) 的负号、(4.5) 的两端指数与 (4.6) 的截断体项。全部为解析计算，没有数值模型、配点、物理参数优化或辅助散射。

读取/哈希与复用范围见 READ_LEDGER_001.json。没有 memory/search 调用或直接写库；这是依当前明确持久化边界保存的文件成果，不声称 native memory 成功。本 main 未调 Goal、Git、共享服务、其它角色或 verifier。后端权重身份 UNKNOWN；requested gpt-6-astra/ultra 不等于权重认证。
