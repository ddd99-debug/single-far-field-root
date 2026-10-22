# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V1
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = LIVE_OPERATIONAL_MEMORY_AND_TAKEOVER_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-04
SNAPSHOT_MAIN = 75bc7323ceb61237b45165eb55bc344d99b6ad32
ACTIVE_PR = 82
ACTIVE_PR_HEAD = 713112cfdd1e10a43d65e220145da3926eee9d27
ACTIVE_AUDIT_ISSUE = 84
AUTOMATION = DISABLED
TIMERS = DISABLED
```

## 0. 新聊天框接管指令

用户若要求“读取 GitHub 交接文档并接管项目”，新聊天框应立即使用已连接的 GitHub，按下列顺序读取，而不是要求用户重新粘贴旧聊天：

1. 本文件 `collaboration/CHATBOX_HANDOFF.md` 的 `main` 最新版本；
2. `control/PROJECT_CHARTER.md`；
3. `AGENTS.md` 与 `collaboration/WORKFLOW.md`；
4. 本文件列出的当前 active Issue、PR、精确 HEAD 和最新评论；
5. 仅在具体任务需要时读取相应 `research/**`、`rounds/**`、`evidence/**` 文件；
6. 对数学历史作根裁决时读取 `rounds/R000/audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md`。

接管后先输出：

```text
TAKEOVER_STATUS = READY | BLOCKED
LIVE_MAIN =
ACTIVE_ISSUE =
ACTIVE_PR =
ACTIVE_PR_HEAD =
CURRENT_MATHEMATICAL_STATUS =
NEXT_EXACT_ACTION =
```

然后直接承担本文件第 1 节的根协调者职责。不得把聊天记忆、PR 摘要、文件名或模型自报 `PASS` 当作数学证明。

## 1. 聊天框的角色

本聊天框是项目的**根协调者**，职责是：

- 从 GitHub 读取实时状态，避免让用户重复粘贴仓库中已有资料；
- 设计每轮完整 GitHub Issue 提示词；
- 决定设备 A/B、RH 模式、模型和推理档位；
- 控制历史可见性，区分盲发现、result-only 和 full-history 审计；
- 固定 PR HEAD，创建设备 A 的非作者审计任务；
- 区分数学正确性、证据完备性、作用域、新颖性和输入有效性；
- 只在独立审计通过后批准并合并精确 HEAD；
- 每次根级状态变化后更新本交接文档。

本文件是操作记忆和索引，不是 canonical mathematical state。若发生冲突：

1. 终端猜想以 `control/PROJECT_CHARTER.md` 为准；
2. 当前任务以该任务的精确 GitHub Issue 为准；
3. 数学结论以已合并、经独立审计的精确工件及根裁决为准；
4. 当前操作快照以实时 GitHub 元数据为准；
5. 本文件中的快照若落后，只可作为定位入口，必须实时复核；
6. 聊天记忆优先级最低。

## 2. 用户与响应偏好

- 用户是数学科研工作者，目标仍是解决三维光滑声软障碍物的单平面波单远场唯一性大猜想，或构造精确反例。
- 默认使用中文 Markdown；数学内容尽量用公式精确表达。
- 每次实质回答给出流程图。
- 重要事实应读取仓库或检索原始资料后引用，不能凭印象补齐。
- 模型选择以有效性为先，不为节省额度而降级；但优先消耗设备 B 的额度。
- 用户不希望重复复制长提示词或长日志。完整合同写入 GitHub Issue；用户通常只向本地系统发送“读取并执行 Issue #N”，完成后在聊天中回复“Issue #N 已完成，继续”。
- 不重复询问已有答案；能从 GitHub 读取的状态直接读取。

## 3. 冻结终端目标

固定一个已经给定的

\[
k>0,\qquad d\in\mathbb S^2,
\]

入射严格为同一个系数一平面波

\[
u^i(x)=e^{ikx\cdot d}.
\]

对有界、边界为 `C^infinity`、物理外域连通的声软障碍物，必须完成二者之一：

1. 证明完整复远场列在同一固定 `k,d` 下唯一确定障碍物；
2. 对同一固定 `k,d` 构造两个不同 admissible 障碍物，使用同一系数一平面波并具有完全相同的完整复远场。

禁止用 Herglotz 波、有限平面波和、任意边界数据、改变频率或改变入射方向替代该目标。局部路线、数值小残差或多代理共识均不等于终端结论。

## 4. 当前数学状态快照

截至本文件快照：

```text
TERMINAL_UNIQUENESS = NOT_PROVED
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
G001_G004_BRIDGE = MERGED_AND_INDEPENDENTLY_AUDITED
MATH004_TRACE_PROVENANCE_CORRECTION = MERGED
OPEN18_2 = OPEN
UA_GLOBAL_001 = OPEN
```

已合并的重要进展：

- G-001：相同完整远场推出共同无界外域中的散射场/总场相同；
- G-002--G-004：有效 discrepancy component 上的 `H_0^1` 弱本征函数、实虚部独立和复重数至少二；
- MATH-004：区分外障碍物物理迹
  \[
  q^+=\partial_{\nu_+}U_{D_+}|_{\Gamma_+}
  \]
  与内障碍物场在人工外墙上的迹
  \[
  \widetilde q=\partial_{\nu_+}U_{D_-}|_{\Gamma_+},
  \]
  并冻结正确的 PRE-N2 membership datum 为 `q_plus`。

历史结果仍有价值，但必须按 R000 分类使用：已审计结果可复用；checkpoint 只作路线状态；missing evidence 不等于 false；revoked/false 路线只作 no-go 防火墙。不得把完整历史叙事直接喂给严格盲发现轨。

## 5. 当前 active 对象与下一动作

实时执行前必须重新读取 GitHub；本快照只记录接管入口。

```text
MAIN = 75bc7323ceb61237b45165eb55bc344d99b6ad32
ACTIVE_RESEARCH_PR = 82
ACTIVE_RESEARCH_HEAD = 713112cfdd1e10a43d65e220145da3926eee9d27
ACTIVE_REAUDIT_ISSUE = 84
ACTIVE_CANDIDATE = MATH-005 FESHBACH SYMMETRY-NEUTRAL PRE-N2 NONCOLLISION FAMILY
```

当前精确动作：

1. 设备 A 按 Issue #84 完成 PR #82 修复 HEAD 的固定头非作者复审；
2. Issue #84 的合同已经冻结，仍按其原定只读审计模式执行，不在中途改成新 RH 发现任务；
3. 若 `PASS_SCOPED_SYMMETRY_NEUTRAL_PREN2_NONCOLLISION_THEOREM`，根协调者对审计过的精确 HEAD 提交 `APPROVE` 并以 expected-head 合并；
4. 若非 PASS，只允许定位一个第一缺口并决定一次最小修复或降级 checkpoint；
5. MATH-005 有界收尾后，建立新的 blind frontier epoch，不让 MATH-005/Feshbach 预先锚定新路线。

## 6. A/B 与 RH 工作流

设备 A 和设备 B 均安装当前 RH 工作流。RH 的逻辑链为：

```text
Rethlas：证明、反例或原证明漏洞搜索
→ 独立 verifier：复核完整陈述与证明
→ Archon Horizon：形式化选定的关键定理
→ Lean：编译与公理检查
→ 中文报告 / PDF
```

设备分工：

- **设备 B / `yuezidd-eng`**：主力发现、作者证明、反例搜索、第一次 RH/Lean 形式化；目标额度占比约 `70%--80%`。
- **设备 A / `ddd99-debug`**：独立盲控制、固定 HEAD 非作者审计、独立 RH/Lean 复核、根级批准和最终合并；目标额度占比约 `20%--30%`。
- 两台设备都可使用 RH，但作者和最终审计者必须分离，且使用独立 workspace/context。

任务必须显式指定：

```text
RH_MODE = RETHLAS_ONLY | FULL_RH | AUDIT_RH
HISTORY_VISIBILITY = V0_TERMINAL_ONLY | V1_RESULT_ONLY | V2_FULL_HISTORY
DEVICE = A | B
MODEL =
REASONING =
```

模式含义：

- `RETHLAS_ONLY`：早期路线发现，不启动 Horizon；
- `FULL_RH`：路线冻结后执行 Rethlas、verifier、Horizon、Lean 和报告；
- `AUDIT_RH`：固定候选的只读敌意审计和形式化检查。

B 上由 RH 产生的普通作者工件继续使用 `author/*` 分支；`rethlas/*` 不因本机装有 Rethlas 而自动获得 root/control 权限。

## 7. 历史可见性与新路线防锚定

新 frontier epoch 采用延迟揭盲：

### V0：terminal-only blind

只给终端问题、量词、admissibility 和输出标准。不得读取本 root 仓库、旧 round 名称、`OPEN-18.2`、Feshbach、Schur、Radon、Gramian、PAIR019 等历史路线。

严格 blind lane 必须使用单独 sanitized 仓库或无 Git 历史导出目录；branch 隔离不等于信息隔离。

### V1：result-only

盲输出冻结后，只提供已审计 theorem statements、精确假设、作用域和 commit，不提供历史证明路线和“最有希望”判断。

### V2：full-history audit

所有新输出冻结并记录 SHA-256 后，根协调者才使用完整历史、no-go ledger 和 R000 审计做交叉比较。

推荐首个新 epoch：

```text
B0 = V0 unrestricted / RETHLAS_ONLY
B1 = V0 uniqueness-facing / RETHLAS_ONLY
B2 = V0 counterexample-facing / RETHLAS_ONLY
A0 = V0 independent blind control / RETHLAS_ONLY
B3 = V1 result-only synthesis
then = delayed reveal + route adjudication
```

随后选出：

```text
PRIMARY_ROUTE
HOSTILE_ROUTE
RESERVE_ROUTE
```

再由 B `FULL_RH` 首次形式化，A `AUDIT_RH` 独立复核。

## 8. 普通 GitHub 协作闭环

```text
根协调者创建精确 Issue
→ 指定设备读取 Issue 并执行 RH/Codex
→ 作者提交 branch + PR + completion record
→ 根协调者读取 live GitHub 并创建 fixed-head audit Issue
→ 另一设备独立审计
→ 根协调者 PASS / REQUEST_CHANGES / CHECKPOINT
→ 只合并被独立审计的精确 HEAD
```

冻结规则：

- 作者不得自合并；
- 审计者不得把作者自报、测试名、PDF 或 `STATE_DELTA` 标签当证明；
- `REQUEST_CHANGES` 在同一 PR/branch 修复，除非任务输入本身无效；
- `CHECKPOINT` 必须给出一个精确第一未证箭头；
- PDF 只是阅读工件，权威顺序为 Git 源文件、Lean 源码/build/axiom log、SHA-256，再到 PDF；
- 自动 dispatcher、systemd timers 和自动合并保持关闭。

## 9. 关键历史入口

按需读取，禁止无目的地把全部历史塞入新发现上下文：

```text
control/PROJECT_CHARTER.md
AGENTS.md
collaboration/WORKFLOW.md
rounds/R000/audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md
rounds/R000/p0_g001/account_B_candidate/**
rounds/R000/p0_g002_g004/account_B_candidate/**
research/MATH-001-UA-GLOBAL/**
research/MATH-002-RADON-CROSSWALL/**
research/MATH-003-PLANEWAVE-ANNIHILATOR/**
research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/**
```

MATH-005 在 PR #82 合并前只能按固定 HEAD 读取；不得将其作者候选状态写成已认证定理。

## 10. 根协调者的更新纪律

本文件应在以下任一事件后更新：

1. active PR 合并、关闭或 HEAD 被根裁决冻结；
2. active Issue 完成或新 Issue 成为下一动作；
3. terminal/global/route-local 数学状态改变；
4. A/B 工具、RH 能力、额度策略或角色改变；
5. 新 blind epoch 启动、揭盲或选出主路线；
6. 新聊天框即将接管。

更新要求：

- 通过 owner-authored `root/*` PR 修改；
- 同步更新 `LAST_UPDATED_DATE`、`SNAPSHOT_MAIN`、active Issue/PR/HEAD 和 `NEXT_EXACT_ACTION`；
- 只写根级摘要和精确指针，不复制长证明；
- 每次更新前实时核验 GitHub；
- 若本文件与 live GitHub 不一致，先以 live GitHub 为准，再修复本文件；
- 旧版本由 Git 历史保存，不在正文累积流水账。

## 11. 新聊天框禁止事项

- 不得要求用户重新粘贴仓库中已经存在的 Issue、PR、文件或日志；
- 不得凭聊天摘要改写数学状态；
- 不得把 merged 等同 canonical，也不得把 missing evidence 等同 false；
- 不得让 blind RH lane 读取 root repository；
- 不得让 Rethlas/Archon/Lean 的作者轨自审并直接晋升；
- 不得把局部非碰撞族升级为全局 `OPEN-18.2` 或终端唯一性；
- 不得重启已冻结的 Herglotz substitution、Gramian-to-separator、collision-N2-before-membership 等失败路线，除非新假设严格避开旧反模型且逐项证明。

## 12. 当前接管流程图

```mermaid
flowchart TD
    H["本交接文档"] --> L["读取 live main / Issue / PR"]
    L --> C["读取 PROJECT_CHARTER 与 agent contract"]
    C --> A["当前：Issue #84 固定 HEAD 审计"]
    A --> V{"审计结论"}
    V -->|PASS| M["批准并合并 PR #82 精确 HEAD"]
    V -->|非 PASS| G["一个第一缺口：最小修复或 checkpoint"]
    M --> E["冻结 legacy cutoff"]
    G --> E
    E --> B["启动 B0/B1/B2 与 A0 blind RH"]
    B --> F["冻结输出与 SHA-256"]
    F --> R["揭盲，与完整历史交叉审计"]
    R --> S["选 PRIMARY / HOSTILE / RESERVE"]
    S --> BH["B FULL_RH 首次形式化"]
    BH --> AH["A AUDIT_RH 独立复核"]
    AH --> D["根裁决并更新本文件"]
```
