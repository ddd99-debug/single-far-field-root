# R013 MAIN004 实际读取与字节账本

2026-10-20。本账本仅登记本次 MAIN004 的真实读取和旧读复用。所有路径均相对当前 isolated cwd；manifest 的外部 source 字符串没有被访问。SHA256 是当前本地原字节，不是数学接受、远端回读或私有配置证明。

## 本次完整读取

R1 的五份指定 Markdown 全文均已读取。R2 的完整重建首次 raw 输出在 §5.1 截去约 273 tokens；随后明确补读原文件 lines 201–381，覆盖缺失段及前后文。两次显示的并集为全文件，故记 FULL_READ；不是把截断当全文。其余 R2 四份全文读取。C003 全文以三段不截断输出读完。正文中的复核公式据完整显示重新计算。

| 本地路径 | 本次范围 | bytes | SHA256 | 实际用途 |
|---|---|---:|---|---|
| input/inbox/R1_001/FULL_RECONSTRUCTION_001.md | FULL_READ | 37795 | b305188bdd376c4b2a9b507b8a17ca04145b019f17f1e70f42f9a4ee0159bf6c | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R1_001/FIRST_REPORT_001.md | FULL_READ | 13043 | 4ff3f50113d42a8edb1e2cdf435e427f4b1f06341272d7e3bfc4b04cd39d5681 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R1_001/REVIEW_SCOPE_001.md | FULL_READ | 6310 | f72f0ac96604c7d6445480f31a70a1013b0b4f8d08d42b43a9befe6bba029571 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R1_001/READ_LEDGER_001.md | FULL_READ | 5793 | 6b45e3fa73203405184e5d785dced44ab5d90068b8c64d747295a4720fcbee10 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R1_001/RESULT_001.md | FULL_READ | 3410 | e368b96e49522b98a051f31d7d785dde1d2a7e20d82dae3faf14dc437fb73103 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R2_001/FULL_RECONSTRUCTION_001.md | FULL_READ | 41088 | 85f87bdbcd03dc575e052ea54c3281aed2f1a0ed45a928f60c2ace92e1c54f0d | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R2_001/FIRST_REPORT_001.md | FULL_READ | 12255 | 15d01c6fa4883f9848f45ddf00f022ab22974d6c971bfdea3707bad997a21578 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R2_001/REVIEW_SCOPE_001.md | FULL_READ | 6710 | af6b28b98eb2fef5596d0338aea734b538c2f59560bb858c96c0c01ec20ae21c | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R2_001/READ_LEDGER_001.md | FULL_READ | 5537 | 70e170d85772eaa5103c7fff9b63542093347c5b05a6826db13754610db7b9e5 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/R2_001/RESULT_001.md | FULL_READ | 3526 | a632b7b821bab908c1948803a1fb1bdcc033f87c282e4e71aaca245a55cab7a5 | 本次完整阅读；精确 MAIN002 §§2–7 及另列 §9 的重建、范围、首报时间和依赖读取核对 |
| input/inbox/C_003/CROSS_CHALLENGE_003.md | FULL_READ lines 1–701 | 41553 | cd1cbeca67e70014562e990929c3ad7f610a29cc7464f8de26a2bfeec35d8444 | 分三段 1–280、281–526、527–701；原列源式、全核规范、储能连接、最大填充与非主导去留挑战 |
| input/inbox/C_003/FIRST_REPORT_003.md | FULL_READ | 3366 | cdba9cca24886a25a41f21971344f0aaf6ba3b9657b926355fb085fb2510dd1f | 初报与后写作者证明身份区分 |
| input/inbox/C_003/RESULT_003.md | FULL_READ | 2976 | cbb6703c60cbf00c581190013cadf40d470e0d615948a82b48da56ea6f00bcee | 准确结论和非主导建议；不替代证明 |
| input/inbox/C_003/READ_LEDGER_003.md | FULL_READ | 7681 | 28fb8f42ac7ff4b2b94fccb2008799df8edc50db2fdead418175fba25da4eb10 | B/MAIN 全读与 A 仅§10读取范围；新证明未获独立接受 |
| input/inbox/C_003/STATE_DELTA_003.json | FULL_READ | 6701 | f5e479341f9f396861f1d7378f3886dd2eebcc907163b395e0403b8f3974399b | 无单列 REVIEW_SCOPE 文件；结合正文/结果核对逐项作用域及身份 |
| input/coordinator/COORDINATOR_ORIGINAL_COLUMN_LOOP_TEST_007.md | FULL_READ | 6610 | 48418a19b457b4181cdf9358b08bcc5a72a2a2e5f12095400a6b1c3ca05dc23f | 全模原圆盘、平移、定向面积、实际源；本次独立计算，不继承审查 |
| results/R013_MAIN/PERSONAL_CONFLUENCE_002.md | FULL_REREAD | 28659 | 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56 | 重新核对冻结定理完整正文、旧依赖及条件§9 |
| results/R013_MAIN/PERSONAL_CONFLUENCE_003.md | FULL_REREAD | 22657 | 18b4965818b5faaf9da5e1a4edf87c6b801a275128dbe36e65a46465b654d05b | 相对能量/原列/规范/填充的已执行失败；历史 PENDING 原样保留 |
| data/cb2d/CB2D-R001-20261016.md | FULL_REREAD | 3827 | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 | 原题全量词、规范、弱空间、禁止替代 |
| data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md | FULL_REREAD | 6134 | d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e | 加权频率、移心比较及三维调和 lift 仅用于二维 BO |
| data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md | FULL_REREAD | 8850 | 408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3 | 切向禁入与可达传播；历史缺件文字不冒充当前缺口，其他范围不升级 |
| input/RUN_CLOCK.json | FULL_READ metadata | 458 | 09cb8aa46a99c60c9a39b5c456e47f4629b10f729569acd6b1d59ccefd3920b2 | 原时窗不变，不据新读取设T0 |
| input/PROJECT_BINDING.json | FULL_READ metadata | 749 | 8deb27d9c83ce59461dad4ddb4def8238bb1d1f46cc273116af09976eb548a24 | 同一 main/problem/activation，仅本地绑定，无 Goal 查询 |
## 冻结包的元数据检查（不等于其所有附带旧文件均读作证明）

三个 manifest 全条目在本 cwd 逐项校验，共 43 文件；全部 bytes 与 SHA256 匹配。R1/R2 四个用户指定首报/重建 hash 另行显式核对，全部匹配。冻结时间仅逐字记录包中字段，未回填本次读取或数学接受时间。

| Manifest | 当前 SHA256 | 条目数 | 原 at_utc 字段 |
|---|---|---:|---|
| input/inbox/R1_001/FROZEN_MANIFEST.json | a937e0e9722b94a46c620f1748bfbcaa1b6e7c63eaf365c2b914885e78f7b860 | 6 | 10/20/2026 17:20:33 |
| input/inbox/R2_001/FROZEN_MANIFEST.json | 8eac2416f42cc9f95f12de4097410032b682c12ba2c8571c594096e29dcb86f3 | 6 | 10/20/2026 17:19:36 |
| input/inbox/C_003/FROZEN_MANIFEST.json | 9f7cf688460ae6fb80f9fb4678168dd2defd41886a6b11d124e5c978fd576251 | 31 | 10/20/2026 17:29:28 |
C 包带入的额外 001/002 文件及脚本仅做 manifest 字节验证，不记为本次新证明阅读，也未执行其可能写收据的脚本。C003 无独立 SCOPE 文件；其正文、首报、RESULT 和 STATE_DELTA 的准确范围已全文核对。

## 旧全读的准确复用

以下仅当前 hash 核对，依原真实账本复用列明条款；没有将读取其他作者报告说成 fresh review。MAIN002/003 及 BO/EXPOSED 本次已实际重读，列在上表而不在这里假称仅复用。

| 本地路径 | 当前 SHA256 | 原读证／使用边界 |
|---|---|---|
| input/inbox/A_002/PERSONAL_DERIVATION_002.md | ede94ceea926ddbadd9005b789aeeac74c6123419857023141ea5acccf0df834 | MAIN003 全文读；最大面积填充准确原式 |
| input/inbox/B_002/PERSONAL_DERIVATION_002.md | 010d1643d97f72c323d33af2bef11ea7b7838085ff42a0a856fb4392cb2dd9aa | MAIN003 全文读；原列路径、完整盘级数及全核规范；本次还从 C003 完整重算 |
| input/inbox/C_002/CROSS_CHALLENGE_002.md | 0d33cd28474f75fb0dd3bca44511e018e7fd2dd9850597ab5424bf9e3509db5c | MAIN003 全文读；仅既有参与角色范围，不替代两 fresh reviewers |
| data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md | 42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a | MAIN001 与 MAIN003 全文读；完整源和辐射常数，不扩到无关 Gram |
| data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md | f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5 | 先前完整读取；源和历史依赖勘误 |
| data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md | a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990 | MAIN003 首次完整读取；实际全单元/H1零延拓/隐藏流体按颜色 |
| results/R013_MAIN/READ_LEDGER_002.md | f497f3e27d16ce2f0970a60cef8d7dca2bc76cc7233654d7878e495a776def18 | 前一阶段读取证据，身份核对，不假报本次重读全部正文 |
| results/R013_MAIN/READ_LEDGER_003.md | a1517138d16fc6c26efa42d16c6c5567604f26ff9d5b2b149f4bf8c31fcd0e44 | 前一阶段读取证据，身份核对 |
| AGENTS.md | 5e099f47c972b9f36e36ea5e65d5dda96092730f8f5c861931ce42771520e043 | 当前用户消息提供完整文本；沿用原文件既有读取，本次文件仅核字节 |
## 当前未读／未做与复现边界

不读取任何 cwd 外路径、私有 reasoning 或 protected payload；未导入新外部定理、未重搜文献。未调用 memory/search 或直接写存储；固定文件复原不是 native memory 成功。未检查 live Git/Goal/服务，未改变原激活与时钟。两份 fresh reviewers 的独立派发条件按实际可见任务与报告记录，不声称另行访问其私有上下文。

本次读完并裁决的证明对象是固定 MAIN002；R1/R2 更详细的已付局部步骤不计为额外独立接受的新定理。C003 与 coordinator007 新论证只在本次主控作者级重新计算；它们不继承两份范围审查。

写入本 ledger 前，001/002/003 原 checksum 共 15 个产物再次逐项匹配，MAIN002/003 的指定 hash 保持不变。最终 CHECKSUMS_004.sha256 绑定本次五个正文/元数据文件，不哈希自身。没有数值实验或可执行数值证明，校验仅证明文件身份。