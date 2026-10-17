# R004 逐项依赖与审查边界

主结果精确冻结清单位于 reviews/source_affine/FROZEN_MANIFEST.json。
原始完整问题在 PROOF.md 末节逐字保留；该文件不是整题 blueprint。

| 新命题/计算 | 完整证明 | 必需依赖与实际使用 | 当前证据 |
|---|---|---|---|
| 原实际 K 的常数 | math/M_ACTUAL_MODAL_OFFSET_001_v2.md；冻结副本 M001_v2 | 原 q/F、源 J/E/log 表示；R003 M002 的 gamma 物理周期与 b=-iK；明确 Bessel 系列与单模态辐射 ODE | AUDIT_FINDING_ONLY；两首报完整重建，无修补 |
| 无共同仿射复直线 | math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md；冻结副本 M002_v2 | 原单位 p 非零、实际 F≠0、Herglotz 注入；复反射 Taylor 递推；Jordan 双材料补集与原 s 的合法粘合；文内完整径向唯一性证明 | 同上 |
| 有符号物理 Fourier 表示 | lanes/R004_A_SOURCE_CONSTANT/SIGNED_FORM_001.md | M001；完整 cot Fourier 乘子与 Parseval | AUTHOR_RESEARCH，不单独继承两稿审查 |
| NEW_PROBE 局部前提 | A/LOCAL_SOURCE_CHART_003.md（A 全路径见读取表） | R002 I/N2b/M008 单侧迹；R003 action/cocycle；真实乘积 chart | 作者重构；不保证所有共同零隔离 |
| 曲线反射失效 | math/M_CURVED_REFLECTION_DEFECT_003.md | 显式链式法则，局部复逆函数；不借原壁解析性 | 作者失败稿 |
| 物理有限阶跨域失效 | math/M_FAILED_PHYSICAL_JET_TRANSFER_004.md | 完整 R001 边界有限阶证明的前提；显式 Goursat 级数 | 抽象引理诊断，不是物理反例 |
| 全局比例留下内核 | A/GLOBAL_PHASE_RESONANCE_004.md | 原 interior Sq=p、Phi-Phi#=iJ/2、原法向和分布符号 | 作者失败稿，所有共振核保留 |
| 完整 mixed action 与平均 | lanes/B/三份数学稿 | R002 全源及 N2b；R003 actual S、angular mu、mixed collar、action；固定路径积分界；J/E 系列 Wronskian | AUTHOR_RESEARCH，无排除或正性 |

读取表：READING_LEDGER.json 保存 main 的实际完整读取、哈希与记录时间。
旧条目的“仅输入读取”是先前被阻断时的真实状态，后续追加项才记数学读取。
各角色有自己的完整读取记录，不能以 acquisition 或主控摘要代替。

两项冻结主命题不依赖“所有端规则”“坐标 proper”“有限全局片数”、
“内壁实解析”“非共振”或任何原问题已经成立的假设。K 与原 cocycle 的
识别使用 R003 M_ACTION_DECK_COCYCLE_002 的实际 gamma 周期；不需要把
角测度外部 uniformization 链重新提升为本轮的新结论。

R003 M001/M006/M005_v2 仅作为一般 N2 尚欠 corner/mixed 义务的准确历史链。
main 已完整读其身体；M005 使用的是固定 C2 版本。R003 外部证明与旧审查
范围没有被扩大。M013/M014、Hardy 推广及旧 C142 不作为本轮两项新证明依赖。

原生整题 verify_proof_service：NOT_COVERED；没有完整原题证明，未调用。
Horizon/Lean：NOT_COVERED；实际权限不允许启动，没有形式化证书。
独立审查只能给准确 frozen 稿件 AUDIT_FINDING_ONLY 层面的报告，不等同于
RETHLAS_VERIFIED，更不闭合一般 N2/X2。
