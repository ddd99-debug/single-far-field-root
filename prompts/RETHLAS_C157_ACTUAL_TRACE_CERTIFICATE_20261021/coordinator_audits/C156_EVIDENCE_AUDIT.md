# C156 证据与执行范围独立阅读

本文件是网页总控的独立阅读说明，不是新增原生数学核验、后台执行证明或完整平台审计。根分工另行保存机械字节核对结果；两者应一并阅读。

## 1. 固定对象和已核对的绑定

数学提交：`45b63bbf8853cefa8f2727c9f4475d41e7e1e1ec`。

终场提交：`e2acc899f115ab08c6be19909db4627e27656183`。

本分工读取根分工从以上固定提交取得的原始文件，包括完整冻结证明、声明、请求、真实 native prompt、真实响应、原生报告及最终 argv/能力记录、角色表和终场回执。没有重新回读这两个提交的每一新增路径，不能将历史 221+18 路径回读叙述写成网页评估本身逐条重做的结果。

从实际 `NATIVE_REQUEST.json` 解码后重新计算：

| 对象 | UTF-8 字节数 | SHA-256 |
|---|---:|---|
| statement 字段 | 5695 | `8488eb8b26d8100e3efa40b05fda9a3081a0913db8146aa11edfed2aa5deb3a0` |
| proof 字段 | 290450 | `471301ab87d5faeeb34365565b07940db12632d4af0bca33925ae7891f77787b` |
| NATIVE_REQUEST.json 原文件 | 306856 | `c01f1f26a678795737b2a370b8028515eb7a5a9b09f0adf33448ac705154660a` |
| native_report/verification.json 原文件 | 1459 | `7e4353447247e248ba2b4da57c53d98777d6f710c122dfe369c17082640d251a` |

这些与 `ACCEPTANCE.json` 的精确绑定吻合。请求真正消费的字段是 statement 和 proof；附带请求描述的 accepted_if_correct 不能单独替代 native 实际输入，当前确有实际完整 proof 字段和实际 prompt 支持。

## 2. 原始 prompt 与换行归一化必须分开报告

实际保存的 native prompt 为 302832 字节，SHA-256：

`d45f255f650b5657e2255e2e2f7a39c1f8ed3fd5b55b2e0ae08f1f9d7110708f`。

它含 6568 个 CRLF。只把 CRLF 换为 LF 后为 296264 字节，SHA-256：

`ea8ccedd2ec6a6523ed86dfee0eb9413eb8b0e25a8d7a7c8bee0fe7270ae1fc5`。

这与 `ACTUAL_PROMPT_BINDING.json` 的预期 stdin 长度和哈希一致。归一化后的 prompt 内同时含有请求的完整 statement 与完整 proof 精确文本。原文件不能称为逐字节一致，归一化后绑定一致也不应被降格为“未送入完整证明”。原稿对此区别记录准确。

`ACTUAL_RESPONSE.json`、原生 `verification.json`、`report_payload.json` 的原文件序列化不同；解析后的三个 JSON 对象相同。`ACCEPTANCE.json.actual_return` 绑定的是原生 `verification.json` 的 1459 字节版本。不同路径的字节数和哈希不可混称。

## 3. 实际原生核验的内容

原生 run id：`20261021T015650Z_8488eb8b26d8`。

真实返回 verdict 为 `correct`，critical_errors 与 gaps 为空；独立报告明确限定 S1–S5：物理等价/单射、完整 Hankel 系统和有限候选、压缩辐射核/值域限制、严格几何条件下的全壁系列与完整尾、同候选球壳校准，以及这些限定失败分析。

实际报告和接受映射均明确排除：A156、原四次体新增物理排除、实际非零 Hankel 残差、整个位似族、T_QN、一般 CB、新 Xi 区间、中部到达、复 J 构造及 Lean。

因此证据级别可以写为 **RETHLAS_VERIFIED_NONFORMAL，绑定冻结 S1–S5**。不能写为完整目标已证，也不能把未审后续机制继承为 correct。本轮最终报告没有发现另行宣称的新作者事后数学推进。

核验报告写明完整 proof 及内联依赖的 68 条顺序检查记录，并报告独立精确算术 15 项通过。读取算术程序可以说明复核了哪些恒等式；它没有计算一个四次体存活本征块，更没有计算完整实际远场残差。非形式检查仍保留通常的推理错误可能性。

## 4. 作者/核验器分离与角色上限证据

角色表登记一名 author 和一项后续 verifier_review_001。作者 thread id 与核验器 run id 分立；送审请求记载作者已完成，并要求核验角色分离。

最终实际 argv 与只读能力探测保留：

- `multi_agent=false`、`multi_agent_v2=false`；
- `agents.enabled=false`；
- activation-local verification MCP 路径和 cwd；
- 配置 model 为 `gpt-6-astra`、effort 为 `ultra`、tier 为 priority；
- 只读能力探测没有发送模型请求。

原 native builder 所带绕过审批/沙盒参数在最终 argv 中被移除，`removed_native_builder_bypass_flag=true`、`permission_override_added=false`。实际最终 argv 中未保留该参数。不能把 builder 的原参数误当作最终生效参数，也不能把这项移除误读为授权绕过。

报告称核验期间没有派发模型助手，阶段实际角色上界为 2。作者配置也关闭递归派发，且禁止作者直接调用审查服务。这些是支持角色控制的本地材料；后台提供者内部请求和真实模型实例身份仍被明确记录为 UNKNOWN，不能由请求的 model 字段推出独立后台鉴证。

## 5. 拒绝记录的含义

`failed_checks.jsonl` 保存两个 native theorem-search 请求因需要 approval 而 session policy 为 never 的拒绝。这是操作拒绝，没有被当成定理错误。核验报告称随后使用获准的公开网页回退读取原始论文和 NIST 公式，并没有更改共享服务或权限策略来重试被拒工具。

该事实应在执行诊断中保留。它不削弱本轮已经明示证明并实际读取的 S1–S5 绑定，也不能因出现 `failed_checks` 文件就把数学 verdict 改为 wrong。网页评估本身不继承用户本地尚未具备的权限。

## 6. 收尾证据和可知边界

终场回执的最后观察时间为 `2026-10-21T02:16:09.334931+00:00`（北京时间 10:16:09）。登记的作者、核验包装进程及自有守护均按 PID 加创建时间检查为 `NOT_PRESENT`，native in-flight 为 0。旧 Goal 最后只读观察为 paused，mutation_requested=false；没有启动下一轮。

此记录是 C156 终场时的历史观察，不是网页总控对用户设备进行新的实时进程检查。不要把它写成“所有后台提供者内部任务均已证明结束”；回执自己的 provider_internal_requests 仍为 UNKNOWN。

数学归档全回读记录在独立终场提交内，回执绑定其 SHA-256 `004bb517ba240f94e75fe1f48091e20325d765bceaa0bf17b8af40953b06c533`。用户报告的数学 221 路径及终场 18 路径全回读，应与此历史回读和根分工索引核对共同陈述。上传完整性不改变数学接受范围。

## 7. 供下一轮沿用的执行结论

本轮没有发现 C152 那种可见的递归多角色越限重演。下一轮继续使用最终 argv 后检查、递归派发关闭、原生在途上限 1、完整 statement/proof 输入绑定、作者与核验者分离，以及自有 PID/创建时间级收尾。不能仅复制旧角色表而不检查实际最终配置。

本文件未执行用户本地进程控制、未恢复旧 Goal、未写 GitHub、未启动新的 native 核验，也没有对保护对象作修改。
