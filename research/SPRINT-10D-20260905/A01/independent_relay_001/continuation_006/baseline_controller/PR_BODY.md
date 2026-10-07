TASK_ID = SPRINT-10D-A01
DEVICE = A
ACCOUNT = ddd99-debug
MODEL = GPT-6 Astra
REASONING_LEVEL = ultra
ROLE = independent author
BASE_COMMIT = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
BRANCH_CLASS = author
RETHLAS_REQUIRED = TRUE
CANONICAL_CONTROL_WRITE = FORBIDDEN
NEW_MATHEMATICS = TRUE

CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
RH_MODE = RETHLAS_ONLY
TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_GOAL = UNRESOLVED
MERGED = FALSE

本 PR 在原始三维单平面声软唯一性目标不变的前提下，保存 A 独立接力 continuation005 的新完整论证与实际失败修复。

本轮证明同数据族对每个参考障碍仅有有限多个共同无界外域，包含链有限，且每个固定边界分量数的子族有限；外包络未证明光滑，子族未证明单元素。有限源方向进一步排除了任意有限个不同实或复中心、每中心任意有限阶出射点多极源叠加同一系数一平面波后在指定的连通出射分支域内形成二维零曲面，并明确没有将这一结论推广到无限散射展开。复距离使用双线性平方距离；Ω⊂R³须为包含某个球外的连通开集，所有平方根在其中单值、非零、实解析，并满足统一出射渐近 r_j(Rθ)=R−θ·a_j+O(R⁻¹)。Ω不要求半代数。若切口和分支零点藏在障碍内部，且整个边界和外域包含在此域中，定理即排除该精确有限表示。壳层像空间、口袋和球面计算均保留精确物理条件及失败边界。

验证：12 份完整 fresh native 请求，10 份 correct/0/0；2 份实际 wrong 及后续完整修复重验保留。每份有精确输入、证明、原生响应及 session/hash 绑定。原始 Goal 仍 UNRESOLVED；没有原始物理反例、最终非作者完成认证或 Lean 定理编译。

保存：931 个此前文件校验不变或六个滚动入口原样备份；所有新路径位于授权 relay。只更新同一 A 作者分支，不改 B，不合并。完整说明与复现入口位于 research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/RESULT.md。
