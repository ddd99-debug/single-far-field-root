# R011 证明和审查清单

七份作者证明均为实际完成并冻结的版本。旧阶段原件保留；后续复制的同名旧稿字节不变，不算新增证明。源与派发索引各自独立。

| 阶段/正文 | 字节 | SHA256 | 准确范围 |
|---|---:|---|---|
| [A_001](results/frozen/A_001/PERSONAL_DERIVATION_001.md) | 32152 | `f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131` | 完整零图/相位与计数、谱、面积；仅原 §§5–7 经新 R1 限定重建后接纳；其余作者级 |
| [B_001](results/frozen/B_001/PERSONAL_DERIVATION_001.md) | 40511 | `47958dc5b428fa3336436183815da7a41e64720e02039b119a39a8fc143d7bfc` | 单实相非延拓诊断、实际两相商及相位平均；AUTHOR_RESEARCH / D；非物理反例 |
| [C_001](results/frozen/C_001/PERSONAL_DERIVATION_001.md) | 26876 | `33a57356002a6ed6b358f2c2a1f25766bb21aaca791eda8a46ef50c66f06f794` | 实际 N2 容量、相对相位、旋度和完整出射约束；AUTHOR_RESEARCH / D |
| [MAIN_001](results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md) | 20531 | `0f8e0a60014d3b8a459b1303cd8139900ef9a4fbdfabadecb10f6f46088a7cd0` | 亲算完整相位 cut action、非全纯 Hopf 图；AUTHOR_RESEARCH / D |
| [MAIN_002](results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md) | 20617 | `ca8e5ba990d4a188f197c32292f84fdfa2a1353c3f1fb4bdbc025dbbc6d3da7c` | 实际互补壁流和负交叉项、全部外圆 Cauchy 零响应、全弧匹配缺口；AUTHOR_RESEARCH / D |
| [C_002](results/frozen/C_002/PERSONAL_DERIVATION_002.md) | 26201 | `0baa80d1839a0dbf87c9ef6e189996172b050474c6dfe373fb002cf61e1c447a` | 独立作者反攻击、商极点、联合分母曲率、具体夹持体源；AUTHOR_RESEARCH / D，不是新非作者审查 |
| [MAIN_003](results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md) | 19805 | `5ed259fbdab286e8696d1f31d80f65e4ae59207c24073d68b2a029e90097dff5` | 主控全文合流与亲算交叉源配对/全核正交；新计算作者级，限定 S 的裁决另列 |

## 唯一新非作者限定检查

- [FIRST_REPORT_002.md](results/frozen/R1_002/FIRST_REPORT_002.md)：14919 字节；SHA256 `de51cf82a7b7b3e317ebd51a2bd4f85a6b4c54b6cf390ac70b9159285f60191d`。
- [RECONSTRUCTION_002.md](results/frozen/R1_002/RECONSTRUCTION_002.md)：39807 字节；SHA256 `68640f1e34749bf950a521ff0fb2fc1969db32e811a00cfe55df0e1508408810`。
- [REVIEW_SCOPE_002.json](results/frozen/R1_002/REVIEW_SCOPE_002.json)：6068 字节；SHA256 `3f9c1b1f0e57529fff85d0e87e6b278480e820e03482a7626af92d8e901b3538`。

被审对象是 A001 原 §§5–7 的完整限定链及实际前件。主控裁决见 [ROOT_ADJUDICATION_003](results/frozen/MAIN_003/ROOT_ADJUDICATION_003.md)，接受等级 AUDIT_FINDING_ONLY，不是完整 X0 或原题验收。其他作者稿、C 的挑战、审查者新增展开不继承接纳。

## 失败、修正与复现证据

- MAIN001/002/003 和 C002 保留失败的完整公式；不以文档数量表示进展。
- `results/COORDINATOR_COMPLEMENTARY_BALANCE_002.md` 原错误行保留；`results/COORDINATOR_COMPLEMENTARY_BALANCE_002_ERRATUM_001.md` 单列修正平面法向项符号。最终采用 js·n=-∂nb+k d·n。该修正不是独立验收。
- B 的七项 BigInt 多项式恒等检查有真实公开工具输出，见 `runtime/dispatches/B_001/PUBLIC_TOOL_CALLS_AUDIT.json`；此前 Python 9009 失败仍在。代数检查不等于 PDE 或完整分支验证。
- 八次派发的准确原文、实际可见传输、请求模型及真实 turn context 见 `DISPATCH_LEDGER.json`；原 main 身份未替换。
- `delivery/MATH_FINAL_004_FROZEN_AND_PROMPT_AUDIT.json` 检查 8 个冻结阶段和 8 条提示；`MATH_FINAL_004_EARLIER_STAGE_PRESERVATION.json` 检查 MAIN001→002→003、C001→002 的原件保存。
- 读取范围见协调者 002/003/004 账本和每位角色自己的 READ_LEDGER。读取、hash 和模型一致都不等于独立数学接受。

完整 X0/X2/N2/M/原题均 UNPROVED。无完整候选，未触发两份新非作者全分支重建；无完整原题 blueprint，未调用整题验证。
