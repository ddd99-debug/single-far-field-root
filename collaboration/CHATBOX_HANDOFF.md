# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V6
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = OPERATIONAL_MEMORY_AND_EVIDENCE_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-08
TIMEZONE = Asia/Tokyo
CURRENT_POLICY = AUTONOMOUS_TERMINAL_V1_20260908
ACTIVE_RESEARCH_CONTRACT = ISSUE_88_LATEST_BODY
PRIMARY_RESEARCH_DEVICE = B
A_ROLE = ON_DEMAND_NONAUTHOR_REVIEW_OR_RELAY
DEFAULT_CONCURRENT_A_RESEARCH = NOT_REQUESTED
CHATBOX_ROUTE_ADVICE = OPTIONAL_AND_FALSIFIABLE
A_SCHEDULING_ISSUE_COMMENT = 89 / 5581372643
JOINT_001_DISPOSITION_COMMENT = 93 / 5581377536
JOINT_001_STATUS = CLOSED_COMPLETED_AS_DELIVERY_PHASE; NOT_TERMINAL_SUCCESS
A_PR = 91
A_LATEST_DELIVERED_HEAD = 025b3c2e8cc54a2b924f5b7866550214164127f1
B_PR = 92
B_LATEST_DELIVERED_HEAD = 2d302df43d5a094ed948416cc5b43ecae66d6dc1
A_FIRST_FROZEN_HEAD = 7f5cc78f0e17cbf74f0ebca7e8949383b44be066
B_FIRST_FROZEN_HEAD = c7699df4c96d5c1101f5832fe42ac9f493e4d1f7
DEVICE_A_MODEL_PRESET = GPT-6 Astra / local ultra
DEVICE_B_MODEL_PRESET = GPT-6 Astra / local max
REVEAL_STATUS = POST_REVEAL; LATEST_FROZEN_A_B_PACKAGES_AUTHORIZED
PENDING_HANDOFF_PR = 90
HANDOFF_BRANCH = root/sprint10d-20260905-handoff
LAST_KNOWN_MAIN = dfe8aca4e31a26fcec01e2a7ee17e499f373e384; RECHECK_LIVE
REPOSITORY_VISIBILITY_LAST_CHECK = PRIVATE_ON_2026-09-05; RECHECK_WHEN_NEEDED
LEGACY_PR_AUDIT = 82 / 84
LEGACY_CLOSEOUT_BLOCKS_NEW_DISCOVERY = FALSE
AUTOMATION_REBUILD_TIMERS_AUTO_MERGE = FORBIDDEN
```

## 0. 新聊天框如何接管

先使用连接的 GitHub 读取 main 上本文件，再核验 PR #90 是否仍有未合并的更新版。未合并更新不得称已进入 main。读取 `control/PROJECT_CHARTER.md`、必要发布政策、Issue #88 最新正文、Issue #89 最新调度评论及 PR #91/#92 实际 HEAD/交付。当前以 `AUTONOMOUS_TERMINAL_V1_20260908` 为准，不再执行旧并行和根指定路线合同。

Issue #87 是历史总合同；本次追加其最新政策评论时工具返回“无法确定请求的安全状态”而拦截，未发布、未重试绕过。因此不能让 #87 旧正文覆盖已经实际修改的 #88、新 #89 调度评论和本交接增量。Issue #93 已在完成本轮交付后关闭，其证明备忘仍可查，未来方法指挥已撤销。

接管输出 `LIVE_MAIN / ACTIVE_CONTRACT / EXACT_HEADS / EVIDENCE_STATUS / NEXT_EXACT_ACTION`。GitHub 已有内容直接读取，不让用户重新粘贴。只为当前问题读取具体历史，不一次性给研究者灌入所有旧叙事。旧 #82/#84 可独立处理，不作为新研究启动条件。

## 1. 最新长期决策：固定目标，不固定数学方法

用户明确担心本聊天框反复指定路线会把更强的本地团队带偏，也观察到 A/B 全题探索有重复。因此后续默认：B 围绕原始 Goal 自主长期主攻；A 不同时重复整题，而是按数学事件介入审查或接力。

根聊天的职责收缩为保持原始问题、证据与来源/版本、必要独立审查和交接。提出的任何数学建议都可被研究者拒绝、修正或反驳，没有特殊证据优先级。不得要求研究者为了证明根建议正确而继续投入。若根发现具体错误，应展示精确失败行、假设冲突或反模型，而不是仅凭偏好封闭路线。

特别撤销 Issue #93 的必经路线含义：环壳、固定/移动解析尺度、R1--R4、G_EXACT/G_PURE、E1/E2 都是已知特定机制的资料，不是求解原始猜想的穷尽分类或所有方法必须完成的任务。既不强迫继续，也不因为它们旧或遇到局部障碍就一概禁止。B 可自主选择唯一性、反例、旧路线修正或新机制，无需为每条引理/路线变化外部请示。

不再机械安排 A/B/B 作者轮换、固定多条盲轨配额、每条引理一个 Issue 或每次局部 PASS 后交回根。可以内部精确分解，但减少人类转发。新控制会话可减轻旧聊天的路线权威；已有数学工件保留，不能把新会话当成删除历史或重新从零证明的理由。

## 2. 不变的终端目标

唯一权威是 `control/PROJECT_CHARTER.md`。先固定 k>0 和 d∈S²，入射严格为同一个系数一平面波 exp(i k x·d)。D 是 R³ 中有界开集，边界 C∞，外域 R³\closure(D) 连通。散射场在整个物理外域满足 Helmholtz，且在无穷远 outgoing；总场=入射+散射场，在障碍物边界为零。

两个合法出口：对原完整 admissible 类别证明同一固定 k,d 的全部观察方向完整复远场相等必有 D1=D2；或构造这同一固定 k,d/系数一入射下两个不同 admissible 障碍物精确同远场。

没有障碍物自身/边界连通、凸、解析、星形、对称、嵌套、尺寸、固定谱重数或有限参数额外假设。更光滑反例可以属于原类；更窄唯一性是 scoped。辅助入射、单纯平坦残差、有限模态相等、浮点逼近、一个局部 no-go 或形式核证明都不是终端结果。

净化原始输入固定为 commit `fa3578365f746775da00d0a07058751b7e7391da`，路径 `prompts/SPRINT10D_20260905/BLIND_TERMINAL.md`，SHA256 `a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3`。本次不修改它或 Charter。

## 3. 当前执行安排

B=`yuezidd-eng`，A=`ddd99-debug`。现有两机 `$rh-workflow` 均可调 Rethlas、fresh verifier、Archon Horizon、Lean。用户配置：B所有数学角色Astra/max，A为Astra/ultra。本机preset和可观测effective routing分开记录，未知写UNVERIFIED，不发明API枚举、不据此断言档位优劣、不无故重做环境。

### B：启动/继续原始 Goal

执行 Issue #88 当前正文，保留 PR #92 和分支 `author/sprint10d-b01-terminal-discovery`，在最新可核验 head 上续写。当前新写集为 `research/SPRINT-10D-20260905/B01/autonomous_epoch_001/`；旧first/joint工件不改字节。新上下文仍使用同一发布分支，不并发多个写者。

Goal应是数学终端成果，不是“完成Issue/报告/某组引理”。使用本机支持的Goal控件与RH；已配置Goal不等于子代理自动使用相同goal，控制器须核验适用状态。官方CLI支持 `/goal <objective>`、`/goal`查看及pause/resume/edit；具体本机UI/工具能力以实际为准，不臆造API、CLI或无限单次调用能力。

研究者按需读取已授权的A/B最新冻结结果与来源，保留状态标签；可检索公共一手文献和特定历史证据，不读私有活跃推理/控制器全文。当前是POST_REVEAL，不冒称完全盲。可用精确结果，但无需先把所有691个文件重审一遍才能探索；当选为承重依赖时再完整检查对应证据。

### A：保存成果，按需介入

本轮已交付，不默认启动下一高成本研究/形式化/重复审计。保留PR91、精确工件和RESUME。若本机尚有工作，先安全保存并按受支持方式暂停；GitHub调度评论本身没有停止任何进程，不强杀或丢数据。

激活A的事件：关键归约在大额投入前需要检查、完整候选、确切争议、经过实质尝试的僵局、B可用研究容量不足。无需等B额度归零。A接力可继续也可改变方法，不必维护B或根层偏好。被审证明若A参与生成，换未贡献的新上下文并说明代理独立性限制；不是独立人类同行评审。

### 预算与根权限

B优先是主要生成和时间上的优先调度，不是“先把B烧到零”。留双方检查/修复容量，未知余额不估成精确token。用户两机等额3倍Pro若全用完，在同单位下最终是50:50，不能同时承诺80%归B；不强制花掉余量满足比例。尊重真实窗口/限制，不购额、兑重置、付费API fallback、擅降模型或绕过限制。

根聊天只在用户回合实际操作，不监控本机后台。未经授权不改主分支/控制/隐私/权限。科研终端目标无成功日期或最少轮数保证，十日只是目标窗口，不降低验收。

## 4. 最新 JOINT-001 成果快照

2026-09-08 本次读取了实际PR元数据、指定交付评论、A限定陈述和B整合报告的作用域/开头。不是全包字节重放、全链独立数学审计、文献新颖性审查或新Lean运行。以下为所供应工件的精确状态摘要，不是根晋升。

### A / PR91

最新交付head `025b3c2e8cc54a2b924f5b7866550214164127f1`，open/draft/unmerged。相较首次43文件，本轮新增147文本；当前PR190文件。报告：Issue89 comment `5580671977`。

路径 `research/SPRINT-10D-20260905/A01/joint_epoch_001/`，入口 `SCOPED_STATEMENT.md`、`SCOPED_PROOF.md`、`AUDIT_REPORT.md`、`verification.json`、`NATIVE_VERIFICATION_HISTORY.json`、`RESUME.md`。

限定结果：固定种子传播逆与实际移动球面传播的乘积具有高频指数失配；在明确真实物理外迹上，固定种子迭代修正发散，包括纯平面波版本。混合入射版本有全有限宽度平坦性，纯波版本不称小/平坦残差。几何适配对角逆可解对应外迹方程，但会改内边界迹，未证明真实耦合形变或碰撞。它不排除所有修正算法、函数空间或物理场。

4次实际native核验的报告：001 correct；002 correct；003因误称总场出射而wrong；004修正总场/散射场区别后完整限定链correct/0 errors/0 gaps。源拒绝保留。A先冻结选定B链的非贡献审查，再发展自身新命题；自身新命题的作者侧验证不等于最终跨设备审查。

运行偏差：002曾下载/运行临时Python3.13.7，违反已有环境限制；随后据报告用原Python3.12.14重放受影响三份证书输出逐字节一致，003/004亦用原解释器。不得抹除偏差或借此推断整个数学为假。无本轮Lean证明，Horizon doctor仅环境检查。用户报告目标计数994513 tokens和约1h44min，不推算为实际剩余额度。

### B / PR92

最新交付head `2d302df43d5a094ed948416cc5b43ecae66d6dc1`，open/non-draft/unmerged。首次399文件保持，本轮新增102，当前PR501文件。报告：Issue88 comment `5581109809`。

路径 `research/SPRINT-10D-20260905/B01/joint_epoch_001/`，入口 `RESULT.md`、`candidates/J15_integrated_v2/proof.md`、`evidence/verification-map.json`、`DEPENDENCIES.json`、`RESUME.md`。

最强限定报告是实际非线性range测试：对指定sigma<beta<sigma+log(b/a)，outer graph `r_epsilon(mu)=b+epsilon/(cosh(beta)-mu)`在所选解析shape空间中可任意接近外球面，但实际系数一平面入射下的内球散射总场外迹不属于指定内解析trace空间经实际moving transfer的range。完整无限outgoing field参与；同心纯波情况仍是正对照。只反驳所测试的free product neighborhood/range断言，不排除特殊共同选择几何、其他空间或全部反例方案。

4个新native请求：J14v1拒绝其错误包含非线性continuous gauges的范围；v2改为齐次连续实线性gauges后通过；J15v1及扩展v2通过。最终检查29个证明条目，覆盖重叠，不是29个独立终端定理。无新Horizon/Lean，首次C2指数多项式核KERNEL_ONLY仍保留。

据交付报告新102文件字节/JSON/checksum/policy/CI通过，新增加的diff检查通过；首次冻结的空白诊断仍保留。根未独立重放全套，不能把这些报告升级为root complete audit。用户报告本轮约2h22min，不从时长推导数学正确性。

### 当前总状态

```text
JOINT_001 = SUBSTANTIVE_SCOPED_CHECKPOINTS_DELIVERED
TERMINAL_UNIQUENESS = NOT_PROVED_IN_ACCEPTED_RECORD
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED_IN_ACCEPTED_RECORD
G_EXACT_G_PURE = UNRESOLVED_WITHIN_PREVIOUS_CONSTRUCTION_ROUTE
E2_SEQUENCE = NOT_CONSTRUCTED
ROOT_PROMOTION_THIS_TURN = NONE
A_PR91_B_PR92 = UNMERGED
```

本轮价值是精确否定若干修正/值域推理。不是“没有新价值”，也不是“只有沿该路线修好才能解决原猜想”。下一任务不再将这些first arrows强加为唯一研究目标。

## 5. 早期结果与历史如何使用

首次A/B分别固定在页首两个first heads；保留最初隔离样本，不揭盲后回写。A已知谱重数、相位周期和抽象热核/幺正反模型；B也有类似结构，另有按boundary components有界的有限fiber、有限实源/多极排除，以及辅助degree0/3种子、一阶相容性修复、全阶形式jets、实际mixed-incidence平坦族。

C10形式/平坦不等于非零参数精确相等；辅助入射不是指定平面波。B已形式化的C2指数多项式非零核不包括全部algebraic-germ、散射或非线性存在定理。原25个scoped请求和30个可观测数学session不是终端认证。

R1--R4与pure-incidence笔记留在已关闭Issue93及对应原文件，必要时查看；不再复制为当前操作指令。G_EXACT/G_PURE只描述那条混合入射构造链。对另一条有效唯一性证明或直接纯波构造，不能强求通过它们。

历史G-001--G-004桥接和MATH-004物理迹来源修正有后续合并审计记录。R000附件是在当时供应字节下的审计；旧G-001缺口不覆盖后续修复。missing evidence不等于false claim，路线分支选择不等于一般蕴含。旧#82/#84保持其数学合同，单独收尾，不重启为当前任务的前置。

## 6. 长程研究与停止判据

区分：局部命题正确性、原目标覆盖、native进程退出、整项Goal状态。scoped PASS、报告/PR完成、进程exit0、某组引理结束均不自动说明原目标已完成。旧四/六轮限制不恢复，也不设最低时长/最低token。

目标未闭、有具体可执行动作、无真实停止边界时，用现有支持续接推进；不因第一方法失败就交回用户。严重停滞可自主改方法，也可保存合理僵局证据请求A。不要无限重试相同失败、捏造成功或硬撑到耗尽额度。完整候选需非作者审查、用户叫停、真实运行/额度边界、证据充分的研究僵局均是合法交接事件。

现有RESUME保存精确问题、已证/未证义务、失败测试、工件路径及可修订的下一动作。技术resume不等于自动激活Goal；本机能力需核验，不发明命令。若只能人工恢复，一次给出精确动作，不重做数学或创建新daemon。

## 7. 证据、形式化和发布

真正使用的标准定理给一手来源、精确假设和实例化，不重写教材；新承重步骤必须证明。正确性、证据充分、新颖性和canonical promotion分别记录。检索失败不当反例；证明缩小到scoped可以合法保留但不能标原始Goal完成。

fresh verifier检查完整陈述/证明，保存真实拒绝、修复、JSON；模型多数不当证明。Horizon由研究者按关键性选择，冻结有实质价值命题后启动，不形式化无关易题凑流程。记录REQUIRED/KERNEL_ONLY/DEFERRED、Lean定义/量词/全部参数/typeclass、axioms和build，防止把未证桥作为theorem参数。数值承重须源码、raw、完整误差/尾界及存在/排除证书。

一条分支一个写者，普通整合任务一个Issue+原作者PR。冻结头不force-push/rebase删除；新增自己目录，不改对方、main/control、历史文件、scripts/tests/workflows或输入。集成审查绑定base/author SHA与测试树，改动使相关批准失效；优先保留作者HEAD的merge commit。squash时比已验证integration tree与最终tree，不误比含不同main变化的author tree。

CI确定性，不调模型。manifest不哈希自身或CHECKSUMS，CHECKSUMS覆盖其他文件。不要重复输出每个小引理的完整工件集或PDF。GitHub存净化证明/来源/真verifier/源码/配置hash/重放说明；credentials、原始私有生成记录、live `.archon-horizon/`/memory/session/locks和可重建缓存留本机。不要同步本机控制面，不擅自下载替换runtime或升级证明环境。

PR90文档仍保持未合并以尊重旧#84 main-delta约束；本次不改任何数学PR HEAD或主分支。仓库最后可见性private仅历史快照，发布前重查；私有不等于secret vault。重大结果依Charter接受专家审查，A/B同一用户的代理检查不冒称独立人类审稿。

## 8. 历史入口与维护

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

索引与后续证据冲突时说明冲突，不静默改状态；旧缺失raw不由hash反造。关键用户政策、任务状态或合并变化在实际聊天执行中更新交接；没有后台自动更新。先读最新blob再写原PR90，未合并就明说，旧详细数学版本由Git保存。

接管简句：

```text
读取 ddd99-debug/single-far-field-root 的 collaboration/CHATBOX_HANDOFF.md，
核验PR90最新未合并版本。执行Issue88当前 AUTONOMOUS_TERMINAL_V1_20260908
政策：B原始Goal自主主攻，A按需审查/接力。读取91/92真实最新提交和报告，
旧93已归档为非强制数学备忘。不强求环壳、R1--R4或E1/E2；不把原问题清零。
恢复证据/目标/交接角色，给出NEXT_EXACT_ACTION。
```

```mermaid
flowchart TD
    T["固定原始目标与验收"] --> B["B：Goal + RH；自主选择与切换方法"]
    B --> K{"关键审查、完整候选、僵局或容量边界？"}
    K -->|否则且有实质进展| B
    K -->|需要另一方| A["A：新的非作者检查或接力"]
    A --> V["完整证据检验；必要形式化/计算重放"]
    V --> D["候选通过、修复或明确未决"]
    D --> B
    H["历史与根建议：可选、需检验"] -.按需读取.-> B
    C["根聊天：目标、证据、GitHub交接"] -.不指定必经路线.-> B
```
