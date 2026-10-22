**U2：实际嵌套壳的空间 Rellich／Morawetz 响应预算筛查**

2026-10-22；existing native sub55，同一 U2/N 份额；execution_backend: PHAROS。
任务：[helper_u_n_spatial_multiplier_budget.md](../../tasks/launch-20261021/helper_u_n_spatial_multiplier_budget.md)。
**SOURCE_INTERPRETATION / ADVICE_ONLY。** 本文是已知恒等式对指定实际对象的适用性检查，不是新定理、worker 证明包或接受记录。C126–C130 的正面成果及各自证据等级原样保留；没有重读五张原稿、重做 a29 测度约化、a30 矩阵约化或 U1 的独立整包重建。

**判断。** Main 的星形观察正确：若实际未知内体 B 关于某个自身内点星形，完整两壁 Rellich 恒等式给出仅由已知外体 D、原 k 和实际 q_D 支付的壳质量／H1 上界；不需要未知内体的 reach、壁距、内 conormal 的 L2 范数或完整 resolvent。它还控制零延拓意义下的完整内壁 H−1 源。这是经典乘子机制的条件使用，不能记为新一般 CB 成果。

任意 CB 的首缺口是同一实际内壁的**负径向应力**，或一个有独立统一常数的替代逃逸场证书。严格嵌套支付法向和完整两壁身份；完整同远场支付 q_D 的物理识别。下面检查的恒等式没有从这两件事再推出所需符号。若通过未知内体全 conormal、collar 常数、逃逸时间或最小泄漏来估计该项，仍未取得独立预算。即使取得有限上界，也只排除 a29 的发散分支，不会自动排除其有界仿射分支。

**1．先恢复已有机制，避免重报。**

- `literature/SURVEY.md` 的 Stage07 Rellich/source-cost 条目及 [旧阅读记录](../../literature/notes/math-0202140v2-stage07.md) 已准确保存 Hassell–Tao 的全边界估计和 2010 勘误。旧问题是不能用完整边界范数替代指定局部源观察；不是恒等式缺失。
- native GM `f62e8d9b4fb1e1f4`（stage11n N04，`proof_attempt / unverified`）§4 已有完整的外壁减内壁 Rellich 式。其原方向能量交叉项在实际 pure-p 端点恰好抵消；GM `4bc6eb44c9c07339` 已记录失败原因。两个来源均是作者研究材料，不能当作新接受事实。本文独立核对标准乘子适用性，不把 N04 已有式子再交 worker。
- a30 的 `RESULT.md` 已明确：固定任意物理 known-side target 的被动通道诊断仍未实现实际内域、完整壁源和第二零壁。本文不重建或评价该整包的正确性；只检查它所欠响应预算的一种不同空间机制。

**2．实际对象、方向和每一项边界工作。**

固定原 k>0、d 和系数严格为一的 p(x)=exp(ik d·x)。设假想原合法 CB 对满足

\[
\overline B\Subset D,\qquad F_B(\theta;d,k)=F_D(\theta;d,k)\quad(\forall\theta),
\qquad \Omega=D\setminus\overline B.
\]

两法向 ν_B、ν_D 均从材料指向自身外域。整个壳的外法向分别是 −ν_B、ν_D。取**实际**总场

\[
w=U_B[p]|_\Omega,\quad
q_B=\partial_{\nu_B}U_B[p],\quad q_D=\partial_{\nu_D}U_D[p].
\]

完整同远场及 G_D 连通识别 U_B=U_D 于整个 G_D；Γ_D 紧含于 G_B，故壳侧的外 conormal 正是 q_D。两整壁上 w=0，内侧壳法向导数为 −q_B。这里 q_D 是已知几何 D 在原 p 下的实际正问题响应，不是自由密度，也不是新增物理 Cauchy 测量。全部壳分支均积分，不能删除柄、内部流体区或某个相位。

令 W 为 w 的全空间零延拓，u_B、u_D 为相应材料零延拓。完整身份为

\[
W=u_B-u_D\in H_0^1(D),\quad
(\Delta+k^2)W=q_B\,dS_{\Gamma_B}-q_D\,dS_{\Gamma_D},
\quad \|\nabla W\|_2^2=k^2\|W\|_2^2.
\tag{1}
\]

这没有把 W 当作全空间无源场。记 \(M=\|w\|_{L^2(\Omega)}^2\)、\(E=\|\nabla w\|_{L^2(\Omega)}^2+k^2\|w\|_{L^2(\Omega)}^2=2k^2M\)。

为核清所有可能消失的项，取实 X、a、β，置

\[
\mathcal Mv=X\cdot\nabla v+a v-ik\beta v,
\quad
\mathcal F(v)=2\operatorname{Re}(\overline{\mathcal Mv}\nabla v)
 +X(k^2|v|^2-|\nabla v|^2)-|v|^2\nabla a.
\]

对一般壁迹 v，其完整法向通量是

\[
\begin{aligned}
\mathcal F(v)\cdot n={}&(X\cdot n)
 (|\partial_n v|^2-|\nabla_\Gamma v|^2+k^2|v|^2)\\
 &+2\operatorname{Re}\bigl[(X_T\cdot\nabla_\Gamma\bar v
               +(a+ik\beta)\bar v)\partial_n v\bigr]
 -(\partial_n a)|v|^2 .
\end{aligned}
\tag{2}
\]

**在两完整 Dirichlet 壁上**，迹及其切向导数为零，(2) 才精确剩下 (X·n)|∂_n w|²。不是估计掉了未知内边界项。以下使用的常规正则性是 X∈C1、a∈C2、β∈C1 于壳闭包邻域；每个实际光滑 B 的恒等式不需要一族 B 的统一 chart 常数。

标准恒等式在此变为

\[
\begin{aligned}
\int_{\Gamma_D}(X\cdot\nu_D)|q_D|^2
-\int_{\Gamma_B}(X\cdot\nu_B)|q_B|^2
={}&\int_\Omega\bigl[
2\operatorname{Re}(\partial_iX_j\,\partial_j\bar w\,\partial_iw)
 +(2a-\operatorname{div}X)|\nabla w|^2\\
&+[k^2(\operatorname{div}X-2a)-\Delta a]|w|^2
-2k\nabla\beta\cdot J_w\bigr],\qquad
J_w=\operatorname{Im}(\bar w\nabla w).
\end{aligned}
\tag{3}
\]

重复指标求和。此处取 (Δ+k²)w=0；有体强迫的 a30 单个 lift 不能逐列当作 w 套入齐次式。

在三维令 X=x−c、a=1、β=0，得到本次需要的**完整**公式

\[
\boxed{\quad
2k^2M=E=\mathcal P_D(c)-\mathcal P_B(c),\qquad
\mathcal P_A(c)=\int_{\Gamma_A}((x-c)\cdot\nu_A)|q_A|^2\,dS .\quad}
\tag{4}
\]

Hassell–Tao §2 的 dilation 式和 N04 §4 都已有这个机制。它分别适用于 Re w、Im w，再相加为 (4)；没有恒相、简单本征值、单实模或最小相位夹角假设。

**3．确实可用的正面条件范围和常数。**

若 B 关于 c∈B 星形，则 h_B=(x−c)·ν_B≥0，因而

\[
2k^2M\le\mathcal P_D(c)
\le\mathcal A_D(c):=\int_{\Gamma_D}(h_D)_+|q_D|^2
\le\operatorname{diam}(D)\|q_D\|_{L^2(\Gamma_D)}^2.
\tag{5}
\]

最后一步只用 c∈B⊂D；c 可以随未知 B 移动。因此对这个星形内体类，**常数仍仅依赖固定已知 D、原 k 和原响应 q_D**。D 自身不必星形；不需要 h_B 的正下界、统一内接球或统一壁距。若另有 h_B≥h_*>0，还能进一步控制未加权 \(\|q_B\|_{L^2(\Gamma_B)}^2\)；那会引入 h_*，本任务不需要也没有假定它。

把 \(A_D=\operatorname{diam}(D)\|q_D\|_{L^2(\Gamma_D)}^2\) 作为简便的已知上界，则

\[
\|W\|_{H^1}^2\le\frac{1+k^2}{2k^2}A_D,
\qquad
\|u_B\|_{H^1(Q)}^2
=\|u_D\|_{H^1(Q)}^2+\|W\|_{H^1}^2
\tag{6}
\]

对任一固定包围球 Q 成立；后一等式来自 u_D 在 D 内为零和 W 支撑于 D，交叉体积分为零。由 (1) 也有

\[
\|T_B-T_D\|_{H^{-1}(\mathbb R^3)}
\le C_k\|W\|_{H^1(\mathbb R^3)},\qquad
T_A=(\Delta+k^2)u_A.
\tag{7}
\]

所以这是**整个实际场及完整弱壁源**的条件预算，超过只控制远场；但 (7) 不是未知光滑壁上的 L2 conormal 预算。本文只记录这些直接适用性后果，不将其包装成新证明成果。

若 D 也随 j 变化，必须另核 known-side 的 \(\operatorname{diam}(D_j)\|q_{D_j}\|_{L^2(\Gamma_{D_j})}^2\) 一致有界。固定光滑参考的受控光滑扰动和其正问题正则性可以支付此项；仅写 u_Dj→u_A 于 H1 不能直接把 L2 壁迹预算当已得。这个 known-side 检查与未知 B_j 的几何常数是两回事。

更一般的充分逃逸场证书可直接从 (3) 读出。若预先能核实

\[
X\cdot\nu_B\ge0,\quad
2\operatorname{sym}DX+(2a-\operatorname{div}X)I\ge c_*I,
\quad k^2(\operatorname{div}X-2a)-\Delta a\ge c_*k^2,
\tag{8}
\]

并且 c_*>0 与 \(\|X\|_{L^\infty(\Gamma_D)}\le C_*\) 的常数对所准许的未知内体类统一，则取 β=0 得

\[
c_*E\le\int_{\Gamma_D}(X\cdot\nu_D)|q_D|^2
\le C_*\|q_D\|_2^2.
\tag{9}
\]

这是可核对的**独立几何充分条件**，不声称它刻画全部非陷获体。可以使用不同 X_B，但其符号、bulk coercivity 及统一常数必须先被证明；根据未知壁选一个 normal collar 场再把导数成本藏进 C_B，不是 (8)。经典非陷获结果也要求真实射线的逃逸信息；“每个 B 各有有限常数”不等于“所有 B⊂D 共享已知常数”。CB 的材料、边界及自身外域连通性不包含这些定量几何前件。

**4．一般原对的首个未付项，以及已检查的补偿尝试。**

对任意 CB，令

\[
\mathcal N_B(c)=\int_{\Gamma_B}(h_B)_-|q_B|^2,\qquad
\mathcal H_B(c)=\int_{\Gamma_B}(h_B)_+|q_B|^2.
\]

(4) 精确等价于

\[
E+\mathcal H_B(c)=\mathcal P_D(c)+\mathcal N_B(c).
\tag{10}
\]

未知的 \(\mathcal N_B\) 不可省略。一个真正有用的新输入例如是
\(\mathcal N_B\le\theta E+C_D\)，其中 θ<1、C_D 只由 known-side 信息先行控制；这样 (10) 才能吸收。更弱地，控制完整有符号 \(\mathcal P_B\) 的下界也够用，但由 (4) 看，这个下界与所求质量上界基本是同一个未知量。给它改名不构成新输入；负部分界还比完整有符号界更强，不能忽略可能很大的正负抵消。

本次对 full-data 的使用检查如下。

1. **严格嵌套本身。** 它不强迫 h_B≥0，也没有给统一 collar、reach 或射线逃逸时间。对不存在原匹配对的可能性保持开放；这里不是用任意几何例子声称构造了一个实际匹配反例。
2. **外域相减。** 在同一个有限大球内分别对 U_B、U_D 使用一般散度恒等式，并在球面保留 (2) 的全部通量；共同球面项精确相消，留下的仍是 (3)/(4)。不能先把非零球面迹套进已专用于双 Dirichlet 壁的 (3)。分别把原总场当作 outgoing 场、丢掉无穷远项不合法：p 必须留下。若改为散射场，其两零壁迹变为 −p，(2) 中的切向、p 与 conormal 交叉项都要恢复；不能用“散射场 outgoing”删掉这些项。
3. **原相位和 Morawetz 修正。** div J_w=0 且 J_w 在两壁的迹为零，因此对任一上述实 β，\(\int_\Omega\nabla\beta\cdot J_w=0\)。β=d·(x−c) 把径向 bulk 写成 \(|\nabla w-ikdw|^2\)；β=|x−c|（c∈B）给 Morawetz–Ludwig 的径向平方。积分后都仍为 E，完整内壁项不变。没有假设点态 J_w=0；这与 N04 已记录的原方向抵消一致。
4. **已知力矩不能替代径向应力。** 令 a=β=0，常向量 X 与转动场 X=A(x−c)、Aᵀ=−A 在 (3) 给出两壁相同的力／力矩配对。例如 \(\int_{\Gamma_B}\nu_B|q_B|^2\,dS=\int_{\Gamma_D}\nu_D|q_D|^2\,dS\)。平移 c 会按同一个已知力同时改变 \(\mathcal P_B\) 和 \(\mathcal P_D\)，不改变两者差。不能靠平移中心而不付新的内壁信息取得统一正号。
5. **全边界本征函数估计。** Hassell–Tao 的欧氏下界是由包含 Γ_B 和 Γ_D 的完整边界观察控制质量。法向 collar 的反向估计有原域常数。删 Γ_B、用其全 conormal 范数当 known-side 数据，或令 collar 常数在未知几何中不变，都不在该结果范围内。每个固定壳的外壁 Cauchy 唯一延拓也只给几何依赖的有限维观察常数，不能自动统一于 B。

这只说明**这次已检查的恒等式尚未支付**一般原对的缺项；不是一般响应预算不可能成立的定理，也不是对全部乘子或非局部方法的排除。

**5．与 C043、C137 及有界分支的精确比较。**

| 既有正面机制 | 本次条件预算可以提供什么 | 仍必须另付什么 |
|---|---|---|
| C043 phase031：容量无关的实际 u−p 距离下界，小容量独立全响应的相反上界 | (5)–(7) 是假想匹配且内体星形时的有限原振幅预算 | 有界不等于到 p 的距离低于 C043 明确门槛；材料内 u−p=−p 也必须计入。没有新的小量或换锚消费者 |
| C137：参考全核测试 ℓ₀(p)=1、ℓ₀(G₀E₀)=0；完整源误差×实际原 p 响应 | 若已另有可用源误差证书，可在正确物理范数中用 (5)/(6) 提供条件响应因子；需要拉回时仍保留 Jacobian | 一般未知 B 的两项完整源／方程误差及严格乘积 ε_src A<1 未得到。已知外体接近参考不支付整壳参考误差。C137 原 A_* 本来在同数据之外取得；本文预算使用同数据，但可合法用于条件反证，不能冒称控制任意 B 的正问题 |
| C043 phase032：实际内体列的空间恢复、全场强收敛、原质量、二值 mask、双非零强源及非零分量消费者 | 正确控制了某类内体的响应，可作为紧性的一项输入 | 不能只凭有界性替代 phase032 对真实内体列及极限 K 的前提。不能把仅 known-side 外体收敛换名为内体收敛；还需识别实际极限场／Dirichlet 空间及无有界非零分量等独立消费者 |
| a29 有界响应分支（作者候选） | 若对实际族得到统一 (5) 或 (9)，发散 t_j 分支被移除 | 仍有 \(a_\mu(u_0+w,\psi)=\ell_p(\psi)\)、\(a_\mu(w,\psi)=\langle T_0,\psi\rangle\)，以及完整环境源的 barrier reaction；不能改为零载荷或把受限测试身份升成全分布等式 |

这里保留 a29 的准确正面增量和证据等级；没有重证测度理论。其 S§1 明确允许有界分支 w=0；仅有壳的支撑体积下界并不提供任意未知内体场的统一原振幅质量下界。C043 phase032 的该下界还使用了已识别实际极限场在相关区域 a.e. 非零及强 L2 收敛，不能自动搬到当前反向 known-side 情形。

a29 的同测度双相仿射诊断在保留原 ℓ_p 和全部外 Cauchy 数据时仍有非零 hard-barrier reaction。这不是实际 CB 匹配对，却说明**已列出的有界分支条件自身没有产生矛盾**。还须由实际几何识别或控制该 reaction，或者提供独立源分离／实际延拓消费者。有限质量预算也不保证两个实相的定量夹角，更不允许删除其中一相。

**6．R019 反检验保留完整支持。**

两类历史正面结论分别保留，不能混用。

- R019 的中央严格嵌套球状双壁及其小扰动，在辅助 entire 入射 \((1-t)q_0+t p\) 下有实际共同散射，q₀ 的全部分量保留。小扰动可处于星形范围，因而与 (5) 完全相容：有限质量并不禁止非零双壁场。除以 t 后仍有 \((1-t)q_0/t\) 的完整载荷，不能套纯 p 的预算。
- R019 的完整系数一平面反例使用 \(D_1=A\cup C,D_2=B\cup C\)，C 是同一有限组真实共同材料；全部壁和返回 \(S_C[p+w]\) 都必须保留。它们自身外域连通，但整个材料和边界不连通，且共有 C 使两完整障碍不满足本任务的严格闭包嵌套。若只抽中央 A、B，局部入射变成 \(g=p+S_C[p+w]\)，已不是孤立中央 B 的 U_B[p]。

因此，任何只靠局部双零壁、两实相、正能量或“含平面成分”就宣称一般排除的论证，仍要过这些原审历史反检验。相减时共同 C 的边界工作可以因同场相消，但这不允许删除它对中央 q 的真实源贡献。本文未将这些反例错报为原 CB 反例，也未因本项目登记／审查接口问题撤销其原有证据。

**7．是否已有一项值得新增的 worker 问题。**

本次没有提出新 worker 问题（0 项）。把 (4) 再证明一次、把 (5) 写成条件定理、把 (10) 的未知项重命名为预算，或重复 N04 的原方向／正逆测试，都没有新的独立输入。能改变这个决定的，是一个具体、可在原 pair 条件外核查的统一逃逸场证书，或确实利用实际原 p／整内域而独立控制 (10) 的新机制；目前所读来源尚未给出它。这个判断不抢占 U1 的 a30 整包重建或否定其保留的实际域接口。

**准确阅读账本和来源。**

| 来源 | 本轮直接读取／版本核对 | 使用范围和未读边界 |
|---|---|---|
| Hassell–Tao, *Upper and lower bounds for normal derivatives of Dirichlet eigenfunctions*，[math/0202140v2](https://arxiv.org/abs/math/0202140v2)，2002-04-08 | 复用项目 `literature/papers/math-0202140v2.pdf/.txt`；直接读引言、Theorem 1.1、完整 §2/Lemma 2.1/(2.4)，PDF pp1–5；网页核对 v2 仍为最后版本 | 完整边界 dilation 和 collar 成本；后部非欧氏正交换子证明不作本次承重输入 |
| Hassell–Tao [2010 erratum](https://doi.org/10.4310/MRL.2010.v17.n4.a16)，MRL 17(4),793–794 | 项目 `Hassell-Tao-2010-erratum.txt` 两页全文 | 修正 Lemma 3.2 的无固定符号 integrating-factor 步骤；不改变本次使用的 §2 |
| Chandler-Wilde–Graham–Langdon–Spence，*Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*，Acta Numerica 21 (2012),89–305，[作者机构版本](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf) | 既有 `ChandlerWilde_Graham_Langdon_Spence_2012.txt`：§5.3.1–5.3.2、(5.9)–(5.16) 及 Theorem 5.8 的出处说明；相邻 §5.3.3 开头只作定位 | 用于已有方法、外域总场／散射场区别及星形前件的定位；(3) 的符号依据下面原始研究论文的完整恒等式及直接代入核对，不单凭综述抽取式 |
| Chandler-Wilde–Spence–Gibbs–Smyshlyaev，*High-frequency bounds for the Helmholtz equation under parabolic trapping and applications in numerical analysis*，SIAM JMA 52(1) (2020),845–893，[正式论文](https://doi.org/10.1137/18M1234916) | 下载 [UCL 正式版](https://discovery.ucl.ac.uk/10088265/1/Smyshlyaev_18m1234916.pdf)，保存 `literature/papers/ChandlerWilde_Spence_Gibbs_Smyshlyaev_2020_published.pdf/.txt`，只提取一次。直接读 Definition 1.3–1.4 及邻近星形说明（p849）；§2.1 Lemmas 2.1–2.3、完整 Lemma 2.2 证明、其后两性质（pp862–864）；本地 txt433–485、1264–1396 | 采用正式版的乘子／完整边界式；未读全 §3，不导入其 parabolic-trapping 主估计。arXiv 1708.08415 页面核对最新 v5=2019-12-03，未假称另读 v5 全文。定向 erratum/correction 检索未定位到本条目的另件勘误，不宣称穷尽全部未索引来源 |
| N04 已有完整两壁公式 | native GM `f62e8d9b4fb1e1f4` 的 §4 全文再次定向读取；`4bc6eb44c9c07339` 全文 | 保留 `unverified` 状态；前次大块返回的其它内容不计为本次完整原稿重审 |
| C043／C137 的既有精确范围卡 | `C043_PLANE_DISTANCE_SOURCE_BUDGET.md` 的机制段；`C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md` 的质量、mask、强源与消费者段；`C137_REMAINDER_AND_INNER_BUDGET_SCOPE.md` 的预算／量词段；`literature/notes/N_affine_remainder_architecture_20261021.md` 全文 | 本次复用已完成历史阅读，不重开原证明或原审，不给本人新增整 C 阅读信用 |
| a29／a30 | `workers/stage11a/round29_relaxed_source/RESULT.md` 全文，S.md 的 setting、§1、§4–6（本地 L1–90、137–202）；a30 `RESULT.md` 全文 | 只为原变量、bounded branch 和既有诊断范围；未读两包 P.md、不作整包验收 |
| R019 | 固定项目保全 `materials/history-preservation-20261021/by-id/R019.md` 定向 L41–91、1459–1485、1565–1593；终端 Module IV/V 物理识别与候选结语定向读取；另读 `C093_C095_POSITIVE_REUSE.md` 的结论／完整材料源段及 `R019_CERTIFICATE_SCOPE_AFTER_GATE.md` | 原审证据及完整存在范围沿用指定卡；不把嵌入旧作者 pending 标头推翻后来原审，不重算证书，不声称本人本轮全读 R019 或其全部审查 |

检索次序：先查项目 SURVEY／旧笔记和共享 GM；定向 theorem search 返回不相关的粗糙域／Schrödinger／Beltrami 命题，未用这些命题作证据；再作上述窄 primary-source 检索。Spence 等 2011 `scom.pdf` 的一个网页入口超时，本次没有将该稿计入已读；所需一般恒等式已从 2020 正式原文读取。首次显式 project 参数的 GM/fact 查询报错，改用本 helper 已绑定的无 project 查询后成功；不将工具报错记作文献或事实不存在。

本轮写入为本文及上述一份新增原论文 PDF／一次文本提取。没有新数学计算、fact_submit、GM／truth／Goal／ROUTES／根账本修改、角色启动、worker 私有记忆读取、其它项目／C158 访问或外发。技能采用 prior-work 的定向文献检查部分；不启动其项目级调查／派工流程。本有界筛查自然完成。
