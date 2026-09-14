# WEB-B01 发布范围 — R014 增量

OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
LATEST_RESULT = WEB-B01-R014/v001/RESULT.md
SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead
BATCH_INPUT_HEAD = 4c0531ee5290784ca50ab8c6ed66a7640e950623
OVERALL_DEPENDENCY_ARCHIVE = PARTIALLY_PUBLISHED

本轮新增R014/v001完整RESULT、固定HANDOFF、标准库verify_jet_split.py、INPUT、完整run1/jet_split_checks.json、stdout、REPLAY、SOURCES、重放说明、前包绑定及核心CHECKSUMS。只有实际挂入授权分支提交并固定SHA回读后，才报告该增量PUBLISHED；真实SHA在PR正文及本地PUBLICATION_READBACK记录，根入口不自引用。

新增数学去掉R013整壁无临界零OS前件：实际g不恒零，复角域有限零点的Hermite余项被完整保留后可作有界左除，给真实标量导数I及全外壁解析图。完整剩余仍为函数m和D个复余项p，必须全部为零；没有永久新增入射或数值双零壁。有限端点继续仍需实际底路径参数解析性。所选独立小椭圆的剩余参考导数紧而非Fredholm，未获得C038匹配域或全局指标。

物理反检验另外使用旧共同球半径上的l0/l3/l1测试源，参考外壁有三条临界零纬圈，m恒零但有限p精确非零。测试不属于原固定虚部1/10加平面波分支，不据此裁决原路线。

旧R013/R010/R002承重正文已经远端可读。R011全文及R003–R007完整旧链仍未全部迁入；本轮不使用缺失正文作为新分析前提。完整累积ZIP保留全部历史字节及新证据；INPUT哈希不替代证明。

所有内容为AUTHOR_CHECKED_CANDIDATE，LOCAL_RH_ACTION=NONE，INDEPENDENT_AUDIT=NOT_RUN，CANONICAL_PROMOTION=NOT_PERFORMED。没有运行RH或旧solver；未改main、control、PR91、AGENTS、CI、规则或权限，不自行合并。原题A/B未完成。
