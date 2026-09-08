# 单中心有限多极命题：有界先前文献核查

日期：2026-09-08。仅查既有定理是否直接包含命题；未参与证明生成或检验主线证明，未扩展到全问题，未读取旧项目或接触 B。检索使用公共网页工具，并在作者/期刊原文核对定理；学术数据库 MCP 本会话未暴露。

**检索状态：searched-not-found（在本轮明确范围内未找到直接包含的定理）。这不等于 novelty，也不是命题为真的证明。**

## 精确匹配标准

待验证的是：固定 k>0、d∈S²、z∈R³、有限 L 及任意复系数，

\[
U(x)=e^{ikx\cdot d}+\sum_{\ell=0}^{L}\sum_{m=-\ell}^{\ell}
c_{\ell m}h_\ell^{(1)}(k|x-z|)Y_{\ell m}\big((x-z)/|x-z|\big)
\]

在 R³\{z} 的任意非空 C¹ 二维曲面片上不能恒为**复数零**。要求一个真实中心、有限且固定阶数、一个系数 1 平面波；曲面片不预设闭合、直纹、代数或解析。不把实部零集、无限展开、逼近误差、多中心或多频率结果计为直接覆盖。

## 已核对的最近邻定理

1. **Ramm–Gutman, “Modified Rayleigh conjecture method and its applications,” Nonlinear Analysis 68 (2008), 3884–3908，DOI 10.1016/j.na.2007.04.028。** [作者保存的期刊全文](https://www.math.ksu.edu/~ramm/papers/527j.pdf)；[出版商元数据](https://www.sciencedirect.com/science/article/abs/pii/S0362546X07003264)。读取了 §1–2 的设定、Theorem 2.1/2.3 及证明，核对原稿和期刊版。

   Theorem 2.1（pp.3885–3886）：对有界 Lipschitz 声软障碍、固定平面波及 k，在障碍内放置一个中心；每个 ε>0 有 L(ε) 和系数使有限出射多极和与入射波的边界 L² 残差≤ε，且散射场误差为 O(ε)。Theorem 2.3（p.3888）改为固定 L，但允许中心个数 J(ε) 变化。

   **不直接覆盖。** 前者是随 ε 变化阶数的逼近结论，没有给固定有限 L 的残差严格正或局部零集禁阻；后者还是多中心结果。正文关于通常 Rayleigh 级数的讨论针对无限级数及边界收敛，不是有限项精确表示的“不可能定理”。§2 本身给出证明，不以摘要判断；其 [27] 指向 Ramm, J. Phys. A 35 (2002), L357–L361，未在本轮另行追溯该短文。

2. **Mark L. Agranovsky, “Ruled nodal surfaces of Laplace eigenfunctions and injectivity sets for the spherical mean Radon transform in R³,” Journal of Spectral Theory 7 (2017), 1039–1099，DOI 10.4171/JST/185。** [期刊原文](https://ems.press/content/serial-article-files/33630?nt=1)。核对 Definitions 2.1–2.2、Theorems 2.4–2.7（尤其 p.1042 原页渲染）及其上下文。

   Theorem 2.4 假定不可约实解析直纹曲面且生成直线无平行对：它是一个 Paley–Wiener 特征函数族的共同零集，当且仅当它是 harmonic cone。Theorem 2.5 给可约情形的有限锥面并；2.7 附加 immersed C¹ 后给 Coxeter 平面系。Definition 2.1 要求频率参数的非零偶整函数族及 Paley–Wiener 增长控制。

   **不直接覆盖。** 这里是整族频率的共同零集，且曲面具有直纹等额外结构。2.7 的 C¹ 条件没有删去 2.5 的其他前提。单个 k 的带一个点奇性的 U，不是该已核对定理给出的直接特例。本次仅做适用范围筛查，不声称逐行审计这篇 61 页论文。

3. **Cao–Diao–Liu–Zou, “On nodal and generalized singular structures of Laplacian eigenfunctions and applications to inverse scattering problems,” arXiv:1902.05798v4（2019-06-29）。** [作者原文 HTML](https://arxiv.org/html/1902.05798v4)。读取 Definition 1.1 与 Theorem 2.1/证明：二维中，两条零线以无理角相交迫使无限阶消失。**不直接覆盖**三维任意单个 C¹ 曲面片，也不包含单中心有限 Hankel 限制；这里只作范围筛查。

## 搜索范围与停止点

本轮做了约 20 条关键词/元数据查询及上述定向原文读取。关键词族包括：

- `plane wave finite multipole nodal scattering`；`scattering finite multipole expansion uniqueness`。
- `plane wave nodal surface uniqueness obstacle`；`nodal surfaces spherical waves`。
- `Helmholtz algebraic nodal surfaces`；`Helmholtz nodal rational`。
- `plane wave finite sum Hankel vanish`；`finite multipoles Helmholtz theorem`。
- `scattering amplitude spherical polynomial obstacle`；`scattering amplitude polynomial Dirichlet obstacle`。
- `scattering finite number spherical harmonics uniqueness obstacle`。
- `Schiffer finite spherical harmonics`；`Schiffer finite expansion scattering`。
- `Rayleigh conjecture finite exact obstacle expansion`；`Rayleigh finite nodal Ramm`。
- Agranovsky 直纹零曲面、MRC 准确题名及期刊卷次的定向查询。

检索出现的数值截断、多粒子/电磁多极、有限个形状参数、点源定位等结果，不满足匹配标准，没有据标题或摘要列为已覆盖。未开展 MathSciNet/Zentralblatt 全库检索、付费全文检索、完整引文网络或非英文历史文献追溯；故不作不存在先例或首创判断。

交接建议用语：**“在这一轮有界的一手定理核查中，未找到直接包含该精确命题的结果；命题有效性仍由独立证明审查决定，新颖性尚未建立。”**

已保存两份相关原 PDF 及 `FINITE_MULTIPOLE_SOURCE_HASHES.json`；交付文本为本记录，PDF 仅用于本地复核。另一个临时请求的局部唯一性先例写在 `FINITE_AMBIGUITY_PRIOR_ART_NOTE.md`，与本命题的覆盖判断分开。
