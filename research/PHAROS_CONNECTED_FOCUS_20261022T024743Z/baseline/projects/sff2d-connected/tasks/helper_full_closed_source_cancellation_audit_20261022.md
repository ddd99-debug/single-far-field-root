# sub2 — U1：完整闭源消去的独立审读及原测度消费者

## 位置、上一任务与本次交接

读PROBLEM.md、GUIDANCE.md。现有6席3C+3U，本席接U1。你已自然完成314行 original_connected_illumination_construction.md；main全文读完，其连通反射片/连接臂原语已由max3独立证明，继续作为C2。你不再同步证明该原语。C1max实际原源根、C3max4局部SECTION分别进行。

max2已自然完成新的U1全源渐近稿，main读完其完整782行 worker_report/max2/20261021T210423Z.md，包括全文嵌入。新稿不是fact。其重要而需独立核对的发现是：完整闭壁Bessel分部积分把整个源变换压到每个固定代数阶的绝对核包络以下，使拟用的有限坐标秩首项落入自己的误差。若正确，这是停止继续堆固定阶渐近的实质依据；不能因作者称失败就跳过承重证明，也不能默认零损失后的目标半矩已被否定。

## 唯一的完整审读问题

独立审查 workers/max2/drafts/M62_finite_collision_all_sheets.md（完整候选）及报告中的最终澄清版。确认最终文本差异及hash，不要漏读旧发布版本与final正文差异。审查全整数归一化、源碰撞尺度、完整远弧、真实分支日志、导数公式、匹配误差和原测度消费者为一个整体。

核心：对 t=(z-gamma)(w-bargamma)，作者定义
 A=t/(t')^2, B=t t''/(t')^3-1/t',
 Lf=-(4/k^2)[(Af)''+(Bf)']，
 并断言 S_n[f]=S_n[L^r f]、每固定r有 |S_n[f]|/sqrt(1+n²)<=C_r T^-r A_T，均匀至外侧源碰撞。请从完整实际核独立推导，核对是否有真实sheet端点、对数跨割、源碰撞或单侧极限的额外项；如果有，精确写出，不能只猜有局部跳跃。如果没有，说明为什么全壁闭合和原源空间真的支付它。

特别审查：
1. 原日志沿完整源是否周期；source-dependent主支整数m_a被正确保留；all-n系数及n→±∞无漏项。
2. δ>0分部积分后的δ→0是否在所需值/导数空间合法；绝对log包络和所有源导数是否一致；不能在零点直接除t或把C∞当解析。
3. 确切Hankel相对误差的参数/边界扇区，整片碰撞模型误差和w导数误差；I,G平方的leading规模是否确在误差内。主秩行列式在原组件上为零的使用是否循环地偷入想证明的结论。
4. “每固定r”与可优化r(T)严格分开；全源常数随r未受控时不能推真实源趋零。若原实际CFIE/PDE额外供应某个量化导数约束，必须实际证明，不能假定。
5. 原S,pi,mu仍固定，exceptional-source集合投影的可测性/调和测度支配和半矩权重无换测度。完成返回能量审读的 original_return_energy_two_row_audit.md 已定位逆四次权重；不要再重做等价恒等式。

给完整数学裁决：无已识别缺口/具体可修缺口/实质失败（均ADVICE，非nativePASS）。然后判断是否有一个真正不同的新U首步：例如若存在漏掉的全源项，它是否给实际相对秩或原μ可和界；若消去成立，是否能给一个有原源依据的相对剩余量。允许0个新探针，禁止把“证明非相消”或“证明有限能量”重命名充数。不能因绝对包络失败宣布M总体死或原目标不成立。

## 历史和兄弟边界

- native62d3bf00a06845a8：任意原假想对进入同一实际源组件、规范log、原盘和endpoint法则；native45afb76ace565c1e：联合无穷端限定v/n范围与零损失；nativef783607d295976c1：准确两核整数修正。按承重范围查原生陈述/证明，不用作者文本替代接受。
- M62_transition_halfmoment_failure.md与 original_return_energy_two_row_audit.md：零损失端点矩/径向Hardy/正Green能量等价；完整返回和同点两行无额外正因子。新全壁消去不自动支付这些目标。
- paired_source_finite_coordinate_ends.md、mixed_end_antistokes_harmonic_measure_screen.md、complex_observation_source_support_audit.md：旧失败在原μ/相对源残差，不能再次用窄角、固定纤维离散、绝对Cartan包络替代原概率界。
- c093_c095_positive_interfaces.md 与 planar_positive_history_coverage.md：局部输入全逆、同plane真实有限远材料照射、联合全反馈是正面基线；此处整个闭源不能删远弧，二维重建核/拓扑，完整有原审查者不整库重证。R001–R017既有成果不被本次失败抹去。

U2sub5实际匹配根完整实指标/原源兼容、U3sub1三扇区角点延拓为不同任务；不重复其推导。C2已交工人，不接回该证明。

## 交付和边界

写 literature/notes/full_closed_source_cancellation_audit.md，完整覆盖ledger、精确问题位置、是否须修补、原目标进展评估和最多一个有机制的新探针。新数学都是咨询，不fact，不自开gate。必要文献只定向读一手来源；数学计算不安排，具体需求交main后由工人pharoscomputeDEFAULT。无新actor/派工/外发，不读其他项目或工人私有记忆、不改主记录、模型/账号/Goal。完整审读后自然报告。
