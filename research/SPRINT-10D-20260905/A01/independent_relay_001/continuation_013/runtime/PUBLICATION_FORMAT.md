# C013 大型文本的精确发布表示

原始数学目标仍为 ACTIVE / UNRESOLVED。本文件只说明发布格式，不给出数学判词。

首次本机提交 671e8917405b51fbaf368d7db76de4134f84b4d0 的实际提交树完整性与 whitespace 检查通过，但未改动的仓库 policy 真实拒绝 13 个超过 1,000,000 bytes 的 UTF-8 文本；它们没有 NUL，也不是 ZIP。该提交没有推送。完整失败输出、旧提交 bundle 及原字节在本机私有记录保留；修复只 amend 这一个未发布提交，不重写已发布的 3ed669e 基线。

12 个大型 JSON（10 个科学证书或计算记录、2 个控制清单）的原路径现为有效 JSON 描述符，显式标记 `c013-lossless-byte-parts-v1`。每个描述符列出原整文件 SHA256、字节数，以及按顺序覆盖全部原字节的文本分片。所有 `parts.path` 均相对于 **independent_relay_001 根目录**；固定路径为 `continuation_013/runtime/lossless_parts/<原整文件SHA256>/part-0001.txt` 等。每片不超过 524288 bytes，独立 UTF-8、无 NUL；不压缩、不改换行、不重序列化原 JSON。同字节的科学记录共享分片，但分别保留各原逻辑路径和来源绑定。

物理 Git blob 与重建后的原文件严格区分。根清单、C013 清单及 validator 先检查真实发布的描述符和每个片；重建后再核对未更改的 26 份 `EXPORT_BINDING.json`、原 `EXPORT_INVENTORY.json` 与原始 source SHA。不能用描述符的物理 SHA 冒充原科学 JSON 的 SHA。原 5121 文件基线中 5115 个不可变文件的 blob 和 mode 仍须逐一保持；六个 rolling 文件及其基线快照规则不变。

根 `CHECKSUMS.sha256` 使用标准 SHA256 行，只列出 C013 清单和专用 `runtime/root_checksum_parts/part-0001.sha256` 等页。各页的行互不重复，覆盖其余所有 relay 物理文件；页不回指根清单、C013 清单或其他页。C013 清单照常覆盖本目录内除自身外的每个物理文件，包括这些页。所有路径及集合相等、哈希、无环性均由实际 Git index / HEAD validator 核对；没有新增通配豁免。旧作者/native 清单作为普通原字节文件，不按本分页结构递归解释。

公开恢复工具为同目录 `recover_lossless_parts.py`，具体调用与工作副本要求见 `LOSSLESS_RECOVERY.md`。恢复仅依赖公开描述符和公开片，必须验证所有内容后写入全新独立目录。恢复得到的 12 个数据文件子树用于逐字节核对；它本身不是完整的数学脚本工作目录。重跑原作者脚本需要另建完整公开工作副本，并在那个副本中以已验证的原 JSON 替换描述符；原发布树与私有冻结源不作原地覆盖。

此格式修复不修改数学证明、请求、回答或原始证书字节，也不新增数学计算、Rethlas 调用或 Lean 编译。最终发布与原 policy 的实际结果以同一 Issue 89 集中评论及本机最终回读记录为准。
