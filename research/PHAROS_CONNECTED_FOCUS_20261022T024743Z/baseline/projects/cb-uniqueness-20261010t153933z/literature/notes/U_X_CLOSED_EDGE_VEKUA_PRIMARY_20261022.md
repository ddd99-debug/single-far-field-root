**闭圆 flat 架构：窄范围 primary 来源与读取账**

2026-10-22 UTC；sub58；ADVICE_ONLY。对应 [主卡](../../control/launch-20261021/U_X_CLOSED_EDGE_SOURCE_BOUNDARY.md)。本笔记不更新根 SURVEY、路线、共享记忆或事实图。

**承重方法来源。** J. M. Melenk, *Operator adapted spectral element methods I: harmonic and generalized harmonic polynomials*, Numerische Mathematik 84 (1999), 35–69。[正式出版页](https://link.springer.com/article/10.1007/s002110050463)，[正式 PDF](https://link.springer.com/content/pdf/10.1007/s002110050463.pdf)。出版页记录 1998-09-21 修订、1999-09-07 在线发表。PDF 首页印刷 DOI 为 10.1007/s002119900116；本次实际下载地址和当前出版页使用 10.1007/s002110050463，记录两者而不冒称版本不同。

本地 [PDF](../papers/Melenk_1999_Operator_Adapted.pdf) SHA256：
bc2f95b106a7729c469c7fd7ca5162d39cbc52d140f251752a5ed9ae99499c08。
[一次提取文本](../papers/Melenk_1999_Operator_Adapted.txt) SHA256：
f0d48816775212b66ff26ade434f9fe8293b4afd7a002078161af92428969b26。
pdfinfo 核定 35 页；file 的简略页数字段不作页数依据。

**实际原文范围。** 正式文本行 918–1089、1207–1319 已读：§3.1 的系数复乘积域条件 (26)、Riemann 核定义、积分表示 (27)、Theorem 3.7；§3.2 的两个范数定理与 Theorem 3.8/3.11 证明；§3.3 的局部化及 Corollary 3.12。没有读完整论文或全部 Lemmas 3.9–3.10 的证明。

**准确供给与边界。** 原方法用解析核的 Volterra 迭代，把全纯数据传至二维解析系数椭圆解；原定理要求单连通有界 Lipschitz 解域、系数的完整复乘积延拓，以及内部基点。本文已有一般势可用的解析结构，不必把柱坐标势改成常数。需单独核验的是顶点作积分端点时的全阶 flat 保持与非零性，随后才是两壁／三扇区源结论。移动基点的 Sobolev 估计不是这个结论；局部统一常数保留内球条件。主卡 (3)–(5) 为针对本题写出的候选接口，不属于引用论文的既成 closed-edge 定理。复化系数直接从主卡 (3) 计算，不机械抄入原文不同算子符号约定。

**检索及其它版本，分别记账。**

| 来源 | 本次实际状态 |
|---|---|
| Melenk, ETH Research Report 97-07, May 1997 | 先读 [原报告 PDF](https://www.sam.math.ethz.ch/sam_reports/reports_final/reports1997/1997-07_fp.pdf)，本地 Melenk_1997_07_Bergman_Vekua.pdf／txt；文本 1169–1335、1431–1517 相关段已读。随后找到正式版并以上述正式版核对；不再用旧 Corollary 3.12 的范围代替修订版。 |
| E. Kreyszig, *Function theoretic integral operator methods for partial differential equations*, CMB 23 (1980), 127–135 | [官方 PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E4DC52A35E111DD8C23A87AE3B4B4B4A/S0008439500064225a.pdf/function_theoretic_integral_operator_methods_for_partial_differential_equations1.pdf) 的 pp.128–130／Theorem 2.1、Definition 3.1 读作定位。它是综述，不能替代本次采用的原研究正文或扇区端点核验。 |
| S. C. Eisenstat, Yale TR12；后发 SIAM JNA 11 (1974), 654–680 | [Yale PDF](https://cs.yale.edu/publications/techreports/tr12.pdf) 已下载；一次文本提取为空，web 截图请求也失败。仅检索摘要／[正式出版页](https://epubs.siam.org/doi/abs/10.1137/0711053) 已读，未读 carrying proof，不以其为承重前提。 |
| 2011 常系数 Helmholtz Vekua；2024 径向 bicomplex Vekua | 仅命中元数据／摘要，没有全文读取或调用。常势或径向势条件并不自动覆盖主卡 \(Q(x)\)。 |

查询过一般解析系数 Bergman/Vekua、sector/flat/singularity、单变量势 transmutation、正式版和 corrigendum。Matlas 完整数学查询返回的是不相关定理，未发现合适命中；不是服务故障，也不能推出无相关定理。随后用公开 web 检索取得以上原件。定向勘误查询未返回相关项，不声称完成穷尽勘误调查。所用正文没有落入本项目 do-not-cite 清单。

Kreyszig 原文已保存为 [本地 PDF](../papers/Kreyszig_1980_Function_Theoretic_Operators.pdf) 及同名一次提取 txt；PDF SHA256 为 48b80d18abcb30f15cda5b3b787d28d31cd331afd2cca107abc75279d2fdf51e。

这里新增的是一个有准确系数／端点义务的可检查方法入口，不是原题源限制。尚无从该变换到原单位平面波、完整出射场、两个合法有界 CB 的结论；这些均保持主卡的明确边界。
