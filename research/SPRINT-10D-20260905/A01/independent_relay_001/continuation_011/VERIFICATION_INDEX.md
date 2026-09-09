# Continuation 011 — complete native verification index

Original Goal ACTIVE / UNRESOLVED. Six complete scoped native requests, all actual correct/0/0. No original-Goal or Lean completion.

| Complete request | Actual run / session | Request SHA256 | Native verdict SHA256 |
|---|---|---|---|
| [M63](verification/M63_smooth_two_exterior_countertest_v1/NATIVE_RUN_BINDING.json) | 20260909T033352Z_bf84db0c6797 / 01a0843a-b013-78d2-85a8-749b09943be9 | 6231dd5972247e7a22f68abb12ecded8224db0275bb29d5489349bbd47de9b16 | 81beefee07b7b4c4f081e9f3be40264a62dfd4647b15c5a57aefbf040adc4ebc |
| [M64](verification/M64_uniform_physical_hidden_separation_v1/NATIVE_RUN_BINDING.json) | 20260909T033352Z_6c9289add177 / 01a0843a-b0b3-7ba0-95da-abc1662c38fb | f49b647b3cc871991ec5ee06bd3fd411c9c6e71a9c29652b1bf72549f2a6ecb7 | 30ed49cfeea4c430f6387738b02a57f47ba626e998ba3da41f7fdc44f1bf8994 |
| [M65](verification/M65_two_disjoint_balls_backflow_v1/NATIVE_RUN_BINDING.json) | 20260909T033651Z_c85af2b4cc28 / 01a0843d-7104-7271-9146-3522a5392282 | ea5a1f436e714a54bcf52cf9bd375df1739b206a2fbecb553a4e674da7c676b8 | 2234851f9daace8e85029f2637cb6e6e4549e7231785c39dae653afd364ce5e4 |
| [M66](verification/M66_universal_satellite_backflow_v1/NATIVE_RUN_BINDING.json) | 20260909T040533Z_bc8e7db5e963 / 01a08457-ba5d-7170-a6fe-40b01355960b | f745ae00f0419bd2b0e0c26dacbc9df4aa3ab79e69346a89bdabe8ee53fba97d | da7f727995d03d030940e5f08fff49ea2f48f45aa3ef79a58f514e821c2ebf35 |
| [M67](verification/M67_spherical_single_image_countertest_v1/NATIVE_RUN_BINDING.json) | 20260909T040544Z_23dff32adc85 / 01a08457-d833-7a71-85fc-b75dc0490909 | 3e0c18567f5007453cb379ee1f701e2e0d08fabceda54d02498990488796231c | 63f9b0925f0a3998f44dd3a5ba500e13b9db6c00e07c4c84778a6d247c3fe34b |
| [M68](verification/M68_high_amplitude_two_moment_countertest_v1/NATIVE_RUN_BINDING.json) | 20260909T042232Z_36d52f15f1f3 / 01a08467-3da6-7cb1-b98c-617dc45efbcb | 56341bcb947818e450cfbaec9e756e15527eb15a5a89c99b206024259c59951e | df48b66035e9658afbca51273b8b5d88ae93122e700ed1afde8caa88968a5e38 |

| 完整提交 | 接受的完整内容 | 不能扩大的范围 |
|---|---|---|
| [M63](verification/M63_smooth_two_exterior_countertest_v1/statement.md) | 同一平面加各自出射场的光滑双外域精确分支反检验 | 两张完整边界均有 abs(U)>=1/2；缺 Dirichlet，非物理同数据对 |
| [M64](verification/M64_uniform_physical_hidden_separation_v1/statement.md) | 原始物理同数据对的所有隐藏共同外域与无界共同外域有正距离 | 逐对统一于全部隐藏分量；不证明隐藏分量不存在或场能粘合 |
| [M65](verification/M65_two_disjoint_balls_backflow_v1/statement.md) | 每个固定 k,d 下两个分离解析球组成的实际声软障碍可有回流 | 一个双球障碍，非两个同数据障碍；一般回流旧 cup 已有 |
| [M66](verification/M66_universal_satellite_backflow_v1/statement.md) | 任意非空物理背景的横向流非零点开稠密；每个非空外域开集可先选球心，再取所有足够小半径产生回流 | 完整远场变化首项明确非零；Hausdorff 收敛不等于固定拓扑的 C∞ 边界收敛 |
| [M67](verification/M67_spherical_single_image_countertest_v1/statement.md) | 真实出射球 Green 场反驳整球单 Dirac 像源延拓，并检查 Kelvin/Volterra 步 | 核查指定 WIAS 原引理的完整范围；非原平面反例，不评判论文其余结论 |
| [M68](verification/M68_high_amplitude_two_moment_countertest_v1/statement.md) | 任意实幅度高阶完整解析零边界；幅度5匹配光学改写后的共轭矩及非共轭矩 | 入射仍为 Herglotz；标量光学定理及改写前 extinction 式失败，非原始物理反例 |

Each directory preserves the exact complete statement/proof/request, raw actual HTTP response, native prompt, full RESULT, native JSON and source/session bindings. Normalization is explicitly limited to CRLF/CR to LF, outer whitespace and the native Statement protocol period. All terminal checksum rows matched. The reports record nonfatal warnings separately. No prepared-only request is counted.

M67 audits the exact bound WIAS preprint. The actual author-hosted journal-copy comparison is separately attributed and not a seventh fresh verdict. The all-radii ball diagnostic, finite-source and rotation rediscoveries, the general constant-PSD stress observation, and the dual-frequency note are not additional accepted groups.
