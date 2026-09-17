# GOAL20B 累计归档交接（仅导出，不是新研究轮）

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_STATUS=CLOSED_BY_USER_EXPORT_ONLY
PUBLISH_STATUS=PUBLISH_PENDING
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
LOCAL_RH_ACTION=NONE

用户要求整理第1—20轮。当前可读取并通过字节核验的原增量为第1—14、16—19轮，共18轮。第15及第20轮原件未找到，不能称20轮全量齐备。本次未开始新研究、未运行数学程序、未直接写GitHub，也不算第20轮研究。

最新可读取原研究入口（仍为第19轮）：
- `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/RESULT.md`
- `research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/HANDOFF.md`

以上原件及其数学状态保持字节不变；不要将本次归档报告视为新的数学结论。当前来源记录原终端未解决。

逐轮完整文件表：`research/WEB_B01_RELAY_20260913/GOAL20B_20260916/cumulative_export_20260917_v001/ROUND_COVERAGE.json` / `ROUND_FILE_MAP.csv`。
缺失清单：`research/WEB_B01_RELAY_20260913/GOAL20B_20260916/cumulative_export_20260917_v001/MISSING_ORIGINALS.json`。
旧依赖：`research/WEB_B01_RELAY_20260913/GOAL20B_20260916/cumulative_export_20260917_v001/FIXED_OLD_DEPENDENCIES.json`，固定提交+原路径+原SHA-256。旧ZIP不递归打入本包。
各轮原始六入口与原发布清单按原字节保存在`research/WEB_B01_RELAY_20260913/GOAL20B_20260916/cumulative_export_20260917_v001/source_packages/`。当前根入口只是此次归档元数据，不改写旧版本。

导出完成不等于发布。仅本地唯一发布者使用既有上传器处理；需要更改六个根入口时沿用既有显式`--allow-index-updates`授权方式，不在网页push。
