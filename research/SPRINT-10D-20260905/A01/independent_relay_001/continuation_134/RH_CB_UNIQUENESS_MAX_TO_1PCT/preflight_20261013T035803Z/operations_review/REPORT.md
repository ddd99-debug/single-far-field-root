# 原生容量、入口、模型与 credit 只读核查

核查日期：2026-10-13。未启动数学主控、作者、审查或模型测试；未改配置、Goal、服务或共享文件。仅在本目录保存 schema 和经筛选的证据。

## 先行结论

**不得承诺本轮耗尽含额时不会自动进入 credit：目前不可保证。** 实时 Usage 返回 Pro、周窗口已用 39%（剩余 61%，整数百分比）、`resetsAt=1792303304`、`credits.hasCredits=true`、`balance=62500`、`spendControlReached=false`。余额来源（购买或赠送）本接口不能区分。当前可见字段没有给出“禁止 credit 消费”硬保护；不能把没有 API key、ChatGPT 登录、监测周余额或未购买新 credits 当成等价保证。

官方说明含额用尽后 available credits 可继续使用；Ultrafast 的说明还明确含额先用、再用 available credits。鉴于任务禁止额外付费额度，父任务应把这个未知作为额度边界运行的真实限制，不用自行添加时间窗或早停百分比冒充用户阈值。

## 安装与有限继续入口

- PATH 与原 `workflow.json` 的 `codex.cmd` 对应 `codex-cli 0.153.2`。
- 当前运行的桌面 app 二进制为 `C:/Users/dell/AppData/Local/OpenAI/Codex/bin/2e5e00daee91c61d/codex.exe`，其 `--version` 返回 `0.162.0-alpha.17.2`。两版协议 schema 均由各自已安装二进制生成在本目录；不能混用网页或不同客户端能力。
- `codex exec resume --help` 明确支持 `[SESSION_ID] [PROMPT]`，且支持 `-c key=value` 临时配置。以确切 UUID 串行续接同一主控是已安装 CLI 暴露的入口。另有 app-server `thread/resume`（带 `threadId`, `config`, `model`, `serviceTier`, `cwd`）以及 `turn/start` 形成有限回合。恢复上下文与 Goal 激活是两个动作。
- 保存的 `generation/GOAL_BINDING_CB_NEXT_04.json` 绑定 main/thread UUID `01a0fb2c-a632-7ac3-bb69-45d6ec7d9611`、problem `c018_topology/T030`、本机 generation 目录，保存时 idle/paused。此处没有把历史保存状态冒称当前状态；当前身份/运行互斥由父任务实时核验。
- 两版 schema 都有 `ThreadGoalSetParams.status`，支持 active/paused/blocked/usageLimited/budgetLimited/complete；当前 app 新增 `origin`，明确缺失 provenance 不提供用户授权。本分工未调用任何 Goal mutation。
- `run_rethlas_task.ps1` 默认是 `codex exec` 新会话且指向安装根 `C:/Users/dell/src/Rethlas/agents/generation`，不是本任务同 UUID 续接器，不应直接用它恢复本次主控。

## 原生容量与 process-local 扩容

原生 `generation/.codex/config.toml` 静态内容为：

```toml
[agents]
default_subagent_model = "gpt-6-astra"
default_subagent_reasoning_effort = "ultra"
max_threads = 4
max_depth = 1
job_max_runtime_seconds = 3600
```

这是原生当前项目配置的 4，和外层本会话 4 槽是不同证据，不能互相推断。当前官方文档定义 canonical `agents.max_concurrent_threads_per_session` 为不含主控的同时打开子线程数，并列 `max_threads` 为旧别名；当前 app 二进制确实包含 canonical 字段。app/CLI 暴露的 `-c` 与 `thread/resume.config` 是临时覆盖通道，不需要修改全局文件。

但是本次未启动线程做容量试验，未读取运行中主控的完整有效配置，未证实服务端上限，也未证实历史默认 12。精确有效容量应仍标 `NOT RUNTIME-VERIFIED`。本报告只确认存在临时覆盖通道，不建议在计费阻碍未解除时进行配置修改或容量试验。任何未来获准的覆盖是否生效必须看当次恢复回执/配置，不能只看参数字符串。

尝试以 `--strict-config ... debug models --bundled` 作无模型解析核查时，两次均在执行前被客户端拒绝：`--strict-config is not supported for codex debug`。这不是字段无效的证据，也不是字段有效的证据；没有做任何推理请求。没有继续扩展为客户端排障工程。

## Astra / ultra 与角色优先级

项目主控默认 `model="gpt-6-astra"`、`model_reasoning_effort="ultra"`，`agents.default_subagent_*` 也是 Astra/ultra。唯一显式注册的 `subgoal-prover.toml` 同时设定 Astra/ultra。

当前官方规则为：角色文件自己的 model/effort 优先；应用角色文件前，各字段按 explicit spawn、agents 默认、父线程值顺序解析。故只改主控菜单或根默认不足以证明作者模型；本机当前 subgoal-prover 并没有降低档位。其它自动派生子代仍须逐角色记录实际配置。深度 1 的项目静态限制也必须计入自动派生处理，不能据 ultra 描述绕开它。

## 最快可证服务层

当前 `models_cache.json` 于 `2026-10-13T04:01:19.955949100Z` 获取，`client_version=0.162.0`。Astra 支持 low/medium/high/xhigh/max/ultra，`ultra` 描述含 automatic task delegation。其 `service_tiers` **只列** `{id:"priority", name:"Fast", description:"2x speed, increased usage"}`。

因此本机账户目录最快可证值是 **priority / Fast**。不能因为网页存在 Ultrafast 就声称本机可用；Ultrafast entitlement 保持 UNKNOWN，且目录当前未广告该层。全局 config 的 `service_tier="priority"` 与保存的主控恢复回执 priority 一致，但新运行仍须记录实际返回值，不能将目录描述中的倍率称为已测吞吐。

## 所查计费硬保护范围

两版生成的 `ThreadResumeParams`、`TurnStartParams`、`ConfigReadResponse` 中未找到已命名的 included-only、subscription-only、disable-credit 请求级字段。Usage 有 credits 与 spend-control 状态，但读数不提供设置硬限制的能力。`ThreadGoalSetParams.tokenBudget` 是 token 预算，与周额度、credits 消费边界无可证等价关系。本报告不建议修改服务、账户支付设置、重置卡或任何 shared 配置。

结论范围是“在本次有限支持接口核查中没有可见硬保护，因此不能保证”，不是断言所有产品界面永远没有该能力。

## 一手来源

- 本机 `C:/Users/dell/.codex/skills/rh-workflow/SKILL.md`。
- 本机 `C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_rethlas_task.ps1` 与 workflow.json 中 rethlas 的非敏感字段。
- 原生 `G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/.codex/config.toml`、`.codex/agents/subgoal-prover.toml`、`GOAL_BINDING_CB_NEXT_04.json`。
- 本机 CLI/app --version、help 与生成 schema；当前账户 Usage 工具只读返回。
- [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)：本报告仅使用容量含义与配置优先级，约 140 词等价范围。
- [Speed](https://learn.chatgpt.com/docs/agent-configuration/speed)：本报告仅使用 Ultrafast 含额/credits 关系，约 50 词等价范围。
- [Pricing](https://learn.chatgpt.com/docs/pricing)：本报告仅使用含额用尽后的 available credits 关系，约 40 词等价范围。

没有读取/导出密钥、凭据或完整私人转录。模型目录证据只保留本题所需字段，Usage 证据省略账户 ID 和重置卡明细。

## 逐层 actual / requested 与启动状态

| 层 | 实際可证内容 | 不能混同的 requested/未知 |
|---|---|---|
| 任务请求 | gpt-6-astra / ultra；当前已订阅可用最快 tier；尽可能多的合法原生子线程 | 请求不等于已生效 |
| 全局 config | model=gpt-6.1-sol，effort=xhigh，service_tier=priority | 不代表原生项目最终层 |
| 原生项目 config | model=gpt-6-astra，effort=ultra，默认子模型/effort 同值；max_threads=4，max_depth=1 | 尚无本次恢复回执来确认有效限制 |
| subgoal-prover role | model=gpt-6-astra，effort=ultra | 显式角色覆盖其上层，自动子代未启动 |
| 2026-10-07 保存的主控恢复回执 | model=gpt-6-astra，reasoningEffort=max，serviceTier=priority | 此历史回执是 max，不能将当前配置 ultra 回写为历史实际 ultra，也不是本次新请求回执 |
| 当前模型目录 | Astra 可用 effort 到 ultra；服务层只列 priority/Fast | 未见 Ultrafast；目录不能证明实际吞吐 |
| 本次研究运行 | 未启动数学请求；无研究 T0；无新角色/请求峰值 | 未完成额度目标，不能记为 W<1% |

父任务 preflight 首次观察时间 `2026-10-13T03:58:03Z` 单列为前置核查时点，不是研究 T0。本分工在任务第 4.3 的计费保证阻碍处停止，没有启动数学研究。
