# C152 最终证据设计回读检查

日期：2026-10-20。范围：只读核对修订后的 TASK、EXECUTION_CONTRACT、STATE_DELTA，以及新生成 SOURCE_BINDINGS、SOURCES、READ_SCOPE、DESIGN_REVIEW 和相关输入文件。未重新运行 C151 的 310 项检查，未访问 GitHub，未改任务稿或启动本地运行。

## 结论

**此前建议已落实；来源数量及 provenance 区分清楚；任务、合同、状态文件之间未发现执行权限或成果等级矛盾。** 本检查只确认发布设计与证据表述的一致性，不接受任何新的数学定理或反例。

## 最终核心文件哈希

| 文件 | 原字节数 | SHA-256 |
|---|---:|---|
| TASK.md | 11,201 | `139ce3558629e618c4e543c2d7d6b80a58b8cce33e3a9dce9d2b05079d64a759` |
| EXECUTION_CONTRACT.md | 7,274 | `1c940f0981b0475899c0b0bac4bedf527b6d38997701ff56c4a5c37985c06023` |
| STATE_DELTA.json | 2,177 | `b71a7cb8c209f261adc739bdb58e47c58aee92135d8ab83c87808ebdef0dfff2` |

以上哈希针对本次读取的字节版本。前次草稿审查保留其原哈希，不被本记录追溯改写。

## 1. 先前意见的落实

- 三小时门已条件化为“若仍有候选”才必须写未排除块；已全部严格排除则进入该准确范围的独立核验；准备引理未闭合则写首缺口并收紧一次。
- 共振集为空或严格筛查穷尽候选时，承认准确参数范围的全族排除；是否具有新颖性另行核对。不要求制造不存在的剩余候选。
- READ_SCOPE 与 SOURCES 已生成。READ_SCOPE 明确保留 C151 原 63 来源中的 14 全文/49 仅定位，并说明这是归档作者的阅读声明，不是本次全部历史重证。
- 310 被准确解释为绑定检查项数；不是来源数、数学证明数或独立模型核验次数。

## 2. 80 个来源的结构一致性

SOURCE_BINDINGS 中有 80 个来源对象、80 个唯一 ID，以及 80 个不同的 `(immutable_commit, repository_path)`；SOURCES 表中也有 80 行，每个绑定 URL 均实际出现在表中。每项均有非空 `retrieval_provenance` 和 `reading_scope`，并保存原字节长度、SHA-256 和 Git blob。

按唯一对象统计：

- **67 个**标记本次实际获取。
- **13 个**标记既有不可变缓存复用，其中 6 个是已核当前 main SHA 相同的权限/工作流原件，7 个是历史缓存。
- SRC_028、SRC_029、SRC_038 各由两个本次读取集合覆盖；这些重复获取 provenance 没有虚增 80 个唯一来源数。

“证据角色另取 38 个对象”和“全包绑定 80 个来源”是不同统计口径，当前 READ_SCOPE 已清楚区分。外部 Liu 原文单列并明确 `not_git_byte_bound=true`，没有混入 Git 对象哈希认证。

SOURCE_VERIFICATION 声明 80 个来源均重算 Git blob，并明确这种检查不建立全来源数学正确性、实际模型身份或穷尽新颖性。本次只做该清单的结构和表述一致性核对，没有再次逐一下载或重算全部 80 个源正文。

## 3. 引用文件存在性

TASK 作为执行输入引用的 ASSESSMENT_AND_DECISION、MATHEMATICAL_PROGRAM、HOSTILE_REVIEW、EXECUTION_CONTRACT、SOURCES 已全部存在；SOURCE_BINDINGS、READ_SCOPE、DESIGN_REVIEW、STATE_DELTA 亦存在。`coordinator_audits/` 中的 C151 数学审查、证据审查、C152 数学设计审查、执行合同审查与反例策略报告均已存在。READ_SCOPE 所称 C151_MATH_AUDIT 位于该审查目录。

本次检查时 CHECKSUMS.sha256 尚未生成，PUBLICATION_RECEIPT 尚未建立；两者属于随后冻结清单和分提交发布回执的正常步骤，不在“现有执行输入均存在”的断言内。必交研究结果清单中的 RESULT、RESONANCE_LEDGER、PHYSICAL_TRACE_MATCH 等是本地 C152 的未来交付物，不应作为网页 PREPARED 阶段已经生成的文件报告。

## 4. 新增 GLOBAL_CB_WITNESS 的边界

TASK 与 STATE_DELTA 均规定该分支至多一次、有具体机制且先冻结共同参数。它不允许两障碍物使用不同照明，也不允许把任意参数扫描或近零残差当精确见证。

该分支若在 κ0、δ0 得到精确候选，终验必须同时变换两个障碍物到原固定 κ、δ，并证明完整物理条件和精确同远场。文本明确外壁通常不再是原 K，故结果只可能服务于一般 CB 见证，不能宣称原固定 K 的 T_QN 或 P152 已关闭。STATE_DELTA 对这一点没有相反表述。

本记录只核该分支的任务、状态和范围一致性；共同相似变换公式及数学可行性由数学审查承担。

## 5. 发布、启动和终场一致性

- ROUND=C152，使用 continuation_152 新 activation；下一轮自动启动禁用，结束后不自动 C153。
- PREPARED_FOR_USER_LOCAL_START、`local_activation_started=false`、`local_T0=null` 一致。用户把不可变任务交本地协调器后才开始唯一十小时；网页发布本身不生成运行事实。
- C151 的 old full Xi interval、C0≠0 限制、无新域/新中部保持不变；C152 设计没有继承 C151 的 correct。
- `new_native_or_Lean_acceptance_in_this_packet=false` 与 `COORDINATOR_RESEARCH_AND_DESIGN_REVIEW` 一致。
- native 参数内须实际含完整声明依赖、作者/实际 wire 原件分开、换行归一披露、具体返回文件哈希绑定等条款仍在。
- 旧 Goal、旧进程、其他项目和保护对象的边界未改变；没有新增重复权限确认门，也没有把一般数学困难改称权限阻塞。
- 全位似族排除只是准确子族结论；反例须完整原物理证书及独立核验。有限化和初始工具没有自动终场资格。

因此，在随后完成正常 CHECKSUMS 冻结及不可变发布回读的前提下，本次核心合同与证据设计检查无未解决的阻塞项。
