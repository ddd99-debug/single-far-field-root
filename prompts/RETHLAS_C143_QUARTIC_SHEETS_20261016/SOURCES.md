# C143 固定来源、证据等级与本次阅读范围

仓库 ddd99-debug/single-far-field-root。
C142 activation 前缀：
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/。
最终回执 f4788f132341cad3e94de5e98ab789add29b72bb。

## 主定理 T_ell

数学ref d7d86a40dd16e813e4a87d3a590833a46f1d797d，前缀后接 candidate_001/files/math/。
- PROOF.md：本次逐段读完数学§§1–10；旧输入附录不作新指令。Git blob c466ae4eac3653b03fb737d5d8f8d77c54ec2354；review记录SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353。
- DEPENDENCIES.md：Git blob 1ba56af074d3722ad5e55466ee30706141898e69，完整读取。
实际主核验ref c96b2243401bf81a6f3cee6e806df3819a0153f4，accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json；Git blob 2ce2e77cd60f77b6e31499b86eac763942bcd179。实际correct且critical_errors/gaps空，只覆盖任意椭球参考。

主证明：
https://github.com/ddd99-debug/single-far-field-root/blob/d7d86a40dd16e813e4a87d3a590833a46f1d797d/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/candidate_001/files/math/PROOF.md

可用的非椭球基础：固定真实外域正问题、完整Green双层/单层、真实法向正规点稠密、实际域中可达壁的条件闭合。不可直接搬用：二次势带宽、联合分离、焦盘、全Omega×Q延拓、径向常数律。

## 四次扩展及条件性准则

数学ref 93296a491f08c20fea931e06403bec04d46e721e，extension_candidate_001/files/math/extension/。
- PROOF.md：本次完整读取§§1–8及最终陈述。Git blob e538cf74897f198a27e9534d314365981211a706。
- STATEMENT.md、DEPENDENCIES.md：本地执行端从同一包取得准确对象并校验，不根据本清单假定其哈希。
- TRANSFERABLE_CRITERION.md：本次读取C0–C4、其条件闭合及主要前件；它仍要求单独的全层排除C4，不能当作无条件非椭球定理。

扩展证明：
https://github.com/ddd99-debug/single-far-field-root/blob/93296a491f08c20fea931e06403bec04d46e721e/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/PROOF.md

实际扩展核验ref 12006ef8193b90b06604b1bc8bc3ddd9d62e2264，final_001/files/math/extension/review_001/ACTUAL_RESPONSE.json；Git blob 313af1c4d9fe94a87b448bef4c90d9d267c16208。这个correct审查同时覆盖T_quartic_product与条件性T_reference_criterion，不是两项无条件唯一性定理。

同一final包的files/math/FINAL_RESULT.md已读取，Git blob 0b29184f9599e9bf45313a78c1b13511f391453e。它明确下一箭头是实际可用替代域和两相位刚性；Horizon权限当轮未允许，未运行形式化。不要把网页授权误读成具体本机权限一定具备。

全对象导航：
https://github.com/ddd99-debug/single-far-field-root/blob/f4788f132341cad3e94de5e98ab789add29b72bb/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/final_receipt_001/files/delivery/OBJECT_INDEX.md
按该索引恢复增量复用的实际commit/path，不在final目录猜不存在的证明副本。

## 旧承重前件

C048固定正问题：6a5d2a2dc566e78aaf92dfedae0cbd329ba58848，下
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md，Appendix F。
SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd。
它给固定光滑障碍实正频率的出射问题及源Sobolev界，不给四次壁的复杂域解析半径。
C139/C140/C141只有实际使用时按C142完整依赖取得，不让所有角色重复读取全部历史。旧correct标签不代替完整承重前件。

## 原始研究线索与准确访问边界

本次网页搜索并读取的是下列原出版站摘要，不是全文定理：
- R. F. Millar, Singularities of Solutions to Exterior Analytic Boundary Value Problems for the Helmholtz Equation in Three Independent Variables. I: The Plane Boundary, SIAM J. Math. Anal. 7 (1976), 131–156, DOI 10.1137/0507012；https://doi.org/10.1137/0507012 。
- 同系列 II: The Axisymmetric Boundary, DOI 10.1137/0510063；https://doi.org/10.1137/0510063 。
- Singularities and the Rayleigh Hypothesis for Solutions to the Helmholtz Equation, DOI 10.1093/imamat/37.2.155；https://doi.org/10.1093/imamat/37.2.155 。该篇是二维问题。
这些来源只是说明值得检查未知Cauchy数据与积分方程的继续，未提供本三维非轴对称四次原场的定理。检索摘要不能完成新颖性核查；不宣称全球首次。

## 本次新增与限制

本次网页逐段读取了主数学证明、完整依赖、两份真实返回、扩展完整证明和最终总结，并核对导航中的来源。没有复跑原生验证、Lean、整个归档逐字节校验或所有旧证明。

MATH_NOTE新增的是：逃逸曲线上的chi精确式及epsilon=1的正下界；完整P法向坐标方程；真实法向商与无平方根源二形式；角径耦合Green起始域；明确区分横向germ、积分周期与物理分支。它们是待核输入而不是新接受事实。随附代数脚本只核对多项式，不证明场继续。

C143发布只增加独立root/*任务文件，旧数学及canonical保持不动。本地执行须在新activation内验证输入和权限；不自动启动无限后继。
