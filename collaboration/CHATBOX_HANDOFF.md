# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V3
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = OPERATIONAL_MEMORY_AND_EVIDENCE_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-08
TIMEZONE = Asia/Tokyo
VERIFIED_MAIN_BEFORE_THIS_DOC_CHANGE = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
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

使用已连接 GitHub，先读 main 上本文件，再核验 PR #90 是否仍有更新版本；未合并文档不得谎称已进入 main。读取 `control/PROJECT_CHARTER.md`、`AGENTS.md`、`collaboration/WORKFLOW.md`，再读 #87/#88/#89 最新正文、评论、关联 PR 和实际工件。2026-09-08 已重写这三项合同为 LONG_HORIZON_V2；旧四/六轮上限不再适用。Issue #86 的机械角色轮换也不能覆盖当前用户的 B-first 长程研究要求。

同日用户随后校正模型配置为 A 使用 Astra/ultra、B 使用 Astra/max；此校正覆盖早前“两机均为 max”的描述。#89 正文与本文件已经记录设备差异；按 #87 的配置增量读取，不重新设计研究任务。

核验 live main、任务状态、候选 HEAD、审计结果和必要来源。旧 #82/#84 另行读取，不阻塞新任务。接管报告 `LIVE_MAIN / ACTIVE_TASKS / EXACT_HEADS / VERIFIED_RESULTS / PENDING / NEXT_EXACT_ACTION`。不要让用户重新粘贴 GitHub 已有材料；只在具体问题需要时读历史数学，而不是把全库灌入发现上下文。

本聊天框继续担任根协调者：设计完整 Issue 提示词，分配 A/B 与 RH 模式，控制信息隔离，读取研究和 verifier 产物，核对陈述/来源/依赖/作用域，组织固定 HEAD 非作者审计，按授权决定合并与下一步，更新交接。不能把文件名、聊天总结、作者 PASS、合并状态或模型共识当成证明。

## 1. 2026-09-08 用户最新长期偏好

- 两机均已配备可用 Rethlas、Archon Horizon 和整合的 `$rh-workflow`；用户最新确认：A 的数学推理角色用 GPT-6 Astra / ultra，B 用 GPT-6 Astra / max。适用于生成、verifier 和启动后的 Horizon 数学推理角色。启动时记录可观测路由/版本一次，不再安排安装、升级、全面 benchmark 或小模型试跑。实际执行证据不可得时标 UNVERIFIED，不捏造，也不因此无故停止研究。
- `ultra` 和 `max` 在此首先是用户确认的本机 RH 档位名称；不声称 ultra 是官方 API reasoning.effort 枚举，也不擅自将其等同 max。使用本机现有受支持的 preset 映射，分别记录 requested preset 与可观测 effective 参数。若映射确实缺失，记录精确配置问题，不发明 API/CLI 参数、不静默替换。
- 用户允许充分、长时间推理，要求尽量少的人工作业轮次。取消原 B 六轮、A 四轮停止线以及每条小引理都外部回报的做法。内部仍须精确分解、保存证明和独立检验，但不把内部子任务变成用户粘贴负担。
- 长程不等于盲目无限重复，也不保证单次模型调用无限运行。现有 RH 的技术限制、额度、上下文边界应保存 RESUME.md 并安全续接；若确需用户恢复，只给一条精确续接动作，不能从头重跑数学。
- B 优先承担大量生成、主证明/构造和首次实现；A 做一条深入独立研究线并保留后期审计容量。用户说两机各有三倍 Pro；若等额全用完，总量不可能同时 B 占 80%。B-first 是优先调度和前期投入，不是假造最终比率。
- 默认中文 Markdown，操作答复简明、数学精确，每次实质回答给流程图。完整执行合同放 GitHub，用户通常只需发送“执行 Issue #N”和回报编号。
- 不建设新 dispatcher、timer、自动跨账号 repair/planner/merge。现有本地 RH 内部研究、verifier 修复和保存/续接可以执行，不等于重建自动化基础设施。
- 不擅自购额、切换付费 API、降低模型、改变账户/隐私设置或绕过限制。用户随时可打断；长程仍留最终认证额度。

## 2. 不变的终端权威

以 `control/PROJECT_CHARTER.md` 实际字节为准：先固定 k>0 与 d∈S²，入射严格为同一个系数一平面波 exp(ik x·d)。障碍物为 R³ 中有界开集，边界 C∞，外域连通。无障碍物自身或边界连通、凸性、解析、对称、嵌套、尺寸、谱重数、有限参数限制。

唯一性须覆盖整个原始类别；反例须同一固定 k,d、同一系数一入射、两个不同 admissible 障碍物的完整复远场对所有观察方向精确相等。更光滑反例可属于原类；更窄唯一性只是 scoped。浮点小残差、有限模态匹配、辅助入射和局部非碰撞族都不是终端结果。

精确文献定理应保留来源、假设和实例化；无需重建每个基础工具的教材证明，但新增承重箭头不可凭名称或“标准论证”补齐。模型检索失败不等于命题为假；数学正确、供应证据完备、文献新颖性、canonical promotion 分开判定。

## 3. 当前数学历史定位（不是本次重新认证）

此前已合并且非作者审计的精确作用域结果包括 G-001--G-004 桥接链及 MATH-004 trace provenance 修正。G-001 为共同无界外域场相等；G-002--G-004 限于有效物理 discrepancy component 的 H0¹ 弱本征函数、实虚独立及复重数至少二，不能扩大到任意对称差分分量。

MATH-004 区分正确的外障碍物物理 q_plus=∂ν U_Dplus 与内障碍物场在人工外墙的导数；碰撞前不可混用。

```text
TERMINAL_UNIQUENESS = NOT_PROVED_IN_CURRENT_ACCEPTED_RECORD
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED_IN_CURRENT_ACCEPTED_RECORD
OPEN18_2 = OPEN
UA_GLOBAL_001 = OPEN
MATH005 = REPAIRED_AUTHOR_CANDIDATE_PENDING_FIXED_HEAD_REAUDIT
```

R000 是历史供应字节审计，其中当时的 FIRST_EVIDENCE_BREAK=G-001 不得覆盖后续已经合并的修复。历史 unsupported、input missing、false、checkpoint、scoped theorem 分开保留。不能为新研究静默升级它们，也不能因旧报告仍写缺证而把项目清零。

旧 PR #82/#84 的数学合同和作者/审计角色不变；当前只作并行的有界收尾，不是新原始猜想研究的先决条件。需要处理其结果时再读取实时报告，不假定作者写 PROVED 就已通过。

## 4. 长程合作：三个大阶段，不保证三轮解决

当前 #87 总合同、#88 B、#89 A 均为 LONG_HORIZON_V2_20260908，叠加 A_ULTRA_B_MAX_20260908 配置校正。任务与路径中 20260905 是创建日，不是实际启动证据。用户现在准备启动；计划东京 2026-09-08 为 D1、2026-09-17 为第十个日历日，并记录真实时间。十日是目标窗口，不能保证成果日期；用户允许有实质内容的长程工作，不因日程到点强行停止或降格验收。

### 阶段 I：独立深入研究

先启动 B #88，再启动 A #89，不必等 B 完成。每机一个新的本地 RH 控制会话；控制器读取 GitHub 合同、净化输入，数学工作者接收独立无历史环境。B 可在内部使用自由/证明/反例三个视角，但不强制做三个固定小作业。最多两个并发重型 lead+各自 verifier；A 一条 lead+verifier。独立种子冻结后可在同机新上下文内综合；跨设备和旧历史仍不揭盲。

两机内部自行完成路线比较、定理检索、反例攻击、完整推导、verifier 检查、修复、换方法和适用的计算。首个未证引理、第一次 verifier 失败或固定小迭代数均不是外部停机条件。严重停滞先内部攻击/改法；不得用同样的无效循环耗尽额度。

Rethlas 先行。重要陈述、完整证明和依赖边界冻结并通过实际 fresh verifier 后，同一任务内预授权 Horizon 形式化关键核，不要求用户再发下一条引理提示。Horizon 用明确目标和 write-set，不用 `run '*'`，不形式化无关的容易内容来代替承重缺口。

对外交付只有：完整证明/精确反例候选；已充分推进且确需另一设备/根层裁决的实质结果与精确障碍；真实输入/权限/运行器/额度故障或用户叫停。阶段报告不要求数学一定成功。

### 阶段 II：冻结后揭盲与联合主攻

根层读取两机固定产物，按精确假设与历史已证结果/no-go 对照。选终端关联最强的主机制和异质攻击，最多两条活跃主线。B 通常主攻与首次实现，A 独立攻击或备用构造；每机一个整合任务，不逐个微型 Issue。假设性下游探索可保留，但不得在上游未证时晋升。

### 阶段 III：完整交叉验证

冻结全链论文或反例及关键形式化/数值证据。B 产物由 A 新的非作者上下文审计；A 贡献由 B 新上下文审计。共同贡献需另起未参与生成的审查上下文并说明独立性的限度。完整检查量词、定义、非空性、几何、物理 provenance、依赖、误差和源文献；修复后检查集成链，不只最后一行。通过后才作根裁决并遵守 Charter 的专家审查要求。

三个阶段是减少人类交接的设计，不是承诺三个回合必然解决。无需把“必须十天成功”喂给数学工作者作为逻辑前提。

## 5. 输入隔离和历史复用

统一无历史输入：commit `fa3578365f746775da00d0a07058751b7e7391da`，路径 `prompts/SPRINT10D_20260905/BLIND_TERMINAL.md`。只有该文件及中性目标进入发现者，控制器不能把本交接文档、#87 历史或旧方法灌给子代理。

V0=终端问题；V1=已审计定理陈述/假设/范围，不给历史方法故事；V2=完整历史，仅冻结后根层/历史比对者读取。目录/session/memory/verifier/检索索引必须隔离；有条件时限制私有仓库工具权限。仅 branch/worktree 或提示词禁止不能称 ENFORCED；如实写 PARTIAL/UNVERIFIED。公共一手文献检索允许。独立重新发现相同旧对象不自动等于污染。

冻结前 A/B 不看对方产物。冻结后旧反模型必须在假设和对象完全匹配时才否决新路线；相似名称不够。保留原盲产物，不揭盲后回写为“早就知道”。

## 6. 资源、会话与证据

使用已就绪本机 RH 接口，记录实际版本与可用模型路由一次；不把用户确认写成容器实测。配置/自报不等于运行凭据，无法观测时记 UNVERIFIED。推理角色按用户要求 A=Astra/ultra、B=Astra/max，使用现有本机 preset 映射而非臆造 API 参数；机械 git/hash/JSON/build 用脚本。证明环境固定 exact SHAs、Lean/mathlib 与配置，不在活跃回合升级；前沿兼容测试另行隔离，非本轮前置大工程。

配置修正仅对后续执行生效；已执行的 max 段仍按真实配置记录，不回写为 ultra。若任务已启动，在受支持的续接边界应用配置并保留现有证明、verifier 与 RESUME.md，不为档位变动重做数学。根聊天修改 GitHub 任务不等于已修改本机运行参数。

使用现有运行器支持的长程设置，并记录它真实的有限 cap。技术上限或上下文压缩前保存任务状态、已证结论、未证义务、失败攻击、文件路径与下一动作。可用已有续接机制就继续；必须用户恢复时一次给出清楚命令，不声称后台监控。保留 RESUME.md，不无限累积聊天导致重做。

B-first 同时适用于设计任务的资源路由和实际生成/首次形式化。根据真实额度/重置分配，未知不估成精确 token；保留约四分之一可规划资源给最终审核/复现，不让 A 在早期重复发现耗尽。角色数量不等于额度比例，不强制 A/B/B 轮换。

本地控制面 `.archon-horizon/`、Rethlas 活跃 memory、PID/locks、session、凭据、`.env`、`.lake`/olean/venv 不跨设备同步。GitHub 只收净化的冻结证明、来源、真实 verifier JSON、Lean 源码/build/axiom report、计算证据和重放说明。PDF 仅阅读工件，不每轮强制重新生成或违反仓库二进制限制。

## 7. 形式化与晋升纪律

FORMALIZATION_CLASS=REQUIRED/KERNEL_ONLY/DEFERRED_WITH_EXPLICIT_INTERFACES。自然语言结果和形式化状态分别记录。核查 theorem 的定义、量词、全部参数/typeclass 假设及 #print axioms，警惕 `(bridge : DesiredClaim) -> DesiredClaim` 虽可编译但没有证明新内容。零 sorry、作者 verifier pass、Horizon done 都不等于终端结论。基础公理按显式允许清单处理，新增未证 PDE/目标接口不可隐藏。

计算承重须实际源码、raw、完整误差/尾界与存在/排除证书；普通浮点不晋升。非形式化但经严谨审查的 scoped 数学仍有价值；不强求整个散射教材在 Lean 中完工才研究。

一条作者分支只有一个写者。普通整合任务一个 Issue+一个 PR，跨版本审计绑定精确 SHA。重大改动使相关下游批准失效。最终重放记录 base SHA、author SHA、被检验集成树；base 移动后不能继续用旧集成 PASS。优先 merge commit 保留作者 HEAD。若 squash，比较已验证集成树和最终树，不误要求作者分支树等于含新 main 改动的结果树。

审查称 CROSS_DEVICE_NONAUTHOR_AGENT_AUDIT / CROSS_DEVICE_REPRODUCTION，不冒称两位独立人类学者。完整终端结论仍依 Charter 准备专家审阅。

## 8. 仓库、旧任务和操作边界

仓库最后可见性核验为 private；后续对外发布前实时复核，不擅改 public。private 不等于 secret vault 或盲实验隔离。

本次只更新 #87/#88/#89 的启动合同和现有 root PR #90 的交接文档，不改 main、数学控制或 #82 的代码。PR #90 仍未合并；其固定输入已经可读，新研究不用等它。旧 #84 的 main-delta 约束继续尊重，不为文档反复改旧审计数学标准。

CI 只做确定性 hash/schema/build/axiom/replay；不调用付费模型。规则集/保护的建议不等于实际启用；未经读取不可宣称已保护。不得为启动重建权限、账户或自动化系统。

## 9. 历史入口（仅按需）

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

MATH-005 合并前只能按 #82 精确 HEAD 称候选。索引和后续证据不一致时报告冲突，不静默挑方便版本。缺失旧 raw/certificate 不从哈希反造内容。

## 10. 更新与接管简句

根级状态变化时在实际聊天执行中更新文档或明确持久 Issue 增量；不声称后台自动同步。读取最新 blob 后更新既有 root PR，未合并就明说。旧版本由 Git 保留，正文只留当前摘要与证据指针。

```text
使用已连接 GitHub 读取 ddd99-debug/single-far-field-root 的
collaboration/CHATBOX_HANDOFF.md，并检查 PR #90 的更新版本。
读取 #87/#88/#89 最新 LONG_HORIZON_V2_20260908 合同和结果，
以及 A_ULTRA_B_MAX_20260908 配置修正：A=Astra/ultra，B=Astra/max。
另核验旧 #82/#84。恢复根协调角色，B-first，长程研究、少轮交接。
不要重启四/六轮限制、旧基础证据修复或新基础设施开发。
不要让我重新粘贴已有材料。输出 NEXT_EXACT_ACTION。
```

```mermaid
flowchart TD
    H["交接文档 + Issue 87 最新合同"] --> B["B / 88：Astra max，长期主攻"]
    H --> A["A / 89：Astra ultra，长期独立研究"]
    B --> F["独立候选冻结"]
    A --> F
    F --> R["根层揭盲与历史比对"]
    R --> C["B 主攻 + A 异质攻击；内部自行修复"]
    C --> P["完整候选；关键核 Horizon/Lean 或严格计算"]
    P --> V["完整交叉审计与集成重放"]
    V --> D["根裁决：终端候选或精确未决"]
    D --> H
    L["旧 82/84 独立收尾"] -.不阻塞.-> R
```
