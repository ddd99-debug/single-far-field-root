# C151 冻结证据与执行合同审计

审计日期：2026-10-20。审计角色：独立的证据、字节绑定与执行边界审查；数学证明逐段复核由另一审查角色承担。本报告不将下载、哈希核对或依赖包含检查说成数学全文重建。

## 1. 结论

**在本次实际读取的范围内，C151 的原生限定 `correct`、冻结包、实际提交体与准确接受范围可以闭合绑定。未发现将新证明绑定旧返回、丢失依赖正文或覆盖数学拒绝的证据。轮次 verdict 仍为 `CHECKPOINT`。**

原生运行号为 `20261020T093651Z_686660aac6e7`。`correct` 只接受起点完整周期图册、实沿口跳跃及局部估计和已付邻域中的局部源运动。它不接受新实际全场域、完整内盘全区间传输、完整 Xi 区间增长、新中部、T_QN 或一般 CB。作者/协调层其他诊断未因这一返回自动获审。[准确接受原件](https://github.com/ddd99-debug/single-far-field-root/blob/9979ca5d8e043d8aaf968a8fbb2c5d9652b8f456/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/math_001/files/math/review_001/ACCEPTANCE.json)

有两项必须继续保留的纠正记录：一项是**正式原生调用前的输入封装失败**，另一项是**收尾时把已退出进程对象误判成仍运行**。前者没有产生数学 `wrong`，后者没有改变数学 verdict。实际模型请求为 `gpt-6-astra / ultra`；后端 attestation 仍是 `UNKNOWN`，不能写成已确认实际运行型号。没有 Horizon/Lean 形式化。

这些证据支持“本轮限定工具已获得记录完备的独立核验”。它们本身不支持“唯一性已接近证明”，也不构成“原猜想为假”的证据。路线取舍须由数学缺口与候选反例的可实现性决定。

## 2. 本次实际读取和核对的范围

本角色实际通过 GitHub 读取 **38 个不可变对象，共 747,914 原字节**，逐一核对索引长度、SHA-256、Git blob SHA-1 和保存的原字节。38/38 一致。另重算父角色已下载的 5 个 C151 主对象，以及既有 C150 原件中的 SRC_003、SRC_004；后两份不计入本角色本次新增远端读取数。

证据留存：

- `c151_assessment/evidence/source_records.json`：38 次实际读取的完整工具响应。
- `c151_assessment/evidence/byte_checks.json`：38 个对象的逐项原字节检查。
- `c151_assessment/evidence_source_bindings.json`：精简不可变来源、长度与哈希绑定。
- `c151_assessment/evidence/VERIFY_EVIDENCE.py`：可重跑的绑定检查；310 个检查通过。
- `c151_assessment/evidence/verification_report.json`：检查结果及范围声明。
- `c151_assessment/evidence/` 下按逻辑路径保存原文件；原件 CRLF/LF 不因审计而改写。

上述检查验证的是**已取得归档对象的一致性**。它既不是本角色亲历运行的证明，也不是独立对供应商内部运行状态的 attestation，更不是数学真伪的机器证明。本次未操作用户本地进程、Goal 或其他项目，未向 GitHub 写入。

[终场全对象索引](https://github.com/ddd99-debug/single-far-field-root/blob/7de56cf2d0482149f1139a88f9949354986068aa/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/final_001/files/delivery/OBJECT_INDEX.md)提供全部原始定位。本报告只对所述实际读取子集做独立回读；不声称把索引全部对象再次下载。

## 3. 冻结包—实际输入—原生返回—接受范围

### 3.1 关键原字节绑定

| 对象 | 原字节数 | SHA-256 |
|---|---:|---|
| STATEMENT.md | 6,983 | `686660aac6e704b250fa2399c3a81c99ecc60691697e4762bc2a1f13ab734b5d` |
| 新 PROOF.md | 16,456 | `84ca5e63d6c21d4a707e243d6d13fd792da520e3b7c036a789d71ab4b79de9d1` |
| 作者 REQUEST.json | 305,007 | `f4a7c006a2db9aa089ca882737a8508d39470700c05517e991f873345b01bf14` |
| 实际 NATIVE_REQUEST.json | 303,157 | `0d0e1e56d54a874f6416b2054d00135a5cb4805efb3196226c0549de999d88ee` |
| NATIVE_VERIFICATION.json | 2,143 | `c56c8c309555fd466a620ffd7ac220435ff800fe5912b77ae0aff8c143e53075` |
| ACTUAL_RESPONSE.json | 2,145 | `64d03dd59079f7b99a98cfe5c5f494da6894fb18f50b714f0d6b842295b73eef` |
| ACCEPTANCE.json | 2,047 | `d0f770f5c36d69208d5f424d34166a86fe0bb7d78b02044885300c2076c1e51c` |

作者请求的 `statement` 和 `proof` 与各自冻结文件逐字节一致。实际 native 接口只接受 `statement`、`proof`；所以 `NATIVE_REQUEST.proof` 不是孤立的新 PROOF，而是**限定审查指令、新 PROOF 原文、依赖清单、不可变绑定和完整 SRC_004 正文**组成的实际审查输入。

本次核对得到：新 PROOF 原文在实际 proof 参数中完整出现一次；SRC_004 的完整正文经公开记录的 CRLF→LF 归一后也完整出现一次。原始 SRC_003 又完整包含于 SRC_004。作者原始包与两个依赖的原字节另外保留。因此可以说“实际发送了新证明和全部声明的依赖正文”，不能说“实际发送体与作者新 PROOF.md 是同一个原字节文件”。

SRC_003 对应 C150 review_004，155,193 字节，SHA-256 为 `5829fd9c0f4cc5ab88911d9148de3cb8dab8a39e3c769b36de8a64bb27b0dc67`；SRC_004 对应 C150 review_007，270,324 字节，SHA-256 为 `e8dd628df19b160259e2d210ced715672da9fa5a4eb75aff1fc0a70525141e4d`。SRC_004 原文有 188 个 CRLF；实际 proof 参数内统一为 LF。`WIRE_REQUEST_BINDING.json` 明确披露归一，且声明没有数学编辑。对照原件的精确包含检查支持这一限定结论。

### 3.2 首次失败属于发送前封装失败

`2026-10-20T09:36:41.979242+00:00` 的 `PRE_SUBMISSION_BYTE_CHECK_FAILURE_001.json` 记载 `NATIVE_WIRE_INPUT_MISMATCH`：作者请求把完整依赖放在 `dependency_bodies` 中，但 native 函数只读取 `statement/proof`，所以“依赖须位于实际 proof 参数内”的检查失败。

该记录明确保存：`native_verification_started=false`、`mathematical_verdict=NONE`、`frozen_author_bytes_changed=false`。随后另存实际 wire 请求并于 09:36:42 通过字节检查；09:36:51 才开始真正原生调用。时间与哈希链一致。应称为“发送前封装纠正”，不能称为“native 先判 wrong，修复后 correct”，也不能说原作者包被改写。

### 3.3 原生调用与返回

`NATIVE_CALL_STARTED.json` 绑定运行号、实际 request 哈希、作者 request 哈希、3600 秒超时、owned wrapper PID 24584、job containment 和安装的 native implementation SHA-256 `eb7440a790570e669139d07df226f252d15e66c4025c7d849d9c5d8bdeb1582d`。它记录实际通过独占子进程调用已安装原生核验实现，并非 HTTP 返回；未修改共享服务。最初 health probe 为连接拒绝，后续没有据此假造 HTTP 成功或重启共享服务。

返回记录于 `09:43:15.229171+00:00`，`NATIVE_RETURN_BINDING.json` 把同一运行号、实际 request 和 `NATIVE_VERIFICATION.json` 原字节哈希绑定到 `correct`。`ACCEPTANCE.json` 再绑定相同信息。

`ACTUAL_RESPONSE.json` 与 `NATIVE_VERIFICATION.json` **JSON 语义相同，原字节不同**，差异为尾部额外换行。接受记录中的 `actual_native_response_sha256` 对应的是 `NATIVE_VERIFICATION.json` 原字节 `c56c…`，不是 `ACTUAL_RESPONSE.json` 的 `64d0…`。这一命名差异不构成当前绑定断裂，但后续索引必须继续明确指向具体文件。

### 3.4 准确接受与排除

被接受的四类限定陈述是：

1. 原 N 内盘的完整有限**初始**场周期图册，包含全部 μ、两个原相位、完整闭合源循环和全维物理开集匹配。
2. 实沿口的精确 Cauchy 跳跃及完整近壁表示，保留 Green 两项及原平面波补偿。
3. 三变量软壁映射的完整余法向、**初始**非零估计和右帽模长界；不能把仅轴上实部界升格为整帽界。
4. **已付初始邻域内**的完整局部源运动，具有源、目标、根余量，并保留全部扫掠侧面。

显式排除：新全场域、完整 Xi 区间严格增长、完整内盘全 I 历史、新同 Q 中部、T_QN/CB、C0=0 输运扩展、形式化/canonical 晋升，以及冻结包之外的作者和协调层诊断。当前 `C0≠0` 限制不因局部周期工具自动解除。

依赖声明只消费原物理两相场、完整物理源种子、原图和初始 N 几何等限定范围；C150 的 B/O 全区间结果没有被写成完整内盘全区间结论。`coordinator_notes_are_premises=false`，`external_analytic_domain_theorem_used=false`。这两点应在 C152 保留。

## 4. 阅读声明与外部资料

归档的 `READ_SCOPE.json` 区分恢复和阅读：固定输入 10 份均标记全文读取；63 个 `source_documents` 中，14 份标记 `FULLY_READ_CONTENT`，49 份仅恢复定位、未作为单独文件全文读过。另有 19 条其他读取，含 6 条未经接受的作者研究与 1 条协调层纠正。不能据此对外写“63 份历史数学文档均重新逐段读完”。

SRC_003 的 2,284 行和 SRC_004 的 3,867 行在作者阅读清单中声明完成数学重建；本次证据审查确认其字节和实际 native 输入包含关系，但不替代另一角色的数学重建审查。

外部资料 A. Martinez 1985 年 *Prolongement des solutions holomorphes de problèmes aux limites* 只有元数据页读取成功；正文/定理证明未读，PDF 下载失败，且明确未导入为证明前提。native theorem search 也未产生被使用结果。不得把文献名称出现解释成已经获得可用解析延拓定理。

## 5. 运行终场、纠正和可观察边界

唯一 T0 为 `2026-10-20T08:05:40.248000Z`，硬截止为 `18:05:40.248000Z`。本轮是合同许可的**提前 CHECKPOINT**，不是耗满十小时。作者 turn 在 09:40:10 完成；原生核验在 09:43:15 返回；数学接受在 09:45:39 固定；终场进程回执在 09:52:54 固定。

最后回执记录核验在途 0；作者 PID 40692、13376，以及自有 watchdog 10276、deadline archive 31820 均有创建时间匹配、退出码 0 和退出观察；核验 wrapper PID 24584 已不存在，并有更早的完成记录。旧 Goal 最后只读结果为 09:41:16 的 `paused`，`mutation_requested=false`；未自动启动下一轮。

09:52:50 的错误原件保留了 `EXITED_PROCESS_OBJECT_MISCLASSIFIED_AS_RUNNING`：收尾脚本断言说仍有 owned process 运行，但附带实际观察已经是退出/不存在。后续更正状态判定，未新开模型调用，数学 verdict 不受影响。最终 `FINAL_PROCESS_STATE.json` 和 `FINAL_OPERATIONAL_RECEIPT.json` 原字节一致。

这些结论是对归档状态、原件和标识的核对；本角色没有再次查询用户本地 OS 或 Goal。供应商内部请求状态仍记 `UNKNOWN; actual owned native request returned`。不能由 owned wrapper 的关闭推断服务端不可观察内部任务已经被逐项验证停止。

数学提交 `9979ca5d…` 的远端回读记录列出 47 个文件，并声明逐字节一致；最后回执的 `math_readback_sha256` 与此次实际取得的 readback 原字节一致。本次不将该 47 文件的原作者回读声明混同于本角色再次独立下载全部 47 个文件。数学提交后另建终场回执提交 `7de56cf…`，未形成同提交自哈希要求。

## 6. C152 应继承的执行合同

实际消费的 `input/EXECUTION_CONTRACT.md` 与网页总控已发布的 C151 合同逐字节相同；runtime 的输入回读记录所列 22 个文件也与当前保存的发布原件在长度、SHA-256、Git blob 上一致。C152 应明确更新轮次和新 activation，并继承如下边界。

| 项目 | 应继承规则 |
|---|---|
| 授权 | 日常 GitHub 读写、作者研究、实际独立核验、私有增量上传及回读已经授权；不重复征求同一许可。发布 PREPARED 任务不等于启动本地新轮。 |
| 模式与角色 | 默认 RETHLAS_ONLY、V2_FULL_HISTORY；作者与最终独立裁决分离。请求最高现有许可 Astra/ultra，实际 attestation 无证据时为 UNKNOWN。 |
| 并发 | 最多 3 个在途模型角色，包含协调者、核验、Horizon 和模型守护；最多 1 个原生核验在途。不能先开满 3 作者再追加第 4 核验。 |
| 时间 | 唯一 T0，全部准备、读取、研究、修复、核验、上传和暂停恢复都计入同一 10h；8h 冻结、9.5h 归档、10h 停模型。精确机制结论及一次有根据替代评估后可提前 CHECKPOINT。 |
| 依赖与接受 | 成熟命题提交完整冻结 statement/proof、实际消费的依赖正文、claimed scope 和 exclusions。实际正确仅绑定实际发送包；旧 verdict 不为新设计背书。 |
| 发送封装 | 继续保留独立作者请求及实际 native 发送体；在启动前确认接口实际消费的参数中完整包含依赖。CRLF 归一与原字节分别记录。 |
| 拒绝和修复 | 如真实 wrong，原件和理由全部保留；一次针对明确缺口的新版本修复必须得到真实新审查，不能绑定旧返回。C151 的发送前失败不得伪称数学拒绝。 |
| 数值及形式化 | 有限网格、低残差、最近根跟踪属于探索；精确结论需推导或严格包围。Horizon/Lean 仅在成熟依赖闭合、已有许可端点可用且时间/并发允许时切换，保存实际 build 和 axiom audit。 |
| 分支与保护 | 新 author/* 分支及 continuation_152 新 activation；保护 main、C064、canonical/control、原 fork、PR91、旧冻结归档及其他项目，不自行合并。 |
| 所有权 | 只管理本 activation 登记且 PID/创建时间及 thread/run ID 匹配的对象；C151 已结束任务、旧 Goal 及 R008/CB2D 均不属 C152。状态文件原子替换，作者、核验、守护和归档分开记录退出。 |
| Goal 与后台 | 旧 Goal 最少必要只读，不恢复、不为满足 paused 字样修改状态；不可观察服务内部状态保留 UNKNOWN。 |
| 交付 | 数学与运行回执分开；先数学提交，再独立终场回执；新增路径原字节回读。保留一次第一未证箭头、准确完整类区间和所有限制；不开下一轮。 |

新的研究路线可以改变数学重点，但不应把其他项目、旧 Goal、共享服务升级或 canonical 晋升纳入此次研究许可。用户已经要求每次结果后附下一轮任务并直接上传仓库；这授权网页总控制定和发布 C152，而不改变“本地实际消费指令才产生新 activation”和“不自动启动后续轮次”的区分。

## 7. 对总控可直接使用的措辞

可以使用：

> 我实际回读了 C151 的冻结输入、实际发送体、原生返回、接受范围和终场纠正记录；证据链内部一致。原生 `correct` 覆盖完整初始周期图册和已付邻域内局部运动。没有新全场域或完整 Xi 区间增长，因此这一证据没有闭合第一未证箭头。请求的模型配置与实际后端证明分开，后者仍为 UNKNOWN。

应避免：

- “C151 完整内盘已经解决。”
- “C151 因先 wrong 后 correct 而完成一次数学修复。”
- “所有历史文件均全文重建。”
- “两份 response 文件字节完全相同。”
- “已确认供应商后台全部结束”或“本网页已实时核查本地 Goal”。
- “局部障碍不断增加，因此原 CB 猜想大概为假。”

本报告的证据结论只支撑本轮限定进展及其准确边界，不替代总控对全局证明路线与真实反例路线的数学评估。
