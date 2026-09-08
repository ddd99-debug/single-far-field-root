# 单远场有限歧义候选：附带的一手检索记录

日期：2026-09-08。只做主 lead 请求的少量附带查询；未参与或验证“统一球 + 非零连通分支编码 + 双实特征函数 + min–max”的新候选证明。

**发现直接包含“足够薄 collar / 小法向图扰动局部唯一性”的既有定理。** 因此该局部推论不能仅凭本次推导宣称为新结果。明确指数基数界仍是本轮 searched-not-found，且不代表新颖性已确立。

来源：Plamen Stefanov and Gunther Uhlmann, *Local uniqueness for the fixed energy fixed angle inverse problem in obstacle scattering*, Proceedings of the American Mathematical Society 132(5) (2004), 1351–1354，DOI [10.1090/S0002-9939-03-07363-5](https://doi.org/10.1090/S0002-9939-03-07363-5)。[作者原始稿](https://www.math.purdue.edu/~stefanov/publications/obst.pdf)为三页，已完整读取全部定理和证明；[合作者出版列表](https://sites.math.washington.edu/~gunther/publications/pub1.html)确认 2004 年及期刊页码。作者稿未排期刊页码，以下用作者稿页码。

## 精确假设与已发表结论

- 本文 obstacle 是 Rⁿ（n≥2）中的紧集，边界 C²，补集连通；声软 Dirichlet；入射为系数 1 的 exp(ik θ·x)，散射出射，固定 k>0、θ，所有观测方向的复远场。
- **Theorem 1，p.2**：给定 O₋⊂O₊，且 Vol(O₊\O₋)<ωₙk⁻ⁿ，其中 ωₙ 是单位球体积。若 O₋⊂Oⱼ⊂O₊（j=1,2）并有相同的上述单远场，则 O₁=O₂。在三维，阈值为 (4π/3)k⁻³。
- 定理后的说明明确给出任意参考障碍附近的法向图局部唯一性：图函数的 C⁰ 大小足够小时，同远场只能给同一障碍。该结论不要求频率低或整个障碍直径小。
- **Proposition 1，p.2**：令 Ω_ext 为并集补集的无界分支，Ω_int 为其补集（取相应内部）。若每个 Vol(Ω_int\Oⱼ)<ωₙk⁻ⁿ，则唯一。证明还指出可以改用差集中最大连通分支的体积。它没有要求两障碍共同外域连通，已显式处理可能困住的有界分支。

## 与新增候选的关系

作者原稿 p.3 的证明使用共同外场、差域上的 Dirichlet 特征函数及 Poincaré 体积下界；并且专门说明不光滑差域上的 H¹₀ 归属须用逼近论证。这是可直接引用的已有局部唯一性来源，不能把“薄 collar 谱隙产生局部唯一性”本身当作新结果。

本轮没有在所读来源找到以下精确组合：一族同单远场障碍、每对共同外域连通、从参考场取得统一 B_R、再得

\[
\#\mathcal D\le 2^{\lfloor N_{B_R}(k^2)/2\rfloor}.
\]

上式的正误和新颖性均未在此记录中确认。原稿 p.1–2 的“球内 Dirichlet 特征值计数”用于所需入射方向/频率数量，**不能直接转写为单个远场的障碍族基数界**。

附带检索只覆盖 `inverse obstacle scattering single finitely many obstacles uniqueness`、`inverse obstacle local uniqueness plane wave`、`scattering nodal domains finite uniqueness obstacle`、Stefanov–Uhlmann 准确题名，以及 `single far-field finite number of solutions obstacle`、`obstacle scattering nodal domains finiteness` 六条查询；不扩展为综述。searched-not-found 不等于 novelty。
