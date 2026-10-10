# Ramm 2016：单列数据提升为 Green 核的缺口

Alexander G. Ramm, *Uniqueness of the solution to inverse obstacle scattering with non-over-determined data*, Applied Mathematics Letters 58 (2016), 81–86，研究公告；[DOI](https://doi.org/10.1016/j.aml.2016.02.006)。读取作者站的[期刊排版原文](https://www.math.ksu.edu/~ramm/papers/661j.pdf)，全部 6 页。

本地：[PDF](../papers/ramm-2016-aml-661j.pdf)、[正文](../papers/ramm-2016-aml-661j.txt)。仅为未验收的主张审查。后续版本另见 [1604.01601 笔记](1604.01601.md)。

## 范围

§1：R³ 中有界域、连通 C² 边界、无界自身外域；固定 α₀、k₀>0 的单位平面波；边界为 Dirichlet、Neumann 或常数阻抗 h、Im h≥0。Theorem 1 声称一个非空观察立体角内的 A(β,α₀,k₀) 唯一确定壁和边界条件。其 Dirichlet 部分覆盖项目精确目标。

## 机制和第一缺口

Lemma 4（pp.83–84）先写全 α、β 数据推出 G₁=G₂，再把固定 α₀ 的第二部分当成第一部分的特例。式 (6) 的 Green 远点渐近只把固定 α₀ 信息放在 y/|y|=-α₀ 这个方向；即使允许固定横向位移，也不能得到式 (10) 所需的**所有 y 方向**衰减或球面积分消失。因而第二次 Rellich 没有所需假设。坐标原点可平移不提供缺少的入射方向。

Theorem 1 的 (15)→(16) 随后通过该 lifting lemma，把平面波场换成带可移动极点的 Green 核；奇性趋壁矛盾以此为前件。Remark 4 的 Green 谱积分明确使用所有向量 κ，即所有频率及方向，也不能补固定一列的信息。

## 判断

不作为一般 CB/N 的已有证明使用。可迁移的只有常规 Rellich、互易、完整数据的奇性法；必须保留“完整数据”量词。这里报告的是可定位的推理缺口，不是目标定理的否定。未找到更正该步骤的勘误；搜索未命中不等于不存在。
