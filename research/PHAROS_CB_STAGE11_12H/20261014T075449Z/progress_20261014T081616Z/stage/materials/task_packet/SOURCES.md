# 固定输入、证据状态与读取分工

仓库 ddd99-debug/single-far-field-root。数学基线9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4；准备任务的父提交为回读头1e6684ca2c1244bc2244e733ced5146253d9ab1f，其tree为17905c5683870b1ce1ea18506479bdd7682870eb。新任务只加独立目录，不改旧正文。

## 1. 第十阶段权威对象

统一目录：research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/
统一固定ref：9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4。

- [完整陈述](https://github.com/ddd99-debug/single-far-field-root/blob/9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/stage/delivery/STATEMENT.md)，blob b1d46db1d8df0643dbef0f5703438fe96bd6c945；SHA256 caf68b6de4c5ca541bfb8e3c2eb79c6a5e295733eba71a0c552c4bc9af4caf6e。
- [完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/stage/delivery/PROOF.md)，blob 26201a08ac4855887795e8555c85e5d0c92120ab；SHA256 5b59a61b3676766475281beb86d7295cc6b81fadf47dcd5a679f344d0a8099a7。
- [实际接受绑定](https://github.com/ddd99-debug/single-far-field-root/blob/9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/stage/delivery/ACCEPTANCE_BINDING.json)，blob af62efb989cbceafba5b897360058456c5bf53c7。
- [依赖](https://github.com/ddd99-debug/single-far-field-root/blob/9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/stage/delivery/DEPENDENCIES.md)，blob 098958b7bf29d6e25c5b7cb2d2825d1328e1ab78。
- [独立实现与主线程比较](https://github.com/ddd99-debug/single-far-field-root/blob/9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/stage/comparison/WHOLE_COMPARISON.md)，blob 404deb94344536064fbc2da1a8f082b8192492e6。
- [全版本索引](https://github.com/ddd99-debug/single-far-field-root/blob/9d40015c49b859cbdb33f5ec68ba5f7fd760a7b4/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T135921Z/FULL_STAGE_OBJECT_INDEX.json)。只用于定位实际所需对象，不要求整包重读。
- [第十阶段回读](https://github.com/ddd99-debug/single-far-field-root/blob/1e6684ca2c1244bc2244e733ced5146253d9ab1f/research/PHAROS_CB_STAGE10_SECOND_OBSTRUCTION/20261013T122957Z_progress_20261013T155640Z/REMOTE_READBACK.json)。是原归档回执，不是本次重新下载全包的宣称。

上述S/P、接受绑定、依赖及比较记录在本次编制中完整分段读取。原生接受ID49bf9327e2f93d1d，唯一直接前件5c672a0e2a039ba2；记录31项原事实未改、图数32。接受S/P仅各去掉一个末尾LF，源记忆标签仍unverified。实际本地执行须按native回读确认真实后继，不凭旧标签去重失败。
接受是模型文本审查，不是Lean或人工专家终审。本次没有重跑独立脚本、重审完整验证日志或重新哈希163个终场文件，没有现场查看停止进程。

## 2. A线的直接旧基础

- [第九阶段完整接受事实5c672a0e2a039ba2](https://github.com/ddd99-debug/single-far-field-root/blob/be50ddd189ac41676dc58e61db56c2d415993ada/research/PHAROS_CB_STAGE09_B2_CLOSURE/20261013T065420Z_progress_20261013T081002Z/stage/author/ACCEPTED_FACT.md)。用于全部偶数第一障碍、完整强迫解、真实相位有限阶入口。已由49bf按准确范围继承，不重复验收。
- [实际壁源有限阶事实2c98210dc59fde04](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/max2/round35/PROOF.md)。单障碍有限阶/两相位工具，不是独立双壁排除。
- [B2旧双退化首公式](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/B2/continuation03/FIRST_FORMULA.md)。历史作者稿，已由新接受对象支付的部分直接引用新事实；不把剩余首公式当完整后继。

MATH_TARGETS §2的有限起始阶推论是本次整理，尚未单独接受；§3的下一常数响应/秩闭合是待核目标，不是已完成新定理。

## 3. 一般X与N的导航及候选

- [历史FOUNDATIONS](https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/FOUNDATIONS.md)，blob 5121b020d95a103b20a5385c062b3ad5499a486f。本次读取其承重地图；它是读证综合而非新接受事实。用其同目录catalog/history/SOURCES.json定位C044、C055、C029/C043/C054、C076/C084和C096的准确版本。
- [历史阅读覆盖](https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/COVERAGE.md)。不把目录索引当已重审所有原证明。
- [B1曲线第三角完整候选](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/B1/continuation03/PROOF.md)。AUTHOR_UNVERIFIED，不因新5c/49bf而升级；正则/奇点及漂移阈值按自身完整假设使用。
- [N37完整相位分离候选](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/max/round37/PROOF.md)。AUTHOR_UNVERIFIED，辅助正距离不是原联合源残差。
- [Rethlas A1准确原源相容接口](https://github.com/ddd99-debug/single-far-field-root/blob/951a1ddf61c636f3f07cbeea3ba279670844c6c9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_134/RH_CB_UNIQUENESS_MAX_TO_1PCT/20261013T041641Z/publication/archives/stop_001/files/math/roles/A1/DERIVATION_003_EXACT_GERM_CRITERION.md)，blob 47adb7c2060a3ac666c8280a646dba779de707a2。本次全文读取；AUTHOR_UNVERIFIED。N线实际使用时在整稿中自含核对Green法向与全材料相容，或按需通过正规验收，不直接记为已接受。
- [Rethlas I共振法向与原源范围](https://github.com/ddd99-debug/single-far-field-root/blob/951a1ddf61c636f3f07cbeea3ba279670844c6c9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_134/RH_CB_UNIQUENESS_MAX_TO_1PCT/20261013T041641Z/publication/archives/stop_001/files/math/roles/I/DERIVATION_003_RESONANT_CONORMAL_AND_SOURCE_RANGE.md)。AUTHOR_UNVERIFIED；与A1同一固定来源，不是另一次独立验证。

本次未重新遍读所有B1/N37/Rethlas支线。它们按过去比较评估作为候选导航；各作者选定使用后必须核对完整承重证明和后继状态。不得跨宿主项目目录搜索，ops将必要固定材料导入本项目的合法materials中。

## 4. Pharos运行参考

本次读取官方当前文件：
- [docs/operations.md](https://github.com/frenzymath/Pharos/blob/main/docs/operations.md)，blob 41392f13730161b3db77ffa9a59c3b09fecdbf88；全文。
- [agents/contracts/main_agent.md](https://github.com/frenzymath/Pharos/blob/main/agents/contracts/main_agent.md)，blob 6df43d07f026ced1fa5fcd7a1669732f4cd4caf5；前170行：持续Goal、角色边界、官方helper入口和定时策略。

本机版本及可用工具优先。helpers通过已支持的pharos sub/受控worker入口启动，不用不可见的裸子代理；ops处理部署和停止，main处理数学。任务本身不是计时器，十二小时必须另有真实本地硬停。持续Goal不因一条回复完结；clock/计时机制按本机支持使用，不伪造工具。
当前阶段的六actor、十二小时时限和不自动续开覆盖文档默认长期行为，但不越过角色权限、账户限制或宿主安全范围。
