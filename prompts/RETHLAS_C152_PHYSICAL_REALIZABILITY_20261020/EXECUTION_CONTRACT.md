# C152 本地执行合同

本文件是 TASK.md 的组成部分。网页总控仅发布 PREPARED 工件；本地实际消费执行指令才开始新 activation。没有本地实际开始，不编造 T0、模型运行、额度使用或 Goal 状态。

## 1. 授权、模式与设备

~~~text
ROUND = C152
RH_MODE = RETHLAS_ONLY
HISTORY_VISIBILITY = V2_FULL_HISTORY
PRIMARY_DEVICE = B if available under the existing authorized workflow
ROOT_FINAL_AUDIT_DEVICE = A
REQUESTED_MODEL = existing authorized highest-capability Astra configuration
REQUESTED_REASONING = ultra
ACTUAL_MODEL_AND_REASONING = record actual attestation, else UNKNOWN
MAX_ACTIVE_MODEL_ROLES = 3
MAX_NATIVE_VERIFICATION_INFLIGHT = 1
TOTAL_WALL_CLOCK_LIMIT = 10 hours
AUTO_NEXT_ROUND = DISABLED
OLD_GOAL = read-only; do not resume
~~~

本地消费时授权包含原许可内普通 GitHub 读写、原生 Rethlas 作者研究、独立核验、一次针对实际失败的修复、私有增量上传及回读。不得为已授权日常步骤再次等待网页用户确认。服务和账户的实际权限仍须遵守，拒绝不得绕过。

沿用既有设备、账户、客户端与许可。B 可用时承担约 70–80% 高成本研究；A 保留独立总控和最终非作者裁决。不安装、升级、迁移账户、购买额度或强行初始化服务。请求模型/档位与实际后端证据分列；没有原生 attestation 则记 UNKNOWN。

作者与最终核验/审计使用分离上下文和工作区。最多三项在途模型角色包含作者、协调者、助手、verifier、Horizon 和任何模型守护；禁止三作者满载后再开第四核验。非模型进程另行登记。原生核验最多一个在途，前一个真实完成或明确取消后才提交下一个。

## 2. 统一时间

唯一 T0 在本地第一次处理执行指令时记录。准备、读取、研究、核验、修复、暂停恢复、上传、回读均计入同一十小时，不重置核验或恢复时钟。

- T0+8h：冻结主数学方向及最终候选。
- T0+9.5h：进入完整归档与收尾。
- T0+10h：停止本轮全部模型工作。
- 每两小时保存真实数学状态、完整候选共振块、实际物理迹证据和第一缺口；旧 Xi 区间与补偿另行保持原范围。

普通开放数学问题不叫权限阻塞。若某机制已有精确决定，且没有本轮可执行的新物理输入，经一次有根据的修正/替代评估后可提前 CHECKPOINT；先完成已授权且可做的数学整理、证据与归档。不得为了耗满时间重复外围变形，也不得以仅写条件性继续命题当完成主缺口。

## 3. 数学读取与核验

先读取 TASK 指定的准确基线，实际使用的承重前件必须重建并登记范围。恢复、hash、抽读、全文读取分别标记；不要求无目的重读所有历史。不得将没有数值 D 当作 INPUT_INVALID。

新成熟命题的核验输入包含完整冻结 statement、proof、精确依赖正文或明确绑定且实际读过的全文、claimed scope 和 exclusions。禁止将总控新设计、后续 phase-cut 或所列外部定理只作为“已知 correct”输入。

保存 request、发送/开始/返回、run ID、原字节 SHA-256、实际服务证据、接受映射和失败原件。CRLF/LF 保留原字节，JSON 语义相同与文件字节相同分别核对。

actual correct 只绑定实际发出的冻结包。若 wrong，保留所有原件和真实理由；允许一次围绕明确缺口的新版本修复及真实复审，禁止覆盖拒绝或把新 proof 绑定旧返回。作者自检、协调层评估、原生核验和 Lean 分开报告。

主研究采用 Rethlas。只有成熟冻结且对原目标有实质作用的命题、闭合依赖、实际可用已许可端点、时间和并发允许时，才切到现有 Horizon/Lean；记录一次实际 RH_MODE 转换。无实际 build/axiom audit 不写形式化完成。保留 no sorry/no admit/无语义替换。

计算若只用于研究，按 AUTHOR_RESEARCH 保存代码和原始输出。精确全参数、无根或根数结论须完整符号推导/严格包围；有限网格、小残差、最近根跟踪不作为证明。

## 4. 分支与所有权

新的普通本地作者分支用 author/*，数据位于 continuation_152 的全新 activation。未变大依赖只给不可变增量引用，不重复上传 C145–C151 全库。

保护 main、C064、canonical/control、原 fork、PR91、旧冻结归档和其他项目。不可因现有 root 任务授权而取得 canonical 晋升或合并权限；本轮不自行合并。

只管理本 activation 实际登记且 PID/创建时间、thread/run ID 仍匹配的对象。C151 及以前的已结束进程、旧 Goal、R008、CB2D 和其他会话都不属于本轮。不因名称相似、旧聊天或进程列表取得所有权。

状态/停止文件用临时文件完成后原子替换。作者、核验、守护、归档者的结束状态分别记录；错误原样保留。服务内部取消不可观察则记 UNKNOWN，不伪造完成。旧 Goal 最少必要只读确认状态；若实际读到不同于 paused 的状态，如实记录，不为满足字样修改它，禁止恢复。

## 5. 至少交付

- RESULT.md：原目标、最强真实新增、准确接受范围、一个第一未证箭头、唯一下一建议。
- CANDIDATE_FAMILY.md：原 K、合法 D_rho、固定参数、完整物理门及历史去重。
- RESONANCE_LEDGER.md：有限共振集、所有重数与表示、未决定块。
- PHYSICAL_TRACE_MATCH.md：实际外障碍物 g_K、完整谱迹、严格匹配或分离证书。
- REALIZATION_OR_EXCLUSION.md：真实反例胶合或准确子族排除，或精确未付条件。
- ACCEPTED_SCOPE_MAP.md、所有冻结包、实际请求/返回/接受绑定、拒绝与纠正原件。
- STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、CHECKSUMS.sha256、READ_SCOPE.json。
- 如使用计算，附源、环境、原始输出及严格证书；普通探索与精确结论分列。
- 全对象/依赖 SHA-256 索引、数学与运行状态分开的增量私有归档及新增路径远端回读。
- 唯一 T0/硬截止、角色/进程清单、实际退出证据、旧 Goal 最后只读状态。

先固定数学提交，再另建终场回执，避免同一提交自哈希循环。远端回读比较本次新增文件原字节；只验证索引或目录列表不叫逐路径正文回读。

终场只用仓库规定的一个 verdict：PROVED、REFUTED、CERTIFIED_NUMERIC、CHECKPOINT、INPUT_INVALID、AUDIT_FAILED。主目标未闭合时采用准确 CHECKPOINT；局部工具正确不把原 T_QN/CB 升格。

完成后不自动启动 C153，不恢复旧 Goal。

## C151 纠正记录继承

实际 native 只消费的参数须在发送前检查：新 proof 与所有声明依赖正文应确实位于其消费的 statement/proof 中。另存作者冻结请求和实际 wire 请求，任何换行归一都披露且保留原件。预发送失败不叫数学 wrong；不同返回副本可语义相同而原字节不同，哈希须绑定具体文件。

服务端内部状态不可观察时保持 UNKNOWN。进程退出判定用实际 PID/创建时间与退出观察，不能因旧对象句柄存在便断言仍运行；错误原样保留后另存纠正。
