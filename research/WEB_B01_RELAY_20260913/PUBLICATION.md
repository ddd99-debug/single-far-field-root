# WEB-B01 本批发布范围 — R018 与 R017 原字节补传

OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
BATCH_INPUT_HEAD = 14a6f1dacc70c8e96cc5f12143c38cfeb50be992
DEPENDENCY_ARCHIVE_COMPLETE = false

本批目标树新增 R018/v001 的10个不可变核心文件，并将 R017/v001 的10个原核心文件原字节补传。R017程序没有重跑；旧HANDOFF中的NOT_PUBLISHED是历史，不能用来替代当前提交/回读状态。根LATEST指向本树实际挂载的R018正文与配套代码/raw。

R017版本树：92c87e847bc791235d9ab64884e9aaa2c3a55b22。
R018版本树：8b0617feefee4806d6c3cd2b538d8419e1ba5b69。

仅创建blob、tree或未挂分支的commit不算发布成功；实际成功必须以分支更新及固定提交回读确认。最后核验数学提交另记录于PR正文及本会话PUBLICATION_READBACK，不在本文件写入包含自身的commit SHA。

R011核心此前已补传；R015两版及既定活跃选择不改。R003–R007完整旧链仍未全部进入远端。R018直接使用的历史C039/ATTACK及C038/B在固定SOURCE_HEAD可读；只按本轮承重需要保留来源，不重建旧raw。

CURRENT_CHECKSUMS.sha256只绑定本批20个核心文件及5个WEB根入口。旧PUBLISHED_CHECKSUMS.sha256仍是098ffecc快照，不能用它校验已经更新的根入口。全部数学保持AUTHOR_CHECKED_CANDIDATE，无非作者审查、无RH、无正式状态晋升。
