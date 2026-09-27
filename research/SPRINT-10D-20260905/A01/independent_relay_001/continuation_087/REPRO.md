# 复核入口

1. 从 RESULT 的准确量词进入四份 phase081/SUBMITTED_STATEMENT_REQn.md；对应 SUBMITTED_PROOF_REQn.md 是完整提交，不以审查摘要替代。
2. 对照 reqn.json、respn_wrapper.json、respn_exposed_text.txt、respn_structured.json 及绑定。root_checks/request_snapshots/reqn 独立保存完整输入和暴露返回。工具没有暴露 proof echo、原始 HTTP 或内部审查思维；未伪造这些内容。
3. 执行 `python -X utf8 -B VERIFY_ARCHIVE.py`，检查本归档完整字节清单及四份请求/返回的声明、证明绑定。此检查只核对证据完整性，不自动证明数学。
4. D2 的精确有理算术证书可在已有 Python 下复算；root_checks/ROOT_D2_CERTIFICATE_RECEIPT.json 绑定实际独立重跑、空 stderr 和逐字节输出。它验证算术而非完整 PDE。
5. 阅读保留的 V1/V2、ERRATA 与非作者审查，特别是有限目标证书、紧支撑推断、radical 范围、源盘可达性及 C∞ 假设修复。没有 fresh 拒绝记录被删除；本批实际四次 fresh 均 correct，作者级拒绝另列。

外域正问题、全部球谐 Rellich 与酉性归一化已在承重提交中给全。被引用旧成果仍在固定基线，方法渊源与新步骤由 CONTRIBUTION_MAP 区分，不需递归复制所有历史。原文检索缓存、私人线程转录、配置、账户和完整第三方论文不在公开到私库的附件内。

本次无 Lean 完成：NOT_FORMALIZED。GitHub 的 immutable commit 全文件回读和既有 policy CI 在外层发布回执中单独保存，不能等同数学验证。
