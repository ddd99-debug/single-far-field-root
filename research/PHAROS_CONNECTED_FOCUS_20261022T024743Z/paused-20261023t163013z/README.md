# Pharos 全部公开研究成果快照

本次按用户指令先暂停全部研究，再生成快照。暂停确认：2026-10-24T00:34:40.520263+08:00。

- [全部任务暂停执行回执](ALL_PHAROS_PAUSED.json)

保存二维、三维两项目的已接受证明、完整审核、候选与失败记录、工人结果、路线、历史来源、公开日志及计算附件。原题仍为 CHECKPOINT，归档不改变任何数学结论或审核身份。

- [三维成果入口](browse/3d/README.md)
- [二维成果入口](browse/2d/README.md)
- [完整逐文件清单 MANIFEST.json](MANIFEST.json)
- [快照统计](BROWSE_STATS.json)
- [全部上传文件 SHA-256](CHECKSUMS.sha256)

各项目入口包含已接受事实、审核终态表、main 报告、工人报告、候选证明包及全部公开文件的分页目录。未变化文件引用同一归档内先前快照的固定路径；当前 MANIFEST.json 已给出完整逻辑视图，无需自行合并列表。

小型文本直接浏览；大型日志、参考来源与二进制文件按内容哈希无损 gzip 保存。恢复并逐文件核对哈希：

    python restore.py <repository-root> <this-MANIFEST.json> <new-destination>

原始凭据、私有 actor homes/local memory、进程锁和可重建缓存保留在本机。公开缓存或日志中若有凭据形态内容，仅上传副本脱敏，清单记录原始和脱敏哈希。没有删除本机研究资料。本次在两个项目和全部所属进程停止后生成；逐文件稳定性、完整恢复及远端提交另有校验回执。
