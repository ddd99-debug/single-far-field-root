# C153 原生接受与执行证据的独立总控核对

日期：2026-10-20 UTC。用途：C154 提示词准备阶段的证据审读；不是新的数学原生接受、后端审计或用户机器实时状态查询。

## 1. 读取范围与结果

实际消费根总控本次已取得的四组完整 GitHub fetch 记录：

- initial_sources.json：4 个对象；
- review_sources.json：9 个对象；
- operational_sources.json：5 个对象；
- return_sources.json：2 个对象。

合计 **20 个不同的不可变对象、641,010 字节**。每项重新从 API 返回的 UTF-8 内容构造原字节，计算 SHA-256 和 Git blob SHA-1，并与 API blob 身份、本地原字节逐项核对。19 项另与终场 OBJECT_INDEX 的固定提交、完整路径、字节数、SHA-256 对上；索引自身不自哈希，已核其 API blob 和本地原字节。

**173 项明确限定的字节、身份、范围与时序检查全部通过。** 详细逐项输出、全部原件 URL 和哈希在 EVIDENCE_VERIFICATION.json；可由 verify_evidence.py 重算。检查数量不是定理数量，也不等于完整软件实现或整个归档的审计。

本次读取数学提交 7c5dbf5918ec50e930b9e90f4786c6d560f41dd3 的 16 个对象，终场提交 75d65f31604dbba429741c391a7322c8f797fc42 的 4 个对象。

共同 activation 路径：

research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/publication/archives/

## 2. 原生接受的精确绑定

实际 run：

20261020T165812Z_85d92e266bfe。

实际 NATIVE_VERIFICATION.json 的 verdict 为 correct，critical_errors 和 gaps 均为空。ACCEPTANCE 中恰有四项接受，且其 accepted/excluded 数组与终场操作回执一致。结论限于实际逐角高频渐近、固定方向全比例充分高频排除、该范围内完整迹空间的逐对严格分离和固定方向全正频有限性。

| 对象 | 字节数 | SHA-256 |
|---|---:|---|
| NATIVE_REQUEST.json | 159098 | 81d8023558d46647e5dd6d91c04ec287d9f9ade3ebc3ef95d0fe481e544d047e |
| STATEMENT.md | 4191 | 85d92e266bfe7136938c5f836e792c5d42982b10ab00c5a7023641424dca9e55 |
| 归档 PROOF.md | 153143 | 7ad24b4542f9e7581381bdfb458b013c3982c772bcaaf77a5a3126ab1c0c533a |
| NATIVE_VERIFICATION.json | 1781 | a473e247fbb6d9adf462e6d13b9301fb779a962beef5380eba35f3323ecd6946 |
| ACTUAL_RESPONSE.json | 1783 | 85dfa2bb5ff280bc05ecae623dcef7cff989c0084e3cc31a3bea6ac8b959a0b1 |
| ACCEPTANCE.json | 2779 | 1ad673ea96c757392525ac8dd8c840e9068d954e715b99b7e301b32c7a7a90d2 |

请求只含 statement 和 proof。请求、实际输入绑定、返回绑定、角色审计、范围纠正、操作回执中的 run ID 相同。ACCEPTANCE 的请求、陈述、归档证明和原生返回哈希均与实际取得的对象相符。NATIVE_RETURN_BINDING 同时绑定请求和原生返回，记录 HTTP_used=false、actual_native_return=true、semantic_match=true。

### 两种换行差异

第一种是实际请求 proof 与归档 proof：

- 请求解码 proof 为 150,001 字节、LF，SHA-256 为 a587a96d4c7cfb297048ab58374a49f9884f41964521285dd89673d2ab47e6e1。
- 归档 proof 为 153,143 字节，含 3,142 个 CRLF。
- 两者仅有逐行 LF→CRLF 转换，全文规范化后完全相同。
- statement 请求原字节与归档完全相同。

所以不能写“proof 文件与 wire 原字节一致”；准确表述是“完整文本一致，换行转换和各自对象身份已明确绑定”。

第二种是两份返回：

ACTUAL_RESPONSE 的原字节恰等于 NATIVE_VERIFICATION 后追加一个 CRLF；JSON 解析结果完全相同。索引分别保存两个正确的原字节哈希，未将其误报为同一个文件。

ACTUAL_NATIVE_INPUT_BINDING 记录实际 prompt 为 157,556 字节、SHA 861373476a2622a1b0e52f51695348accb08b4b12f073684d1b508c72b32f7d5，且 actual_consumed_builder_equality=true。本次 20 对象审查没有另取完整实际 prompt 或重建 builder 实现，因而将这部分精确标为已读取的归档绑定，不能宣称独立复跑并验证了全部原生实现。

## 3. 能力门与实际配置：纠正记录优先于早期预检

16:42:40 的 EFFECTIVE_NATIVE_CAPABILITY_GATE 是没有 native 子命令追加配置时的预检。它记录：

- multi_agent=false、multi_agent_v2=false；
- agents_enabled=false；
- 请求 gpt-6-astra / ultra / priority；
- 激活目录内 MCP 路由；
- 该预检没有模型请求或线程启动。

17:02:50 的 EXECUTION_SCOPE_CORRECTION 明确记录：原生 build_codex_command 追加子命令级 --config model_reasoning_effort=ultra 后，子命令配置向量覆盖了 wrapper 的全局 -c 向量。

最终可以保留的事实是：

1. 两个独立的 --disable multi_agent、--disable multi_agent_v2 开关仍记录为实际生效。
2. agents.enabled=false 在实际 native exec 中没有建立；匹配的配置读取为 null。不得继续宣称它生效。
3. 实际 MCP 路由到了原安装的 verification_agent 服务，不是 activation-local 副本。
4. 实际写入的是与本次 run ID 一致的新默认 memory namespace：
   C:\Users\dell\src\Rethlas\agents\verification\memory\20261020T165812Z_85d92e266bfe。
5. priority 的实际生效状态为 UNKNOWN；后端模型身份和 provider 内部峰值同为 UNKNOWN。

原冻结 proof 开头曾断言 agents.enabled=false 已实际禁用。原件没有被改写，后继纠正明确撤销了该执行断言；数学接受没有据此扩张。C154 不能直接继承那句旧执行文字。

下一轮应使用包含原生最终子命令参数的实际配置核对，不能用省去追加 --config 的预检代替最终调用。这里只提出防止重复同类偏差的要求，不推定某个额外参数可用，不修改共享实现。

## 4. 角色与原生通道的可见边界

EXECUTION_ROLE_AUDIT 记录的研究阶段为总控加一名作者，审查阶段为总控加一名原生核验，均为两个可见角色；记录观察到的递归模型后代为零、native 在途峰值为一。作者 turn 于 16:57:21.103193 UTC 完成，app-server 退出 0，派发前只读状态 notLoaded；native 于 16:58:12.235975 UTC 开始。

这些记录支持“没有再次观察到 C152 的递归多角色超限”，不支持证明 provider 内部的全部请求数或全局瞬时峰值。归档也主动将 provider_internal_request_peak、backend_attestation 保留为 UNKNOWN。

client header 可见 gpt-6-astra / ultra；该 header 自身明确不是后端服务证明。tokens_reported=215975 也被标为不是账户用量归因，不能据它推断真实后端、计费或角色数。

NATIVE_IMPLEMENTATION_BINDING 列出 15 个源实现/配置文件的复制身份，并记录 all_copied_bytes_identical=true。本次审读了该 manifest，没有获取和重新逐行审查这 15 份实现，也没有重算本地机器上的原文件，因此不能把该记录说成全实现独立审计。

## 5. 客户端协议修正不等同于人工拒绝

16:33:22 的 CLIENT_PROTOCOL_CORRECTION_001 将事件分类为 LOCAL_CLIENT_UNSUPPORTED_ELICITATION_NOT_A_RECORDED_HUMAN_DENIAL：记录称客户端未检查请求便对所有 MCP elicitation 返回 JSON-RPC -32601，模型因此看到泛化的 rejected 提示。

该记录明确保留初始异常，区分其与已记录的人类拒绝或自动审批拒绝，并在同一作者线程补足既有协议支持，未重置时钟。它声明没有修改共享配置、sandbox、权限、服务器实现、模型设置或账户。

本审查确认这份纠正原件及其身份，未复跑客户端、未独立重审所有 elicitation 或整份 controller 代码。不能据此泛化为以后任何 rejected 都可忽略；必须根据当次真实请求和拒绝来源判断。

## 6. 收尾权限错误和退出状态

关键时点均为 UTC：

| 事件 | 归档时点 |
|---|---|
| 作者完成 | 2026-10-20 16:57:21.103193 |
| 原生开始 | 2026-10-20 16:58:12.235975 |
| 原生返回完成 | 2026-10-20 17:05:47.172279 |
| 接受映射写入 | 2026-10-20 17:06:16.935113 |
| 旧 Goal 只读观察 paused | 2026-10-20 17:11:40.011247 |
| 数学包回读回执 | 2026-10-20 17:15:41.622311 |
| deadline archiver 正常关闭记录 | 2026-10-20 17:16:21.321467 |
| 登记自有进程最终查询 | 2026-10-20 17:20:20.174241 |

WATCHDOG_CLOSE_STDERR 原件为 1,073 字节，SHA d0773eecad7b8c0dc5b35bbe4eafd4575537d6f4fdb3e51dd1754c407bd907e0。它确实显示读取 WATCHDOG_CLOSE.json 时的 PermissionError [Errno 13]，与 FINAL_OPERATIONAL_RECEIPT 绑定一致。

watchdog 没有生成预期的正常 CLOSED 回执；初次收尾脚本因期待两个 CLOSED 回执而触发 AssertionError，这些均未隐藏。权限错误的根因仍是 UNKNOWN，也没有借此改变权限或重新启动研究。

最终独立于正常 CLOSED 文件的查询记录共有 9 行，涉及 8 个不同 PID（一个作者 PID 在登记中重复出现）。每行均携带预期 creation_time，状态 NOT_PRESENT、open_error=87。两项非模型控制进程也都不在；操作回执 native_verifications_inflight=0。应表述为“最终归档的创建时间绑定查询确认本轮登记对象已退出”，不能把它改写成本次网页重新实时查询了用户机器或知道 provider 内部没有任何未知请求。

旧 Goal 最后只读状态是 17:11:40 的 paused，mutation_requested=false。收尾回执仍报告没有 Goal 变更、没有下一轮、没有新 closeout 模型请求。上述都是归档观察，网页总控不应把时间刷新为本次查看归档的时刻。

## 7. 远端回读范围

本次实际审查了终场内保存的数学包原回读凭据，其 SHA 与操作回执一致。该凭据报告数学提交共有 281 个新增路径被原字节回读，所有行 exact=true。

本次 20 对象中有 16 个属于该数学提交。这 16 个与旧回读凭据的提交、完整 remote_path、字节数、SHA-256、Git blob SHA-1 全部再次对应。

这不意味着本次重新下载了其余 265 个数学路径，更不意味着本次逐一重新回读了所有终场新增路径。其余路径的原回读状态属于已读取的历史回执证据。本次没有遍历原始完整日志、native memory、所有执行脚本和省略的来源图像。

## 8. 可交付结论

已得到足以支持准确表述的证据：

- 真正的原生 correct 返回与四项冻结声明、实际请求和接受映射有一致绑定。
- proof 的 LF/CRLF 转换和返回末尾 CRLF 差异均可精确复现，不应掩盖或误称字节完全相同。
- 实际能力和路由偏差有后继纠正；后端、服务档位、provider 内部峰值与 agents.enabled 的不确定性保持显式。
- watchdog 收尾错误有原件；最终登记对象退出和旧 Goal paused 各有准确的历史只读时点。
- 没有证据把 C153 升格为 Lean 证明、全频无例外唯一性或一般 CB 完成。

完整审查只围绕明确的 20 个不可变对象和其中的可复核绑定进行。没有重开 C153、调用新核验、写远端或新增研究角色。
