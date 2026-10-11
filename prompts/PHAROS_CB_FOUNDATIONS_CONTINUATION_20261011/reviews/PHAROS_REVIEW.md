# 新版 TASK 的 Pharos 生命周期与事实入口短审

审查对象：`deliverables/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/TASK.md`、`RESEARCH_STRATEGY.md`、`CONTINUATION_POLICY.md`。行号对应本次读取的初稿。

## 结论

**未发现阻止本次上传文档的生命周期缺陷。** 新稿已实质修正先前把成熟桥当探索入口的问题，并把一般唯一性方向、单次运行、事实验收、两份重建审查和专家终审分开。此次短审不启动执行，也不独立确认用户设备或云端状态。

执行前建议落实以下三处必要的小修订；无须扩大成新的审批流程或全历史重新验收。

### 1. TASK 第 84 行：分支进展与 terminal 状态不能混写

当前“完成事实 DAG 后再报告成功；否则保持一般 N/X/CB/SC 未解决”有两处歧义：机器验收不能自动满足章程的专家终审；若本轮只排除了全部 N 或证明 SC，不能又强制把这些已解决子目标写为未解决。

建议替换末两句为：

> 完成事实 DAG 和要求的非作者重建后，按实际范围报告已验收的一般定理候选或已完成子目标。N、X、CB、SC 的数学状态分别填写；未完成的目标继续标未解决。一般定理的机器验收、两份重建和专家终审分别记录；章程意义的 terminal solution 仍须完整手稿和专家终审，未完成专家终审时不得使用该终局标签。专家终审不阻塞本轮截止、暂停或归档，也不授权自动联系外部专家。

依据：官方 main 合同要求由操作者宣告问题完成；仓库 `control/PROJECT_CHARTER.md` 的 Evidence policy 将 terminal solution 定为完整手稿或精确认证反例，随后专家审查。TASK 第 80、94、104 行已具备其他分离规则，此处只需消除“成功”的歧义。

### 2. TASK 第 88–94 行：把绝对截止绑定到现有可用控制路径

预算传递给每个 worker 已正确，且明确覆盖其“任务完成后继续自由工作”的默认。仍建议增加一条执行细则，避免主线程在长时间计算或 verifier 调用中阻塞，直到截止之后才开始停机：

> 在本轮首次启动前记录唯一指定的 project home、main thread、Goal 标识、T0/T_stop 及本轮 actor/service 清单，并核对已有项目停止能力。复用可用的项目专属截止控制或 watchdog；其截止分支应能在研究调用阻塞时运行，且只停止本轮对象。把最后一次新派工/新审查时间设在足以保存证据的截止之前。若本地实际能力无法提供这种保证，如实记录执行限制，不能把文件中的 paused 字样当实际暂停凭据。恢复沿用原 T_stop。

这是把现有第 92、94 行落到可核实操作，不是要求安装新服务、改权限或杜撰 API。已核查的 CLI 有针对 worker 的 `pharos stop`，没有通用 `pharos goal` 或 `pharos main stop` 子命令；因此应复用本地实际支持的 native Goal 控制和项目进程控制。并发上限 4 已包含 main、worker、helper、verifier，调度时应使用具体目标，不能因裸项目级 start 一次恢复所有历史 worker。

### 3. TASK 第 102 行：“没有成熟新桥”不必等于“零新事实”

第 11、78、80 行允许完整中间引理独立验收，这是正确的；第 102 行建议把“若没有，明确零新事实”改成：

> 分别列出本轮实际新增接受事实、完整但未接受的候选和未完成的方法笔记；确为零时才记零。没有成熟关键新桥或一般定理，不抹去已实际接受的中间引理，也不把方法笔记提升为事实。

## 已通过的关键点

- 第 3–5 行及 CONTINUATION_POLICY 明确本次仅上传；阅读、同步、上传均不恢复 Goal。未来明确执行本 TASK 的指令足以授权正常的本轮工作，不重复请求同一授权。
- 第 11、48、58、72、82 行允许先 probe、推导及转换路线；成熟候选只触发相应审查。没有新事实不是禁止继续研究的理由。
- 第 42、44、78 行保留项目事实图边界：先查现有 fact；只补验实际承重且尚无有效 fact_id 的依赖；main 不代 worker 提交；不手写 ID，不把材料、摘要或意见当事实。正规导入只有本地确实提供且保持验收证据时才可用，不能凭此发明 import 接口。
- 两份非作者重建只对完整关键候选启动，允许如实披露元数据可见性；不冒充完全盲性，也不替代 native verifier。
- error、write_error、approval denial 与数学 wrong 已区分。接受还须存在非空 fact_id 和成功写入；可在 BASELINE_USE/结果中保留一次 fact_get 回读。
- 第 90 行显式约束 worker 自主续做；第 94 行实际暂停独立于 FINAL_READY、上传和专家审查，且不自动开启下一阶段。
- 第 96 行保护非本轮对象和旧冻结材料；新分支、新目录、固定提交和回读可以正常归档。不要求提交内自写它自己的最终 commit 哈希；提交后的收据绑定 payload 即可，避免自引用循环。
- ROUTES 与可恢复 checkpoint 已按官方流程引用。恢复时还应先读取现有 ROUTES 和最近已发布 checkpoint；历史材料不取代该项目当前状态。

## 官方依据与阅读边界

固定版本：`frenzymath/Pharos@aa0b72e4a7211311a3156ef7d993cd3be9f57445`，精确来源见 `review_inputs/pharos_sources.json`。

| 原文 | Git blob SHA | 本次用途 |
|---|---|---|
| `agents/contracts/main_agent.md` | `6df43d07f026ced1fa5fcd7a1669732f4cd4caf5` | 持续 Goal、30 分钟/4 小时节拍、helper/worker 分工、fact 入口、停止与项目边界 |
| `agents/contracts/worker.md` | `3e33bba54f348479e8778898f0b7dbbe9927879b` | TASK 后继续工作、fact_submit、error/write_error、事实检索与 round report |
| `agents/contracts/verifier.md` | `9d37b2afa3d0eb24aa078679682d019217f78128` | native 验收、承重前提、非事实材料不得替代证明 |
| `agents/skills/main/math/route-plans/SKILL.md` | `aa78a5356514d5faf16daa6c95fef0b699cb09a6` | 探索 probe 与路线组合，不要求先有成熟桥 |
| `agents/skills/main/operation/checkpoint/SKILL.md` | `8f45b676ebd1748687db339110c2bd9862bcf7a4` | 先完成私稿，再经 bundled publisher 发布不可变快照 |
| `pharos/orchestration/cli.py` | `ead3e67d7e3b9a4e553c2217007838342c0ff104` | 真实 CLI 能力，避免虚构 Goal/main-stop 命令 |

这些是已取得的固定版本合同及代码；本次没有检查用户本机更新后的安装版本。TASK 要求执行时读取本机实际 help，因此没有把参考版本不加核对地强制当作现场 API。

## 修订落实

已复读当前 `TASK.md` 全文（106 行）。上述三项必要修订均已落实：

- 第 84 行分别记录 N、X、CB、SC 的数学状态，并区分机器验收、非作者独立重建与专家终审；明确未满足章程条件不使用 terminal solution 标签，专家终审不阻塞截止，也不授权对外联络。
- 第 88–94 行已在 T0 前绑定实际指定 project/thread/Goal、进程归属与项目专属原生暂停路径，并要求截止机制能在主线程长调用期间独立执行。不能提供此停止保证时，报告具体执行阻碍而不贸然开始无人值守阶段；所有派工与恢复沿用同一个绝对 T_stop，停止不依赖 FINAL_READY。具体控制路径仍须执行者按本地已安装能力核对，本文不声称已现场验证。
- 第 102 行改为逐条按真实接受回执和成功写入计数；没有成熟关键桥也可保留已验收中间引理，实际零接受时才记零新事实。

第 5、11、58、72、82、106 行继续保留正确的边界：本次阅读及上传不启动 Goal；成熟候选只是相应审查入口，不是探索前提；有限阶段结束的 CHECKPOINT 不代表放弃一般唯一性方向。第 96 行仍保护其他对象与历史材料。

**当前生命周期、事实入口与文档可执行性短审未发现新的上传阻断项。** 这只确认上述提示词修订，不构成一般 CB/SC 或任何新猜想的数学验收，不代表本地 Pharos 已执行、已暂停或云端状态已被独立观察。
