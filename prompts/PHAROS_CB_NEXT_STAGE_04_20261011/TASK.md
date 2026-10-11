# PHAROS_CB_NEXT_STAGE_04 — 新的四小时有限阶段任务

本文是可执行任务规格。仅在用户明确要求“开始/执行本 TASK”的本地对话中启动；被引用、预览、上传或定时卡片展示不构成一次新启动。

## 0. 目标与阶段边界

继续原固定系数一的单平面波、完整复远场、完整物理响应下的一般 CB 唯一性证明，N/X/CB/SC 均沿用原问题定义。不得重开目标反例构造，不得通过缩小原问题暗称一般解决。辅助方法的反面诊断可以用于排除错误引理，但不是构造目标物理反例任务。

本阶段默认四小时。用户明确执行后，以真实时钟记录一次 T0、T_stop=T0+4h（UTC 与 Asia/Shanghai 同时记录）。不同于已结束的第三阶段；旧 2026-10-11 22:21 截止不复用。不得通过改 Goal/tokenBudget/时钟或自动重启隐性增加可用预算，实际账户/模型/预算继续依用户既有配置；若额度不足，保存真实状态。

本 TASK 不改 PROBLEM.md。沿用已有数学项目 cb-uniqueness-20261010t153933z，以及可实际确认的原 main/Goal，继承历史而不建立重复研究 main。已归档 main 为 01a1267c-131b-7d33-9e53-147512812cca，Goal UUID 为 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf；以当前原生状态和项目身份交叉核实，不用修改数据库伪造状态。当前若已有另一个用户授权阶段活动，不覆盖它；将本任务作为待合并新指导交给既有 main，报告时间冲突。

## 1. 先读这些固定文件

1. 本目录 REVIEW.md、NEXT_STAGE_PLAN.md、HISTORY_AND_COVERAGE.md、SOURCE_INDEX.json，随后读与自己任务相关的 reviews/N_REVIEW.md 或 reviews/X_REVIEW.md。此包评估/新推导是研究建议，不是 Pharos fact。
2. 终场固定提交 df89ead2b4db2e65b0b0e6868be0164af5a1c913 下：
   research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/
   的 RESULT.md、ACTUAL_FACT_INDEX.json、BASELINE_USE.md、math-main/MAIN_32_FINAL_SOURCE_AND_RESIDUAL_INTERFACE.md、stop/CONTINUATION_HANDOFF.md、stop/FINAL_VERIFIED_STATE.json。
3. N worker 完整读 N16/STATEMENT.md、N16/PROOF.md、N16/CALL_STATE.json、N15/PHYSICAL_WALL_TRACE_AUDIT.md 及 math-main/OPERATOR_1352_OUTER_WALL_FLUX_ADDENDUM.md；按需要读 0432、e1a、9777、ccec 的实际接受正文。
4. X worker 完整读 dc670f04551d3a34061fc29dc75bbb7d9c80c483 下
   research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T140444Z/accepted_652aba/ACTUAL_NATIVE_FACT.md；
   再读 df89 终场 X16_RECOVERY/POST_FREEZE_LOGARITHMIC_RECOVERY_AUDIT.md；
   按依赖读取 c3b12ad 与 acf7。特别保留(21)、Part D0、Parts F–H、完整源与恢复算子。
5. 旧基础导航固定 cb3d24a12ba770941f11dcb6dbf1c13a84d0815f 下
   prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/FOUNDATIONS.md、COVERAGE.md 及相关 history/catalog 原文链接。只对本任务实际承重的依赖读原证明/修订，不重跑整个库。C064 保护不读改；main、canonical/control、PR91 与其他分叉保持既有保护。
6. 旧 623a8c8dccc4ffbae11175bb821e6c28096a00e1 提示不假定已送达，若使用其 MAIN16/共同轴消费者，明确读固定原文；它不是本轮新事实。

当前十五项事实按实际 fact_get 回读身份、正文与撤销状态。六旧九新 ID 见 SOURCE_INDEX。已存在且适用的接受事实直接复用，不因本次启动统一重审；旧仓库结论按准确历史身份引用。新依赖若原生规则需要验证，正常提交。原生接受、作者推导、条件性消费者、辅助计算分别标明。

## 2. main 直接做数学并协调

main 负责固定原对反证链和一般几何范围；给 N、X 不重复的具体任务，保持持续主动研究，在有进展时立即处理，不等待 30 分钟 tick。依安装的 Pharos 能力启动可追踪 actor，保留现有资源/模型设置；同时最多四个 Pharos 模型 actor，包括 main、worker、helper、正在验证及等待的作者（依现行真实计数）。同时最多一个 inflight fact_submit。机器可用槽位不能自动扩大用户授权上限；在这个上限内做 N/X 与一个验证队列，不多层自动重复派工。

研究优先级：

A. X 首选 NEXT_STAGE_PLAN 的联合角向/横向解析变换。先独立核查 Bσ、u/v 与共轭方向、固定半径损失，再研究完整带符号列的全阶可迭代估计。原 Schur 原变量全间隔二次行界已被接受事实否定，不重开。

B. X 备线为完整非交换 log，或直接排除实际解析核中的坏特征。保留全部 PDE、J、非共振特征、旧源、后继共振与恢复 S。首个间隔的 O(q) 消去、有限计算、形式 log 或紧嵌入都不能当完整(21)。

C. N 首 60–90 分钟优先寻找“原对⇒P、新物理估计⇒非P”的固定原对消费者，详见计划。没有这一反证端，不优先追全 H0 分类或全内壁穷尽。内部源核、外壁可除矩和全壳极限是不同问题，且即便全部成立也不能自动排除孤立原对。保留刚体/全壳模；H0 是否等于整个 L² 核仍未证明。

D. N16 冻结整稿适合一次早段原生验收。原次因硬超时中断，无终局回执，不是数学 rejection。先处理旧日志中实际问题，为完整候选留出足够作者/验证时间；不要拆事实数量，不为等待延长绝对期限。

E. main 对照 C044/C055/C096、C006/C081、C075/076/084 与 MATH003/004，给出该局部新结论怎样作用到实际原场、合法传播、无穷远原入射和一般几何。圆形精确壁/严格斜率是特殊假设，不冒充一般 X。

已有周期与 Haar 推送是旧数学，只登记复用。新的原生 fact_id 数量不是本阶段数学成功指标。对新的消失条件、定量估计或几何扩大，明确“此前哪一个未付箭头现在被证明”；若没有成熟桥，继续探索其他唯一性机制直至本阶段停止，不重启反例路线。

## 3. 可用时间与每 30 分钟检查

首次执行：实际读取时钟/状态，建立唯一 stage04 状态文件，绑定本 TASK 的实际 commit、原项目/main/Goal、T0/T_stop、资源设置及产物目录。发简短实际启动回执。读取本文件不允许每次重新产生 T0。

原外部自动任务 pharos 在第三阶段结束时 PAUSED，且其文本绑定旧期限。若用户通过本 TASK 授权使用每 30 分钟检查，则将同一外部任务更新为**本阶段**控制，绑定 stage04 状态与 TASK 固定 commit 后再启用；不叠加第二个相同调度器。确切字段和 API 以本机实际工具为准，不虚构。

每次 tick 只检查/协调同一阶段：读取 stage04；结束则保持暂停；运行中就读取 main 的真实状态、结果/验证/卡住情况，把必要修改交给同一 main。不得创建第二个 main、重复相同 assignment、重新提交已有事实或重置 T0。讨论消息需明确送到项目 main 并确认收到，不能把 ops 回复当成任务已经送达。

同时安排能独立保障绝对 T_stop 的本地截止机制，不等下一次 30 分钟触发才停止。225 分钟起不新开长作者/验证轮；到点前完成暂停和自有进程停止。服务等待和错误重试都在同一时间/预算内。

## 4. 验收与数学报告

完整新候选有清楚陈述、依赖和证明后再 fact_submit。同时最多一个 inflight fact_submit，总模型 actor 数继续服从四个上限；不因控制回复到点就杀掉还在合理期限内的验证，但所有任务均服从本阶段绝对 T_stop。

只把实际终局 correct 与图回读成功算接受。timeout、取消、主线程意见、技术建议、独立计算和本包评审均不能改写为接受。未形式化/未专家终审按实情报告。

每次实质报告说明：

- 原先第一缺口是什么，本次具体新增哪条公式/估计/适用几何；
- 完整来源和范围，是否已有历史覆盖；
- 实际原生接受状态；
- 如何作用到固定原对或尚缺的消费者；
- 下一项最小研究任务与剩余固定时间。

没有新增数学时，只保存短状态；不通过再抄整套旧正文、批量空审或新增日志数量制造进度。

## 5. GitHub 是正式交付目的地

仓库 ddd99-debug/single-far-field-root。从可核实的当前研究归档建立本阶段新的独立 root/ 分支与新 research/ 目录；不改 main、C064、canonical/control、PR91、其他分叉，不强推。

**每次数学进度、心跳结论、接续交接或终场报告，都应先冻结、上传、回读，再给固定 GitHub 链接。** 实质进展最少包括 RESULT/PROGRESS、完整声明/证明或未验收推导、准确 BASELINE_USE、实际接受回执及源字符串绑定、文件清单/校验与第一缺口。没有数学增量的心跳只上传小状态，引用已归档正文；不重复拷贝旧材料。

新 payload commit 后，按固定 commit/path 重新取全部新增正文，逐字节、SHA-256、Git blob/path 比对；另一个后继 receipt commit 记录回读，避免自引用校验。终场建一个全阶段目录索引，区分连续归档是否覆盖所有数学交付和是否完整镜像本地。未上传的文件明确列出，不能说“全部在仓库”却只给 G: 链接。

若上传/回读失败，保留本地冻结正文并报告真实错误和未上传范围，继续在剩余原时间内修复。停止研究不阻止必要归档；归档不得以恢复数学 worker 为名延长期限。

## 6. 停止是实际状态，不是报告措辞

到 T_stop 前：通过原生能力暂停本 Goal，停止本阶段 main/worker/helper/验证/monitor/本阶段 watchdog 等自有研究进程与服务，暂停本阶段外部 pharos 自动任务。保护其他项目。使用真实可观测的 API/进程状态回读，不以文字 STOPPED 替代。

官方 pharos stop 只针对 workers；不能单独用它声称整个项目全停。不要虚构 pharos goal 或 pharos main stop 命令。云提供方取消若不可独立观测，明确 UNKNOWN。

最终 RESULT 明确 COMPLETE（仅适用准确已证目标）或 CHECKPOINT，N/X/CB/SC 的真实状态、可用新增事实、未验收稿、第一缺口、全部交付固定链接与实际停止证据。本阶段关闭后无新用户指令不续开下一阶段。
