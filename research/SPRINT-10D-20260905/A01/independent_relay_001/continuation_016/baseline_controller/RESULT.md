# A01 independent relay — C015

原始数学目标 **UNRESOLVED**；最后实际 Goal UI 状态为 **paused**，controller 未更改。固定 k>0、d∈S²、系数一平面波、完整复远场和原始三维光滑声软障碍类别保持；障碍及边界可不连通，个体外域连通。尚无全类唯一性证明或精确同数据物理障碍对。

本轮由 F 的全部球谐系数定义 Hankel 全尾判据 T_F(R)，证明对物理可实现 F，它最终有限并趋零。首个满足 T_F(2ⁿ/k)≤1/2 的 n 给出数据外包半径，**任意同 F 竞争者的闭包均严格位于该球内**。这没有预设竞争者尺寸，也不是有限样本或噪声稳定算法。每个非空填充差异域连通分支的体积至少为 3π²/(2√2 k³)，因而每对的分支数和严格嵌套链长度有界；一般非嵌套情形必须计入公共外域空腔，不能把它们全部算成对称差。[数据半径与完整证明](continuation_015/data_radius/PROOF.md)

同一管状坐标内的全局法向图满足明确薄层谱条件时相等；据此同数据纤维局部离散，在 admissible 几何紧集中有限，连续同数据路径为常值。局部唯一 endpoint 已是经典结果，本轮不计新颖性。空间有界、局部离散、有限嵌套链仍不能推出全纤维有限或唯一；球内几何退化及两个彼此分离的候选仍未排除。固定解析场的缩小零球壁构造仅是穿孔域辅助检验，不满足任一单球的完整外域散射条件。[局部结果及界限](continuation_015/local_fiber/PROOF.md)

完整物理应力恒等式给出 ∫∂D ν|∂νU|²=2k²∫S²(θ−d)|F|²。全部指数牵引量 B_D(τ,ω)=∫∂D e^(τω·x)(ω·ν)|∂νU|² 确实确定完整障碍边界；但 **同一个 F 是否迫使全部 B 相等仍未证明**，加权相减留下有符号体积能量差。真实球的增长率与实奇点位置检验只排除了相应简化。[完整物理推导](continuation_015/spatial_boundary/PROOF.md)

M89 的 F_j=(2π/k)A_j 均解析、互易且在全部分布上注入；相应 S_j=I+ikF_j/(2π) 酉。差核四维并含 δ_d，共同列恰为半径 1/k 声软球的物理列，第二算子仍未实现为障碍。M87 的有限刚体轨道结论限定 Rd=d；M88 保留趋近实频时不可丢弃的一阶边界缺陷。[完整研究报告](continuation_015/RESULT.md)

M87–M90 均已完成 fresh 核验及 root 全文 scoped 接受。M90 实际 exit 0、correct/0/0，结束于 2026-09-09T16:55:13.066142+00:00；root 已完整阅读全部 43 checks、11 references、6 memory、两位 helper 的 5 次完整 final 及 lead final。[M90 完整接受记录](continuation_015/runtime/M90_COMPLETE_READ_ACCEPTANCE.md)承载实际证据与导出回执。无新 Lean 证明；工程校验不裁决数学。[验证索引](continuation_015/VERIFICATION_INDEX.md)

[C014 冻结结果](continuation_014/RESULT.md)完整保留，包括半径 1/k 球对任意 admissible 竞争者的刚性及紧支撑源零球冠；一般源 CLOSED 仍开。HNS 2008 的逐点非解析条件与未读 2013 终版等来源界限继续保留。下一步精确研究输入见 [RESUME](RESUME.md)；上一滚动入口的原字节见[基线备份](continuation_015/baseline_controller/RESULT.md)。
