# Actual normalized aperture-cell modulus: bounded source card

execution_backend: PHAROS  
Reader: sub63 · 2026-10-22 UTC  
Status: **ADVICE_ONLY — LOCAL_SOURCE_AVAILABLE; ACTUAL_MODULUS_RATE_UNPAID**

**结论。** 本轮实际读过的历史及 primary sources 中，没有一项可直接给 R2B32 的实际、同根、完整 receiver 系数 \(e_{\mathrm{mass},m}(h)\) 一个速率。找到一个准确的局部定量输入：Savaré–Schimperna 的 Lipschitz 域扰动能量估计。它能控制固定截断 cell 上、共同给定载荷的几何扰动，避免要求圆角曲率一致有界；但尚不能把 R2B32 的归一化真实场接到该比较，再同时控制截断误差。这是明确的来源接口缺口，不是声称不存在适用文献、该速率不可能，或整个种子命题有错。

本卡接续上一轮完整同体 seed 阅读，不重复整包意见、不重开 gate。R2B32 P 当前 SHA256 仍为 dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838，与上一轮全文读取版本相同。原整包仍按任务所述作者对象处理；本卡不判断 main 独立安排的 gate。

**所求的量与定性步骤。**

固定有限设计 m，\(r_p=\ell_ph(1+\beta_ph)\)，\(t_h=h^3e^{-\mu/h}\)。所求是 P 898–899 的
\[
 e_{\mathrm{mass},m}(h)=
 \max_j\sum_p\left|t_h^{-1}\int_{\mathrm{aperture}\ p}
       \operatorname{Tr}_{\Gamma_C}w_j^{\rm phys}(u_h)\,dS-r_{(p,j)}\right|.
\]
它是有限三列的绝对归一化误差；某个 \(Y_j(\xi_p)=0\) 时也保留该项，不能除以该零系数。它不同于未归一化传输、quadrature 偏差 \(Q_m\)，也没有跨 m 一致性。

| 位置 | 当前实际输入与尚未定量之处 |
|---|---|
| P 749–772：入口 | \(w_j-\phi_j\) 的全 H¹ 能量界，按 r_p 缩放空间并按 r_p 缩放值；弱紧性、紧迹、极限唯一性识别完整入口 cell。球壁的曲率、\(r_p^2\) 质量项、(5.1) 的完整体源及其他嘴口逃向无穷远都只在固定紧集上处理，没有统一收敛模量。 |
| P 779–791：出口 | 先除以 \(r_pe^{-\kappa_{p,h}\ell_p}\)。全 receiver 的 H¹/L⁶ 延拓界排除极限中的额外常数；环面曲率趋零，其他口逃走。它没有给人工远边界影响的定量估计。 |
| P 763–769、788–796：截断 | 原文没有显式写出一个截断半径 R 的误差公式。若把紧支撑测试/有限能量 cutoff 展开为半径 \(R_{\rm loc}\)，当前只是固定 \(R_{\rm loc}\) 后取 h 极限，再通过密度/唯一性识别极限；不能据此指定 \(R_{\rm loc}=R_{\rm loc}(h)\)。这里的 \(R_{\rm loc}\) 不是原腔体物理半径 R，也不是外截断球 \(S_T\)。 |
| P 794–801：圆角和面积 | h² 圆角在孔径缩放后厚度是 \(h^2/r_p=O_m(h)\)。现有 fringe 步骤的真实费用为 \(|{\rm fringe}|^{3/4}\|\operatorname{Tr}v\|_{L^4}\)；即便另写出面积的幂次界，也只支付 fringe 质量，不支付 disk 主体的解或 conormal 比较。容量趋零同样不等于算子范数趋零。 |
| P 684–707、716–747：全高模 | 传播的完整 incoming 高模尾已有 \(C_mh^{-N}e^{-c_m/h}\) 型上界。入口/出口反射高模仍在 \(\mathcal E\) 与 \(D_0+\Lambda_H\) 内，不能把这条 incoming 尾界解释为整个 cell 等于第一模。 |
| P 677、709、809–827：同根 | 传输的 \(O(h^2)\) 振幅余项除以入口尺度 \(r_p\asymp h\) 后是 O(h)；作用量展开也只有 O(h) 相对控制。复控制球 \(|u|\le ch^2\) 给 \(D_u\operatorname{Tr}w=O(t_h/h^2)\)，实际 \(u_h=O(h^3)\) 因而只付同根 O(h) 归一化变化。这些已知项不代付两端 cell 的未知模量。 |

**先核过的来源，没有把旧信用扩张成新速率。**

C049 P2 §§4–7 与 C050 P2 §§4、6–8 的原承重段、两份原 root 审查报告已亲读。它们确实保留全补空间、原 plane、辐射 Gram 和实际实调谐；其小孔极限使用紧性/强收敛，没有给本孔径 cell 的定量误差。C050 P2 100–104 的 O(g) 和 O(\(\sqrt g\)) 是在其实际辐射尺度 g 上的参数变化估计，不是 g 关于孔径的速率，更不是本题 \(e_{\rm mass}\)。原审高可信范围不受此影响。

n35 的完整 SOURCE_LEDGER 明确把 Krejčiřík–Šediváková 1203.1189 只用于方法比较。亲读该文 Assumptions 1–2、Theorem 2.1 和 §5.2 后，确认其对象是移去横向基态能量后的 L² norm-resolvent 比较；其 O(ε) 光滑曲率情形不包含入口、出口或出射 receiver。不能把该绝对误差除以 \(t_h\)。[原文 v1](https://arxiv.org/pdf/1203.1189v1)

另核已有 AFT 1302.2865v1 原文：Theorem 1.3 给出两端 cell 常数及全场的 \(\varepsilon^N e^{-\mu/\varepsilon}\) 首项，仍是归一化收敛，不提供这里所求的余项速率。其简单加权本征值、两平半空间、单直管，以及权重在整管和两端邻域为零的假设，都不同于实际多口、圆滑、固定实频 Helmholtz receiver；不能直接迁移。[原文 v1](https://arxiv.org/pdf/1302.2865v1)

**唯一新增候选输入：Savaré–Schimperna，精确范围。**

G. Savaré、G. Schimperna，*Domain perturbations and estimates for the solutions of second order elliptic equations*，J. Math. Pures Appl. 81 (2002), 1071–1112，Theorem 1 (3.2)、精确常数版 Theorem 8.3 (8.18)。[作者原文](https://mate.unipv.it/giulio/reprints/12.pdf)；[出版记录](https://doi.org/10.1016/S0021-7824(02)01256-4)。

可用其纯 Laplace 特例：在共同有界环境 D 中，两个零 Dirichlet 解使用同一 \(f\in L^2(D)\)，参考域满足统一 \((\rho,\theta)\) cone 条件；令 \(\delta=e(\Omega_1\triangle\Omega_2,\partial\Omega_1)\le\rho\sin\theta/2\)，并满足 (8.17) 的环境内余量条件。零延拓后，
\[
 \|\nabla(u_1-u_2)\|_2^2
 \le C_N\,\frac{\delta}{\rho\sin\theta}
 \left(\|f\|_{H^{-1}(D)}^2+
       \rho\|f\|_{H^{-1}(D)}\|f\|_{L^2(D)}\right).
\]
此处 \(H^{-1}\) 取梯度能量的对偶范数。对复值数据分实虚部应用。一般版要求 A1–A8，包括系数正则性、椭圆性及整个空间上的 coercivity。Corollaries 3–4 的替代数据是 \(B^{-1/2}_{2,1}\) 载荷和 \(B^{3/2}_{2,1}\) 边界 lift；仅 H⁻¹ 载荷的 Theorem 5 给 L² 误差，不能读作 H¹/conormal 误差。机制是 cone 内平移估计、边界层逼近和变分子空间比较。

**实际迁移的费用与缺口。**

在固定 \(R_{\rm loc}\) 的孔径坐标内，球/环面相对切平面的图高费用为 \(O_m(r_pR_{\rm loc}^2)\)，圆角费用为 \(O_m(h^2/r_p)\)。故局部域距离的候选账为
\(\delta_{m,R}(h)\le C_mh(1+R_{\rm loc}^2)\)，须保留足够直端长度和域余量。锐边参考 cell 是 Lipschitz 域，定理不要求 h² 圆角的二阶曲率一致有界；这正是该来源的有用之处。

对**共同载荷的辅助截断问题**，上式给固定 R 的 \(C_{m,R}\sqrt h\) 型能量比较。把它用于真实系数还需下列实际数据，不能省略：

- 入口归一化场/背景及完整 \(\sum_iZ_{ij}\sigma_i\) 体源；出口除以 \(r_pe^{-\kappa\ell_p}\) 后的完整场。截断乘子产生的 \(\nabla\chi_R\cdot\nabla v\)、\((\Delta\chi_R)v\)，以及缩放后的 \(r_p^2v\) 质量项，都进入 L²/H⁻¹ 载荷范数。固定 R 上的 H¹/L⁶ 界可控制这些范数；没有因此证明两比较问题的载荷相同或其差有速率。
- 人工截断边界上的完整 \(H^{1/2}\) trace、\(H^{-1/2}\) conormal 或等价的局部化源差，必须连接到指定线性/增长背景的唯一无限 cell。需显式跟踪它们随 R 的费用，才能选择 \(R(h)\)。单独的 \(\mathcal E\to\mathcal E'\) 有界性也不自动满足上述 Besov 数据条件。
- 保留所有嘴口耦合、整个出射 DtN 和 receiver。P (6.2) 只在其齐次出射 receiver 解上给能量下界，不能当作本 primary 定理在整个 \(H^1_0(D)\) 上的 coercivity。可先用局部 Laplace 比较并把 Helmholtz 项作为载荷，但接回真实 receiver 的误差仍须支付。

因此真正未付的接口是：**归一化实际入口/出口与辅助共同载荷截断问题之间的完整误差，并且有可联合使用的 h、R 常数。** 原 P §4 的补逆支付固定 m 的 \(W_h'\to W_h\) 能量界；§6 的加权完整 receiver 估计另外支付出口指数归一化后的界。两者都不能仅凭有界性给上述截断误差速率，也不能替代全 resonant 逆。后者的 Schur 尺度仍是 \(t_h^2\)，其原变量逆费用含 \(t_h^{-2}\)。本轮没有证明一个新的全 cell 定量定理。

**即使后来取得幂次速率，它实际能说明什么。**

假设另有适用证明给同根 \(e_{\rm mass,m}(h)\le C_mh^\alpha\)。直接消费现有 P (8.5)–(8.9)，在固定 Gram 下界 \(g_m>0\) 下只能得到
\[
 \|U_{D_h}-W\|_Y
 \le Q_m+C_m\{h^3+h+e_{\rm mass,m}(h)\}
 \le Q_m+C_m(h+h^\alpha).
\]
常数包含完整 Poisson 核的 \(K_{Y,0},K_{Y,1}\)、\(M_{{\rm TV},m}\)、全远场列范数、\(1/(kg_m)\)、有限路由与 root 常数。即使 cell 的 α 很好，现有嘴口到中心的 O(h) 估计和同根/传输的 O(h) 上界也未被消除；Q_m 在固定 m 下不自动为零。若只得到对数模量，同样把它原样放在右端。

所以该来源目前不提供 residual/\((c_mh^2/k)\) 的小量证书，更不支付实际校正算子的价格或非线性余项。右端不能变小或其比值发散，**不是实际残差的下界，也不是闭合不可能的证明**。改变 m 还会改变 clearance、β 盒、cone/截断常数、Gram、六控制逆及允许 h 阈值；本卡没有跨 m 结论。

**个人来源账本。**

以下是本次实际读到的范围，不继承作者/其他 reader 的全文信用。上轮 R2B32 全文信用及绑定只引用原 SAME_BODY_TOROIDAL_SEED_WHOLE_READ.md；本次只定向重读。

| 原件（路径均相对 project root） | 本次个人实际读取 |
|---|---|
| tasks/focus-review-1200-20261022/HELPER_QUANTITATIVE_APERTURE_CELL_SOURCE.md | 全文；PROBLEM 全文。OPERATOR 当前方向及偏好；长历史显示有截断，不称全文。GUIDANCE 当前顶部、06:36 更新顶部 1–14 和 Do not cite / superseded 段；不称历史全文。 |
| control/focus-review-1200-20261022/SAME_BODY_TOROIDAL_SEED_WHOLE_READ.md | 全文，仅恢复已记录的上一轮个人读取和本次对象。 |
| workers/stage11r2b/results/launch-20261022/C_SAME_BODY_TOROIDAL_SEED/ | SOURCE_READINGS 1–164 全文；P 246–460、467–834、875–945、1015–1096。没有重做整包审计。 |
| workers/stage11n/results/launch-20261022/C2_TARGET_ADAPTED_COLUMNS/ | SOURCE_LEDGER 1–112 全文；P_TRANSFER 190–358。 |
| workers/stage11n/results/launch-20261021/C_RESONANT_POCKET_ORIGINAL_SOURCE/sources/ | C049_S2 1–29、C050_S2 1–32 全文；C049_P2 27–117；C050_P2 本卡计入 30–55、70–115。C049_VERIFICATION_RESULT 1–53、C050_VERIFICATION_RESULT 1–30 全文。未另读 resp2 JSON、附录或独立子审。 |
| 同上四个 P2/review 文件的 Git blob 实测 | 依次为 4e7f73755cf62a88321e0ac8c9551b33ec115821、a0aa13f947b82b77a2c56a064d66f75420820c57、f77d93f2328acdeaef67b2e2cd00b6abd2423659、df332f9e9377f52cc93a07629f735604af5c6b24；与旧来源卡所列固定提交 5afeef3da02a27edf671e3b35f90083fd504ec03 的 blob 相同。不是重新审查历史。 |
| control/launch-20261021/C_UNEQUAL_APERTURE_ACTUAL_CHANNEL_SCREEN.md | 420–472，定向定位历史原件和已下载 AFT；另对 C_X_ACTUAL_MULTIMODE_SEED_REUSE.md 做路径/blob 检索，不称整卡全文。 |
| workers/stage11n/downloads/1203.1189v1.txt | 238–370、1088–1185；版本记录亲查只列 v1。未通读其余证明。 |
| literature/papers/1302.2865.txt | 1–420、1585–1628、1716–1765、1950–2005；Theorem 1.3、准确假设、cells 及相关合成步骤。未通读未列的证明部分。版本记录亲查只列 v1。 |
| literature/papers/Savare_Schimperna_2002_Domain_Perturbations.txt | 233–420、422–477、659–704、750–822、845–924、1538–1648、1885–2105、2170–2208；含上述定理、常数、数据空间、关键平移/边界层论证及最终比较证明。未通读 42 页全文。 |

新增 primary PDF 及单次提取 txt 已存上述 literature/papers 路径；PDF SHA256 为 f38ddc7359bfaa6c4ceecbd13f7d684d3a36ffa095c7158e2099522a69ecf69d，txt 为 618d7933ce5e2286fa18e0198bff066d385edff5b7d5188d647c02be784ebdcc。这是论文原件，不是本轮证明包。

检索顺序：先 n35 账本、历史来源卡及 C049/C050 原件，再 native gm_search（带 project 报错，省略该参数后成功），定向 Matlas 域扰动查询返回不匹配结果，随后公共 primary 搜索定位上述 2002 原文。另查该文勘误及圆角 Dirichlet 接头关键词；没有发现可直接补足实际归一化接口的已读定理，也没有把检索未命中写成不存在性结论。未开展广泛 waveguide survey、参数扫描或数学计算。

未进入 n41 的环带/source 分解、r2b33 scalar 价格、sub61 控制选择或 sub62 Gevrey 证明。无新 actor、gate、worker proof packet、外部消息/上传、worker 私有记忆读取、root strategy/model/account/Goal/2D 修改或后继。本任务自然返回。
