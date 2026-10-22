**共形边界算子系数结构与原单平面波：有界一手文献筛查**

2026-10-21 UTC。执行 helper_conformal_operator_single_input_20261021.md；身份为同一 sub2 的文献与接口顾问。本报告不是事实提交、证明认证或新任务分配。

**结论：零个合格新探针。** 找到了真正的有限频率 Helmholtz 共形基展开，也找到了保留单个复 Cauchy 数据的共形逆散射方法。因此不能用“一个向量不能决定一个矩阵”概括此方向。当前未付的步骤有明确位置：有限频率展开没有把原实际源的一次响应变成可递推的几何系数数据；静态 GPT 反演消去公共因子时使用的输入并非原平面波响应；单次 Cauchy 数据的已读方法依赖低频、局部非退化和正则化条件。这三项缺口均未被所读定理补上。

保留三个有用机制：一般光滑几何上的有限 k 算子范数展开；极端电导率下真实存在的 Faber–GPT 三角恢复；把 Helmholtz 与 Laplace 的完整前向解之差反馈给共形反演的低频迭代。没有把任何一个机制包装成已具原固定源入口的 worker 命题。

**原问题与证据边界。**

原目标仍是 PROBLEM.md 的任意允许连通光滑平面障碍、连通完整外域、固定 k>0 与 d、系数为一的原入射 p(x)=exp(ik d·x)，以及所有观测方向上的同一复远场。没有增加入射方向、频率、对称性、有限 Laurent 假设或近圆假设。本文的“新结论缺失”是对已读文献接口的判断，不是对此方向的不可能性定理。

按任务读过 R002 焦点/Schwarz 实际源审计、operator_methods_single_column.md、SURVEY 的相关算子部分，以及 planar_positive_history_coverage.md 中指定路线的覆盖记录和 c093_c095_positive_interfaces.md。原始历史长文没有重新认证；历史评价以下述已审计记录为依据。新近原生事实 d485c004149d13c6、62d3bf00a06845a8、45afb76ace565c1e 本次经 fact_get 读了完整陈述，未读取其全部证明，也未把文献自动升级为原生事实。

**一手版本与实际阅读账本。**

| 文献 | 精确版本与原始来源 | 实读范围、未读边界 |
| --- | --- | --- |
| M. Beceanu, J. Hong, H.-K. Kwon, M. Lim, The Eigenvalue Problem for the Laplacian via Conformal Mapping and the Gohberg–Sigal Theory | 正式版 Potential Analysis 64, article 48 (2026)，2026-02-25 发表，[期刊全文](https://link.springer.com/article/10.1007/s11118-026-10283-y)，[正式 PDF](https://link.springer.com/content/pdf/10.1007/s11118-026-10283-y.pdf)；同时核对 [arXiv:2112.11026v2](https://arxiv.org/abs/2112.11026v2)，2024-10-21 | 正式版 §§1、2.2 的定义与静态公式，§3.1 的 Lemmas 3.1–3.3 及证明，§3.3 的 Theorem 3.2 及完整系数展开证明，§4 开头 Theorem 4.1 的陈述。§3.2 误差率仅读定理，未认证其全部技术证明；未读完后续谱逼近和形变证明。预印本有限算术定理是 3.8，正式版是 3.2，不能混用编号。 |
| D. Choi, J. Helsing, S. Kang, M. Lim, Inverse Problem for a Planar Conductivity Inclusion | SIAM J. Imaging Sci. 16(2) (2023), 969–995，[正式全文](https://epubs.siam.org/doi/full/10.1137/22M1522395)；[arXiv:2206.05593v3](https://arxiv.org/abs/2206.05593v3)，2023-01-19 | 预印本的物理模型、GPT/FPT/Grunsky 定义、§3 极端电导率恢复、§4 因子分解与反演证明；正式 HTML 核对 Theorems 4.2、4.4、Lemma 4.3、证明和 Remark 4.5。另读 Grunsky 的 ℓ² 界及 Lipschitz 延拓假设。未把数值恢复部分当证明，未完整认证 Lipschitz 延拓证明。 |
| D. Choi, J. Kim, M. Lim, Shape reconstruction of a conductivity inclusion using the Faber polynomials | [arXiv:1901.01044v1](https://arxiv.org/abs/1901.01044v1)，2019-01-04；后来扩展发表为 Analytical shape recovery of a conductivity inclusion based on Faber polynomials, Math. Ann. 381 (2021), 1837–1867，[出版记录](https://doi.org/10.1007/s00208-020-02041-1) | 实读 v1 的定义及 Theorem 3.1 和证明。未取得并通读 2021 正式版证明，故不把预印本定理编号归给正式版。关键极端电导率公式由上行 2023 正式文献 Theorem 3.2 再次核对；未采用旧稿有限 Laurent 存在性结论。 |
| H. Haddar, R. Kress, A conformal mapping method in inverse obstacle scattering | 正式发表 Complex Variables and Elliptic Equations 59(6) (2014), 863–882，DOI 10.1080/17476933.2013.791687，2013-06-26 在线；实际全文为 [HAL hal-00768726v1](https://hal.science/hal-00768726v1/document)，2012-12-23 存档、正文日期 2012-11-07 | 读 §§1–4 至 Theorem 4.1 的收缩证明，以及数值节入射场定义。承重部分是 Assumptions I/II、Lemma 2.1、Lemma 3.1 的证明与 Theorem 4.1。出版站全文 PDF 访问失败，故以下精确公式/页码限于 HAL v1，不声称正式版证明已核验。 |
| Y. Jung, M. Lim, Series Expansions of the Layer Potential Operators Using the Faber Polynomials and Their Applications to the Transmission Problem | SIAM J. Math. Anal. 53(2) (2021), 1630–1669，[期刊原始记录](https://epubs.siam.org/doi/10.1137/20M1348698) | 只读正式摘要与书目；相关 arXiv:1803.09458v7 的版本/标题只作查找线索，未读全文。本文使用的静态层势公式在上述 Beceanu 等正式版 Theorem 2.4 复述处核对，并不声称已独立复核 Jung–Lim 全文。 |

下载件 1901.01044v1 的页边版本戳为 2019-01-04，正文日期却为 2024-12-20；2206.05593v3 的正文日期为 2023-01-23。以上版本身份按 arXiv 版本戳及下列文件指纹记录，不把正文日期另算成未经确认的新版本。

下载的 PDF 与文本保存在本项目根目录 literature/papers/，不在别的项目或历史运行中取证。保存文件及 SHA-256：

- beceanu-hong-kwon-lim-2026-conformal-helmholtz.pdf：de57a88949348b96df2275bb9259b959880d95e43bae70d0429170a9f62e1a7a。
- 2112.11026v2.pdf：d16a327d15f92f0f6186e53f7e9f8734aec8a0a2a0cfc15f8b1de2e86da90ea4。
- 2206.05593v3.pdf：a450b2bce980b99df50388738bdc5af4ad3a96ffe3ac6228b727fa4fe816de84。
- 1901.01044v1.pdf：063caedad2d344d0313f64ec226fc36ba44ce55c4c8877f559846f28bf674069。
- haddar-kress-2014-conformal-obstacle-hal-v1.pdf：f50320c1942eb034de290abbc1e2af829ddc479e4c28d587ed4113c7f982057b。

**有限 k 的完整表示确实存在；它首先是已知几何的前向算子表示。**

Beceanu 等取二维有界单连通 C^{1,α} 域，0<α<1，外共形映射

\[
\Psi(\xi)=\xi+a_0+\sum_{n\ge1}a_n\xi^{-n},\qquad |\xi|>\gamma .
\]

一般表示允许无限 Laurent 级数。边界 x(t)=Ψ(γe^{it}) 的度量 h(t)=|x'(t)|=γ|Ψ'(γe^{it})| 满足 ds=h(t)dt，h 与 1/h 连续有界。无尺度几何基为 e^{imt} 及 e^{imt}/h；前者的系数 ℓ² 范数与物理 L²(Γ,ds) 范数等价。静态公式另用非零模的 |m|^{-1/2}e^{imt} 和 |m|^{1/2}e^{imt}/h；不能将这种重标度后的无限矩阵任意当成同一个无权 ℓ² 算子。

Faber 多项式满足

\[
F_m(\Psi(\xi))=\xi^m+\sum_{n\ge1}c_{mn}\xi^{-n},\quad
c_{1n}=a_n,\quad c_{n1}=na_n,\quad nc_{mn}=mc_{nm}.
\]

归一化 Grunsky 系数

\[
G_{mn}=\sqrt{n/m}\,c_{mn}/\gamma^{m+n}
\]

构成对称、有收缩界的几何矩阵；在静态双层算子的正负频率块之间出现 G 及其共轭。所有 c_{mn} 来自同一个单叶 Ψ，彼此由递推关系联系。这是实质结构，不是任意紧算子的自由矩阵。

正式版采用 Γ^k(r)=−iH_0^{(1)}(kr)/4，和本项目常用 Φ_k=+iH_0^{(1)}/4 差一个整体负号。其 Eq. (1.3) 的完整核展开为

\[
\Gamma^k(r)=\frac{\log r}{2\pi}+\tau(k)
 +\sum_{j\ge1}b_j k^{2j}r^{2j}
       \bigl(\log k+\log r+c_j\bigr),
\]
\[
b_j=\frac{(-1)^j}{2\pi\,2^{2j}(j!)^2},\quad
c_j=\gamma_E-\log2-\frac{i\pi}{2}-\sum_{\ell=1}^{j}\ell^{-1},
\quad
\tau(k)=\frac{\log(k/2)+\gamma_E}{2\pi}-\frac{i}{4}.
\]

因而 Eq. (3.1) 是精确的

\[
K^k=K^0+\sum_{j\ge1}k^{2j}\bigl[(\log k)A_j+B_j\bigr],
\]
\[
A_j\varphi(x)=b_j\int_\Gamma
 \partial_{\nu_y}|x-y|^{2j}\varphi(y)\,ds_y,\qquad
B_j\varphi(x)=b_j\int_\Gamma
 \partial_{\nu_y}\{|x-y|^{2j}(\log|x-y|+c_j)\}\varphi(y)\,ds_y .
\]

Lemma 3.1 对固定正 k 给出 L(L²(Γ)) 中的收敛，不只是 k→0 的形式渐近式。证明在紧边界上估计法向核导数，再用 b_j 的阶乘衰减控制级数。Lemma 3.2 用 K^k 及伴随的紧性证明几何 Fourier 有限截面收敛。Lemma 3.3 将截断收敛在避开支切与零点的紧频率轮廓上统一化；这里的频率轮廓是前向分析工具，不是由单频测量取得的额外数据。

Theorem 3.2 的附加假设才是 Ψ 为有限 Laurent 级数：在此假设下，每个有限截断矩阵系数可由 γ、a_n 及其共轭、倒数经有限标量运算得到。证明把

\[
|z-\tau|^{2j}=(z-\tau)^j(\bar z-\bar\tau)^j
\]

展开为混合单项式，并归结为 K^0、S^0 对 τ^a\barτ^bϕ 及相应法向导数密度的作用。有限 Laurent 假设使每个乘法展开有限；它不是一般算子级数收敛的前提，也不容许将原问题换成有限 Laurent 类。用有限 Laurent 近似边界，并不会自动保留一个假设的同远场障碍对。

这段证明揭示的首个实际障碍是：有限 k 修正引入完整的混合加权密度。即使 j=1，也有 |z|²−z\barτ−\bar zτ+|τ|²；它并未提供从原响应中逐个读出 a_n 的三角公式。这里不能仅凭含有混合项断言三角结构永远不可能，而应准确说，所读证明没有完成这种消去。

还须保留单层的零模：常数 τ(k) 在双层核取法向导数后消失，在单层中却留下 τ(k)∫Γq ds 的秩一项。原 q 的总质量没有被证明为零。不能把双层展开里的消失照搬给实际单层源。

文中 Theorems 1.1/1.2 与 §4 的应用是由已知 Ψ 逼近内部 Laplace 谱。Theorem 4.1 用 ±I/2+K^k 的不可逆性刻画内部 Dirichlet/Neumann 特征值。它不是从一次散射响应恢复全算子、全谱或频率谱流的定理；也不提供原任意 k 下的无条件单层可逆性。

**原固定源可以合法进入表示；但进入后仍是一组耦合未知量。**

以下是对接口的诊断，不是新增原生事实。对一条原障碍边界 Γ，保留其实际完整 q=∂νU，令

\[
Q(t)=q(x(t))h(t),\qquad
f_\Psi(t)=p(x(t))
 =\exp\!\left\{\frac{ik}{2}
 [e^{-i\beta}\Psi(\gamma e^{it})
 +e^{i\beta}\overline{\Psi(\gamma e^{it})}]\right\},
\]

其中 d=(cosβ,sinβ)。以本项目正号基本解写实际表示 U=p−S_\Gamma^kq，则边界方程是

\[
(\mathcal S_\Psi^kQ)(t)=f_\Psi(t),\qquad
(\mathcal S_\Psi^kQ)(t)=
 \int_0^{2\pi}\Phi_k(x(t)-x(s))Q(s)\,ds .
\]

在 u^s(r\hat x)=e^{ikr}r^{-1/2}(F(\hat x)+o(1)) 的远场约定下，同一个源给出

\[
F(\hat x)=-\frac{e^{i\pi/4}}{\sqrt{8\pi k}}
       \int_0^{2\pi}e^{-ik\hat x\cdot x(t)}Q(t)\,dt .
\]

若项目远场采用另一常数归一化，只改变此前因子，不改变源和数据的依赖。对光滑原边界，实际 q 足够光滑；一般层势入口是 S:H^{-1/2}(Γ)→H^{1/2}(Γ)。上述实际源恒等式不需要反演一个可能在内部特征频率失去单射性的 S。将 Q 定义成任意方程解，或为方便选取自由密度，则失去原实际源约束。

变更候选几何时必须共同更新 Ψ、γ、h、p∘Ψ、层势核、实际外域解、q、Q，以及远场观测核。不能只更新 Grunsky 矩阵而冻结 q，也不能把一次已知远场变成各个混合密度 τ^a\barτ^bq 的远场。这正是有限 k 证明中的系数操作与逆数据之间尚缺的步骤。

“原平面波各系数非零”只有在指定展开下才对。其自由圆柱展开的系数 i^m e^{-imβ} 确实非零；作为角向入射密度，它对应 Dirac 分布而非 L² 密度。即使 Ψ(ξ)=ξ，在半径 γ 的边界上，迹的 Fourier 系数已是 i^mJ_m(kγ)e^{-imβ}，可以为零。一般未知 Ψ 的拉回还混合正负模。不能逐项除以所谓永不消失的边界入射系数。

更根本地，外共形拉回 v=U∘Ψ 满足

\[
\Delta_\xi v+k^2|\Psi'(\xi)|^2v=0 .
\]

因此 Faber 的 holomorphic/antiholomorphic 分解不能直接把有限 k 外问题变成常系数圆外 Helmholtz 问题。原平面波拉回同时含 Ψ 和 \barΨ；遗漏度量势 k²|Ψ'|² 就删除了所要研究的几何耦合。一般 C∞ 边界只保证所需外映射及其边界正则性，不保证跨边界全局解析延拓、代数性或有理性。

紧边界上的 Fourier/层势范数收敛也不等于原文中选定非紧归一化分支 S 上的全局增长控制。这里没有产生原 μ 的半矩、端点质量改进、MIN 界、投影 properness 或实际 Schwarz 奇性不抵消结论。

**静态 GPT 的三角恢复是真正的正面机制，但其输入必须逐项核对。**

Choi–Helsing–Kang–Lim 的二维模型是 Laplace 电导率传输：背景和夹杂电导率 σ_m、σ_c，边界满足连续性与通量条件，入射为整个调和场 H，扰动在无穷远 O(|x|^{-1})。有限非零对比度参数

\[
\lambda=\frac{\sigma_c+\sigma_m}{2(\sigma_c-\sigma_m)},\qquad |\lambda|>1/2
\]

使 λI−K* 在相应零均值密度空间上可逆。其定义使用 L²_0(Γ)，层势也有 H^{-1/2}_0(Γ) 入口。G 的有界性属于归一化 ℓ² 系数；GPT 因子分解另含 γ^N、N^{1/2} 等权重，不能无论定义域就把原始无限 GPT 数组视作无权有界可逆矩阵。

GPT N^{(1)}_{mn}、N^{(2)}_{mn} 的定义分别用规定的 z^m、\bar z^m 调和输入产生密度，再取输出矩。两个指标包含输入与输出；不是一条原声学远场的两个已知 Fourier 指标。Faber 基变换是

\[
\mathbb F^{(1)}=P\mathbb N^{(1)}P^T,\qquad
\mathbb F^{(2)}=\bar P\mathbb N^{(2)}P^T ,
\]

其中 P 为 F_m 的下三角系数矩阵，p_{mm}=1，p_{m+1,m}=−(m+1)a_0。Theorem 4.2 将两类 GPT 分解为这些三角/权重因子、Grunsky 块以及包含 (4λ²I−\bar G G)^{-1} 的公共因子。Lemma 4.3 消去公共因子的关键步骤是形成完整矩阵比

\[
\mathbb N^{(1/2)}=\mathbb N^{(1)}(\mathbb N^{(2)})^{-1},
\]

并由它及共轭构造修正矩阵 \widetilde{\mathbb N}^{(1,2)}。Theorem 4.4 再从修正 GPT 的低指标项恢复 γ、a_0、a_m；证明的非平凡机制是公共因子消去后恢复 Grunsky 第一列，利用 c_{m1}=ma_m 递推。正式版 Remark 4.5 明说，有限电导率下，即使恢复固定一个 a_m，这一方法也需要全体 GPT 值。

必须保留的例外是 σ_c=0 或 ∞、λ=±1/2 的极端电导率情形：公共因子化为恒等，Theorem 3.2 给出真正的有限指标递推；相应 FPT 满足 \mathbb F^{(1)}_{m1}=4πma_m。恢复给定 a_m 只需规定的低指标 GPT 子族，不需要声称“所有形状恢复都必须全矩阵”。但本文没有找到从原有限 k、系数一平面波的同一远场提取这组静态 GPT 子族的定理。即使利用互易性交换某些输入/输出指标，物理模型、入射类型和频率改变仍未解决。

因此这条来源给出的是可信的三角机制，而非原问题可调用的三角数据。既不能把多个输入响应的矩阵运算替换成一次响应的加权和，也不能反过来据此宣称一个合适的单次响应原则上不可能携带全部共形信息。

**Haddar–Kress 保留单次复数据，是最接近任务问题的正面来源。**

HAL v1 的二维设置是已知外圈 Γ_1=∂D_1 包围未知声软边界 Γ_0=∂D_0，两个域单连通、边界 C¹，\bar D_0⊂D_1。已知的是同一个总场在 Γ_1 上的复 Cauchy 对

\[
y=(f,g)\in Y=H^{1/2}(\Gamma_1)\times H^{-1/2}(\Gamma_1).
\]

这一点不能简单判成“额外近场测量”：对原假设同远场的一对障碍，在共同包围二者的外圈上，Rellich 唯一性与外域延拓给出同一个实际总场 Cauchy 对。由远场作这种等式层面的转移合法；数值不稳定性不是逻辑数据缺失。

其 Laplace 内核将圆环 B={ρ<|w|<1} 共形映到 D_1\bar D_0，以外边界对应 ϕ 及圆环 DtN 算子 A_ρ 写非局部方程。对复 Cauchy 数据，实部组合给出

\[
\varphi'=
\frac{\operatorname{Re}\{(\bar g\circ\gamma\circ\varphi)
 A_\rho(f\circ\gamma\circ\varphi)\}}
 {|\gamma'\circ\varphi|\,|g\circ\gamma\circ\varphi|^2}.
\]

圆环半径通过选定非零 Fourier 指标的拉回数据共同确定。Assumption I 并非任意光滑声软障碍的定理：域须足够接近圆环，Laplace Cauchy 数据及某个非零指标须使相应固定点映射在 X=H¹_0[0,2π] 的球上，对 Y 的一个邻域统一自映射并收缩，且 ρ 远离 0、1。分母及模式选择所需的非退化由该设置承担，不能从原平面波自动推出。

Lemma 2.1 得到正则化调和反演 R_{α_reg}:Y→C¹ 边界曲线的局部 Lipschitz 界 C/√α_reg。作者随后对每条候选 Γ 重解完整的外域前向问题，定义 F_k(Γ)、F_0(Γ)，并迭代

\[
J_{\alpha_{\rm reg}}(y)
 =y_H+(F_0-F_k)(R_{\alpha_{\rm reg}}(y)).
\]

辅助 Laplace 外场带适合二维低频极限的对数项；不能用普通衰减 Laplace 解替代。证明用含均值修正的单层方程，跟踪核、均值算子、入射迹、解密度及它们的形变导数。对密度差和密度导数差的估计是 Lemma 3.1 的实际内容，不是冻结源后的算子差。

Assumption II 是

\[
\|u^i_k-u^i_0\|_{H^2(D_1)}
 \le d\,|\log k|\,k^2 .
\]

在此条件与小 k、固定形状邻域内，Lemma 3.1 控制 F_k−F_0 的 Y 范数及其 C¹ 形变导数范数，量级均为 K|log k|k²。Theorem 4.1 还要求数据接近已知局部 Laplace 数据、正则化偏差小、频率相对于 α_reg 足够小；它处理该局部正则化迭代的收敛，未给任意固定 k 的全局原问题唯一性。

数值段明确取 u^i_k=(2/k)J_1(kr)e^{iθ}、u^i_0=z。前者是多个方向平面波的角向叠加，不是原系数一平面波。若对原 p_k=e^{ikd·x} 直接取自然静态极限 u^i_0=1，其 H² 差一般是 O(k)，不符合 Assumption II 的 O(k²|log k|)。允许随 k 改选仿射调和近似可以改变这一误差比较，但不会自动提供 Assumption I 所需的统一非退化、局部反演常数和正则化选择。因此没有将此观察提升成“任一平面波都不能满足某种改写后的条件”；结论只是已读定理没有为原任意固定 k,d 的目标付清条件。

**版本校核中保留的两个问题。**

Beceanu 等正式版 p.18 Eq. (3.17) 将非对数常数写成 c_j，而其定义核 Eq. (1.3)、(3.1) 对应的是 b_jc_j；后续同页公式也继承这个差异。本文展示的核采用定义式，有限运算机制不依赖这一系数是否漏印，但没有复制该处常数作为可提交引理。

Haddar–Kress HAL v1 p.14 的 (4.3) 印为 CK|log k|k²<√α_reg max(1,η/4)，而同页证明分别需要收缩因子小于 1 和自映射误差受 η/4 控制。所印 max 条件不足同时推出这两步；这里只记录印刷式与证明要求的差别，不声称正式版仍有此问题，也不静默将它修成已认证阈值。两处均已看原 PDF 页面，截图留在本 helper 的 reading_inputs/conformal_operator/。本任务不启动校勘或证明 gate。

**历史去重与反测试的确切作用。**

- R002 已付的 M007/M010 AUTHOR 有理外映射结果及实际椭圆焦点机制予以保留；本次不重新提议 Schwarz 奇性传递、椭圆 properness 或泛称“奇性必出现”。Martin 的 generically 不能替代原固定源不抵消。
- 原入射 Hardy 类非零不是新系数分离引理：合法同数据差中的入射系数总和为零，该类随之抵消。Faber 基重写没有改变这件事。
- R009 的固定根/源协变及 R017 的平移核失败仍有效。移动障碍或观测参数不会凭空给出另一入射列；本次未调用不可用的入射角微分。
- d485c004149d13c6 的确在光滑、严格凸、连通二维几何中构造有限反足多平面波的嵌套零壁，散射场为零；其匹配核在 H^{-s} 中为相应原子测度的一维张成，而 L² 匹配核为零。它反驳“一切分布核都能正则化”这类通用论断。照明已改变，故不能拿来否定原单个复平面波专属的几何系数机制。
- 62d3bf00a06845a8 提供原假设对的 hidden-fluid 入口、完整实际 q、两行源、选定不可约分支及原 μ 的接口；45afb76ace565c1e 消掉奇异对数损失，包括连续奇异部分。二者没有给原端点半矩，故本文没有借这些未有矩估计交换非紧分支上的系数/积分，也没有重复子任务 sub5 的两色补偿比较。
- R012 的一色全核点极测试及完整两色补偿已付；R013 的有限实际纤维未生成同数据路径。没有把上述前向有限截面变成包络选择或同数据形变路径；sub4 的边界保持原样。
- C093–C095 的一般局部解析输入反演、实际同平面波远端材料照明、完整联合反馈/度数是正面基线。它们阻止把“固定一个输入”本身当作普遍否定理由。本文只检验这些一手二维表示是否已经保留完整连通 Jordan 几何及实际源并完成新的消去，没有移植三维构造，也没有重证历史。

**为何没有合格新 worker 探针。**

| 可保留的精确来源 | 合法原入口 | 首个未付步骤 | 当前能交给下游的内容 |
| --- | --- | --- | --- |
| Beceanu 等 Lemmas 3.1–3.3、Theorem 3.2 | 原 Γ 的完整实际源可拉回；一般 Γ 上有限 k 算子展开成立 | 从同一 F 及实际 Q 的方程中，消去混合加权源并分离至少一个新的几何量；同时处理未知 Ψ、零模及实际源更新 | 可作后续具体恒等式的表示工具；没有新的固定源分离结论 |
| Choi 等 Theorems 3.2、4.2、4.4 | 原边界有共形映射和 Grunsky 关系 | 从原有限 k 单平面波响应取得所需静态 GPT 子族或等效数据；有限对比度还需其完整公共因子消去输入 | 可借鉴三角恢复与共同因子消去；没有已构造的原数据消费者 |
| Haddar–Kress Assumptions I/II、Lemmas 2.1/3.1、Theorem 4.1 | 原同远场可给共同外圈上的同一复 Cauchy 对；前向迭代更新全部源 | 证明原固定 k,d 和一般几何满足所需局部、低频与非退化条件，或给出有内容的替代结论 | 保留同一次数据的完整反馈机制；未得到覆盖目标的严格较弱新中间结论 |

第一行若只命名成“证明有限 k 单列三角唯一恢复”，没有给出可检查的有限消去式和严格较弱的中间结论，实际是在重命名主问题。第二行所缺的是改变物理/输入后的桥，不能偷用静态极限。第三行所缺的是决定性假设，不能用“算法能迭代”代替。因此本轮没有同时满足精确来源、原实际源入口、新且不等价于唯一性的结论、具体消费者、首个有限未付步骤和历史反测试这六项的候选。

只有未来出现明确的完整有限 k 系数恒等式，能从同一原响应孤立一个真实几何量、控制其非零对角与全部混合尾项，并给出弱于唯一性的实际消费者，才有理由重新评估；这句话是重访条件，不是本轮任务分配或新 gate。

**检索范围与结束记录。**

本次窄检索覆盖 Helmholtz/Faber/Grunsky/conformal boundary operator、single incident inverse、Vekua/Faber 组合及上述精确题名、版本和勘误线索。语义 arXiv theorem 查询没有返回合适的额外携带定理；这不证明不存在文献。Helmholtz 线性系统的 Faber 多项式预条件器主要针对矩阵谱区域，未作为物理障碍外映射结果混入。Choi–Lim 2026 年 Faber–Walsh 多夹杂论文只读原始摘要，其模型是电导率/调和多项式输入，未作为有限 k 定理。其他只见摘要的特殊域 Helmholtz 线索没有算成已读证明。

没有扩大先前 actual_paired_source_common_component_screen.md 的增长/GCD/Ax–Schanuel 筛查；没有涉及 max/max2/max3 的半经典任务。没有新演员、worker 分配、gate、GM/fact 写入、worker 私有记忆、Goal/模型/账户更改、数学计算或对外发布。下载、文本抽取、原页查看和文件校验仅用于阅读与版本留痕。旧报告均保留。本 bounded task 到此结束。
