# C155 已取对象证据审计

身份：ChatGPT 当前协调者下的独立阅读代理；没有调用本地 Rethlas、Horizon 或其他 native 核验，没有派生代理，没有修改 GitHub、旧 Goal 或项目控制对象。本报告是字节和记录一致性检查，数学阅读意见另见 `MATH_AUDIT.md`。它不会产生新的 `RETHLAS_VERIFIED` 身份。

## 1. 结论与范围

本次读取父协调者已经从两个固定提交取回的 **43 个不同对象、865796 字节**：数学提交 37 个，终场提交 6 个。全部 43 个对象的 API Git blob SHA-1 与重算结果一致，原始 UTF-8 内容与本地落盘字节一致；其中 42 个非索引自身对象与固定 `OBJECT_INDEX.md` 中的字节数和 SHA-256 一致。索引自身没有自哈希条目，其 API blob 与落盘字节已核对。

修订声明、完整证明、真实请求、实际提示词、原生返回和准确接受范围之间的可见绑定一致。第一次 `wrong` 与第二次 `correct` 对应不同冻结对象，第一次拒绝和完整旧证明都保存了；已归档 diff 正好就是旧全文到新全文的差异。没有发现把旧错误稿、作者后续研究或全局目标偷偷并入第二次接受范围的证据。

**严格边界：**历史数学回读回执登记 349 个路径；本次实际取回并重新核对了其中 **37 个**，其余 312 个路径只有已读取回执中的登记，不能声称本次也逐一取回。固定总索引共登记 368 个对象，本次也不是对其全部内容的审计。终场 6 个已取对象通过各自 API blob 与索引绑定核对。

固定提交：

- 数学：`4f5904bbf2b6b9560318c792d22aa3e862c2aa7a`。
- 终场：`75ab0698ed08649028871ff52dc631122a967397`。
- 第二次原生 run：`20261020T210505Z_7bec539f6614`。
- 第一次原生 run：`20261020T205751Z_0013affa6dd8`。

## 2. 原始对象的绑定方式

数据源是 `initial_sources.json` 的 4 条、`followup_sources.json` 的 18 条和 `detail_sources.json` 的 21 条实际工具返回。每条均为 fulfilled，原内容采用 UTF-8；本次对内容计算

`SHA-1("blob " + decimal_byte_length + NUL + original_bytes)`

并与 API 返回的 Git blob SHA 对比，再计算 SHA-256，与不可变索引及历史数学回读中同一提交、同一路径的条目比对。没有通过重新序列化 JSON 来替代原字节核对。

标准库脚本 `verify_c155_evidence.py` 执行了 697 项断言，全部通过。这个数字包含 368 项索引路径唯一性断言及逐对象检查，**不是 697 个数学证明步骤或 697 次 native 核验**。机器可读结果见 `EVIDENCE_BINDINGS.json`，逐对象给出了完整 GitHub URL、固定提交、仓库路径、原字节数、SHA-256、Git blob SHA-1、所属 fetch 记录与索引匹配状态。

## 3. 冻结内容、实际请求和实际提示词

第二次 `ACCEPTANCE.json` 绑定：

| 对象 | 字节数 | SHA-256 |
|---|---:|---|
| 修订声明 | 4458 | `7bec539f66146363a5d7042765f9846f9308c5f7effc09b13fb21a59b8cd5bb4` |
| 完整修订证明 | 103081 | `7f930ebacd8ae1555d2e0fe6fce2313c08c7a8d25cdd73d22c38e1ae2ca409e8` |
| 原生请求 | 111505 | `588b959e74bb950abf6904e1f2b34c81ad2b6d6c4df8c04cea84d3444ba131fe` |
| 原生返回 | 1976 | `e496bc8a0a94427ccfe0975707ae410a6bf006f08c23dabfa8f0fa6db99974cd` |

请求 JSON 的两个字段正是 `statement` 与 `proof`；解码后 UTF-8 字节逐一等于已取声明和完整证明。没有省略证明正文或仅发送摘要。

由已取请求与准确 run ID 按归档 wrapper 重构的预期输入为 **107658 字节**。保存的 `ACTUAL_NATIVE_PROMPT.md` 为 **110079 字节**；它恰好等于将预期输入中的 **2421 个 LF 全部转换为 CRLF** 的结果，没有其他文字差异。两个原始版本各自的长度和 SHA-256 都与 `ACTUAL_PROMPT_BINDING.json` 相符；其中 `raw_byte_equal:false`、`normalized_equal:true` 的表述准确，不能改说原字节相同。

`ACTUAL_RESPONSE.json` 恰好等于原生 `NATIVE_VERIFICATION.json` 的字节后追加一个 CRLF；两者 JSON 语义一致。`NATIVE_RETURN_BINDING.json` 关联准确请求 SHA、返回 SHA 和 run ID，记录 `actual_native_return:true`、`HTTP_used:false`。这些检查证明已取归档对象之间一致，不是对未取得的完整原生实现或后台服务进行新的独立运行鉴证。

冻结 manifest 共 14 个条目。本次按同一路径直接重新核对其中 **7 个**：声明、完整证明、依赖表、原生请求、证明 diff、修订说明和修订绑定。其余条目没有在本次重新取得原文，不凭 hash 列表冒称全文重审。

## 4. 两次核验和集中修订

第一次原生返回实际为 `wrong`，包含一项明确错误和一项依赖缺口：Part D 在第一变量线性的 Hilbert 内积约定下用错残差共轭；Part C 没有完整定义测试函数及系数归一化。旧 `ACCEPTANCE.json` 的 `evidence_level` 为 `NATIVE_REJECTION`。其中虽然保留统一模板的 `accepted_if_correct` 字段，它不等于给予第一次稿件任何接受。

本次已取旧完整证明 **100445 字节**，SHA-256 为 `f50b61e499c3d350d98ae9cfbcd22895d52a7c0d4c42e08817a75ac121727ae0`；已取旧真实返回 **3178 字节**，SHA-256 为 `76578df024ce7f45b1cf786da0b71fe82139bb629ebe01918fa07eab1fa0de88`。二者与第一次接受记录、修订绑定一致。第一次声明和第一次完整请求本次未取回，只能核对其记录间的哈希一致性。

按 Python `difflib.unified_diff` 对旧、新完整证明重新计算，得到的补丁与已归档 **3898 字节** `PROOF_DIFF.patch` 原字节完全相同。修订集中于测试定义、确切矩恒等式、残差共轭和相应最终陈述；旧嵌入 C154 承重正文保持原样，详见数学审读与独立算术结果。

第二次原生返回实际为 `correct`，且 critical_errors 与 gaps 数组均为空。接受记录中的四项范围与终场回执逐项完全相同，明确排除剩余区域的全局 W/DC、一般 CB、非位似目标、新 Xi 区间、后续跨弦研究、Lean 和提供商后台身份等。接受范围的 SHA-256 也与终场引用一致。

`REPAIR_BINDING.json` 保存的 `new_acceptance:"NONE"` 是 **21:04:53 UTC 修订冻结时** 的真实阶段状态，早于 21:05:05 的第二次启动和 21:14:02 的接受，不构成与后来的 `correct` 相互矛盾。

## 5. 核验内部记录的可见边界

第二次 `NATIVE_REPORT_BINDING.json` 列出 16 个内部报告对象。本次只通过已经取回的真实返回核对了其中 `native_report/verification.json` 的完整字节和 SHA。41 项 sequential checks、5 项 reference checks、47 项 exact checks 是已读取原生报告中的记载；本次没有取回全部内部逐条记录、没有重跑原生 47 项脚本、也没有获取完整私有 transcript。不能把这些报告数字说成我们刚刚独立逐项运行所得。

本次另写并实际运行了独立的 `C155_EXACT_RECHECK.py`，用于审读中需要的有理界、Hankel 低阶系数标定、常数展示和修订字节检查。其结果是当前协调者的可复现辅助检查，与归档原生核验的 47 项检查属于不同对象和证据来源。

## 6. 实际 argv、审批拒绝与角色控制

可见 `ACTUAL_FINAL_NATIVE_CAPABILITY.json` 给出的实际最终 argv 和只读配置探测的全部 `--config`、`-c`、`--disable` 序列逐项一致。记录要求 gpt-6-astra、ultra、priority；`multi_agent`、`multi_agent_v2` 以及 `agents.enabled` 都关闭。MCP 参数和 cwd 指向 **continuation_155 的当前 activation**，没有误指 C154。已取最终 argv 中没有 bypass/dangerously 开关；记录声明没有添加权限扩张、没有修改共享配置，并移除了原 builder 的 bypass 标志。

`OPERATIONAL_SCOPE_CORRECTION.md` 明确披露：本地核验角色的 theorem-search 和 MCP memory 调用遭遇审批策略拒绝；后续使用已有公共 web reader 检查一手资料，并使用 workspace-local 记录函数保存输出。它还纠正了原生 RESULT 中将 MCP server 归于 workspace 外的运行描述，称那是基础配置而非带完整覆盖的实际 argv。本次已取 argv 记录与该路径更正一致。

这份修正文档本身、两次原生摘要和最终 argv 已完整读取；**本次没有取回全部被拒绝调用轨迹、记录函数实现和原始授权上下文**。因此只报告存在被保留的拒绝及归档所述替代路径，不由此宣布任何权限违规已经获准，也不将其自动视为数学核验失效。最终稿的数学正确性、真实返回绑定和权限路径审计是不同问题，不能相互代替。

角色审计记录研究作者、第一次新核验者、第二次新核验者依次执行；第二次启动记录角色上限为 2，递归派生关闭。最终角色审计和终场中的 6 个模型相关 PID/creation-time 身份一致，均报告 NOT_PRESENT。该证据支持**可见本地阶段**的控制记录；提供商内部并发、内部请求数量及后台模型证明均明确 UNKNOWN，本次不升级这些未知项。

## 7. 收尾和历史状态

终场回执包含 **9 个不同、自有且绑定创建时间的 PID**：6 个模型相关进程、2 个非模型守护控制进程、1 个只读客户端；全部在 21:22:44–45 UTC 记录为 NOT_PRESENT，native 在途数为 0。单独取回的 watchdog/archiver 正常关闭凭据与终场嵌入对象完全一致；archiver 记录 model_calls 为 0。

旧 Goal 的最后一次已取只读记录时间是 **2026-10-20 21:00:32.953622 UTC**，状态 `paused`、未请求 mutation。此时间早于第二次核验启动，不应把它写作本次云端现场再查询或第二次核验后新读取。终场声明旧 Goal 未变、未触及其他项目或共享服务、未启动下一轮，且关闭期间新模型请求为 0；本次只对这些已存记录一致性作核对，没有访问用户本地进程或 Goal。

`CLOSEOUT_PATH_CORRECTION.md` 披露未执行的收尾脚本曾带 C154 路径，执行前另存新版本改为 C155；原版保留。当前已取记录不能独立验证两份收尾脚本的完整 diff，本报告仅确认该偏差披露文档的来源与索引绑定，不宣称重新运行收尾。

## 8. 可复现文件与不升级项

离线执行：

```text
python c155_assessment/verify_c155_evidence.py c155_assessment
python c155_assessment/C155_EXACT_RECHECK.py c155_assessment
```

| 本次生成对象 | 字节数 | SHA-256 |
|---|---:|---|
| `verify_c155_evidence.py` | 15194 | `713fdc786551f5b6b9aceb69a62b3385b206ebe1a89dec7e08d339c9586b0a4a` |
| `EVIDENCE_BINDINGS.json` | 112511 | `1b159959e29f6eaa07e209fd04461e4a711909c9e9504c2cfb4427266427d91e` |
| `MATH_AUDIT.md` | 13747 | `a639addcfe1af397018fa029f23117964b584f2b75d07bc2e5e38ef6618d22a6` |
| `C155_EXACT_RECHECK.py` | 4360 | `bdf5696fbc6f060f97b4a2cd7512bfa861ad4df2f59be019a03b53968fc9afc0` |
| `EXACT_RECHECK_RESULT.json` | 1418 | `7540e780ec8d54948009bb1b8b6191a2325fe8eedde5f0166d3441126bf038e4` |

本报告不自哈希；其哈希交由外层发布清单记录。全部核对结论限于上述 43 个实际对象以及明确列出的交叉绑定。它不重新授予 native 验证身份，不证明提供商后台模型身份，不证明未取回 312 条历史对象的现时内容，也不把全局 W/DC、整个位似族唯一性、一般 CB 或 Xi 中部到达升级为已解决。
