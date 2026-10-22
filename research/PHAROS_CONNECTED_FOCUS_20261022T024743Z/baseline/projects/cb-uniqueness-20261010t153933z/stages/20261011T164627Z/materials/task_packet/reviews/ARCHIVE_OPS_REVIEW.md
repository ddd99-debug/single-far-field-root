# 终场归档覆盖、原生接受与 Pharos 运行机制复核

复核对象：2026-10-11 的 PHAROS_CB_FOUNDATIONS_CONTINUATION_03 / 20261011T061631Z。只做 GitHub GET、已取得源的内容阅读和本地报告写入；未启动、恢复、暂停或重配任何用户本地 Pharos 进程或自动化。审计日期按用户北京时间 2026-10-11 23:46 后的请求。远端当前 author 分支 head 仍为 d2856b5ea44bbe1d47db34970c9153eadb48f525。

## 1. 直接结论

本轮九项原生接受事实及 MAIN_01–MAIN_32 的连续主要推导均在 GitHub 可定位。用户的最后输出是终场摘要，最后一个时间目录是终场增量包；完整一轮要沿全轮分包索引阅读。没有证据说九项中的某一项只保存在本地。

本次实际读到原 Goal 暂停、项目自有进程归零、自动任务暂停及原截止后复查的归档证据。它们支持本轮已按期停止；这不是现在重新连到用户电脑的实时观测。

以后可以用一个任务表作为方便的调度入口，但应当把“本轮问题与边界”“真正的 Pharos 持续 Goal”和“每 30 分钟打开控制对话的外部自动任务”分清。填写间隔不会自行等价于持续研究八小时，更不会自动提供准确停机保证。

## 2. 整轮归档覆盖

[全轮分包登记](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/PUBLISHED_SNAPSHOTS.json)列出终场之前 31 个时间包，总计 697 路径。本次逐个读取了这 31 个 PUBLISHED_MANIFEST.json，数组格式的最后一份也正确计入；635 个普通条目加各包两份自排除清单，合计 697。

随后读取 df89 的本阶段 Git 子树 b8a4e5f7cbce22a97805262e6cd37d9fe3e95738（recursive，truncated=false）：实际 774 个 blob，9,944,514 字节；其中 31 个既有目录各自的实际路径数都与登记一致，最后 142221Z 目录恰为 77 路径。df89 的阶段目录共 32 个时间目录。

再读取 d285 的阶段目录：33 个时间目录，原先 32 个目录的 Git tree SHA 全部不变，仅新增 142510Z 的九路径回执目录。因此这条最终分支当前本阶段归档总数为 **783 路径 = 697 + 77 + 9**。数字包含正文的版本、副本、日志、回执、清单，不能当作数学结果数。

来源：[终场清单](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/PUBLISHED_MANIFEST.json)；[终场回读索引](https://github.com/ddd99-debug/single-far-field-root/blob/d2856b5ea44bbe1d47db34970c9153eadb48f525/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142510Z/READBACK_INDEX.md)；GitHub Contents API 的本阶段目录、Git Trees API 的上述完整子树。本次子任务没有重新下载并逐字节核对全部 697 个历史文件；原作者的每包回读声明与本次目录/清单覆盖核查是两种不同证据。root 正在另行逐路径重读终场包。

覆盖判断的边界：SOURCE_FREEZE.json 是已挑选交付源的映射，不是对用户整个本地 stage、所有临时草稿、全部计算缓存和共享记录的全盘清单。最初 CONTINUATION_HANDOFF.md 曾安排 whole-STAGE 最终归档，后来实际交付采用连续增量包；计划中的裸 stage 目录没有出现在该阶段的 32/33 个时间目录中。故不能宣称本地工作区已完全镜像。当前可以确认的是：九项接受正文与回执可定位、全部编号主线程笔记有归档路径、终场 N15/N16 与 X16 recovery 的主要文本及停止证据齐全。建议新提示包提供统一数学导航并引用现有正文；不需要为整理索引重开研究。

第一份 072822Z 包的数学快照本身较早，但另有明确命名 post_snapshot_acceptance/9186596065d1c965 的后加入接受材料。其目录时间不是该接受发生的时间，不能以 15:28 的旧“零新增”覆盖 15:49 的真实接受。

## 3. 15 = 6 + 9 的精确身份

[终场事实图索引](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/ACTUAL_FACT_INDEX.json)给出 15 项总数、每项 graph SHA-256 和六项基线。基线 IDs 为：

- 2abf707933a28273
- 4438cebb4584682f
- 9f9202935386ed39
- b94bf5a4f5a56f58
- e134fee5ad2d6fa8
- f240adcc527d81d1

下表九项，本次均实际 GET 到 accepted:true / isError:false 的原生响应。原生 correct 及完整绑定记录按下面固定链接审阅；这不是本审计新增了一次数学独立重建。

| 本轮 fact_id | 准确用途 | 固定正文与回执 | 仍保留的范围 |
|---|---|---|---|
| 9186596065d1c965 | X：五阶壁耦合与条件紧扰动障碍 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/e5d27592265eafc335f7ef8bd4f23740dc52fa4a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T072822Z/post_snapshot_acceptance/9186596065d1c965/READBACK_STATEMENT_v1.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/e5d27592265eafc335f7ef8bd4f23740dc52fa4a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T072822Z/post_snapshot_acceptance/9186596065d1c965/READBACK_PROOF_v1.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/e5d27592265eafc335f7ef8bd4f23740dc52fa4a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T072822Z/post_snapshot_acceptance/9186596065d1c965/RAW_ACCEPTED_RECEIPT_v1.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/e5d27592265eafc335f7ef8bd4f23740dc52fa4a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T072822Z/post_snapshot_acceptance/9186596065d1c965/ACCEPTANCE_BINDING_v1.json) | 局部形式 jets；不含完整 jets 无限族的存在、实际 germs 收敛或一般 X。 |
| ccec61f8b1a236b2 | N：实际实边界控制、伴随、值域闭包及刚性核 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/ACCEPTED_STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/ACCEPTED_PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/receipts/NATIVE_ACCEPTED_RECEIPT.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/DEPENDENCIES.md) | 非辐射伴随核维数界及完整壳模保留；未证明所有伴随模非辐射或原对不存在。 |
| c3b12ad171482057 | X：完整形式种子、共振核及 Gevrey 一阶上界 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/1b47e0f9f1d60c11462a0be9aac1cfcd5ad2d609/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T093045Z/ACCEPTED_STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/1b47e0f9f1d60c11462a0be9aac1cfcd5ad2d609/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T093045Z/ACCEPTED_PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/1b47e0f9f1d60c11462a0be9aac1cfcd5ad2d609/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T093045Z/receipts/NATIVE_ACCEPTED_RECEIPT.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/1b47e0f9f1d60c11462a0be9aac1cfcd5ad2d609/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T093045Z/audit/OPERATOR_ACCEPTANCE_BINDING.json) | 明确四、五阶精确壁模型与严格斜率锥；形式完备不等于解析收敛。 |
| f86e3c9327b099ee | X：指定任意输入补空间逆的解析性障碍 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/cf9c27508b8e8236f977c0f1f753890c2f8390e3/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T100417Z/accepted_f86/ACCEPTED_STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/cf9c27508b8e8236f977c0f1f753890c2f8390e3/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T100417Z/accepted_f86/ACCEPTED_PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/cf9c27508b8e8236f977c0f1f753890c2f8390e3/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T100417Z/accepted_f86/NATIVE_RECEIPT_v1.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/cf9c27508b8e8236f977c0f1f753890c2f8390e3/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T100417Z/accepted_f86/OPERATOR_ACCEPTANCE_BINDING.json) | 否定指定逆对任意解析零壁输入的保持性；不否定相容种子、其他逆或唯一性，不是物理反例。 |
| 9777c4cd61c4e2fd | N：实际源提升、全解析除余测试及真支撑辐射 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/71d058ca37e25d5b9199b7b00ba65103b518f562/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T103839Z/accepted_9777/ACCEPTED_STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/71d058ca37e25d5b9199b7b00ba65103b518f562/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T103839Z/accepted_9777/ACCEPTED_PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/71d058ca37e25d5b9199b7b00ba65103b518f562/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T103839Z/accepted_9777/NATIVE_RECEIPT_v1.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/71d058ca37e25d5b9199b7b00ba65103b518f562/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T103839Z/accepted_9777/OPERATOR_ACCEPTANCE_BINDING.json) | 保留 H0 与全 L² ker A 差别；准确提升判据未证明实际相位源自动满足它。 |
| 0432438feecbf0d8 | N：实际规则除子源层与带符号能量测试限制 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_0432/ACCEPTED_STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_0432/ACCEPTED_PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_0432/NATIVE_RECEIPT.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_0432/OPERATOR_BINDING.json) | 规则实除子局部假设；能量恒等式两端重复同一源二次型，未推出除余矩消失。 |
| acf7acdfa8c9fb8b | X：Goursat 形式/解析合成与条件弧提升 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_acf7/ACCEPTED_STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_acf7/ACCEPTED_PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_acf7/NATIVE_RECEIPT.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/42efba6d76351968d8ee374e3c25788d4bc20903/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T124001Z/accepted_acf7/OPERATOR_BINDING.json) | 完整 PDE 与壁条件保留；原始弧估计、规范种子统一半径及一般光滑 X 仍未推出。 |
| e1a550f65eb9c368 | N：临界源/流量局部包与分量相位周期必要条件 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/5fa422efb341c06d049e63253d09e8ac87e8a8d4/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T133751Z/accepted_e1a550/STATEMENT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/5fa422efb341c06d049e63253d09e8ac87e8a8d4/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T133751Z/accepted_e1a550/PROOF.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/5fa422efb341c06d049e63253d09e8ac87e8a8d4/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T133751Z/accepted_e1a550/FACT_SUBMIT_RESPONSE_NATIVE.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/5fa422efb341c06d049e63253d09e8ac87e8a8d4/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T133751Z/accepted_e1a550/ROOT_FULL_BINDING.json) | 每个非零连通分量必须有非零相位周期；固定环路线性化本身没有新除余约束；不含 MAIN28/N14。 |
| 652aba28e912217b | X：第一壁、完整相容残差与 Schur 条件的综合局部包 | [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/dc670f04551d3a34061fc29dc75bbb7d9c80c483/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T140444Z/accepted_652aba/ACTUAL_NATIVE_FACT.md) · [证明](https://github.com/ddd99-debug/single-far-field-root/blob/dc670f04551d3a34061fc29dc75bbb7d9c80c483/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T140444Z/accepted_652aba/ACTUAL_NATIVE_FACT.md) · [原生回执](https://github.com/ddd99-debug/single-far-field-root/blob/dc670f04551d3a34061fc29dc75bbb7d9c80c483/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T140444Z/X16/FACT_SUBMIT_RESPONSE_NATIVE.json) · [绑定/依赖](https://github.com/ddd99-debug/single-far-field-root/blob/dc670f04551d3a34061fc29dc75bbb7d9c80c483/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T140444Z/accepted_652aba/ROOT_FULL_BINDING.json) | 完整冻结局部定理被接受；统一带符号规范列界及冻结后参数/GH/对数变换未验收。 |

新图的最后一项是 652aba28e912217b。N16 的审查日志不是第十项：没有 terminal response、verification.json 或新 fact_id。超时中断不能写成数学错误，也不能写成已经接受。

### 原生序列化差异须忠实表述

远端归档文件的逐字节回读，和“作者提交字符串原封不动进入事实图”，不应混为一谈。多份真实绑定记录公开了仅终端 LF 的规范化：c3b 与 9777 各去一字节，f86 和 acf7 各去两字节，e1a 与 652 各去一字节；918 的绑定也明确记录其字段终端换行差异。0432 记录提交字段完全相等。它们的完整数学内容一致，规范化被公开记录；不能笼统说九项原生字段全部与提交逐字节相等。优先把接受范围绑定到实际 fact_get/ACTUAL_NATIVE_FACT，保留原提交供追溯。

ccec 的旧引用更正也已公开：CWGLS 的迹/弱法向迹是 Appendix A.3，非原作者误写的 A.4；正文没有被静默改写。这是已登记引用位置更正，不是撤销接受。

## 4. 停止证据与任务卡片

| 事件（北京时间） | 实证 | 可下的结论 |
|---|---|---|
| 22:18:06 | [原生暂停前/返回/后回读](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/native-goal-pause.json) | 同一主线程的 Goal 从 active 变 paused；objective、tokenBudget、createdAt 未变 |
| 22:18:25 | [停机后 Goal get](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/native-goal-post-stop.json)、[完整状态](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/FINAL_VERIFIED_STATE.json) | 原项目进程归零；main、workers、verify、monitor 停止；index 未配置 |
| 22:20:16 | [自动任务 PAUSED 回执](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/AUTOMATION_PAUSE_RECEIPT.json)、[配置回读](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/AUTOMATION_POST_PAUSE.json) | id=pharos 的外部 heartbeat 已实际暂停，原名称/提示词/30 分钟规则和目标 thread 均保留 |
| 22:25:07–10 | [原截止后进程检查](https://github.com/ddd99-debug/single-far-field-root/blob/d2856b5ea44bbe1d47db34970c9153eadb48f525/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142510Z/AFTER_ABSOLUTE_STOP_PROCESS_CHECK.json)、[最终闭合状态](https://github.com/ddd99-debug/single-far-field-root/blob/d2856b5ea44bbe1d47db34970c9153eadb48f525/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142510Z/FINAL_CLOSURE_CONFIRMED.json) | 原绝对截止 22:21:05 后仍 paused，零自有进程，15 个图正文未变 |

Goal 精确 UUID 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf 由 [同线程只读 UUID 对照](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/FINAL_NATIVE_GOAL_IDENTITY.json)补证；API 直接返回的主体是线程对应 Goal，并不暴露 UUID，报告没有把两者伪装为同一个 API 字段。用户云端提供方取消状态仍 UNKNOWN。

用户看到的“Pharos 本轮唯一性研究复核、推进与到点收尾，每 30 分钟打开”与被保存的自动任务名称、rrule 和目标对话一致。这里每 30 分钟描述的是其配置规则，单独这行字不证明它仍 ACTIVE；实际保存的 status 是 PAUSED。

旧自动任务提示词明确绑定已关闭的 20261011T061631Z 阶段，并写着到原绝对截止停机、收尾后暂停自身、不恢复已经关闭的研究。因此现在只将该任务卡片重新启用而不换成新的授权阶段，会得到相互冲突的指令。新的阶段应保留历史和原项目，但给出自己的 T0/T_stop 和本次任务版本；这次复核没有执行启动。

## 5. Pharos 以后怎样用

本次 GET Pharos 当前 main commit 仍是 aa0b72e4a7211311a3156ef7d993cd3be9f57445，与此前读取版本一致。官方 [Operating guide](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/docs/operating-guide.md)、[Operations](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/docs/operations.md)、[Main contract](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/contracts/main_agent.md)支持下述区分。

| 入口/状态 | 实际职能 | 用户应放什么 |
|---|---|---|
| 仓库根 ops 对话 | 建项目、启停服务和 main、检查真实状态 | 项目、固定任务链接、本次授权时段、资源限制、保存目的地 |
| 项目 main + persistent Goal | 连续组织研究、综合结果、给 worker 具体工作 | 核心目标、研究方向和修改；同一原 Goal 可继承研究历史 |
| worker 的 TASK/assignment | 一段具体证明或探索任务 | 由 main 根据路线拆分，不需要用户每轮手填 |
| 外部每 30 分钟任务 | 定时打开目标控制对话，检查/协调同一阶段 | 固定 TASK 链接、真实状态入口、单阶段的幂等控制与到点收尾 |
| pharos chat | 讨论 | 讨论形成的决定需要明确交给 main，官方未承诺自动变成研究指令 |

主线程 contract 的连续性机制是 persistent Goal。三十分钟内部 control beat 是必须履行的策略复查，四小时还有宏观路线审查；有可做工作或 worker 返回时应马上推进，三十分钟只是保底节拍，不必等到下一次定时任务才思考或派工。一条回复结束、worker 一轮完成和 UI 暂时安静，都不表示 Goal 暂停。

外部自动任务与主线程内部 control beat 不是同一调度器。用户目前部署两者都有；不需要再叠加第二个每 30 分钟数学管理器。外部控制应检查原 main 的实际进展、必要时把新指导送达同一 main，并完成出错恢复和到点收尾，不能按每次触发重新创建项目/main/Goal、重复派同一任务或重新计算一轮八小时。

### 建议的一次性配置内容

每个新阶段只需一份 TASK.md（固定 Git commit），再以短任务卡片引用它。TASK 清楚写出：

1. 问题与沿用基础：继续 CB 时沿用原项目、原 Goal、15 个准确范围事实及旧历史；换不同数学问题才建立相应新项目。
2. 本次唯一具体研究终点：第一未证明箭头、希望交付的陈述/证明或可验证的局部进展；不能只写“证明整个猜想直到成功”。
3. 运行时间：明确一次开始及绝对结束时间，时区为 Asia/Shanghai。故障恢复和定时触发不得重置；把“每 30 分钟检查”和“本轮运行多久”写成两项。
4. 并行及实际验收规则：原有模型/账户/预算偏好、同时 actor 上限及一个 fact_submit；新完整候选才提交，接受事实直接继承。
5. 交付：每个实质报告前 GitHub 独立分支的新目录冻结正文、状态、依赖和校验清单，再按固定 commit 回读；没有新数学时小状态增量引用旧正文。
6. 停止：设置独立的本地绝对期限保障，提前留收尾时间；到点先暂停 Goal、停止本轮自有研究并关闭本轮外部自动任务，再继续必要归档。不能依赖下一个三十分钟 tick 才发现过期。

用户授权开始后，ops 应实际加载固定 TASK、建立新阶段状态记录、启动/恢复一次原项目，给出“目标、开始、结束、项目/main/Goal 身份、任务 commit、真实活动状态”的简短启动回执。之后用户只在要改变方向、预算、截止或停止时介入；不必每半小时再说一次“继续”。

针对本次后续，建议单独设计新的四小时有界阶段，只制定，不在本审计中启动。实际开始时一次性保存新的 T0 和 T_stop=T0+4h，不能复用已过期的 2026-10-11 22:21 截止。由用户粘贴明确执行指令后，ops 才按该新阶段恢复同一项目/main/Goal并更新旧外部任务的阶段绑定；每三十分钟重播不得再次产生 T0。成熟的 N16 文本如需验收，应在有充足时间的早段进行；作者轮次的时间要包含原生验证等待，近截止不以极短轮次启动完整长稿审查，也不靠延长硬期限补救。

精确任务入口见官方 [CLI and tools](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/docs/cli-and-tools.md)：仓库根的 `pharos assign <project>/<worker> --file <task.md>` 是 worker 任务分配；它与应用任务表中每三十分钟打开某个对话的 heartbeat 不是同一个对象。

完整停止要指明原项目并保持停止。官方 pharos stop 只停止 workers；仅暂停外部任务也不保证仍活动的 main 已暂停。由 ops 对指定项目完成 Goal、main、workers、helper/verify/monitor 等范围内停止并回读，保护其他项目即可。不要给用户虚构 pharos goal 或 pharos main stop 命令。

## 6. 本次评价的证据边界与整理建议

本审计是归档、接受身份与运行机制审计，未对所有九篇数学证明做第三次独立重建；数学正确性评估由 root 与 N/X 专项阅读合并。不能把 783 文件、9 项中间原生事实或 8 小时运行转成百分比完成度。

历史可靠基础应继续使用，修订条款和准确假设必须随依赖带入。已取得的 1,743 条历史源是获取清单，不是 1,743 篇全新逐行重证；这点原 main 的最后 BASELINE_USE 已明确。C064 和保护区域保持用户指定限制。

最有用的整理是新增一个有固定 commit 的全轮数学索引：按 N/X 与已接受/未验收分别列出上述九事实、32 篇主线笔记、关键 worker 正文、第一处缺口和合法全局消费者；用链接引用原包，不重复大批归档。终场目录内 RESULT 是准确当前状态，main_live_at_stop 的历史零计数和早期 ACTIVE 段落须按日期读，不能覆盖终场。旧 623a8c8d 提示并未出现在最终自动任务配置或本次搜读 handoff 的补充记录中；不据此推断用户本地实际读过该提示，新的路线要以已交付研究事实为准。

## 附录：31 个前置分包与实际路径数

| 顺序 | 固定提交 | 时间目录后缀（UTC） | 实际/登记路径数 |
|---|---|---|---:|
| 1 | [e5d27592](https://github.com/ddd99-debug/single-far-field-root/commit/e5d27592265eafc335f7ef8bd4f23740dc52fa4a) | 20261011T072822Z | 39 |
| 2 | [7c58963a](https://github.com/ddd99-debug/single-far-field-root/commit/7c58963a56e91b44a0ff6744616713e42908a60a) | 20261011T081800Z | 22 |
| 3 | [0d7544b4](https://github.com/ddd99-debug/single-far-field-root/commit/0d7544b4beeba543eea292bae602392ab37bdf4e) | 20261011T083439Z | 40 |
| 4 | [48d48cb3](https://github.com/ddd99-debug/single-far-field-root/commit/48d48cb3d6e9a4fe680993d0b9c90ebb092b8d4e) | 20261011T083558Z | 4 |
| 5 | [1bbab43f](https://github.com/ddd99-debug/single-far-field-root/commit/1bbab43fdde5399998db2e784903b730a7a69aa9) | 20261011T083901Z | 11 |
| 6 | [e9f32cbf](https://github.com/ddd99-debug/single-far-field-root/commit/e9f32cbfe55e5e8e3f2077b45aed4019c4363c53) | 20261011T083942Z | 4 |
| 7 | [a5455d3b](https://github.com/ddd99-debug/single-far-field-root/commit/a5455d3b7b70b31500bef3c819b1572ad672e795) | 20261011T091824Z | 29 |
| 8 | [7d8d9849](https://github.com/ddd99-debug/single-far-field-root/commit/7d8d9849d94a6e052485e4f05f2caa30abf8854f) | 20261011T092121Z | 17 |
| 9 | [cc7c1c69](https://github.com/ddd99-debug/single-far-field-root/commit/cc7c1c6967b51ea9ef775f69c5c4b10c27365d8e) | 20261011T092249Z | 7 |
| 10 | [1b47e0f9](https://github.com/ddd99-debug/single-far-field-root/commit/1b47e0f9f1d60c11462a0be9aac1cfcd5ad2d609) | 20261011T093045Z | 26 |
| 11 | [b1843c68](https://github.com/ddd99-debug/single-far-field-root/commit/b1843c68c117097230dad054abedf91c39ef4846) | 20261011T093159Z | 7 |
| 12 | [cf9c2750](https://github.com/ddd99-debug/single-far-field-root/commit/cf9c27508b8e8236f977c0f1f753890c2f8390e3) | 20261011T100417Z | 51 |
| 13 | [284574df](https://github.com/ddd99-debug/single-far-field-root/commit/284574df4c90c0e1dc2353ecec99b0cdb98d0a5c) | 20261011T100644Z | 8 |
| 14 | [71d058ca](https://github.com/ddd99-debug/single-far-field-root/commit/71d058ca37e25d5b9199b7b00ba65103b518f562) | 20261011T103839Z | 52 |
| 15 | [4b12c4ad](https://github.com/ddd99-debug/single-far-field-root/commit/4b12c4adf66ca6c3fbc84bf32beb3ffb4f90124a) | 20261011T104912Z | 23 |
| 16 | [a29b2cb1](https://github.com/ddd99-debug/single-far-field-root/commit/a29b2cb1891224e0203bac6787340f2e437c0a6b) | 20261011T105022Z | 4 |
| 17 | [258ab7f5](https://github.com/ddd99-debug/single-far-field-root/commit/258ab7f50d813501eefeb24b6810a68ab6cf5ecb) | 20261011T105953Z | 15 |
| 18 | [05129f45](https://github.com/ddd99-debug/single-far-field-root/commit/05129f45d8913621f1da3c64af85d6fe3df45dfd) | 20261011T110124Z | 4 |
| 19 | [b322e5f4](https://github.com/ddd99-debug/single-far-field-root/commit/b322e5f42f0f57d207f28d08be1c7dc11ff70f21) | 20261011T113457Z | 42 |
| 20 | [8c963010](https://github.com/ddd99-debug/single-far-field-root/commit/8c9630103e0b7848afa04d137a05a58fb0c5e55a) | 20261011T113646Z | 4 |
| 21 | [8ccd9b60](https://github.com/ddd99-debug/single-far-field-root/commit/8ccd9b60d9fd8f3db39113a650f7b3b577306817) | 20261011T120900Z | 52 |
| 22 | [941ae008](https://github.com/ddd99-debug/single-far-field-root/commit/941ae00888dc2a74a8fa0d6e858d81fdaabb1557) | 20261011T121110Z | 8 |
| 23 | [42efba6d](https://github.com/ddd99-debug/single-far-field-root/commit/42efba6d76351968d8ee374e3c25788d4bc20903) | 20261011T124001Z | 54 |
| 24 | [fb35acb2](https://github.com/ddd99-debug/single-far-field-root/commit/fb35acb25449ccfdb7c5369f57ce029d520a739c) | 20261011T124538Z | 7 |
| 25 | [32c96eaf](https://github.com/ddd99-debug/single-far-field-root/commit/32c96eaf8ca61d515d6464316e2d95735f5f7b00) | 20261011T130716Z | 34 |
| 26 | [950e5bb5](https://github.com/ddd99-debug/single-far-field-root/commit/950e5bb5fbe5a0cd3aafe046b90adb63e9df76f8) | 20261011T131307Z | 14 |
| 27 | [5fa422ef](https://github.com/ddd99-debug/single-far-field-root/commit/5fa422efb341c06d049e63253d09e8ac87e8a8d4) | 20261011T133751Z | 49 |
| 28 | [c6654a16](https://github.com/ddd99-debug/single-far-field-root/commit/c6654a160aae8ac6bc6a545bc186c1a930632f80) | 20261011T134324Z | 24 |
| 29 | [163e7a46](https://github.com/ddd99-debug/single-far-field-root/commit/163e7a46460bbe7f172598c6af965fa2c7b95342) | 20261011T134455Z | 5 |
| 30 | [dc670f04](https://github.com/ddd99-debug/single-far-field-root/commit/dc670f04551d3a34061fc29dc75bbb7d9c80c483) | 20261011T140444Z | 36 |
| 31 | [5fd1eb68](https://github.com/ddd99-debug/single-far-field-root/commit/5fd1eb68fe4dae0b97a60980c43f776b43524325) | 20261011T140647Z | 5 |

再加 df89 的 142221Z 终场 77 和 d285 的 142510Z 回执 9，得到当前完整本阶段 33 个时间目录、783 路径。重复或旧措辞不作第二次数学计数。

