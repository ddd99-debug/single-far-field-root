# C013 当前验证入口

TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_GOAL = UNRESOLVED

下表区分数学判词与最后接受，范围和实际版本以 [C013 详细索引](continuation_013/VERIFICATION_INDEX.md) 为准。证据截点：2026-09-09 12:39:04 UTC。

| ID | 完整检查的明确范围 | 实际状态 |
|---|---|---|
| M74 | 双障碍的赤道正阶 D′ 核；有限测度核零，每个 δ_d 区分该对。 | correct／0／0，已接受。 |
| M75 | 一个双分量物理障碍的节点环与周期区域；粗糙完整零迹差异区的必要条件。 | correct／0／0，已接受。 |
| M76 v1 | 一般 v 的两个归一化错误。 | **wrong／2／0，拒绝保留。** |
| M76 v2 | 修复后完整能量反检验；测试波没有完整有界零壁面。 | correct／0／0，仅 v2 接受。 |
| M77 | 分离、光滑、连通、旋转零室的谱约束与实形变范围；仅投影 V。 | correct／0／0，已接受。 |
| M78 | 固定辅助基点完整二阶 load、共振、无限光滑范围和 mode 200 界。 | correct／0／0，已接受；63＋37 条清单匹配。 |
| M79 | 规范实际 Wβ 的全方位角齐次分类、全 β 二阶范围等价及固定 U0 的 η 球族。 | correct／0／0，已接受；107＋74 条匹配。 |
| M80 | 任意有限阶分布 T1–T4：one-way、正法向平面、有限 jet／代价、完整壁面归约。 | correct／0／0，已接受；native 清单 26，准备清单 140 匹配。 |
| M81 | QG／PC／VF／SJ／SW／PB／SA 七组：精确图类、全谱例、球面片、物理桥梁和多项式类。 | correct／0／0，已接受；78＋17 条匹配。 |
| M82 | 精确 ω_Y² 湮灭类的鞍形全分类、非测度大圆例及仿射 entire 全壁面排除。 | correct／0／0，已接受；原 41 匹配＋1 日志差异，嵌套 13 匹配。 |
| M83 | 全空间实解析 Helmholtz 波的精确 ∂e³ 湮灭类，无非空有界完整零壁面；边界不要求光滑或连通。 | correct／0／0，已接受；最终 19 当前匹配，旧 17 按历史映射回收。 |




M79 每个 β 的可解性等价于 β=0，不是只允许 β=0；η 族只在固定 η 内同数据。M80 的局部图和有限 jet 不给出完整壁面；其成本实际用幂多项式而非 Chebyshev 定理。M81 QG 必须定号，PC 为全谱非紧零面，VF 须精确湮灭式，PB 只排除非空物理障碍的直接 entire 认同，SA 有限秩不外推任意次数。M83 不覆盖更高方向次数。

Potthast 宽泛 C1 算子范数断言的限制、M80 额外末尾 LF 及原叙述更正、M81 原 seal 的真实 exit 1 与后续独立导出、M82 原清单差异均保留。正确判词、字节一致和原题完成是不同证据层次。

B 暂停；无新 Lean 编译或公理审计。可见 gpt-6-astra／ultra，实际 backend UNVERIFIED；用户手动 reset，controller 兑换 0 次。历史索引冻结，前一滚动版本见 [基线备份](continuation_013/baseline_controller/VERIFICATION_INDEX.md)。

最终提交与 CI 以[同一 Issue 集中评论的实际回读](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5585525216)为准。


发布格式补充：首次未推送提交因 13 个文本大小超限被原 policy 拒绝；12 个原 JSON 改用可逐字节恢复的公开描述符和文本片，根 SHA 清单分页。原证明与证书字节、26 份来源绑定和旧基线保持；恢复方法与物理／逻辑哈希区别见[发布格式记录](continuation_013/runtime/PUBLICATION_FORMAT.md)。这项工程修复不新增数学判词，最终 policy 和远端状态以实际回读为准。
