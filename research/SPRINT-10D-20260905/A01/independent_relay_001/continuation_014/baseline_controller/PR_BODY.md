TASK_ID = SPRINT-10D-A01
DEVICE = A
ACCOUNT = ddd99-debug
MODEL = GPT-6 Astra
REASONING_LEVEL = ultra
ROLE = independent author
BASE_COMMIT = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
BRANCH_CLASS = author
RETHLAS_REQUIRED = TRUE
CANONICAL_CONTROL_WRITE = FORBIDDEN
NEW_MATHEMATICS = TRUE

CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
RH_MODE = RETHLAS_ONLY
TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_GOAL = UNRESOLVED
MERGED = FALSE

本 PR 继续 A 独立接力至 continuation_013，集中更新物理节点、精确曲图与完整零壁面的研究 checkpoint。原题固定 k、d、系数一平面波及一般三维光滑声软障碍类别不变，Goal ACTIVE／UNRESOLVED；尚无全类唯一性证明或两个不同可容许障碍的精确等远场反例。障碍和边界可不连通，不追加凸性、对称、嵌套、尺寸或谱单重前提。

M74 构造两个实际解析障碍的赤道正阶 D′ 核，有限测度核为零，每个单平面波都能区分该对。M75 在一个双分量物理障碍中实现节点环与正体积周期流；两球是一个障碍，附近流环面总场非零，不能充作新增声软壁面。这说明角分布反例和物理 current 闭合，都不能直接成为原题反例。

M76 v2 说明初始能量、虚平移衰减和测试域共振不能代替完整零 trace。v1 因一般 v 未归一化的两个错误实际 wrong／2／0；修复版完整重验正确，旧拒绝保留。M77 给出分离、光滑、连通、旋转完整零室的谱和实形变约束，只构造投影 V，未证明整个 U／D 轴对称，也不覆盖任意粗糙差异区。Potthast 原 Theorem 6 的不受限 C1 算子范数量词过强，实际重建固定解析 plane 所需的较窄结论。

M78–M79 完成固定辅助 U0、指定线性入射路径的完整二阶 load、共振、光滑无限范围及全方位角齐次分类。实际 Wβ=Wp−U0+iβh1Ψ；每个 β 可解 iff β=0 可解 iff 实际 Δ_l/χ_l 快速衰减，不是只有 β=0 可解。真实 mode 200 的条件性加速度 >10^319（物理尺度除以 k）不证明无解；全实数 η 球族只在固定 η 内同数据。实际无限尾、非线性持续与原平面波终点都未闭合，偶数符号反证及后验 l^15 拟合不能替代无限证明。

M80 对任意有限阶 strict-cap 分布建立 one-way 表示、正法向平面唯一性、有限 jet 匹配与指数代价，并把完整光滑零壁面归约到正则解析临界图。斜率 3 的两原子反例不反驳正法向结论；每阶匹配对象可变，有限 jet 不给出单个无限零图。一般 LG 仍未证明。

M81 已完整接受。主结论 QG 对仅遗漏一个轴极点的任意有限阶角分布，排除实对称定号二次图上的任意开零片；该支撑条件比 strict-cap 更宽，二次型定号却不可删去。PC 用含两极的全谱有限测度构造整个非紧抛物面零集，不是 strict-cap 反例或障碍对。其余结论处理精确二竖直根湮灭式、三纬线二阶匹配而四阶失败、全半径球面片，以及明确的单轴载频多项式类。有限秩扫描不外推任意次数；全局分布与尾估计承担无限结论。


M82 已完整接受，fresh correct／0／0。其 ω_Y²g=0 鞍形零迹核恰为 W=c(z−2XY)Φ_k(X²+z²)；非零例是含两极的完整大圆一阶非测度分布。任意非零 Y-affine entire 函数均没有有界完整零壁面，不需 Helmholtz 或边界正则性。原 native 清单 42 行中 41 匹配、1 行日志增长差异，不能写成全匹配。

M83 已完整接受，fresh correct／0／0。该定理排除 ∂e³W=0 的非零全空间实解析 Helmholtz 波的完整有界零壁面，不限区域光滑或连通；角谱条件为精确的 (ω·e)³g=0，不能只写赤道支撑。Root 提出正节点域与正则化 Picone 策略，数学作者完善完整证明；独立攻击不冒充 fresh 接受。该结果不扩展到所有方向多项式次数。


原题接口仍是一般物理零迹差异区。M81 的 PB 已排除非空原障碍总场与任何 entire 解在外域开集直接相等，但没有排除另有证明的间接方法，更没有完成原题唯一性。辅助入射族、局部图和受限湮灭类不能自动满足原始全部数据条件。

M74、M75、M76 v2、M77–M83 已完整 fresh correct／0／0 并完成 root 接受。失败与源码差异保留：M80 初次提取实际多加一个 LF，原“遗漏”叙述另作更正；所谓 Chebyshev 成本实际使用幂多项式。M81 原 postterminal seal 因新增 runner 文件真实 exit 1，后续独立导出成功不改写失败。数学判词与清单完整性分别记录。

完整证明、实际请求和版本见 [C013 报告](continuation_013/RESULT.md)与[验证索引](continuation_013/VERIFICATION_INDEX.md)，继续使用原 [Issue 89 评论](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5585525216)。B 暂停，无新 Lean 编译／公理审计；可见 Astra／ultra、实际 backend UNVERIFIED。用户手动 reset，controller 兑换 0 次。证据截点：2026-09-09 12:39:04 UTC；提交和 CI 按实际回填，不推断已发布或合并。

最终提交与 CI 以[同一 Issue 集中评论的实际回读](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5585525216)为准。


发布格式补充：首次未推送提交因 13 个文本大小超限被原 policy 拒绝；12 个原 JSON 改用可逐字节恢复的公开描述符和文本片，根 SHA 清单分页。原证明与证书字节、26 份来源绑定和旧基线保持；恢复方法与物理／逻辑哈希区别见[发布格式记录](continuation_013/runtime/PUBLICATION_FORMAT.md)。这项工程修复不新增数学判词，最终 policy 和远端状态以实际回读为准。
