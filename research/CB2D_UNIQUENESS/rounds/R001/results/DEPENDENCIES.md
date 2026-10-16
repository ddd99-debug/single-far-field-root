# 依赖边界

所有候选的精确假设、证明、局限和复现步骤在对应math文件；本表是索引而不是替代证明。S1-S7按冻结包001接受独立非作者范围审查，S8-S9按包002审查；状态仅AUDIT_FINDING_ONLY。最终审查哈希及更正见reviews/ROOT_ADJUDICATION.md与math/ROOT_ERRATA_001.md。

| 节点 | 完整证明 | 直接依赖/来源 | 不允许的推广 |
|---|---|---|---|
| F0 实际原源、两相独立 | 起点恒等式、C/B各稿、S8 Green重算 | 原题完整零壁、q实际、只s出射；二维层源/Rellich/正则性 | 自由密度、改入射、隐藏域相等 |
| S1 有限壁阶/有限q零集 | B/BOUNDARY_JET_PROOF_001；C/BOUNDARY_ORDER_AND_TRANSFER | 自含半整数Carleman；独立C033完整调和频率法及2D→3D lift | C∞壁本身解析、穿壁物理延拓、统一阶数界 |
| S3a 暴露有限化 | C/EXPOSED_GEOMETRY_DRAFT | F0、S1、Jordan；T030接触机制REUSE | 全部隐藏交点有限 |
| S2 两相gcd | ROOT_TWO_PHASE_CONTACT_001 + ERRATA | S1、F0；全X推论另需S3a | gcd必为1 |
| S3b 完整比较单元 | C/ACTIVE_FILLED_CELLS | S3a、Jordan有限图/补集连通、Sobolev迹和密度 | 删除hidden fluid或整个共振核 |
| S4 强制涡点 | C/STREAM_VORTEX_PROPOSITION | S3b；零延拓j、局部解析、两相谐波首项 | ΔΨ符号、全部相位周期零、环域常数相同 |
| S5 径向单值障碍 | B/RADIAL_MONODROMY_BOUNDARY_001 | 整数Hankel完整续接式、角Laurent、F0 | 禁止所有log覆盖或无界cut |
| S6 jump源配对 | B/MONODROMY_SOURCE_PAIRING_001 | S5实际大径向loop、层源、J0平均、F0 | Jordan闭合=>deck不变 |
| S7 保形/源方法压力测试 | A/PROOF_DRAFT_001和ANGULAR_COMMUTATOR | 实际变换法；谱变分；Bessel/Green逐项运算 | A1/A2误称原平面波物理反例；圆模态推任意环域 |
| S8 平面严格辐射Gram | ROOT_FULL_SOURCE_RADIATION_001 | F0、常模刚性、实际实流盒、完整边界；Pharos07 round29 §§2,3,6方法REUSE | 单件正定=>双件唯一性 |
| S9 横条带log费用 | ROOT_TRANSVERSE_STRIP_COST_001 | 完整可微2D远场、S8光学式、全应力微分；MAIN §§18–20a启发 | 指定族受阻=>所有源方法失败 |
| O 唯一尚开箭头 | RESULT/RESUME | 需完整预选p的相关性与S3b全部剩余域之间新的排除机制 | 将上述必要条件叫完整证明 |

外部基础包括光滑局部椭圆正则性、内部解析性/UCP、二维出射Rellich、Lipschitz域H1_0迹/密度与紧嵌入、Jordan分离、Bessel完整Fourier恒等式。这些是明确基础边界，不是Lean内核证明；关键有限阶步骤已有完整自含重证。HHT arXiv math/0610975 §2是已读交叉核查，不以其全局H1_0假设套用散射场。

指定LLO 2610.12206与Savina 1009.1262均为量词/作用域审计，不作为原题成功前提；完整陈述和已读范围见QUANTIFIER_AND_LITERATURE。历史复结果同理：C138/C139抽象曲线与C142承重节已由B读完相关链，不能补齐二维的合法延拓/增长/端点条件。

原题没有完整候选，故未调用whole-problem verify_proof_service；没有RETHLAS_VERIFIED，没有HORIZON_LEAN_VERIFIED。作者复核与双非作者报告都不能冒充这两类证书。
