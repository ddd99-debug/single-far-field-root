# C013：物理节点、精确曲图与完整零壁面的集中进展

TERMINAL_VERDICT = CHECKPOINT  
ORIGINAL_GOAL = UNRESOLVED

原题固定 k、d、系数一平面波及三维一般光滑声软障碍类别均保持不变，仍无全类唯一性证明或精确同入射同远场反例。本次 checkpoint 完成了以下数学推进；证据截点为 2026-09-09 12:39:04 UTC。

M74 在两个实际解析障碍间给出赤道支撑、精确阶数 200 的 D′ 核，有限测度核为零，每个单平面波都区分该对。M75 在一个双分量物理障碍中实现节点环与正体积周期流区域；两球是一个障碍，附近流环面总场非零，不能充作新增声软壁面。这两项澄清了角谱对象与 current 排除路线，均未提供原题反例。

M76 v2 证明初始能量、虚平移衰减及测试域重特征值不能代替完整零 trace；v1 的两个未归一化 v 错误实际 wrong／2／0，旧拒绝保留。M77 的旋转／谱约束作用于明确分离、光滑、连通的完整零室，只构造投影 V，未证明整个 U／D 轴对称，也未覆盖任意粗糙差异区。Potthast 原 Theorem 6 的宽泛 C1 算子范数量词过强，实际采用固定解析 plane 的较窄重建。

M78–M79 完成固定辅助 U0、指定线性入射路径的完整二阶 load、共振和光滑无限范围归约，并分类全部方位角的齐次自由度 iβh1Ψ。实际 Wβ=Wp−U0+iβh1Ψ；每个 β 的可解性 iff β=0 可解 iff 实际 Δ_l/χ_l 快速衰减，不是只有 β=0 可解。Mode 200 的条件性加速度下界 >10^319（物理尺度除以 k）不等于无解。固定 U0 的全实数 η 球族只在每个固定 η 内同数据，不是跨 η 的同远场族；实际无限尾和原平面波终点仍未闭合。

M80 对任意有限阶 strict-cap 分布建立 one-way 表示、正法向投影平面唯一性、有限 jet 的精确匹配与指数代价，并把完整有界光滑零壁面归约到正则解析临界图。斜率 3 的两原子反例不反驳正法向结论；不同 N 的 jet 对象可以变化，有限匹配不等于一个完整零图。一般曲图注入性 LG 尚未证明。

M81 已完整接受。主结论 QG 允许任意有限阶角分布只遗漏一个轴极点，比 strict-cap 支撑条件更宽，但须实对称定号二次图；任一非空开片零迹即强迫分布为零。另一方面，PC 用包含两极的全谱有限测度精确产生整个非紧抛物面零集；这不是 strict-cap 反例或有界障碍。其余五组分别处理精确二竖直根湮灭式、三纬线二阶匹配而四阶失败、任意半径／重数球面片、非空物理障碍的直接 entire 认同排除，以及明确的单轴载频多项式类。集合支撑不替代湮灭式，四个有限秩扫描不外推任意次数，PB 也不排除另有证明的间接方法。


M82 已完整接受，fresh correct／0／0。它在 ω_Y²g=0 类中完整分类鞍形图 z=2XY 的零迹：W=c(z−2XY)Φ_k(X²+z²)。非零显式角分布为完整大圆的一阶非测度分布，含两极，不是 strict-cap 反例；所有实零点及正则／奇异点也被分类。任意非零 Y-affine entire 函数更不可能具有非空有界完整零壁面，不需要 Helmholtz 或边界正则性。原 native 清单 42 行实际 41 匹配、1 行日志增长差异，不能写成全匹配。

M83 已完整接受，fresh correct／0／0。该定理将完整壁面排除推进到 ∂e³W=0 的非零全空间实解析 Helmholtz 场，不要求 Ω 光滑或连通。证明用 bounded 正节点域、竖直二次根的符号、内部 H¹₀ 截断及正则化 Picone 恒等式；角分布条件精确为 (ω·e)³g=0，允许任意有限切向阶。它不分类一般鞍形零迹，不外推任意多项式次数，也不涵盖一般物理 exterior 场。策略由 root 提出、数学作者完善，独立攻击与 fresh 判词各有独立身份。


完整证明、版本与实际接受见仓库内 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/RESULT.md` 和同目录 `VERIFICATION_INDEX.md`，集中于 [PR 91](https://github.com/ddd99-debug/single-far-field-root/pull/91)。来源限制和机械失败保留：M80 初次提取实际多一个 LF；所谓“Chebyshev”成本实际使用幂多项式；M81 原 postterminal seal 因新增 runner 文件实际 exit 1，后续独立导出成功不覆盖原失败。有限系数、偶数符号反证及后验 l^15 拟合不升级为无限尾结论。

原题尚缺一般物理零迹差异区的适用结构，物理总场也不能直接认同整个 Helmholtz 解。局部图、辅助入射族和受限方向类均不能自动成为原题 A／B。Goal ACTIVE／UNRESOLVED，CHECKPOINT；B 暂停，无新 Lean 编译／公理审计，实际 backend UNVERIFIED。用户手动 reset，controller 兑换 0 次；提交与 CI 另按实际记录回填。

本次提交：[CURRENT_COMMIT_SHA](https://github.com/ddd99-debug/single-far-field-root/commit/CURRENT_COMMIT_SHA)。

本次 HEAD 的 CI 最终状态待检查回填。


发布格式补充：首次未推送提交因 13 个文本大小超限被原 policy 拒绝；12 个原 JSON 改用可逐字节恢复的公开描述符和文本片，根 SHA 清单分页。原证明与证书字节、26 份来源绑定和旧基线保持；恢复方法与物理／逻辑哈希区别见[发布格式记录](https://github.com/ddd99-debug/single-far-field-root/blob/CURRENT_COMMIT_SHA/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/runtime/PUBLICATION_FORMAT.md)。这项工程修复不新增数学判词，最终 policy 和远端状态以实际回读为准。
