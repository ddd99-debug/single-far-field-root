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

本 PR 保留此前 A、JOINT-001 与 independent_relay_001 成果，继续 Issue #89 的 A 独立接力。原始同一固定 k,d、系数一平面波、三维有界 C∞ 障碍且各自外域连通的完整唯一性／精确物理反例仍未解决。

本续轮增加了三项主要限定结果：有限维真实零延拓空间推出至多 3^(n−1) 个障碍；任意三个不同物理零延拓线性独立；任意不同同数据障碍对所产生的有界 Dirichlet 差域必须支持非零整数相位环流。三者都没有加入两两公共外域连通条件，但有限维性、排除两个孤立候选、排除物理差域环流仍待证明。

实际反例攻击包括：出射圆盘势的整平面波增量、两面Dirichlet屏的符号延拓、满足标量光学恒等式却违反完整零边界的光滑隐藏分支构造。随后严格排除了这个半球源族全部实缩放、所有满足该标量恒等式的复缩放及明确范围的同号同轴叠加的声软实现。混合符号精确轴线零点的局部曲率障碍由两套不同表达式的Arb计算复核；533134点真实球总场扫描没有留下可信涡环候选，不能推断无涡环。这些辅助模型不是原题物理反例。

本续轮七次完整限定 native fresh 提交均 correct / 0 critical errors / 0 gaps，另保留前轮四次完整提交。精确statement、完整proof、request、native prompt、原始报告与实际运行绑定均归档。M7/M8按完整候选目录名区分两个并行作者的编号；不把辅助推论、几何例子或计算自动归入邻近裁决。M6已成功保存HTTP响应后的本地GBK打印故障保留真实收据与对象一致性复核，未重跑或伪造拒绝。

新数学lead先读原题、保存初判，再读选定A/B完整材料的顺序及真实时间戳仍保留。有限一手检索不构成新颖性证书；Stefanov–Uhlmann（2004）的局部唯一性和差域构造不宣称本轮原创。原始Goal仍active，CHECKPOINT来自实质研究后的新开放步骤，不等于原始任务完成。

已有native Rethlas与同一lead会话实际continuation；可见模型GPT-6 Astra/ultra，内部后端映射UNVERIFIED。无安装升级、额度购买/重置或额外付费API。Horizon仅保留既有doctor/版本健康记录，本轮未编译Lean定理或做公理审计。账户额度37% used只是共享窗口观察，不是本任务账单。旧运行偏差和旧wrong裁决保留，不被本轮correct覆盖。

新增内容仅在 research/SPRINT-10D-20260905/A01/independent_relay_001/，主研究包 continuation_002/。父级滚动入口和PR说明更新，原先控制正文逐字节备份；冻结数学材料保持不变。B保持暂停，未改B分支或Goal，未修改main/control、不自审批准、不合并。私有完整日志、内存、运行控制和下载PDF不上传。

入口 continuation_002/RESULT.md、RESUME.md、VERIFICATION_INDEX.md、RUN_MANIFEST.json、REPRODUCE.md、CHECKSUMS.sha256。实际哈希、请求绑定、旧文件保留、暂存区逐字节及作者分支策略检查一并记录。关联 #89；历史JOINT-001关联 #93。PR保持draft/open，原始问题不关闭。
