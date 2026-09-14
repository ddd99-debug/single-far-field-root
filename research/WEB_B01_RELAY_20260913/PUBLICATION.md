# WEB-B01 发布入口 — R016 / 2026-09-14

授权分支 author/web-b01-relay-20260913，集中 Draft PR #94；不合并，不修改PR91或正式数学状态。
本批输入HEAD：098ffecccf3a2b63372b630d007e79d29c50f89e。

## 本批新增

R015两份原稿完整保留，新增ACTIVE_SELECTION_20260914.md和ACTIVE_VERSION.json，一次固定活跃目录为WEB-B01-R015/exported_v001_20260914/。不修改原v001或导出保全版，不混用代码/raw。

新增WEB-B01-R016/v001全部核心：完整RESULT、固定HANDOFF、verify_symbol_obstruction.py、INPUT、全部run1/symbol_obstruction_checks.json、checks.txt、REPLAY、SOURCES、README_REPRODUCE和CHECKSUMS。数学主结果是同一实际场的恒等符号退化相位约束，未证明所有有限极限的合法匹配域或普遍z非零排除。

本批根CURRENT_CHECKSUMS.sha256只绑定本批新增/更新文件（清单自身除外）；版本CHECKSUMS只绑定本段核心。历史PUBLISHED_CHECKSUMS.sha256按098ffecc快照保留，不能校验本批更新后的根入口。当前提交身份须读实际分支HEAD及固定SHA回读，避免清单自引用。

## 旧证据范围

R011的完整19个源文件已经在a8cc1475f494884249618df367c1105cc13fc5fa补传。R015远端原稿和导出保全稿都在本批输入HEAD存在。过去NOT_PUBLISHED记录保留其历史语义。R003–R007完整旧链及部分历史附件仍未全部迁入，DEPENDENCY_ARCHIVE_COMPLETE=false；本批不重新计算raw或把归档变成主任务。

## 状态纪律

CORE_PUBLISHED仅在新提交挂入授权分支并完成固定SHA核验后成立；单独blob/tree不算发布。实际SHA和回读记录由本批PUBLICATION_READBACK.json及答复报告。若工具被安全层拦截，不换接口绕过。

所有数学仍为AUTHOR_CHECKED_CANDIDATE。新脚本仅核对精确代数/结构，作者重放不是独立审查。本地RH、Rethlas、Horizon、Lean、旧solver与新PDE离散化均未运行；原终端A/B未完成。
