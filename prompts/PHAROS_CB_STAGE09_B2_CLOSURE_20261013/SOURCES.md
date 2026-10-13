# 固定输入与实际读取分工

## A. 本轮数学基线

仓库：ddd99-debug/single-far-field-root。
数学基线提交：a04bac7f1089b04db26615b25d0355a0743fa2b5。
基线树：b87560fae02e82b15d89491418a15b2c0cb78d83。
本任务发布在其独立后继分支；不改变已有分支、canonical、PR91 或旧正文。

基线目录 P：
`research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/`
下面以 P/ 表示这个完整目录，不是新的可猜测路径。

1. **唯一主作者稿，必须完整读取**：P/results/B2/continuation02/PROOF.md。
   Git blob：a6a2a63617c82a462483bc068c7106dfd3e2db0b。
   状态 AUTHOR/UNVERIFIED。陈述在 §1，完整代数在 §§2–5，原场消费者在 §6，
   范围/旧例核对在 §7，已发现势项遗漏及修正记录在 §8。
   [完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/B2/continuation02/PROOF.md)

2. **作者依赖与计算来源**：P/results/B2/continuation02/SOURCE_LEDGER.md。
   Git blob：ce30961b7e40a4f1af1cf7516b8c0d9e9efd796e。
   计算文件沿该 ledger 和 FULL_STAGE_OBJECT_INDEX 的真实映射恢复，不拼接猜 SHA。
   [来源账本](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/B2/continuation02/SOURCE_LEDGER.md)

3. **实际原场有限阶工具**：P/results/max2/round35/STATEMENT.md 与 PROOF.md。
   对应原生接受事实 2c98210dc59fde04。使用其准确有限阶/单侧 jet/原实相位入口，
   不把单障碍源性质当作双壁矛盾。
   [陈述](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/max2/round35/STATEMENT.md)
   [证明](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/max2/round35/PROOF.md)
   [归档绑定](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/control/MAIN_BINDING_2C98.json)
   本地执行仍须回读原生实际 S/P，不把这份绑定报告冒充新的独立核验。

4. **旧正交领先运输**：原生事实 e134fee5ad2d6fa8；实际 fact_get 为接受身份入口。
   历史证明备用固定路径：
   [e134 证明](https://github.com/ddd99-debug/single-far-field-root/blob/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/e134fee5ad2d6fa8/PROOF.md)
   保留历史标题，核对原生接受 S/P 的对应，不凭标题判断当前身份。

5. **全版本定位**：
   [阶段八全部对象映射](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/FULL_STAGE_OBJECT_INDEX.json)
   不要求全量复制/全文重读。仅恢复实际承重依赖和计算。

6. **尚未完成、不得作前提**：
   [B2 双退化首公式](https://github.com/ddd99-debug/single-far-field-root/blob/a04bac7f1089b04db26615b25d0355a0743fa2b5/research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/results/B2/continuation03/FIRST_FORMULA.md)
   此稿保留 periodic particular 与齐次常数，不是下一整行证明。
   P/results/max2/round36 的陈述也不当作完整证明或接受事实。

## B. 上轮比较评估的派工结论

本轮优先 B2：它已具有“实际至少两起始阶、非退化几何至多一”的消费者。
N37 的辅助相位正距离不是 Rethlas 的原物理源残差；相位圈 Fourier 衰减不是
方向球入射分布正则性；入口限制单射不是辐射单射；完整费用下界不是相反上界。
这些防错原则保留，但对应 N/源预算/图/复延拓路线不重新派工。

## C. Pharos 运行接口，非数学前提

任务编制时从官方仓库读取了以下正文；实际安装版本优先，先看本机帮助与作用域：
- README.md，Git blob f0c9b609278c1c74fb4fa6f82f6e30be8ac183e5。
- docs/operations.md，Git blob 41392f13730161b3db77ffa9a59c3b09fecdbf88。
- docs/cli-and-tools.md，Git blob 2209247e3706e970196c268fa5502b672ae45af8。
[官方运行说明](https://github.com/frenzymath/Pharos/blob/main/docs/operations.md)
[官方工具说明](https://github.com/frenzymath/Pharos/blob/main/docs/cli-and-tools.md)

ops 负责生命周期，main 负责数学；普通 chat 不自动成为研究指令。
验收由 fact_submit 实际接受后写入事实图；这是模型审查，不是形式化证明证书。
pharos stop 只停 workers，全停还须处理本项目 main/helpers/verifier/服务及自动重启。
不使用文档默认的“长期开启”行为覆盖 TASK 的本轮单次硬截止。
