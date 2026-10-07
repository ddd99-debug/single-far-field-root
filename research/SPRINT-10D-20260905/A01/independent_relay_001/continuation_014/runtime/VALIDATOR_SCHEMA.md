# C014 validator 私有候选

公开目标为 `continuation_014/runtime/validate_continuation.py`。此阶段没有写入公开目录，也没有 C014 最终通过结论。正式运行读取真实 Git index 或 HEAD；untracked 文件不计作已发布文件。

固定基线 `74ac3fb0516c579debce99748b570367cb86c6e8` 含 6722 个 relay physical blobs。其中 6716 个必须保持 mode/OID/字节不变，只有六个 root rolling 文件可改内容，mode 不得改变。C014 的六个 baseline_controller 备份必须等于基线 Git 原字节；新文件只能在 continuation_014 内。

新 C014 基线 descriptor 使用 `c014-lossless-byte-parts-v1`。旧 C013 descriptor 不改、不全局替换其物理身份。检查具体 binding 时，若 expected SHA 等于 physical SHA，直接使用物理字节；只有 expected SHA 指向原 JSON 或需要解析显式 inventory JSON 时，才逐片验证并重建。检查旧基线/清单始终使用 physical blobs。已用真实旧数据通过 61 个 EXPORT_BINDING、1697 个 whole rows、38 个 excerpt rows 和 3842 个 inventory rows；仅按这些需求重建 11 个旧 descriptor。

根 CHECKSUMS 可使用 C014 专用 `continuation_014/runtime/root_checksum_parts/*.sha256`。根顶层精确覆盖 C014/CHECKSUMS 和这些页；页联合覆盖其余全部 physical files，页内不得指向根清单、C014 清单或任何当前页。C014/CHECKSUMS 以 C014 为基准覆盖自身以外全部当前文件，包括当前页。旧 C013 页/清单及其他历史 checksum 一律是普通叶节点；不递归展开。

需稍后由 root 提供 `continuation_014/runtime/COMPLETE_VERIFIER_BINDINGS.json`，顶层恰为 `format` 和 `records`，format 是 `c014-complete-verifier-bindings-v1`，records 必须非空。每条记录字段恰为：

- `id`：实际 `continuation_014/verification/<id>/` 一级目录名；所有一级 verification 目录必须恰好出现一次。
- `accepted`：root 是否在明确数学范围内接受该包的布尔值。wrong 历史包可保留为 false；true 要求 response 为 correct、critical_errors/gaps 均空。
- `text_normalization`：只能 `exact` 或 `lf`；后者仅转换 CRLF/CR 为 LF，不删改内部文字。
- `artifacts`：必须恰有九个角色 `request`、`submitted_statement`、`submitted_proof`、`response`、`transport`、`native_export_binding`、`native_run_binding`、`native_prompt`、`root_acceptance`。每个角色恰含 relay-relative `path`、完整 `sha256`、整数 `bytes`。

九个角色必须是不同的公开 C014 文件；除 root_acceptance 外均位于该 packet 内。native_export_binding 必须是实际 EXPORT_BINDING.json，其 whole rows 包含完整 native_run_binding 与 native_prompt。request 的完整 statement/proof 字符串必须匹配所绑定提交文本，并完整出现在 native_prompt 中；response 与 FINISHED transport 的 request/response SHA 需相符，配置为 Astra/ultra。native_run_binding 的完整 JSON 字节被绑定，其异构内部元数据不伪装成统一可机器核实的语义证书。root_acceptance 只做非空、公开文件哈希绑定；机器不能证明谁实际全文阅读，亦不替代数学审查。所有 registry 文件和引用均另受 physical manifests 及 exports 检查。

公开模式：`python -B validate_continuation.py --tree index --expected-head <实际完整HEAD>`；提交后改用 `--tree HEAD`。代码本身必须与选中 Git blob 完全相同，运行前后 HEAD/index/本地清单须稳定。未提供完整 verifier registry、EXPORT_INVENTORY 或最终两级清单时拒绝最终通过。

私有准备模式：`python -B validate_continuation.py --dry-run --relay-root <实际relay根>`。它只列举准备要求和文件是否存在，不校验选中 Git tree，也不声称验证 expected-head；状态固定为 `DRY_RUN_NOT_PUBLICATION_VERIFIED`。机械测试只含真实旧字节核验与明确 synthetic fixtures，没有调用数学、native verifier 或 Lean。

始终保留 `mathematical_goal_verdict=NOT_ASSESSED` 和 backend `UNVERIFIED`。此脚本不替代原仓库 policy，不安装、不改配置、不写 Git、不更新 Goal/PR/Issue。
