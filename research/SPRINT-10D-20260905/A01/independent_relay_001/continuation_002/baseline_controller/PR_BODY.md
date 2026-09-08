TASK_ID = SPRINT-10D-A01
DEVICE = A
ACCOUNT = ddd99-debug
MODEL = GPT-6 Astra
REASONING_LEVEL = ultra
ROLE = independent author
BASE_COMMIT = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
BRANCH_CLASS = author
RETHLAS_REQUIRED = TRUE
CANONICAL_CONTROL_WRITE = FORBIDDEN
NEW_MATHEMATICS = TRUE

CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
RH_MODE = RETHLAS_ONLY
CONTEXT_CLASS = FRESH_CONTEXT_POST_REVEAL_REASSESSMENT
TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_GOAL = UNRESOLVED
MERGED = FALSE

本 PR 保留此前 A 原始成果与 JOINT-001 成果，并在 Issue #89 当前独立接力合同下增加 independent_relay_001。原始同一固定 k,d、系数一平面波、三维有界 C∞ 障碍且个体外域连通的完整问题仍未解决。本次不以限定定理替代完整唯一性，也未构造精确同远场障碍对。

本轮实际数学结果：

- M1：任意单一实中心的有限出射多极，叠加指定平面波，不能出现非空 C1 二维零曲面片；物理远场关于每个实中心均需无限球谐次数。精确声软球展开同时证明该有限项排除不能直接传递到紧集 C∞ 极限。
- M2：任一参考场给全部同数据障碍统一定位；在显式“两两共同外域连通”条件下，得到基于 Dirichlet 谱计数的有限歧义界 2^floor(N/2)，并覆盖整个法向图 collar，无图的导数界。界可大于一，不能推出全局唯一性。薄法向图附近局部唯一性已有 Stefanov–Uhlmann（2004），不宣称本轮发现。
- M3：撤去共同外域连通条件后，证明 q_R(v_i,v_j)=-B_ij+B_i0+B_0j 的隐藏边界修正，以及“有限物理场包络 ⇒ 边界包含于基底边界之并”。物理负半定性及有限维前提仍未证明。代数正定矩阵、局部双模盒子均是辅助攻击，不是物理反例。
- 单方向出射偶极子严格检验了两篇公共一手证明的 Rellich 桥接。球面高频浮点近零在精确二进制点、Arb 和无限尾界下被排除；重放逐字节一致，只排除一个点。

本轮四次独立 native verifier 完整提交均返回 correct / 0 critical errors / 0 gaps。精确 statement、proof、request、native prompt、实际原始输出及运行绑定保存在 verification/；M2 v1 是提交前修订稿，并非虚构的拒绝记录。进一步的有限胞腔/无共享开片计数、球面小半径导数界不在四份裁决的覆盖内。作者侧核验不等于跨设备最终非作者认证或 Lean 内核证明。

新的数学 lead 先读精确原题、保存初判，再收到选定 A/B 完整证明和失败记录；控制端已见 Issue 历史摘要，故明确称 fresh-post-reveal reassessment。初判与旧 A 相位/重数结果重合，不计新颖性。22 份指定来源逐字节校验。公共一手文献的有限搜索不构成新颖性认证。

当前所选推广的第一未闭合箭头是：任意原始物理同数据有限族的隐藏边界压缩矩阵是否负半定。已推导其确切形式，测试局部与代数条件不足，并继续攻击了有限包络到计数的步骤；物理符号、计数、孤立候选排除仍有缺口。这不是 B 的旧僵局结论，也不是必须遵循的下一条路线。原始 Goal 保持 active/UNRESOLVED。本轮集中交付是实际研究后的新 checkpoint，不是 quota 耗尽、报告完成或子进程退出所带来的终端成功。

本轮使用已有 Rethlas 原生运行器，native lead 同会话 continuation，fresh verifier 单独会话；可见模型/推理配置为 gpt-6-astra / ultra，实际后端映射 UNVERIFIED。Horizon doctor 成功，未运行本轮 Lean 定理 build/axiom audit。无安装升级、重置、购买或额外收费 API。共享额度观察从 6% 到 20% used 是账户窗口快照，不是本任务账单。旧 JOINT-001 的运行偏差、原 wrong 裁决及重放修复记录仍原样保留，不被本轮四份 correct 覆盖或抹除。

新文件仅位于 research/SPRINT-10D-20260905/A01/independent_relay_001/。入口 RESULT.md、RESUME.md、VERIFICATION_INDEX.md、RUN_MANIFEST.json、REPRODUCE.md、CHECKSUMS.sha256。实际 Git/JSON/哈希/输入/策略检查记录在该目录和集中 Issue #89 评论。私有完整日志、运行控制、缓存和下载的 PDF 不上传。B 未启动、Goal/分支未改动，main/control、旧冻结材料均保留。

既有成果仍在 research/SPRINT-10D-20260905/A01/ 与 joint_epoch_001/：物理相位/谱限制，以及几何变化时冻结球面传播逆的高阶指数失配、相应完整修正记录。其限定范围和未闭合物理条件以原始材料为准，不因本轮追加而提升。

关联 #89；历史 JOINT-001 关联 #93。PR 保持 draft/open，不自审批准、不合并、不关闭原始问题。
