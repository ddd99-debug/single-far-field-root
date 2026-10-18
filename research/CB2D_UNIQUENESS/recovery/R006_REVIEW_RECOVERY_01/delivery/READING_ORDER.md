# 本次复核的阅读顺序

本目录属于 2026-10-18 的有限事后复核，不是 R006 历史合流或历史首报。最终状态以 REPORT.md、控制收尾回执及各冻结文件的准确作用域合读。

1. [控制事件核查](../control/CONTROL_EVENT_REVIEW.md)：旧截止、本机停止、迟停 Goal、可观察请求及 UNKNOWN 的区分。
2. [七稿事后整合](../reviews/frozen_author/POSTHOC_INTEGRATION.md)与[原 main 读取记录](../reviews/frozen_author/READ_LEDGER.json)：原作者判断，包含被后续指出的源端点表示错误。
3. [新非主导首报](../reviews/frozen_checker/FIRST_REPORT.md)、[审查范围](../reviews/frozen_checker/REVIEW_SCOPE.md)及[其独立读取记录](../reviews/frozen_checker/READ_LEDGER.json)：冻结后才交给原 main。
4. [固定源切点勘误](../reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md)与[作者裁决](../reviews/final_author_response/ADJUDICATION.md)：与原整合稿合读，修正 §6.2 (6.5)。新修订是 AUTHOR_RESPONSE_NOT_RECHECKED，不继承独立接受。
5. [最终声明表](../reviews/final_author_response/FINAL_CLAIM_TABLE.md)与[单一下一决定](../reviews/final_author_response/NEXT_DECISION_FINAL.md)：保留 R005 C 的旧限定范围；M、一般 N2、原题未证；X2 本次不覆盖。

所有显示提示词、真实派发及回读位于 input/ 与 runtime/；完整可见命令、API 返回和生命周期保存在各角色的 PUBLIC_EVENTS.jsonl。私有推理不作为公开证据。未提交整题验证，未新增物理匹配或辅助入射研究。
