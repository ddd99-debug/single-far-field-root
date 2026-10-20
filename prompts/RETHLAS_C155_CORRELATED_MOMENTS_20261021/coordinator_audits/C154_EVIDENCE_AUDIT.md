# C154 限定证据审计

## 结论与实际覆盖

本次对已经取得的 **27 个 C154 固定提交对象、合计 468,743 原始 UTF-8 字节**进行本地只读复核，完成 **212 项可复算一致性检查，全部通过**。未发现对象字节、索引条目、送审正文、所取得原生返回、配置记录或终场记录之间的不符。实际提示词的 CRLF 转换与返回文件末尾的两个字节差异均已精确解释，不能写成原始字节完全相同。

本报告是对象与记录的限定审计；数学判断另见 `MATH_AUDIT.md`。本次没有调用 GitHub、原生核验器或本地研究工作流，没有启动 C155，没有修改冻结对象，也没有再次运行用户机器上的进程或 Goal 状态查询。

本次输入是总控此前取得并物化的三个抓取记录文件及对应原件：

| 抓取记录 | 实际对象数 | 本次核查方法 |
|---|---:|---|
| `initial_sources.json` | 5 | 检查每条成功返回、UTF-8 原文、API Git blob 值及物化文件原字节 |
| `followup_sources.json` | 10 | 同上 |
| `evidence_sources.json` | 12 | 同上 |

27 个对象分属数学提交 `f1f1a023014b1b9318a0a351afb61b9e78dc48f4` 的 **22 个对象**及终场提交 `246540bd7b3d800248c9e97449c3616274c6b132` 的 **5 个对象**。完整对象路径、固定提交 URL、字节数、SHA-256、按原字节重算的 Git blob SHA-1、API 返回 blob SHA-1 和抓取记录来源均保存在 `EVIDENCE_BINDINGS.json` 的 `objects` 中。

**没有独立取回全部 211 个数学新增路径，也没有独立取回全部 19 个终场新增路径。** 历史回读凭据对 211 个路径的陈述与本次实际核查的 22 个数学对象必须分开叙述。尚余 189 个数学对象未在本次限定集合中逐对象获取；终场同样只实际核对了所取得的 5 个对象。

## 1. 原字节、Git blob、索引和历史回读

对每个成功抓取对象，将返回的 `structuredContent.content` 按 UTF-8 编码，与相应物化文件使用 `read_bytes()` 读取的字节逐一比较，27 项全部一致。没有在该步骤做换行归一化。

每个对象的 Git blob 标识均按下式从实际字节重算，而非直接相信记录中的哈希：

```text
SHA1(b"blob " + ASCII(decimal_byte_length) + b"\0" + object_bytes)
```

27 项重算结果全部等于 API 返回的 blob SHA-1；同时独立重算 SHA-256 及字节数。这里核验的是已取得对象与已有 API 返回记录的相符性，没有宣称再次从网络查询提交或 GitHub 服务端状态。

`OBJECT_INDEX.md` 的相关 **26 条非自指记录**均与对象的固定提交、解析后的路径、字节数和 SHA-256 一致。索引本身没有自指哈希条目，本次对它验证的是已取得 API blob 与原字节，并在绑定清单中保存其独立 SHA-256；未将“不存在自指记录”误判成缺项。

历史数学回读文件 `prior_readback.json` 确实记录数学提交 `f1f1a023…` 的 **211 条路径**，`remote_all_bytes_equal` 为真，每条 `exact` 为真。本次已取得的 **22 个数学对象**，逐项与其中对应记录比较了提交、远端路径、字节数、SHA-256 和 Git blob SHA-1，全部一致。该历史回读文件自身 SHA-256 也与终场运行回执绑定一致。

关键本次对象如下；全部 27 项的完整元数据请以机器清单为准：

| 对象 | 字节数 | SHA-256 |
|---|---:|---|
| `PROOF.md` | 52,251 | `4833e2893fe52475c9baa7a6c723922d2830766c514dc613d7eea558d033c592` |
| `STATEMENT.md` | 2,983 | `6789cbde21fc1ec591f84b97025cfdd69b41948f1166c25175f02179c172d6c2` |
| `NATIVE_REQUEST.json` | 58,160 | `19e8df818c546f3112b0ff47b19f5b0c6c613f933a5726a2a3aa79c6eb9eb61a` |
| `NATIVE_VERIFICATION.json` | 1,168 | `3daaa244123881ff073e7fd725f151c3029ee875b18b0ffad904dd88035eed45` |
| `ACTUAL_RESPONSE.json` | 1,170 | `4724f1562c2dca2b1b5a4d6a3473563b208fd9c7bfa423bf459758867982faa7` |
| `ACTUAL_NATIVE_PROMPT.md` | 56,595 | `3710a7e5d7d39eeaa05ca7f7332aeabb60b83e564f9008214e743773415cdfba` |
| `OBJECT_INDEX.md` | 92,852 | `161918993e7e6e5dd0756d56106258fac95ee87fbbb1b196f345108cb3914e89` |
| 数学提交历史回读 JSON | 113,330 | `33fde32676ceb8c09056b0e5fbe3c394676df0ded7c7d40c6f067f2f6520f85c` |

## 2. 送审正文与实际提示词的精确关系

本次实际原生 run 为 `20261020T185403Z_6789cbde21fc`。接受、原生启动、提示词绑定、返回绑定、报告绑定及终场回执中的 run 标识一致。

`NATIVE_REQUEST.json` 恰好包含 `statement` 和 `proof` 两个字段。JSON 解码后，分别重新编码为 UTF-8，得到：

- `statement` 与实际取得的 `STATEMENT.md` **原字节相同**。
- `proof` 与实际取得的完整 `PROOF.md` **原字节相同**。

接受文件绑定的声明、完整证明、请求及原生返回的四组字节数与 SHA-256 均匹配实际原件。因此，绑定对象是完整冻结证明，并非仅摘要。

此次证据扩展实际取得了保存的原生提示词。依照已观察到的包装格式，用实际请求两字段重构：

```python
expected = (
    f"Run_id: {run_id}. Statement: " + request["statement"]
    + ". Proof:\n" + request["proof"]
    + "\n\nUse AGENTS.md to verify the above proof for the statement."
).encode("utf-8")
```

重构的 LF 版本是 **55,353 字节**，SHA-256 为 `bfa1440b1306ece11e44f61e8efa15b1418cc862f4ce1d4a7d3fffb50d59f537`。保存的实际提示词是 **56,595 字节**，其中恰有 **1,242 个 CRLF**，没有额外裸 CR，且满足精确等式：

```python
actual == expected.replace(b"\n", b"\r\n")
actual.replace(b"\r\n", b"\n") == expected
```

因此原始提示词与 LF 重构版本的字节差 **恰为 1,242**，全部来自该换行转换；没有剩余文字差异。`ACTUAL_PROMPT_BINDING.json` 的 `raw_byte_equal: false` 和 `normalized_equal: true` 均准确。

这里使用实际提示词做了精确包装重构，较先前数学审读阶段仅检查提示词绑定文件进一步扩大了证据覆盖；仍未读取并审计原生核验器的全部实现，也未据此断言模型内部实际处理的全部上下文内容。

## 3. 原生返回、核验记录和接受边界

实际取得的 `NATIVE_VERIFICATION.json` 返回 `verdict: correct`，`critical_errors` 和 `gaps` 均为空。`ACTUAL_RESPONSE.json` 的 1,170 字节精确等于前者的 1,168 字节追加 `b"\r\n"`，两者解析后的 JSON 对象完全相同。该 **2 字节差异只是末尾 CRLF**，不能写成两文件原字节完全一致。

返回绑定中的请求 SHA-256、原生返回 SHA-256、run 标识、`actual_native_return: true`、`HTTP_used: false` 及 `semantic_match: true` 彼此一致。本次可独立检验的是归档返回与绑定记录的关系；没有重新调用核验器来获得第二次 verdict。

另实际取得 `native_report/statement_checks.jsonl`，共 **20 条可解析记录**，全部 `status: checked`，各自没有记载 critical errors 或 gaps。其原字节与 `NATIVE_REPORT_BINDING.json` 的对应复制记录相同。报告绑定中的原生 verification 文件也与实际取得返回字节相同。该报告绑定共列 9 项，本次实际取得并逐字节复核其中这 **2 项**，未声称读取其余 7 项完整原生工作文件。

冻结清单共列 9 项，本次取得并核对其中 **5 项**：声明、证明、依赖说明、依赖绑定和原生请求。未将其余 4 项未单独取得的原件算入实际逐字节覆盖。依赖绑定明确记载承载依赖体已内联、旧接受不自动继承、未证 W/L/A154 排除在外；完整数学依赖的实质性审读见 `MATH_AUDIT.md`。

实际接受范围与终场回执的范围列表逐项完全一致，只覆盖三组冻结声明：

1. 原四次体、同一单位平面波、任意正频率与方向下，`0 < rho < rho_star` 的实际完整复远场分离。
2. 实际碰撞强制激发的角模及严格壳域必要界，由此得到所列低频闭区间内的全部比例排除。
3. 上述参数范围内，针对完整本征空间及全部重数的严格物理配对与逐参数正距离。

未被接受的内容包括 W、L、A154 的剩余范围、非位似严格嵌套目标、一般 CB 唯一性、旧 Xi 的新增继续和世界首次／Lean 主张。`HORIZON_LEAN_VERIFIED` 为假，终场 `formalization` 为 `NONE`。`correct` 不能扩展到后续未审 multipole/post-contact 作者推导。

## 4. 最终配置与角色记录

本次取得的 `ACTUAL_NATIVE_ARGV.json` 与 `ACTUAL_FINAL_NATIVE_CAPABILITY.json` 保存了同一最终原生命令参数向量。将原生命令与只读 capability probe 中的 `--config`、`-c`、`--disable` 及其参数按顺序抽出，**整组配置向量精确一致**，不是只检查某几个预期字符串。

归档的最终配置读取结果为：

| 项目 | 本次证据能支持的准确表述 |
|---|---|
| 模型与推理设置 | 记录的配置值是 `gpt-6-astra`、`ultra` |
| 服务层 | 最终有效配置记录是 `priority`；供应商实际路由认证仍是 `UNKNOWN` |
| 多角色开关 | `multi_agent: false`、`multi_agent_v2: false`、`agents.enabled: false` |
| 核验 MCP | 参数和工作目录均指向 C154 本次 activation 的本地 native verification 区域 |
| probe 副作用 | 记录 `model_requests_in_probe: 0`、`shared_config_changed: false` |
| 后端内部行为 | backend/provider attestation 和供应商隐藏请求峰值均为 `UNKNOWN` |

这使 C154 的“最终完整参数下禁用递归 agent、使用 activation 本地 MCP、配置 priority”具有具体终场配置记录支持。不能把前轮缺少最终配置支付的问题自动沿用到本轮，也不能反过来把配置证据升级成供应商内部进程数或实际服务层的独立证明。

角色审计归档记载：作者和核验者已完成，作者与核验者没有重叠，包括外部总控在内的并发模型角色数为 **2**，原生核验在途为 **0**。上述是本次取得的调度记录陈述；27 个对象不足以独立重建供应商内部派发或所有原始进程时间线。报告本身将隐藏峰值及 provider attestation 保留为 `UNKNOWN`，这是应当保留的证据边界。

## 5. 安全收束、正常 CLOSED 与旧 Goal

本次实际取得看门狗及归档器的两个 `CLOSED.json`，分别与最终运行回执内嵌的对应对象完全相同：看门狗记载所有登记角色已终止；归档器记载模型调用数为 0。本轮有 **两份正常 CLOSED 回执**，不能将 C153 的权限错误收尾归入 C154。

最终运行回执包含 **8 个不同的自有 PID**，每个都有预期创建时间绑定，状态均为 `NOT_PRESENT`；包括作者、核验、控制进程、两个非模型守护及只读客户端。回执同时声明全部登记自有进程已退出、核验在途为 0。这里复核的是有身份绑定的归档查询结果，不是本报告重新检查用户当前机器所得的实时结论。

关键归档时点按 UTC 排序一致：

| 事件 | 归档 UTC 时间 |
|---|---|
| 冻结清单 | 2026-10-20 18:51:54.372359 |
| 原生核验启动 | 2026-10-20 18:54:03.620799 |
| 核验检查记录区间 | 2026-10-20 18:54:53.820454 至 18:58:00.018629 |
| 原生返回绑定 | 2026-10-20 19:01:10.478039 |
| 范围接受 | 2026-10-20 19:02:15.615936 |
| 旧 Goal 只读查询 | 2026-10-20 19:06:40.653248 |
| 数学路径历史回读 | 2026-10-20 19:12:04.576517 |
| 看门狗 CLOSED | 2026-10-20 19:12:28.062807 |
| 归档器 CLOSED | 2026-10-20 19:12:29.718839 |
| 最终运行回执 | 2026-10-20 19:12:30.059435 |

旧 Goal 的只读查询记录为 `paused`，`mutation_requested: false`，终场 `old_goal_mutated: false`。还明确记载未停止其他项目或共享服务、关闭期间没有新模型请求、`no_next_round: true`。这些支持“截至归档查询时已正常收束并保留旧 Goal 暂停”，不支持“本次审计又实时确认了它现在仍暂停”。

## 6. 可复算交付与剩余局限

`verify_c154_evidence.py` 仅使用 Python 标准库，读取三个既有抓取记录及对应物化文件，核验原字节、Git blob、索引、历史回读交集、请求／提示词／返回、配置和收束记录，并生成 `EVIDENCE_BINDINGS.json`。复算命令：

```bash
python /workspace/scratch/feedf72ed3d0/c154_assessment/verify_c154_evidence.py
```

也可将包含同名记录及原件的目录作为唯一参数传入。该脚本没有网络请求、模型调用、进程控制或对原始文件的写入；唯一输出是重新生成该目录下的审计绑定 JSON。212 项检查是可复算断言的数量，不代表 212 份独立来源或 212 项数学定理。

本次未发现需要修复的证据不符。仍应保持以下限定：没有重取完整 211+19 归档路径，没有审计核验器全部实现或完整原生内部上下文，没有供应商后端认证，没有新增独立原生核验，没有 Lean 证明，没有以哈希一致性代替数学正确性。数学可用范围与下一步的未证 W 应分别继承冻结数学审读及准确接受边界。
