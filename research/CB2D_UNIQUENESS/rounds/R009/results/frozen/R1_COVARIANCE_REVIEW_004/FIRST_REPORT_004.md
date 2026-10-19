# R009 R1 — FIRST_REPORT_004

- report_kind: AUDIT_FINDING_ONLY
- terminal_verdict: CHECKPOINT
- role: 全新非作者、针对性独立重建；不是 main/problem/Goal 的替代。
- RH_MODE: AUDIT_RH（本角色内独立审查；不表示已运行 Rethlas、Archon 或整题验证器）。
- requested_model / effort: gpt-6-astra / ultra；backend_weights: UNKNOWN。
- activation: CB2D-R009-20261019T044601Z-54288054
- 唯一 T0: 2026-10-19T04:46:01.745453+00:00
- hard_end: 2026-10-19T10:46:01.745453+00:00
- 原 main UUID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf
- 原 Goal: 01a142a2-c65a-7932-8fcb-cc05c5f7674b
- 首报形成时间: 2026-10-19T06:02:38Z 之后；精确落盘/冻结时间见 FIRST_REPORT_FREEZE_004.json。
- history_visibility: 原问题、指定两份冻结稿全文、绑定、当前工作区 AGENTS 和本地 immediate-conclusions 技能。未读其他作者/检查者结论；未读 RESULT_002。

## 绑定与阅读

已全文读取原问题 data/cb2d/CB2D-R001-20261016.md，SHA256
6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876。

准确对象 ACTUAL_OVAL_COVARIANCE_002.md：
73ef64814e30d31e43618bdf614f9533acff63ee6ae8e40a88335428f5a64827。

承重来源 PERSONAL_DERIVATION_002.md：
7b5a15e13f2ebdb42d4c1f02e25ed624f6482af15d6d8638f5c7e7593b266e6e。

实际绑定位于 input/FROZEN_REVIEW_BINDING.json，而非稿件同目录；初次错误路径读取失败已发生，随后只在 cwd 内定位并核对成功。绑定内的外部 source 路径只是元数据，没有访问。两份稿件实际 SHA256 均与绑定一致。

## 首个不成立或未证行

在本次准确有限分析链 C.1–C.11 中，初步独立计算**未发现不成立的数学行**。没有将作者 RESULT 或叙述视为证明。

最先需要展开而不能仅凭原稿短句接受的是 C.1 后的核连续性，以及 C.6 后的参数一致二阶弱导数界；本次将分别给出 L² 平移证明和
R(s,t)=B(s,t)+(s-t)² C(s,t)log|s-t|
的显式证明。这里记录的是需要在重建文稿中支付的细节，不判定这些断言为假。

指定重点 C.7 的任意固定阶误差措辞，在 eta 为 C_c^infinity 且零附近恒一的通常 cutoff 意义下成立。关键区别：

1. 对 K0=-eta log|u|/(2pi)，K0'=-pv(1/u)/(2pi)+D。
2. D 光滑，D(u)=O(1/u)，未必属于 L¹；但 D^(j) 属于 L¹，所有 j>=1 均成立。
3. 在 xi 非零处，反复分部积分给 D 的 Fourier 变换任意阶衰减，继而得到 C.7。
4. 此任意阶结论仅针对截断纯对数核，不能把完整 Hankel 的 r²log r 余项称为快速衰减。C.9 只需 O(N^-2)，可独立支付。

若将“cutoff”理解为仅光滑而无支撑/衰减条件，C.7 的叙述不充分；本次重建明确选取紧支撑 cutoff。这是辅助函数的明确选择，不是给物理壁增加假设。无需非零曲率、凸性或实解析边界。

## 本次将支付的有限结论

保持 k,d、单位 p、原两壁和原 q 不动，对原外壁上的数学检验 g_N=chi exp(iNs)，重建
N² B_(epsilon,N) -> -(1/4) integral_(Gamma+) f_(epsilon,+)|chi|²，
并证明可选同一实 chi 使两相极限均非零。全壁误差、图外估计、内壁任意阶衰减、Fubini 和物理同点 log² 可积均须在后续本人的证明中明确给出。

两相二次测试值互为共轭；不把 K_2(x,y) 错称为 K_1(x,y) 的逐点共轭。正确核关系包含 x,y 交换。

## 作用域及唯一第一开放箭头

作者拟议的失败操作仍是：
两独立源变量的线性矩 tensor 差为零
⇒ 单源矩 K_epsilon 为零。

后件没有被原线性矩身份支付。若同数据严格嵌套对存在，本次估计给其单源矩非零；这不是构造出一个这样的物理对，也不是在可能为空的物理条件类上声称已构造形式逻辑反模型。

唯一第一开放箭头：从原实际完整数据及合法的额外源关联推出 K_epsilon=0（当前 tensor 身份不提供它）。

即使本次所有局部分析完成，也仅维持 D；不升级 I/S/T。不排除 M/N2，不覆盖 X2，不闭合原 CB2D。未重审 R005 C/R008 全链。返回不结束 R009。

## 执行记录

新 review 的 native memory_init 已调用一次并成功，真实请求/返回分别保存在 MEMORY_INIT_REQUEST_004.json / MEMORY_INIT_RESPONSE_004.json。没有重试旧 R008 失败追加，没有直接写 memory 库。尚未调用模型、子 agent、Goal、Git、整题验证器或共享研究服务。

本首报先于 PERSONAL_RECONSTRUCTION_004.md 和 RESULT_004.md 落盘并立即冻结 SHA256；后续若有纠正只另写 scope note，不覆盖本文件。

