# C020：实际非线性双墙族与全局入射缺口

Terminal verdict: CHECKPOINT.

原始固定 k、固定 d、同一系数一平面波、三维 C∞ 声软障碍物完整类别的问题仍为 **UNRESOLVED**。本次没有完整唯一性证明、精确物理反例或已接受的一般物理缺口闭合。以下汇总 Astra/ultra 原生作者与 fresh verifier 的明确作用域；外层只作证据绑定与发布，不作最终数学接受。

## 实际新增论证

给定完整相容第一场 W，[S/P](native_phase_005/P.md) 以六个实二次外墙控制和精确 Dirichlet Schur 矩阵构造实际非线性双墙族：完整双边界零迹、三重特征空间和整个 Eulerian 第一场均被保留。实际外壁法向源给出局部入射 q，内壁源给出出射 s。q 的全局整延拓等价于所有实际源矩的根极限为零：

    limsup_l (||Q_l(t)||/(2l+1)!!)^(1/l) = 0.

这是实际几何上的无限尾条件。其在非零参数处尚未证明。req1 的独立检查明确**假定完整 W，不证明其存在**；canonical W 的承重 F/core 原文见下方不可变依赖。不能把 conditional correct 自动提升为已复核的无条件组合。

[S2/P2](native_phase_005/P2.md) 描述实际整入射系数空间 A_t+iA_t；同一平面波公共场需要至少两个实方向。一个指定的实际平坦非解析外墙补丁排除了该修正族的所有非零解析公共场，故 A_t=0；没有加上场在 C*×Q 全局全纯的额外条件。另有小邻域内平面波端点排除。它们不判定未加补丁的解析族 A_t。

[S3/P3](native_phase_005/P3.md) 给出另一实际解析双零墙反测：外部横向偶极极点、非零出射部分及精确二维实特征空间。正的第三模分裂和对整个特征空间的极点不消除证明，排除所展示固定墙对的非零整入射公共场。极点仍位于这些障碍物外部，故它不是原始物理反例；其静止平坦射流也不是 canonical 非零平面波切向。

实际测试与修正尝试保留在 [ACTUAL_TEST.md](native_phase_005/ACTUAL_TEST.md)、[REPAIR.md](native_phase_005/REPAIR.md)。改变障碍物以包住更多极点属于原题允许的可能性；该特定有限源分解的入射衰减，仍不等于平面波。探索分析不统一标为已验证定理。

## 语义去重与净贡献

当前增量比较由 ultra 作者完成，见 [RESEARCH_MAP.md](comparison_phase006_checkpoint/RESEARCH_MAP.md)。它明确更正冻结 phase005 索引中“ROUND005/C010 未重开”的历史表述：本次返回了解析双零面路线，因此该比较条款适用。

C010/M62 已经反驳“解析局部双墙与整射流蕴含全局入射”的宽泛推断。P3 对整个特征空间的排除及非零出射是不同、较强的作用域；其静止射流则弱于 M62 的非驻定整射流。不能重复计算宽泛排除。ROUND005 已有精确 standing heat-Herglotz 双墙构造，并明确区分谱空间与实际出射形状导数的值域；当前实际源矩专门化没有关闭那条谱到辐射的缺口。

四组既有比较沿用 [C019 的有效索引](../continuation_019/native_phase_004/RESEARCH_MAP.md)：ROUND013/C017、ROUND027/实际联合源片、M46/C016、M70/C017。可选 C015 同数据纤维有限性没有新的物理紧性估计，未另开强制路线。旧 PASS 不作为证明前提。

## 完整请求与实际验证

| 请求 | 实际返回 | 边界 |
|---|---|---|
| req1.json：S.md/P.md | correct，0 errors，0 gaps | 给定完整 W 的实际谱族、源矩充要条件和指定场平坦补丁测试；不复核 W 存在 |
| req2.json：S2.md/P2.md | correct，0 errors，0 gaps | 实际源空间、全特征空间平坦补丁排除和局部平面波端点排除 |
| req3.json：S3.md/P3.md | correct，0 errors，0 gaps | 所示解析墙对、完整二维特征空间和不可消除的实际外部极点 |

精确请求、响应、原文、计算源代码和原始 check.log 均在 `native_phase_005/`。执行绑定在 `execution/phase005/`。真实操作失败保存在 FAIL.md，未导致额外提交或篡改 verdict。计算为精确有理六秩与行列式检查；没有用数值特征值近似作结论。本次没有最终非作者原题审查。

## 承重依赖、形式化与下一动作

完整依赖图在 [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd)，精确绑定在 [DEPENDENCIES.json](DEPENDENCIES.json)。canonical 第一场的完整 F.md、core.py、core.json 已公开在不可变提交 [0783ccb 的 C019/native_phase_004](https://github.com/ddd99-debug/single-far-field-root/tree/0783ccbb89ee2b3ca00cd98485e31361c2eb38ff/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_004)。实际接受组合时必须取得并检查全文，链接和 hash 本身不是证明。

**第一条未证箭头：在保留完整第一场的实际解析六控制族上，证明某个非零参数的全局整入射，或完成有证明的耦合修正。** 同一个系数一平面波端点仍是下游原题义务，且已证明在所述小邻域内不存在。此局部研究箭头不替代原始目标。

phase006 的 ultra 作者正检验实际源矩的全模估计与增大的有限延拓半径，并已提交独立检查；本包只引用该阶段已经完成的语义比较快照，不宣称其未决候选通过。必须区分“每个有限 R 都有一个参数区间”与“同一个非零参数覆盖所有 R”。

RH_MODE=RETHLAS_ONLY。没有新 Horizon/Lean 数学运行、编译或公理审计，形式化范围为 NOT_COVERED。既有版本与角色独立配置见 [RUNTIME_SCOPE.md](RUNTIME_SCOPE.md)。保留 Goal、同一原生会话、作者分支与 PR91；B 未启动或修改，未合并、升级或购买额度。
