# Chatbox Root Coordinator Handoff

```text
HANDOFF_SCHEMA = CHATBOX-ROOT-HANDOFF-V5
REPOSITORY = ddd99-debug/single-far-field-root
DOCUMENT_ROLE = OPERATIONAL_MEMORY_AND_EVIDENCE_INDEX
MATHEMATICAL_AUTHORITY = FALSE
LAST_UPDATED_DATE = 2026-09-08
TIMEZONE = Asia/Tokyo
LAST_KNOWN_MAIN = dfe8aca4e31a26fcec01e2a7ee17e499f373e384; RECHECK_LIVE
REPOSITORY_VISIBILITY_LAST_VERIFIED = PRIVATE_ON_2026-09-05; RECHECK_WHEN_NEEDED
CAMPAIGN_ISSUE = 87
ACTIVE_JOINT_ISSUE = 93
ACTIVE_JOINT_TASK = JOINT-001-PHYSICAL-RESIDUAL-AND-PURITY
A_PARENT_ISSUE = 89
B_PARENT_ISSUE = 88
A_FIRST_DELIVERY_PR = 91
A_FIRST_FROZEN_HEAD = 7f5cc78f0e17cbf74f0ebca7e8949383b44be066
B_FIRST_DELIVERY_PR = 92
B_FIRST_FROZEN_HEAD = c7699df4c96d5c1101f5832fe42ac9f493e4d1f7
REVEAL_STATUS = ROOT_AUTHORIZED_FOR_BOTH_FIRST_FROZEN_PACKAGES
DEVICE_A_MODEL_REQUEST = gpt-6-astra
DEVICE_A_LOCAL_REASONING_PRESET = ultra
DEVICE_B_MODEL_REQUEST = gpt-6-astra
DEVICE_B_LOCAL_REASONING_PRESET = max
REASONING_PRESET_AUTHORITY = USER_CONFIRMED_LOCAL_RH_CONFIGURATION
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

使用已连接 GitHub，先读 main 本文件，再核验现有 PR #90 的未合并更新；不得把候选文档声称为 main 已更新。读 `control/PROJECT_CHARTER.md`、`AGENTS.md`、`collaboration/WORKFLOW.md`，再读 #87 总合同、#93 最新联合合同、#88/#89 有效评论和 #91/#92 的精确工件。读取新的 HEAD 前区分它和本文件列出的首次冻结版本。

当前已不是“B 仍在运行、A 单独盲续研”的状态：B 首次交付已经到达，根层通过 #93 授权两份冻结包相互揭盲。#89 的旧 comment 5579137618 续研纪律仍保留，但不看 B 的要求已由新的联合授权覆盖。#88/#89 根揭盲评论分别为 5579429858 / 5579435081。若设备在上一续研中已运行，先安全保存再导入，不丢弃或强杀本机工作。

核验实时 main、PR HEAD、实际审计结果和来源；不要求用户重新粘贴仓库已有内容。输出 `LIVE_MAIN / ACTIVE_TASK / FROZEN_INPUTS / CURRENT_OUTPUT_HEADS / VERIFIED_RESULTS / PENDING / NEXT_EXACT_ACTION`。旧 #82/#84 独立处理，不阻塞新研究。

根聊天负责读取资料、设计整合提示词、源可见性控制、数学推导与比较、任务资源路由、非作者审计、依法定合同批准/合并和交接维护。聊天摘要、作者 PASS、合并、工件数、模型共识均非数学证明。本文件仅操作索引，不覆盖 Charter 或实际已审核证据。

## 1. 用户长期要求

用户仍要攻克原始三维光滑声软单平面波远场猜想；保留历史价值，但不让旧方法预先锚定新发现。允许长时间充分推理，尽量少的人工交接；内部可拆解引理/研究/反测/修复，不逐引理建立 Issue 或要求用户粘贴。

A=`ddd99-debug`，B=`yuezidd-eng`；两机都有现成 `$rh-workflow`、Rethlas、verifier、Archon Horizon、Lean。数学角色 A=Astra/ultra，B=Astra/max。ultra/max 首先是用户确认的本机预设，不发明 API 枚举或两档优劣结论。分别记录 requested 和可观测 effective；缺少后端凭据记 UNVERIFIED，不伪造，也不无故停机。外层聊天模型不自动证明内部角色路由。配置修正只向后生效，不回写早期执行段。

B-first 优先投入主研究、构造、首次实现；A 独立挑战并保留最终审计容量。等额 A/B 各3倍额度若全部使用，则累计必为50:50，不能同时声称 B 占80%。早期任务路由与最终总量区分；按真实重置窗口安排，CLI tokens 不是精确配额/计费。约四分之一可规划容量留给最终认证，未知余额写 UNKNOWN。

中文 Markdown、数学精确、实质回答含流程图，操作说明短、完整合同放 GitHub。用户手动启动本机任务，根聊天仅在实际用户回合操作，不承诺后台监控。禁止新 dispatcher、timer、跨账号自动合并链；现有 RH 内部迭代与 supported resume 允许。禁止购额、收费 API fallback、擅降模型、改账户/隐私或绕过限制。无需重新安装、升级或重建环境测试工程。

## 2. 终端目标与证据状态

以 `control/PROJECT_CHARTER.md` 为准：已经固定 k>0、d∈S²，同一个系数一入射 exp(ik x·d)。障碍物为 R³ 中有界开集、C∞ 边界、连通外域，不添加障碍物自身/边界连通、解析、凸、嵌套、对称、小尺度、固定谱重数或有限参数等假设。

唯一性覆盖原全类；反例为同一固定 k,d 和系数一入射下两个不同 admissible 障碍物的完整复远场对全部观察方向精确相等。更光滑反例可属于原类。辅助入射、有限模态匹配、小残差、局部非碰撞和模型多数都不等于终端结论。

标准定理可精确引用并核验假设，不重写教材。新承重箭头须证明。正确性、证据完备、新颖性、canonical promotion 分开。检索失败或旧 raw 缺失不等于命题为假；没有文献 subsumption 审查不得说文献级新定理。

```text
TERMINAL_UNIQUENESS = NOT_PROVED_IN_ACCEPTED_RECORD
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED_IN_ACCEPTED_RECORD
A01 = AUTHOR_SCOPED_CHECKPOINT; NONAUTHOR_PROMOTION_PENDING
B01 = AUTHOR_SCOPED_CHECKPOINT; KERNEL_ONLY_FORMALIZATION; NONAUTHOR_PROMOTION_PENDING
OPEN18_2 = OPEN
UA_GLOBAL_001 = OPEN
MATH005 = REPAIRED_AUTHOR_CANDIDATE_PENDING_LEGACY_AUDIT
```

历史 G-001--G-004 桥接链、MATH-004 物理迹来源修正已有后续合并/非作者审计记录。R000 文件是其当时供应字节审计；旧 G-001 缺口不推翻后续修复。G-002--G-004 限有效物理 discrepancy component，不自动扩张到任意对称差分片。MATH-004 区分外障碍物物理 q_plus 与内障碍物场在人工外墙的导数，碰撞前不可混用。旧 #82/#84 不改数学角色/合同，也不是新研究前置。

## 3. 首次 A/B 交付：读什么、支持什么

### A / PR91 首次快照

HEAD=`7f5cc78f0e17cbf74f0ebca7e8949383b44be066`，读取时 open/draft/unmerged，43文件。根目录 `research/SPRINT-10D-20260905/A01/`。入口 `SCOPED_STATEMENT.md`、`SCOPED_PROOF.md`、`verification.json`、`RUN_MANIFEST.json`、`RESUME.md`、`runtime/RUNTIME.md`。

A 获得 L1--L6、IC/TR/GL、X0--X8 限定包。第一次 verifier wrong，0 critical errors、1 gap：任意开集上 H0¹加连续性不推出所有边界点逐点零；穿孔球反测揭示缺口。第二次独立 L4 增加逐点边界零条件，物理腔 L2 单独保证，scoped verifier correct/0/0。未执行 Horizon 数学或 Lean build。

L4 的非平凡相位周期/非单连通指非零场集合的连通分量，不必是整个腔。X7/X8 是正热核修正与幺正算子的点质量核反模型，不是实际障碍物散射。IC 给完整 incoming 系数，但未表征真实几何可实现的迹范围。谱重数由作者承认为既有机制。

已读运行记录有单次 wrapper + 一次实际 session resume；四项 CLI token 算术和713033不是账户计费。effective routing 未核验，隔离 PARTIAL。此前停止是有实质成果的数学 checkpoint，非记录明确强制的额度/工具停止。

### B / PR92 首次快照

HEAD=`c7699df4c96d5c1101f5832fe42ac9f493e4d1f7`，open/non-draft/unmerged，399文件。根目录 `research/SPRINT-10D-20260905/B01/`。入口 `RESULT.md`、`PROOF_INDEX.md`、`RESUME.md`、`evidence/verification-map.json`。

25个实际 accepted scoped requests（主轨13/副轨12），不等于25个互不重叠的新定理。30个可观测数学会话记录 Astra/max，provider-internal routing仍UNVERIFIED。作者报告完成当前推导后自然结束。政策CI通过但 `git diff --check` 为exit2（保留原生证据空白及部分编辑文件尾空行）；不得写所有检查通过。

重要构造链：度0/3辅助环壳种子；C6原始平面方向一阶失败；C7幅度相位修复；C8简单相容性交点；C9所有形式jets；C10空间解析、参数C∞的实际障碍物族，对混合入射的真实远场差在t=0平坦。形式全阶不保证收敛，平坦不等于任一t≠0精确相等。C11巨大一阶位移只说明导数，不能推全球失败。C12平移球说明真实非零参数场不应强制保持中心entire-angular；C13给真实phase chart及传播指数损失。

其他结果包括按边界分量数有界的有限fiber（不等于singleton），有限实中心多极排除（不排除无限/分布源），辅助Herglotz双环面种子（不等于平面波）。B 也独立得到相位周期和点质量核幺正反模型；独立相符是比对依据，不是投票证明。

Horizon形式化只为 C2 的指数多项式非零核，实际文件 `formalization/lean/RHKernel.lean`；没有散射或非线性存在性在定理签名中。作者提供五声明的编译/axiom/两次复核证据，使用propext/Classical.choice/Quot.sound；根聊天未重跑Lean。代数germ/scattering仍非形式。

## 4. 现阶段改为联合数学攻关：Issue #93

用户询问应继续分开还是整合。根层决定第一次独立发现已冻结，授权两份固定包揭盲；不是让两机写同一个分支，更不是合并PR作为定理。此前A-only继续指令不再是当前唯一动作。

核心区分：

```text
G_EXACT = 混合入射下，修正非零参数的真实残差到精确相等
G_PURE = 消除辅助入射，仍保持两个不同admissible障碍物及精确等数据
```

两道门均未闭；A的全模态incoming限制与B的pure endpoint是同一物理门的不同写法，不能计作两个互补定理。不能把finite fiber、绕数或抽象unitarity升级为终端唯一性。

B/max负责真实moving geometry residual、可检验的逆/范围与非线性误差控制，并显式保留纯入射终点或紧性路线。A/ultra用新的非贡献审查上下文攻击相关 C7--C13、纯入射下界和根推导，然后独立研究反向障碍或纯平面替代构造。只核验本轮真正承重依赖，不要求先形式化/重放全部442文件才开始数学；实际晋升前仍需必要证书重放和完整非作者审查。

每机沿用原Issue/作者PR，在自己write root的 `joint_epoch_001/` 追加揭盲后成果，不改另一分支。若此前A已恢复运行，先安全保存，再引入新包；不杀进程、不丢未提交内容。双方共创部分不能由共同作者冒称最终非作者审计，需另开未贡献的新审查上下文并明确技术独立限度。

## 5. 根层本轮数学推导（工作命题，不是已晋升定理）

完整陈述、证明草稿和适用边界写在 #93 的 R1--R4。后续必须独立检查，不能把根写入Issue当成证明authority。

R1：从 C13 的 p_l=h_l(b)/h_l(a)=rho^(l+1) z_l(b)/z_l(a)，z_l->1和有限低模态非零，得到 c rho^(l+1)<=|p_l|<=C rho^(l+1)。在 H^s_sigma 的指数谱范数中，P:H^s_sigma -> H^s_(sigma+eta)为同构，eta=log(b/a)。只针对对角传播，不是整个耦合L或移动几何非线性逆；不与低于临界宽度时compact矛盾。若完整reduced导数确为compact+finite rank映射到无限维Banach，则也无有界右逆；不能由某个子空间的左逆失败直接推所有右逆失败。

R2：C10曲线在entire Frechet空间C∞，用固定复径向collar和任意预先固定有限复角域，复合残差也在该域holomorphic sup norm中C∞且所有参数jets为零，故有 O(t^N)界。角域越大允许参数区间可能越小，常数不统一。不推出固定t复合函数entire、参数解析、精确消残差或迭代范围稳定。需要时补严格Legendre系数界。

R3：抽象对角D_eta=diag(exp(-eta l))，flat forcing r_l(t)=exp(-1/t²)exp(-sigma l)，0<sigma<eta，对任意t≠0无l2原像。仅说明时间平坦不足以支付空间指数逆代价；不是C10或物理反例，尤其R2可给更强初始空间正则性。

R4：真实F、残差r_n、修正h_n=-R_n r_n满足精确Taylor恒等式：r_(n+1)=(I-DF(x_n)R_n)r_n+积分[DF(x_n+s h_n)-DF(x_n)]h_n ds。若同一Banach框架下DF Lipschitz K、||h_n||<=M_n||r_n||、defect<=q_n||r_n||，则下一残差<=q_n delta_n+(K/2)M_n²delta_n²。q_n+(K/2)M_n²delta_n<=q<1且sum M_n delta_n<∞、极限保持admissible chart，才推出精确根。解析尺度要额外控制embedding和累计域损失；不得把第一项无证替换为频率尾部或冻结导数误差忽略。

根层还复算 B 的 `attempts/primary/consolidated/purity_compactness.md` 中作者未单独送native验证的结论：纯平面种子球差距的degree1下界是 sqrt(3)(b-a)/(k sqrt((1+a²)(1+b²)))>1/k；在确证shape continuity后其固定局部邻域仍有正间隔。混合入射归一化至plane系数1后，辅助q_t(0)绝对值=|1-t|/(a|t|)，与v、相位无关。t->0不变成pure plane。此计算原已存在B笔记，不声称根首次发现。

两条合法终点策略：E1精确mixed branch并延伸至pure endpoint；E2同时构造q_n->0、完整远场差->0和不合并的两个光滑admissible紧极限，通过线性与连续性得到pure精确pair。固定包络、几何收敛和非塌缩都需证明，有限fiber不能替代紧性。C10近种子的flat族目前不满足E2。

方法比较：Ruland--Salo arXiv1708.06307定理2/3给定量Runge指数代价及目标可向更大域延拓时的改进；要求其椭圆/域拓扑/非共振条件。它是线性近似结果，不是非线性自由边界精确修正，也不自动保系数一入射。C13为指数损失，不能用泛泛有限阶loss Nash--Moser补上。

## 6. 长程执行的持久纪律

区分 `SCOPED_VERIFIER_STATUS / ORIGINAL_TARGET_STATUS / CAMPAIGN_STATE / NEXT_EXECUTABLE_ACTION / STOP_REASON`。局部PASS、进程exit0和发布checkpoint不自动结束研究。原目标未闭、有具体可执行动作且没有真实停止边界，就用现有精确session resume继续，不依赖全局--last或假装后台自动运行。

无旧四/六轮或最低token/时长要求。内部推导、反证、完整verifier修复与换法可自行执行。也不无穷重复相同失败或无效调用。真实资源/权限/用户停止、完整候选需外审、或有明确证据且实质异质尝试后的僵局可以交付；不能靠重命名缺口代替进展。

Rethlas先行；冻结重要陈述和依赖、实际fresh verifier通过后，现有Horizon可在同任务内形式化关键核。不是每次都要人工新Issue，也不运行 `horizon run '*'`。形式化分REQUIRED/KERNEL_ONLY/DEFERRED；查定义、量词、theorem参数/typeclass、#print axioms和clean build。未证目标作为参数同样会伪闭合，不能只看zero sorry。数值承重需实际源码/raw、全误差/尾界、存在/排除证明。

标准证明和新承重步骤分层；Horizon不应为流程完整而形式化无关背景。PDF只阅读工件，不每次修复重建。内部检查点保存RESUME、已证/未证义务、失败机制、工件路径和下一动作。支持续接就继续，必须用户时只给一条精确操作，不从头清零。

## 7. 本机边界与发布规则

一条作者分支一个写者；普通整合任务一个Issue+一个作者PR。先前快照用commit固定；揭盲后不要回写成BLIND。发生数学改动，相关批准失效。最终复现绑定base、author HEAD和已测试integration tree，base移动需重验。优先merge commit；squash如必要比较已复现集成树和最终树，不误要求author tree等于含额外main改动的merge tree。

不同设备不同步 `.archon-horizon/`、live memory/session/locks、凭据、.env、.lake/olean/venv或私有原始生成记录。GitHub只存净化冻结证明、来源、真实verifier、环境清单、Lean/certificate与重放证据。CI确定性，不调用付费模型。不把规则建议当已配置branch protection。

仓库最后可见性记录private，不擅自改public；private不保证secret安全或盲研究隔离。V0独立阶段已完成本批首次冻结；当前只授权#93列出的包，后续具体历史输入按需与状态登记，不全量灌历史叙事。

本文件继续在既有PR90分支更新，保持未合并，避免改动#84既定main-delta标准。旧#82/head和canonical control不动。更改GitHub合同不等于启动/停止本机进程。重大未完全形式化终端结果仍依Charter安排外部专家审查；两机同一用户的技术代理复核不冒称独立人类同行评审。

## 8. 历史入口与更新纪律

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

索引和后续证据冲突时报告，不静默选方便版本。缺失旧raw不由hash反造。根层发生任务、模型、揭盲、数学状态或合并变化时，在实际聊天回合更新此文件或明确持久Issue增量，不承诺后台自动同步。先读最新blob SHA再写，防止覆盖并行修改；旧版本由Git保留，正文不复制全部证明。

当前接管简句：

```text
读取 ddd99-debug/single-far-field-root 的 CHATBOX_HANDOFF.md
及未合并PR90的最新版本，读取联合Issue93、父任务88/89、
冻结PR91/92及新追加产物。按证据恢复根协调；当前已授权首次A/B揭盲。
B主攻真实非线性与纯入射闭合，A独立挑战；不重跑盲综述或旧基础设施。
核验各head和实际状态后给NEXT_EXACT_ACTION。
```

```mermaid
flowchart TD
    A["A PR91 首次冻结"] --> R["Issue93：授权揭盲与根数学综合"]
    B["B PR92 首次冻结"] --> R
    R --> P["B/max：实际残差、指数传播、纯入射出口"]
    R --> Q["A/ultra：非贡献审查与异质反证"]
    P --> I["同一作者PR追加joint_epoch_001"]
    Q --> I
    I --> E["精确非线性门 + 纯入射/非塌缩极限门"]
    E --> V["完整新非作者审计、必要Lean/数值重放"]
    V --> D["根裁决并更新交接；不假定成功"]
```
