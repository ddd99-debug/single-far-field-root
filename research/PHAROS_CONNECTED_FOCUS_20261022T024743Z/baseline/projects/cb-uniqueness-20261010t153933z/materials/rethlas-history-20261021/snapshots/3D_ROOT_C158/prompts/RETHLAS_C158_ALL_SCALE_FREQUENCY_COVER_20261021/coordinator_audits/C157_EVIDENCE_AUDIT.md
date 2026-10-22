# C157 证据绑定审查

日期：2026-10-21。结论：**已取得范围内的证据绑定检查通过；未取得的对象和未执行的核验明确保留。**

本审查只读取当前工作区已经保存的 GitHub 工具返回、归档文件和 manifest；没有联网，没有改动 GitHub，没有调用 native verifier，没有读取或修改实时 Goal，也没有增加子角色或重跑数值节点。它检查“审了什么、实际返回是什么、接受绑定到哪些原字节”，不把证据一致性另称为数学独立核验。

可复跑命令：

```bash
python c157_assessment/verify_c157_evidence.py
```

结果保存于 `C157_EVIDENCE_BINDINGS.json`，状态为 `PASS_FOR_ACQUIRED_SCOPE_WITH_EXPLICIT_UNREAD_OBJECTS`。

## 一、本轮实际取得了哪些内容

检查的保存工具响应为 `initial_sources.json`、`core_sources.json`、`evidence_sources.json`、`numeric_sources.json`、`ops_sources.json`，以及大文件回退响应 `large_input_blob.json`。

| 统计口径 | 数量 | 准确含义 |
|---|---:|---|
| 保存的 fetch_file 尝试 | 52 | 包含一次返回空正文的失败 |
| fetch_file 成功取得非空正文 | 51 | 对原 UTF-8 字节重新计算哈希 |
| fetch_blob 成功恢复 | 1 | 恢复前述同一失败对象，不新增研究结果 |
| 取得正文的不同远端对象 | 52 | 以固定提交与远端路径去重 |
| 与总 manifest 匹配的不同远端对象 | 51 | 字节数、SHA-256、Git blob SHA-1 全部相等 |
| manifest 自身 | 1 | 单独核对本轮工具返回的 Git blob SHA-1；它按设计排除自身 SHA-256 项 |
| 上述 51 个对象对应的逻辑索引项 | 53 | 存在同一远端对象的逻辑别名，不重复算回读对象 |
| 不同内容 SHA-256 | 51 | 作者 statement 与提交 statement 是不同路径下的相同内容 |
| 取得对象总字节数 | 2,912,715 | 不含保存工具响应外层 JSON 的额外开销 |

总 manifest 有 **628** 个逻辑索引项。本轮没有重新取得全部 628 项。冻结送审包的 FILE_MANIFEST 有 **131** 个不同相对路径，本轮取得并独立匹配其中 **27** 个。native evidence map 有 **38** 个对象，本轮取得并匹配其中 **7** 个。原 native 报告称它检查过全部 131 项；那是原审查的执行记录，不能替换成本轮重新检查了全部 131 项。

所有取得对象的固定提交、远端路径、原字节数、SHA-256、Git blob SHA-1、本地路径、换行计数及获取方法都列在机器可读绑定文件中。此审查没有执行换行规范化后再比较哈希。

### 大文件空正文与恢复

`math/FREQUENCY_FIELD_EXACT_INPUT_005.json` 的初次 `fetch_file` 返回 `isError=false` 和正确的 blob 元数据，但正文长度为 **0**；它未通过内容取得条件，不能算回读成功。

随后已有 `fetch_blob` 返回恢复了完整 **1,600,091** 字节，独立计算得到：

- SHA-256：`fa372deb500f78a7bbcb54513bd92edb05ef76d9464f57ef262f5e6c0d9986c5`
- Git blob SHA-1：`b6baa26da0d9646144e7f23830cd2521b4149549`

二者与总 manifest 一致，本地精确输入也与该返回原字节相同。不能把空正文失败隐去，也不能把“大于 1 MB”本身当成已经证明的 API 失败原因；这里记录的是该 1.6 MB 对象发生的实际失败及恢复。

### 一个本地落盘换行差异

新读到的 `native_actual/mathematical_memory/failed_checks.jsonl` 工具响应为 **656** 字节，末行是 CRLF；当时本地 fetched 镜像为 **655** 字节，末行是 LF。已确认只差这一次 CRLF→LF 转换，并按父任务允许，使用保存的原工具响应正文恢复了本地镜像。远端没有改动。

修复后的 SHA-256 为 `a70166830d7717511dbfea0d3351653e204d16ed396b82d5778556e6b9971c3c`，与 manifest 匹配。修复前后哈希和字节数保存在 `evidence_materialization_repairs.json`。这是本地镜像修复，不能据此声称 GitHub 原件发生过修改。

## 二、作者证明到实际送审内容的精确绑定

以下检查直接使用字节，不依靠 `author_proof_prefix_bytes_unchanged=true` 等自述字段。

| 对象 | 字节数 | SHA-256 |
|---|---:|---|
| 作者 `math/PROOF.md` | 57,061 | `dac993d007b837aea6a7050703dbc6cdb6fed3a8120fb14d2720986b2fbc4028` |
| `SUBMITTED_PROOF.md` | 66,194 | `487132f1c950fbcd3212096a6f91eb42e856cd5429c7986dce5a75f6cb357d87` |
| 作者及提交 statement | 1,149 | `982b7f5675163636e1abca9cf2c90477ef0f0cdee65fc336375c6b77b2c156e9` |
| `REQUEST.json` | 69,874 | `a8a85f346d7eb710f2ba42888856299589430aa4cbc94fb3f6d87856a9224ee4` |
| 实际 stdin prompt | 67,462 | `ee5235e205bb4cd2614b99ee8cca84ed0cb94575afcee6f174e6288809a40fde` |

实际验证结果：

1. 作者完整证明是提交证明的**原字节前缀**；后者额外附加 **9,133** 字节，没有改写作者前缀。
2. 作者 statement 和提交 statement **原字节完全相同**。
3. 解码 `REQUEST.json` 后仅有 `statement`、`proof` 两个字段；各字段重新编码为 UTF-8 后，分别与对应提交文件原字节完全相同。
4. 请求文件哈希与 `SUBMISSION_BINDING`、`NATIVE_RETURN_BINDING` 同时一致；statement 和 proof 的字段哈希也同时一致。
5. 实际 stdin prompt 可以由固定 run id、提交 statement、提交 proof 和已读取的固定包装文本**完整逐字节重建**，并与 return binding 的 stdin 哈希一致。

因此，“作者稿”“加上完整依赖的送审稿”“解码请求”“实际输入文本”之间没有发现字节偷换。

### saved_prompt 的严格边界

`NATIVE_RETURN_BINDING.json` 另存了一项 `saved_prompt_sha256`：

`29c2ce554904f6c716bf5287655ef466e462fe2ad786cdeb17349ea1ff087853`

它与实际 stdin 哈希不同，记录中的 `saved_prompt_raw_equals_stdin` 为 `false`，并说明 Windows 文本写入可能转换换行。本轮**没有取得 saved_prompt 对象的原字节**，只读到这项元数据。

因此本报告只确认实际 stdin 的完整原字节绑定，**不声称 saved_prompt 与 stdin 在 LF/CRLF 规范化后相等**，也不把记录中的“可能转换”升级为本轮已验证的差异成因。若未来需要这项额外等价结论，必须实际读取 saved_prompt 对象再作比较。

## 三、实际 native 返回与接受范围

实际核验 run id：`20261021T061334Z_982b7f567516`。

已取得 `verification.json` 原文、`ACTUAL_RETURN.json`、`NATIVE_RETURN_BINDING.json` 和 `ACCEPTANCE.json`，并验证：

- `verification.json` 的解码对象与实际返回文件的 `response`、return binding 的 `native_actual_response` 完全相同。
- 三处 run id 一致，实际 verdict 均为 `correct`。
- `verification.json` 原字节 SHA-256 为 `4e5b8d326af350ef96c7ce55c122ff22e76b96987984da5e240ca4ed1f14fb19`，与 return binding 及 acceptance 一致。
- acceptance 中的作者证明、提交证明、作者 statement、提交 statement 哈希全部对应本次实际读取的文件。
- 实际 argv 与 capability 记录一致；最终 argv 未含记录中早期 builder 的危险绕过参数，记录的多角色功能关闭。此处检查的是归档命令和能力记录，不是本轮验证了历史机器的所有运行行为。

接受等级保持 **CERTIFIED_NUMERIC**，保留 binary64 算术及 sqrt、渐进下溢、无溢出和实点积模型等前提；没有 Lean 形式化或硬件二进制证明。

原生审查所记录的重算范围也保持原义：8,192 个观察点节点全部重算，频率曲面实际重算 18,432 个节点的一个完整条带；其余通过完整日志、实现与误差界审查。**本轮证据绑定审查没有重算这些节点。**

## 四、Goal 完成与旧 Goal 暂停的归档证明

已读取并匹配原字节的 `GOAL_COMPLETION_READBACK.json`，其中保存的实际 `thread/goal/get` 返回对象给出：

- Goal：`01a15c73-b2bc-7573-8dbe-d658bcae0b6c`
- 状态：`complete`
- 读取时刻：`2026-10-21T06:34:35.374765+00:00`
- 对应 activation：`C157_20261021T031027Z`

这与 `ACTUAL_FINAL_STATE.json` 的 Goal、activation 和状态一致；最终状态还记录 native 在途为 0、C158 未启动。

`PROTECTED_GOALS_READONLY.json` 在 `2026-10-21T06:34:35.368057+00:00` 记录以下两个 Goal 为 `paused`，且 `mutations=0`；同一映射也出现在最终状态文件：

- `01a0fb2c-a632-7ac3-bb69-45d6ec7d9611`
- `01a080e3-282a-72b1-9b37-66bc1ef76205`

准确表述是“已复核当时实际读取结果的固定归档”，而不是“本轮又实时查询它们仍为该状态”。本轮没有访问用户本地 Goal 运行时。

## 五、历史远端回读与本轮选择性取得

取得的 `TERMINAL_RECEIPT_001_REMOTE_READBACK.json` 是一个历史回读回执，记录 head `55e63bed0d84830572bf2c2301429ed6a94b3edd` 的 **19** 个新增路径，全部标记 `exact=true`，总标记 `remote_all_bytes_equal=true`。本轮取得并验证了这个回执文件本身，但**没有重新取得其中列出的全部 19 个内容对象**。

终场报告还描述了数学阶段和独立终场阶段的全部新增路径回读。该描述与回执及索引一致，但本轮未逐一重取所有历史阶段的全量路径；数学阶段的全量回读不能冒充为本轮新增的独立回读。

本轮可直接承担的结论是第一节所列的 **52 个不同远端对象已取得内容、51 个匹配总 manifest，加上 manifest 自身单独验证**。这些对象来自若干固定提交；不依赖分支名当前指向，也不是仅看用户消息中的摘要。

## 六、连接器失败及本地持久化记录

已读取 `native_actual/review_code/review_c157.py`，其中明确记录：MCP `memory_init` 被 `never-approval` 策略拒绝后，调用了 activation 内的本地源实现进行持久化。接受文件与原生报告也披露了连接器拒绝和替代路径。

本审查只确认该历史记录存在，**不从数学 verdict=correct 推导替代调用已获授权，也不复制、执行或认可规避拒绝的做法**。本轮没有执行这个历史脚本。后续任务应尊重真实拒绝；只有独立授权、且不规避被拒绝动作的本地记录方法才可采用。

失败检查日志还保留了旧 IEEE 审计不够、点值最终求和项修订、以及已失败的并发/序列化尝试不计入完整曲面节点的说明。它与最终证书采用修订审计和完整串行日志的事实相容。

## 七、证据等级与下一任务

本轮通过 **15 项绑定检查**，加上每个取得对象的原字节及 Git blob 核对，支持 C157 的 accepted scope 没有在上传、送审或汇报时被偷换。它不会把一般位似族、T_QN 或 CB 唯一性变成已解决，也不产生新的 native 接受。

C158 主目标保持不变：针对六坐标轴方向，证明全部比例 \(0<\rho<1\)、明确频带 \(0<k\le20\) 的实际完整远场排除。执行可复用现有证书方法，但要完整覆盖目标域，并清楚区分数值构造、认证、非作者核验和运行权限记录。
