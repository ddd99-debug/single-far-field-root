# Pharos 全部结果阅读协议

## 1. 固定范围与原始来源

仓库：ddd99-debug/single-far-field-root。固定提交：

    4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f

快照：

    research/PHAROS_CONNECTED_FOCUS_20261022T024743Z/paused-20261023t163013z

使用该目录的完整 MANIFEST.json；它给出当前全部逻辑文件，每项可引用 baseline、handoff、旧暂停快照或当前快照的内容路径。不要只取当前增量目录，也不要把几个 browse 目录手工叠加后宣称齐全。

本轮阅读覆盖两个项目：

| 项目 | 逻辑文件 | 接受事实 | 终审文件 | 作者稿/证明附件 |
|---|---:|---:|---:|---:|
| cb-uniqueness-20261010t153933z（三维） | 32,548 | 78 | 101 | 7,172 |
| sff2d-connected（二维） | 5,084 | 32 | 35 | 647 |

总清单 38,161 项，另有共享/操作文件 529 项。终审文件数含副本；三维已审计为 87 个唯一 run，78 correct、9 wrong。二维唯一运行数由本轮实际解析，不照抄三维的去重规则结果。读完二维只形成关联/不可迁移说明，不派发二维研究。

优先读取暂停快照和最终 CONTROL/PROGRESS/checkpoint。BROWSE_STATS、LATEST 或 browse README 的 latest_main_report 可能仍指历史报告，不可据此把旧前沿当当前状态。最终 ALL_PHAROS_PAUSED 回执优先于历史 active 记录。

## 2. 恢复与原字节检查

优先使用本地已有恢复副本；历史定位路径是：

    /home/ddd/src/Pharos/runtime/ops/pause-upload-20261023T163013Z/restored-paused-20261023t163013z

此路径只是候选定位，须只读检查存在性及哈希；不能假定在每台设备上都存在。不得改动原 Pharos runtime 项目、private actor home、Goal、锁、缓存或进程。

若需要恢复，先读固定提交的 restore.py，再运行其真实参数形式：

    python restore.py <repository-root> <this-MANIFEST.json> <new-destination>

脚本必须指向完整固定提交的归档文件，目标为新目录。程序逐条核对 stored_sha256，按 encoding 解压，再核对逻辑 bytes 和 sha256。使用工具实际可访问的既有仓库/连接；不扫描凭据、不修改权限策略、不把只读归档恢复成可运行旧 Goal。

MANIFEST.json 已知 Git blob 为 786759b5e103c2df3bea75435c02ad4543403053，大小 35,464,185 字节。restore.py blob 为 47bfd1e2e559a265c0a65e2c9d19199134a231c2。这些是 Git blob 标识，不冒充 SHA-256。SHA-256 从实际原字节计算。

清单字段至少包括 logical_path、repository_path、stored_sha256、encoding、bytes、sha256。路径必须验证位于相应仓库/恢复根内。程序解析大清单，按条流式处理，禁止把 35 MB 清单全量显示给模型。

公开归档有四个脱敏文件；使用归档声明的已上传字节及相应哈希。不得声称看过未公开原件，也不得为“全部结果”而访问私有凭据或 actor 私有记忆。

## 3. 必须完整阅读的内容

逐项分类所有逻辑文件，不限于 proof-drafts 文件夹：

1. 两项目的原题、有效用户方向、当前范围、事实图、全部接受 statement/proof/dependencies 和真实核验终态。
2. 所有拒绝原稿、修订版本、审查缺口、作者回复与实际再次返回。先前 wrong 不能被后来的同题 correct 遮蔽。
3. 全部未审、未完成、中断候选及证明附件，包括暂停时最后 R39、R7、deep R9/R10/N64 等，准确保留 AUTHOR 状态。
4. 全部 main/worker 数学报告、交接、checkpoint、CONTROL/PROGRESS 中的独有数学论断和作用域。
5. 承重计算源码、数值证书、运行结果及重现说明；历史运行不因本轮阅读而冒称复算。本轮新结论真正依赖的计算须完成必要重现或如实保留条件。
6. 归档纳入的 Rethlas 历史、文献输入与具体证明依赖；使用时读原限定结论，不能只沿引用链取得摘要。
7. 大型公开日志中不见于其他结果文件的 statement/proof、独有数学推导和审查返回。程序先完整解析、定位这些块，再实际阅读；文件名像 log 不是免读理由。

纯心跳、无数学内容的重复调度元数据、二进制缓存等可以记为 NON_MATH。必须给分类理由；无法判断的文件记 NEEDS_CLASSIFICATION，不得静默排除。公开模型输出仅提取任务所需的数学结果与审查证据，不要求获取任何未公开内部推理或私有 actor 记忆。

## 4. 节约成本但不缩减数学覆盖

- 相同逻辑 SHA-256 的字节副本归到一个 canonical_content_id，完整阅读一次，所有原路径仍保留映射。
- 非相同字节不能仅凭标题相同或“已被取代”跳过；旧稿的独有假设、错误和反检验都要读。
- 可以复用本地此前真实完整阅读同一字节的可核对回执，标注实际读者、时间和记录来源。下载回执、哈希扫描、文件抓取记录、别人写的摘要不能充当完整阅读回执。
- 每份长文本按连续区间分批，记录全文件行/字节覆盖和 EOF；截断输出必须续读，不能计 FULL_READ。
- 可以让不同读取角色分担不重叠的文件集，但并发角色总数仍不超过三。主协调必须完整阅读本轮承重依赖，以及读者对全部其余数学文件的逐件摘要；不得说自己亲读了由其他角色读取的文件。
- 一份文档的摘要至少包含：问题/声明、假设与量词、主要机制、关键依赖、准确证据等级、第一缺口/错误、对本轮的可用性。空模板或标题复制不算阅读。
- 不要求为全部历史接受事实重新发起 native 核验，也不自动重跑全部历史昂贵实验；全量理解与全量重新证明是两个不同任务。
- 读取并发批次在有限清单内排程，完成后关停读取角色；不要建立持续产生新文档的阅读 Goal。

## 5. 必交阅读证据

READ_MANIFEST.jsonl：每一逻辑文件一行，至少含固定 ref、logical/repository path、字节/哈希、项目、分类、canonical_content_id、状态、实际读取/排除依据。

READ_RECEIPTS.jsonl：每个唯一数学内容一条最终回执，记录实际读者、完整覆盖、EOF、摘要路径和证据等级。分批回执可另存；最终回执须能回溯全部批次。

CLAIM_STATUS_MAP.csv：至少包含 claim_id、维数、原始声明路径、完整 proof、依赖、frozen_hash、native_run/verdict、接受范围、当前可用范围。一个 run 的副本不重复记独立证据；favorable advice 不等于 native correct。

REJECTED_AND_UNFINISHED_MAP.md：逐项保留拒绝、修复、未审和中断；按机制汇总，附逐文件索引，不能仅列最新三项。

CROSS_DIMENSION_TRANSFER_MAP.md：二维结果有哪些可在三维使用、哪些因维数/核/拓扑/源空间而不能迁移。每项可迁移结论写清另需证明的桥接；不启动二维研究。

FULL_READ_COMPLETION.md：清单总数和分类总数相等、数学唯一内容总数、完整读完数、复用回执数、hash 去重数、非数学排除数、UNREAD/MISSING/TRUNCATED 数、所有异常。必须分清本轮实际全读与引用已有实际全读。

## 6. 阅读门槛与暂停出口

只有唯一数学内容全部有合格 FULL_READ 或可核对的同字节历史全读回执，所有当前承重依赖由本轮主协调亲读完，才能通过 FULL_READ_COMPLETE 并进入 W1。

如真实访问、容量或执行能力阻止完整阅读，完成能做的清点，列出精确缺项和已读范围，以 READ_INCOMPLETE / CHECKPOINT 收束；不能假称完成、绕过限制或把研究推进当作缺失阅读的替代。原 Pharos/二维/旧 Rethlas Goal 始终保持原暂停状态。
