# R010 固定发布与远端回读

独立分支：`root/cb2d-r010-20261019`。以下仅列真实已成功的提交与回读；无merge、force-push或PR/Issue发布。GitHub raw contents API按**固定提交**逐文件取回，比较原始bytes及SHA256。

| 阶段 | 固定提交 | 此提交变更文件 | 远端逐字节 |
|---|---|---:|---|
| INITIAL_INPUT | [20e5e938ef7561f7f45e4ee56667ced23ac0de3e](https://github.com/ddd99-debug/single-far-field-root/commit/20e5e938ef7561f7f45e4ee56667ced23ac0de3e) | 68 | PASS |
| FIRST_CHECKPOINT | [7d87d13efe8bf638c7f45a496f2ed961fb401733](https://github.com/ddd99-debug/single-far-field-root/commit/7d87d13efe8bf638c7f45a496f2ed961fb401733) | 164 | PASS |
| SECOND_CHECKPOINT | [579d620187a6bb069f051af36a27a0635de43b0e](https://github.com/ddd99-debug/single-far-field-root/commit/579d620187a6bb069f051af36a27a0635de43b0e) | 137 | PASS |
| MATH_FINAL | [c58691fdc77d899f06bf4c2dc19214b37fb47d9a](https://github.com/ddd99-debug/single-far-field-root/commit/c58691fdc77d899f06bf4c2dc19214b37fb47d9a) | 74 | PASS |
| STOP_ARCHIVE | [7410401552d59166bb849aaae0704bd589a1296c](https://github.com/ddd99-debug/single-far-field-root/commit/7410401552d59166bb849aaae0704bd589a1296c) | 33 | PASS |

每次提交先检查仅R010路径、空的既有暂存区、index与原文件字节相等；并对本轮入口的22,345个R001–R009/recovery文件核对无增删改。入口已有recovery/checker/results/review_read.py缺失未被恢复或提交。精确isolation/index/push回执分别保留。其他项目/工作区/服务没有被当作发布或停止目标。

原任务MANIFEST.json仍是固定输入原件；交付清单是delivery/FINAL_DOCUMENT_BINDING.json及各提交CONTENT_MANIFEST，均说明排除自身。raw本地模型私有推理不在公开导出内；可见提示词、派发、工具/完成输出和完整数学文件单独保存。

回读发生在提交之后，无法把某提交的最终回读递归写入该提交自身。本表与前次回读将在随后RECEIPT_SEAL增量归档；该末次归档的真实远端回读保存在本地delivery/RECEIPT_SEAL_REMOTE_READBACK.json，并在最终交付中报告，不预造未来成功。
