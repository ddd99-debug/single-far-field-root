# W2 finite theorem and original exact target

Author claim: W2_FINITE_STEP_PROVED relative to the explicit frozen W1 and historical interfaces in PROOF section0. Independent W2 review remains pending. The original complete target follows verbatim, with its source proposal status retained.

## statement

# W2 候选定理：自由幅度、有限频率与同一实际端点

STATUS = PROPOSAL_NOT_NATIVE_VERIFIED
本文件提供待严格推导、反检验和审查的路线。继承 W1 的公开独立 correct，但不把其受阻的 native 工作流视为已完成。不得把本文件的公式直接登记为新事实。

## 0. 精确问题和当前量词

固定 W1 单次新联合初始化见证 D⊂⊂B，原 k>0,d，p=exp(ik d·x) 且系数一。固定 W1 的实际状态和同一对实光滑 (φ,r)，以及它们全部已付的有限阶价格。其支撑在本实例非零 q_D 图册内，r 对真实 dS 严格零均值。

记
\[
R=\operatorname{Obs}(U_B-U_D),\quad e=\|R\|_X>0,\quad
T=eV/(2\|V\|_X),
\]
\[
K=\mathcal K_D(\varphi,r)
=\operatorname{Obs}[E_D^+(q_D\varphi)+(i/4)E_D^+(r/\overline q_D)].
\]
输入是 \(\|T\|_X=e/2\)、\(\|R+K-T\|_X\le3e/128\)，以及 W1 五项资格和完整正余量。

原空间
\[
X=H^2(\{50/k<|x|<52/k\})\oplus H^2(S^2),\quad
Y_+=H^2(\{46/k<|x|<54/k\})\oplus H^2(S^2).
\]
球面分量完整 FF4，物理面积和范数严格沿用 W1。所有材料起点在 |x|<44/k。

W1 的 n,h 和控制见证是有限存在性选择，未给数值几何。本轮 N_*、τ_* 也是由这个实例的前向常数定义的有限公式；无具体数值计算不得称 CERTIFIED_NUMERIC。

## 1. 先解决两个容易偷换的接口

### 1.1 范数

N37 原 X 是固定复观察集上的 sup 范数；它不等于本轮 X/Y+。必须从 N37 完整物理核重建对应估计，或证明带实际常数的合法有界桥接。

优先直接使用 X/Y+ 值的完整 Poisson/FF4 核。对观察空间变量和球面角变量取至二阶导数，保留整个角球及整个体环带。源变量上构造有界 C^8 测试族以消费 N37 二阶计算，并构造有限 C^9 族以作九次非驻相积分分部。可以使用 Bochner 积分或先逐导数估计再积分；每个空间、常数和观察间距须给出。不能从弱远场小量免费恢复近场或强范数。

目标是以下一般 t 估计在 Y+ 成立，从而可限制到 X。若只能在 X 证明，要明确重写后续 Y+ 范围，不宣称未付强范数。

### 1.2 实际完整形变映射

令
\[
\mathscr O(\rho)=\operatorname{Obs}(U_{D_\rho}-U_D)
\]
为同一完整材料的真实法向图响应；外壁 B 不动。用整个截断自身外域、完整球面 DtN、原固定入射负载建立其在一个明确 C^1 图球中的解析性。完整逆包括全部隐藏流体、微通道和共振。

除了零点处 Taylor 常数，还须给稍小图球内的统一二阶导数上界 M_2，用于普通控制和振荡控制的混合项。由完整弱算子 Neumann 半径、真实 trace/观察界取得；不能用零点 Hessian 的单一界代替整个图球上的界。

一个可核对的候选前向公式如下。若同一缩小图球中完整算子满足 \(\|A(\rho)^{-1}\|\le2M_0\)、一二阶系数导数界为 L_1,L_2，固定完整观察图范数为 C_obs、原负载范数为 P，则可取
\[
M_2=C_{\rm obs}P[2(2M_0)^3L_1^2+(2M_0)^2L_2].
\]
须从完整逆的二阶导数公式证明其作用空间及适用图球；观察面处于变形支撑外，观察图因此固定。该表达保留全部度量、质量及原入射负载，不以无限维球的紧致性论证统一界。

## 2. 同一组载波、总补偿和正确符号

先处理 r≠0。完整消费 N37 修复证明的环带张量、实幅值及有限相位分解。选择负号 U_D 响应，以使残差 U_B-U_D 的变化为 +K。固定这一组载波和包络，不能随 N 重新选择函数族而不支付其半范数。

写
\[
h_N=\sum_j a_j^-\cos(N\vartheta_j),\quad
g_N=Hh_N^2+2h_N\operatorname{Re}\frac{\Lambda_D(q_Dh_N)}{q_D},
\]
所有除法仅在非零 q 的实际支撑邻域内形成，再按原构造零延拓。g_N 是总 h_N 的完整补偿，保留每个交叉载波和完整出射 DtN。

\[
W_N=D\mathscr O(0)h_N=-\operatorname{Obs}E_D^+(q_Dh_N),
\quad
Z_N=D\mathscr O(0)g_N+D^2\mathscr O(0)[h_N,h_N].
\]

在本轮空间重新证明固定前向常数下
\[
\|W_N\|_{Y_+}\le C_9N^{-9},\qquad
\|NZ_N+(i/2)\operatorname{Obs}E_D^+(r/\overline q_D)\|_{Y_+}
\le C_{\rm osc}/N,
\]
以及每个固定 j 的
\[
\|h_N\|_{C^j}\le A_{h,j}N^j,\qquad
\|g_N\|_{C^j}\le A_{g,j}N^{j+3}.
\]
C_9 只需要一个有限阶输入；本轮不需要 m_N 的正下界、单调性或未知逆函数 N(m_N)。

N37 对一般 t 的完整余项给出候选界
\[
\|\operatorname{Rem}(N,t)\|_{Y_+}
\le C[t^3N^5+t^4N^8+(tN+t^2N^4)^3].
\]
在 tN^3≤1 且图球条件满足时，归并为 C_nl t^3N^5。必须核对从历史观察空间转到本轮空间后此界仍成立及其常数；不得只引用已选 t_N 的极限式。

## 3. 自由幅度与单个实际图

固定正 α≤1，例如在既有规范化下取 α=1/2，再选 N。它不同于 ac6 已执行的外壁步长 a，不能混用记号。

令
\[
t=\alpha N^{-7},\qquad \tau=t^2/N=\alpha^2N^{-15},
\quad
\rho_p=t h_N+(t^2/2)g_N,\quad
\rho=\rho_p+\tau\varphi.
\]
这是一个真实实值法向图，不是两个物理响应之差。全部项使用起点同一个实际 q_D、Λ_D 和支撑。

完整解析映射给出的混合估计应为
\[
\|\mathscr O(\rho_p+\tau\varphi)-\mathscr O(\rho_p)
-\tau D\mathscr O(0)\varphi\|_{Y_+}
\le M_2\tau(P_1G_{p,1}+\tau P_1^2/2),
\]
其中 \(P_j=\|\varphi\|_{C^j}\)，
\[
G_{p,1}=A_{h,1}\alpha N^{-6}
+\tfrac12 A_{g,1}\alpha^2N^{-10}.
\]
若精确 Taylor 约定产生不同有限系数，应据实调整并重新支付。

由于 \(D\mathscr O(0)\varphi=-\operatorname{Obs}E_D^+(q_D\varphi)\)，总响应应满足
\[
\mathscr O(\rho)=-\tau K+\mathcal E_{N,\alpha}.
\]
核对所有号：目标在 U_D 增量中为 -τK，在残差中为 +τK。

待证明的可用总误差是
\[
\frac{\|\mathcal E_{N,\alpha}\|_{Y_+}}{\tau}
\le
\frac{C_{\rm osc}+C_9/\alpha+C_{\rm nl}\alpha}{N}
+M_2(P_1G_{p,1}+\alpha^2N^{-15}P_1^2/2).
\]
对 N≥1，可用前向定义的
\[
C_{\rm err}(\alpha)=C_{\rm osc}+C_9/\alpha+C_{\rm nl}\alpha
+M_2P_1(A_{h,1}\alpha+\tfrac12A_{g,1}\alpha^2)
+\tfrac12M_2\alpha^2P_1^2
\]
把右侧上界为 C_err/N。各常数在选择 N 前已定义，允许严重依赖本实例、r、φ；不得定义成“成功控制的最小价格”。

这个选择的意义是：在固定有限 C^6 精度下，泄漏、非线性和几何误差同时具有可处理的幂次；不再把实际步幅绑定到可能超代数小且没有下界的 m_N。

## 4. 完整几何预算先定，再选择有限 N_*

从冻结实例的严格余量前向构造 δ_geom>0 和 τ_elig>0。至少支付：

- 全壁图扩张、Jacobian、法向、真实面积、逆映射和重图；
- 材料、完整边界和自身外域的连通性；嵌套、连通壳域、原拓扑；
- 与固定 B 的正间距、支撑到其它壁片/通道口/保护区域的实际距离、reach 和微几何半径；
- 完整内外弱逆的合法邻域及强 collar 估计，绝不以外壁逆替代内壁逆；
- 实际 q_D 的值/一阶导数拉回控制，原横截零的邻近持续性和非零支撑环带；不能把原零点坐标硬指定不变；
- W1 的五项资格，尤其残差正性、e_*、角度和余量在路径上的保持；
- 全部原物理字段与完整 FF4，保持同一单位平面波。

可将这些条件归结为实际图 C^6 上界和 τ 上界，但必须给产生 δ_geom、τ_elig 的完整正阈值列表及其来源。不能仅说“连续所以小一点”而省略内逆/微几何价格。

\[
G_j(N)=A_{h,j}\alpha N^{j-7}
+\tfrac12A_{g,j}\alpha^2N^{j-11}
+\alpha^2P_jN^{-15}.
\]
因此 N≥1 时
\[
G_6(N)\le C_{\rm geom}(\alpha)/N,\quad
C_{\rm geom}=A_{h,6}\alpha+\tfrac12A_{g,6}\alpha^2+\alpha^2P_6.
\]

在有限载波/核估计的起始门槛 N_0 及实际图球门槛纳入后，候选选择形式为
\[
N_*=1+\left\lceil\max\left\{
N_0,1,\frac{128C_{\rm err}}e,
\frac{2C_{\rm geom}}{\delta_{\rm geom}},
\left(\frac{\alpha^2}{\tau_{\rm cap}}\right)^{1/15}
\right\}\right\rceil ,
\quad
\tau_{\rm cap}\le\min(1/4,\tau_{\rm elig}).
\]
若某一额外资格给出另一幂次门槛，应加入同一有限 max，并证明交集非空。所有阈值都来自已固定状态，不依赖尚未证明成功的 N_*。

此处允许符号前向常数，不允许把“首次发现实际更新成功的 N”当作唯一未解释的选择器。N_* 必须由已付不等式保证成功。

## 5. 全路径和真实端点

使用同一原壁图
\[
\rho(u)=u t h_N+\frac{u^2t^2}{2}g_N+u^2\tau\varphi,
\qquad 0\le u\le1.
\]
各项绝对范数受 G_j(N) 控制。整个材料由同一个合法 ambient isotopy 运送；必须验证全路径图球、逆、间距及实际 conormal 资格。

不要求、也不得从端点结论推出残差全程单调。u tW_N 和 u²τ 主项尺度不同。应直接估计全路径绝对残差变化及角度，再消费起点严格余量。

端点
\[
R_{\rm new}=R-\mathscr O(\rho)=R+\tau K-\mathcal E_{N,\alpha}.
\]
若 \(\|\mathcal E\|_X\le\tau e/128\)，则 W1 输入给
\[
\|R_{\rm new}\|_X
\le(1-\tau)e+\tau e/2+3\tau e/128+\tau e/128
=(1-15\tau/32)e.
\]
而 \(\|K\|_X\le195e/128\) 给
\[
\|R_{\rm new}\|_X\ge(1-49\tau/32)e>0
\quad (0<\tau\le1/4).
\]
这是原始完整 X 中的实际下降，并保留正残差；不构造精确同远场对。

外壁 B 固定，因此其 V、m_B、W_B 不变；端点 e 下降将保留光学占据充分不等式。新内壁的 q 图册、完整逆和控制价格仍须在更新后正确解释，不能据此自动重复同一个 K_D。

## 6. r=0 的普通分支

若 W1 选出的 r 为零，不施加无用的高频背景。令 ρ(u)=uτφ，使用同一完整解析图球与真实几何预算，证明
\[
\|\mathscr O(\tau\varphi)-\tau D\mathscr O(0)\varphi\|_{Y_+}
\le M_2\tau^2P_1^2/2.
\]
前向选定一个正 τ≤1/4，同时满足上述误差≤τe/128、τP_6≤δ_geom/2 和全部 τ_elig 条件。给明确有限 min 公式，处理零范数而不除零。其余端点与范围结论相同。

## 7. 有限费用与 W3 边界审计必须一起交付

输出对同一实际图/路径的完整费用表，包括每个固定 j 的 G_j、实际弱逆/强 conormal、法向面积和重图、零与支撑环带的剩余余量。保留 C_Q、β、Bhat、q 最小值、完整内逆及 α,N_* 的实际依赖。

这个多项式选择只保证约定有限阶（例如 C^6）在 N 增大时变小。j≥7 的 G_j 不普遍趋零；有限 N 下每阶都有限，不等于所有阶同时可求和。原题要求的 C∞ 极限没有因此获得。

同时分析下面一条首个后续箭头：
“这一次真实更新能否在同一可重复类别中得到下一步的定量控制，且跨步残差衰减和全部几何费用相容？”

必须分别回答：
1. 哪些资格在端点保持，哪些常数需重建；
2. 是否有下一步方向/价格的控制，还是只有本次固定数据的有限性；
3. τ_* 是否只有本实例下界；是否知道沿可能轨道的总推进量或费用可求和；
4. 为什么不能把 G_j 的有限性或当前正 τ_* 当成无限迭代证书。

本轮主成功是同一冻结起点上的有限真实更新及其完整费用。没有跨步统一性时，标 W2_FINITE_STEP_PROVED、W3_OPEN，不写“一般反例已接近完成”，不声称旧 Xi 或 T_QN 有进展。

## 8. 研究失败时必须定位什么

先检验上面范数桥接、统一 Hessian、有限 N 幂次以及全路径资格。如果其中一条不成立，给具体反例/缺失假设/量词冲突；保留已证明部分并尝试本实例内的有依据修订。

只得到沿 N37 原序列的某个正下降步，可登记为较窄子结论，但不能因此将本轮显式有限窗口与费用目标标完成。推导后仍无法闭合，则提交精确第一缺口及已检验的选参表，不以运行时长或文档数代替数学判断。
