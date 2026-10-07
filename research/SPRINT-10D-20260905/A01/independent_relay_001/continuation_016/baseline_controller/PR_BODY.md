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

本 PR 继续 A 原作者分支至 C015，保持同一固定 k>0、d、系数一平面波、完整复远场及原始三维光滑声软完整类别。数学目标 UNRESOLVED；最后实际 Goal UI 状态 paused，未更改。

本轮给出由完整远场系数定义的有限外包半径，对所有同数据竞争者有效，没有竞争者尺寸先验。粗糙填充差异域的真实 H¹₀ 构造与谱估计给出体积下界 3π²/(2√2 k³)，从而限制差异分支数及严格嵌套链长度。局部法向图唯一性的 endpoint 已是经典结果；数据外包球、局部离散和有限嵌套链仍不足以证明全纤维有限或唯一。非嵌套差异须保留公共外域空腔，缩小零球壁的穿孔域构造不是物理反例。[完整几何证明](continuation_015/geometric_boundary_assembly/PROOF.md)

物理应力推导保留完整加权恒等式，并证明全部指数牵引量 B_D(τ,ω) 确定障碍。第一条缺失桥仍是“同远场 ⇒ 全部 B 相等”；有符号体积能量差不能被丢弃。M89 的解析互易 F_j=(2π/k)A_j 各自在全部分布上注入，相应 S_j=I+ikF_j/(2π) 酉，却有包含 δ_d 的四维差核及精确真实球公共列；第二算子没有构造成障碍。这是对抽象推理的反测试，不是原题物理对。[完整分布与 Cayley 证明](continuation_015/distributional_and_cayley/PROOF.md)

M87 的对称及有限刚体轨道结论限定 Rd=d；M88 精确展示复频率趋近实频时的一阶边界缺陷。M87–M90 均已完成 fresh 核验及 root 全文 scoped 接受，M90 实际 exit 0、correct/0/0。[M90 完整接受记录](continuation_015/runtime/M90_COMPLETE_READ_ACCEPTANCE.md)承载实际证据与导出回执。[研究报告](continuation_015/RESULT.md) · [验证索引](continuation_015/VERIFICATION_INDEX.md)

[C014 冻结结果](continuation_014/RESULT.md)及其[验证记录](continuation_014/VERIFICATION_INDEX.md)完整保留：具体半径 1/k 球对任意原始 admissible 竞争者的刚性不能提升为全类唯一；严格位于 H 以下的紧支撑源零球冠不是物理反例，一般源 CLOSED 仍开。HNS 2008 每点非解析条件与未读 2013 终版、Liu–Sun–Zhang v1 与未读期刊终版继续分开。相位/单极子重推和经典局部 endpoint 不计新突破。

无新 Lean theorem build；可见 Astra/ultra，backend UNVERIFIED。B 暂停且未操作；controller reset 兑换零次，无安装、升级、购买或合并。上一滚动 PR 说明见[原字节备份](continuation_015/baseline_controller/PR_BODY.md)。精确发布 HEAD、未改动的原 policy 检查、CI 和远端回读状态，由实际发布回执及同一 Issue 的集中评论承载；本冻结正文不预写未来提交或成功结果。
