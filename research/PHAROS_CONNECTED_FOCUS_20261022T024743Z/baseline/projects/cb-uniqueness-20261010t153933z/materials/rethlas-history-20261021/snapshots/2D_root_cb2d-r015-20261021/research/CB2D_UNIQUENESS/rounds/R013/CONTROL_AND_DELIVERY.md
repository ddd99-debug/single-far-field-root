# R013 身份、真实派发与固定交付

本文件在数学交付阶段生成；实际停止在后续 CONTROL_STOP.md 中以接口回执确认。
不以生成文件、审查者返回、hash 或 CI 声称数学/控制成功。

原 main、problem、Goal 均以本机支持的原生接口核验；见
runtime/ENTRY_BINDING_CHECK.json、ACTIVATION_BINDING.json、
GOAL_ACTIVATION_READBACK.json 及真实 native `thread.started` 回执。
沿用原 Goal 的 createdAt 和 objective，R013 新窗口单独绑定：
`CB2D-R013-20261020T074014Z-06ec3192`，07:40:14Z–13:40:14Z。
初始准备和一次受阻读取包含在该窗口，未另起或重置计时。
Goal 原始文字中的旧 R001 窗口不作为 R013 时间额度。

作者以原 main 加 A/B/C 运作，A/B 为新上下文，先各自冻结首稿才交换；
成熟有限性对象由两个全新非作者 R1/R2 在空出的席位独立重建。
四个并发身份上限由登记包装在派发锁内检查；没有新替代总主控。
所有实质提示在 input/prompts 中先保存，运行前 hash 在 PROMPT_MANIFEST 和 DISPATCH 中，
真实可见传输在 ACTUAL_VISIBLE_PROMPT.md，VISIBLE_DISPATCH_AUDIT 逐字节比较。
请求/原生 turn context 均为 gpt-6-astra/ultra；backend 权重 UNKNOWN。
保持本机原审批流程和隔离包装，不购买、不升级、不修改共享模型/服务配置。

已固定并回读：

| 阶段 | 固定提交 |
|---|---|
| 原字节输入与真实绑定 | `d992a00e7a2eb23cca1081efa1634809507caf60` |
| 首轮作者实际数学 | `f6749272e7afcb207278a5114dba91e9baa00b37` |
| 第二轮数学与后续真实派发快照 | `9cb5490dc30d1c1116d1f5532a89cb013e840430` |

本次完整审查、最终裁决与总报告的固定提交由
delivery/MATH_FINAL_003_PUBLICATION.json 记录，并以同一 commit 的 GitHub raw API
逐文件对比原字节。回读由 REMOTE_READBACK.json 保存，失败初报和重试回执不覆盖。
最终控制记录随后单独增量提交和回读，不需要重新启动数学或模型。

独立收尾沿用已验证的允许接口路径，代码为 runtime/production_watchdog.py：
到最大截止或数学交付后的有界 CHECKPOINT 请求，先锁门关闭派发，
按 PID+创建时间仅处理本次自有登记任务，再对同一 Goal status-only paused 并 get 回读。
每项都有独立凭据。离线则 PAUSE_PENDING，重连只补暂停/回读，不补时。
它不依赖数学 main 最后回复。没有改数据库、共享服务或旧项目控制。

保护检查以实际入口字节为准，包括入口已有的 R012 三文件修改和 recovery helper 缺失；
这些不是本轮改变，不恢复、不暂存。每次发布核对全部旧 R001–R012 与 recovery 文件集和 hash。
基线后的提交路径仅允许 R013，分支 `root/cb2d-r013-20261020`。
三维/Pharos、C064、分叉、canonical/control、PR91 和他项服务均非目标。

本轮失败也保留：历史索引输出截断不算全文阅读，实际补读另记；
首稿 native TLS/ordinal 警告、来源超时/环境不可用、原 memory/search 拒绝和缺项均未改写成功。
R013 固定文件归档不是 native memory 追加成功。真实公开工具证据不导出隐藏推理，
第三方全文 payload 只本地保留并记录省略 hash；原作者数学和派发完整保留。
本轮未调用整题验证，未制造 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。
