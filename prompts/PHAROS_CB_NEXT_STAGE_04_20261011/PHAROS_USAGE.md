# Pharos：一次给任务，让 main 在固定时段持续推进

## 直接回答

**以后可以把任务表作为统一入口。** 每个新任务需要填清楚目标、固定材料、时段、预算、交付与停止条件，并让本地 ops 实际将指令交到项目 main。启动成功后，main 在同一持续 Goal 中工作，不需要你每半小时再发一次提示。

“每 30 分钟”是检查频率；“运行四小时”是本阶段时长；“paused/active”是实际状态。这三件事要分开看。固定运行时间不保证数学问题在期限内被解决。

## 你看到的三个层次

| 层次 | 作用 | 你要做什么 |
|---|---|---|
| 用户任务 / 固定 TASK.md | 说明问题、材料、边界、时限、GitHub交付 | 新阶段给一次准确任务 |
| Pharos 项目 main + persistent Goal | 思考、分配 worker、接回结果、修正证明、调度验收 | 看启动回执；需要改变方向/预算/停止才干预 |
| 外部“每 30 分钟打开”任务 | 定时打开 ops/control 对话，检查同一阶段是否健康、是否到点 | 可用作监督；不要让每次触发新建另一批研究 |

worker 的 TASK/assignment 由 main 根据具体证明拆分。外部任务表不是 worker TASK 文件本身。官方分配入口是 pharos assign <project>/<worker> --file <task.md>；通常由 ops/main 操作，用户无需每轮手填。

官方还说明 pharos chat 是讨论入口，形成的研究决定需要明确交给 main。最省事的方式是把本包 TASK 固定链接发到负责当前项目的 ops/control 对话，并明确“执行并交给项目 main”。

来源：[Main contract](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/contracts/main_agent.md)、[CLI and tools](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/docs/cli-and-tools.md)、[Operations](https://github.com/frenzymath/Pharos/blob/aa0b72e4a7211311a3156ef7d993cd3be9f57445/docs/operations.md)。

## 为什么没再发提示，它也会跑

上一阶段你已经授权 main 在期限内持续研究。主线程一条回复结束、一个 worker 轮次结束或 UI 暂时安静，都不等于 Goal 已暂停。main 可以等待工具/验证后继续，也可以被定时检查协调；因此“没有收到我网页端的新提示”不等于“不该再研究”。

你所见 30 分钟卡片确实是外部 heartbeat；Pharos main 自身也有周期策略检查，但两个调度入口不同。它们都不要求每隔 30 分钟休息或启动全新实验。单凭 UI 一会儿安静、一会儿有字，不能判断准确触发原因；需要对照该时刻 Goal、actor 日志和自动任务状态。

此次终场的固定证据显示旧阶段已经停止：

- 北京时间 2026-10-11 22:18:06：原 Goal 从 active 改为 paused。
- 22:18:25：本项目自有进程归零。
- 22:20:16：外部任务 pharos 的配置和操作回执均 PAUSED。
- 22:25:07–10：原截止之后再核查，仍暂停、无自有进程，15 个事实正文不变。

这来自[固定停止证据](https://github.com/ddd99-debug/single-far-field-root/blob/df89ead2b4db2e65b0b0e6868be0164af5a1c913/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142221Z/stop/FINAL_VERIFIED_STATE.json)及[最终闭合回执](https://github.com/ddd99-debug/single-far-field-root/blob/d2856b5ea44bbe1d47db34970c9153eadb48f525/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T142510Z/FINAL_CLOSURE_CONFIRMED.json)，不是此次重新连接你电脑的实时观测。卡片仍显示“每30分钟”只表示保存的规则，不能覆盖 PAUSED 状态。

## 今后任务表怎样填

| 字段 | 本项目示例 |
|---|---|
| 名称 | CB 唯一性第四有限阶段 |
| 任务正文 | 引用本包 TASK.md 的固定 commit 链接 |
| 数学目标 | X 完整带符号估计；N 固定原对反证机制；早段一次 N16 验收 |
| 项目 | cb-uniqueness-20261010t153933z，继承原 main/Goal |
| 开始与结束 | 首次明确执行时保存 T0，T_stop=T0+4h；显示北京时间 |
| 检查间隔 | 每 30 分钟检查同一阶段，不重置 T0、不重复派工 |
| 资源 | 沿用你已经配置的模型、账户和额度；保留真实总消耗 |
| 交付 | 同仓库新独立分支，正文固定提交链接，远端回读 |
| 到点动作 | Goal 暂停、项目自有研究停止、外部任务暂停；只做必要归档 |

同一数学项目换子任务可以复用 main/Goal 和事实。完全不同的问题应有自己的项目/问题文件，避免复用旧猜想定义。新阶段开始前不用你每次重新下载所有结果；固定索引让 Pharos 按依赖获取需要的旧证明。

## 本次下一阶段的最短操作

把 README 的启动句连同本包 TASK 固定链接发到本地 ops/control 对话。它应立即回报实际的项目、T0/T_stop、TASK commit 和 active 状态，然后持续工作。若回复只是“任务已写好”或“建议运行”，尚不是运行回执。

不要原样重新启用仍写着旧阶段和 10 月 11 日 22:21 的卡片。新 TASK 负责更新同一个监督任务到第四阶段，不叠加第二个“每30分钟”任务。你之后只在改方向、改预算或要求停止时发新指令。

## 如果只想暂停

给本地 ops 明确任务：

> 暂停当前 CB 项目的 Goal，停止该项目当前阶段的 main、workers、helpers、验证/监控及自有截止任务，同时暂停与本阶段绑定的外部自动任务 pharos；保护其他项目。保存正文并上传当前独立 GitHub 分支，实际回读状态后汇报，不续开。

这是一段可交给本地 ops 的指令，本网页没有执行它。仅暂停任务表会停止未来检查，不能保证已经活动的 main 停止；仅调用 pharos stop 则主要停止 workers，也不足以代表整个项目停机。
