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

本 PR 继续 A 原作者分支至 C014。原始固定 k、d、系数一平面波、三维光滑声软完整类别保持；Goal ACTIVE／UNRESOLVED，无全类证明或精确物理反例。

C014 新的完整结果是：对半径 1/k 的球的远场，任意原始 admissible 竞争者都等于该球。完整 Hankel 无限尾先将所有可能边界限制在半径 2/k 内，再用正能量和粗糙差异区零延拓；竞争者没有预设尺寸、形状、嵌套或连通障碍限制。该结论只针对具体参考球数据，不能外推完整原题。

另构造严格位于 H 以下的 C∞ 紧支撑源，其单位平面波加出射场在 H 以上有精确非水平零球冠；随后用上述球刚性排除了这一源的下方物理实现和任意形状完整上方零域。一般源的 CLOSED 仍未解决。原生 Rethlas 实际完成辅助入射形变攻击、小球法向导数下界和浮点扫描；扫描无严密误差证书。每个非零分支必须有绕数的证明经完整比较确认重推早期 M8，不计新突破。

M84、M85、M86 三个完整 fresh native 输入实际 correct／0／0、进程均 exit 0，完整 root 阅读后有限范围接受。实际请求/响应、完整 prompt、全部科学审查和 helper finals 有精确绑定，包含 M86 helper 第二 turn。所有失败与 source-copy LF 差异保留。无新 Lean theorem build 或公理审计，现有 Horizon doctor 成功只属环境健康检查。可见 Astra／ultra，实际 backend UNVERIFIED；用户手动 reset，controller 兑换 0 次。B 暂停，未合并。

当前[完整研究报告](continuation_014/RESULT.md)、[验证索引](continuation_014/VERIFICATION_INDEX.md)和[RESUME](continuation_014/RESUME.md)。C013 及更早科学材料保留；上一完整滚动 PR 说明见[精确基线备份](continuation_014/baseline_controller/PR_BODY.md)。新 C014 以 74ac3fb 为物理基线，6716 个旧文件不可变，六个滚动入口有原字节备份。两级 checksum 和完整输入 registry 的工程检查不等于数学证明。

最终实际提交、原仓库 policy、同一 PR 的两项 CI 与 Issue 回读，以[既有 Issue 89 集中评论](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5585525216)为准；不会将未完成的命令写成通过。
