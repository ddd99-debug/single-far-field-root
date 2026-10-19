# R009 MAIN001 — 真实工具限制

2026-10-19，同一原 problem。本轮 memory_init 被真实自动审批拒绝，完整返回为 MEMORY_INIT_RETURN_001.json。原请求只初始化同一问题并声明保留历史，不重试 R008 失败追加。

一次针对本轮非辐射源/正核接口的原生 search_arxiv_theorems 请求也被拒绝；原文先存 SEARCH_REQUEST_001.json，真实返回存 SEARCH_RETURN_001.json。两次返回均为：

“Automatic approval review failed: Selected model is at capacity. Please try a different model.”

没有选择其他模型、重试这两个动作、换通道或直接写 memory。没有以 web 重放被拒绝请求；没有导入未读外部定理。后续证明以本地准确原件及明示的直接计算为据。此拒绝不是数学否定。

依本轮明确授权，数学文件继续保存。native memory 初始化/追加本轮成果未完成，未调用后续 memory_append 或 branch_update；不以普通结果文件冒充 MCP 成功。

初始合并输出在 TASK 中段发生显示截断，随后 USER_INSTRUCTION/TASK 单独全文读取；MATH_AND_SOURCES 也单独全文读，不能把被截断的初始输出当作独立全文证据。局部 rg 检索仅定位，不算证明阅读。

无新模型/子代理、Goal、Git、控制、服务、权限或付费操作。requested gpt-6-astra/ultra 来自本轮授权；后端权重身份 UNKNOWN。
