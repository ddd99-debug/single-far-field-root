# R020 来源、准确范围与实际读取

## 一手分析来源

1. M. Costabel, M. Dauge, S. Nicaise, *Corner Singularities and Analytic Regularity for Linear Elliptic Systems. Part I: Smooth domains*, hal-00453934, version 2, 8 February 2010.
   URL: https://perso.univ-rennes1.fr/monique.dauge/publis/CoDaNi_Analytic_Part_I.pdf
   实际核对 §2.6 Proposition 2.6.4（印刷页101–102）的全阶法向递推，Remark 2.6.8（页104）对估计常数依赖的明确说明，以及 Theorem 2.7.1(i)（页104起、主要陈述页105）及其展平/有限覆盖证明到页107。Remark 的依赖量为图半径R*、基础H2估计常数A0、法向主系数逆上界及系数解析模；这些量在本稿§2逐项统一控制。没有把书中逐个算子的结果自动改成任意变化几何上一致。
   PDF解析全文和准确段落已读；此URL的网页截图调用返回Internal Error，二进制下载也失败，故未声称成功渲染该书页面。该失败不影响已取得的准确文字，但应由后续审查注意。
2. 同三作者, *Analytic Anisotropic Regularity of Solutions of Elliptic Boundary Value Problems in Polygonal and Polyhedral Domains*, arXiv:1002.1772, §2 Proposition 2.1，印刷页13（PDF第13页）。
   URL: https://arxiv.org/pdf/1002.1772
   实际阅读并成功截图该页：局部H2解在严格内嵌的较小域上满足有限解析估计。该命题明确引用上述书的Theorem2.7.1；它不另外证明本稿所需的变化几何一致性。本题Lu=0且完整Dirichlet数据为0，只有低H1项保留。没有使用该文角点/多面体结果。
3. NIST DLMF §10.19(i), equation 10.19.2（固定非零自变量、大阶数Hankel渐近）；§10.47, equation 10.47.5（球Hankel与半整数阶Hankel关系）。
   URLs: https://dlmf.nist.gov/10.19 ; https://dlmf.nist.gov/10.47
   仅用于RESULT§7任意载荷向内延拓的全次数指数诊断，所需误差仅o(1)。没有用它报出未认证的数值径向阈值。

## 原字节研究前件

INPUT.json绑定三个全文副本，均位于本版本sources/，不要求读者覆盖其他研究段路径：
- R010_RESULT_original.md：固定解析径向类、实际密度逆一致界与外场连续性。当前仓库已发布的准确原稿，Git blob 0c6ff17ac75081093e6e07f93b629eb623c175b6。
- R019_RESULT_original.md：全角内缩支撑定理、chi预算、数据域/算子域区别。来自本会话实际附件原字节，Git blob b03354c71a4305443693534779a599d4fca2b904。
- R018_RETREAT_RESULT_original.md：实际内缩面完整两项Green表示、全核误差。来自本会话“内缩积分面”原稿，Git blob cd71a1945879b85fc1a51e2ef5126328d27dc717；不是远端R018/v001的“源二次符号”稿。

三个副本只作内容与哈希绑定，没有执行旧程序。R015已有活跃选择不变，本稿主证明不使用R015的参数解析图；§7也直接使用DLMF，不混用R015两版脚本。

## 新推导与引用边界

统一实管、系数模、实际低能量、全阶延拓的本题实例化与收敛识别在RESULT§2–4展开；完整径向递推及Cauchy尾在§5直接推导；R019有限极限接纳范围在§6说明。外部来源不提供本稿的匹配大环域或符号非退化，后者没有被写作已证。未作全球新颖性声明。

不附外部PDF全文。新程序只检验新代数，不验证全一般分析，也不是非作者审查。
