# C091 归档阅读与复核

先读 RESULT.md，再读 phase085/SUBMITTED_STATEMENT_REQ1.md 与 phase085/SUBMITTED_PROOF_REQ1.md。后者完整包含 C090 承重声明和证明；文中的 input/C090 是固定旧输入的名称，不是缺失证明。所有旧输入的版本/哈希见 INPUT_BINDING.json 和 ARCHIVE_CURATION.json。

实际接受记录为 phase085/resp1_wrapper.json、resp1_text.txt、resp1_structured.json、RETURN_BINDING_REQ1.json 与 ACCEPT.md。wrapper 是暴露 MCP 返回的 JSON 序列化，不是原始 HTTP；服务只回显声明，不回显证明。不得声称具有未暴露的线缆/证明回显绑定。

分析和物理独立审查及最终输入桥接保存在 phase085/reviews。A1 全局攻击、A2 减半及其单独审查在 fresh 范围外。作者暂稿、错误、标准库精确诊断、实际 SymPy 缺包及检索失败均保留；无新浮点散射或形式化。原题 UNRESOLVED、NOT_FORMALIZED。

VERIFY_ARCHIVE.py 仅用 Python 标准库核对输入、实际返回和本轮 CHECKSUMS；不证明 PDE，不再次调用模型或 verifier。运行成功仅为字节/范围复核。远端回读由既有私有发布流程另存于本轮 runtime/publication；本地清单不冒称远端结果。

ARCHIVE_CURATION.json 区分 exact_copied 和 local_only。论文全文、含第三方摘录的原始检索、私有 native 事件/记忆与账户配置不在 Git payload 中；对应本地原件没有删除，来源范围和哈希保留。C064、旧证据、分叉、canonical 不改变。只追加本轮材料，不合并 PR91，不启动 C092。
