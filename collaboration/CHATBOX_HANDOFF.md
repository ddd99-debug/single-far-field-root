# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V2
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = OPERATIONAL_MEMORY_AND_EVIDENCE_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-05
TIMEZONE = Asia/Tokyo
REPOSITORY_VISIBILITY_SNAPSHOT = PRIVATE
VERIFIED_MAIN_BEFORE_THIS_DOC_CHANGE = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
CAMPAIGN_ISSUE = 87
B_FIRST_DISCOVERY_ISSUE = 88
A_INDEPENDENT_DISCOVERY_ISSUE = 89
LEGACY_RESEARCH_PR = 82
LEGACY_RESEARCH_HEAD = 713112cfdd1e10a43d65e220145da3926eee9d27
LEGACY_AUDIT_ISSUE = 84
LEGACY_CLOSEOUT_BLOCKS_NEW_DISCOVERY = FALSE
AUTOMATION_REBUILD = FORBIDDEN
TIMERS_AND_AUTO_MERGE = DISABLED
```

## 0. 新聊天框接管

用户要求接管时，使用已连接的 GitHub，不要求其粘贴旧聊天：

1. 读取本文件的 main 版本；检查是否存在尚未合并的更新 PR，不能把候选文档当成 main 已更新。
2. 读取 `control/PROJECT_CHARTER.md`、`AGENTS.md`、`collaboration/WORKFLOW.md`。
3. 读取 Issue #87 的十日总合同、#88 的 B 发现合同、#89 的 A 独立合同及其最新评论/关联 PR。Issue #86 是此前的操作建议；与 #87 冲突的角色轮换、配额比例和串行等待规则，以 #87 的本次冲刺安排为准。
4. 实时核验 main、仓库可见性、#82 HEAD 和 #84 最终报告是否已经存在。读取相关实际工件，不信作者摘要。
5. 仅在历史比对或依赖核验需要时读取 research/rounds/evidence；不要全库灌入盲研究者。

接管后报告 `LIVE_MAIN / ACTIVE_TASKS / EXACT_HEADS / VERIFIED_RESULTS / UNVERIFIED_OR_PENDING / NEXT_EXACT_ACTION`。不得把旧快照、合并状态或模型 PASS 当成数学定理。

稳定入口是本文件；当前冲刺完整协议是 Issue #87。新聊天框继续设计提示词、创建任务、审核固定工件和维护交接，不要求用户自行组织长合同。

## 1. 用户长期约束

- 终端目标仍是三维光滑声软障碍物、同一固定 k,d、同一系数一平面波的完整复单远场唯一性，或精确反例。
- 中文 Markdown；数学表达精确；实质答复给流程图；用户问操作时简明，完整执行合同放 GitHub。
- A=`ddd99-debug`，B=`yuezidd-eng`。两机均有 RH：Rethlas、独立 verifier 阶段、Archon Horizon、Lean、中文报告/PDF。不得再沿用“只有 A 有 Rethlas”。
- 根聊天负责工作流与提示词设计，GitHub 是持久资料与交接入口，用户主要负责手动启动本机任务并回报 Issue 编号。
- B 优先使用额度。角色轮换不是目的，不得为了机械轮换让 A 承担不必要的大量生成。
- 不再建设自动 dispatcher、timer、自动 repair/planner/merge。可用现有本地 RH 运行器执行用户启动的有界任务。
- 标准定理应精确引用并核验假设，不把每次研究变成教材重建；新引理与争议承重点必须有完整证明/证书。检索不到不是证明命题为假。
- 资料能从连接仓库读取就直接读。不可访问本机时如实说未核验，不能编造 doctor、运行、模型路由、哈希、编译或审核结果。

## 2. 终端权威与数学状态

终端量词和验收以 `control/PROJECT_CHARTER.md` 的实际字节为准。固定 k>0、d∈S²、入射 exp(ik x·d)，障碍物为有界开集、C∞ 边界、连通外域。无障碍物自身连通、边界连通、解析、凸、星形、嵌套、对称、尺寸或有限参数的额外假设。

唯一性要覆盖整个原始类别；反例只需一个完全 admissible 的不同 pair，但须同一固定 k,d、系数一入射与所有观测方向的精确复远场相等。更光滑反例可属于原类；更窄唯一性不是终端结果。数值残差和有限模态相等不等于精确反例。

截至本次实时检查：

```text
TERMINAL_UNIQUENESS = NOT_PROVED
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
G001_G004_BRIDGE = MERGED_AND_INDEPENDENTLY_AUDITED_IN_EXACT_SCOPE
MATH004_TRACE_PROVENANCE_CORRECTION = MERGED
MATH005 = REPAIRED_AUTHOR_CANDIDATE_PENDING_FIXED_HEAD_REAUDIT
OPEN18_2 = OPEN
UA_GLOBAL_001 = OPEN
```

G-001 是共同无界外域场相等；G-002--G-004 是有效物理 discrepancy component 上的 H0¹ 弱本征函数、实虚部独立与复重数至少二。不能推广到任意对称差分分量。MATH-004 区分外障碍物物理迹 q_plus=∂ν U_Dplus 与内障碍物场在人工外墙上的导数；二者在碰撞前不可混用。

R000 审计是重要历史证据，但其中 FIRST_EVIDENCE_BREAK=G-001 是当时供应字节的状态；不得忽略后续已经合并的修复再把项目清零。历史 false、unsupported、missing、checkpoint、scoped theorem 必须分开。已合并不自动等于 canonical promotion。

## 3. 2026-09-05 新的十日冲刺

用户报告两边各有三倍 Pro 可用额度，希望全部投入猜想；未通过本机用量记录核验具体余额。计划 D1=2026-09-05 至 D10=2026-09-14，按东京十个日历日登记，不声称已经运行 240 小时。十日突破是研究目标，不是成功保证，也不得编造成功概率。

总合同 #87；B 首批 #88；A 独立首批 #89。首批可直接启动，不等待旧 #82/#84 收尾。

### 额度与模型

- 先投入 B 做多路发现、主证明/构造、第一次实现；A 先少量独立发现，保留主要审计和复现容量。
- 如果 A/B 各有相同总额且最终全部耗尽，累计比例必为 50:50；旧 70--80% B 只作前期生成路由目标，不可同时声称等额全用完且最终 B 占 80%。按真实重置窗口与实际用量重新分配。
- 预算设计：55% 发现/主攻，20% 非作者反证/审计，20% 选择性形式化与认证复现，至多 5% 协调/环境/旧任务收尾。到 D6 仍保留预计可用总量至少 25% 用于 D7--D10。比例是计划，不是测量。
- 官方已列 `gpt-6-astra` 与 `max` 推理；实际本机模型和 verifier 仍须运行凭据核验。Codex CLI 官方最低版本要求为 0.153.0。模型自报和配置字符串不是 effective-model 证据。
- 困难数学默认请求 Astra/max；机械 hash/JSON/build 用脚本。Astra 不可用时显式记录 access checkpoint 与真实 fallback，不冒称 Astra。不要切换付费 API、自动购额度或绕过账户限制。
- 精确记录 RH wrapper、Rethlas/Horizon commit、Codex、Lean、mathlib commit、config hash；不在活跃证明回合中升级。前沿兼容性测试与已锁定证明环境分开，不建设新的测试平台。

### 分阶段安排

D1--D2：B0 自由、B1 反例优先、B2 唯一性优先，三个互相隔离的 terminal-only Rethlas 轨；A0 一条独立 terminal-only 轨。只看精确原问题，不看历史方法。每轨必须产生实际数学尝试而非只列方向。

D3：全体输出冻结后再揭盲，比对历史已证结果和 no-go；只保留最多两个真正不同的活跃机制。必须给出下一条可证伪引理、终端相关性和未覆盖条件。

D4--D6：B 主攻精确承重缺口；A 独立攻击或发展异质备用机制。只并行冻结依赖上的独立任务；假设性下游不晋升。

D7：形成完整论文级候选或显式依赖割集。停止扩展不通向终端的旁支；冻结关键形式化/数值认证对象。

D8：修复关键新步骤并整合。PDE 标准接口可精确引用；新增未证明结论不能变成公理或 theorem 参数。

D9--D10：全链非作者复审、文献核验、原始量词/几何覆盖或反例 admissibility、干净形式/数值重放、根裁决。提前出现强候选时可提前进入此阶段。不通过则报告精确未决状态，不为期限降低证据标准。

## 4. 信息隔离与历史复用

V0=终端问题；V1=已审计定理陈述/假设/范围，去掉方法叙事；V2=历史证明、失败路线、证据状态，仅根协调/历史比对者在冻结后读取。

初始数学输入固定在 commit `fa3578365f746775da00d0a07058751b7e7391da` 的 `prompts/SPRINT10D_20260905/BLIND_TERMINAL.md`。控制器可从 GitHub 取该单文件；研究子进程只收净化后的问题和 lane objective，不收控制器 Issue/本交接文档/根库。

严格盲研究必须用独立无历史目录、session、memory、verifier context、检索索引，并限制私有项目工具/路径访问。branch/worktree 隔离不足。无法强制工具访问隔离时如实记 PARTIAL 或 UNVERIFIED，不能称严格盲。公共一手文献检索可以使用。独立推导出与旧路线相同的对象不自动等于污染。

冻结后才导入历史并判定新路线、有效重发现、严格扩展、错误替代或 exact no-go。旧反模型只能在假设和对象精确匹配时用于否决。R000 不覆盖后续修复的当前状态。当前 Feshbach 等旧路线不得预先占据新主轨。

## 5. RH 执行与停止规则

`RH_MODE = RETHLAS_ONLY | FULL_RH | AUDIT_RH` 是任务选择，不是发明的官方 CLI 命令。读取本机 `$rh-workflow` skill/现有 wrapper 实际接口再调用。

初始 RETHLAS_ONLY 不启动 Horizon；B 每轨最多六个 generator/reviser 回合，A0 最多四个。两次连续复核无新定理/精确反模型/严格更窄缺口则暂停该机制，交根层决定续批，不因课题开放而放弃整个任务。只降低残差或增加叙事不计作精确进展。

初始同时最多 B 两条 lead+各自 verifier、A 一条 lead+verifier；重型子代理同计预算。禁止无限递归或 `horizon run '*'`。冻结候选以后，才选择 Horizon 的关键定理目标；一个目标、明确 write-set、可复现环境。

Rethlas verifier 是模型审查，不是最终非作者认证。必要时引入不同强模型作异质攻击，但投票/共识不证明正确。

每轨最小交付：STATEMENT.md、RESULT.md、实际 verification.json、RUN_MANIFEST.json、CHECKSUMS.sha256。未运行 verifier 就明确 NOT_RUN，不补造 JSON。manifest 不自哈希；checksum 清单覆盖其余文件但不自身。证明或认证需要时才加 raw/source/replay。PDF 只供阅读，不在每次修订强制生成。

## 6. 作者、审计、形式化与合并

一条作者分支一个写入账号。审计者不参与生成被审证明；A/B 角色可在不同任务交换，但不在同一任务中途交换。任务数量比例不等于实际额度比例。

先 statement-only 独立攻击，再读冻结证明做非作者审计；后者不称“完全盲”。跨设备代理审核不冒称独立人类同行评审。

形式化分 REQUIRED / KERNEL_ONLY / DEFERRED_WITH_EXPLICIT_INTERFACES。完整形式化须核查定义、量词、所有 theorem 参数/typeclass 假设及 #print axioms；仅零 sorry 或 lake build 成功不足以证明原自然语言猜想。特别警惕将未证桥 B 当参数再证明 B=>T。

普通引理一张 Issue+一张作者 PR，多阶段 SHA 绑定即可；三 PR 仅用于确有需要的大型/终端工件。证明改动使下游审查失效。集成重放绑定 base SHA、author SHA 与实际候选 merge tree；base 移动后不复用旧集成 PASS。优先保留作者 HEAD 的 merge commit。若 squash，比较的是已重放集成树与最终树，不能一般要求作者分支树等于最新 main 的合并树。

遵守 Charter 的终端专家审查要求。既有审计通过的自然语言定理仍有价值；不得因尚未全套 Lean 化就宣告它为假。形式化关键核与整个 PDE 定理分别标状态。

## 7. 本机状态、隐私与 CI

仓库可见性在 2026-09-05 GitHub API 核验为 private；每次涉及对外发布重新核验，不擅自改 public。私有不是 secret vault，也不能保证盲轨隔离。

不同设备不通过 Git/网盘同步 `.archon-horizon/`、Rethlas 活跃 memory、session、PID/locks、凭据、`.env`、`.lake`、olean/venv。保留必要运行日志于本机；GitHub 只收净化的冻结数学工件、环境清单、源码与重放证据。

CI 仅确定性 schema/hash/build/axiom/interface/replay，不调用模型。规则集和分支保护需核验实际已启用状态；建议不等于配置完成。本次不改仓库权限、可见性或账户设置。

## 8. 当前旧路线收尾

PR #82 HEAD=`713112cfdd1e10a43d65e220145da3926eee9d27`；原数学 base=`75bc7323ceb61237b45165eb55bc344d99b6ad32`；Issue #84 为既定 A 非作者复审。2026-09-05 本次读取只见输入 amendment，未见最终报告。

不修改当前审计合同、作者分支或数学工件。若报告到来，按其精确证据决定合并/最小修复/checkpoint。当前新工作不依赖该候选通过。文档/新提示词的本次 root PR 先保持未合并，避免扩大 #84 已限定的 main 差异范围；已提交分支上的输入可按固定 commit 读取。

## 9. 必要历史入口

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
```

MATH-005 合并前仅按 #82 固定 HEAD 引用为候选。更早 ROUND005--027 的证据入口位于 `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/`。状态索引落后于后续根裁决时报告冲突，不凭方便静默覆盖。

## 10. 更新纪律与接管简句

有根级任务/路线/配额/环境/审计/合并变化时，在实际聊天执行中更新文档或先发布明确的持久 Issue 增量；不得声称后台自动同步。文档更新通过 root PR，未合并必须明说。每次均先读取最新 blob SHA，防止覆盖并行修改。只写摘要和证据指针，不复制长证明。旧版本由 Git 保留。

新聊天框接管指令：

```text
使用已连接 GitHub 读取 ddd99-debug/single-far-field-root 的
collaboration/CHATBOX_HANDOFF.md，以及最新未合并交接更新 PR；
读取 Issue #87、#88、#89 的实时状态，另核验旧 #82/#84。
按精确证据恢复根协调角色；优先调度 B，维护隔离，勿重启旧基础设施。
不要让我重新粘贴仓库已有资料。报告 NEXT_EXACT_ACTION。
```

```mermaid
flowchart TD
    H["交接文档 + Issue 87"] --> L["读取 live GitHub；冻结终端与输入"]
    L --> B["B：Issue 88，三条独立发现"]
    L --> A["A：Issue 89，独立发现与攻击"]
    L --> O["旧 82/84 独立收尾，不阻塞新研究"]
    B --> F["候选与来源冻结"]
    A --> F
    F --> R["延迟揭盲与历史精确比对"]
    R --> S["最多两条主机制；精确承重缺口"]
    S --> P["B 主攻；A 异质攻击"]
    P --> V["关键核形式化/认证 + 全链非作者复审"]
    V --> D["终端证据候选或明确未决；更新交接"]
```
