# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V7
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = OPERATIONAL_MEMORY_AND_EVIDENCE_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-08
TIMEZONE = Asia/Tokyo
BASELINE_POLICY = AUTONOMOUS_TERMINAL_V1_20260908
CURRENT_EVENT = USER_APPROVED_ON_DEMAND_A_RELAY_AFTER_B_IMPASSE
ACTIVE_EXECUTION_CONTRACT = ISSUE_89_LATEST_BODY
ACTIVE_CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
A_EXECUTION_STATUS = AUTHORIZED_AWAITING_USER_LOCAL_START; NOT_STARTED_BY_ROOT
A_DISPATCH_COMMENT = 89 / 5584692901
B_HOLD_COMMENT = 88 / 5584696227
B_GOAL_STATUS_LAST_REPORTED = BLOCKED
B_RESUME_OR_NEW_RUN_BY_ROOT = NONE
NORMAL_BUDGET_PRIORITY = B_FIRST_WITH_EVENT_TRIGGERED_A_REVIEW_OR_RELAY
CHATBOX_ROUTE_ADVICE = OPTIONAL_AND_FALSIFIABLE
A_PR = 91
A_LATEST_DELIVERED_HEAD = 025b3c2e8cc54a2b924f5b7866550214164127f1
B_PR = 92
B_LATEST_DELIVERED_HEAD = 7a0e1423a4ee468bb715884724e70793f1a06f0c
A_FIRST_FROZEN_HEAD = 7f5cc78f0e17cbf74f0ebca7e8949383b44be066
B_FIRST_FROZEN_HEAD = c7699df4c96d5c1101f5832fe42ac9f493e4d1f7
DEVICE_A_MODEL_PRESET = GPT-6 Astra / local ultra
DEVICE_B_MODEL_PRESET = GPT-6 Astra / local max
REVEAL_STATUS = FRESH_CONTEXT_POST_REVEAL_REASSESSMENT; NOT_NEW_HISTORY_NAIVE_BLINDNESS
PENDING_HANDOFF_PR = 90
HANDOFF_BRANCH = root/sprint10d-20260905-handoff
PREVIOUS_HANDOFF_COMMIT = 76b1c2b63ba4c90e243ac56889df12df5509aac2
LAST_KNOWN_MAIN = dfe8aca4e31a26fcec01e2a7ee17e499f373e384; RECHECK_LIVE
REPOSITORY_VISIBILITY_LAST_CHECK = PRIVATE_ON_2026-09-05; RECHECK_WHEN_NEEDED
LEGACY_PR_AUDIT = 82 / 84
LEGACY_CLOSEOUT_BLOCKS_NEW_DISCOVERY = FALSE
AUTOMATION_REBUILD_TIMERS_AUTO_MERGE = FORBIDDEN
```

## 0. 新聊天框接管

先用连接的 GitHub 读 main 上本文件，再核验 PR #90 的未合并更新；不把候选文档称为已进入 main。读取 `control/PROJECT_CHARTER.md`、必要发布规则、Issue #89 当前正文与有效补充、Issue #88 最新交付和调度评论、PR #91/#92 实际 HEAD。用户已同意现在启用 A，不再执行旧“A 一直待命”的指令；本地启动仍需用户实际操作。

最新合同是 #89 `A_INDEPENDENT_RELAY_V1_20260908`。它属于 #88 自主终端政策中的按需接力，不恢复旧路线指挥。#93 已按完成交付阶段关闭，非解决猜想；其数学内容仅为可选备忘。#87 曾有一条更新评论被工具安全状态拦截且未重试，因此不能假定其旧正文包含全部最新政策。当前以成功发布的 #88/#89 和本交接增量为准。

接管报告 `LIVE_MAIN / ACTIVE_CONTRACT / EXACT_HEADS / EVIDENCE_STATUS / LOCAL_EXECUTION_KNOWN_OR_UNKNOWN / NEXT_EXACT_ACTION`。GitHub 已有内容直接读取，不让用户重新粘贴；不能从仓库文本推断本机实时进程。旧 #82/#84 单独处理，不阻塞本任务。更早详细记录保留在 PREVIOUS_HANDOFF_COMMIT 和原数学路径，不复制长证明进本索引。

## 1. 用户长期要求：固定目标，研究者自主选路

用户担心根聊天反复指定数学路线会锚定更强的本地团队，要求减少人工转发，允许充分长程研究。根聊天负责原始目标、证据/来源/版本、必要独立检查与交接；任何数学建议可被拒绝、修正或反驳，没有特殊证明权威。不能让执行者为证明根建议正确而工作。

环壳、解析尺度、R1--R4、G_EXACT/G_PURE、E1/E2 是特定机制的资料，不是穷尽分类或所有解法必经关口。既不强迫继续，也不因旧或有局部障碍而一概禁止。A/B可自主研究唯一性、反例、旧方法改进或新机制，不逐引理申请许可。

正常由B优先持续主攻，A不默认重复并行整题。关键归约、完整候选、实质争议、已记录僵局或B可用研究容量不足时启用A；不必等B余额归零。当前正是该事件触发，A接力而B暂缓。B-first不是永久禁用A，也不是必须耗尽某个账号。

中文Markdown，操作说明简明，实质回答有流程图；完整合同放GitHub。用户手动启动，本聊天仅在实际回合操作，不后台监控。没有保证十日或固定轮数成功。无机械A/B/B轮换、固定路线数/引理数/最低token/最低时间。内部可以分解和反复修复，但不每个节点新建Issue/PR。

## 2. 不变数学目标与证据规则

权威：`control/PROJECT_CHARTER.md`。先固定k>0、d∈S²，同一个系数一入射exp(i k x·d)。D为R³有界开集，边界C∞，外域R³\closure(D)连通。散射场在完整外域满足Helmholtz并出射；总场=入射+散射场，在全部障碍边界为零。

唯一性需覆盖原完整类别：固定k,d下全观察方向的完整复远场相等推出D1=D2。反例需这同一k,d与入射下两个不同admissible障碍物精确等数据。不能加障碍物/边界连通、凸、解析、星形、对称、嵌套、尺寸、特征重数或有限参数条件替代一般唯一性。更光滑反例可属于原类。辅助入射、平坦或小残差、有限模态相等、局部no-go或Lean核不等于终端结果。

净化输入：commit `fa3578365f746775da00d0a07058751b7e7391da`，`prompts/SPRINT10D_20260905/BLIND_TERMINAL.md`，SHA256 `a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3`。本文件数学部分保持不变；其中最初盲轨的访问/路线数程序由当前#89分阶段访问合同替代，不修改原输入来隐藏此区别。

标准定理可精确引用并核验假设，不重写教材；新增承重命题须证明。数学正确、证据完备、新颖性和canonical promotion分别记录。检索失败/缺字节不是命题为假。历史R000是当时供应字节的审计，旧G-001缺口不推翻后来合并的G-001--G-004修复；不得因此从头重启证据管理。no-go只约束其明确对象/假设，未找到证明不是穷尽证明。

```text
TERMINAL_UNIQUENESS = NOT_PROVED_IN_ACCEPTED_RECORD
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED_IN_ACCEPTED_RECORD
RECENT_A_B_RESULTS = SCOPED_CANDIDATES_WITH_REPORTED_NATIVE_CHECKS
ROOT_PROMOTION_THIS_DISPATCH = NONE
A_PR91_B_PR92 = UNMERGED
```

## 3. B 的最新僵局状态与解释边界

本次实时读PR92确认HEAD=`7a0e1423a4ee468bb715884724e70793f1a06f0c`，open/non-draft/unmerged，592文件。作者报告Goal经过三次无进展复核后BLOCKED，研究和Horizon进程已结束。根聊天未读取其C盘实时RESUME，也未完整重放这些592文件；不能把报告当本机实时探针或最终数学认证。

B自主阶段的N16否定特定标量动量单调性，N17给嵌套接触刚性，N18限制可见相交集合，N19给非Dirichlet辅助场与单复源排除。均有报告的实际scoped verifier接受，仍留下分离/许可交叉/隐藏等构型；不是原始唯一性或合格反例。N18选定八个Lean声明有作者报告的编译/axiom/reviewer证据，范围为KERNEL_ONLY，完整PDE/几何与原猜想未形式化。声明和源依赖仍须按使用范围检查。

当前依据入口，均在上述B HEAD：

```text
research/SPRINT-10D-20260905/B01/autonomous_epoch_001/RESULT.md
research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/RESULT.md
research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/RESUME.md
research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/audits/PHYSICAL_GAP_REVIEW.md
research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/audits/CURRENT_PHYSICAL_BRIDGE_SOURCES.md
```

冻结RESUME里的ACTIVE是较早观察；Issue88/PR92的后续BLOCKED不是伪造矛盾。先前报告的账户44%使用/56%剩余及后续46%/54%是共享窗口历史观察，不是本轮实时余额或精确费用。

上一根评估将停滞区分为真实局部数学缺口、外层阻塞复核、可能的旧结论锚定；没有证据诊断“信心不足”。官方Goal三回合阻塞规则与回报相符，但不等于本机版本逐字验证，也不等于三次新长程数学研究。不要修改原生安全/停止规则或重复点恢复冒充新探索。

本次根操作只是核验当前元数据、更新#89任务及交接；既不声称B所有数学已过独立审查，也不声称知道最后三回合全部本机执行过程。

## 4. 当前动作：A 独立判断后实质接力

已成功发布#89替换合同 `A_INDEPENDENT_RELAY_V1_20260908` 及comment `5584692901`。#88 comment `5584696227`登记B保留当前状态、A按需接力。未新建研究Issue/作者PR，也没有由根启动/停止本机进程。

A在新的控制/研究上下文使用现有Astra/ultra RH；不复用旧对话作为路线指令。保留已获得数学，不清零。先给研究lead原始题目和需要的精确限定陈述，让其独立形成初步判断；随后比较B僵局叙事与相关完整证明。初步判断可为论证尝试或可检验问题，不要求预先有新定理；不设置额外人工冻结门。若理解陈述需要完整证明，可提前取用并记录，而不是被访问格式阻断。

这是fresh-context post-reveal，不冒称A从未接触任何历史。没有必要先审查全部592文件。实际使用某个承重结果时，才完整读相应证明、假设、拒绝/修复和证书。B的BLOCKED和根建议不是结论权威。A既不必认同B，也不必为制造新颖性找出不存在的错误。

探索准入：明确且可实际执行的数学问题。证明验收：严格证据。这两者分开；不能要求先有被验证的新想法才启动产生新想法的研究。允许标记暂设假设并测试，不能把它们放进终端证明当已知。不得只查“有没有新输入/进程”、重述B缺口或写路线清单后自动结束；有实质下一步就继续原任务。

A可自主研究完整唯一性、精确构造或任何有效方法，不给新PDE/拓扑/环壳路线配额。原问题始终是Goal，局部审查完成不标原Goal完成。真正完整候选、能显著改变B后续投入的已验证数学输入、真实工具/容量边界、用户停止或实质探索后的新僵局可以集中交接；无强制无限运行。

A发布：继续 `author/sprint10d-a01-independent-control` / PR91，从实际最新兼容HEAD继续，不能按旧SHA回退。新增仅放 `research/SPRINT-10D-20260905/A01/independent_relay_001/`。同一PR保存初步判断、研究证明、scope比对、实际verifier、RESUME及必要manifest/checksum/证书。既有190文件和旧失败记录不重写。不得改B、control、scripts/tests/workflows或原输入。

A产出实质可检验输入后，再决定交B主攻或由A继续；没有保证这轮必然解除僵局。B当前不需再发提示词、不自动恢复，A无跨设备进程权限。B-first作为通常预算路由保留。

## 5. 单条启动、Goal与本机执行

用户曾指出先发/goal、再发RH要求会让第一步提前开始长思考。以后给一条完整启动消息，同时包含原始目标、先读取本机 `$rh-workflow` 和GitHub合同的顺序、模型/写集/停止边界。不要又要求发两条启动消息或开两个研究任务。目标不是“完成Issue/报告”。实际Goal状态以本机可观测结果为准；自然语言声称激活不够。

保持用户现有配置：A数学角色Astra/ultra，B Astra/max；local preset不等于已证官方API枚举，不发明参数、不擅自等同。missing effective receipt记UNVERIFIED，不因此无故停止或重装。环境只记录一次；禁止下载替代runtime、升级/benchmark整个环境、模型降档、购额/兑重置、额外付费API或绕限。

一个A实质lead加独立verifier与有界现成子任务即可，不无穷递归团队。保存原始问题、已证/未证、精确失败和下一动作；支持续接就从工件续接，技术run结束不是数学完成。也不重复相同空转、编造成功或设最低token/小时。遵守实际Goal生命周期与用户停止，不能用prompt绕过其安全边界。

A/B均留最终检查/修复容量。用户各3倍Pro若等额全用，最终同单位比例为50:50；前期B优先不等于最终80%。未知预算记UNKNOWN，时间/CLI tokens不当精确计费。根聊天不承诺后台监管或未来主动结果。

## 6. 已保留的早期成果与来源

A首次43文件：`7f5cc78...`，谱重数、相位绕数、全模态incoming、热核/幺正点质量核反模型。第一verifier因H0¹+连续不推出所有边界点零而拒绝，第二版明确逐点条件并由物理腔另证，scoped通过；不改变原始物理类。

B首次399文件：`c7699df...`，辅助degree0/3种子、C6一阶失败、C7修复、C8横截、C9形式全阶、C10参数光滑/空间解析flat族，C11位移下界、C12移动奇性、C13传播阻碍；另外有有限fiber、有限多极排除、辅助环面。C2指数多项式核曾选择性Lean化，不是整个散射证明。25次scoped接受、30个模型context不等于独立新定理数或终端认证。

JOINT-001已交付：A HEAD=`025b3c2...`，新增147文件；B HEAD=`2d302df...`，新增102文件。A固定种子修正的物理残差发散与几何适配对角正控；B指定解析空间中的实际moving-range反模型。均限定于相应算法、图像与空间，不排除一切构造。A第三核验纠正总场/出射散射场混同，第二核验临时Python偏差后来用原环境重放，保留原记录；B J14非法扩大到非线性gauges被拒后修复，J15扩大链报告29条通过，仍scoped。两边本joint阶段无新全套Lean结论。

这些文献/数学新颖性未由本交接认证。G_EXACT/G_PURE和E1/E2未闭只是旧混合入射路线状态，不决定A当前必须研究什么。所有详细版本可从原提交和V6 handoff取回，不能用摘要替代承重证明。

## 7. 验证、出版和安全边界

fresh verifier检查实际完整陈述/证明，重大修复后重验，不只验末段；原拒绝和修复保存。作者侧模型检查不等于跨设备最终认证，模型多数不证明。A参与过的贡献不能由自己作非作者审稿；隔离新上下文仍须说明代理独立性的限制，不冒称独立人类同行评审。

Horizon按承重价值选择，不为走流程形式化易题。冻结重要命题/证明后可在同任务中使用，非每引理人工交接；不运行无边界 `horizon run '*'`。标REQUIRED/KERNEL_ONLY/DEFERRED；查Lean定义、量词、所有参数/typeclass、公理和build，防止未证桥作为假设造成伪闭合。计算存在/排除要源码/raw/全误差与尾界；小残差只算诊断。

一分支一写者；原PR追加，不force-push/rebase抹历史，不改对方或主分支。最终集成审查绑定base、author SHA和被测试的集成树，变更使对应批准失效；默认保留作者HEAD的merge commit，squash要比较已验集成树和最终树。CI仅确定性，不调用模型；普通checkpoint不自动晋升。

manifest不自哈希或哈希CHECKSUMS，CHECKSUMS覆盖其他工件而不自身。GitHub存净化数学/来源/真verifier/Lean/证书/环境hash；凭据、.env、原始私有生成记录、活跃 `.archon-horizon/`/memory/session/locks以及可重建缓存留本机。两机不网盘或Git同步活跃控制面。PDF是可选阅读工件，不每次修复生成。

PR90继续未合并，尊重旧#84 main-delta约束；新任务读已提交输入不等该PR合并。不改#82数学HEAD或canonical控制。private为历史可见性快照，发布前实时核验，不擅自改public或账户/权限；private不是secret vault。终端成果依Charter外部专家审查要求处理。

## 8. 历史入口及更新纪律

```text
control/PROJECT_CHARTER.md
control/CANONICAL_STATE.md
control/CLAIM_LEDGER.csv
control/workflow.json
rounds/R000/audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md
rounds/R000/p0_g001/account_B_candidate/**
rounds/R000/p0_g002_g004/account_B_candidate/**
research/MATH-001-UA-GLOBAL/**
research/MATH-002-RADON-CROSSWALL/**
research/MATH-003-PLANEWAVE-ANNIHILATOR/**
research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/**
evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/**
```

索引/历史状态与后来证据冲突时标明，不静默清零或升级。旧raw不可由hash反造。每次根级授权、模型、路线权限、交付或合并变更，在实际回合更新文档或可见Issue增量，不承诺自动后台更新。先读当前blob SHA再写，旧细节留Git。main与PR候选版本分开。

接管简句：

```text
读取 ddd99-debug/single-far-field-root 的 CHATBOX_HANDOFF.md 和PR90最新版本，
核验89的 A_INDEPENDENT_RELAY_V1_20260908 与88最新状态、91/92的真实HEAD。
当前B已有blocked交付；用户已批准A按需独立判断与接力，待本机实际启动。
保持原始数学目标，不强制旧路线，不清零历史，不重建工具。
恢复证据/目标/交接角色并报告NEXT_EXACT_ACTION。
```

```mermaid
flowchart TD
    B["B：固定checkpoint；保持blocked"] --> A["用户启动A / Issue89 / ultra"]
    A --> J["新上下文：原问题与精确陈述<br/>先形成独立判断"]
    J --> R["按需对照B完整证明与僵局报告<br/>自主选择并实际研究"]
    R --> V["fresh verifier；必要关键核形式化"]
    V --> O["同一PR91集中交付"]
    O --> D{"有何实质结果？"}
    D -->|新可检验输入| C["用户/根决定B续攻或A继续"]
    D -->|完整候选| E["完整非作者与终端验收"]
    D -->|新僵局或真实运行边界| F["精确保存；不声称全局无解"]
```
