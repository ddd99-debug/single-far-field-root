# Operational Goal replacement incident and correction
Recorded 2026-10-13T04:22:23.591688+00:00.

While delivering concurrency steering, root misused the terminal slash command. The literal /goal resume was combined with a subsequent steering message and the native UI replacement confirmation executed. This was an operator error, not a user-authorized new stage.

Confirmed original objective:
在 Pharos 项目 cb-uniqueness-20261010t153933z 内持续研究 PROBLEM.md 固定的一般 CB 单位平面波唯一性目标，协调文献、探索助手与验证工人，直至目标获验证、操作者明确暂停或本轮明确期限到达；遵守 UNIQUENESS_ONLY 和任务包边界，不自动开启下一阶段。

Before: threadId=01a1267c-131b-7d33-9e53-147512812cca, createdAt=1791647053, tokensUsed=11455657, timeUsedSeconds=81065, tokenBudget=None.

Native thread/goal/set restored the exact original objective and active status; thread/goal/get verified it. No database was edited. The actual project main process and thread were never replaced or restarted. The original Stage08 T0=2026-10-13T03:03:50.871359Z and quota-based stop are unchanged; no stage budget reset is authorized by this incident.

LIMITATION: native Goal cumulative usage/createdAt had reset during replacement. The exposed native setter cannot restore those fields. After restoration: createdAt=1791865207, tokensUsed=5116, timeUsedSeconds=22. Therefore do not claim continuous native Goal accounting or report the reset counters as whole-stage usage. Original Goal UUID is not exposed by thread/goal/get; identity continuity beyond original thread is UNKNOWN pending an exact native observation. Preserve pre-error receipts and separate account-level quota evidence.

Receipts: REBALANCE_GOAL_RECHECK.json, REBALANCE_GOAL_UI_ERROR_CHECK.json, REBALANCE_GOAL_OBJECTIVE_REPAIR.json. This record is operational only and creates no mathematical fact.

Exact identity follow-up at 2026-10-13T04:22:49.023901+00:00: read-only native goal-store lookup for the original thread confirms goal UUID is now ddcd5d7a-b27f-4124-8db4-a3fe1c405f47, not original 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. Native goal/set schema has no UUID/usage restoration fields. UUID and historical native counters are NOT restored; database mutation is forbidden and was not used. Original thread, process, mathematical activation and quota stop remain continuous. Shutdown continues to address the original thread via native goal API and must verify the actual current Goal.
