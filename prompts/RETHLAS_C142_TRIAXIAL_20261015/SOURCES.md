# C142 固定来源与编制阅读范围

## C141直接前件

仓库ddd99-debug/single-far-field-root。正文提交
83e882173d92252065ae4c7838258b69c2acd679；前缀
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_141/activations/20261015T134639Z/publication/archives/candidate_001/files/math/。

- PROOF.md：完整§§1–9。Git blob c95b1ec5ac00e6fba3118c9bd938912aa2bf6f47；54,888字节；SHA-256 1af9a80047b59f0c72e6bfe2e7985200fda8844f9d7fa62c319767d75235fb24。
- DEPENDENCIES.md：Git blob04bd20defbaa994cce78cd0a61275050fa0f2c24；准确说明C048、C140、C139的前件与全原文路径。

实际接受位于d2f0f7250193daf5cd2cf505333c12b1b336ed20，同activation的publication/archives/final_001/files/math/：
- ACCEPTANCE.json：Git blob1cfdebeb728bf471ebfdef3db259a4539e97e624。
- review_001/ACTUAL_RESPONSE.json：Git blobf95715ed416462142ca44746d1c88a4a131a73c4。
实际状态correct且errors/gaps空；只覆盖长旋转参考的任意单入射，不含三轴/扁旋转新范围，不是Lean。

最终回执92baae644a7c72590ea19fb4c95fa12a9595a82b，其receipt_final_001/files/delivery/OBJECT_INDEX.md确定全部复用对象。不要从目录名称猜证明副本。

完整冻结正文：
https://github.com/ddd99-debug/single-far-field-root/blob/83e882173d92252065ae4c7838258b69c2acd679/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_141/activations/20261015T134639Z/publication/archives/candidate_001/files/math/PROOF.md

可复用：总次数泄漏、全实原壁入射系数、完整外域Green逆、曲线引理的准确条件、同线sharp及两族切片。不可直接复用：m守恒、既有标量径向方程、焦线去除连通性或长旋转全场已经是一般三轴全场。

## 旧前件

C140紧切口曲线Lemma5.1/5.2：c7189317c2cfe897a3077d80c41489dd2d02114f，
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md。
须按C141依赖交给验证者完整内容，保留非零切口端和floor envelope。

C048固定正问题基础及全角谱：6a5d2a2dc566e78aaf92dfedae0cbd329ba58848，
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md。
只在其准确固定光滑外域范围使用逆，不推断任意变域统一界。对固定新三轴E，可使用已证明一般固定光滑障碍的Appendix F，但需重建当前lift及全源估计。

C139球对任意CB与真实法向正规点/局部解析壁/材料闭合：同一6a5d2a2dc566e78aaf92dfedae0cbd329ba58848，
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/PROOF.md。

可选C136全共焦任意方向排除：57502bb80d840f137bd51ef540066b5e5cbd50a4，
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_136/activations/20261014T200122Z/publication/archives/candidate_001/files/math/。
STATEMENT_PACKET_001.md、PROOF_PACKET_001.md、DEPENDENCIES_PACKET_001.md；原生响应在548303f4b1615bdeb6a3f3c0b7d6b4e4f83727ec的同activation publication/archives/accepted_001/files/math/review_001/ACTUAL_RESPONSE.json。
C136(C)适用于s_-+a_i>0的两张完整共焦壁与任意d；不是任意竞争者唯一性。若用本轮谱能量直接证明终端，则该旧结果只作对照，不隐藏成额外依赖。

## 原始公开线索（不作为缺失证明的替代）

NIST DLMF https://dlmf.nist.gov/29.18 的§(ii)给Helmholtz在椭球坐标的分离；https://dlmf.nist.gov/29.11 给Lamé/ellipsoidal wave equation。已在线查阅，确认是波方程而不只是零频Lamé方程。这里没有导入其全阶估计或任意竞争者唯一性定理。

札记的双角算子与径向铅笔采用直接坐标/交换子推导，不能未经规范核对把DLMF的Jacobi参数k当成本题物理波数k。若后续使用文献的联合谱、径向解或积分公式，必须取得原始准确陈述、参数及证明；标准分离变量不自动提供本轮全模态继续与增长。

## 本次网页侧实际做了什么

已逐段阅读全文C141数学§§1–9，读取完整依赖、原生返回与接受绑定；读了C136完整陈述，公开核对DLMF29.11/29.18。没有复跑作者工作流、原生验证、Lean或所有历史计算，也没有声称本次完成全归档逐字节检查。

新增待核输入：三轴角算子A/B的显式式、交换子核验、真实Green表示在共同无穷邻域的径向控制方案、以无穷远可达壁和CB边界连通替代错误的去盘连通性。它们写在MATH_NOTE，是NEW_CANDIDATE_NOT_REVIEWED；不得直接升级为RETHLAS_VERIFIED。

本次发布仅新增任务到root/*独立分支。用户后续贴回成果时继续评估并准备下一轮，不等于授权本机无限续跑。没有全球新颖性声明。
