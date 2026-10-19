# MAIN001 一页关键式与合流问题

2026-10-19；RH_MODE=RETHLAS_ONLY；AUTHOR_RESEARCH / D。正文连同 SCOPE_ADDENDUM_001 使用。

**实际对象：** 假设原 X2 同数据对，所有完整胞腔 V_{ja}⊂Q_j，原单位平面 p，原 q_1,q_2 和暴露拼接的实际 q_*。隐藏 H=Q_1∩Q_2 不删，不假定两场相同。

胞腔外法向源为 g=−q_j 于自身非暴露壁，g=q_ell 于另一壁暴露弧。紧支撑 v_{ja}=U_j1_V 满足
\[
Lv_{ja}=\tau_{ja}=-g\,ds,\qquad v_{ja}=-S\tau_{ja}.
\]
对全部原源 μ_a（a=1,2,*），完整同频反应矩阵为
\[
Z_{ab}=\int\mu_a\overline{S\mu_b},\qquad
Z=-F(d)\boldsymbol1\boldsymbol1^*
 +\begin{pmatrix}0&c&0\\\bar c&0&0\\0&0&0\end{pmatrix},
\]
\[
c=\int_H(\nabla U_1\cdot\nabla\bar U_2-k^2U_1\bar U_2)
 =-\int_{\Gamma_1\cap\Omega\cap G_2}q_1\overline{(p-S_2q_2)}.
\]
其反Hermitian部分恰为 \(-\|F\|^2\boldsymbol1\boldsymbol1^*/(8\pi)\)。原单位 p 使 F≠0 并固定 −F(d) 项，但该严格共同辐射量在全部非辐射胞腔方向上为零；跨色隐藏块未被迫零。即使 H为空、c=0，也没有推出各胞腔场零。矩阵化不登记为新 I 级源估计。

**不同攻击已算：** 对完整胞腔及精确同频数学指数 ζ²=−k²，
\[
\int_{\partial V}\chi e^{\zeta x}g
 =-\int_V U_j e^{\zeta x}(\Delta\chi+2\zeta\cdot\nabla\chi).
\]
在实际角 β∈(0,π)，首项系数为
\[
mc_m\Gamma(m)\tau^{-m}
[-a_0^{-m}+(-1)^\ell a_\beta^{-m}]=0,
\quad m\beta=\ell\pi.
\]
另一实际相位同样相消。用 s_j=U_j−p 重算时，p 的完整 Cauchy 项等于 ∫pL(χe^{ζx})，与截断体项共同恢复原式；|p(0)|=1 不给未抵消常数。

**新增/复用：** 完整法向、有限图/两相阶数和隐流体是 R001 复用；隐藏能量项已有 R009 来源。本阶段新写的是全源复矩阵、逐胞腔分块和此次复指数/原 p 的失败计算；没有 T/S/I，实际排除类数0。

**下一单一决定：继续本轮合流。** 将 A/B 全文实际得到的边/顶点关系代入上述完整隐藏配对与 `S_*q_*=p in Ω, U_j=p−S_jq_j in Q_j`，检验是否真正新增非局部限制，并保留 H为空的非零胞腔情形。只给局部 jet、零辐射或同一 Green 式即不能通过；不扩写更高阶局部矩，不重开 R009 默认反射路线。

**第一未证箭头：** 原固定平面及两完整原壁的同时源实现 ⇒ 非零完整 X2 胞腔系统不相容。M/N2/X2/原题均未证；这只是阶段 CHECKPOINT。
