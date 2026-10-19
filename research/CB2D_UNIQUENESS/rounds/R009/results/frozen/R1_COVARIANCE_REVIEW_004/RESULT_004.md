# R009 R1 — RESULT_004

- terminal_verdict: CHECKPOINT
- report_kind: AUDIT_FINDING_ONLY
- targeted_audit_complete: true
- claim_grade: D（维持；不升级 I/S/T）
- RH_MODE: AUDIT_RH；全新非作者本人重建，未调用模型、子 agent、整题验证器或形式验证。
- requested: gpt-6-astra / ultra；backend_weights: UNKNOWN。
- activation: CB2D-R009-20261019T044601Z-54288054
- 原 main UUID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf
- 原 Goal: 01a142a2-c65a-7932-8fcb-cc05c5f7674b
- 唯一 T0: 2026-10-19T04:46:01.745453+00:00
- hard_end: 2026-10-19T10:46:01.745453+00:00
- 返回不结束 R009；无 Goal/Git/control/旧轮变更。

## 结论及准确证据

独立重建支持冻结 ACTUAL_OVAL_COVARIANCE_002.md 的 C.3，在其明确的条件性 D 级范围内成立：
\[
N^2 B_{\epsilon,N}\longrightarrow
-\frac14\int_{\Gamma_+}f_{\epsilon,+}|\chi|^2\,ds,\qquad \epsilon=1,2.
\]
可选同一实 χ 使两相极限均非零；对应原线性源矩的两独立源变量 tensor 差仍为零。实际 q、原 k,d、单位 p 和两真实壁均未改变；g_N 仅是已定义核的数学测试。

本人证明在 [PERSONAL_RECONSTRUCTION_004.md](PERSONAL_RECONSTRUCTION_004.md)，七个引理先于最后的有限范围定理。依赖图在 [DEPENDENCY_GRAPH_004.mmd](DEPENDENCY_GRAPH_004.mmd)。

| 待核项目 | 本次重建结果 |
|---|---|
| 完整固定 k Hankel 核 | 从整数阶定义重算 J/E 级数与 -log r/(2π)，保留全部余项 |
| 任意光滑弧长的余项 | 精确写成 B+(s-t)²C log|s-t|，给二阶弱导数参数一致 L¹ 界，无 δ 项 |
| C.7 任意阶误差 | 对明确选取的 C_c∞ 纯对数 cutoff 成立；差项自身非 L¹，但所有正阶导数属于 L¹ |
| 图外及全壁 | 带缓冲局部图与正距离补集，得全外壁 L² 误差 O(N^-2) |
| 内壁 | 固定两壁严格分离，得每个固定阶 O_m(N^-m)，不声称几何统一常数 |
| 同点与换序 | log² 可积，核在物理壁乘积上连续，三变量绝对可积后再 Fubini |
| 两相与 q 非零弧 | 保留真实 companion；B_2=bar(B_1)，核的共轭须交换 x,y；原单位 p 保证 q_+ 不恒零 |

不需要非零曲率、凸性或实解析壁。C.7 的任意阶结论不能扩张成完整 Hankel 余项或 C.9 首项误差的任意阶衰减；原结论只需 O(N^-2)，已经独立支付。

本人的补充证明不能倒记为作者原文已逐行支付：包括显式余项、弱导数界、非 L¹ 尾项的 Fourier 处理、零频率补集、全壁拼合、绝对换序、物理源符号和相位核关系。未发现准确范围内需要改动 C.3 的数学错误。

## 首报及失败记录

[FIRST_REPORT_004.md](FIRST_REPORT_004.md) 在重建稿与本结果之前冻结，SHA256：
86d9c7e6c47edc3aec2d17a895661de533f9332c3f96c3012d3df7dbeddbc90f。
首报原件未改。没有发现需要纠正首报的结论；后续完整支付的是其中列出的细节。

两份输入与 FROZEN_REVIEW_BINDING.json 的 hash 匹配。实际绑定路径是 input/FROZEN_REVIEW_BINDING.json；未访问其外部 source 路径。RESULT_002 未读，其他作者/检查者结论未用作证据。阅读记录在 [READ_LEDGER_004.json](READ_LEDGER_004.json)。

17 个归一化级数系数已用 BigInt 有理数精确抽查，符号和 -1/4 系数一致；源代码与真实输出为 EXACT_COEFFICIENT_CHECK_004.js / EXACT_COEFFICIENT_LOG_004.json。该有限检查不是数值证书，也不代替任意阶证明。初始错误绑定路径、一次 PowerShell 语法失败及无诊断的 Python 退出码 1 均已保存；没有把失败记成成功。

新 review 的 memory_init 一次成功，真实请求/返回及本次 append/branch_update 均保留。没有重试旧 R008 失败，没有绕过接口直接写库。没有整题 blueprint，因此没有调用整题验证器。

## 有限范围、第一开放箭头

这不是构造严格嵌套同数据物理对，也不是原 N2 物理反例；不能将一个条件性诊断称为对可能为空条件类的逻辑反模型。这里排查的是把两个源变量强行合并、同时改变源权和积分维数的无效操作。

唯一第一开放箭头：
**原实际完整数据及合法的额外源关联 ⇒ K_ε=0。**
现有线性矩 tensor 身份没有支付它。

本审查只维持 D。M/N2 不获排除，X2 不在覆盖内，原 CB2D 不闭合；R005 C/R008 全链没有重审。状态差分只是本地报告，不改 canonical control。输出文件的最终 SHA256 清单见 [CHECKSUMS_004.sha256](CHECKSUMS_004.sha256)。

