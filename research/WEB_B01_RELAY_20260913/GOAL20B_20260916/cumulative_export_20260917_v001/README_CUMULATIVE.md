# GOAL20B 第1—20轮累计发布包：原件覆盖核查

**本包不完整覆盖20轮：可核验18轮原增量，缺第15、20轮。**

本次只做原字节读取、归并、哈希/CRC/路径核查与导出，不运行任何数学程序，不重写原证明，不补造历史日志，不上传GitHub。

| 轮次 | 原版本 | 版本文件数 | 原件覆盖状态 |
|---:|---|---:|---|
| 1 | density_jet_v001 | 24 | 原增量清单内文件全部保留 |
| 2 | outer_radial_transfer_v001 | 27 | 原增量清单内文件全部保留 |
| 3 | zero_trace_moments_v001 | 26 | 原增量清单内文件全部保留 |
| 4 | representation_bridge_v001 | 29 | 原增量清单内文件全部保留 |
| 5 | inner_geometry_transport_v001 | 28 | 原增量清单内文件全部保留 |
| 6 | outer_continuous_nodes_v001 | 91 | 原增量清单内文件全部保留 |
| 7 | source_covariance_v001 | 29 | 原增量清单内文件全部保留 |
| 8 | root_transport_rankone_v001 | 23 | 原增量清单内文件全部保留 |
| 9 | rankone_resolvent_v001 | 23 | 原增量清单内文件全部保留 |
| 10 | amplitude_continuous_v001 | 72 | 原增量清单内文件全部保留 |
| 11 | inner_phase_continuous_v001 | 197 | 原增量清单内文件全部保留 |
| 12 | outer_table_machine_v001 | 171 | 原增量清单内文件全部保留 |
| 13 | full_amplitude_feedback_v001 | 28 | 原增量清单内文件全部保留 |
| 14 | full_primal_envelope_v001 | 208 | 原增量清单内文件全部保留 |
| 15 | correction_modal_resolvent_v001 | 0 | 原件缺失；不生成占位证明 |
| 16 | modal_forcing_response_v001 | 53 | 原增量清单内文件全部保留 |
| 17 | phase_forcing_lift_v001 | 144 | 原增量清单内文件全部保留 |
| 18 | inner_adjoint_completion_v001 | 80 | 原增量清单内文件全部保留 |
| 19 | outer_physical_bridge_v001 | 37 | 原增量清单内文件全部保留 |
| 20 | 未找到 | 0 | 原件缺失；不生成占位证明 |

## 归并结果

- 18个现存原增量ZIP全部通过各自外部SHA-256、成员CRC、上传清单路径/大小/哈希核对。
- 1290个不可变版本文件去重后原字节保留；每个版本原有CHECKSUMS的1272条哈希全部匹配；1条说明性注释不按哈希行计。
- 116个单独挂载的研究附件与包内原件逐字节身份一致。
- 188个本批声明的直接依赖入口在累计文件树内匹配；其余123次引用归并为44项固定提交旧依赖，全部已有原字节比对记录。该数字是文件依赖计数，不是数学验收。
- 原各轮发布清单、归档SHA和六个根入口的历史字节另外保留；累计根入口指向实际存在的第19轮RESULT。
- 无不可变同路径异字节冲突；同路径同字节只存一份。必要版本内输入副本保留其原路径。

## 缺失范围

第15轮：`correction_modal_resolvent_v001`的原RESULT/HANDOFF、代码、原证书/日志与原ZIP未找到。第16轮`INPUT_GAP.json`是已有缺口记录；第16轮新版本不能冒充第15轮原件。

第20轮：当前没有检出本批GOAL20B第20轮原包或版本文件。用户已要求结束研究，本次整理不改写历史轮次、不代作第20轮研究、不把上一批GOAL20第20轮包当成本批文件。不能给未见原目录编造文件名或数量。

## 入口和详细清单

- 最新可读原研究RESULT：`research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/RESULT.md`。
- 最新可读原研究HANDOFF：`research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/HANDOFF.md`。
- `ROUND_COVERAGE.json`：20行状态与每轮完整文件列表。
- `ROUND_FILE_MAP.csv`：逐文件轮次、最终仓库路径、分类、大小、实际SHA-256及来源原包。
- `FIXED_OLD_DEPENDENCIES.json`：旧依赖固定提交与字节身份；不嵌套旧ZIP。
- `SOURCE_ARCHIVE_AUDIT.json`、`ORIGINAL_CHECKSUM_VERIFICATION.json`：本次实际纯文件核查。
- `MISSING_ORIGINALS.json`：缺件清单及检索范围。

## 发布与停止状态

所有非目录ZIP成员严格处于授权WEB根；ZIP根仅另有`PUBLISH_MANIFEST.json`，清单恰好覆盖其余成员且不列自身。单文件均小于100MiB。累计包的整体SHA-256与完成后的ZIP逐成员回读验证在旁置校验文件中给出。

`PUBLISH_STATUS=PUBLISH_PENDING`。未推送、未创建提交、未运行数学重放。原版本中的历史状态原样保留；本次新写的只有整理清单与允许的入口元数据。
