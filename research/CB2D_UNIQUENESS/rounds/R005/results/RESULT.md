# CB2D-R005 结果

终端裁定：**CHECKPOINT**。

本轮完成 **C：原严格嵌套假设下，corner-only 与完整实际源不相容**，即同一实际 S 的原角向概率满足 mu(Mixed)>0。完整非形式化证明及两名新非作者各自的全链重建已冻结；证据等级为 **AUDIT_FINDING_ONLY**，不是整题 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。

| 独立义务 | 最终状态 |
|---|---|
| M：mu(Mixed)=0 | UNPROVED |
| C：corner-only 排除 | PROVED（准确范围）；AUDIT_FINDING_ONLY |
| 一般严格嵌套 N2 | UNPROVED |
| 一般非嵌套 X2 | UNPROVED / NOT_COVERED |
| 原 CB2D | UNPROVED；整题服务 NOT_COVERED |

最强新增关系是同一角点到达上的 ∫f_t xi^m→0（m>=1），与原 ∫f_t→2g(z0)>0 以及新证明的有限高层临界聚点集合相矛盾。完整证明在 [PROOF.md](PROOF.md)，它与审查冻结 v2 逐字节相同。原题全文未改，另存 [ORIGINAL_PROBLEM.md](ORIGINAL_PROBLEM.md)。精确依赖、版本和审查范围在 [DEPENDENCIES.md](DEPENDENCIES.md) 与 [ROOT_ADJUDICATION.md](reviews/corner_scope/ROOT_ADJUDICATION.md)。

M 已进行了完整边界系统/全源跳跃攻击，以及不同的双壁物理范围、原入射消去、完整曲壁反射和实际测度 Hardy 合成。主控亲自推导并保留新公式；第二轮最后的非主导挑战还执行了截断优化和基点迁移，均未消去准确残留项。具体推导和失败位置见 [SYNTHESIS_002.md](SYNTHESIS_002.md)，各完整失败稿仍在 math/ 和 lanes/，没有以条件性接口冒充实际源估计。

唯一第一开放箭头：**完整原固定源 ⇒ 同一实际原角向 mu(Mixed)=0**。C 的完成不自动支付此箭头；局部 H2、不定能量、有限维数和有符号反射配对也没有支付它。不存在已完成的全原题 blueprint，所以未调用整题 verifier；Horizon 未启动。

同一 RUN_ID/problem/activation 延续，memory_init 实际成功且旧通道保留。模型接口请求 gpt-6-astra/ultra，后端权重认证 UNKNOWN。输入/时钟绑定、预存派发、实际返回、读取范围、完整 native memory 和冻结 hash 均保留。角色停止以 runtime/FINAL_ROLE_OBSERVATION.json 及 STOP_EVIDENCE.md 为准；provider 取消证据未暴露则 UNKNOWN。

本轮按实际方法阻断与独立挑战提前冻结，未等待用满六小时。supervisor 负责同一 Goal 的真实暂停、R005 独立分支发布及固定提交远端回读；本 main 未执行或声称这些动作。无自动 R006。
