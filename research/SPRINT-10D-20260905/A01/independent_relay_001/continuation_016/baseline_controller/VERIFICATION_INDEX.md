# A01 verification index — C015

原始数学目标 UNRESOLVED；最后实际 Goal UI 状态 paused，未改动。限定结论、native 终态、root 全文接受和工程完整性分别记录。

| 完整输入 | 数学范围 | 实际核验状态 |
|---|---|---|
| [M87](continuation_015/verification/M87_complete_killing_symmetry_and_finite_rigid_orbit_v1/statement.md) | Killing 对称、数据中心；仅 Rd=d 内的有限同数据刚体轨道 | exit0、correct/0/0；root 全文接受 |
| [M88](continuation_015/verification/M88_exact_frequency_boundary_defect_v1/statement.md) | 精确复频率球族、resolvent 界、一阶边界缺陷；辅助场非物理对 | exit0、correct/0/0；root 全文接受 |
| [M89](continuation_015/verification/M89_distributional_finiteness_and_physical_ball_column_cayley_v1/statement.md) | 物理分布有限维必要结构；真实球公共列的抽象 Cayley 模型 | exit0、correct/0/0；root 全文接受 |
| [M90](continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/statement.md) | 物理牵引、法向图局部唯一、全系数数据外包球、有限链及暴露片量词 | exit0、correct/0/0；root 全文 scoped 接受 |

M90 已实际结束：outer handle7471 的返回 60fe4b 为 exit0；run20260909T163953Z_1a83f32e0e8c。Transport 实际起止为 2026-09-09T16:39:52.967744+00:00 至 2026-09-09T16:55:13.066142+00:00。请求 SHA256 为 525cdc10b6b7151d3b143fae8a35e59411c7e8dde675f13f7c1d79ed1e5b2ef4，响应为 41952a72e6b436db7b9469465a820ec19c382ef6fb5e1d7354d9a99a0bba29ed。[实际请求](continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/request.json) · [响应](continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/response.raw.json) · [transport](continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/TRANSPORT.json)。root 已另行完成全部证据阅读：43 checks、11 references、6 memory（43 records 精确比对）、两位 helper 的 5 次完整 final 和 lead final。

完整 scoped 接受记录：[M87](continuation_015/runtime/M87_COMPLETE_READ_ACCEPTANCE.md)、[M88](continuation_015/runtime/M88_COMPLETE_READ_ACCEPTANCE.md)、[M89](continuation_015/runtime/M89_COMPLETE_READ_ACCEPTANCE.md)、[M90](continuation_015/runtime/M90_COMPLETE_READ_ACCEPTANCE.md)。实际公开导出、全部 checks/helper finals 与源字节绑定由接受记录及实际回执承载；精确发布 HEAD、未改动的原 policy 检查、CI 与远端回读由实际发布回执和同一 Issue 的集中评论承载，本冻结正文不预写未来结果。作者及机械导出者不额外算独立验证票。

严格范围与完整运行证据见 [C015 验证索引](continuation_015/VERIFICATION_INDEX.md)。没有全纤维有限性、全类唯一性或精确物理反例结论；无新 Lean theorem build。来源版本缺口、失败清单及三条 M89 hook 错误保留，不能用工程 PASS 替代数学判断。

[C014 冻结验证索引](continuation_014/VERIFICATION_INDEX.md)和[研究结果](continuation_014/RESULT.md)保持原样：M84 源零球冠、M85 限定机制测试、M86 具体球对任意原始竞争者刚性；一般 CLOSED 仍开，具体球结论不解决全类。上一根索引原字节见[基线备份](continuation_015/baseline_controller/VERIFICATION_INDEX.md)。
