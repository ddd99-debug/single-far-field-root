# Continuation 008: exact fresh-verification coverage

Observed 2026-09-08T23:17:58.379951+00:00. Original Goal **UNRESOLVED / ACTIVE**. There are 10 completed full native requests in this continuation. Each has correct / 0 critical errors / 0 gaps for its exact scoped statement. **RETHLAS_VERIFIED** refers only to those statements; **HORIZON_LEAN_VERIFIED** is not claimed.

| Request | Native run | Complete scope |
| --- | --- | --- |
| [M42_infinite_negative_phase_isolated_column](verification/M42_infinite_negative_phase_isolated_column/statement.md) | 20260908T215107Z_1fa7b0dd084e | 完整无限秩、各自无核、负相位抽象散射算子与孤立匹配平面列；没有障碍物实现。 |
| [M43_localized_actual_output_representation](verification/M43_localized_actual_output_representation/statement.md) | 20260908T214907Z_910f372823f4 | 实际局部 Mellin/Volterra 与完整输出恒等式，以及严格整振幅类不封闭；尚不主张实际 N 的结论。 |
| [M44_actual_first_radiation_and_reflected_countertest](verification/M44_actual_first_radiation_and_reflected_countertest/statement.md) | 20260908T215411Z_b7a0a807a060 | 实际 A5/A7 分离、完整首个辐射负载、正向增长及反射反检验；没有略掉 standing × E7 项。 |
| [M45_actual_Bessel_symbols_and_reflected_bound](verification/M45_actual_Bessel_symbols_and_reflected_bound/statement.md) | 20260908T220432Z_588a8c1209c3 | 实际 Bessel 符号、端点密度和反射上界；该次请求的 Watson 推论仍带精确条件，随后由 M46 完整补齐。 |
| [M46_actual_contrast_and_all_first_velocities](verification/M46_actual_contrast_and_all_first_velocities/statement.md) | 20260908T222800Z_441b30089a4a | 实际完成对比 N 不属于 E2；指定线性入射路径上，对任意光滑实一阶速度均不存在二阶全远场匹配。 |
| [M47_entire_curved_incident_actual_agreement](verification/M47_entire_curved_incident_actual_agreement/statement.md) | 20260908T223900Z_982211459ab4 | 加入明确二阶整入射修正后，实际两条二次图面全远场差 O(epsilon^3)；不主张 epsilon=1 图面存在。 |
| [M48_finite_order_realization_and_entire_space_countertests](verification/M48_finite_order_realization_and_entire_space_countertests/statement.md) | 20260908T225959Z_73c5a4228ddb | 固定低阶种子、每个固定有限 N 的真实 O(epsilon^(N+1)) 构造；复极点/增长/零 Taylor 半径反检验；四尺度线性插值及 supergeometric 整延拓。 |
| [M49_log_radius_inverse_and_scope](verification/M49_log_radius_inverse_and_scope/statement.md) | 20260908T230959Z_323abe22305b | 实际 log-radius 全增长边界映射及线性右逆、真实通量精确消去一维实余核、指定 tame 估计失败、独立 Lambert 方法反模型，以及出射试探空间真子类检验；没有精确解族结论。 |
| [N_amplitude_complete_v2](verification/N_amplitude_complete_v2/statement.md) | 20260908T214929Z_2e82e11926ed | 原始单平面在球 R=3/k 的前向点 x=(3/k)d 处，散射强度外法向导数 >k/3 的全模证书；不是额外零边界。 |
| [N_kernel_complete_v1](verification/N_kernel_complete_v1/statement.md) | 20260908T215809Z_7b06b681cccf | 辅助整入射下的精确物理对及其全部整入射/有限测度相等核；所有单平面都区分这些对。 |

Every verification directory preserves the complete statement, complete proof packet, exact request, native prompt, raw HTTP response or explicitly identified raw MCP output, native RESULT, and NATIVE_RUN_BINDING.json. The binding checks the entire statement and proof against the actual isolated prompt and checks the saved response against native verification.json. Normalization is limited to CRLF/CR, outer whitespace and the native Statement protocol period. All actual banners say gpt-6-astra/ultra; effective backend mapping remains UNVERIFIED. Previous verdicts are not carrying mathematical premises.

The M46 report includes the full sequential audit and the initial wording observations about choosing a containing complex disk and the logarithm of an upper bound. Its saved clarification resolves both without a changed proof. The exactly cancelling leading outer terms and every completed error remain in the accepted proof. The M47 fresh replay recomputed all 128 M33 inverse rows; newline normalization and source-hash differences are recorded, not concealed.

Finite exact checks support transcription and finite identities only. Infinite angular tails, global entire convergence, the full shell flux, the completed sector estimates and actual moving-boundary errors require the complete analytic proofs. Author/reviewer check outputs, including 3981 angular identities, 277 ideal-sector checks, 121 completed-transfer checks and the new 3366 finite-order checks, are preserved with their scripts. Replays are identified separately and are not counted as independent theorems.

Unsubmitted drafts and failed methods remain visible: finite-rank positive-phase operator v1 has only its bounded independent review; the initial infinite-baseline wording, amplitude v1 and Bessel-symbol v1/v2 were repaired before their sole native submissions. The atomic-phase supplementary argument was not submitted or accepted. The failed outer-leading-dominance argument was replaced by an actual next-coefficient proof. These are not invented native rejections. The first generation quota exit and the later successful native recovery are both retained.

No Lean theorem build, no theorem axiom audit and no HORIZON_LEAN_VERIFIED claim occurred. Native Horizon doctor and actual Lean/mathlib versions are recorded as runtime health only. Publication checks are separate from mathematical verification and cannot complete the original Goal.
