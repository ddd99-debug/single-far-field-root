# 本续轮完整限定提交

| 完整候选名 | 实际 native run id | 结果 |
|---|---|---|
| M4_trace_count_v1 | 20260908T131601Z_c0fd589f1c5b | correct / 0 / 0 |
| M5_screen_monodromy_v1 | 20260908T132621Z_40d561c64ead | correct / 0 / 0 |
| M6_optical_green_v1 | 20260908T132932Z_08e85b1c0834 | correct / 0 / 0 |
| M7_dirichlet_screen_sign_v1 | 20260908T133747Z_4565b5c95236 | correct / 0 / 0 |
| M7_green_realization_v1 | 20260908T133801Z_518aa30edffb | correct / 0 / 0 |
| M8_three_independence_v1 | 20260908T134321Z_d2d065b9904a | correct / 0 / 0 |
| M8_pair_circulation_v1 | 20260908T134633Z_94460227c53b | correct / 0 / 0 |

每个目录均含精确 statement.md、proof.md、request.json、NATIVE_PROMPT.md、原始 verification.json 和 NATIVE_RUN_BINDING.json。七份报告均只覆盖其完整提交范围。M7/M8 前缀由并行作者独立使用，以完整目录名和 run id 区分；本表无重跑或重复计数。

M4/M8_three 是条件计数/三项刚性；M8_pair 是非唯一对必须支持非零相位环流的必要条件。其余四份是明确辅助模型或具体源族实现排除。任何一份都未证明原始完整唯一性或构造原始物理反例。

SHARPENED_FINITE_COUNT、HOSTILE_TESTS、几何逃逸通道、暴露交角、曲率分析与所有浮点球扫描不自动继承这些裁决。严格 Arb 点证书另见 green_realization_attack/ 与 runtime/CURVATURE_INDEPENDENT_REPLAY.txt。

M6 HTTP 返回已与 native JSON 对象绑定一致；随后 GBK 打印报错的原收据及修复说明都保留，未再次提交。原生 fresh 核验是作者侧证据，未做跨设备最终非作者认证或 Lean 内核证明。
