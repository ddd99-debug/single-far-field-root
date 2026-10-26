# W4 独立终场回执

数学结论见 [数学包 RESULT](../mathematics_001/RESULT.md)：W4_FINITE_HALF_BLOCK_PROVED，事实 bd62f7fad5a34b2f，限于明示历史前件。一般 CB、无限重复和第二个可负担半块未解决；历史源 native 登记仍 BLOCKED。

本回执与冻结数学包分离，记录真实执行、可见用量、原生 Goal 暂停和本项目实际退出。文件的存在不自动表示所有进程已停；以下真实状态记录分别判断。

| 事项 | 原始记录及含义 |
|---|---|
| 启动八名有用角色 | [初始执行回执](control/INITIAL_DISPATCH.md)，四名工人和四名助手的原始日志及交付物；续读会话不另计同时角色 |
| 唯一独立审查 | [派发回执](control/GATE_DISPATCH_RECEIPT.md)，one native fact_submit、精确哈希、真实 run 和非作者 session |
| 阶段停止依据 | [STAGE_STOP_EVENT](control/STAGE_STOP_EVENT.json)，PROBLEM §9(a) 完整候选审查结束且正确性事实写入 |
| 研究角色退出 | [暂停前工人状态](WORKERS_BEFORE_PAUSE.txt) 和 control/MAIN_ACK.json；均为实际状态快照，不以 PID 标签代替运行证据 |
| 原生 Goal 暂停 | [MAIN_NATIVE_PAUSE](MAIN_NATIVE_PAUSE.json) 记录受支持 native API 的 before/after；[GOAL_PAUSED_READBACK](GOAL_PAUSED_READBACK.json) 是 main 的独立状态读回。未生成时不宣称已暂停 |
| 最后停止请求 | [STOP_REQUEST](STOP_REQUEST.json)，只指向 cb-w4-halving-20261024，保持其他项目和旧 Goal |
| 真实退出结果 | [STOPPED](STOPPED.json) 由既有无模型 guard 生成，包含 native pause、进程操作和剩余所属进程；只有零剩余且无 pause error 才可称完成 |
| 停止后字节回读 | [TERMINAL_COMPLETE](TERMINAL_COMPLETE.json) 与 STOP_RECEIPT_SHA256SUMS/STOP_RECEIPT_READBACK.txt，由短暂无模型回执脚本在 guard 完成后核对；若失败保留 TERMINAL_INCOMPLETE.json，不伪称成功 |

最终退出前的可见用量保存在 [USAGE_BEFORE_FINAL_STOP](USAGE_BEFORE_FINAL_STOP.txt)，该快照在 Goal 原生暂停后、main 退出前取得；停止后追加 USAGE_AFTER_STOP.txt。pharos usage 的输入包含缓存 token；不能把总输入误当全新输入或账单。金额和未暴露的底层服务身份为 UNKNOWN。没有数学计算作业。监控记录的 API-error 四次均为文本文字误匹配，worker-death 计数来自正常要求的 graceful stop，详见 [行政错误记录](control/ADMIN_ERRORS.md)。

阶段开始到最后数学核验期间，模型/努力级均沿用现有授权设置；没有购买、换账号、修改审批或全局变量，没有外部发布或旧项目恢复。声明核验的 correct 与事实写入成功只属于本次新的 W4 命题，历史源登记没有重放。

终止流程使用原已提供的 exact-project stage_control.py 原生暂停接口及 stop guard。main 的短暂停调用无模型、无数据库手改。最后一个无模型回执脚本只请求已授权停止、复制/哈希原始回执并退出；为在 main 被终止后完成回读，它在部署 ops 目录运行，CODEX_HOME 仅在该子进程中移除，没有改变全局配置，也不启动任何研究或模型。

当前阶段没有后继派发。根协调若要继续，应另行明确新端点任务或其他有限核查。操作员保留最终完成声明与后续选择。
