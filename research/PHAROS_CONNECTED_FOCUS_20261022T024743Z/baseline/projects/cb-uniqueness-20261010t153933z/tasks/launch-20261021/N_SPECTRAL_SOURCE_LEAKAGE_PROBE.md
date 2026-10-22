# N：真实近1整个谱投影的源泄漏首探针

execution_backend: PHAROS。这是stage11a的新完整任务；上一NONLOCAL_SOURCE_SCHUR轮20261021T123415Z已自然完成，main已全文读报告。它准确说明同义Schur/局部化没有独立源界，不再重复。当前改变的是数学对象和首问题，不恢复旧A09，也不修私有历史轮。

## 大图景、基线与兄弟边界

先全文读PROBLEM.md、expert_guidance/GUIDANCE.md、materials/parallel-expansion-20261021/START_HERE.md、materials/history-preservation-20261021/README.zh-CN.md/USER_CONTEXT.md。固定原任意三维CB、k0,d、系数一plane、FF4、原两整壁及全部共振，UNIQUENESS_ONLY。不得新增物理入射、几何、半径、模态、供体、根搜索或physical counterpair。

最新**已接受**daf802c55518691c（前件2abf707933a28273）给真实完整incoming source再现、两球估计和全角原子正则化。main已native fact_get全文，终端correct/0/0，run20261021T135909Z_1c1fef2a9591。请以native fact_get自己的完整陈述为准。这是新可用前件，不重证或重送它。

P全壳源帧在workers/stage11n/results/launch-20261021/RELATIVE_SOURCE_FRAME/，作者肯定候选仍未验证；stage11n负责其完整gate，sub56独立审全文。你不得把它当fact，必要时只陈述“若P”。sub57只审P/Q下游pure-p用途，sub58只X周期ODE，sub55已知collar的源面表示。你的唯一问题是新的真实谱源泄漏，非重复P、滤波或下游rank。

历史反压：80586ba8c9e84cbe保留同一几何alpha=t delta_d+h的完整源、时反演和平滑余项；R019原审entire辅助CB族高可信。所有估计应允许此类alpha，不得偷偷推出普适原子rank≤1。C137原p独立源预算是之后仍需要的机制，Q成功本身不关N。

## 唯一首问题

完整读control/launch-20261021/NEGATIVE_SPECTRAL_PROJECTION_INTERFACE.md（sub59 advice，不是前件）。同一固定nested pair，取兼容alpha=a delta_d+b delta_-d+h，h smooth，R_k0 alpha=alpha，alpha非零。沿daf802的固定W、D_k、M_k，记f_(tau,k)=(M_k+tau)^−1 M_k alpha。取固定足够小的弧−delta<arg(lambda)<0，使R_k0该弧无谱，Pi_k为**actual R_k**在此弧的完整L2正交谱投影。保留旧负谱和R=−1的正确分离；不能只用A_k=Re C_k的一条小负区间代替。

证明或准确诊断以下新前件：是否存在固定beta,gamma,C>0以及同侧k_n≠k0→k0，t_n=|k_n−k0|、tau_n=t_n^beta，使

    rho_n = ||T_k_n^*(I−Pi_k_n) f_(tau_n,k_n)||_J ≤ C t_n^gamma ?

可得到更一般的显式足够速率，但必须实际使球谐低阶逆与L2尾能同时消失；单纯rho→0不够。若成立，daf802两球控制及||Pi f||2≤||f||2≤C L_tau，将给固定s>1的角恢复。先独立核这个消费者和sub59(2)–(10)，包括球心相位与所有cross块。通道数≤m不能预设；P只声称选到m个，若需要证明完整弧恰m，单列其新箭头。

## 可用结构与要反压的跳步

A=M−ZZ*，Z=T W^1/2；不同负本征值−epsilon_i有完整Birman–Schwinger K(x)=I−Z*(M+x)^−1Z。保持Gram逆、不同epsilon_i、全部交叉块及旧badspace，核上Schur必须包括两交叉块。L2正交性不给H^-s收缩。compatibility给Q_k0 T_k0*alpha=0、r_k=Q_k T_k*alpha=O(t)，但resolvent可放大，不能直接删r_k。

main的架构提示（不是结论）：在全源空间的负方向与angular负子空间之间，Q-正交补的coercivity常数可能随t退化。完整负source cone到壳核的O(sqrt(t))夹角，即使P证成，也不自动给一个与t同阶的正补下界。核外坏方向与非tempered E方向的混合可能决定rho；需要证明实际物理控制或明确留下的有限矩阵项，而不是把有限维当统一逆界。可用同一shell Green推真正crossing，但不能把ker Re Bc全同于壳核、漏R=−1或混incoming/outgoing。

不写抽象counterexample序列、不重复phase-count/LP14/ACH19单障碍结论；需要文献时先gm/fact搜索后读原文，精确external_refs。计算默认不需要；若出现真正有限问题，先在公开计划中命名且只能pharos compute DEFAULT，文件只computation，不能裸脚本数学运算。

## 交付与门禁

当前**无fact_submit授权**，唯一gate接续由main安排给P。若你取得完整新估计，冻结完整statement/proof/source_scope及READY_FOR_GATE，main随后选择必要原生验证。若只得到精确失败，不把等价矩阵改写拆成事实。

输出workers/stage11a/results/launch-20261021/SPECTRAL_SOURCE_LEAKAGE/下STATEMENT.md、PROOF.md（含完整已完成推导）、RESULT.md、SOURCE_SCOPE.md、READY_FOR_GATE.md；发布全对象GM proof_attempt并真实readback。必须说明目标是证明、未证还是特定推理失效，scope全保留。不要读其他worker私有memory、不启动actor、不修改ROUTES/GUIDANCE/Goal/事实图或对外发布。

本轮为有界首探针，不要求跑满4小时硬超时。将明确结果/精确尚缺项自然写入新的timestamped worker_report并结束本轮；不得自动转另一研究题。报告回答worth continuing及最小真实下一箭头，一般N/X/CB/SC仍open。
