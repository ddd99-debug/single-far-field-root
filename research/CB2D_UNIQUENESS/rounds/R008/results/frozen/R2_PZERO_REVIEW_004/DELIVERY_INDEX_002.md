# R008 R2 交付入口

首先读 RESULT_002.md 和 ADDENDUM_002.md，了解中断后仅补齐交付的范围。数学结论仍只以冻结 FIRST_REPORT_001.md 和 REVIEW_SCOPE_001.md 为准；BINDING_001.json 绑定原时间和原字节，BINDING_002.json 只绑定行政补充。

READ_LEDGER_001.json 是原全文读取记录；READ_LEDGER_002.json 仅补充续接复读。DEPENDENCY_GRAPH.mmd 未改。RESUMPTION_CHECK_002.json 与 DELIVERY_CHECK_002.json 是字节、范围和 native 返回核对，不是形式化数学验证。

CHECKSUMS.sha256 覆盖本目录递归全部文件，但排除它自身。CHECKSUMS_MANIFEST_002.json 记录实际生成时刻、文件清单和范围。native_returns/ 中所有文件均为实际返回，不是模拟 verifier verdict。

REPORT_DRAFT_001.md、REPORT_PART1_READY_001.md、REPORT_PART2_001.md、REPORT_READY_001.md、SCOPE_READY_001.md 和 ADDENDUM_READY_002.md 是生成中间稿，不是额外首报或数学修补。保留其原字节，不从草稿采纳结论。verify_inputs.py 是没有生成可用结果的首次 helper 尝试；实际输入完整性与差异检查由 verify_inputs.ps1 完成。全部脚本仅作局部文件生成或校验，不是数学证书。

RESULT_001.md、RESULT.md 及 STATE_DELTA.json 保持中断前原样；其中校验交付已经完成的表述由 ADDENDUM_002.md 更正。没有任何旧文件被回填为此前已正常返回。

CHECKPOINT
