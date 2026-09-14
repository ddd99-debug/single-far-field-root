# WEB-B01 发布范围 — R009 补传，R010 保持最新

OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
R009_V001_CORE = PUBLISHED
R010_V001_CORE = PUBLISHED
OVERALL_DEPENDENCY_ARCHIVE = PARTIALLY_PUBLISHED
LATEST_RESULT = WEB-B01-R010/v001/RESULT.md
SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead

R010 核心此前已在 73a2cf0a97233bf3eb549fdd7dc8ebd1f473a88d 发布。本次按用户明确要求重新尝试 R009，补传其原有12个文件：v001完整证明、verify_charge.py、INPUT.json、原始run1/algebra_checks.json、checks.txt、REPLAY.json、版本校验清单、前版HANDOFF/LATEST，以及原PREDECESSOR_BINDING、历史发布阻断记录和旧远端清单。所有原文件保持字节不变，不重算数学、不重造日志。原R009证明已存在的blob按原SHA复用；只有挂入本分支提交且完成回读才构成发布。

R009/PUBLICATION_BLOCKED.json记录前次create_tree被阻断及当时没有新提交的事实，它被原样保存，不能当成本次补传的当前状态。各RESULT中的历史发布字段也不改写；当前状态以本文件、LATEST和实际分支HEAD为准。LATEST继续指向R010，不因补传较早研究段倒退。

R009与R010自身的完整证明和各自必要代码、INPUT、raw/stdout、重放记录均已在同一Draft PR可读。两段的原检查可单独读取INPUT运行；带--check-local-inputs的完整旧输入哈希核验还需要累积归档中的旧文件。R003–R007旧依赖尚未全部迁入，本次没有宣称整个R001–R010依赖链完整远端发布。哈希不是缺失证据的替代物。

本次没有新的数学推导或验收。所有数学稿保持AUTHOR_CHECKED_CANDIDATE；INDEPENDENT_AUDIT=NOT_RUN，LOCAL_RH_ACTION=NONE，CANONICAL_PROMOTION=NOT_PERFORMED。没有修改control、PR91、AGENTS、CI、规则、权限或主干，不自行合并，PR保持Draft。原始终端A/B未完成。

PUBLISHED_CHECKSUMS.sha256覆盖当前实际发布文件，排除自身；版本内CHECKSUMS保持原字节。完整本地累积包另有根CHECKSUMS。实际OUTPUT_HEAD从提交及回读报告读取，索引不自引用。
