**局部 Gevrey 边界输入：原始来源与移动实际壁的适用性**

2026-10-22 UTC；sub62；execution_backend: PHAROS；**ADVICE_ONLY**。
执行 [指定有界任务](../../tasks/focus-review-1200-20261022/HELPER_LOCAL_GEVREY_BOUNDARY_SOURCE.md)。本卡是来源与适用性意见，没有提交或证明一个新的项目事实。

**结论：找到了比 Neumann 压力类比更直接的原始局部 Dirichlet 来源。** M. K. Venkatesha Murthy，1961，pp.355–370，给出半球局部边界 Friedman-class 正则性定理，并写出带系数导数常数、缩域距离和有限起始解范数的阶乘递推。取权重 \(M_n=(n!)^s\) 即与这里的 Gevrey 阶数相容。其局部性允许远处障碍仅为 \(C^\infty\)。这提供了一个具体、可信的新扰动证明入口；**R2A15 的移动族 M1、完整核的一致常数及后续 chart/DtN 范数尚未因此自动成为已证结果。**

最值得保留的三点是：

- 变化壁拉平后，切向导数重新保持零 Dirichlet 迹；真正要估计的是系数交换子。Murthy 的递推正面处理这种问题，不要求继续使用保持球面的旋转。
- 全局远处几何通过一个固定有限阶解范数进入局部估计。该范数可由完整出射逆及其小形变稳定性支付；不能删掉逆范数，也不能宣称对口宽趋零或共振退化一致。
- 非齐次局部迹、相隔的完整 Green 核及 FF4 核有可核查的归约。它们不是“光滑尾核必为 Gevrey”的推断。q 坐标逆、实际面积和宽度费用仍须在同一族上逐项量化。

原 C127 的 fixed-profile 正面信用完整保留。R2A15 作者 finding **793848abe28a9f34** 仍为 unverified；本卡不修补或提升 R2A14，也不判断 a40 当前审核结果。先前强 collar 卡的结论保持。

**本次所问的精确对象。** 保留 R2A15 S 的独立类 (G0)–(G3)：\(s>1\)，输入宽 \(\rho>0\)，\(|f\circ x_*|_{s,\rho}\le\delta\)，支撑在预先固定的保护环带；一个有限正口宽实际体、所有间距及原 \(k,d,p=e^{ikd\cdot x}\) 先固定。所需为

\[
 \sup_f |q_f\circ X_f|_{s,\rho_q}\le C_q,
 \qquad X_f=(\operatorname{Id}+f\nu_*)\circ x_* ,             \tag{M1}
\]

以及整个指定观察集合上的核版本。\(\rho_q,C_q\) 必须由独立输入控制。这里的 \(q_f\) 是完整外域原单位平面波的实际标量法向导数；不是任意局部解、通量密度或自由边界载荷。

**已先读的 Kukavica–Vicol 来源。**

Igor Kukavica、Vlad Vicol，*On the analyticity and Gevrey class regularity up to the boundary for the Euler Equations*，**arXiv:1007.2012v1，2010-07-13**。[原始版本](https://arxiv.org/pdf/1007.2012v1)；[版本页](https://arxiv.org/abs/1007.2012)。版本页仅列 v1；关联期刊 DOI 为 10.1088/0951-7715/24/3/004，期刊排印本没有另读。

实际可用位置：p.3 的垂直拉平 (2.3)；pp.4–5 的 Definition 2.1、(2.10)–(2.12)、Remark 2.2；pp.11–17 的 §5，特别是 (5.19)–(5.20)、Lemma 5.1、(5.25)–(5.37)、(5.38)–(5.52)。其对象为小系数扰动的 Neumann 系统，要求 \(A_{33}=C_3=0\)，法向递推还使用系数与法向坐标无关的结构。Lemma 5.1 的有限 \(H^2\) 估计没有在该文内展开证明。Lemma 5.2 的吸收选择为

\[
 \eta=\tau/\tau_*,\qquad
 \varepsilon_n=(1+4C_*)^{-1},\qquad
 \tau\le\varepsilon_n\tau_* .                            \tag{KV}
\]

来源确实保留 \(H^4\)、\(W^{3,\infty}\) 的有限低阶解项；它没有提供本题的出射逆。其高阶卷积吸收、法向导数权重及 chart 半径损失可借鉴；不能把 Neumann 边界项改名为 Dirichlet 后直接套用。

一个需要另行核算的单位问题：由其 (2.10)–(2.11) 本身，在固定内缩深度 \(a>0\)、\(|\alpha|=m\ge3\) 上读出的量是

\[
 \|\partial^\alpha v\|_{L^2(\Omega_a)}
 \le \|v\|_{X_\tau}\,(a\tau)^{3-m}
       \varepsilon_n^{-\alpha_3}(m-3)!^s .                \tag{1}
\]

这是本卡对定义的直接解释：转换到固定真实 patch 后必须带回 \(a\) 和法向导数权重，再支付有限 Sobolev/trace 阶数。不能只从文中“radius”一词把 \(\tau\) 无条件当成 M1 的物理切向宽度。此处没有断言原文定理错误。

**新读的直接边界来源及精确数学接口。**

M. K. Venkatesha Murthy，*A remark on the regularity at the boundary for solutions of elliptic equations*，**Annali della Scuola Normale Superiore di Pisa，serie 3，15(4)，1961，355–370**。[出版社档案页](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/)；[原始扫描全文](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf)。本次读取的是原始期刊扫描，不是后文转述。

其 p.356 的权重条件是

\[
 {n\choose j}M_jM_{n-j}\le C M_n .                        \tag{2}
\]

本卡核对：\(M_n=(n!)^s\)、\(s\ge1\) 时左/右权重比为 \({n\choose j}^{1-s}\le1\)。所以这个具体序列满足条件，无须新增权重假设。

**原定理位置与内容：pp.359–360，无编号 Theorem。** 在半球 \(\omega_{R_0}\) 及其平面面片上，阶数 \(2m\) 的椭圆算子和边界算子组成 p.359 (2) 定义的 admissible system。系数属 \(C\{M_n\}\)，\(Au=F\) 的源属 \(C\{M_n\}\)，\(B_j u=g_j\) 的数据属 \(C\{M_{n-j-1}\}\)；则光滑解局部属

\[
 C\{M_{n-2m+\lfloor\nu/2\rfloor+1}\}
 \quad\text{直到平面边界。}                              \tag{3}
\]

\(\nu\) 是空间维数。取 \(\nu=3,m=1\)，输出正好是 \(C\{M_n\}\)。Dirichlet 对应 \(B_1=\operatorname{Id},B_0=0\)，并不是再加一个 Neumann 条件；需要的是局部 \(H^2\)/\(H^{3/2}\)-trace 估计的 admissibility。\(g_1\) 的序列是 \(M_{n-2}\)，不能在指定宽度上不经处理就当成无损 \(G^s\) 输入。

原证明可定位的定量部分：p.360 定义 \(N_{R,k}\)；Lemma 3.1，pp.361–365，(8)；Lemma 3.2，pp.365–366，(12)；法向导数归纳，pp.367–369，(15)–(21)；p.370 的点态估计。\(N_{R,k}\) 含 \((R-r)^{2m+k}/[M_k]\) 的权重；阶数为 k 时仅移动 \(h=(R-r)/(k+1)\)。其切向增长常数可以取

\[
 N_{R,k}\le M\lambda_T^k,\qquad
 \lambda_T=(3C_5+1)(H_2R_1+1),                           \tag{4}
\]

法向导数递推使用

\[
 N_{R,p,q}\le\overline M\,\overline\lambda^{p+q}\theta^p,
 \quad
 \theta\le\min\{1/2,(16CH_1)^{-1}\},\quad
 \overline\lambda\ge
 \max\{2H_2R_1/\theta,\lambda_T/\theta\}.                 \tag{5}
\]

这里 \(H_1,H_2\) 是系数（及归一化源）的阶乘幅度、增长常数；\(C_5\) 来自有限阶边界估计和交换子界。以上为来源中实际递推，不是本卡新建的形式符号表。[对应原文 pp.360–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf)。

**如何把这个来源用到本题：以下是适用性推断，尚待 worker 完整实现。**

第一，给“admissible”付一个统一的有限阶入口。原文 p.359 (2) 采用紧支撑局部估计的形式，不是任意全域 Helmholtz coercivity。应在一个共同小半球上，以统一椭圆下界 \(\lambda_0>0\)、有限系数上界 \(E_2\)、固定 \(k\) 取得 Dirichlet \(H^2\) 估计。允许先缩小共同物理半径，以吸收冻结系数误差和零阶项；或者保留低阶解项后按证明递推。半球大小、\(C_3\)／\(C_5\) 都须在全族一致。不能用“每个 f 都椭圆”替代一致常数。native9c 的有限 collar 估计提供相关低阶依据，但从其陈述到 Murthy 的精确局部入口仍应写明。

第二，在局部使用真正的 Gevrey 拉平图。可在 R2A15 固定解析参考 patch 上取

\[
 \mathcal F_f(z,t)=x_*(z)+(t+f(x_*(z)))\nu_*(x_*(z)) .      \tag{6}
\]

在一个共同小实 collar 上它拉平实际壁。不必要求全球延拓用的普通光滑 cutoff 也是 Gevrey：可将它的转换区放在这个局部 collar 之外。远处墙和全局图只用于有限阶逆。局部二阶算子的全部系数，包括其对法向坐标的依赖和 Helmholtz 零阶项，都应从 (6) 写出并估计；Murthy 的一般系数递推允许这些法向变量依赖，省去了模仿 KV 特殊压力系数的必要性。

对输入 (G0) 的一阶、二阶导数先取 \(0<\rho_a<\rho\)。例如固定比例缩宽后有

\[
 |D^j f|_{s,\rho_a}
 \le C_{s,j,\rho_a/\rho}\rho^{-j}|f|_{s,\rho},
 \qquad j=1,2 .                                         \tag{7}
\]

此为范数直接可读的有限导数费用。固定解析参考图及其逆雅可比有固定 Gevrey 界；把图扰动矩阵记成 \(I+E_f\)，若在选定的乘法代数范数中 \(\|E_f\|\le1/2\)，矩阵逆的 Neumann 级数即可给统一系数界。这个小性可以通过依赖 \(\rho,\rho_a\) 及参考图的 \(\delta\) 来指定；不能只检查 \(C^1\) 小而遗漏 Gevrey 范数小性。另一种非微扰商/复合 majorant 也可行，但需要实际证明。图像类仍是先定义的完整 ball，不改成输出像。

所需系数输入应最终写成

\[
 \|\partial^\alpha a_f\|_\infty+
 \|\partial^\alpha b_f\|_\infty+
 \|\partial^\alpha c_f\|_\infty
 \le A_0 A_1^{|\alpha|}(|\alpha|!)^s,
 \qquad a_f\ge\lambda_0 I,                              \tag{8}
\]

其中 \(A_0,A_1,\lambda_0,E_2\) 由 \(s,\rho,\rho_a,\delta\)、固定图和 \(k\) 决定，独立于未受控的更高阶导数。\(A_1\) 至少反映 \(\rho_a^{-1}\)。这是来源递推需要的具体接口，并没有在本卡中完成 (6) 到 (8) 的全阶证明。

第三，有限起始解范数不能隐去。源中 (4) 的归纳从 \(k=-2,-1,0\) 起步；\(M\) 必须同时支配这些低阶 \(N_{R,k}(u)\)。齐次 PDE、零边值时它们一般不为零。不能只引用 p.366 的 \(M\ge3C_5C_{11}\) 文字而把初始值设为零。一个更稳妥的项目用法是：先以共同大 collar 的 \(H^2\) 范数归一化解，再作阶乘归纳。native9c 已有的 \(H^4\) 界足以提供这个有限起点。\(\lambda_T,\overline\lambda\) 应只依赖系数和固定局部尺寸；解的大小留在前置幅度中。

第四，真实 patch 宽度有明确位置。由 (4)–(5) 及最后 Sobolev 步，导数增长包含 \(\overline\lambda/(R-r)\)。因此缩域间隙 \(\Delta=R-r\) 趋零时不能保留一个与 \(\Delta\) 无关的有界费用。若完成专门化后得到

\[
 \|D_z^m q_f\|_\infty
 \le Q B^m((m+j_0)!)^s,                                \tag{9}
\]

其中 \(j_0\) 为固定 trace/法向导数阶数，则 (G0) 的求和还需要 \(B\rho_q<1\)：

\[
 |q_f|_{s,\rho_q}\le
 Q\sum_{m\ge0}(m+1)(B\rho_q)^m
       \left((m+j_0)!/m!\right)^s .                    \tag{10}
\]

例如 \(B\rho_q\le1/2\) 时此和有明确有限上界。\(B\) 包含 \(\Delta^{-1}\overline\lambda\)、图和法向乘子的增长常数。这里给出的是如何读出 M1 的实际半径与幅度，不声称已经算出本题最优 \(B\)。源的导数上界与项目的“全部多指标求和范数”之间也有这个必要核账。

**完整出射问题怎样支付有限范数。**

亲读 native9c 的公开摘录 II.1、II.2、II.4、II.5：原始完整弱算子作用在固定截断外域的 \(H^1\) 空间，外球使用完整出射 \(T_R\)，没有删模。记 \(K_* =\|\mathcal B_*^{-1}\|\)。由 (R8)，若

\[
 K_*\|\mathcal B_f-\mathcal B_*\|\le1/2,
 \quad\text{则}\quad
 \|\mathcal B_f^{-1}\|\le2K_* ,\qquad
 \|u_f\|_{H^1}\le2K_*\|\ell_p\| .                       \tag{11}
\]

这是对已读有限阶机制的直接使用，绝非 factorial 结论。\(\ell_p\) 在该 ambient chart 中严格不变，所有外球模式仍在。固定阶局部边界估计再把 (11) 变成所需大 collar \(H^2\) 或 \(H^4\) 界。非齐次迹的完整外域解则先作固定有限阶 boundary lift，再对零迹余项用同一个逆。

所以本地估计原则上只需一个固定有限前向 norm；不需要全球 Gevrey 高阶解范数。远处 \(C^\infty\) 壁、全部辐射和真实近共振增益都留在 \(K_*\)、lift 常数及有限阶几何界中。口宽等原参数在本题已经固定；若再让其退化，\(K_*\) 及允许的扰动半径可能恶化，本卡没有给出一致保证。局部齐次 PDE 的 Gevrey增长率可与解的幅度分离，但后面的 q 坐标逆费用仍会看到解幅度。

**同一局部入口能覆盖哪些实际响应对象。**

| 对象 | 本卡核对的归约 | 仍须在 worker 专门化中写清的量 |
|---|---|---|
| 原物理 \(q_f\) | 拉平后零迹齐次方程；用 (11) 起步。零迹下物理法向因子是 native9c (R27)，不是面积密度。 | (8)–(10) 全族常数、实际标量法向乘子的 Gevrey 界。 |
| \(\Lambda_f b\) 的局部非齐次迹 | 在大 patch 局部提升 b，减去后得到零迹问题；源为 \(-L_f\) 作用在 lift 上。 | b 的宽度和两次导数费用、有限 global trace norm、同一逆。非零迹下必须使用完整变换法向导数，保留切向 b 导数；不能沿用仅对零迹成立的 \(a_f\partial_{\nu_*}u\) 简化式。 |
| 远处边界数据造成的局部尾项 | 当局部迹为零时，尾项在这个 collar 是齐次零 Dirichlet 解。 | 以完整解的有限 norm 支付其幅度；这才支持尾项 Gevrey，不是“smoothing”一词。 |
| 相隔的完整 Green/Poisson 核 | \(G_f(o,y)=\Phi_k(y-o)-E_f[\Phi_k(\cdot-o)\vert_{\Gamma_f}](y)\)，在源 patch 内无奇点且整壁零迹。\(P_f(o,y)=\partial_{\nu_y}G_f(o,y)\)。 | 观察集合对整个壁的共同间距、复平方根分支及载荷有限 norm；(11) 和局部估计对 o 一致。 |
| FF4 核 | 采用数学测试平面 \(e^{-ik\zeta\cdot y}\) 的实际零壁总场，\(\zeta\cdot\zeta=1\)；在 FF4 下的 Poisson 远场核为其材料法向导数。 | 对固定紧复方向集的 load 界和完整出射逆。测试场用于核恒等式，不增加物理入射数据。 |

上表的 Green 和 FF4 表示与 R2A15 P §2.2 的 full-field 用法一致。对分离 Green 核，不能跨越 \(o=y\) 的奇性套同一估计；若另要求第二个**边界**变量的 Gevrey 性，该变量所在 patch 也要满足局部 Gevrey 条件。仅为光滑的远端边界不能被无偿提升为 Gevrey。本题规定的外部复观察 collar 与紧复方向集避免了这个混淆。

非齐次输入有两条具体可行用法。直接套原 theorem 时，先把 b 的 \(G^s\) 界在较小宽度上改写成 \((n-2)!^s\) 界；需要吸收 \(n^{2s}\) 的多项式因子。或者取内 collar 上法向常值的 lift \(b(z)\)，在更外侧转为零，估计 \(L_f\) 对它的作用。后者使两个切向导数费用很清楚，并允许全局其他壁上的 b 只有有限 Sobolev 正则性。不能假设一个未给出的全球 Gevrey extension。

因此合理的局部 DtN 目标应保留两类输入：局部的 \(|b|_{s,\rho_b}\) 和完整壁上的固定有限 trace norm。概念形式为

\[
 |\chi_1\Lambda_f b|_{s,\rho_{out}}
 \le C_{loc}\bigl(|b|_{s,\rho_b;P_{big}}
             +(1+2K_*)\|b\|_{H^{1/2}(\Gamma_f)}\bigr),   \tag{12}
\]

其中 \(\rho_{out}\) 需小于系数、局部输入、cutoff 的可用宽度，并包含真实间隙费用。式 (12) 是应完成的接口形状，不是本卡宣布成立的项目定理。它也不等于全 mixed-carrier signed response 的一致振荡余项。

**观察变量的微分与真实源变量的微分是不同的半径。**

若固定复观察集合距其允许 holomorphic 域边界仍有 \(\eta_o>0\)，\(\Phi_k\) 的对应载荷及测试平面载荷在该域解析。\(\mathcal B_f\) 不依赖观察变量，故观察微分可以通过完整解算子；Cauchy 界的费用为 \(\beta!\eta_o^{-|\beta|}\)。若零迹局部估计已按全体载荷的有限 norm 线性齐次地证明，就可得到形如

\[
 \|D_z^\alpha D_o^\beta P_f\|
 \le C\,B^{|\alpha|}(|\alpha|!)^s
               \beta!\eta_o^{-|\beta|}                  \tag{13}
\]

的混合界；固定 trace 阶数可先并入 B、C。\(\zeta\) 用复特征球的有限解析坐标图处理。这里是由解算子和载荷解析性得到的适用性归约，(13) 仍需同一 worker 证明。观察微分耗费观察域 margin，不应每微分一次又无理由缩小源 patch；也不能把源变量的 \(s>1\) Gevrey 性当作有全纯复延拓。

**实际 q 坐标、面积和除法的迁移。**

把 M1 中的实二维映射写成
\(Q_f=(\Re(q_f\circ X_f),\Im(q_f\circ X_f))\)。native9c 的 \(C^6\to C^1\) 范围可以给 \(DQ_f\) 最小奇异值的统一下界 \(\sigma>0\) 以及共同像盘；它本身不给 Gevrey 逆估计。若 (M1) 的全族界已完成，逆关系
\(Q_f\circ Z_f=\operatorname{Id}\) 的微分递推与 Faà di Bruno 组合提供保持阶数 s 的可信路线。量化结果必须依赖 \(\rho_q,C_q,\sigma\) 和像盘到边缘的距离；不能只引定性 inverse theorem 就声称原宽保持。这里是**实 Gevrey 逆**，不能使用 s>1 本身不保证的全纯延拓。KV Remark 2.2 已提示一般复合可能损失固定半径因子；它不是 q 逆的统一常数定理。

实际点映射和面积正是

\[
 x_f(w)=X_f(Z_f(w)),\qquad
 \mu_f(w)=\sqrt{\det g_f(Z_f(w))}\,|\det DZ_f(w)|,
 \quad g_f=DX_f^{T}DX_f .                               \tag{14}
\]

因此 Gevrey closure 的代数形式没有新的物理障碍：受控复合、乘积、正量平方根、非零量倒数保持同一阶数。需要另付的是统一范数和可用宽度。图的秩、\(DQ_f\) 的下界和有限上界共同给 \(\mu_f\) 的上下界；仅有正性不足以给倒数的 Gevrey norm。可通过缩宽后的乘法代数/倒数 majorant核算，而不是借普通 smooth reparametrization 省略费用。

对于 \(\mu_*\widehat r/\mu_f\)，(14) 和定量倒数界一旦支付，实际面积输运保留阶数 s 与准确零均值，但消费输入和面积的共同较小宽度。它不自动给出 target 范数的改进。

在实际 q 坐标的保护环带上，\(q_f(x_f(w))=w_1+iw_2\)；除以 q 或其共轭化为这个明确的实解析乘子。费用由环带内半径及所取实邻域到零的距离控制。在原参考坐标除法时则需要 \(\inf|q_f|\) 与 (M1) 的导数界共同控制。任一用法都不能跨过 q=0，也不意味着仅凭低阶非零下界就获得任意指定宽度的有界倒数。

本卡没有新读定量 Gevrey inverse-function 专文，也没有完成该递推；因此 (14) 到统一 \(\mu_f\)、\(\mu_f^{-1}\) 预算仍是明确待证接口。把这些复合操作与 boundary PDE 的来源结论分开，可避免再次把有限 \(C^1\) 控制误升为阶乘估计。

**必须保留的宽度费用与当前未付项。**

| 步骤 | 本次读出的费用/依赖 |
|---|---|
| 图 \(f\) 到 PDE 系数 | 至少一次有限导数缩宽；\(\rho,\delta\)、固定参考图、Jacobian 及椭圆下界。 |
| 局部系数递推到 q | 源中的 \(\overline\lambda/(R-r)\)；有限起始解范数；trace/多指标求和的固定阶数余量。 |
| 非齐次迹到 DtN | 两次导数/lift 的输入余量，完整有限 global trace norm，真实出射逆；局部 cutoff 的 Gevrey 范数。 |
| q 逆和实际面积 | \(C_q,\rho_q,\sigma\)、实像盘 margin、复合及正量倒数费用；目前未有指定数值半径公式。 |
| 环带除 q | 内半径/到零的距离及相应 Gevrey multiplier norm。 |
| 观察微分 | 复观察 margin \(\eta_o\)，与真实源 patch 宽度分别记账。 |

这些是本证明机制要求保留的损失，不宣称每一个固定比例都是最优、不可改善的数学下界。导数在同一个 (G0) 宽度上没有由该范数给出的统一有界性；而几何边缘/分离距离趋零时也不能把全部常数固定。单步取较小宽度没有证明反复操作后的正终端宽度。

**有界判断。** 已有充分具体的 primary proof mechanism，值得将第一缺口从“缺任何可用边界来源”收窄为“需完成带统一输入常数的 Dirichlet 专门化”。最直接的是 Murthy 的局部零迹递推，加 native9c 的完整有限逆；KV 留作法向导数递推与卷积吸收的交叉参考。固定球面证明因此有可信的扰动延伸：保留其固定低范数起点，改在真实拉平图内作系数交换子归纳。旋转导数的非零迹不是这个新方法的逻辑反例。

尚未完成的最小承重工作是：从独立 graph ball 得到 (8)，统一有限阶 admissibility，写出实际 (4)–(10) 专门化，并把同一估计用于完整载荷族和非齐次 trace；随后支付 (14) 的定量逆/面积预算。即使这些全部完成，也只给局部 Gevrey/DtN 上界，不给 Gevrey 控制自映射、载波 signed quadratic remainder、同几何标量修正价格或整张零壁闭合。此卡没有安排后继。

**个人阅读账与检索边界。** 首次长输出中的截断不申领完整阅读。下列是实际覆盖，不继承 R2A15 或其他读者的信用。

| 来源 | 本次个人读取范围 |
|---|---|
| 指定任务、PROBLEM | 全文。cwd 是 sub62，题目和任务按用户指定从本项目 root 读取。 |
| OPERATOR / GUIDANCE | OPERATOR 当前覆盖及 117–156 偏好；GUIDANCE 当前顶部 1–22、Do not cite / superseded 140–157。未申领历史全文。 |
| R2A15 | 完整自然报告 `worker_report/stage11r2a/20261022T061236Z.md`；S 全文；P 1–220、355–495，包含 (M1)、(5.1)–(5.3)、所有后续未付接口和来源比较；SOURCE_READINGS 全文。未重读整 P 的全部 carrier 代数/抽象尾核反例。 |
| native9c | R2A15 保存的公开 `sources/NATIVE_9c_FINITE_SCOPE.txt` 全 377 行，即 II.1、II.2、II.4、II.5 摘录。未新读它完整 predecessor proof，也没有新的 native correctness gate。 |
| 既有 strong-collar 卡 | 重新精读 1–42，仅保留其已完成结论；本轮首次 cat 有截断，不申领重新全文。 |
| Kukavica–Vicol v1 | 已缓存 TXT 115–460、760–1306；正文 p.3 chart、pp.4–6 定义/声明、pp.11–17 §5 至 Lemma 5.2 证明末和 Remark 5.3 开头。中间 960–1306 单独重读以排除输出截断。未读本轮无关 Euler §6，也未申领 Lemma 5.4 全证明的新阅读。 |
| Murthy 1961 | TXT 全 645 行；因 OCR 丢公式，另用本地 PDF 渲染逐页亲读**印刷 pp.356–370 全部十五页**，覆盖所有定义、定理、两引理和法向导数/Sobolev 收尾。p.355 为完整文本读取；扫描 PDF 首封面不计正文。 |

先用 gm_search 检查既有 Gevrey finding。显式 project 两次通用报错，省略角色绑定的可选 project 后成功；没有把错误当成来源缺失。Matlas 一次精确局部椭圆 Gevrey/Dirichlet 查询返回四个有限 Sobolev 或无关结果，未用作阶乘依据。窄 web 查询围绕 Gevrey boundary / factorial / Morrey–Nirenberg / Friedman，取得 Murthy 原文；之后仅核版本、勘误线索与其 Friedman 引文。有限检索未见这两文的勘误，不能据此保证没有任何勘误。Friedman 1958 原刊目录页面返回 502，未读其论文，**不把它列为本卡已用 theorem，也不作不存在/错误判断**。没有扩大成整库或一般反例检索。

R2A15 原缓存只读复用，未重复下载/提取。新原刊保存在 `literature/papers/Venkatesha_Murthy_1961_boundary_Friedman.pdf`、相邻 `.txt`；`Venkatesha_Murthy_1961_page-*.png` 是阅读扫描公式的文档渲染，不是数学计算。重要绑定：

| 文件 | SHA-256 |
|---|---|
| 指定 TASK | `23ea1de905cfd0025fcd94285ff8170faf0f5b5b11d5e2243f0981f1273942e3` |
| R2A15 自然报告 | `7ac687bb630394a8fea36d8f28df73d628ec0667afb31e210b14b59d70a9b5a5` |
| R2A15 P | `e1917b8021fbdb530a66453a6baed1de6e561df63f482f752a5af9829a43c74e` |
| KV v1 PDF / TXT | `7f15c66fb021ba4bd57219742ab5536a28ce5d5ee1032787236d2e7b079eb3c1` / `d7f25d34ac9cb4daa38c399fa124abe474c32d4557be2666b24bcb1433eec24b` |
| Murthy PDF / TXT | `1b01fca4fb1832b5cdac646317c2da16f9bf77b4cb3be01dddb64455a2246599` / `d92c72a35c383eb8f9a298e6d3a8da02c29e373b41ee2d2d320b5fab1b9d5f68` |

研究交付为本卡及上述新公共原始来源缓存。没有 gate、fact/GM 写入、数学计算、新 actor、外部消息/上传、private worker memory 读取、root 策略编辑、模型/账号/Goal/二维操作或 successor。固定原平面波、完整 CB、全部自身外域及全复 FF4 保持；按有界任务自然返回。
