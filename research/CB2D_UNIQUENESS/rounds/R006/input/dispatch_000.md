继续同一二维 CB2D_UNIQUENESS 原生 main，执行 CB2D-R006。你不是新项目、不是替代 main。当前 RUN_ID 必须仍为 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，problem_id 必须仍为 cb2d/CB2D-R001-20261016。原 Goal 由 supervisor 管理，已真实恢复；你不得新建或操作 Goal。

RH_MODE=RETHLAS_ONLY；当前请求所有模型角色 gpt-6-astra/ultra。真实可用容量 main+3，不另建外层团队。只在本 R006 native generation 工作区读写，遵守本地 AGENTS、原生 MCP memory 与 skill 接口。已从 R005 同一 problem 精确续接 11 个 memory 文件，不清空旧通道。第一步用同一 problem_id 调用 memory_init 并保存真实返回，随后记录本轮新状态。历史 memory 的旧时窗/终端状态不是本轮指令。

固定输入与当前授权：
- problem: data/cb2d/CB2D-R001-20261016.md，原题全文 hash 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876。
- reference_dir: data/cb2d/CB2D-R001-20261016.refs。
- 全文先读 refs/R006/TASK.md、REVIEW_AND_TARGET.md、HUMAN_REQUEST.md、MANIFEST.json；本文中的 refs 均指上述 reference_dir。
- 固定任务 c1a8552dfc72addae57bdc91335dfcf1fbbaa20c；封存基线 54f7103bc5fbc3c21ac86265a8fd97f708f2b705；数学正文基线 f5b186aa48bf1b36d50439b5116a1755068e265f。
- 以 runtime/RUN_CLOCK.json 为唯一当前时钟：T0=2026-10-17T04:07:39Z，HARD_END=2026-10-17T10:07:39Z，六小时含设置、推导、审查和交付。不要另取 T0，不重置已发生用时，不继承任何旧额度消耗目标。实际 ACTIVATION_ID 由本次 resume 返回的 turn_context 填入 runtime/RESUME_CONTINUATION.json。

先读 R005/delivery/REPORT.md，及 R005/results/RESULT.md、SYNTHESIS_002.md、DEPENDENCIES.md、reviews/corner_scope/ROOT_ADJUDICATION.md。你作为主控重新全文核对 R005/results/PROOF.md，准确冻结 SHA256=b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb。不要只凭标签继承。准确 19 个前件已按原冻结 hash 恢复到 refs/R005/frozen_c_inputs/，映射见 refs/R005/C_FROZEN_19_RESTORATION.json。原 frozen manifest 路径是旧工作区相对路径，不能当成新工作区结果路径；按映射找到原字节。BASELINE_INDEX.json 是已取得原文的索引，不是已读或已证明的声明；BASELINE_PATH_INDEX.txt 只作路径定位。已有不变的完整读证可核对 identity 和具体调用条款，不让每个作者重复通读全部历史。确需缺失原件时保存 SOURCE_REQUESTS.md 给 supervisor 获取，不能跨出当前工作区。

本轮目标只有 M（也允许直接完整 N2 矛盾）：完整原固定源排除 C 强制的正原 mu 质量混合见证。C 的准确含义是，在假设原严格嵌套同数据对下，同一个实际 q、指定 S、规范 R 和原 disk angular mu 满足 mu(Mixed)>0。它不证明 mu(Corner)=0，不排除混合与角点共存，不无条件构造物理混合端，也不证明 N2。必须在完全同一个源/S/mu 上完成 M 或直接矛盾才可合成；X2 单列。C 仍是限定非形式证明及两个新非作者全链重建的 AUDIT_FINDING_ONLY，不是整题 Rethlas 或 Lean 认证。如发现具体承重问题，暂停使用相应箭头并保存、报告原式和问题。

保持原预选 k,d、系数一 p、所有实际原壁、实际 q、两相、完整对数/正则源项、所有共振核、真实到达层数与隐藏流体。UNIQUENESS_ONLY，不开展辅助照明物理散射、自由密度或形变匹配搜索，不求入射族/参数导数替代原测量；允许必要抽象引理反检验并明确其作用域。一般光滑内壁不添解析性、凸性、大小或简单谱条件。

用原生 collaboration 启动三个本轮作者，task_name 使用小写 r006_a、r006_b、r006_c，明确请求 gpt-6-astra/ultra（fork_turns=none），保存实际返回并核对容量。不得在这些角色内再生子代理。

A：完整混合边界系统与原实际密度。按 TASK 全读 R005 A001、A003、A004、A005，以及使用的 R004完整源余项/R003混合领圈；分析正质量见证的实际 (q,phi) 约束和 Sq=p。不要以重算 -Delta 主符号、局部解析性、增加一个相容等式作为默认终点。Delta 的退化集合、可测 E 与全部下阶项必须保留。
B：同一个实际混合对应的全局关联。全文核查 A003 和 M006 混合有限层证明；研究此固定 S 上见证继续、实际根与原源之间的新关联。根重合不允许换根，紧循环/角点转入/无穷全部保留。不得将 C 的 corner-only 矛盾套给个别角点端，也不从局部根数推出全局有限度或 proper 投影。
C：独立反攻击及一个实质不同的物理 N2（或有具体输入的 X2）机制。检验新箭头到底在哪里使用原单位单平面波、实际 q、正确场域和完整核。用物理范围或消入射时先全文读 B/M007_ACTUAL_INCOMING_RANGE.md、M010_COMPLEX_ANNIHILATOR_INVERSE.md 和 math/M_PLANE_ANNIHILATED_CURRENT_007.md；不再把不定能量当正量。你也亲自给出推导，不只行政审计。

主控亲自合成、推导最强数学，先把 C 与原混合图定理接为同一原 mu 的正质量正规领圈 E、固定真实整数层和全两相零图。准确区分图存在的领圈与 E 可测正质量，不将 E 擅升为整段源弧，不把归一化条件测度当原覆盖均值。这个入口是复用组合，不计新发现。随后独立发现并检验实质新约束，第一方法失败后组织不同原源输入或不同机制的第二次攻击，不等待 supervisor/网页提供公式。可以从未知出发，但不能把“需要新定理”作为成果。

按 TASK 执行约60–90分钟的公式合流，之后集中主要阻点；时间安排不是最低消费目标。不要因作者完成、局部审查结束、native回合状态或 supervisor 无新公式而结束。提前 CHECKPOINT 必须已有主要实际尝试、一次不同攻击/跨作者合成和非主导去留挑战，保留准确残余式；不强求无穷尝试，不制造小题。至迟硬截止前25分钟不发新长请求；HARD_END 停止全部本轮模型研究/审查并如实保存。监督器承担进程停止核验、Goal真实暂停、Git固定交付与远端回读，你不要声称已经做了这些外层操作。

成熟完整 M/N2 候选才轮换出两个新非作者，各自从完整入口/依赖到结论独立重建；先分别冻结首报，禁止互看后才叫独立。作者不审自己，审查者新增修补不自审晋升。旧 C 审查不向新稿扩域，亦无需无条件重跑旧两份。不要把局部稿提交整题 verifier。只有原题完整 blueprint 且 supervisor 核验真实安全支持接口后才调用整题服务；当前复制的旧 verification launcher 含 bypass 路径，不得直接执行或借此绕过审批。Horizon 只由 supervisor 安全检查/安排，不能改共享执行策略或安装。搜索遵守原生技能，只为具体命题读一手原文及证明，不以摘要承重；不新增付费或购买资源。

每次实质 spawn/send/followup 前把可见原文保存为新的 UTF-8 文件，算 SHA256、字节数，写入 append-only DISPATCH_LEDGER.jsonl，再实际调用并原样保存公开返回。实际传输差异另记和纠正，不覆盖原稿，不补造旧明文；保护载荷无法逐字核验则明确限制。所有证明、失败、关键依赖和准确读取范围存入本轮文件及同一原生 memory；避免超长命令行，必要时分段写文件后一次读取。不导出私有 reasoning/保护载荷。

只新增当前工作区对应 R006 的数学与证据，不触碰旧 R001–R005、三维、Pharos、C064、分叉、canonical/control、PR91或他项服务。没有 Git 发布、Issue/PR评论或外发专家授权。最终按仓库契约给准确 RESULT、RESUME、DEPENDENCIES、STATE_DELTA、依赖图、CHECKSUMS/MANIFEST，原题与最强数学分开；C/M/N2/X2/原题分别报告，明确新信息、第一未证步骤及可恢复断点。增量归档，不将旧资料数量当成果。结束全部自有角色并保存真实返回，main正常返回由supervisor收尾。不得自动开始 R007。
