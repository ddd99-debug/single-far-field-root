# R010 — 外部来源的准确使用和读取状态

## 1. 实际导入的解析边界正则性

Martin Costabel, Monique Dauge, Serge Nicaise,
*Corner Singularities and Analytic Regularity for Linear Elliptic Systems. Part I: Smooth domains*,
HAL hal-00453934, version 2, 8 February 2010.

    https://perso.univ-rennes1.fr/monique.dauge/publis/CoDaNi_Analytic_Part_I.pdf

Theorem 2.7.1(i)，印刷页105–107（PDF零基页104–106）。读取完整定理、解析展平、局部嵌套估计及有限覆盖证明。未声称重证其整个专著前置正则性理论。对本稿的唯一应用：实解析光滑边界局部的齐次Dirichlet Helmholtz解，满足局部H²和覆盖条件，具有边界处阶乘导数界。RESULT §3解释本题的覆盖条件、局部化和Taylor延拓。

作者同一结果的可视核对：
Costabel–Dauge–Nicaise, *Analytic Regularity for Linear Elliptic Systems in Polygons and Polyhedra*,
arXiv:1002.1772v3，§2 Proposition 2.1，印刷页13、PDF零基页12。

    https://arxiv.org/pdf/1002.1772
    DOI: 10.1142/S0218202512500157

该页完整正文和公式已经通过PDF screenshot实际查看。此处只使用其光滑解析边界的局部估计，不使用多边形、多面体或加权奇点结论。原专著的网页PDF截图和直接下载曾返回错误；专著定理/证明通过已成功返回的完整文本阅读，未谎称其截图成功。第二份PDF的页13截图成功，确认紧包含条件是 closure(U) subset U'，不是相等开域。

## 2. 基础工具和直接证明的分工

普通光滑层势的外/内跳跃、局部椭圆平滑、固定实k的外域唯一性/Rellich、Fredholm替代、一维Dirichlet Poincare及全纯函数紧性是基础工具。本文直接给出核差C²→C算子范数连续性、核的紧性、combined算子的阻抗零核证明、密度逆的紧类一致性、全远场连续性，以及无相切解析零芽和径向厚度证明。

曾检索 combined-potential 文献定位，但未导入检索摘要中的频率显式估计或未读定理；也未由此声称一个几何加边逆。没有取得或使用任何新的软件/模型/RH服务。

## 3. 冻结仓库的作用域比较

所有仓库读取固定于 SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。

- continuation_035/RESULT.md：blob 085bb9bad6db8ab809b4cc7974d2994d8eca5f65。它已报告条件性平面端点，因此R010不将自己的归一化推论算成首次端点定理。这次只用于比较，不以其摘要替代P3c证明。
- continuation_039/native_phase_025/RESEARCH_MAP.md：blob 1e5d9220b0b6de40c75a144bd94a48ab88cc808c。确认已有局部族、归一化和条件端点属于前件。未作全历史去重或全球优先权核查。
- R009/v001完整RESULT、R008/v002完整RESULT已在当前会话读取；前者仅用于解释条件出口应用，后者仅界定尚未完成的显式数值步。R010的非接触核心不使用R008数值常数。
- R002有限源定义、R004已建立局部族、R005局部径向化以原文件及其明确候选状态承接；哈希见INPUT.json，不重跑原代码。

本文件不包含版权专著或论文全文的再分发；只保存准确引用、使用范围及阅读状态。
