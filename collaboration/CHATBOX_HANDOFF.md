# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V4
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = OPERATIONAL_MEMORY_AND_EVIDENCE_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-08
TIMEZONE = Asia/Tokyo
LAST_KNOWN_MAIN = dfe8aca4e31a26fcec01e2a7ee17e499f373e384; RECHECK_LIVE
REPOSITORY_VISIBILITY_LAST_VERIFIED = PRIVATE_ON_2026-09-05; RECHECK_WHEN_NEEDED
CURRENT_CONTRACT_REVISION = LONG_HORIZON_V2_20260908
MODEL_ALLOCATION_REVISION = A_ULTRA_B_MAX_20260908
DEVICE_A_MODEL_REQUEST = gpt-6-astra
DEVICE_A_LOCAL_REASONING_PRESET = ultra
DEVICE_B_MODEL_REQUEST = gpt-6-astra
DEVICE_B_LOCAL_REASONING_PRESET = max
REASONING_PRESET_AUTHORITY = USER_CONFIRMED_LOCAL_RH_CONFIGURATION
CAMPAIGN_ISSUE = 87
B_PRIMARY_ISSUE = 88
A_INDEPENDENT_ISSUE = 89
A_FIRST_DELIVERY_PR = 91
A_FIRST_DELIVERY_HEAD = 7f5cc78f0e17cbf74f0ebca7e8949383b44be066
A_CONTINUATION_AMENDMENT = A01_CONTINUATION_GATE_V1_20260908
A_CONTINUATION_ISSUE_COMMENT_ID = 5579137618
B_CURRENT_ACTIVITY = USER_REPORT_STILL_RUNNING; DO_NOT_INTERRUPT
PENDING_HANDOFF_PR = 90
HANDOFF_BRANCH = root/sprint10d-20260905-handoff
LEGACY_RESEARCH_PR = 82
LEGACY_RESEARCH_HEAD_LAST_VERIFIED = 713112cfdd1e10a43d65e220145da3926eee9d27
LEGACY_AUDIT_ISSUE = 84
LEGACY_CLOSEOUT_BLOCKS_NEW_DISCOVERY = FALSE
AUTOMATION_REBUILD = FORBIDDEN
TIMERS_AND_AUTO_MERGE = DISABLED
```

## 0. 新聊天框接管入口

使用已连接 GitHub，先读 main 上本文件，再核验 PR #90 的未合并更新；不能将候选文档声称为 main 已更新。读取 `control/PROJECT_CHARTER.md`、`AGENTS.md`、`collaboration/WORKFLOW.md`，再读 #87/#88/#89 最新正文、有效评论和实际产物。特别读 #89 的 A01_CONTINUATION_GATE_V1_20260908 评论及 PR #91。旧四/六轮上限和 Issue #86 的机械 A/B/B 轮换不能覆盖当前 B-first 长程研究要求。

核验实时 main、候选 HEAD、审计结果和必要来源。旧 #82/#84 另行处理，不阻塞新研究。接管报告 `LIVE_MAIN / ACTIVE_TASKS / EXACT_HEADS / VERIFIED_RESULTS / PENDING / NEXT_EXACT_ACTION`。不要让用户重新粘贴已有仓库资料，不无目的读取全部历史。

根聊天负责设计完整 Issue、分配 A/B 与 RH 模式、控制隔离、读取真实研究/verifier/运行产物、比较陈述/来源/依赖/作用域、组织非作者审计、按授权合并和更新交接。聊天摘要、作者 PASS、合并状态、文件名或模型共识均不是数学证明。本文件只是操作索引，不覆盖 Charter 或实际经审核数学证据。

## 1. 用户长期约束与模型配置

用户要解决原始大猜想，不希望强工作流被旧方法锚定；允许充分持续研究，要求尽量少的人工作业轮次。内部可分解引理和反复验证，但不把每个引理变成人工转发或新 Issue。

A=`ddd99-debug`，B=`yuezidd-eng`。两机都有现成 `$rh-workflow`、Rethlas、独立 verifier 阶段、Archon Horizon 与 Lean。A 所有数学推理角色使用 GPT-6 Astra / 本机 ultra，B 使用 Astra / 本机 max。包括 generator、verifier 和启动后的 Horizon 数学角色。外层模型选择不能自动证明子角色使用同样配置。

ultra/max 首先是用户确认的本机 preset，不据此发明 API 枚举、参数或两者优劣结论。使用现有支持映射；分别记录 requested 与 observable effective。无路由凭据时记 UNVERIFIED，不捏造、不据此无故停止数学。配置修正向后生效，旧 max 段不得回写为 ultra。无需重新安装、升级、全套 benchmark 或小模型试跑。

B-first 优先安排生成、主证明/构造、首次实现；A 深入独立研究并保留非作者审计额度。用户报告两机各有三倍 Pro：等额全部使用则总额比例是 50:50，不能同时宣称 B 占 80%；早期优先调度与最终总额不同。任务数和 CLI tokens 也不等于计费/配额占比。按真实重置窗口规划，未知记 UNKNOWN，保留约四分之一可规划容量用于最终认证。

默认中文 Markdown，操作说明简明，数学精确，实质回答附流程图。完整合同写 GitHub，用户主要负责本机手动启动和回报编号。不得建设新 dispatcher、timer、自动跨账号 repair/planner/merge；现有本机任务内的研究、verifier 修复和受支持续接允许。不擅自购额、切换收费 API、降模型、改账户/隐私设置或绕过限制。

## 2. 不变的终端目标与证据规则

以 `control/PROJECT_CHARTER.md` 实际字节为准：先固定 k>0 与 d∈S²，同一个系数一平面波 exp(ik x·d)。障碍物为 R³ 中有界开集、C∞ 边界、连通外域；不添加障碍物自身/边界连通、凸性、解析、对称、嵌套、尺寸、谱重数或有限参数假设。

唯一性覆盖整个原类；反例须同一固定 k,d、系数一入射下两个不同 admissible 障碍物对所有观察方向的完整复远场精确相等。更光滑反例可以属于原类；更窄唯一性只是 scoped。辅助入射、有限模态匹配、浮点小残差和局部非碰撞族均不等于终端结果。

标准定理可用精确一手来源、假设与实例化导入，不必重写教材；新增承重箭头不可用“标准论证”遮盖。数学正确、证据完备、新颖性、canonical promotion 分开；检索不到或字节缺失不等于数学为假。新颖性没有精确先行工作比较就记未审定。

## 3. 历史定位（不是本轮重新认证）

已合并且经非作者审计的精确作用域记录包含 G-001--G-004 桥接链和 MATH-004 trace provenance 修正。G-001 是共同无界外域场相等；G-002--G-004 限于有效物理 discrepancy component 的 H0¹ 弱本征函数、实虚独立和复重数至少二。MATH-004 区分外障碍物物理 q_plus=∂ν U_Dplus 与内障碍物场在人工外墙上的导数，碰撞前不能混同。

```text
TERMINAL_UNIQUENESS = NOT_PROVED_IN_ACCEPTED_RECORD
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED_IN_ACCEPTED_RECORD
OPEN18_2 = OPEN
UA_GLOBAL_001 = OPEN
MATH005 = REPAIRED_AUTHOR_CANDIDATE_PENDING_FIXED_HEAD_REAUDIT
```

R000 是当时供应字节的审计，其中旧 FIRST_EVIDENCE_BREAK=G-001 不覆盖后来合并的修复。false、unsupported、missing、checkpoint、scoped 结果分别保留；不能清零或静默升级。旧 #82/#84 不改角色/数学合同，作为有界并行收尾，不是新任务前置条件。使用时再核验最新报告，不把作者 PROVED 当根认证。

## 4. A01 首次交付与本轮根评估

2026-09-08 根聊天读取 #89 交付评论、PR #91 精确 HEAD、STATEMENT/SCOPED_STATEMENT、RESULT/SCOPED_PROOF、verifier 拒绝与修复输出、RUN_MANIFEST、RESUME、runtime/RUNTIME 及 CI 状态。没有重放全部 43 文件字节，也没有完成完整非作者定理或文献新颖性审计，故不作晋升。

```text
PR91_STATE_AT_READ = OPEN / DRAFT / UNMERGED
PR91_HEAD = 7f5cc78f0e17cbf74f0ebca7e8949383b44be066
A01_OUTCOME = SUBSTANTIVE_SCOPED_CHECKPOINT
ORIGINAL_TARGET = UNRESOLVED
CANDIDATE001 = wrong / 0 critical errors / 1 gap
CANDIDATE002 = correct / 0 critical errors / 0 gaps / SCOPED_BUNDLE_ONLY
CROSS_DEVICE_AUDIT = NOT_RUN
HORIZON_MATH_RUN = FALSE
LEAN_BUILD_AND_AXIOM_CHECK = NOT_RUN
```

A 的主要产物是 L1--L6、IC/TR/GL、X0--X8 的限定包。谱重数机制由作者明言为已知；相位绕数 L4 和热核/幺正辅助反模型 X7/X8 是值得保留核验的候选，不在本交接中判为文献级新定理。L4 的非单连通结论针对 V={U≠0} 的连通分量，不是声称失配腔 C 本身必须非单连通。

第一次 verifier 指出：任意开集上 H0¹ 加连续性不推出每个边界点取零；穿孔球给出反测。第二版将逐点零边界写入独立 L4，并由物理腔引理 L2 单独保证，不增加物理目标假设。这次修复是有效的检查记录，但 scoped pass 不是终端 pass。

剩余 B1 是实际障碍物几何/完整外延允许的 Cauchy 迹能否实现全部指定平面波 incoming 系数并形成失配腔。IC 是约束公式，不是该真实几何迹空间的 range 定理。只有重写成“physical compatibility”不能称原问题已被严格缩小。

运行记录列出：首次 generator 249241、同 session continuation 207706、两次 verifier 113934 和 142152 个 CLI-reported tokens；四数算术和 713033 不是精确计费、独立思维 token 或账户余量。manifest 报告未触及账户/花费限额；RESUME 明说是数学 checkpoint 而非工具/额度阻塞。effective model/effort 仍 UNVERIFIED，隔离 PARTIAL。

runtime/RUNTIME 记载本机 run_rethlas_task.ps1 只启动一次 codex exec，不自动续接；控制器曾实际续接一次。可判断现有材料没有证明硬上限迫使停止；不能未经原始运行证据断言某个隐藏 timer 或模型问题。上一合同允许“实质结果需根裁决”作为出口，条件过宽；此次优化对此收紧，不指控 A 伪造成功或违规。

## 5. A 专用续研门：已写 Issue #89 comment 5579137618

当前用户说 B #88 仍持续研究。不要停止、改写其运行合同，或将 A 的数学结果/旧历史发给 B。根层可检查 A；A 首次盲产物已冻结，下一步是它自己的连续研究，不冒称新独立盲样本。

A 保留 PR #91 的原 HEAD 和 candidate001/002，不 force-push/rebase 删除历史。在原分支 `author/sprint10d-a01-independent-control` 和原 write root 下追加 continuation_001，不新建碎任务或重复整包。根聊天已经发布续研授权，但没有启动本机进程。

核心规则：

```text
SCOPED_PASS != ORIGINAL_TARGET_CLOSED
PROCESS_EXIT_ZERO != CAMPAIGN_DONE
CHECKPOINT_PUBLICATION != STOP_AUTHORIZATION
```

若原目标未闭、无真实资源/权限/用户停止边界且有具体可执行下一数学动作，外层控制器应使用既有支持的 session resume 下发实质续研，不因子代理正常返回而结束。使用已核验的 A session ID，避免全局 --last 恢复错任务；旧 session 不可用时用原问题+A 自身工件构成新续接上下文。不安装新 daemon，不假装单次调用无限，不强制最低时长/最低 token，也不重复无效循环。

在现有状态/RESUME 中区分 `SCOPED_VERIFIER_STATUS / TERMINAL_COVERAGE / ORIGINAL_TARGET_STATUS / NEXT_EXECUTABLE_MATHEMATICAL_ACTION / CAMPAIGN_STATE / STOP_REASON / STOP_EVIDENCE`。不更改原生 verifier JSON schema。正确性检查还需配一个独立的目标覆盖/续研评估：它具体证明什么、终端还缺什么、能否在现有权限下继续。

合法停止仍包括完整候选需外部审计、用户叫停、可核验硬故障/配额，以及经过实质异质尝试和 fresh 续研评估的研究僵局。后者需说清缺什么外部信息/授权；“B1 很难，交根处理”但 RESUME 又列本地下一动作，不足以自动终止。保留最终审计容量，未知预算不编造。

A 下一数学方向来自它自己的 IC/B1：把“physically realizable range”变成不预设碰撞的未知量、空间、算子/方程和精确约束，证明新增物理几何性质，或严格构造能满足所有入射模态的对象；允许选择终端关联更好的不同机制。不得重复已认证的必要条件/辅助算子反例来替代 B1。继续 Rethlas 深入推导、反测、精确文献实例化；Horizon 只在能验证决定性新步骤时启用，不为流程完整而形式化无关背景。

## 6. 整体长程协作

#87 总合同、#88 B、#89 A 为 LONG_HORIZON_V2_20260908，叠加 A_ULTRA_B_MAX 和 A 专用续研修正。ID 中 20260905 是创建日；计划东京 2026-09-08 至 09-17 的十个日历日只是目标窗口，记录真实运行，不保证十天或三回合突破。

阶段 I：两机独立长程研究。每机一个外层控制会话；B 内部最多两条并发重型 lead+各自 verifier，A 一条 lead+verifier，重型子代理同计预算。独立种子先冻结再同机综合，跨设备未授权不揭盲。无需人为四/六轮上限，不因初次失败就退出。

阶段 II：两机独立工件冻结后，根层精确对照历史，选择最多两条终端关联机制；B 通常主攻与首次实现，A 异质攻击。每机一个整合研究任务，内部管理多个引理；假设性下游不得晋升。

阶段 III：全链候选冻结，A 审 B 贡献，B 审 A 贡献；共同贡献另起未参与生成的 review context，并承认只是技术代理复核而非独立人类同行评审。修复后复审整合链，不只末段。终端状态遵守 Charter 专家审查要求。

## 7. 输入隔离和历史使用

统一输入：`fa3578365f746775da00d0a07058751b7e7391da:prompts/SPRINT10D_20260905/BLIND_TERMINAL.md`。只给发现者该文件、中性目标与公共 RH 指南，不给控制器历史、交接文档或 campaign 旧方法叙事。

V0=原问题；V1=已审计陈述/假设/范围，无路线叙事；V2=完整历史，冻结后根层/历史比对者读取。独立目录/session/memory/verifier/检索索引，支持时限制私有库访问；branch/worktree 或文字禁令不等于 ENFORCED。公共一手文献可用。独立重发现相同旧对象不自动是污染。root 层看过历史不授权把历史传给 A/B 未揭盲者。

历史反例必须假设/对象精确匹配才能否决新机制。冻结后不能回写最初盲产物。A 当前续研只用 A 自身结果及公共来源，保持 B 首轮输出不受污染。

## 8. 形式化、工件与发布

Rethlas 首先探索；重要陈述/证明/边界冻结且实际 fresh verifier 通过后，可在同任务内预授权 Horizon 关键核，明确 task/write-set，不用 horizon run '*'。这些 RH_MODE 是任务政策，不是假装官方 CLI 参数。

FORMALIZATION_CLASS=REQUIRED/KERNEL_ONLY/DEFERRED_WITH_EXPLICIT_INTERFACES。检查定义、量词、全部 theorem 参数/typeclass、#print axioms；警惕 `(bridge : DesiredClaim) -> DesiredClaim`。零 sorry、作者 verifier pass、Horizon done 或某矩阵 Lean 化都不是全 PDE 目标成立。非形式化但严谨审查的 scoped 结果仍有价值。数值承重要求源码/raw/完整误差与尾界/存在或排除论证。

核心交付：STATEMENT、实质 RESULT、真实 verification 或 NOT_RUN、RUN_MANIFEST、RESUME、CHECKSUMS，按需加 Lean/证书。Manifest 不自哈希也不哈希反向覆盖它的 checksum 文件；CHECKSUMS 覆盖其他交付文件但不自身。PDF 是阅读工件，不每次微修复生成。A01 首批已包含43文件，后续只追加必要增量，不以更多文件代替数学。

作者分支单写者；一般一 Issue+一 PR。重大数学/依赖改动使相关下游批准失效。最终重放绑定 base、author SHA 和测试过的集成树；base 变动不可继承旧集成 PASS。优先 merge commit 保留作者 HEAD；若 squash，比较已重放集成树与最终树，而非一般要求作者分支树等于合并树。

不跨机同步 `.archon-horizon/`、活跃 memory、session、PID/locks、凭据、.env、.lake/olean/venv。GitHub 只放净化的冻结数学/验证/版本/重放证据。CI 只做确定性 schema/hash/build/axiom/replay，不付费调用模型。保护/规则集建议不等于实际启用，不为本轮重建权限或账户系统。private 不等于秘密保险箱或盲实验隔离。

## 9. 操作状态和历史入口

PR #90 仍是待合并交接更新，不改 main、control、#82 代码或 #84 数学合同。其输入已可按固定 commit 读取。此次 A 续研仅发布在 #89；未修改 B #88 的运行任务或总合同，不宣称本地进程已启动。读取实时状态后再决定后续操作。

按需历史路径：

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
research/SPRINT-10D-20260905/A01/**  # first delivery only at PR91 frozen HEAD until merged
```

索引过时与证据缺失应报告，不能从 hash 反造字节。MATH-005 合并前按 #82 精确 HEAD 称候选，不借作者状态晋升。

## 10. 更新纪律和接管简句

根级任务/结论/模型/资源/审计状态改变时，在实际用户对话内更新既有 root PR 或明确持久 Issue 增量，未合并明说；不承诺后台监控同步。读取最新 blob SHA，避免覆盖并行修改。旧版由 Git 保存，正文只留当前事实、约束、证据指针。

```text
读取 ddd99-debug/single-far-field-root 的 CHATBOX_HANDOFF.md 和 PR90 更新版，
以及 #87/#88/#89 最新合同、#89 comment 5579137618 和 PR91 固定产物。
A=Astra/ultra，B=Astra/max。B 仍研究时不要打断或提前透露 A/历史结果。
A 首次 scoped checkpoint 不是原目标完成，应按已有续研门从原任务继续。
核验 live main/PR/HEAD，不重建基础设施，不要求我粘贴已有仓库材料。
输出 NEXT_EXACT_ACTION，维护 B-first、长程研究、少轮交接和真实证据。
```

```mermaid
flowchart TD
    H["交接文档与实时合同"] --> B["B 88：max 持续独立研究"]
    H --> F["A 89 / PR91：初次限定结果冻结"]
    F --> G{"原目标闭合或存在有证据的停止条件？"}
    G -->|否，仍有实质下一步| A["A ultra：原任务续接；攻 B1"]
    A --> G
    G -->|完整候选或真实外部阻塞| R["根层接收整合产物"]
    B --> BF["B 独立产物冻结"]
    R --> J["授权揭盲、历史比对、联合攻关"]
    BF --> J
    J --> V["全链交叉审计 / 关键核验证"]
    V --> D["精确裁决并更新交接"]
```
