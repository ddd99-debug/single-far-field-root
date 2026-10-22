# Stefanov–Uhlmann：固定波数、固定方向的局部唯一性

Plamen Stefanov and Gunther Uhlmann, *Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*, Proc. AMS 132 (2004), 1351–1354；[DOI](https://doi.org/10.1090/S0002-9939-03-07363-5)。本轮读取 [作者原稿](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)，全部 3 页；文件无 arXiv 修订号。

本地：[PDF](../papers/stefanov-uhlmann-2004-obst.pdf)、[正文](../papers/stefanov-uhlmann-2004-obst.txt)。状态：文献意见，非 fact。

## 准确陈述

障碍在原文是 Rⁿ（n≥2）中 C² 边界、连通补集的紧集。Theorem 1：固定 k₀>0、θ₀∈Sⁿ⁻¹；已知两个障碍 O₋⊂O₊，满足 Vol(O₊\O₋)<ωₙk₀⁻ⁿ，ωₙ 为单位球体积。对所有 O₋⊂Oⱼ⊂O₊，同一个固定平面波的完整远场相等推出 O₁=O₂。三维阈值为 4π/(3k₀³)。这里没有整个障碍尺寸小或 k₀ 小的假设，但有**整个允许差层的体积界**。

Proposition 1 使用共同无界外域 Ωext 的补集 Ωint；条件为两个 Vol(Ωint\Oᵢ)<ωₙk₀⁻ⁿ。它包含被并集围住的所有有界共同流体。证明末尾允许按最大连通差域分量的体积作相应替换。

## 机制、可迁移性和限制

同远场给某个非空差域 G 上的非零 H¹₀ Dirichlet 本征函数；Poincaré 不等式给 ωₙ≤kⁿVol(G)，与小体积矛盾。原文处理差域非光滑造成的 H¹₀ 问题，并用 O₊ 外域连通证明隐藏分量也包含于 O₊\O₋。

对 N 可作为严格的局部排除/最小可能差层尺度线索，不关闭大体积的共振壳。不能用“局部处处唯一”推出全局唯一；作者还明确指出形状到远场映射的导数单射本身不足以套隐函数定理。可供 worker 验证的工具是保留隐藏流体的差域体积下界，属于已知技术，不应登记为新一般 CB 进展。指导文件无禁引。
