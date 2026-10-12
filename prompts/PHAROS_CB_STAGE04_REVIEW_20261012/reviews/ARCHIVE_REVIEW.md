# 第四阶段归档、接受事实身份与停止复核

复核时间：2026-10-12 04:05:33 UTC。复核对象：`ddd99-debug/single-far-field-root`，阶段 `20261011T164627Z`。本次全部为 GitHub GET 和本地分析；未操作用户的 Pharos、Goal、定时任务或 GitHub 写接口。数学有效性深审由其他审阅线程承担，本报告仅核对归档覆盖、接受身份、证据绑定和停止状态。

## 1. 核心结论

本阶段归档在**明确声明的公开数学材料范围**内覆盖完整，现有记录支持 **CHECKPOINT、22 = 15 + 7 个原生接受事实、Goal paused、所有自有本地研究进程已停**。一般 N/X/CB/SC 均 OPEN。实际阶段分支仍为 `root/pharos-cb-stage04-20261011T164627Z`，本次读到的最新头是 `31cf2cc7af7553435af831df730ea884bc726eac`，没有观察到该分支在用户给定终场之后另开研究阶段。

**53 个路径是最后两个增量包的数量。整个第四阶段在最新提交的 Git tree 中有 664 个归档文件路径。** 最终数学提交 d823 自身包括此前 611 路径及新增终场 44 路径，共 655；后继回执提交再新增 9 路径，共 664。用户只打开最后的时间目录时会漏看此前分包正文，应该从全阶段索引及覆盖表进入原固定路径。

[全阶段索引](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/FULL_STAGE_INDEX.json) · [公开数学覆盖表](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/MATHEMATICS_COVERAGE.json) · [终场覆盖回读](https://github.com/ddd99-debug/single-far-field-root/blob/31cf2cc7af7553435af831df730ea884bc726eac/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T205125Z/FINAL_COVERAGE_READBACK.json) · [包含终场的完整发布登记](https://github.com/ddd99-debug/single-far-field-root/blob/31cf2cc7af7553435af831df730ea884bc726eac/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T205125Z/PUBLISHED_SNAPSHOTS.json)。

## 2. 覆盖核对及其边界

| 范围 | 目录/分包数 | 文件路径数 | 本次核对 |
|---|---:|---:|---|
| d823 之前的第四阶段快照 | 21 | 611 | 全部 21 个固定 MANIFEST 实际 GET；逐包计数与实际 Git tree 相等 |
| d823 新增终场目录 | 1 | 44 | 实际目录/树；完整 44 路径字节复核由主审另做 |
| d823 的整个第四阶段子树 | 22 | 655 | 递归 tree 未截断，782 项，655 blobs，总 10,271,777 字节 |
| 31cf 新增回执目录 | 1 | 9 | 实际目录；原有 22 个目录树 SHA 全部保持一致 |
| 31cf 的整个第四阶段 | 23 | **664** | 655 + 9 |
| 最后两个增量包 | 2 | **53** | 44 + 9 |

实际 d823 第四阶段子树为 `fd0d0b4c3f750afc252d24c78cfc5b5d028ff555`，递归响应 `truncated=false`；31cf 回执目录树为 `23221b3b2a2b069ff47b613901ab083f38f791d0`。这是 Git 元数据的独立回读，不是从报告数字相加而未经查树。

覆盖表登记 **423 条当前公开源/证据条目**：389 条对应此前固定路径的精确版本，34 条进入最后数学包。已对 423 条逐一交叉检查真实树中的路径和文件大小、对应固定 MANIFEST 的 SHA-256 和大小，以及已给定的 Git blob SHA：**423/423 全通过，无无法对应条目**。完整可机读对应在同目录 `SOURCE_INDEX.json`。

这些检查支持“所有已声明公开的数学正文均有固定远端版本”。`FINAL_COVERAGE_READBACK.json` 在 20:51:25 UTC 又登记全部 423 条与当时当前本地源相符，`unuploaded_mathematical_bodies=[]`。但这不是对用户电脑的整个文件系统镜像：清单明确排除了 materials、私有 homes、原始对话、重复大体量取回结果和第三方网页全文等，列有 **51 条排除记录**。本审计不把这些排除解释为遗失数学证明，也不把 423 条或 664 路径理解成独立定理数量。

本次对全部历史条目做的是 **Git/manifest 元数据与来源交叉核对**，并未重新逐字节拉取全部 611 个早期路径，也未逐行重审它们的数学内容。各数学审阅线程负责承重正文；主审负责最后 53 路径的当前原始字节复核。本报告不扩大这些阅读范围。

## 3. 接受事实：确实新增 7 项，旧 15 项未改变

最终事实图索引为 [ACTUAL_FACT_GRAPH_INDEX.json](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/ACTUAL_FACT_GRAPH_INDEX.json)。与第三阶段已核对的 15 项事实图 SHA-256 逐一比较，**15/15 完全相同**；最终 22 项全部 `unrevoked=true`，另外 7 项身份如下。

| fact_id | 精确主题 | 接受正文 | 接受证据 |
|---|---|---|---|
| `184062570f94c998` | N17 接受 N16 完整内部零点/源通量分类 | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/ACTUAL_NATIVE_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/NATIVE_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/VERIFICATION.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/control/FACT_BINDING_184062570f94c998_MAIN.json) |
| `11da2d95328e9c19` | X18 联合归一化及全强迫协变（X19 接受回执） | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/db87a9210496936cf6059d19e3f16df1eacb3c09/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173805Z/X19/ACTUAL_GRAPH_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/db87a9210496936cf6059d19e3f16df1eacb3c09/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173805Z/X19/NATIVE_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/db87a9210496936cf6059d19e3f16df1eacb3c09/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173805Z/X19/VERIFICATION.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/dd75b82e44a1fedc18a55b5a98d1e7887cb1b2ad/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T180707Z/receipts/FACT_BINDING_11da_MAIN.json) |
| `d4f96bc7e23da36d` | X20 完整右约化、源与方法障碍 | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/X20/ACTUAL_GRAPH_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/X20/NATIVE_ACCEPTANCE_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/X20/VERIFICATION.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/X20/MAIN_INDEPENDENT_BINDING.json) |
| `d3f5f9ce49d040a2` | N22 完整帽/缘层级与方法限制 | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/d38b13cd912e1623057f6530292cf75a434bbef7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T190819Z/N22/ACTUAL_GRAPH_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/d38b13cd912e1623057f6530292cf75a434bbef7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T190819Z/N22/NATIVE_ACCEPTANCE_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/d38b13cd912e1623057f6530292cf75a434bbef7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T190819Z/N22/VERIFICATION.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/e0f8ed10cf6a6adee413ce84cdf9bea39374f16b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T191358Z/N22/MAIN_INDEPENDENT_BINDING_CORRECTED.json) |
| `3a277d1db76a1842` | X21 给定轴数据的角向解析映射 | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/d9ceb0de0e2de709f58716256ac85dfaeda08550/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T193700Z/X21/ACTUAL_GRAPH_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/d9ceb0de0e2de709f58716256ac85dfaeda08550/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T193700Z/X21/NATIVE_ACCEPTANCE_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/d9ceb0de0e2de709f58716256ac85dfaeda08550/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T193700Z/X21/VERIFICATION.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/a39318e2fe0034ece9dd6d3b26b2fa29f7917289/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T194039Z/X21/MAIN_INDEPENDENT_ACCEPTANCE_BINDING.json) |
| `a47c11bc04d476f2` | N24 全壳幅度与物理源必要条件 | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/ed262de1354b38df3f7c138981c37c647e83dfc7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200958Z/N24/ACTUAL_GRAPH_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/ed262de1354b38df3f7c138981c37c647e83dfc7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200958Z/N24/NATIVE_ACCEPTANCE_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/ed262de1354b38df3f7c138981c37c647e83dfc7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200958Z/N24/VERIFICATION.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/9b23b8030e322e63c6a83d210be34ff2ca9ad53b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T202937Z/stage/control/FACT_BINDING_a47c11bc04d476f2_MAIN.json) |
| `d293f2d5cf2747e2` | X23 全 off-solution 与同状态完整源恒等式 | [完整原生事实](https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max2/round23/ACCEPTED_GRAPH_FACT.md) | [accepted 回执](https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max2/round23/NATIVE_FACT_SUBMIT_RESPONSE.json) · [correct 终局报告](https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max2/round23/VERIFICATION_REPORT.json) · [最终绑定](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/stage/control/FACT_BINDING_d293f2d5cf2747e2_MAIN.json) |

本次实际 GET 并读取了上述 **7 个原生提交返回、7 个终局 VERIFICATION 文本、7 个主线程最终绑定**。全部是 `accepted=true`、`isError=false`、`verdict=correct`、critical_errors/gaps 为空；各完整事实文件在固定 MANIFEST 中的 SHA-256 与终场图索引完全相符。这支持原生接受身份，不等于一般唯一性已证明、Lean 形式化完成、论文新颖性成立或新的专家终审。

**精确文本绑定的细节。** 原生保存时去掉已明确登记的末尾 LF：N17/N22/N24 为陈述 2 个、证明 1 个；X18/X20/X23 各 1 个；X21 为陈述 1 个、证明 2 个。原提交正文哈希因此不应机械地等同于原生陈述/证明哈希。完整 graph 哈希、各自正文哈希与规定的唯一归一化均保存在 SOURCE_INDEX。

N22 最早绑定读错了作者图文件的命名模式，最终采用校正后的 `MAIN_INDEPENDENT_BINDING_CORRECTED.json`。N24 保留过 JSON 键顺序/图正文分隔格式检查草稿，最终按实际结构及明确末尾 LF 核对通过。两者是已归档的证据检查修正，不能转述为数学审查失败。

X18 的作者证明在 `X18/`，实际接受发生在后继 `X19/` 回执包；不应因目录编号不同漏计 `11da2d95328e9c19`。最后 X23 接受 `d293f2d5cf2747e2` 的 frozen candidate 在 9b23，接受回执及完整图在 16fd，最终主线程绑定在 d823；只有完整这条链才能说明最后一项实际入图。

## 4. N25 未验收状态的准确含义

N25 的 [自然结束报告](https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max/round25/ROUND_REPORT.md) 与 [内容绑定](https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max/round25/CONTENT_BINDING.json) 明确写明：

- `AUTHOR_UNVERIFIED_NATURAL_ASSIGNMENT_COMPLETE`；
- `fact_submit_calls=0`、`new_accepted_facts=[]`；
- 全文作为 `proof_attempt=a30929cfd98ba689` 进入共享记录，状态 unverified、fact_id null；
- 无待验收调用，无下一轮自动授权。

因此，N25 是**作者完整候选但未提交原生验收**，不是验收超时或数学拒绝。其完整分量/源/相位形式稿应被后续任务继承为待审材料，不能加入那 7 项接受事实。X23 的 `REMAINING_SIGNED_LOAD.md` 为接受后新增方法说明，也明确在已接受 frozen payload 之外。

## 5. 停止时序：研究已在四小时硬期限之前结束

本阶段继续使用原项目 `cb-uniqueness-20261010t153933z`、原 main `01a1267c-131b-7d33-9e53-147512812cca` 和原 Goal `3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf`。T0 只记录一次，没有因 30 分钟心跳而重置。

| 事件 | 北京时间 2026-10-12 | UTC 2026-10-11 |
|---|---|---|
| 本阶段唯一 T0 | 00:50:15.982444 | 16:50:15.982444 |
| 不新开长作者/验收轮 | 04:35:15.982444 | 20:35:15.982444 |
| 停止预留开始 | 04:47:15.982444 | 20:47:15.982444 |
| 实际开始停止 | 04:47:16.603661 | 20:47:16.603661 |
| 实际本地自有进程为零 | 04:47:36.401587 | 20:47:36.401587 |
| 停止后的 Goal 原生 GET | 04:48:21.737916 | 20:48:21.737916 |
| 四小时绝对硬截止 | 04:50:15.982444 | 20:50:15.982444 |
| 归档后再次 Goal / runtime GET | 04:51:22.265161 / .292179 | 20:51:22.265161 / .292179 |
| 终场覆盖证据完成 | 04:51:25.502431 | 20:51:25.502431 |

[阶段配置](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/control/stage.json) · [实际停止汇总](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/control/FINAL_STOP_VERIFICATION.json) · [截止后 Goal 回读](https://github.com/ddd99-debug/single-far-field-root/blob/31cf2cc7af7553435af831df730ea884bc726eac/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T205125Z/CLOSED_GOAL_READBACK.json) · [截止后运行状态回读](https://github.com/ddd99-debug/single-far-field-root/blob/31cf2cc7af7553435af831df730ea884bc726eac/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T205125Z/CLOSED_RUNTIME_READBACK.json)。

证据支持 Goal `paused`、main down、两个 worker `alive=false`、verify down、monitor down、自有进程空、watchdog 已退出；截止后的再次读取结果一致。累计 tokensUsed 7,579,739 与 timeUsedSeconds 51,917 在两次读取中不变，但这两个值属于继承的整个 Goal，不能当作本阶段四小时消耗。

本报告是**本次重新读取固定归档中的当时实际观测**，没有实时访问用户电脑。云端提供方取消状态归档为 UNKNOWN，不能把本地停止升级成云端取消的独立确认。

## 6. “每 30 分钟打开”与 persistent main 的关系

[完整自动任务回读](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/control/FINAL_AUTOMATION_READBACK.json) 中 `pharos` 的 RRULE 是每 30 分钟一次，状态为 **PAUSED**，同 ID 和其余字段保留。它是外层 Codex 的复核/控制心跳；Pharos 的原 main 和 Goal 可以在两次心跳之间持续运行。因此界面显示两次“打开”并不代表模型只在那个时刻开始研究，也不意味着开了新阶段。

该任务在最后剩余不超过 35 分钟的心跳中先暂停后续定时唤醒，同时保持当次控制回合监护既有 main 到实际停止，故“定时任务已 PAUSED，但期限内 main 仍在继续”与控制协议一致。最终两个层面都已停止：外层自动任务 PAUSED，内层 Goal paused 且进程 down。

下一阶段若由用户另行明确执行，需要在同一项目/原 Goal 上建立新的、有且只有一次的 T0 与绝对期限，更新任务文本与监督依据；任何旧心跳不得重算时间或从已关闭阶段自动续跑。本次审计与计划编写没有启动下一阶段。填写任务正文和时间是输入，真正运行仍取决于明确的执行指令、原生启动和状态回读。

## 7. 历史分包的逐包核对表

各注册路径数包含 MANIFEST 和 CHECKSUMS 两个清单本身，故其 MANIFEST 条目数通常少 2；这不是缺失。

| 固定提交 | 时间目录后缀 | 登记路径 | 实际 blobs | 清单 |
|---|---|---:|---:|---|
| `4c75d248` | 20261011T165314Z | 27 | 27 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/4c75d248c714dfd0178b4e24702d7c3071102586/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T165314Z/MANIFEST.json) |
| `0e03cea9` | 20261011T165433Z | 4 | 4 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/0e03cea9aae0a475831fe9e5acb38051fabcf1cf/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T165433Z/MANIFEST.json) |
| `8ed0715f` | 20261011T165653Z | 10 | 10 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/8ed0715fea1c7230911392d67e81951381dbb1f4/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T165653Z/MANIFEST.json) |
| `a767057d` | 20261011T165740Z | 4 | 4 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/a767057da41265a67cec4aa03eee1e7db23ff7f1/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T165740Z/MANIFEST.json) |
| `b82d6c60` | 20261011T173425Z | 59 | 59 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/MANIFEST.json) |
| `db87a921` | 20261011T173805Z | 23 | 23 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/db87a9210496936cf6059d19e3f16df1eacb3c09/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173805Z/MANIFEST.json) |
| `dd75b82e` | 20261011T180707Z | 31 | 31 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/dd75b82e44a1fedc18a55b5a98d1e7887cb1b2ad/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T180707Z/MANIFEST.json) |
| `cda6a4f2` | 20261011T180904Z | 7 | 7 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/cda6a4f2ad80e1ff2a75e1acf9404bae4720928e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T180904Z/MANIFEST.json) |
| `3d9f446c` | 20261011T183158Z | 40 | 40 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/3d9f446cdba1932885dfb4c8381e0f1e4aff0f8d/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T183158Z/MANIFEST.json) |
| `7d2f844d` | 20261011T184010Z | 21 | 21 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/MANIFEST.json) |
| `667dd2f3` | 20261011T190127Z | 27 | 27 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/667dd2f34774138a66d955b2d32bce6ff86cd07f/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T190127Z/MANIFEST.json) |
| `d38b13cd` | 20261011T190819Z | 27 | 27 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/d38b13cd912e1623057f6530292cf75a434bbef7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T190819Z/MANIFEST.json) |
| `e0f8ed10` | 20261011T191358Z | 15 | 15 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/e0f8ed10cf6a6adee413ce84cdf9bea39374f16b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T191358Z/MANIFEST.json) |
| `d9ceb0de` | 20261011T193700Z | 34 | 34 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/d9ceb0de0e2de709f58716256ac85dfaeda08550/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T193700Z/MANIFEST.json) |
| `a39318e2` | 20261011T194039Z | 17 | 17 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/a39318e2fe0034ece9dd6d3b26b2fa29f7917289/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T194039Z/MANIFEST.json) |
| `d12ade81` | 20261011T200450Z | 37 | 37 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/d12ade81fd2254078f8cf13f2a7f58cc2ece012f/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200450Z/MANIFEST.json) |
| `ed262de1` | 20261011T200958Z | 19 | 19 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/ed262de1354b38df3f7c138981c37c647e83dfc7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200958Z/MANIFEST.json) |
| `9b23b803` | 20261011T202937Z | 107 | 107 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/9b23b8030e322e63c6a83d210be34ff2ca9ad53b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T202937Z/MANIFEST.json) |
| `04b9c086` | 20261011T203045Z | 4 | 4 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/04b9c08636e75b0844072db396983e004ff5c212/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203045Z/MANIFEST.json) |
| `16fdc3e1` | 20261011T203928Z | 94 | 94 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/MANIFEST.json) |
| `4467f53b` | 20261011T204040Z | 4 | 4 | [MANIFEST](https://github.com/ddd99-debug/single-far-field-root/blob/4467f53b5824cbb1741ac50027571a8f803705b4/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204040Z/MANIFEST.json) |

终场再加 d823 的 44 路径，回执再加 31cf 的 9 路径。MAIN_01 到 MAIN_21 的数学主线程笔记均可在这些分包实际 Git tree 中找到。对应所有目录树 SHA、文件计数、各事实正文/回执固定链接和 423 条机器可读来源核对，见本目录 SOURCE_INDEX。

## 8. 必须保留的表述范围

- 可以说“全部声明的公开数学正文在各固定分包有远端归档；本次路径、大小与清单来源核对全通过”，不说“所有本地临时文件都做了完整镜像”。
- 可以说“7 个新增事实均有实际原生 accepted/correct 回执”，不把它们升格为一般 N/X/CB/SC 的解决。
- 可以说“04:47 已实际停止，截止后再次读到 paused/down”，不声称本次审计直接检查了用户机器的当前实时状态。
- 664、423、7 各计不同对象；归档文件增加与数学目标接近程度没有线性关系。
- 工作分支实际为 `root/pharos-cb-stage04-20261011T164627Z`。本次没有修改 main、C064、canonical、PR91、其他项目或分叉，也未读取 C064 受保护正文。

