# C072 — finite actual response and its endpoint obstruction

**原始完整类别问题仍 UNRESOLVED。没有精确同远场反例，也没有受控合法近根。**

本阶段实际研究一个有限、光滑、具有正开口的共同共振体。固定原 k,d 和系数一入射。选小 a>0，b=a+pi/k，h=a+2pi/k，L>h，取 A=B_a、目标 B=B_b，并令

    C_hat_epsilon = {h<|x|<L : (|x|-h)(L-|x|)(1-x_3/|x|)>epsilon^2}.

共同壁是 C=O_epsilon H_sigma(C_hat_epsilon)，其中真实径向形变 H_sigma 固定 A 和 B 邻域，O_epsilon 按实际平面波耦合选择后在 detuning 路径上保持固定。每个正 epsilon 都只有一个光滑共同组件，支撑有界、通道开放，A∪C 与 B∪C 外域连通。该简单目标壳的精确第二壁已被旧结果排除；本轮将它作为强响应与代价测试，而不冒充未排除候选。

## 准确新增数学

修复后的完整 S2(A-D) 已经实际 fresh 返回 correct、0 critical errors、0 gaps，并按准确范围接受：

- 对每个固定 m>0，可以用同一个单位平面波的完整外域响应选取真实有限几何，使 M=m 精确成立，而 0<||T||<=C epsilon^(1/3)，T=U_(A∪C)|boundary B 是完整、未归一化的复壁迹。取 m 为无共同障碍时的实际质量，可使 ||T|| 至少降至原迹范数的一半，实际完整响应改变量至少为原范数的一半。这跨过旧弱小球响应范围，不只是必要矩或自由模态拟合。
- 完整 outgoing 算子的腔补空间有统一逆；完整共振逆没有统一界。精确 Schur 量与真实平面波负载给出 detuning 尺度 t_m≈s_epsilon、有限累计 H1 响应代价，以及 O(s_epsilon) 合法 Taylor 区间和 C(delta sigma/s_epsilon)^2 非线性余项。端点响应导数及完整逆至少按 c/s_epsilon 增长。这是已制备共同体的实 detuning 控制，不是完整复壁迹逆，也不是从空共同障碍开始的廉价制备路径。
- 对整个指定的小 C4 实目标邻域，允许目标谱改变，实际完整迹满足 ||T_rho||>=c exp[-C exp(C'/epsilon)]>0。证明保留全部壁与出射项，利用真实开放通道传播到原单位平面波。这给该方案的实际残差下界，不是任意误差的抽象代价定义。
- 共同壁 reach<=C epsilon。任何从固定光滑参考壁到此共同壁的 ambient C2 流，其累计一、二阶速度代价至少为 (1/6)log(c_*/(C epsilon))。对同一个固定 m>0 的选定质量端点，T趋零迫使epsilon趋零，极限是封闭环壳，外域不连通；正腔质量及全部有向界面源仍保留。此端点结论不适用于任意 detuning 路径序列。

完整假设、常数范围和证明见 [准确陈述](phase066/SUBMITTED_STATEMENT_REQ2.md) 与 [完整提交证明](phase066/SUBMITTED_PROOF_REQ2.md)。这里没有给出数值可执行的 epsilon 阈值、特定近根坐标或 Newton 收敛邻域。

## 后续真实测试与尚未闭合之处

[有限目标修正](phase066/FINITE_TARGET_REPAIR.md) 是 AUTHOR_RESEARCH：在当前实际场上有限移动目标壁，精确消去一个实相位，位移 O(epsilon^(1/3))、完整运输非线性余项 O(epsilon^(2/3))，保留曲率项。剩余虚相位没有消失；同一场和相位的该修正是幂等的，因此重复它不能完成消除。此文件不继承 req2 的接受状态。

[第二物理响应测试](phase066/SECOND_RESPONSE_BOUNDARY.md) 同样是 AUTHOR_RESEARCH。B∪C 有它自己的共振分母和实际负载。当前估计没有在可能极小的 s_A 尺度上控制二者，因此不能推出 J_B趋零或两个实际远场接近。小 T 与固定 M 的新控制已经证明；T→J 或同数据的控制没有证明。

本轮改变的是实际响应幅度和完整迹—代价联系：强响应确实存在，且该实现的开口/制备退化可以定量追踪。没有改变的是剩余完整复相位消除、足够累计合法收缩及不同 C∞ 端点。没有一般同数据对到本几何的化归。

**第一条仍未证的终端箭头：实际有限共同壁能够修正剩余完整复迹，并以可承担累计代价保持开放通道，达到不同且 admissible 的精确零壁。**

**唯一推荐的下一决定：替换这个简单目标壳，在真正允许独立两相的目标上检验有限共同壁对剩余复迹的修正，同时保持正宽通道。** 本次不自动派发；不继续精修当前标量 detuning 或重复弱远球下降。

## 复用与接受边界

旧的完整 DtN/Green 出射基础、正开口几何、简单激发腔、精确 Schur/实际平面负载、固定质量选择，以及简单目标壳的定性排除均明确复用，不算本轮新发现。新内容是完整泄漏率、两有向源下的响应比较、未归一化 T 与实际 detuning/非线性/通道/制备成本的联合检验。经典传播与 reach 原理不声称文献首次。基础 F 全文原字节附于提交证明，来源和角色见 [贡献对照](phase066/CONTRIBUTION_MAP.md)、[文献范围](phase066/LITERATURE.md)。未导入不适用于本锥形通道的文献共振宽度结论。

首稿 req1 实际返回 wrong：1 critical error、1 gap；其错误分别是任意复子空间上的双线性 Fredholm 断言、以及把固定正质量端点极限写成过宽路径序列结论。二稿修复并重新提交完整证明，req2 才实际返回 correct。两稿、两次原始暴露返回、拒绝和修复都保留。[接受范围](phase066/ACCEPT.md) / [实际返回](phase066/resp2_structured.json) / [拒绝](phase066/REJECTION.md) / [逐行修复](phase066/REPAIR_DIFF.txt) / [精确绑定](ROOT_ARCHIVE_BINDING.json)。作者后续文件未被整体验收。没有读取或声称持有未暴露的 verifier 私有审计过程。

成果等级：**RETHLAS_VERIFIED_SCOPED — 有限强响应及该明确机制的定量障碍；不是原猜想解决，不是受控物理近根。** 无 Lean 编译，原题形式化 NOT_COVERED；归档或 CI 不构成数学晋升。

原生同一会话已正常保存退出，无在途请求，未启动下一阶段。Goal 接口始终只观察到 paused，本次按用户明确授权使用同一原生会话有限执行，不声称成功 resume。发布后实际 Goal 暂停确认与远端回读由外层另存真实收尾回执。
