# 三维单远场唯一性 · CB 研究归档

**2026-12-13 · PAUSED · OPEN · NOT_LEAN_FORMALIZED**

操作者已暂停长期目标。原题仍未解决。没有一般唯一性的独立全链证明，也没有通过全链核验的合法精确反例。这里保留 2026 年 11 月 29 日至 12 月 13 日这一轮工作的完整数学稿件及历史依据。日期按香港时间记，机器记录含 UTC 时间。

## 从哪里开始

1. 先读[原始问题](native/original.md)和[暂停说明](workspace/pause-20261213-1415.md)。频率与入射方向任意预先固定，入射平面波系数为一，观测全部方向的复远场。材料、完整光滑单侧嵌入边界和自身外域分别连通。拓扑不限，允许有界共同流体分支。
2. 按[蓝图目录](index/PROPOSITIONS.csv)给出的行号查阅[完整蓝图](native/blueprint.md)。编号覆盖 1 至 513，另有三个带字母的推论。蓝图包括作者推导和限域结论，不能按编号推断已获核验。
3. [稿件目录](index/MANUSCRIPTS.csv)按路径列出 1,202 份顶层 Markdown 文档，含完整证明、失败分析、方案、审核材料和接续记录。[审核总表](index/REVIEWS.csv)可按证明哈希、轮次和裁决追溯原始请求与返回。
4. 先查[近期路线比较](workspace/comparison-20261213-axial-transport-finite-centers-and-height-graphs.md)，再查[冻结文献与研究记录索引](index/REFERENCES.csv)。比较记录中的最后两项已在暂停前取得回执，见下表。各历史文件中的活动状态反映当时的进度。

## 末批研究的适用范围

| 稿件 | 结论的边界 | 原生回执 |
| --- | --- | --- |
| [2312 · 分歧覆盖与投影中心](workspace/axial-escape-transport-after-arbitrary-puiseux-ramification-and-finite-transverse-centers.md) | 特定轴向逃逸图的首项满足两种可能，在没有邻近非零倾角极限时得到有限列表 | [核验](workspace/puiseux-axial-escape-transport-and-finite-centers-review-01/verification.json) |
| [2317 · 两个符号的 Laguerre 多项式](workspace/opposite-laguerre-obstructions-to-a-common-axial-center-at-a-finite-pole-with-logarithmic-tail.md) | 仅在文中有限极点与正则对数余项假设下排除共同的非零首项中心 | [核验](workspace/opposite-laguerre-and-finite-center-singularities-review-01/verification.json) |
| [2324 · 实测全复列与共同轴线](workspace/one-global-axis-detected-by-the-measured-column-for-all-nonzero-axial-escape-centers.md) | 若非零首项中心出现，其横向轴线至多一条，不能据此判定障碍唯一 | [核验](workspace/one-center-measured-azimuthal-minimal-type-from-axial-puiseux-escape-review-01/verification.json) |
| [2327 · 次线性轴向高度图](workspace/at-most-one-zero-in-growing-vertical-tubes-along-some-fibers-of-every-sublinear-axial-graph.md) | 同一符号、同一选根下的局部单根和有界距离分离 | [核验](workspace/sublinear-axial-graph-simple-isolation-by-a-normal-family-at-maximizers-review-01/verification.json) |

这些结果未证明任意不同实现都产生所需的复逃逸图。单实相位、离散纬线、近似构造、弱极限和不同入射条件均应按各稿原有范围使用。

## 审核与原始证据

- 762 次请求涉及 742 份不同的证明文本。带终局回执的记录中，[634 份为 correct](index/correct.csv)，[108 份为 wrong](index/wrong.csv)。数字按证明文本计，同一研究问题的不同修订可能分别出现。
- [另 20 次尝试](index/NO_FINAL_RECEIPT.csv)本身没有最终回执。[对应表](index/RETRIES.csv)列出陈述和证明哈希均相同的另次已结束审核，不把后一次裁决填回前一次。其余 460 份顶层文档没有与这些终局回执直接匹配的证明哈希，其中还包括非定理文档。
- 原生审核的单稿标签不能替代原题的独立全证明链核验。失败稿、旧结论和后续修订并存。引用时请同时核对精确陈述、证明版本、依赖和错误报告。
- [当前数学记忆](native/memory)包括分支状态、失败路径、模型反例、证明步骤和验证记录。[可逐行读取的恢复副本](native/recovery)单列，原始文件保持不变。数值脚本、实验数据、历史映射和分轮清单位于 [workspace](workspace)。数值实验的适用范围见各自的方法说明。
- 原生编号 0 至 2334 的研究资料均有路径或出处。两篇外部论文的全文提取件只保留[来源与散列](index/EXTERNAL.md)。历史材料沿用原有身份和限域。仓库原有归档分支和主分支未被改写。

## 核对与恢复

用 Python 3 在本目录执行 `python verify_archive.py` 检查文件散列、请求与裁决对应关系、重试匹配和恢复副本。建议在完整仓库的短路径检出位置运行，保留文件原始换行。[文件清单](index/FILES.csv)列出原始相对路径及 Git 对象标识。[状态文件](STATE_DELTA.json)和[结果说明](RESULT.md)记载本次归档范围。

本分支仅保存作者侧研究，无合并或修改项目裁决的操作。暂不启动后续研究。
