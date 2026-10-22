# 人类可读报告中的运行计数说明

新报告 human_report/md/cb-uniqueness-20261010t153933z_2610110234.md 的 Brief 原样列出当次 pharos usage 输出，包括 worker deaths=7（max×3、max2×4）和 API errors=2。这些是采样器的原始指标，报告正文未展开其判定规则。本说明补足解释，不改写该报告、采样器数据或部署代码。

安装部署 revision 为 aa0b72e4a7211311a3156ef7d993cd3be9f57445。pharos/orchestration/usage.py 第 93–98 行对相邻采样中某 worker 从 alive=true 变为 alive=false 就加一；它不检查退出原因。因此该名称不区分正常轮次结束、计划内停止和故障。本项目保留了完成的轮次报告、main 的 graceful-stop/提交时段记录和实际 stopped 状态，不能把数字 7 直接解释为七次意外崩溃。

API errors=2 已在本项目查明为签名误报。pharos/orchestration/health.py 第 24–29 行的未加词边界的 `quota` 分支匹配了证明中的普通单词 `quotation`，分别出现在 max 第三轮和相应 verifier 完整日志中。17:27Z 的限定项目检查未发现其他 API 失败签名；后续实际验收返回和完成报告也已保存。证据为 integrity/control_notes/API_METRIC_FALSE_POSITIVE_20261010T1727Z.md。这个计数不构成两次后端请求失败的证据；计数器和代码均未修改。

报告中的 token/elapsed/pressure 数据属于其当次采样；较晚的交接读回另存于 integrity/control_notes 证据中，不把二者当作同一时间的最终累计值。CLI 未返回货币金额，未估造花费。两次非 Pharos helper 的控制归属例外独立列明，不以 OS codex 进程探针替代真实内建 agent 状态读回。

实际最终归档、远端逐文件回读、Goal 暂停和所有项目 actor 停止仍由 ops 使用真实控制并读回确认；上述统计不替代这些完成证据。
