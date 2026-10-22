# C015 完整核验索引

原始数学目标 UNRESOLVED。本索引区分限定数学结论、运行终态、实际输入绑定与仓库完整性检查。最后 Goal UI 工具读数为 paused；没有调用控制工具更改该状态。

| 输入 | 限定结论 | 实际状态 |
|---|---|---|
| [M87 完整 statement](verification/M87_complete_killing_symmetry_and_finite_rigid_orbit_v1/statement.md) | Killing 对称、数据中心、Rd=d 内有限刚体轨道歧义 | fresh correct/0/0，root 全文接受 |
| [M88 完整 statement](verification/M88_exact_frequency_boundary_defect_v1/statement.md) | 精确复频率边界缺陷、resolvent 界及继续条件 | fresh correct/0/0，root 全文接受 |
| [M89 完整 statement](verification/M89_distributional_finiteness_and_physical_ball_column_cayley_v1/statement.md) | 完整分布有限维必要条件及真实球列 Cayley 抽象反测试 | fresh correct/0/0，root 全文接受 |
| [M90 完整 statement](verification/M90_complete_physical_geometry_and_traction_v1/statement.md) | 完整物理几何、牵引、局部唯一、数据外包球和暴露片量词 | fresh correct/0/0，root 全文接受 |

M87 请求 SHA bb19e3719805e3a8716b0ab063651b22065268aed44ec050bb995097b01ec347，实际 15:30:04.698872 至 15:46:01.016315 UTC；M88 请求 SHA 1192f9b76f6649b148bb7c88191fc84b336cd66efa164bc092ad79c18ac74f25，实际 15:49:50.081875 至 16:01:36.288001 UTC；M89 请求 SHA 4968dff8b046fec385bb869ee3456c57bef47c0964cb0c7bd564112a1783398b，实际 16:16:10.031046 至 16:28:16.597202 UTC。日期均为 2026-09-09 UTC。三者 outer exit0，实际终态已读取；每包都保存完整请求、提交 proof、响应、transport 和 native 导出。

M90 实际在 2026-09-09T16:39:52.967744+00:00 提交一次，2026-09-09T16:55:13.066142+00:00 结束，outer handle7471 在60fe4b读取 exit0，run20260909T163953Z_1a83f32e0e8c。请求 SHA 525cdc10b6b7151d3b143fae8a35e59411c7e8dde675f13f7c1d79ed1e5b2ef4；响应 SHA 41952a72e6b436db7b9469465a820ec19c382ef6fb5e1d7354d9a99a0bba29ed。它自己的完整核验与 root 证明审读构成接受依据。

完整 root 接受记录：[M87](runtime/M87_COMPLETE_READ_ACCEPTANCE.md)、[M88](runtime/M88_COMPLETE_READ_ACCEPTANCE.md)、[M89](runtime/M89_COMPLETE_READ_ACCEPTANCE.md)、[M90](runtime/M90_COMPLETE_READ_ACCEPTANCE.md)。它们记录逐项 proof、全部 scientific checks 和所有 helper final 的实际全文读取，截断读取的补读，以及原始 source/native/prompt 字节关系。机械导出者与数学作者的角色明确区分；相同作者不额外计算独立票。

M87 保存 25 个 statement checks、7 个 references 和 3 个完整 helper finals；M88 为 23、4 和 3；M89 为 18、10 和 2；M90 为 43、11 和 5，其中 5 个 finals 来自两位 helper 的全部后续 turns。各自全部原始顺序记录保留，不仅保留最终摘要。M88 原错误清单命令及其实际修复均保留；M89 的三条及 M90 的六条 legacy_notify os206 hook 错误与真实终态分别记录，不把 hook 错误隐藏或当作数学反例。

两条实际 Rethlas 作者路线的候选、初判、完整比较、失败路径、计算与源码记录和 native verifier 的检查记录分开保存。第一条 [author evidence](native_research/p/run.json) 是作者证据，不是独立判词。第二条完整科学稿在 [spatial_boundary](spatial_boundary/PROOF.md)，其 [作者证据](boundary_research/EXPORT_BINDING.json) 已在6b216f一次导出。原历史 manifest 的科学文件全匹配，增长日志的原前缀及按原 launcher 字段重建的旧状态明确区分；重建状态不称作独立历史快照。

本轮没有数学数值证书或新 Lean theorem build。第一条 native 重现的 M75 JSON 数学输出是解析对象相同，非原文件字节相同；第二条的精确有理多项式检查与非区间 Decimal 诊断分开。Horizon 的实际 doctor、Lean/mathlib 版本与未执行范围见 [健康回执](runtime/HEALTH_RESULT.md)。配置/可见角色为 Astra/ultra，effective backend UNVERIFIED。

四包实际 spec/request/九角色绑定、两级清单、6983 个不可变基线核对、实际 index/HEAD 检查及未改动原仓库 policy 属于独立发布检查。精确提交的运行回执及 GitHub CI 状态在同一 PR/Issue 的实际发布后核验；本冻结文本不预写未来 HEAD 或 CI。工程检查不裁决数学原目标。
