# R005 交付依赖与证据边界

完整原题保存在 ORIGINAL_PROBLEM.md，SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`。PROOF.md 只证明准确 C，不是原题 blueprint。原预选 k,d、单位平面波、实际 q、双相、全源余项、原壁和全部共振核未改。

## C 的完整承重链

精确路径、19 项冻结字节/hash 见 reviews/corner_scope/frozen/FROZEN_MANIFEST.json；每项具体读用范围见同目录 DEPENDENCIES.md。该冻结依赖文本中的“pending review”保留为历史状态。本文件记录后续状态，不覆盖它。

| 环节 | 完整来源与准确使用 | 状态 |
|---|---|---|
| 原源与入口 | refs/R002/results/lanes/I/INTERFACE_CHECK.md；原实际源、弱迹、全部共振核、外壁解析归约含奇点 | 复用；新审查完整重建 |
| 非零整个 H | refs/R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md；原远场配对，非物理环/deck 等同 | 复用 |
| 正则源、原两平面频率 | refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | 复用；正则项完整保留 |
| 同一 S 与 R | refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md；行列式非平凡性实际在该文第2节，R 去奇与 exp R=P，环境流体紧集上的 properness | 复用；不推 proper 坐标投影 |
| 固定源图 | refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md；M_DIAGONAL_CORNER_BARRIER_008.md；refs/R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md | 仅完整两相源迹和单侧 C2；不使用离对角正性或旧 action 排除 |
| 原角向到达 | refs/R003/results/math/M_ANGULAR_ARRIVALS_001.md、M_GENERIC_SOURCE_ARRIVALS_003.md、M_MIXED_COLLAR_004.md | 原 disk mu、有限到达、固定 detector 和 good arrivals；不换耗尽测度 |
| 角点方向 | refs/R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md | 仅准确 C2 冻结版 |
| 标量缺陷 W0 | 同冻结目录 M_HARMONIC_DEFECT_006.md | 复用并重算，非本轮新结果 |
| Green 正性 | refs/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md | 仅有界 Dirichlet/Perron 部分；不使用其耗尽概率替代 mu |
| 均匀化 | X. Huang, Lectures Notes on Complex Variables II, §§3.2–3.3, Theorem 3.3.4 | 完整主源承重证明已读；准确假设为单连通 Riemann 面具有非恒定有界全纯函数 |
| L1 新逃逸引理 | 冻结 C v2：一参考 lift、一 C2 延拓、参数 IFT、公共真实流体 epigraph、两相同分支继续 | 新证明；两份完整非作者重建 |
| L2 新临界有限集 | 同文：重数最低项、特征线、反射零轴递推、局部分支有限性 | 新证明；允许弯曲共同分量 |
| W1 新加权矩 | 同文：Q_t=t z²/(z²-t²)，G_tm=Q_t(e^-mz-e^-mt)，可去极点、有界均值、统一导数界/DCT | 新证明；同一实际 mu,N |
| C 结论 | 有限非零 xi 值的消去多项式与正标量缺陷矛盾 | PROVED，AUDIT_FINDING_ONLY |

上述 refs 均指本工作区 data/cb2d/CB2D-R001-20261016.refs/。不读取旧轮工作区。R004 冻结 modal offset 与无仿射主证明已按任务读取；它们不被重新登记为 R005 成果，也不作为本 C 新链的替代假设。

均匀化主源：https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf 。完整承重范围为原网页提取行4701–5017，实际返回 runtime/M_WEB_005_RETURN.json、M_WEB_006_RETURN.json。正 Green 极点为 -log|t|、共轭周期 -2pi，按冻结证明明确修正原笔记印刷符号；不导入任意双曲面的错误逆命题。paper_id=Huang_Lectures_Complex_Variables_II；theorem_id=3.3.4；arXiv_id=无。实际有界坐标 rho/(z-a0) 支付假设。

## 新非作者检查

两个 fork_turns=none、请求 gpt-6-astra/ultra 的角色各自读取整条原定义及完整证明；首报先独立冻结，再供主控合流。不是各看一半。

| 文件 | SHA256 |
|---|---|
| frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md | b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb |
| R1/FIRST_REPORT.md | f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a |
| R2/FIRST_REPORT.md | 6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246 |

表中路径均在 reviews/corner_scope/。首报时间分别02:35:31.693772Z、02:37:34.252697Z；主控全文读取后裁定，无新增审查者修补命题承重。完整范围/证据限制见 ROOT_ADJUDICATION.md。R2 初始部分工具返回未另存原文，其后重查只记作真实重查；不补造旧回执。

## M 的作者研究链与精确失效位置

| 实际计算 | 完整证明 | 尚未支付 |
|---|---|---|
| 混合系统主符号、实际法向相位、固定纤维非平凡 | lanes/A/MIXED_BOUNDARY_SYMBOL_001.md、PHASE_AND_CURRENT_PROBE_002.md、MIXED_FINITE_FIBERS_003.md | 退化不排除，有限局部纤维不等于全局继续 |
| 完整双跳跃、源循环 | A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md、PRODUCT_JUMPS_AND_GLOBAL_AVERAGING_005.md；C/FULL_JUMP_CYCLE_PERIOD_010.md | 代入同一源后精确抵消为已有切向恒等式，非第三方程 |
| 原全整数模态 | A/INTERIOR_ALL_MODE_INTERCHANGE_006.md | 混合处逐源级数交换失败；不能先用 Sq=p 删去跳跃 |
| 作用量正则化 | math/M_GLOBAL_ACTION_REGULARIZATION_SCREEN_005.md；C/ACTION_MULTIPLIER_CRITERION_009.md；A/FULL_ACTION_PRIMITIVE_REMAINDERS_008.md | 全源变量内绝对值所需 log W 可积与完整余项控制未得 |
| 局部 Hardy 与原 mu | A/ACTUAL_SOURCE_COLLAR_HARDY_007.md；math/M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md；C/HARDY_REFLECTION_TRANSFER_013.md、EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md | 人工出口 C'/log B 尚存；局部测度不能当作原 mu 的限制 |
| 曲壁完整反射 | math/M_FULL_REFLECTION_DEFECT_009.md；C/CURVED_OVAL_REFLECTION_REMAINDER_012.md、HARDY_REFLECTION_TRANSFER_013.md | 非零强迫、截线和真实继续域未排除 |
| 原单原子双壁范围 | B/M007_ACTUAL_INCOMING_RANGE.md、M008_TIME_REVERSAL_AND_SOURCE_TESTS.md、M009_TEMPERED_EXTENSION_AND_FLUX.md、M010_COMPLEX_ANNIHILATOR_INVERSE.md | 原单位单原子是否落在实际范围仍未排除；归一化 t 是不定 Helmholtz 能量 |
| 消去原入射的源流 | math/M_PLANE_ANNIHILATED_CURRENT_007.md；C/ANNIHILATOR_CURRENT_AND_PERIOD_011.md | 正的无权辐射不推出加权通量正；消去入射也消去原前向周期 |
| 抽象算子诊断 | math/M_UNITARY_ATOM_STRESS_006.md | 只反驳无 PDE 结构的单原子代数推论，不是物理反例 |
| 环境增长/内禀端 | math/M_SOURCE_GROWTH_TRACT_SCREEN_008.md（含附加坐标修正） | 环境源增长不支付内禀有限阶/端数定理 |

这些均为 AUTHOR_RESEARCH，未继承 C 的非作者认可。全文、失败、读表和真实 native memory 返回已保存；控制文件无修改。Horizon 与整题服务均 NOT_COVERED。
