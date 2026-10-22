# 真实 shape 导数的有界接口阅读

2026-10-21；sub55；SOURCE/ADVICE_ONLY。来源：[Kirsch, Inverse Problems 9 (1993), 81–96](https://doi.org/10.1088/0266-5611/9/1/005)，[ETH 保存的期刊 PDF](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)。本地 PDF、提取文本及 Theorem 2.1 页图均在 `literature/papers/Kirsch_1993_*`。

实际阅读：§2 的二维/三维设置与固定 k,d、印刷 pp.82–83 的 Theorem 2.1/式 (2.5)，pp.84–87 的变分证明可见部分。p.83 另直接查看本地页图，核对 OCR 遗失的边界式。没有声称读完证明结尾或全文。

定理对 C² 壁与实 C² 形变向量 a 给出：远场形状导数来自真实 outgoing 解 u′，其整壁迹为 `u′=−(a·n)∂_n u⁰`。三维证明拉回到固定参考外域。此处 F 是边界到远场的非线性映射，不是角密度的线性散射算子。

这提供具体物理结构：同一原壁、同一总场 conormal、实局部法向乘子与完整 outgoing 解算子共同出现。它不能仅由任意严格正光滑化 A(t) 推出。但本文所读部分没有相对散射演化的 distribution 非返回定理；也没有给不同拓扑端点一条合法光滑域路径。正生成元因子分解及其 FF4 常数、互易共轭形式，若以后使用，仍须逐项另核，本文未声称它们已由这次阅读支付。

公开检索另定位 Kress–Päivärinta 1999 的 DOI 页面，仅看摘要/书目信息，未读其全文；其它搜索命中不作定理依据。旧 Albicker–Griesmaier/Eckmann–Pillet 的准确限制沿用已读本地笔记，未机械重读它们的原文。没有数学计算；PDF 文本提取与页面渲染只用于阅读。
