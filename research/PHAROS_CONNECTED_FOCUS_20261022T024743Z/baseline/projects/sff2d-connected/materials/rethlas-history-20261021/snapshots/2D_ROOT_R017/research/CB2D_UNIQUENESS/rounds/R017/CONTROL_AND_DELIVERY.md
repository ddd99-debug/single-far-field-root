# R017 控制与交付证据

本文件与数学结论分开。哈希、Git 回读、进程退出或模型 PASS 均不是整题验证。

## 唯一身份和时钟

| 项目 | 实际绑定 |
|---|---|
| 仓库 / 独立分支 | `ddd99-debug/single-far-field-root` / `root/cb2d-r017-20261021` |
| 原 native main / RUN_ID | `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf` |
| 原 problem | `cb2d/CB2D-R001-20261016` |
| 原 Goal / 外层聊天 | `01a142a2-c65a-7932-8fcb-cc05c5f7674b` |
| R017 ACTIVATION_ID | `CB2D-R017-20261021T073820Z-74452e8e` |
| T0 | `2026-10-21T07:38:20Z`（香港时间 15:38:20） |
| 六小时硬截止 | `2026-10-21T13:38:20Z`（香港时间 21:38:20） |

绑定见 [INPUT_BINDING](INPUT_BINDING.json)、[实际激活绑定](runtime/ACTIVATION_BINDING.json)、原始接口与时钟记录。准备、研究、审查、交付都计入本时窗；未恢复旧轮计时，未设额度消耗目标。原 Goal 的历史 objective 与累计计数保留，不能把其中 R001 的旧模式/四小时时窗解释为本轮合同；当前用户授权和精确 R017 输入决定本轮范围。

本机已安装的受支持 app-server Goal schema 明确支持 status=`active`，以隔离的自有 stdio 客户端恢复了同一 Goal；没有调用创建 Goal 或创建替代 main。原生 main 的各次派发均 resume 同一个 ID。P/C/R 是本轮三个作者/挑战角色，各自在本轮身份内续接；不恢复三维或 Pharos 身份。

原生模型请求与实际 turn context 为 `gpt-6-astra` / `ultra`；提供方权重本体不可见，记 UNKNOWN。自有包装器检查角色冲突和最多四个原生角色并发。提示词原文在 `input/prompts/`，派发前 SHA256、实际传输可见原文及逐字节核对在 `runtime/dispatches/`。提示词保存、请求派发、接口返回、证明冻结是不同事件，不互相冒充。

## 截止路径

独立 `production_watchdog.py` 在激活前已 armed，不依赖数学 main 最后一条回复。它在硬截止或已满足交付条件的明确提前冻结请求到达时，关闭派发门，检查并停止仅本轮登记且 PID/创建时间/路径匹配的进程，向同一 Goal 请求暂停并读回。三类动作分别保存 `DEADLINE_GATE_READBACK.json`、`DEADLINE_OWNED_STOP.json`、`DEADLINE_GOAL_PAUSE_READBACK.json`。

接口不可达时保留 PAUSE_PENDING，研究和模型派发仍须停止；重连只补暂停/回读，不增加研究时间。供应商取消不可见时不伪称已取消。自然完成的原生模型工作由实际 `turn.completed`、进程返回和退出后的 PID 观察证明。

最终停止与暂停的实际时间只由完成后的回执确定。相应最终附记在收尾后追加；本段不预报接口成功。

## 固定发布链

| 批次 | 固定提交 | 实际远端结果 |
|---|---|---|
| 输入归档 | `edeb3528351ab797dc565744debd540ddafc0934` | 精确输入固定并回读 |
| FIRST_DRAFTS_003 | `ad4e7f6231ce83ae758355fd77cd71cc1212dff9` | 231 个增量文件 all_equal |
| SECOND_STAGE_004 | `20995ffa4f2e41d962f7265eab810131426fc45d` | 86 个增量文件 all_equal |
| SCOPED_CHALLENGE_005 | `c89e61f34e46b02e6a48cfc4eec85081fa8ec8e6` | 78 个增量文件 all_equal |

各批的提交、隔离核查、内容清单和 fixed-commit raw 回读均在 `delivery/`。每次只暂存 R017 的明确路径；开轮即存在的旧文件改动/删除保留，未通过 reset、stash 或全仓库 add 覆盖。受保护旧文件以开轮字节状态作比较，而不是声称整个工作树原本干净。

FIRST_DRAFTS_002 在提交前因一份仍打开的自有 RPC 日志被暂存为空而被字节检查拒绝。原日志与失败回执保留；只撤销该请求明确列出的 R017 暂存项，工作区字节不删，随后成功固定。实际操作系统原因 UNKNOWN，不归因于换行。活跃 RPC 日志仅在其自有写入者关闭后归档；这不是权限或审批绕过。

原生完整公开命令/返回与执行原始记录保留在本机；发布选入可见提示词、证明、自己编写的代码/原始结果和精简控制回执。隐藏推理及第三方完整文本不作为公开归档内容。未补造早期缺失提示词、memory 成功、外部服务或 Lean 认可。C001 两份早期源码明确标成重建版本；最终步源码另行固定，不能倒填早期哈希。

没有完整原题 blueprint，整题验证未提交；本机验证服务未因本任务被重启或更新。旧 EPERM 和 memory/search 拒绝维持原记录。


## 最终实际收尾附记

数学正文固定于 `b2922af8abef3b57a2e32ca5d219b7d7c4cff002`，61 个增量文件远端 all_equal。数学冻结时间为 `2026-10-21T09:45:47.340100+00:00`，最后一个原生阶段实际完成于 `2026-10-21T09:44:48.040935+00:00`；此后没有新数学模型派发。

| 独立事件 | 实际 UTC 回执时间 / 结果 |
|---|---|
| 关闭派发门 | `2026-10-21T09:48:21.961862+00:00`，CLOSED |
| 自有任务观察 | `2026-10-21T09:48:27.837424+00:00`，9 个登记包装器均已不存在 |
| 同一 Goal 暂停及接口读回 | `2026-10-21T09:48:27.867946+00:00`，第 1 次请求成功，paused，身份与 objective/createdAt 保持 |
| 支持的 get_goal 独立读回 | `2026-10-21 09:49:01 UTC`，原 Goal 再次为 paused |
| 完整生命周期/PID 核查 | `2026-10-21T09:49:09.841872+00:00`，9 个原生阶段自然完成，模型/包装器/控制器的精确 PID 全部不存在 |

暂停读回距唯一 T0 为 `7807.867946` 秒（约 2 小时 10 分钟）；六小时硬截止 `2026-10-21T13:38:20+00:00` 未重置。此次是数学合流、非主导挑战与固定回读后的提前 CHECKPOINT，不是到点耗尽，也不是原题完成。

实际回执：[派发门](runtime/DEADLINE_GATE_READBACK.json)、[自有任务](runtime/DEADLINE_OWNED_STOP.json)、[暂停和读回](runtime/DEADLINE_GOAL_PAUSE_READBACK.json)、[独立 Goal 读回](runtime/GOAL_TOOL_FINAL_READBACK.json)、[生命周期](runtime/MODEL_LIFECYCLE_CLOSURE.json)、[控制摘要](delivery/FINAL_CONTROL_007_SUMMARY.json)。路径观察仅匹配当次只读 CIM 查询壳，没有模型或控制器遗留。未声称强制取消提供方后台任务；自然完成有真实 turn.completed 和进程证据。

全部 13 个承重对象与数学冻结哈希一致。旧结果/保护项在数学发布前的 37,712 文件隔离核查中全部保持开轮状态，控制发布仍执行同一核查。暂停后的操作限于控制证据增量归档和固定回读，不续研，不创建 Goal，不启动 R018；三维、Pharos 和其他项目未成为操作目标。
