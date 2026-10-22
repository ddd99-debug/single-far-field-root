# 联合有限设计／孔径预算：定量求积来源筛查

execution_backend: PHAROS  
Reader: sub63 · 2026-10-22 UTC  
Status: **ADVICE_ONLY — outcome (b): NO_PRESENTLY_USEFUL_JOINT_DESIGN_PROBE**

**结论。** 找到可用于固定环面连续 Poisson 数据的明确指数求积来源：Trefethen–Weideman 2014，Theorem 3.2。它提供正权、等距周期节点的误差；在本题全局双周期环面参数中逐变量应用，可同时控制三条实剖面的完整复观察 collar 与完整远场，并保持载荷、Gram 和被动缩放相互关联。它没有提供带这些行方向的分离腔口、通道路由或同根孔口误差率。

因此本轮不形成值得另派 worker 的联合设计 probe。最早的物理接口缺口是：**解析求积节点在外壳上分离，不等于其真实三维行向量所决定的腔口方向分离；而指数预算所提示的密集节点尺度，也没有满足原孤立孔口极限所需的定量条件。** 即使暂时赠送这两项，完整实际误差中仍有未定速率的 \(e_{\mathrm{mass},m}(h)\)、已知仅为代数上界的项、以及没有跨设计控制的常数。新增来源没有改变这个障碍。

这是现有来源与现有证明接口的结论，**不是联合设计不可能、实际残差具有代数下界、或原题有任何新结论。** 不提出参数选择、增口方案、证明任务或自动后继。

**对象与状态。** 原 \(k,d,p\)、单位入射、完整复 FF4 和三条实剖面不变。seed 已由原生 `fact_get` 确认为 **be009316fe50f7a8**；其冻结 S/P 的 AUTHOR_UNVERIFIED 标题不是最新状态。本轮不重审 seed。N41 使用此次任务指定的冻结 S 与成本尾部，按其整包 gate 独立处理；本轮不替该 gate 宣判或更新。N42 的 07:00:23 自然报告全文已读，保持其 AUTHOR_UNVERIFIED／实际有限设计 phase distance 未决状态。

**1. 精确 primary 来源及所给的量。**

L. N. Trefethen and J. A. C. Weideman, *The Exponentially Convergent Trapezoidal Rule*, **SIAM Review 56(3) (2014), 385–458**, DOI [10.1137/130932132](https://doi.org/10.1137/130932132)。读取的是作者托管的正式出版版本：[PDF](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf)。不是 arXiv 版本；本轮定向勘误检索未取得改写下述定理的材料，不声称检索证明了没有勘误。

Theorem 3.2 在印刷 **p.396**，完整 Fourier／contour 论证在 **pp.397–398**；求积定义 (3.1)–(3.2) 在 **p.394**。若复值 \(2\pi\)-周期函数在 \(|\Im z|<\alpha\) 内解析且绝对值不超过 \(M\)，其 \(n\) 点等距梯形规则满足
\[
 \left|\int_0^{2\pi}v(t)\,dt-
       \frac{2\pi}{n}\sum_{j=0}^{n-1}v(2\pi j/n)\right|
 \le \frac{4\pi M}{e^{\alpha n}-1}.
\]
这里节点不同、权重 \(2\pi/n>0\)。机制是 Fourier aliasing 加复 strip 中的系数衰减；不是只对实函数或只对有限 Fourier 多项式的断言。以下双变量／统一观察范数的用途是该定理的逐变量应用，**不是原文另有一个已替本项目证明的几何 cubature 定理**。

**2. 对同一连续数据的适用范围。**

用 seed P §1 已有的全局周期坐标在 \(t=\delta\) 取
\[
 y(\vartheta,\varphi)=
 ((R_0+b\cos\vartheta)\cos\varphi,
  (R_0+b\cos\vartheta)\sin\varphi,b\sin\vartheta),
 \qquad J=b(R_0+b\cos\vartheta)>0.
\]
两个变量各模 \(2\pi\)。这不是在任意光滑 atlas 上加解析 partition of unity，也没有把钻孔后的完整壁说成解析。

实际剖面严格为
\[
 f=(f_1,f_2,f_3)=(\Re g(\vartheta),\Im g(\vartheta),\cos\varphi),
 \quad H_j^0=P_Cf_j,
 \quad \mathcal K(y)=(P_y|_{O_\eta},4\pi P_y^\infty).
\]
Re／Im 先在实环面上取，再作各自的解析复化；不能在复变量上直接把 \(\Re g\) 当全纯函数。没有新增复源旋钮，符号只来自这些既有实剖面。

任务确认的解析源／核和 seed 的固定分离观察域，是使用该来源的正确入口。必须把其实际定量输入写成：某些固定 \(\alpha_\vartheta,\alpha_\varphi>0\) 及有限 \(\mathcal M\)，使三个
\[
 J(\vartheta) f_j(\vartheta,\varphi)
       \mathcal K(y(\vartheta,\varphi))
\]
在上述两个源变量 strip 上、对 **全部** \(z\in O_\eta\) 及全部实远场方向一致有界。可在既有正解析邻域内取较小 strip；所有宽度固定于 housing／collar，不能随节点数任意放大。seed P 72–124 明写的数值类型是 \(K_{Y,0},K_{Y,1}\) 和固定观察宽度，其定性解析性没有给 \(\alpha_\vartheta,\alpha_\varphi,\mathcal M\) 的可与 \(\mu\) 比较的数值界。**仅引用一阶源导数界不足以声称指数率。** 这里准确保留 strip 输入，不补一个新的解析 PDE 证明。

作为来源规则的适用性检查，取两个等距正权规则的乘积，节点数 \(m=n_\vartheta n_\varphi\)，物理面积权
\[
 \omega_{ij}=\frac{(2\pi)^2}{n_\vartheta n_\varphi}J(\vartheta_i)>0,
 \qquad \widehat R_{ij}=\omega_{ij} f(\vartheta_i,\varphi_j)\in\mathbb R^3.
\]
外壳点的最小距离可与 \(\min(n_\vartheta^{-1},n_\varphi^{-1})/k\) 比较，常数只取决于这固定环面。逐变量定理给出的完整 \(\mathbb C^3\to Y\) 列误差上界可写为
\[
 \epsilon_{\rm quad}\le
 8\pi^2\sqrt3\,\mathcal M
 \left\{\frac1{e^{\alpha_\vartheta n_\vartheta}-1}
       +\frac1{e^{\alpha_\varphi n_\varphi}-1}\right\}.
\]
这是对每个观察点使用同一界后取 sup；没有把点态误差冒充完整复 collar 误差。准均衡分配时其形式为 \(C e^{-c\sqrt m}\)。三条剖面只有低 azimuthal 模态，不会使 \(P_y(z)\) 成为源 azimuth 的有限多项式。先把 azimuth 连续积分成环源再只数子午节点，会改变实际点孔口对象，不能据此把本规则的成本改记为 \(e^{-cm}\)。

这也不等于 seed 原 P (3.1) 已有指数率：那里是任意小 cells 的积分行及任意小实扰动，明给的是 Lipschitz 误差 \(K_{Y,1}\tau\int|f|\)。若改用上述来源规则，仍须另记所有行扰动的总费用
\[
 e_{\rm row}=\sum_p|R_p-\widehat R_p|,
 \qquad \|H_m-H^0\|\le\epsilon_{\rm quad}+K_{Y,0}e_{\rm row}.
\]
本卡只是分析这个来源候选的费用，没有选取或实际生成新节点、行、通道。

**3. 链接的 load、Gram、被动缩放得到什么。**

保持同一组 \(R_p,y_p\)，令 \(F_m=H_m^\infty\)、\(G_m=F_m^*F_m\)、\(b_m=4\pi F_m(-d)\)。seed P (8.1) 已给
\[
 \delta_b\le4\pi\delta_{F,C^0},\qquad
 \delta_G\le(2\|F^0\|_2+\delta_{F,L^2})\delta_{F,L^2},
 \quad \delta_{F,L^2}\le\sqrt{4\pi}\,\delta_{F,C^0}.
\]
故源规则若控制 \(H_m-H^0\)，同一个误差同时进入真实平面 load 和全部 radiation cross terms。不能另外优化 \(b_m\) 或 \(G_m\)。当 P (8.1) 后两条明确小量不等式满足时，已有
\[
 G_m\ge g_*I/2,\quad E_0>0,\quad
 c_m=\rho_m(1,i,0),\quad
 \rho_m=-\frac{\Im(c_0^*b_m)}{k c_0^*G_mc_0}\in(1/2,3/2),
 \quad k\rho_m(c_0^*G_mc_0)\ge kE_0/4.
\]
其 \(|\rho_m-1|\) 界及 P (8.4) 给
\(Q_m\le C_{\rm fixed}(\epsilon_{\rm quad}+K_{Y,0}e_{\rm row})\)。这里 \(g_*,E_0\) 是这一个实际连续源的固定正数，不是跨目标／频率的统一数值。P (8.3) 的 \(A_m\) 可随足够精确的求积保持有界；归一化耗散逆 \((A_m-ikG_m)^{-1}\) 也有 \(1/(kg_m)\) 界。这些是**已经支付的正面控制**，不应全部列为未知。它们不控制六个几何 retuning 方向的逆，也不取消原变量中的 \(t_h^{-2}\)。

**4. 第一处几何接口缺口，比形式指数比较更早。**

seed P 201–221 先任意小地扰动实行，要求 \(R_p\ne0\)、\(\xi_p=R_p/|R_p|\) 彼此不同且避开两极；之后才选保护 caps／控制 patch。P 232–266 再为这一个有限列表选分离路径、长度和 \(\beta_p\)。它没有定量的“外点分离 \(\Rightarrow\) 行方向分离”定理。

在上述最直接的对称乘积规则中，同一 \(\vartheta_i\) 的两个不同方位 \(\varphi\) 与 \(2\pi-\varphi\) 具有完全相同的 \(f\) 和 \(J\)，所以非零 \(\widehat R\) 方向相同。外点不同却给出同一个腔口方向。若某行是零，同样不满足现有 physical-row 前件。**因此不能把原样的正求积规则直接读成 seed 中的有限分离通道设计。**

seed 的小扰动可以在每个固定有限设计消除重合，但它既没有给最低角距，也没有说明如何在保留指数误差时取得几何可用角距。扰动必须相对于该行的 \(|\widehat R_p|\) 计价；后者含随 m 变小的正权，并没有统一非零下界。按已有 \(K_{Y,0}e_{\rm row}\) 账把扰动限制为指数小，不能因此取得可用于通道的方向间距。平移一个周期格点列或换另一正 cubature 规则可能改变这些巧合；这不是已付的路由／条件数结论，本轮不进行该设计。

即便忽略这个问题，只看最有利的外壳等距节点，现有孔口 cell 证明 P 748–794 的识别也明确使用“其他口在孔径缩放后逃向无穷远”。令 \(s_m\) 表示两端口及相关路由的实际最小分离，半径为 \(r_p=\ell_ph(1+\beta_ph)\)。沿联合极限使用同一个孤立 cell 法，必须另外控制 \(r_p/s_m\)、截断半径、总源及远口作用；固定 m 的论证没有这些联合界。

对于上述乘积规则，外点间距量级为 \(1/n\)，而路径长度至少有固定正下界（腔体离 housing 有固定正距）。用一个固定 strip 指数上界支付
\(h^6e^{-2\mu/h}\)，会提示 \(n\) 达到 \(1/h\) 的量级或更大。此时最近外口的距离／孔径比不再趋向无穷；把固定 m 的孤立孔口极限直接套用已失去其前件。若为了沿用这个前件要求 \(hn\to0\)，该固定 strip 的 \(e^{-cn}\) **上界证书**又不能支付 \(e^{-2\mu/h}\)。这是这一来源规则与当前极限证明的接口冲突；不是密集多孔场不可能有更精细补偿的定理。

仅从不相交口的面积看，理想均匀情况下也只能有 \(m h^2\lesssim1\) 一类 packing 上限；这是必要的粗筛查，绝不是足以提供 \(m\asymp h^{-2}\) 分离路径的定理。实际 \(\ell_{\max,m}\)、腔口角距、通道 clearance 和曲率可能使允许的 h 更小。故连最乐观的 \(n\sim1/h\) 比较都须带常数：若设 \(L=nh\)，指数上界相对于 \(t_h^2\) 的形式是
\[
 C h^{-6}\exp\{(2\mu-cL)/h\}.
\]
要靠这个固定 C 的基准上界给趋零比值，须有
\(cn-2\mu/h-6\log(1/h)-\log C\to+\infty\)，并同时满足全部几何／cell 条件；固定正的 \(cL-2\mu\) 余量是其中一种形式。这里没有把实际 \(C_m\) 或 allowance \(A_{m,h}\) 当常数：它们必须继续出现在第 6 节的原必要不等式中。当前没有这些常数的比较，不能从“两个都是指数”推出可行性。

**5. 已有界与尚无联合界的完整账本。**

| 量 | 已有来源中的真实界 | 联合设计仍欠什么 |
|---|---|---|
| 固定 \(B,C,K,\eta,\delta\)；完整核 \(K_{Y,0},K_{Y,1}\) | seed 在选 m,h 前固定，均有限；gap 至少 \(\delta\) | 源 strip 宽及范数的数值预算；不能把 \(\eta\) 直接等同源角 strip |
| 连续三剖面 radiation Gram、load、passivity | \(g_*,E_0>0\)，完整源身份明确 | 不欠另一个自由 load；欠的是用于预算的数值常数 |
| 足够精确离散的 \(G_m,\rho_m,A_m,M_m^{-1}\) | \(G_m\ge g_*I/2\)，phase/passive margins；\(A_m\) 有界，\(\|M_m^{-1}\|\le1/(kg_m)\) | 不能用这条三维耗散逆代替完整 wall inverse 或几何六控制逆 |
| 正规则节点／权重 | 候选外点有定量分离，\(\omega_p>0\)；原始行总变差可一致有界 | 原 seed 任意 cells 不自动有指数率；方向扰动总误差及最小 \(\xi_p\) 角距未联控 |
| \(\ell_p\)、曲率／导数、直端长度、路径 reach／mutual clearance | 每个有限列表存在正 clearance，长度有限；长度有固定正下界 | 没有随 m 的上界／下界函数；没有与候选节点相配的统一路由 |
| \(\beta_p=\mu^{-1}\log(|R_p|/[\gamma\sqrt{3/(4\pi)}\ell_p^3])\) | 每个非零有限行给有限实数和固定 compact box；半径正 | 必须有 \(h\max|\beta_p|\) 小及全部路径／cell 阈值。权重变小、行近零与路径变长都进入，不能只计 \(\log m\) |
| 半径、圆角、完整 reach | 固定设计下 \(r_p\asymp\ell_ph\)，rounding \(h^2/(100k)\)，reach 至少 \(c_mh^2/k\) | \(c_m,h_{\mathrm{geo},m}\) 没有跨 m 界；reach 下界不是响应收敛半径 |
| 保护 caps、六控制 patch | 固定设计有 \(r_m>0\)；六控制导数是开 patch 上六个二次函数的正 Gram，逆有限；\(u_h=O_m(h^3)\) | 随 m 的 patch 尺寸、导数范数、最小特征值、root 常数和允许球均未控制 |
| 完整 moment-zero inverse／receiver／高模 | 固定设计有界；全高模 incoming 尾有 \(C_mh^{-N}e^{-c_m/h}\) 型界 | 均未付随路径数、分离、曲率变化的常数和阈值；高模尾不是全 cell 误差 |
| 完整归一孔口质量与 TV | \(e_{\mathrm{mass},m}(h)\to0\)，\(M_{\mathrm{TV},m}<\infty\)，均固定 m | 没有实际同根速率／联合模量；原始离散行总变差的界不等于物理 aperture TV 的联合界 |
| N41 complementary cap response | 任务指定冻结稿给 \(C_m t_h^2\|r\|_{H^{1/2}}\)；本轮不替 gate 宣判 | \(C_m\) 的跨 m 依赖及真实 nonlinear profile allowance 均未付 |

**6. 必须同时保留 \(d_m,Q_m,E_m(h)\)。**

为避免 seed P 中标量 \(c_0^*G_mc_0\) 也名为 E_m 的混淆，以下 \(E_m(h)\) 专指其 (8.8) 的完整实际误差。
\[
\begin{aligned}
 e_{H,m}(h)&=\sqrt3\,[K_{Y,0}e_{\mathrm{mass},m}(h)
                  +K_{Y,1}d_{\mathrm{ap},h}M_{\mathrm{TV},m}],
     &d_{\mathrm{ap},h}&\le C_mh,\\
 e_{c,m}(h)&=\frac2{kg_m}
       [\Delta_b(h)+k\Delta_G(h)\|c_m\|],\\
 E_m(h)&=C_mK_{Y,0}h^3+e_{H,m}(h)\|c_m\|
              +(\|H_m\|+e_{H,m}(h))e_{c,m}(h),\\
 \|U_{D_h}-W\|_Y&\le Q_m+E_m(h).
\end{aligned}
\]
\(\Delta_b,\Delta_G\) 是同一个正 h、同根实际列的 load／Gram 误差，按 seed (8.1)、(8.6) 控制，不能重新自由指定。

另一方面，N41 冻结稿的 actual-three-column quotient 保留
\[
 0<d_m\le Q_m/\sqrt{4\pi},\qquad
 |d_h-d_m|\le C_m(e_{H,m}+h^3),
 \qquad
 d_h\le\varepsilon_{m,h}/\sqrt{4\pi}
              +C_m t_h^2 A_{m,h}.
\]
最后一式只是对另行给定 allowance \(A_{m,h}\) 的**必要**条件。即使取得来源规则的指数 \(Q_m\)，由当前账本能作的上界比较仍含
\(Q_m/\sqrt{4\pi}+C_m(e_{H,m}+h^3)\)，不能删去后两项。实际投影消掉了 \(H_hc_h\)，因此也不能把全部 \(e_{c,m}\) 或完整 E_m 都错误地宣布为需付 \(t_h^{-2}\) 的 tail；完整场与实际 quotient 是两个各自要保留的账。

已知代数费用包括：嘴口到中心的 \(d_{\mathrm{ap},h}\)；P (6.8) 的传播振幅误差除以入口尺度后的 \(O_m(h)\)；(6.10) 的作用量展开余项；(7.4) 的同根归一化变化 \(O_m(h)\)。孔口入口／出口识别其余部分仅给 \(e_{\mathrm{mass},m}\to0\)。即使另有 \(e_{\mathrm{mass},m}\le C_mh^\alpha\)，现有全场上界也只是 \(Q_m+C_m(h+h^\alpha)\) 类型，没有因此得到指数级实际 tail 控制。**这些是已展示上界所不能认证的预算，不是实际误差下界。** 更精细相关消去或直接估计实际 \(d_h\) 可能改变结论，但本轮来源不提供它们。

已有 `QUANTITATIVE_APERTURE_CELL_SOURCE.md` 的 Savaré–Schimperna 输入仍准确限于固定截断 cell、共同给定载荷的辅助 \(C_{m,R}\sqrt h\) 能量比较。其 primary 为 *Domain perturbations and estimates for the solutions of second order elliptic equations*, J. Math. Pures Appl. 81 (2002), 1071–1112，Theorem 1 (3.2)、Theorem 8.3 (8.18)，[作者 PDF](https://mate.unipv.it/giulio/reprints/12.pdf)、[DOI](https://doi.org/10.1016/S0021-7824(02)01256-4)。本轮只继承已读来源卡的这一范围，不声称重新读原论文。新的求积来源没有接通真实归一场与该共同载荷比较，也没有给随截断半径、口距、m 联动的误差。

**7. N42 与历史顺序的边界。**

N42 的实际外壁 \(\sigma\) 会进入 \(Q_h\sigma\)。报告明确：limiting phase Gram 的值和 rank stability 未决；continuous Poisson 源的相位距离为零，不能用其 positive radiation Gram／passivity 推有限设计 phase distance 为正。N41 未修正目标的 \(d_m>0\) 不传给它。本卡不证明 outer-phase 非零，也不以求积规则消除实可除性、phase Gram 或 nonlinear allowance。

R019 source card §§4–6 的正面历史顺序保留：先固定完整双壁 inverse／section 的空间、宽度、安全球、\(t\)、控制绕数和 \(\rho\)；再选有限远场求积、实环面数、正管径及一个有限大 R；最后才让证明用的投影阶数 N 变化。直接复读的 R019 Module III §8 与 Module IV 明写了 larger complex compact、linked physical return 和 \(O(1/R)\) 反馈。当前联合设计中求积数会改变孔口、patch、route、cell 和 inverse 常数，不能把历史的先后顺序交换成无费用的联合极限。历史有限分离材料的真实反例及其原审信用均不受本卡影响。

**本轮交付判定：选择 (b)。** 新来源把“定量连续源求积”这一局部信息补清了，但没有给一个能同时越过方向／cell 接口、实际同根率和逆预算的独立新机制。另开“增加 m 看是否能赢”的 worker 任务会回到已明示未付的同一问题，故本轮没有这样的建议或启动。

**个人阅读账本与检索范围。** 路径均相对本项目根。只计实际可见正文；既有 reader 的全文账本不转记为本轮阅读。

| 来源 | 本轮实际范围 |
|---|---|
| `tasks/focus-review-1200-20261022/HELPER_JOINT_DESIGN_QUADRATURE_COST.md` | 全文。`PROBLEM.md` 当前数学目标／覆盖全文；`OPERATOR.md` 当前方向和偏好，旧长历史输出截断，不称全文。 |
| `expert_guidance/GUIDANCE.md` | 1–50、147–166；包含当前方向及 Do not cite。其余只作标题定位。未更新 root strategy。 |
| seed `C_SAME_BODY_TOROIDAL_SEED/S.md` | 全部 1–168；native `fact_get(be009316fe50f7a8, with_proof=false)` 成功读取同一完整陈述。未再次要求 native 完整 proof。 |
| seed `P.md` | 1–465、629–944、945–980、1008–1096。承重读取为完整核／三剖面／离散与路由／六控制、相对传播和 cell、全部 (8.1)–(8.9)、几何账。未读 466–628、981–1007 及未列尾部，不称本轮全文整审。 |
| N41 `annular_response_n41/S.md` | 全部 1–290，冻结稿状态照录而不重复 gate。 |
| N41 `P.md` | 427–645（至实际末尾）；包括 actual tail、全投影费用及成本尾部。没有另读 N41 整个 proof／RESULT／self-audit。 |
| `worker_report/stage11n/20261022T070023Z.md` | 全部 1–204。未以此冒称 N42 P／GM 全文已读。 |
| `control/focus-review-1200-20261022/QUANTITATIVE_APERTURE_CELL_SOURCE.md` | 全部 1–97；本轮不重复 Savaré、AFT、C049/C050 原件阅读。 |
| `control/parallel-suggestion-6-20261022/R019_CURRENT_WALL_INVERSE_TRANSFER.md` | 完整 §§4–6，122–228；另见其来源账 233–257 和相邻段。不是全 R019 重审。 |
| `control/launch-20261021/C093_C095_POSITIVE_REUSE.md` | 1–24 精确补读，另见其后正面机制和账本的合并显示；中间显示截断，不计整卡全文。 |
| `materials/history-preservation-20261021/by-id/R019.md` | 1825–2044：所需远源有限选择、Module IV/V 先后顺序与全函数极限；不借用卡中其他人的全历史阅读信用。 |
| 新 primary `literature/papers/Trefethen_Weideman_2014_Trapezoidal.txt` | 1–75、575–906；重点为印刷 pp.394–398 的定义、Theorem 3.2 与完整两种证明。不称读完 74 页。 |

检索先查共享 memory（带 project 的调用报错；省略后成功），再用 native Matlas 作一次明确的周期解析梯形误差查询，得到 arXiv:2210.09954 等定理线索。未把这些结果摘要当作已读论文。随后公共 primary 检索定位并打开上述正式出版 PDF；另作正 cubature／torus 及勘误窄检索。Glaubitz 等只为未读搜索线索，没有作本卡前提。没有从未命中推出文献不存在。

新 PDF 下载到统一 `literature/papers/`，只提取一次文本，未重复已有论文。实测 SHA256：

- PDF `378ed15ee9b822bc222dac0e90cacf689d56cc21be7710bbce715dd1e6d2324b`；txt `a9b98482d5bf19ae410ec422f80e174a38afac470b4472914a3789b100321e0e`。
- seed S `9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a`；P `dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838`。
- N41 S `6cd647ce7bee717887a5ccac4e5574949cf84b66282330eaa68d9bd99cd46627`；P `0d978ad0e03d1d9705677f3914d85df07300a72557459bafd61efd58da39eaae`。
- N42 自然报告 `4f4cee2f6d1da02e6e2e02acdb6ce7f84f8e0005bb103980532a2f28be462e7a`。

只有来源文件下载、文本读取／提取和行政哈希，没有数学计算、参数扫描或 proof packet。未派 actor、开 gate、读 worker 私有记忆、发外部消息／上传、改 root strategy／模型／账号／Goal／二维状态。07:15 control／10:15 macro 原锚不动；它们仍由 main 管理。此 bounded task 自然返回，无后继。
