# Pharos 三维 CB：真实残差、几何可达性与精确闭合

日期：2026-10-22。状态：**PREPARED_NOT_STARTED**。这是下一次由用户交给本地 Pharos 执行的研究提示词与路线评估；本次网页总控没有启动、恢复或完成任何本地 Goal。

固定评估来源：`f98d9c50b974176790c5e2c12a69e437d8e35ade` 的三维归档。原题一般 CB 唯一性、相应精确 CB 反例及旧 T_QN 均未因本包而解决。

## 决定

保留原题反例构造方向，集中到一个消费者：**冻结一个有限设计与严格正通道宽度的真实连通种子，允许完整真实双壁活动，先支付必要几何迁移，再证明原始完整残差的固定比例净改善与新状态再入，最终支付可求和迭代和精确合法极限。**

不把 N48 对人为外偏移主导残差的一次下降，记作原始好种子已经改善；不假设固定外体附近的小形变球中存在根。该路线选择不是反例存在性的断言。

## 直接交给本地工作流

完整执行入口是 [PHAROS_LONG_TERM_TASK.md](PHAROS_LONG_TERM_TASK.md)。可直接发送：

> 请接续本项目三维历史，完整读取并执行本提交中的 PHAROS_LONG_TERM_TASK.md 及其来源索引。以原始实际残差的固定比例净改善、完整几何预算和真实再入为第一承重目标；长期 Goal 只以原题精确 CB 反例闭合为完成标准。没有固定研究时限。使用当前 Pharos 的真实接口、预算和任务归属；不要恢复受保护旧 Goal，不操作二维项目，不把预备文件当作已经启动。

此段只有随用户明确交给本地 Pharos 执行时，才构成该本地新工作的指令；仓库文件本身不启动后台任务。

## 文件

| 文件 | 用途 |
|---|---|
| [PHAROS_LONG_TERM_TASK.md](PHAROS_LONG_TERM_TASK.md) | 完整长期任务、首个决定性命题、数学门槛、运行及验收规则 |
| [ASSESSMENT_ZH.md](ASSESSMENT_ZH.md) | 总体数学评估、路线取舍与浅显解释 |
| [MATHEMATICAL_DIAGNOSTICS.md](MATHEMATICAL_DIAGNOSTICS.md) | 本次新增的代数与几何诊断，全部标为作者研究 |
| [SOURCE_INDEX.md](SOURCE_INDEX.md) | 冻结源文件、实际核验、精确字节绑定 |
| [READING_LEDGER.json](READING_LEDGER.json) | 已获取资料与实际审读范围的区分 |
| [reviews/NONLINEAR_CLOSURE_AUDIT.md](reviews/NONLINEAR_CLOSURE_AUDIT.md) | 独立非线性闭合审查，非原生核验 |
| [reviews/STRATEGY_AUDIT.md](reviews/STRATEGY_AUDIT.md) | 独立战略审查，非原生核验 |
| [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) | 下一消费者的依赖关系 |
| [STATE_DELTA.json](STATE_DELTA.json) | 本包只准备任务，不改变任何旧数学状态 |
| [CHECKSUMS.sha256](CHECKSUMS.sha256) | 本包固定文件哈希 |

发布规则：只在新的私有 root 分支添加本目录。数学/提示词载荷先提交并逐路径回读；独立回执另提交并回读。不改 main、PR91、control、旧冻结稿和其他项目。
