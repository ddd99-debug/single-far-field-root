# R002 证明依赖与核验范围

本文件不提升原始目标。问题 id 保持 cb2d/CB2D-R001-20261016；本次工作为 CB2D-R002-20261016。RH_MODE=RETHLAS_ONLY。

## 原始输入和冻结历史

原题的完整几何、预选 k,d、系数一平面波、二维 Hankel 归一化及完整壁面条件见 data/cb2d/CB2D-R001-20261016.md。R002 四个输入在固定任务提交 8da5b32783817210103ffea8e2ec253fa61604ff 校验；数学基线 ce7d35d53c1c7ead4963a728ad03423a3107dbb8。原 R001 文件只是本工作区内只读引用，不能作为新结果或以接受标签代替证明。

R001 的 B/BOUNDARY_JET_PROOF_001、ROOT_TWO_PHASE_CONTACT_001、C/EXPOSED_GEOMETRY_DRAFT、C/ACTIVE_FILLED_CELLS 及 ROOT_ERRATA_001 给出全类比较归约：排除分离材料、排除暴露切触并得到有限暴露横截顶点、填充外包络和完整弱单元系统。任意隐藏交点仍可无限；隐藏场不被认同。无暴露切换时归入严格嵌套，有切换时保留全部完整单元、全部共振核及实际源。上述证明在本轮承重处完整阅读；其结论是 reuse。

## 当前承重对象

| 对象 | 完整证明文件 | 依赖与精确结论 | 核验范围 |
| --- | --- | --- | --- |
| R002 输入接口复算 | lanes/I/INTERFACE_CHECK.md；lanes/N1/PROOF_DRAFT_001.md | 奇点处外零壁解析；弱迹/Cauchy 核等价；全部有符号 b_m 及零模幅值锚点 | 作者复算；L 在 M004 审计内重建承重部分；不是新的全局唯一性 |
| 实际源的双复变量延拓 | lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | U=V-HL/(4pi)，H 整、V 在自身外域乘积单值；保留两相及 Hankel 对数 | L 完整重建；仅实际合法域 |
| 规范实际零分支 | math/M_GLOBAL_LOG_LIFT_004.md | 真实源四频率保证行列式非恒零；实际配对选择 H 非零壁弧；正规化上 R=4pi V/H 全局全纯且 exp R=P，两相同时为零 | lanes/L/FIRST_REPORT.md：AUDIT_FINDING_ONLY；无整题服务验证 |
| 所有完整穿孔端排除 | lanes/L/ISOLATED_END_ADDENDUM.md | 有界倒数坐标补足亚纯性，零绕数与正规化 proper 性排除逃逸完整穿孔端 | L 提出的独立补充证明；不覆盖一般边界连续统 |
| 椭圆焦点限制 | math/M_ELLIPSE_FOCAL_RESTRICTION_005.md | 任意光滑内材料严格嵌在非圆椭圆内且同数据，则两个焦点均在内材料闭包 | lanes/L/ELLIPSE_REPORT.md：AUDIT_FINDING_ONLY；仅此精确范围 |
| 一般有理外共形图限制 | math/M_RATIONAL_MAP_EXTENSION_010.md | 外图为有理函数时，其逆外坐标必须单叶、非零地延拓到完整内外域 | 作者推导；不继承椭圆审计，不适用于所有光滑外图 |
| 实际源对角角点障碍 | math/M_DIAGONAL_CORNER_BARRIER_008.md | qH 非零的物理源对角点不可成为规范零分支极限 | 作者推导；N2b 同时独立作者推导为交叉检查，不是新非作者审计 |
| 全比较几何的规范分支存在 | math/M_FULL_CLASS_ZERO_COMPONENT_012.md | 填充源配对选择另一原场的真实零弧，将规范分支存在扩至全部余下比较；不假设非嵌套完整零闭环 | 作者推导；依赖完整 R001 几何、M004、M008 和穿孔端补充 |
| 实际 Hardy 源分解 | lanes/X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md | 内支 A=P_++H_q，H_q 属阶乘 Fourier 衰减整角密度波类；外差正规性只在已付延拓域 | 冻结版在 reviews/source_scope/frozen；独立 L2 首报状态见该目录；后改版不继承审批 |
| 中心无关的非正则源类 | math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md | P_+ 的正则余类不随物理中心改变；有限线性组合正规当且仅当系数和零 | 同一冻结 L2 范围审计；不推出实际不平衡关系 |
| 移动端点与隐藏余差 | lanes/X2/ACTUAL_BRANCH_COCYCLE_001.md | 固定源积分正规；移动上限项保留实际特征 Cauchy 数据；单壁外/内差含 -p0 exp(kR/2)；隐藏差为 J1-J2+H_in-H_out | 作者推导；不是两障碍差非正规性定理 |
| 全隐藏几何的交叉域屏障 | math/M_HIDDEN_CROSS_BARRIER_013.md 与 math/M_CROSS_PERRON_REPAIR_014.md | 直接证明隐藏 C 上 h1+h2>1，标准候选交叉次水平域不达物理对角线 | 作者推导；原草稿稠密点简写由逐点 Perron 修正替换；经典交叉定理完整证明未取得，未导入 |
| 实际两壁的非线性系统 | lanes/X1/INTRINSIC_GRADIENT_RATIO_014.md、FIXED_SECTOR_INTRINSIC_SYSTEM_016.md、CLAMPED_FACTOR_AND_METRIC_017.md | 同一实际场的梯度比坐标、两条完整直线、实际度量及其可积性；保留退化与逆距离项 | 作者推导；未得到全局排除 |
| 正频率非线性壁 jet | lanes/X1/NONLINEAR_WALL_JET_COMPATIBILITY_018.md | 仅 m=2、任意偶 n>2：C=(5/2)AB；完整残差常数及精确算术保存 | 作者推导；精确可分离正频率族允许双曲率非零，不能排除该分支 |

## 关键外部证明边界

C138/C139 完整承重证明与依赖读取，只逐步复用局部分支、正规化和有明确假设的复曲线论证。三维球面、椭球、角二次曲面仿射直线与径向域不进入二维物理结论。C142 的固定切口成本与扩展反例作为范围警告；没有把其接受标签当成二维定理。逐条 D0/D1/D2/D3/UNKNOWN、精确 ref/hash 和范围见 TRANSFER_LEDGER.md。

DLMF 的整数阶 Hankel、Wronskian、对数展开与实轴渐近常数均以实际原始检索和完整公式核对。arXiv:2610.12206 Theorem 1.2/Remark 1.4 的成对选择输入不能替代预选单位平面波；arXiv:1009.1262 的解析/代数反射、Schwarz 分支与非局部项不能移给任意光滑内壁。完整量词和承重阅读在 QUANTIFIER_AND_LITERATURE.md。

arXiv:math/0102136v1 的八页已读，但其中经典 Theorem 4 引用的 1991 证明未取得。M013/M014 不据此宣称实际交叉域的最大全纯包络，只直接计算显示的次调和势屏障。

## 服务与形式化门

原始整题证明尚不存在，故 verify_proof_service 状态只能是 NOT_COVERED。未提交 N2、X2 或局部引理冒充整题，也不存在 blueprint_verified.md。

Horizon 仅 supervisor 执行了原生 init/task add/dry-run，实际回执在 runtime/HORIZON_DRY_RUN_RECEIPTS.json。未启动 Horizon 模型、Lean 构建或公理审计。HORIZON_LEAN_VERIFIED 不成立。准备的无真极点最小引理不替代唯一性，版本也不称 latest。

RETHLAS_VERIFIED 不成立；独立报告的结论保留 AUDIT_FINDING_ONLY；原题 UNRESOLVED；未覆盖的完整分支为 NOT_COVERED。

