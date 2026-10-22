# 直接单位平面波的复法向 Poisson 场：定向原始文献审读

sub5，2026-10-21 UTC。任务：
[helper_bulk_poisson_primary_inputs_20261021.md](../../tasks/helper_bulk_poisson_primary_inputs_20261021.md)。
本件是 **AUTHOR ADVICE／文献适用域报告，不是证明验收**。
此前完成的 [409 行精确作用量审计](exact_action_full_candidate_audit.md)
及其绑定的冻结稿件保持原样。没有重审能量估计，没有证明 max3 的整条局部命题。

**结论：找到并读到了真正的 Dirichlet Fourier–Airy 体内场构造，
也核实了一个解析双微局部构造的指数小缺陷；但没有找到可以原样导入、
覆盖本任务旋转复法向领圈及完整对数重叠的余项定理。**
最直接的实变量来源是 Melrose–Taylor 作者书稿 Proposition 7.1.9，
不是 ER/DGS 的边界电流展开。解析来源 Laubin §4 有实际体内场和边界逆，
不能被降格为“只有形式 Airy 模”；它的定量估计仍没有完成本任务的
物理变量、出射分支、复法向与原平面波输入的连接。

首个真正新增的工人义务是：**从同一个原平面波的 Dirichlet 负载构造
出射 Poisson 场，并证明其在 \(X(s)+e^{i\pi/3}t\nu(s)\) 上的定量余项，
包括实际使用的法向导数。** 随后的第一极点提取必须在场的层面进行。
这不是再求一个边界首项系数，也不是再证明误差传递的能量不等式。
此结论仅限本次有界读取，既不声称所需定理在全部文献中不存在，
也不构成放弃直接构造的理由。

## 1. 所核对的接口和证据状态

本轮按 [完整架构 §8](full_action_residual_architecture.md) 及
[max3 的现任务](../../tasks/max3_direct_plane_bulk_matching_20261021.md)
核对。辅助几何仍是有限解析正曲率严格凸参考体的紧位似族和全部入射方向；
没有更改固定 PROBLEM 的一般光滑连通障碍量词。
记 \(N=K^{1/3}\)、\(\omega=e^{i\pi/3}\)，所需精确算子是
\[
 A=1+\omega\kappa(s)t,\qquad
 P_K=-\omega^{-2}A^{-1}\partial_t(A\partial_t)
      -A^{-1}\partial_s(A^{-1}\partial_s)-K^2.
\]
领圈高度 \(b_K=c_bA_0\log K/N\)，切向区域
\(|s-g|\le 2D\log K/N\)。所有体范数是实测度 \(ds\,dt\) 下的
\(e^{N\Gamma}\)-加权范数；\(\Gamma\) 是两个实际切点出发的
\(\lambda\int\kappa^{2/3}ds\) 作用量之较小者，照明侧为零，法向恒定。
这里 \(\lambda=2^{-1/3}(\sqrt3/2)a_1\)，
\(\operatorname{Ai}(-a_1)=0\)，\(a_1>0\) 是第一零点的模；
实际归一化电流为 \(w=K^{-1}\partial_\nu U\)，
在复坐标上是 \(\omega^{-1}K^{-1}\partial_tU|_{t=0}\)。
不能把它换成某个源文献未识别的 FBI 权重。

按本轮任务给定的状态，4a6b18fc73ef4082 支付实际边界 Fock
归一化与其限定对数带匹配；0cd40f0fda527b7d 支付精确复法向算子、
完整实际出射层及物理迹；51d952a7eaff5c6e 支付实际电流范数。
16c7be934476f547 的余量 \(\eta\) 固定。
更强的 de9202e8570e7519 仍是作者候选；本助手此前的正面审计不改变它。
本轮没有重新读取或改变原生验收状态，以下不是新的 fact 声明。

一个有利但有限的事实是：在上述局部切向区间，
\(N\Gamma\le C D\log K\)，所以权重只损失固定的 \(K\) 次幂。
**若已取得同一复领圈内、包含所需导数的任意固定高阶代数误差，
它足以支付这里的切向权重。** 不必先要求全局阴影弧上的指数相对误差。
反之，实边界上的高阶误差并不自动成为这种体误差。
这是接口尺度的判断，不是新的 Poisson 构造证明。

## 2. ER/DGS：确切支付边界输入，不能由此补出法向场

**DGS07**：V. Domínguez、I. G. Graham、V. P. Smyshlyaev，
*A hybrid numerical-asymptotic boundary integral method for high-frequency
acoustic scattering*，Numer. Math. 106 (2007), 471–510。
[DOI](https://doi.org/10.1007/s00211-007-0071-4)；
[已存正式版](../papers/dominguez-graham-smyshlyaev-2007.pdf)。
本轮直接读 §5 pp.493–498，包括 Theorem 5.1、Remark 5.2、
Corollary 5.3 的完整证明及 (5.15)。

其变量是实际总场法向电流的慢振幅
\(v(s,K)=K V(s,K)e^{iK\alpha\cdot X(s)}\)。假设是固定简单
\(C^\infty\) 凸闭曲线，曲率处处非零。Theorem 5.1 的域是固定
切点邻域 \(I_\Delta\)，不是仅限有界的 Airy 变量。
因此 \(N|Z(s)|\asymp\log K\) 本身在其域内。Corollary 5.3 给
\[
 |\partial_s^j R_{L,M}(s,K)|
 \le C_{L,M,j}(1+K)^{-\min\{2(L+1)/3,M+1\}+j/3}.
\]
常数不依赖 \(K,s\)，但依赖固定几何、阶数等；未给阶数增长律。
本任务只需先固定阶数，这个限制本身不是障碍。

决定性的范围界限在 p.498：深阴影的 Airy 系数可以作任意光滑延拓，
仍满足该代数精度。故这一定理不识别固定阴影弧上的指数小物理振幅。
更直接地说，所有这些 \(s,K\) 导数仍是**边界函数**的导数；
\(\Psi\) 是整函数不意味着 \(b_{\ell m},Z\) 或整个物理场已获
受控的复法向延拓。其陈述没有本任务的 \(t\) 变量。
既有 DGS Theorem 6.5/Remark 6.6 的真实平面波指数上界及其来源评价
按旧审计保留；本轮不重复远源放大附录检索。

**ER09**：F. Ecevit、F. Reitich，*Analysis of multiple scattering
iterations for high-frequency scattering problems. I: the two-dimensional
case*，Numer. Math. 114 (2009), 271–354。
[DOI](https://doi.org/10.1007/s00211-009-0249-z)；
[正式版](../papers/ecevit-reitich-2009.pdf)。
直接读 Theorem 2.1、Corollary 2.1、Remark 2.1，pp.280–282。
Theorem 2.1 的局部展开假设全部主曲率正；其中高阶余项为
\[
 |\partial_x^\beta\partial_K^n R_{P,Q}|
 \le C_{\beta,n}(1+K)^{-\min\{2P/3,Q\}-2n/3+|\beta|/3}.
\]
这里 \(x\) 位于 \(\partial B\)，并非允许作物理法向微分的体坐标。
二维全边界延拓依 DGS。除以 \(K\) 转成归一化电流后，指数另减一。

**ER06** 是同题 MiS Preprint 137/2006，2006-11-24：
[机构记录](https://www.mis.mpg.de/de/publications/preprint-repository/article/2006/issue-137)；
[原预印本](../papers/ecevit-reitich-2006.pdf)。
本轮直接核对 Theorem 2.1、(2.12)–(2.13)。
该版印的是 \(-\min\{2P/3,Q+1/3\}+|\beta|/3\)，
不是 ER09 的指数。两版都能达到任意预先固定的代数阶，
但引用具体阶数时不能混写。它也只是电流展开。

## 3. Melrose–Taylor：真正可引用的较窄 Poisson 引理

来源是 Richard Melrose、Michael Taylor，
*Boundary Problems for Wave Equations With Grazing and Gliding Rays*，
作者网站的 241 页书稿：
[公开原稿](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf)；
[本项目固定副本](../papers/melrose-taylor-grazing-gliding-author.pdf)。
所读 PDF 无本轮可据以认定的正式出版版号；用题名、页数和下文 SHA256 绑定。
它不同于 DGS/ER 引用的 *Near peak scattering and the corrected
Kirchhoff approximation for a convex obstacle*，Adv. Math. 55 (1985),
242–315，[原刊 DOI](https://doi.org/10.1016/0001-8708(85)90093-3)。
后者 Theorem 9.27 本轮通过 DGS/ER 的明确引用读取，未取得并独立通读
其原刊全文；不能把书稿 Proposition 7.1.9 写成该原刊定理。

**可用的外部引理，严格按实变量微局部范围表述。**
在实领圈 \(0\le x\le\epsilon,\ |y|\le\epsilon\)，令 \(P\) 为
光滑系数二阶实主型算子。边界非特征，指定非零余向量是简单衍射切点：
书稿 (7.1.4)–(7.1.7) 给出
\(p=\partial_\xi p=0\)、\(H_x^2p\ne0\)、\(H_p^2x>0\)。
Proposition 7.1.9，pp.111–113，构造局部 Fourier–Airy 算子
\[
 E_\pm f=L_\pm J^{-1}f,\qquad
 L_\pm F=
 \int e^{i\theta(x,y,\xi)}
 \frac{g(x,y,\xi)A_\pm(\zeta(x,y,\xi))
       +ih(x,y,\xi)A_\pm'(\zeta(x,y,\xi))}
      {A_\pm(\zeta_0(\xi))}
 \widehat F(\xi)\,d\xi .
\]
其中 \(\zeta|_{x=0}=\zeta_0=\xi_1^{-1/3}\xi_n\)，
\(h|_{x=0}=0\)，\(g|_{x=0}\) 椭圆，
\(J=\left.L_\pm\right|_{x=0}\) 是椭圆 Fourier 积分算子。
\(J^{-1}\) 是微局部参数逆，因此
\[
 PE_\pm\equiv0,\qquad \gamma_0E_\pm\equiv I
 \quad\hbox{模光滑算子，限于指定余向量邻域。}
\]
这确实是从 Dirichlet 数据到**体内场**的算子，而非从密度到边界电流的公式。
高阶幅度由同一 eikonal/transport 系统得到，不能独立指定高阶 launch 数据。

余项不是只作形式记号：证明的 (7.1.20)–(7.1.22) 给
\[
 |\partial_{x,y}^{\beta}G(x,y,\xi)|
 \le C_{L,\beta}|\xi|^{-L}\qquad\text{每个固定 }L,\beta,
\]
这里 \(G e^{i\theta}\) 是 \(PE_\pm\) 的余项积分核幅度，
\((x,y)\) 仍为实变量。它包括实法向导数的控制。
Proposition 7.3.2，p.115，对过去为零的波方程 Dirichlet 解
将 \(E_+\) 与真正的向前传播解识别到光滑差。
这支付实变量的出射方向选择机制；没有同时给出
本任务定常场在复法向顶部的任意阶小量。

**准确断点。**
书稿 §6.1 的 almost-analytic 变量是余频率 \(\xi_n\)，
不是物理法向 \(x\)。§4.3 的相位在另一侧仅按边界 Taylor 级数满足
eikonal 方程，随后光滑延拓；Chapter 2 开头 p.25 明确提醒，
相关正规化 Taylor 级数即使原问题解析也不一般收敛。
因此“几何解析，所以直接把该光滑 parametrix 的 \(x\) 换成
\(\omega t\)”不是现成推论。这里没有否定有限阶复法向构造；
只是不允许自动升级整个光滑正规化。

另一个必要的范围转换是：该命题作用于实主型的波算子。
定常 \(-\Delta-K^2\) 的普通齐次主符号是椭圆的，
而旋转后的 \(P_K\) 更不是命题中的实主型算子。
需通过时间频率约化或明确的半经典版本说明使用方式。
不能只将 \(P=P_K\) 填入命题的字母。

## 4. Taylor 修订讲稿：确认直接输入与 Airy 分支

本轮新增下载 Michael Taylor，*Diffraction Effects in the Scattering
of Waves*：
[作者 PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf)；
[本地 PDF](../papers/taylor-diffraction-effects-author-revised.pdf)；
[提取文本](../papers/taylor-diffraction-effects-author-revised.txt)。
它是 1981 年同名文章的重新 TeX 排版修订本，26 页；
PDF 元数据为 TeX output 2013.07.12，正文明确修正 (5.14)、(5.19)，
并省去原版系统部分。不能按原版 271–316 页码引用这份修订本。

直接读 §1 pp.2–6、§2 的场到 DtN 连接 pp.6–8、
§5 pp.17–20 和版本说明。§1 适用于一般维数的光滑正曲率凸外域，
(1.5)、(1.8)、(1.10)–(1.12) 再次明确：
先构造带 Airy 商的**场**，令第二幅度在壁面为零，再以 \(F=J^{-1}f\)
接入原边界负载。§2 (2.3)–(2.5) 才在壁面微分，得到
\(N=J(AQ+B)J^{-1}\)。这精确说明边界展开为什么遗漏正常向的分子。

§5 (5.7)–(5.10)、Lemma 5.1 给直接平面波输入在 \(J^{-1}\)
下的三次相位及完整符号幅度；这为从原输入而非远点源开始提供机制。
但该节 (5.1)–(5.2) 的定常示例明确写在 \(\mathbb R^3\)。
本报告只取这一输入机制说明，不把该节 Theorem 5.3 作为新增二维定理。
二维边界定理仍按 ER/DGS 的实际范围使用。

**约定核对。** 修订讲稿 §1 用
\(A_\pm(z)=\operatorname{Ai}(e^{\pm2\pi i/3}z)\)，
DGS 明确指定其所用 \(A_+(z)=\operatorname{Ai}(e^{2\pi i/3}z)\)；
而书稿 Appendix A (A.0.3) 的 \(A_\pm\) 标签用相反的符号。
后续应按实际函数、时间 Fourier 约定和出射条件绑定分支，
不能只因都叫 \(A_+\) 就逐字替换。
这不是改写已接受的 4a 归一化，也不以讲稿代替 4a 的实际源检验。

该讲稿同样使用实、光滑相位及 Whitney 延拓，误差为实变量
模 \(C^\infty\)；没有额外提供复法向高阶余项。

## 5. Laubin：解析体内构造是正面输入，但参数和区域仍需接合

P. Laubin，*Paramétrix 2-microlocales de la diffraction*，
Séminaire Équations aux dérivées partielles (1987–1988)，Exposé XVI，
1988-04-19，pp.1–24：
[官方记录](https://www.numdam.org/item/SEDP_1987-1988____A16_0/)；
[官方 PDF](https://www.numdam.org/item/SEDP_1987-1988____A16_0.pdf)；
[本地原文](../papers/laubin-1988-parametrix.pdf)。
本轮读 §1 的问题假设，§3.1–3.2 的参数/复相位设置与 §4 全部。
公式丢失的提取文本没有作为公式证据；
§4 的印刷 XVI-19–23 五页已逐页看图。

其假设是实解析边界和解析系数二阶算子，主符号实、边界非特征，
在指定 diffractive 或 gliding 区域作第二微局部化。
§4.1 确实构造 \(E\)，作用于其 Sjöstrand 加权解析空间中的输入，
并给出方程与边界缺陷
\[
 P(Eu)=O\!\left(e^{\Lambda\Phi_\mu-\varepsilon\Lambda\mu^2}\right),
 \qquad
 \gamma_0Eu-u=
 O\!\left(e^{\Lambda\Phi_\mu-\varepsilon\Lambda\mu^2}\right).
\]
这里特意用 \(\Lambda\) 代替原文的频率参数 \(\lambda\)，
避免与本项目作用量常数混淆。法向 Fourier 变量沿明确复轮廓积分；
幅度通过 transport 方程构造。边界算子含 Airy 函数及其导数，
在 diffractive 情况下是椭圆双微分算子，可在该解析空间中逆转。
这是真正的解析 Poisson 方法和余项控制，不是只有波前集陈述。

**不能忽略的两个参数。** 印刷 XVI-20 页说明边界符号按
\((\Lambda\mu^3)^{-1}\) 展开；§4.2 的估计要求
\(0<\mu<\mu_0,\ \Lambda\mu^3>\Lambda_0\)。
其构造选择第二微局部非零法向方向（§3 的 \(\eta_{01}\ne0\)）。
这不是对所有 \(\mu\) 到零且任意 \(\Lambda\) 都一致的单参数定理。
本任务整个 glancing 补丁穿过真正的转折点，不能未经参数对应就
用这一离开第二微局部零方向的估计代替完整 Airy 过渡。

**确切区域断点。** §4.2 (4.1)，XVI-22 页，允许部分切向/变换变量复化，
但物理法向明确为 \(0\le x_n\le r\) 的实数。
其进一步 Gaussian 型界 (4.2) 又要求 \(x'\) 实。
后一页随 \(x_n+\mu^2b\) 的方向分情形控制临界点贡献；
这是不能无条件旋转 \(x_n\) 的具体位置。
核与相位的局部全纯性提供延拓的候选方法，
并不保留原有实法向不等式的指数符号、轮廓端点衰减或常数。

其权重是 \(\Phi_\mu\)，不是本项目 \(-N\Gamma\)；
输入也尚未经过原平面波的变换、边界逆和逆 FBI 重建。
原文没有本任务有限位似族/全部入射的一致常数清单，
没有 \(\omega t\)、\(b_K\) 或完整重叠上的第一模场/梯度余项。
§4 的 Proposition 4.1 特别处理 **gliding-hyperbolic** 边界逆，
还保留有限 Neumann 迭代的余项 \(v_N\)；不应摘掉该余项，
也不应把这个不同几何的命题当作凸外域所需的一条统一定理。

因此可以把 Laubin 作为解析核、边界逆和轮廓的技术来源；
尚不能按它的某个现成式子宣布本任务 (a)–(c) 完成。

## 6. ZF 与 Hargé–Lebeau 的准确复用边界

**ZF83/84 的既有正面结果保留。** 来源和全篇历史阅读记录见
[two_phase_creeping_source_audit.md](two_phase_creeping_source_audit.md)。
Zayaev–Filippov 1984 俄文原刊 LOMI 140, 49–60：
[官方原件](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502543140/LOG_0013.pdf)；
[本地 PDF](../papers/zayaev-filippov-1984-friedlander-keller-gdz.pdf)。
本轮只重新看印刷 pp.51、53，而非声称又全文审了一遍。
Theorems 1–2 的对象是边界源 Poisson 核，保留两条复 creeping 路径；
证明 (2.4)–(2.6) 真实保留场差及梯度差的拼接缺陷。
这正是本任务应模仿的完整缺陷账本。

其切向排除条件是 \(\alpha_M>C K^{-1/3+\epsilon/2}\)，
\(\epsilon>0\) 先固定；对数重叠
\(\alpha_M\asymp K^{-1/3}\log K\) 终究小于此门槛。
不能令 \(\epsilon=\epsilon(K)\) 而沿用未量化的常数。
近壁结论的法向尺度 \(K^{-2/3+\epsilon}\) 也不能直接覆盖
\(b_K\asymp K^{-1/3}\log K\)；远壁定理仍保留上述切向排除，
且其结论是实空间点的核，不是旋转复领圈余项。
1983 前件在 [官方原件](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502541903/LOG_0012.pdf)
中已有完整保存，本轮继承其已读记录，没有重读全篇。
点源到系数一平面波的定量复余项仍未支付；本任务直接输入可以绕开它，
但不能声称该极限已由本轮解决。1984 (1.11) 的曲率幂次印刷不一致仍保留。

**Hargé–Lebeau94**，*Diffraction par un convexe*，Invent. Math. 118,
161–196，[DOI](https://doi.org/10.1007/BF01231531)；
[本地原刊](../papers/harge-lebeau-1994-gdz.pdf)。
本轮仅看印刷 pp.168–169 的算子、复法向域、实测度，
及 p.176 Lemma 6 的陈述。该文允许切向光滑、法向全纯系数，
给指定复变形上双端 Dirichlet realization 的加权 resolvent 估计。
它是这里真实且有价值的复法向误差控制机制；
但这一引理不构造原平面波的非齐次 Poisson 核或高阶 launch 数据。
其谱参数、权重和常数条件不能被省略。
没有重做其能量证明，也没有以它替换本项目固定 \(\eta\) 与 endpoint 的状态区别。

## 7. 给 max3 的可直接使用的来源结论

| 所需内容 | 已读来源确实给到哪里 | 第一个仍需支付的连接 |
|---|---|---|
| 原单位平面波的边界符号和高阶切向余项 | ER/DGS；4a 的实际归一化按其原范围保留。固定切点邻域覆盖对数切向带 | 不能把边界余项直接当作受控的法向延拓 |
| 从 Dirichlet 负载到体内场 | MT Proposition 7.1.9：\(L_\pm J^{-1}f\)，实变量模光滑；实法向导数也有 smoothing 估计 | 定常出射约化，随后 \(\omega t\) 上的量化余项与边界逆误差 |
| 解析幅度、复轮廓、极小局部缺陷 | Laubin §4：解析双微局部构造，保留 \(\Lambda,\mu\) 和 FBI 权重 | 原输入/逆变换、转折核心、旋转物理法向域及其常数 |
| 复法向加权 bulk 逆 | HL94 Lemma 6；本项目 16c 为固定余量，de920 为作者候选 | 逆估计的右端必须由显式构造支付；逆本身不给 launch 场 |
| 两路径场/梯度拼接 | ZF84 (2.4)–(2.6)；历史完整源机制 | 从实核与幂次过渡域转到直接平面波的对数复领圈 |
| 第一极点及所有高阶 launch | DGS 的 \(\Psi\) 极点信息与 MT 的同一 transport 机制 | 对完整 Poisson 场作两变量的极点提取及高阶余项，不能只比壁面电流 |

建议从 MT 的 **场公式及其 \(J^{-1}(-p|_{\partial B})\) 输入**
出发核对，按需要利用 Laubin 的解析构造；所有符号的相位和出射
Airy 分支先与已接受 4a 对齐。要证明的第一新命题应明确包含：
在该复法向域，有限截断的 Poisson 场、所需一阶正常向导数、
\(P_K\) 缺陷及边界参数逆缺陷的一致估计。
对每个先固定的 \(M\)，在各自指定区域要求
\(\|e^{N\Gamma}P_KG\|_2\)、\(\|e^{N\Gamma}P_KC\|_2\)
及散射部分的顶部 cutoff 缺陷为 \(O(K^{-M})\)，包括正常向补全的成本。
允许直接证明有限阶版本；本任务并不要求先证明收敛的全解析正规形。

这个第一命题建立之后，才可在同一场中提取第一出射模并定高阶
launch 系数。对架构 (18) 的消费者，必须控制
\[
 \|e^{N\Gamma}(G-C)\|_{L^2(\mathcal O_g)}
 +K^{-1}\|e^{N\Gamma}\nabla_{s,t}(G-C)\|_{L^2(\mathcal O_g)}
 \le C_MK^{-M-2},
\]
或直接估计完整切换 commutator。
壁面 Dirichlet/Neumann 首项相等不支付该范数。
可采用活跃高度 \(H K^{-2/3}(\log K)^{2/3}\)，但它以上直到 \(b_K\)
的正常向补全及所有高模尾仍须一起控制。
同一 \(G\) 的归一化法向迹还须满足架构 (19)：
与原平面波 Fock 截断之差的 \(j=0,1,2\) 加权切向导数，
各乘 \(K^{-j}\) 后为 \(O(K^{-M})\)，并包括 transport 实际使用的其他固定阶。

边界输入 \(f=-p\) 经过参数逆通常只模 smoothing 等于原负载，
不能据此写“精确零边界”。若选择显式 lift，应支付架构 (15)
的完整切向导数代价。顶部 cutoff 应作用于出射散射部分，并保留
精确入射场及其原 cutoff 强迫，不能把总场整体删掉后声称方程缺陷为零。
固定目标精度之后再选 \(D,H\)、有限阶数，最后选 \(K\)；
不把随 \(K\) 改变阶数或小参数当作来源已经允许的操作。

这里没有要求重新求解远点源极限、重审 endpoint 能量、
全局有限 transport/周期缝、两相下界或所有实相的 Gram 问题。
这些后续问题没有因当前来源读取而自动完成。
R009/R017 的完整实际源、相位和补偿结果，以及
C093–C095 的“同一原平面波实现局部输入、保留全部反馈、联合闭合误差”
继续作为高可信正面基线；本件只读了既有
[平面历史地图](planar_positive_history_coverage.md) 和
[C093–C095 接口地图](c093_c095_positive_interfaces.md)，
没有重审其原证明或把三维公式移植成二维事实。

## 8. 有界检索、实际读取与保全记录

先读固定 PROBLEM、当前 GUIDANCE、当前 OPERATOR 偏好、
本任务和 max3 任务。完整架构的算子、源、模态、拼接、§8 命题和
依赖图已分段读；ER/DGS、两路径审计和 SURVEY 的相关来源段落已核对。
另用既有 logarithmic_glancing_primary_source_audit 与
sharp_action_actual_source_upper_audit 定位 Laubin/HL 原页，
没有将这些助手报告当作原生事实。

在 ER/DGS 与 MT 书稿未给出所需复法向估计后，做了一轮窄
search_arxiv_theorems 查询，明确询问解析凸障碍的出射 Fourier–Airy
Poisson 场及正常向全纯余项；服务成功返回，但五个结果均未命中
该 glancing 构造。没有把不相关结果列作数学证据。
随后作窄公开检索：Near peak 原文/作者站，
glancing–Poisson–analytic–complex，Laubin 1988，
以及 Hargé–Lebeau 和 ER06 的精确书目。
新跟读的是 Taylor 修订作者讲稿；Laubin/HL 使用本项目已存原件。
没有扩展为新一轮 creeping-wave 全面综述。

Near peak 原刊全文未在本轮获得；公开原刊摘要只用于书目定位。
ER/DGS 的 DOI 浏览返回访问错误，但现存正式版 PDF 与文本可完整读取，
因此这不是原文缺失。未重新下载已有论文，未重复不可访问的 BDSS A.2 任务。
新增 Taylor PDF 为 216409 bytes，SHA256：
728faecf3f1c70a2592b38ea9b7ce4852096f10b13df44d43771ed676c2abfa2。
文档下载、文本提取、页面查看及保全哈希均为文件处理，没有进行数学计算。

本轮固定读取版本的 SHA256：

| 文件 | SHA256 |
|---|---|
| melrose-taylor-grazing-gliding-author.pdf | 2da4879e83093b1c9e3620862696e5b6f0f33643898948e88c7cb7f56d055ba8 |
| laubin-1988-parametrix.pdf | db7879f129344e045e498ff73d947292f7c938a6840d034fc5bb5338a2d4ecb6 |

保全对象，写本报告前已核对与旧审计的绑定一致，完成时再次核对：

| 原文件 | SHA256 |
|---|---|
| exact_action_full_candidate_audit.md，409 行 | 6d6ca98fcba194198eecaa400721298a79cfc5cd2bb075434d28f3c3d7af8e67 |
| workers/max3/drafts/W_exact_action_current_and_residual.md | 886474b8584c4f511310699790f69d4ab163b9a91c1dba5831bbadbae6541de5 |
| workers/max3/drafts/W_exact_action_external_refs.json | d8c2e1b9b5525fede251a4800472aa1cff0ceddd82e0eb31633615fb77fd7645 |
| worker_report/max3/20261021T172910Z.md | 766a6f2a96c16bc53f2db38f56bd906e8d32f43f27c65c9b8110b46fb93dfc69 |
| full_action_residual_architecture.md | 1d47a35a8d0a7f54f9d85f674c83ad5ecc87a1b29d47f68d6af21863d6b769ac |
| two_phase_creeping_source_audit.md | a7eeb205837a35fa386d125b5cb93cecda79dd78de3ade789e4a8d5c722feff8 |

只新增本报告及 Taylor 作者 PDF/提取文本。未改原审计、冻结稿、
PROBLEM、GUIDANCE、SURVEY、ROUTES、GM/fact、工人记忆或任务；
未启动角色、提交 gate、改变 Goal/模型/账号或发送外部消息。
本轮以这份限定来源报告结束，后续数学导入仍由工人和 verifier 负责。
