# C015 finalizer/validator：独立机械审查

结论：基线、物理/逻辑字节分离、checksum 图及 Git/size/policy 门槛没有发现本次改动造成的放宽。发现两个候选请求绑定缺口，建议修复后再把本稿用于最终验收。它们是草案接受条件的问题，不是现有 M87 请求被替换或 native 造假的事实。本次没有最终 publication PASS，也不评数学正确性。

## 实际完整阅读与版本

完整读 README、prepare_c015.py、生成的 validator 全 864 行、finalizer 全 279 行、preview.py 及两个实际准备收据；完整看两个逐行 diff。又完整读 M87_SPEC、ASSEMBLY_BINDING、实际 submit_c015_complete.py、prepare_m87.py 和原 policy；M87 科学文字只作字节/拼接检查，没有重新审数学。快照和精确来源见 READ_BINDING.json、CONTEXT_BINDING.json。

| 文件 | 字节 | SHA256 |
|---|---:|---|
| README.md | 8620 | 57a1c0d08331bfa4d00b081d9a752ae1e5356ee3355704fc23624008a048d7ed |
| prepare_c015.py | 12374 | 8038559a10e1615adc5df727509d0c37609a5671080036e888873a2339c8109a |
| validate_continuation.py | 48900 | 08a234e19c19340320f2e58a7d59ca93c7c1a7db931c6aa3219e83a51eed5d94 |
| finalize_c015.py | 15918 | 7d10366b0f7da7d4b96a2e89af6833d1c2228757b0ab2289acde3386c57fdee3 |
| C014 validator 基础 | 45164 | d2587db5878ef7880b943a58ae9abb95e7a933e287ce322f358bbff15b608687 |
| C014 finalizer 基础 | 14816 | ef4600b323e33456b41691a34ccd0cd7a4329eddf3568dd301a508da2d899ced |

上述是捕获时的字节，不批准之后作者修订。adapter 的固定源 SHA 均实际吻合；没有运行会重写草案的 prepare_c015.py，也没有运行 finalizer 的 --check/--write。

## R1：候选科学请求未与九角色 registry 指向的请求交叉绑定

位置：validator 771–815 与 715–732。check_c015_candidate 固定读取 M87 packet 下 request.json、statement.md、proof.md；check_complete_verifiers 却只要求 request/submitted_statement/submitted_proof 在同一 packet 内，允许任意不同文件名或子目录。两组检查之间没有路径或 SHA 同一性断言。

已在内存复现：保留实际规范位置的完整 M87 三份文件，另在同一 id 的一个明确标记 SYNTHETIC 的虚拟子目录内放另一套无关声明证明、相互一致的 request/response/transport/prompt 和九角色引用。候选检查与 registry 检查分别接受两套不同请求。所有这些假设对象仅存在于内存测试中，不是 native 记录，没有写到 public；没有声称运行了完整 final validator。

影响：即使两条内部哈希链都完整，registry 所记 accepted 的实际请求仍可能不是已绑定的 M87 科学请求。这直接影响“这个候选已经完整核验”的机械对应关系；单纯让文件都进入 checksum 不能弥合断点。

最小修复：候选检查与 registry 共用同一 id 的三个角色，要求它们的路径、SHA、bytes 精确对应实际规范 request.json、statement.md、proof.md，然后再做来源/拼接检查。或由一个明确的候选映射给出这三个路径并让两处共用，避免增加第二条互不连接的绑定链。保留所有 native 原始文件，不改其 verdict。

## R2：fresh_scope 可被整段遗漏而候选检查仍接受

位置：validator 800–812。现有判断是原 proof 为 submitted 的字节前缀、每个附录去首尾空白后是 request proof 的子串，以及 request/submitted 相互相等。没有核对 spec.fresh_scope，也没有核对 submitter 的附录顺序和完整封装。

已在内存复现：同步从实际 request proof 与 submitted proof 删掉 `# Fresh complete verification boundary` 及其后完整 scope，保留全部原 proof 和附录，候选检查仍接受。这里没有删原数学证明，问题是未按被冻结 spec 检查完整提交指令。

最小修复：按已实际读取的 submit_c015_complete.py 纯文本拼接规则，在内存依次重建作者全文、每个完整附录及其文件名/语言封装、最后 fresh_scope；按约定 LF 归一化与 request proof 完整相等。保留原文件原始 SHA，不重写 native 提交件。不要用 `.strip() in ...` 代替完整重建。

实际 M87 没有上述遗漏：独立按真实 submitter 重建，完整请求精确吻合。当前 request.json 是 51747 B、SHA bb19e3719805e3a8716b0ab063651b22065268aed44ec050bb995097b01ec347；proof.md 是 44264 B、SHA 640adef1fb74af52dc81f98eb07d64fe1e4bd584df023420e64a9be914c75cd4。9 对原作者/公开文件也逐字节相同。修复针对验证门槛，不应修改这些已提交原件。

## 后续候选与已知 schema 适配

通用 registry 没有 `len(records)==1` 或 `id==M87` 限制；它遍历全部记录，最终与 verification/ 下实际第一层 packet 集合精确相等。因而增加 M88、normalized complex-k 或其他实际候选不会仅因候选数增加被拒绝。M87 专用检查的硬编码只是使 M87 必须存在，不排斥其他 id。

不过新增候选目前只有通用九角色检查，尚无 M87 那样的作者/spec/拼接身份检查。且“全部 packet”只指所选 Git 树中已存在的目录，不能发现预期应有但整个目录都遗漏的研究任务。建议 root 在全部实际任务终结后给出明确预期候选集合及各自来源映射，连接同一 registry；不预填未来 terminal 或数学 accepted。普通研究输出也不应未经说明就冒充一个已完整核验候选。

root 已通知：本轮新增作者 EXPORT_BINDING 的 source/destination/sha 简式字段正在转为继承的标准字段，原简式字节另存 FIRST_EXPORT_BINDING.record.json，并补 M87 九个 whole source 的标准 binding。本审查确认 finalizer 166–190 确实要求标准 destination_relative_to_relay、source_relative/export_relative、双 SHA、bytes、byte_exact，因此 schema 未适配时会拒绝。此项是 root 已知进行中的输入适配，不应通过放宽 validator 修复；本审查没有读取并验收其尚未完成的新版本。

## 保留的有效门槛与独立实际观察

- **6989/6983+6：** 从实际 pinned commit 267aa5f69ef35a6cba613d310ebee6a2756c8b4a 的 Git tree 和 cat-file 原 blob 重读，6989 个 physical blobs；6983 个非 rolling 工作文件逐字节相等。HEAD 观察前后均为该 commit。六例外精确为 .gitattributes、CHECKSUMS.sha256、PR_BODY.md、RESULT.md、RESUME.md、VERIFICATION_INDEX.md。所记录完整 repo tree SHA 与准备收据相同，5daa3923c4aff6eabaf8a256332f2cb6bf23634279f7a0fff58e242307c33446。
- **基线保留：** validator 514–537 先按实际 Git entry 比较全仓变更范围、删除、mode、OID；新增只可在 C015。565–590 又要求完整原 Git 清单和六个 rolling 原字节副本。logical descriptor 不能替代这些 physical 比较。
- **历史 descriptor：** 从该基线实际 physical Git bytes 独立重建 C013 的 12 个及 C014 的 1 个 descriptor，全部校验固定 namespace、连续编号、UTF-8 分片、SHA、长度/offset、完整 JSON 和非嵌套。旧 descriptor/parts 本身仍属不可变基线。新代码明确保留 c013/c014 格式并增加 c015，没有把旧格式误改为当前命名空间。
- **新 logical view：** finalizer 的新增使用只让 provenance 来源/目标能按预期 SHA 选取原整字节；observed/published、checksum 和 immutable 比较仍是物理 descriptor+parts。新 C015 orphan parts 被拒绝。最终 inventory 过大仍停止，不会自行压缩或绕过大小门槛。
- **checksum 图：** current manifest 覆盖 current 全部叶子和 root pages，但不含自己；root manifest 指向 current manifest 和 root pages；root pages 禁指两顶级 manifest 或任何 root page。历史 checksum 只作普通叶子。生成和验证的图无新自引用路径。
- **JSON/UTF-8/size：** 新 JSON/JSONL 加 duplicate-key、NaN/Infinity 常量拒绝；所有新物理文件及 rolling 有 1,000,000 B/NUL/UTF-8 检查。分片和 root page 仍是 524288 B。finalizer 对全部预计 public bytes 另做同类门槛。没有扩大 binary/archive 例外。
- **index/HEAD：** validator 从真实 index 或 HEAD 取 blob，排除 intent-to-add/unmerged、替代 index/env、private paths 和 case collisions；自身执行字节要与 selected blob 一致，结束复查 HEAD/index 和预期 checksum 本地字节。未跟踪文件不算已发布。--expected-head 仍应由 root 实际传入；未改变原可选参数语义。
- **原 policy：** 完整读并实际核对 scripts/validate_pr_policy.py 为 12000 B、SHA 760916468ccb40dd59db46078959265cc25b8679593ee5b74d672bd92740e7a0，MAX_SIZE=1,000,000。没有运行或替代其真实 PR gate。
- **terminal 边界：** 草案没有生成 FINISHED/正确 verdict。通用 registry 要实际输入 response、transport 哈希关系及九角色；root_acceptance 的非空文本、native_run 的对象类型仍只代表被绑定的证据，不自动证明完成阅读或数学正确性。这是继承边界，不是本次新保证。

实际机械探针只运行一次，工具 d982bf、exit 0；完整代码 mechanical_probe.py 与 PROBE_RESULTS.json 留存。该次包括两个明确 synthetic 的纯函数反例、实际 M87 确定性拼接、九对全文字节、基线原 blob 与 13 个旧 descriptor。PREVIEW/BASELINE_OBSERVATION 原收据也完整保留，未把它们改名成 final acceptance。没有读取 live native logs、response/transport，没有跑模型、数学、finalizer、提交、Git 写操作或公共写入。

最终 scoped status：**需要修复 R1/R2 的机械草案审查；实际科学请求和基线字节观察正常；最终候选集合、terminal 证据、root 数学接受、所选 index/HEAD 的完整 publication 与原 PR policy 尚待 root 后续实际操作。**
