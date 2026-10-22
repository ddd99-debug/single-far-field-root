# C013 完整 native fresh 验证索引

TERMINAL_VERDICT = CHECKPOINT  
ORIGINAL_GOAL = UNRESOLVED

本索引记录 C013 checkpoint 的明确接受范围、精确请求、版本和失败。M74、M75、M76 v2、M77–M83 已完整接受；M76 v1 的真实拒绝保留。M83 已完整接受。证据截点：2026-09-09 12:39:04 UTC。无原题终端提升。

## 对象、判词与接受层次

| ID | 完整检查对象及必须保留的范围 | 实际 native run | 当前证据层次 |
|---|---|---|---|
| [M74](verification/M74_positive_order_equatorial_actual_obstacle_kernel/) | 赤道阶数 200 的 D′ 核和实际双障碍；有限测度核为零，每个 δ_d 区分这同一对。不是严格球冠或平面波反例。 | 20260909T072120Z_1d2715097039 | correct／0／0，已接受；既有 native 清单 65／65 匹配。 |
| [M75](verification/M75_exact_physical_nodal_ring_and_recurrent_current/) | 一个双分量物理障碍的节点环／周期区域，以及假想等数据差异区的完整零迹必要条件。流环面 U≠0。 | 20260909T073609Z_59aa1c59ee3a | correct／0／0，已接受；81／81 匹配。 |
| [M76 v1](verification/M76_imaginary_translation_energy_and_multiple_eigenvalue_countertest/) | 一般 v 未归一化造成 a≤1、法向=v 两项错误。旧测试机制不替代完整零边界。 | 20260909T075013Z_e3123c8a6ebb | **wrong／2／0，未接受**；28／28 完整性匹配不改变数学拒绝。 |
| [M76 v2](verification/M76_v2_general_v_repaired_complete_energy_countertest/) | 保留一般 v，修复 a≤|v|、法向=v/|v| 的完整八节版本。 | 20260909T081842Z_9d286852dec5 | correct／0／0，仅 v2 已接受；27／27 匹配。 |
| [M77](verification/M77_physical_wall_compatibility_and_rotational_spectral_tests/) | 分离光滑连通完整零室的旋转谱条件、辅助多重轴对称本征空间、实形变精确范围与条件性加障碍桥梁。只投影 V，不证明 U／D 对称。 | 20260909T080955Z_2ee7ec0415d4 | correct／0／0，已接受；48／48 匹配。 |
| [M78](verification/M78_complete_second_order_range_and_full_load_bound/) | 固定 U0 和指定线性入射路径的完整六项二阶范围、共振及实际全 load 的有限 mode 200 界。 | 20260909T091155Z_c41ea51076f1 | correct／0／0，已接受；根 63／63、嵌套 replay 37／37 匹配。 |
| [M79](verification/M79_all_tangent_classification_and_invariant_second_order_range/) | 规范陈述＋未改完整证明＋显式导数澄清：全方位角齐次 β 分类、全 β 二阶范围等价、固定 U0 的 η 球族、实际 Δ／χ 归约。 | 20260909T102101Z_580127d1fc57 | correct／0／0，已完整接受；根 107／107、certificate 74／74 匹配。 |
| [M80](verification/M80_oneway_trace_and_finite_jet_cost/) | 任意有限阶分布 T1–T4、正法向平面、斜平面反检验、有限 jet 与范数代价、完整壁面到正则解析临界图归约。 | 20260909T102555Z_4b1d77a9e8a6 | correct／0／0，已完整接受；native 26／26、准备清单 140／140 匹配。 |

表中 0／0 指 critical_errors 与 gaps 均为空。已接受项的清单计数来自实际 root／native 字节绑定，与完整数学证明分开。Process exit、HTTP 返回、author terminal、verdict、完整读审和机械绑定是不同事实，各项接受只覆盖明确绑定的版本与范围。

## 精确请求与版本

每个上表验证目录保存 request.json、完整 statement.md／proof.md、response.raw.json、TRANSPORT.json。M74–M79 的对应目录另有 NATIVE_RUN_BINDING.json 与选定 native 产物；M80 为避开过长路径，使用短目录 native/，真实入口为 [run binding](verification/M80_oneway_trace_and_finite_jet_cost/native/p/run.json)、[完整 native 报告](verification/M80_oneway_trace_and_finite_jet_cost/native/n/report.md)、[导出 binding](verification/M80_oneway_trace_and_finite_jet_cost/native/EXPORT_BINDING.json)。此包使用 native/，不是 native_artifacts/。request 的 proof 字段含完整附件，不能将其 SHA 与作者单个 PROOF.md 的 SHA 混用；落盘 statement.md／proof.md 还可能因协议行尾表示而有不同字节。作者来源、实际请求字段及 native prompt 分别绑定。

| 请求 | request.json SHA256 |
|---|---|
| M74 | 583f7f05068e99ab5b10b8af9989b5ae75c20f4531e861423d0d0566952ee51a |
| M75 | 4c9a355283b26ae508fcca47bcf32cb3c08a5d8a18e13bd8ea8dd79d1c7838c3 |
| M76 v1 | 280bcd0492f50f4619ad86925373ddba52dd0bfaef0c2a25b7599e31c0dd12c3 |
| M76 v2 | cc33bc04cab4a43204d9b83990889750575f1e9645c9a868b2bc4d413b48f35c |
| M77 | 61186900556f7f7289a7e25323cca5c32ea4e0fe08b4cbd430f00ee836d64319 |
| M78 | fb7af38ccb3f2567856d25e633e88b87c68b0d14f421c68d0f325da4a4e8aa86 |
| M79 | fb9c918ab2796fbc6defa46fec2fa3e60e4d621435c3588ba6e4661263993ee1 |
| M80 | eb9428a82369fc268b0638593908d01bd0b582756edc79ae40580cbf06376e3b |
| M81（完整接受） | 158f4fc228292b3dc6e812c742403a9194f981689eee2236dbd79d0ea375f7cc |

M79 的 [规范陈述](central_range/controller_normalization/NORMALIZED_STATEMENT.md) SHA 为
580127d1fc574e755092f03f07b98b80b7defe86fa3d8ff822f9bbd7b42d1093；
未改完整作者证明 SHA 为
0b8d9ab0d12713a46851c03c15f761c480cc333b82074449e88a69ac403b274d；
[显式澄清](central_range/controller_normalization/DERIVATIVE_NOTATION_CLARIFICATION.md) SHA 为
333042c325522376df8a5823eebe0be857cc5729501b3eaa32415403a6ee28fc。
原陈述 d9c9c77f… 与唯一修改的 diff 全部保留。实际 Wβ=Wp−U0+iβh1Ψ，Wpβ 只是加回 U0 的表示，且完整入射路径固定 v″=0。当前 fresh 检查并认可这个明示组合，不是旧简称的字面版本。

M80 [作者陈述](oneway_nodal_trace/STATEMENT.md) SHA 为
4b1d77a9e8a6b1db8b6df34848bd03479be2ad4901965b375ef6123aa476455c；
[作者证明](oneway_nodal_trace/PROOF.md) SHA 为
8fe34a919b33cc4a3c38553f5e8919ba8b7ad4d4a1664ecbb9040074401906d4。
它来源于独立数学子代理候选，不是第五 native 作者 pass。M79、M80 各自的 raw response SHA 为 a099e788fdab5ad9ac549e8216445a33c508cae5723899237d5c9849bb5c7f94、4126103b16aebc48a2194d9add4618bfb5476c80914268303993ad7ca5266551；不能混写为格式不同的 native verification.json 文件 SHA。

## 审核覆盖与失败记录

M74／M75 的完整 proof 与无限维物理误差桥梁属于对应 fresh 的检查对象，不以有限脚本替代 PDE 证明。M76 v1 wrong 和 v2 全部修复历史保留；v2 verifier 的初次算术期望值错误也按实际修复记录保留，最终检查不追溯改写失败执行。

M77 使用固定解析 plane 所需的较窄形状可微性重建。Potthast 原文 Theorem 6 的不受限 C1 输入算子范数断言过强；原生来源审计保存了振荡输入反检验，不能写成对印刷定理宽量词的认可。该来源修正不产生光滑右逆或物理非线性壁面。Native 有限脚本有注释／行尾等表示调整，root 另外的字节精确 replay 与之区分。

M78 的 root 完整接受记录为 [M78_COMPLETE_READ_ACCEPTANCE.md](runtime/M78_COMPLETE_READ_ACCEPTANCE.md)。完整请求针对固定辅助基点及其真实无限 load；主控制源码、辅助代数脚本与历史包装器的表示差异分别记录。有限 mode 200 再大也不决定实际无限序列快速衰减。后来新增的全方位角齐次分类不在 M78 请求内。

M79 的 [完整接受记录](runtime/M79_COMPLETE_READ_ACCEPTANCE.md) 已落盘。Fresh 报告重建全部 252 个矩阵并比较 8253 个逆行界；有限块之外还检查统一无限尾和极点恢复。完整请求重建覆盖 35 个附件，prompt／response 绑定通过。原始失败／修复的解析程序保留；逐行数值比较是程序性检查，不声称 root 手读 8253 行。全 β 可解性与 β=0 等价，不是只允许 β=0；η 家族在每个固定 η 内共享数据，不是跨 η 同数据。实际 Δ_l/χ_l 的快速衰减仍未定。有限窗口偶数符号反证、后验 l^15 拟合和辅助 load 的反例均不能替代实际无限结论。

M80 的 [完整接受记录](runtime/M80_COMPLETE_READ_ACCEPTANCE.md) 已落盘。Native 记录完整 T1–T4、18 个顺序检查／113 个推导、9 个基础／背景核对与 16 个有限算术记录；这些并未证明一般 LG。完整请求的十个附件与源版本、native prompt 和真实 response 绑定通过。原始来源阅读范围另见 [SOURCES_AND_PROVENANCE.md](oneway_nodal_trace/SOURCES_AND_PROVENANCE.md)，不将摘要／引言阅读升级为全文证明核验。

**M80 机械 provenance 更正须随最终导出保留。** 首次提取脚本为 2620 bytes、3 个末尾 LF，SHA bb98c5f193f64f2ca0b24290cda6d6e9f72cea801b8af1676b3e7bea5f88b8e8；作者及 v2 为 2619 bytes、2 个末尾 LF，SHA 0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47。实际 v1=v2 加一个 LF，而不是 native 原叙述中的遗漏 LF。本写作审查另行比较了这三份实际字节；native 原报告与历史 checkpoint 不改写，root 的最终 provenance erratum 应明确保留这一方向错误。修复后源码 hash 与 16 项算术一致，不改变数学 T1–T4 的 verdict，也不解决 LG。

第三方原文与全运行转录保留在私有运行目录，公开稿仅链接实际选定的原创来源审查与证明证据。此前 M74–M78 的完整接受不等于对其后作者文件或原题的 blanket acceptance。

实际失败 traceback、三个 native after_agent hook 的 Windows error 206 警告与 terminal JSON 作为有界精确摘录保留。导出准备器初次只预期一个 hook 警告、实际找到三个，其失败和完整修订 diff 也保留；不因数学 correct 或退出 0 而删除。M80 共导出 63 个文件，含 56 个完整源映射和 5 个精确摘录，其余为 binding 与 checksum；不存在嵌套 native checksum manifest，不能虚增嵌套匹配计数。

## M81：完整接受的七组精确结论

M81_quadratic_graph_distributions_and_physical_bridge 已于 2026-09-09 12:03:38 UTC 完整 scoped acceptance。完整 fresh 为 correct／0 critical errors／0 gaps；实际运行 20260909T112223Z_ee1d43e01b91，session 01a085e7-a3e1-7243-9594-3b20617bec35。完整作者证明、45 个完整附件、完整 native 报告及 helper 审查均由 root 逐项读审；数量清单另作机械核对。[完整接受记录](runtime/M81_COMPLETE_READ_ACCEPTANCE.md)、[native 结果](verification/M81_quadratic_graph_distributions_and_physical_bridge/native/n/RESULT.md)、[运行绑定](verification/M81_quadratic_graph_distributions_and_physical_bridge/native/p/run.json)

| 绑定对象 | SHA256 |
|---|---|
| [最终陈述](graph_trace/STATEMENT.md)，7973 bytes | ee1d43e01b91ced7ab63be6bdfa7022de254f2615ed33338631e2ef27cbb3bf8 |
| [完整证明](graph_trace/PROOF.md)，71950 bytes | 4b604b565ffbb58c068a37db9931d6b3300c890f8769a87f9971df16a329dffd |
| [实际请求](verification/M81_quadratic_graph_distributions_and_physical_bridge/request.json) | 158f4fc228292b3dc6e812c742403a9194f981689eee2236dbd79d0ea375f7cc |
| actual prompt | b2918c1534227ba1e0a97fdf5466fcefad8408a4de414bf0ee734170b8d8719c |
| [实际响应](verification/M81_quadratic_graph_distributions_and_physical_bridge/response.raw.json) | 94a6705e88dc9d246752e91b996d7554a8bac87aac0df5ce0cdcde440fcd02c1 |
| [native 导出清单](verification/M81_quadratic_graph_distributions_and_physical_bridge/native/EXPORT_CHECKSUMS.sha256) | fb35934fc7ca676113fa91053adb2f311aa2381cdd17ae6e8938f13e46ec52a7 |

接受范围恰为 QG／PC／VF／SJ／SW／PB／SA。QG 允许任意有限阶、只遗漏一个指定轴极点，但须定号实二次型；商保持为分布，光滑性属于转置测试问题。PC 是含两极的全谱有限测度和整个非紧抛物面，完整因子恒等式承担整面结论。VF 的两根实数之和非零及精确湮灭式不可删；SJ 只有二阶 jet 匹配、四阶 trace 失败；SW 是任意中心、半径和重数，但须缺失非空角谱开集。PB 限非空原障碍的直接 entire 认同，不排除间接方法；SA 的次数／正则／定号最高项和柱面条件保留，四个有限秩不推广任意次数。

155 项 graph、200 项 polynomial、16 项 staged 算术、四个 exact rank、210 次径向二分和五个区间积分已重现，无限径向尾另经独立审查；复导数联合绝对误差 <4.786×10^-29，不以两个分量各自的误差代替联合界。有限程序不单独证明全阶解析结论。

实际 native 导出 165 文件：156 whole-copy、7 精确操作摘录及 binding／checksum。原根清单以 RUN 为基准，78 行全匹配；helper 清单以 RUN/helper 为基准，17 行全匹配。四个 memory 快照与终态相同，events 和 reports 是终态文件的精确前缀并多一个完成记录，两个版本分别保留。

六个提取脚本均比源多一个终末 LF，其中五个执行，capture_check.py 仅检查。三个证书 JSON 相同；16 项算术结果只在 script_sha256 上按实际源码更新。最初过强的整体 JSON 相等断言和修复保留，不能笼统声称所有脚本／JSON 完全相同。

原作者 postterminal seal 的 Python exit 1 保留：已列 hash 匹配，但多出 981-byte runner final.md。后续独立导出成功不改写原失败。V1 float 失败、实际搜索失败及两个 hook 警告原样绑定。“Chebyshev”称呼对应实际幂多项式矩论证，没有新增该名称的外引定理。[完整导出映射](verification/M81_quadratic_graph_distributions_and_physical_bridge/native/EXPORT_BINDING.json)

## M82：受限鞍形全分类已完整接受

M82_exact_saddle_affine_classification_and_whole_wall_exclusion 于 2026-09-09 12:15:16 UTC 完整接受，correct／0／0。Actual run 20260909T114900Z_75fc142cfc8f，session 01a085ff-fdb1-7c92-944e-8337486d8fa0，transport 12:00:05.266882 UTC 结束。公开编号由 root 选择，与未改内部作者名称显式映射；数学来自独立本地作者小包，不是假定第五 native pass 的输出。[完整接受记录](runtime/M82_COMPLETE_READ_ACCEPTANCE.md)

| 绑定对象 | SHA256 |
|---|---|
| [完整陈述](saddle_affine_class/STATEMENT.md)，5184 bytes | 75fc142cfc8f8645a643e7fe9dde721abcb738d80e901eda0b4c6d38dbde333f |
| [九节完整证明](saddle_affine_class/PROOF.md)，17510 bytes | c75dedbecac06714f676b521999ea658eb32c789bf71fc25d12249fc25e2be6d |
| [实际请求](verification/M82_exact_saddle_affine_classification_and_whole_wall_exclusion/request.json) | 87dafc173872cab4daf93112c6c5d664b4a22360761268e2b8abac2da808a4c2 |
| actual prompt | 19ebc076319a4c339be5069e65cd3507470a591f98a6def2bbed1aa362c7891a |
| [实际响应](verification/M82_exact_saddle_affine_classification_and_whole_wall_exclusion/response.raw.json) | 288fe07b8ecf473d7dfe83ea239ba1414057d8eab5ff2d5830ca28502bf99e99 |
| [native 导出清单](verification/M82_exact_saddle_affine_classification_and_whole_wall_exclusion/native/EXPORT_CHECKSUMS.sha256) | f2994dea673f9a1625d15a4e3e35bca04523db2eb63796f80cfb9f0d59dc02d1 |

接受四组陈述、九节证明和全部 12 个完整附件。对全部 k>0、c∈C（零值单列），ω_Y²g=0 鞍形零迹核精确为 c(z−2XY)Φ_k(X²+z²) 的显式内蕴分布；非零成员支撑为含两极的完整大圆，角向法向阶恰为一，球面法向阶为零，且非测度。一般仅大圆支撑或不受限 strict-cap 鞍形迹未被分类。

全实零点与所有正则／奇异情形被分类；任意非零 Y-affine entire 函数的有界完整零壁面排除不需要 Helmholtz 或边界正则性。第九节只给下一商系统，借全局 monic 除法移除表观 X=0 奇点，未分类 ω_Y³g=0 的一般鞍形迹。M83 不是 M82 的证明前提。

Native 原样执行完整源，45 个有意非精确的 Helmholtz 截断及其非零余项、270 项多项式、8775 个角向 Taylor 系数、273 个圆盘系数和五个商恒等式测试通过；完整输出与作者 CHECKS JSON 逐字节相同。无限递推与分布证明另行完整审查。13 条 sequential statement 记录含 105 条 deduction；两条 reference 记录区分自含基础与 verifier-only Seeley 佐证，不虚构作者全文阅读或新定理依赖。

**原 native 清单并非 42／42 当前全文件匹配。** 42 行中 41 行匹配，log.md 一行因 runner 完成增长而不匹配。历史所列 SHA eecd4da9cb7546fcd34748af35334eddfed8f52e8e3c6417bb4ba022f963e074 精确对应最终日志前 251797 bytes；最终 294771-byte 日志 SHA 为 9567209d896aa292e02c21ad4a3408db4874022b355d90b05234ab041bd98709，新增后缀 42974 bytes。原清单未改，嵌套 frozen-input 清单 13 行全匹配，六个 memory 快照与终态相同。

Root 最终独立导出成功，56 文件含 50 whole-copy、4 精确操作摘录及 binding／checksum；原私有 raw log 按完整 hash 和摘录边界绑定。Prompt 路径失败、hook error 206、准备器混合换行分隔符失败及修复均保留，不归咎于已通过的作者数学。[完整导出映射](verification/M82_exact_saddle_affine_classification_and_whole_wall_exclusion/native/EXPORT_BINDING.json)

## M83：方向二次全壁面排除已完整接受

M83_quadratic_vertical_waves_have_no_bounded_zero_wall 已于 2026-09-09 12:37:28 UTC 完整接受，fresh correct／0 critical errors／0 gaps。实际 run 20260909T120652Z_46f5a9be1db2，session 01a08610-5c8c-73a0-bc03-bfb29cb4a620。请求 12:06:52.973932 UTC 提交，transport 12:17:03.575797 UTC 结束，root 12:24:29 UTC 消费 handle 57464、exit 0；这些时间分别记录。[完整接受记录](runtime/M83_COMPLETE_READ_ACCEPTANCE.md)、[完整 native 结果](verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/native/n/RESULT.md)、[实际运行绑定](verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/native/p/run.json)

| 绑定对象 | SHA256 |
|---|---|
| [陈述](quadratic_direction_wall/STATEMENT.md)，2218 bytes | 46f5a9be1db2a11bc3003a325cea2208a2ec5d4be046e84978a0475194203c85 |
| [完整证明](quadratic_direction_wall/PROOF.md)，11941 bytes | afc2f83683c87ed8d62b5f82669bccd6ae455e2f0e186fbd159b020fe0486a07 |
| [实际请求](verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/request.json) | e42838c224a04714637da5734a1dbb6bc285f3887d76335e4f2a32482457814d |
| actual prompt | 3aca707ac04f57ddcc6c6b7e56a02c6cf857fd41057da10820bddd09b89697d5 |
| [实际响应](verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/response.raw.json) | 18c123947ed41ac60ed52b3df5dc94662b987025d892301ec212b46eb1ac8187 |
| [native 导出清单](verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/native/EXPORT_CHECKSUMS.sha256) | 301e2709cf9b620a5ad39fab329040ec25c7885a9de827e1768e32e9a4f75c07 |

接受范围恰为 T1／T2。T1 对任意固定物理单位方向 e、非零全空间实解析复 Helmholtz 波和精确 ∂e³W=0，排除任何非空有界开集的整个拓扑零边界，不要求光滑、连通、谱单重、节点正则或鞍形零迹。正节点域被 Ω 困住、二次正区间的严格负首项、H¹₀ 内部 δ 截断、合法正则化 quotient 测试与 Fatou 均完整核对；没有粗糙边界积分或 u/v 的统一界假设。

T2 对任意内蕴复线性 D′ 给出整个角谱波、Gaussian Fourier 注入性与精确 ∂e³W_g=(ik)³W_((ω·e)³g)。任意有限切向阶允许，精确条件 (ω·e)³g=0 不能换成赤道集合支撑。Compact pushforward、两次 Gaussian 积分交换、全部所需导数半范数极限和球面的光滑延拓均已检查。

Root 提出 Picone 恒等式和正节点域策略，数学作者完善完整证明与分布推论，独立攻击记录另列；实际 fresh 独立检查 T1／T2，不以角色归属或此前 verdict 为数学前提。Root 全读 native 结果、十条 statement 记录及 60 条 check strings、来源／报告／events、源码完整性和补充 T2 helper。该 helper 不是另一个 T1 verdict。没有外部论文依赖、数学数值程序或数值 replay；作者 freeze 的五行通过只提供字节完整性。

原作者与 precheck 导出 9 文件／7 whole-copy；[作者绑定](quadratic_direction_wall/EXPORT_BINDING.json)区分原五行作者清单与另行附入的 precheck。最终 native 导出 65 文件：54 whole-copy、9 精确摘录和 binding／checksum 两文件；完整请求、五个完整附件、行尾规范化及原始字节分别绑定。[完整 native 映射](verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/native/EXPORT_BINDING.json)

**最终清单与旧清单是不同版本。** 最终 19 行由实际 PowerShell 命令按 RUN 基准生成，当前稳定文件与完整 inventory 均匹配，排除清单自身和 runtime log。旧 17 行虽归档到 logs，仍以原 RUN 为基准：两份旧源以明确档案名保存，旧 log hash 精确对应 213156-byte 终态日志的前 118852 bytes。全部 17 条历史引用可回收，但三个原文件名的当前完整字节已不同，不能写“旧 17 行当前全匹配”。原先 live-log 读取失败证明的是共享／访问失败，不能倒推当时已观察到字节不匹配。

五份归档 memory 与六份终态 memory 分别保留。非空快照为 LF、终态为 CRLF；显式规范化后 statement／reference／report 记录相同，events 从 18 条增至 20 条，空数学 failed-check 文件逐字节相同。不能声称全部 raw-memory 相等。

两次 native assembler 失败、一次锁定日志 hash-check 失败、一个 helper hook error 206，以及原 source／result／manifest 改动均保留。准备器另曾误以为 verdict 使用 payload 包装而失败，原脚本、失败和直接 verdict 修复完整保存；最后机械检查及导出成功不隐藏这些失败，也不把它们当成数学错误。

Native 报告范围外的 physical-to-entire 箭头作为原始记录保留，root 不采用它作为可行的直接认同前提：M81 PB 已排除非空原物理障碍总场与任意 entire 场直接相等。间接方法须有自己的证明。M83 未提供物理方向多项式恒等式，未分类更高方向次数、全部鞍形迹、一般赤道分布或 strict-cap LG；原题仍未解决。
## 来源、原题与提交记录

新增 [物理来源适用性筛选](inputs/ADDITIONAL_PHYSICAL_PRIMARY_SCOPE_SEARCH.md) 未新增原题接受：2026 所读定理限 polygonal／polyhedral；2008 旧报告的 nonanalytic 指每点非解析；2013 最终版只读摘要／书目信息。源版本、实际阅读和数学依赖不混同。

原题仍 ACTIVE／UNRESOLVED、CHECKPOINT。一般解析 LG、实际 Δ_l/χ_l 无限尾及一般物理零迹差异区接口未闭合。B 暂停；无新 Lean 编译／公理审计；可见 Astra／ultra，backend UNVERIFIED；用户手动 reset，controller 兑换 0 次。历史入口保存在 [baseline_controller](baseline_controller/VERIFICATION_INDEX.md)。提交和 CI 只按实际回填。

最终提交与 CI 以[同一 Issue 集中评论的实际回读](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5585525216)为准。


发布格式补充：首次未推送提交因 13 个文本大小超限被原 policy 拒绝；12 个原 JSON 改用可逐字节恢复的公开描述符和文本片，根 SHA 清单分页。原证明与证书字节、26 份来源绑定和旧基线保持；恢复方法与物理／逻辑哈希区别见[发布格式记录](runtime/PUBLICATION_FORMAT.md)。这项工程修复不新增数学判词，最终 policy 和远端状态以实际回读为准。
