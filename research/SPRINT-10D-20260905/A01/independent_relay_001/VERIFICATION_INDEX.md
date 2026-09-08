# 当前独立接力入口：continuation_002

本续轮新增七份完整限定 fresh 检查，均 correct / 0 critical errors / 0 gaps；原始完整目标仍 UNRESOLVED。当前结果、继续状态与运行总账见 [continuation_002/RESULT.md](continuation_002/RESULT.md)、[RESUME.md](continuation_002/RESUME.md)、[验证索引](continuation_002/VERIFICATION_INDEX.md)、[RUN_MANIFEST.json](continuation_002/RUN_MANIFEST.json)。

以下是提交 fc83f5ba0c3761456ffbdbb879a0d53011a98fe0 的历史正文，保留其当时范围；父级旧 RUN_MANIFEST、STATE_DELTA 与图表同属该历史快照，不覆盖本续轮的新状态。冻结证明和输入不变。

---

# Native verification coverage

All four are complete scoped statement/proof submissions to the existing native
Rethlas verifier, each in a separate fresh session. Every report returned
correct, with zero critical errors and zero gaps. These are author-side
RETHLAS_VERIFIED records, not full-conjecture verification or final
cross-device nonauthor/expert certification.

| Candidate | Actual native run | Covered scope |
|---|---|---|
| [directional_decay_v1](verification/directional_decay_v1/statement.md) | 20260908T121241Z_5acbae0bbd07 | Auxiliary outgoing dipole; no obstacle counterexample |
| [M1_finite_multipole_v1](verification/M1_finite_multipole_v1/statement.md) | 20260908T122403Z_6d03c99503ba | Finite single-real-center multipoles, translated far fields and exact sphere limit |
| [M2_finite_fiber_v2](verification/M2_finite_fiber_v2/statement.md) | 20260908T122809Z_49e6a399d660 | Unconditional localization; explicitly conditional finite ambiguity and collar bound |
| [M3_hidden_interface_v1](verification/M3_hidden_interface_v1/statement.md) | 20260908T123424Z_c833285bfdff | Unrestricted interface identities; auxiliary tests; conditional finite-span boundary inclusion |

Each directory preserves request.json, proof.md, NATIVE_PROMPT.md,
verification.json and NATIVE_RUN_BINDING.json. M1/M2 also retain actual MCP
envelopes and worker execution provenance. The API did not expose native
run IDs to those workers; filesystem prompts and CLI banners supply the
separate controller binding. Native private logs are hashed, not published.

runtime/CANDIDATE_INPUT_BINDING_CHECK.json checks the complete mathematical
inputs using only EOL/outer-whitespace normalization and the native template's
statement-separator period; original raw bytes remain preserved. M2 v1 is
an unsubmitted draft revised before v2, with no invented native rejection.
No verifier run in this relay returned wrong.

M3 treats extensions as H¹_loc globally and H¹ on bounded domains, and counts
Dirichlet eigenvalues including equality at k². Its historical-comparison
paragraph was omitted as a non-premise; the complete original derivation is
also retained.

NOT_COVERED: global uniqueness; exact distinct physical pair; unconditional
finite span/counting; extra finite-cell and disjoint-patch counts; standalone
sphere small-radius derivative theorem; full-domain numerical exclusion;
final expert certification; Horizon/Lean kernel proof. The same-binary-point
Arb enclosure was independently replayed, excluding only that point.
Native research snapshots retain historical status; this integrated index
governs current coverage.
