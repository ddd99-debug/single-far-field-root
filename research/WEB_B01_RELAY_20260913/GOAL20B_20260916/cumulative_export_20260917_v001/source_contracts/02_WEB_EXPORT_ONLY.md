# 网页研究的固定交付约定：研究与大文件发布分离

保留原数学目标、当前有效证明及20轮研究预算；不恢复RH，不更换数学路线。

今后默认：网页会话负责研究和导出，本地唯一发布者负责文件批量 push，协调聊天框读取 GitHub。不要再把逐文件内联上传当成大批量证书的可靠通道。

## 交付频率
- 每个研究回复保存本轮实际文件。
- 成型结果，以及第5/10/15/20轮，导出一个**增量ZIP**，供用户下载给本地发布者。
- 不递归装入全部旧ZIP；依赖旧版本用明确仓库路径、固定提交和文件哈希引用。
- 若某项必需证据此前尚未入库，应包含其原字节，不以摘要代替。
- 不启动浏览器自动下载、后台 watcher 或新的服务；本地转存由用户或既有授权流程执行。

## 增量包格式（与本次 local_publish.py 相匹配）
ZIP根放 `PUBLISH_MANIFEST.json`，其他文件按最终仓库路径存放：

```json
{
  "format": "WEB_GIT_PAYLOAD_V1",
  "repository": "ddd99-debug/single-far-field-root",
  "branch": "author/web-b01-relay-20260913",
  "batch_id": "GOAL20B-checkpoint05-v001",
  "files": [
    {"path": "research/WEB_B01_RELAY_20260913/某个新版本/RESULT.md", "bytes": 1234, "sha256": "实际计算的64位小写SHA256"}
  ]
}
```
以上数字和hash是格式说明，实际包必须实际计算。清单应恰好覆盖所有非目录成员，唯独不列清单自身。
所有版本化证明/证书不可覆盖。必要时新建明确v002。
允许更新的WEB根入口仅为：LATEST.json、HANDOFF.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、CURRENT_CHECKSUMS.sha256、PUBLICATION.md；本地发布必须显式传 --allow-index-updates。
不带任何本机凭据、Cookie、token、.env、模型运行控制面、缓存和无关文件。单文件不得达到100MiB；超限时准确报告，不偷偷拆分来绕过服务器策略。

## 状态
导出成功不等于远端发布。未取得本地实际回读收据前，记录 `EXPORT_READY / PUBLISH_PENDING`，不要自填PUBLISHED。
本地导入的不可变清单和回读位置在：
`research/WEB_B01_RELAY_20260913/TRANSPORT_PUBLICATIONS/<batch_id>/`。
本地发布返回data_commit和回读收据后，才将相应交付范围标为已发布。
`LATEST.json`不要指向还不存在的证明；文档内历史NOT_PUBLISHED保留，不为迁移而改写原证据。
发布待办与数学缺口分开。正常连续研究不每轮重新搜索上传接口；真有输入或保存风险时报告NEEDS_USER，不假称后台工作。
