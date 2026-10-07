# C015 complex-k source：冻结恢复入口

本有限任务已完成公开作者预印本的全文获取、相关唯一性证明读审及复频向固定正实频移植的实际反检验。期刊最终正文未取得；AIMS 的访问限制和空 PDF 导出均已保留，不把 arXiv v1 冒充期刊修订版。

先读 RESULT.md 与 SOURCE_AUDIT.md。核心结论是差异域 Dirichlet 谱障碍；`k0+iε` 的一阶边界误差可精确抵消复频能量项。球例、参数导数兼容和浮点常数检查是辅助分析，既不是两个物理障碍，也没有增加原题测量。原题仍 UNRESOLVED，未提交 native verifier，未启动其他模型或子代理，未运行 Lean。

原 PDF：arxiv_v1.pdf；完整提取：arxiv_v1.layout.txt；关键页面目视：arxiv_page-06.png、arxiv_page-07.png。所有下载均另有原字节和 HTTP 回执。最终期刊版若日后合法公开获得，应先复核 pp.6–7 对应的纯虚轴、平面波末步和点源位置表述；在此之前不要把本次 v1 缺口归于最终版。

`check_ball_limit.py` 用现有 Python 实际运行完成，结果 `BALL_LIMIT_CHECK.json`，15个有限算术点，exit 0；没有将有限检查冒充解析证明。可重跑该单文件辅助计算，但并非需要再次启动数学验证或重新抓取来源。

所有新输出仅在 `.runtime/c015_complex_k_source/`。Git、公开文件、Goal、B、PR/Issue、环境/安装/模型配置均未改动。可见 Astra/ultra，effective backend UNVERIFIED。
