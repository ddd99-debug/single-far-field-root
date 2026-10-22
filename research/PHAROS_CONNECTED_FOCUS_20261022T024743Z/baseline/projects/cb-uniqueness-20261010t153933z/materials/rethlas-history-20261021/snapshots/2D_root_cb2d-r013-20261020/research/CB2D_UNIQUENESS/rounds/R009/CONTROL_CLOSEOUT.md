# R009 实际控制收尾

2026-10-19，独立收尾已完成：同一二维 Goal **paused**，派发门 CLOSED；原 main/problem/Goal 未替换，Goal 的 objective 和 createdAt 保持原值。数学状态为 CHECKPOINT / D，未证明 M/N2/X2/原题，不把暂停记作 Goal complete。

| 事件 | 实际 UTC |
|---|---|
| 本轮 T0 | 2026-10-19T04:46:01.745453+00:00 |
| 原 HARD_END，未重置 | 2026-10-19T10:46:01.745453+00:00 |
| 最后一次原生模型任务完成 | 2026-10-19T06:40:08.197017+00:00 |
| 关闭派发并读回 | 2026-10-19T06:45:52.061423+00:00 |
| 自有注册进程检查完成 | 2026-10-19T06:45:59.564617+00:00 |
| 同一 Goal 暂停并读回 | 2026-10-19T06:45:59.601740+00:00 |
| 独立控制进程结束记录 | 2026-10-19T06:45:59.602701+00:00 |

本轮按 TASK 允许的实质再攻击后 CHECKPOINT 收束，原因 `early_delivery_close`。从唯一 T0 到 Goal 暂停读回为 119.96 分钟；六小时是总上限，未继承或用满旧时窗。数学交付先固定到 `09d39246ab79ef00a4d566bf2b845c8549ce1412` 并逐文件远端原字节回读一致，然后才请求关闭。后续为非模型归档，不追加数学时间。

全部 16 次已派原生阶段都有真实 turn.completed、退出码 0 和 final 文件。注册进程收尾结果：`{"already_absent": 16}`。已经正常完成的原生任务不伪记为强制取消；底层供应端取消回执未断言。自有 PID 身份按注册创建时间和本轮路径核查，不操作他项进程。随后只读筛查本轮 native 路径下的原生模型/服务进程，无匹配在途进程；私有 stdio app-server 的关闭凭据单列保留。

证据分开存放：`runtime/DEADLINE_GATE_READBACK.json`、`runtime/DEADLINE_OWNED_STOP.json`、`runtime/DEADLINE_GOAL_PAUSE_READBACK.json`、`runtime/WATCHDOG_FINISHED.json`、`runtime/GOAL_FINAL_SUPPORTED_READBACK.json`。外层受支持 get_goal 再读同一 Goal 为 paused；没有仅凭本机日志代替远端状态。

保护范围以真实 R009 入口为基准核查，原有 missing recovery helper 保持原状，未恢复旧文件。没有三维/Pharos、C064、分叉、canonical/control、PR91 或他项服务操作。最终增量提交的范围与远端回读见 `delivery/FINAL_CLOSEOUT_*`；其最后回读回执本地保留，不为归档自身递归制造提交。

不自动 R010，不重置时钟，不派新研究或审查。R008 native memory 缺项与本轮真实审批拒绝保持原记录，没有绕过审批。
