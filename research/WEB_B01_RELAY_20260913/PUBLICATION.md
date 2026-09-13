# WEB-B01 发布范围与缺失材料

PUBLISH_STATUS = PARTIALLY_PUBLISHED
OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94

初始提交 f32759972099bf385e121a6ef3d8b4c35b295c20 已发布并回读原字节 R001/v001、R002/v001 的完整 RESULT.md，以及准确的部分发布入口。历史正文中的 NOT_PUBLISHED 是原创建状态，不回写旧稿。

本次增量加入 R008/v001 完整可读证明、check_same_width.py、extract_input.py、INPUT_BOUNDS.json、check_identities.py、identities.txt、run2/certificate.json、checks_final.txt、REPLAY.json。其新算术可仅使用标准库和所附输入快照重放。快照的六个系数范数与Q区间来自旧R007候选，并不是对这些输入的重新认证。

完整旧R001–R007归档有177文件；其中仅上述两个旧证明已按原路径入库，其他175个原包路径尚未作为原字节文件全部传入。尤其旧R003–R007完整证明、所有旧生成代码和完整raw输出仍不能从本远端快照重放。不要用新输入快照、一个哈希或摘要代替缺失承重证据。

完整原包 WEB_B01_RELAY_20260913_R007.zip 在原会话保留，2946232字节，SHA-256 26c38d63fb0a8c10002c9ecbe04d995a2715ec3eb507d565a7aaf34779c4b3db。后续完整R008本地ZIP保留全部原版本，不重算旧成果。

当前Git写接口只接收显式文本，没有本地文件上传参数。已有git的无凭据直连尝试因DNS失败。没有安装CLI、提取凭据或改权限。一次R007长文本传送未通过原blob核对，未挂入分支；写能力存在但完整大证据传输没有完成。这不是服务端拒绝全部写入。

归档仅是待审 WEB_CHAT_RESEARCH；Rethlas/Horizon/Lean/独立审查本次未运行，正式数学状态未改。若非RH归档需要额外仓库策略批准，由根协调者在此Draft PR处理；本会话不修改检查、规则、control或PR91，不自行合并。PUBLISHED_CHECKSUMS.sha256只覆盖实际发布子集，完整本地CHECKSUMS.sha256覆盖完整本地包，两者不可混同。
