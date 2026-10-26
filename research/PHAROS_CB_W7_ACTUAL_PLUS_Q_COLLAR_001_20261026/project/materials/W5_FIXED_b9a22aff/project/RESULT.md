# W5 阶段结果：唯一审核拒绝，保留部分候选后收束

本轮没有新增 verifier-accepted fact，无条件第二次实际减半仍未证明。阶段分类为 **W5_NO_NEW_CARRYING_ESTIMATE**，这里准确表示“没有新增获接受的承重定理”，不表示没有形成数学候选。整体状态仍为 **CHECKPOINT**，一般 CB 未解决。

## 实际审核与拒绝原因

唯一原生调用于 2026-10-24 14:43:52 UTC 派发，14:56:44 UTC 返回：`accepted=false`、`verdict=wrong`，一项 critical error，`gaps=[]`，没有 fact_id。实际 run 是 `20261024T144352Z_21b1f3f0adeb`。完整 MCP 返回保存在 [RAW_TOOL_RETURN.json](archives/mathematics_001/review/RAW_TOOL_RETURN.json)；原生报告来自 `verifier/runs/20261024T144352Z_21b1f3f0adeb/verification.json`，其原字节保留在 [数学包](archives/mathematics_001/RESULT.md) 的 review/ 中。没有第二调用或修复重投。

拒绝点位于提交附录 component 14 的历史 W3 PROOF §9、式 (9.1) 后一段。该段以 “the exact logarithmic comparison in the task” 作为数学依据，违反核验器 P1 的任务文本不得充当数学来源规则。规则被应用到整份提交正文，包括附入的历史证明。**main 选择将完整 W3 证明放入实际提交附录，其中含未被本轮消费的 §9；这是本轮提交组织的责任。** 原始文件复制无误，哈希一致不能消除其中的引用问题。

报告明确说明，这一拒绝不主张本轮新增 W5 部分估计为假，并逐项讨论了新的误差界、归一化、条件半块、独立安全/费用和两端点后继构造。但这些有利讨论不能替代实际 `wrong` verdict，也没有产生可复用的部分事实。原稿的 AUTHOR/UNVERIFIED 状态保留。报告中的修复建议原样归档，本轮不执行；审核返回即是预先约定的阶段出口。

## 形成了什么候选

候选在同一冻结实例和 W4 精确历史接口范围内，从原 W1 同时保留的两个选择器推导

    sup_t ||epsilon_t||_Y <= S min{eta/16,1/32},
    e_in >= 203S/1920,
    ||R_in||_Y2/e_in <= 1920 A_obs,in/(203S).

最后一式改善当前实际 quarter-target 控制价格中的归一化输入，保留原完整逆、图册、核与传播价格，未证明有用步幅可负担。它仍是这次未获接受整包中的作者候选。

若原冻结 eta<=1/2，候选在 `t_star=1-b eta` 给出正残差第二减半、实际 -f_a 响应方向、独立路径安全、有限终止、新增 Eulerian 费用上界 `(2/5-b eta) C_src,m`，以及该端点单独构造的有限内体后继步。**没有证明当前实例满足 eta<=1/2。** 对一般 eta，另一端点 `t=1` 的候选只给出正残差和有限内体后继资格，新源段费用上界 `2 C_src,m/5`，不宣称相对 e_in 再减半。旧 e_W2 仅用于原已付光学余量的比较。

完整条件、状态表、资源变化、读取记录和未付式均保存在 `originals/final_candidate/`；原始 max/max2/max3 稿和助手意见保存在 `drafts_advice/`。新端点价格可能恶化；没有把有限常数升级为低成本固定进展或无限尾项可和性。

## 真正尚缺的物理桥梁

一般实例仍需支付实际源族的带符号横向/加载比较。令 `p_parallel=(R_in,l)`、`z=R_in-p_parallel l`，`d_t=epsilon_t-epsilon_(3/5)=d_parallel l+d_perp`，则所需式为

    (p_parallel-S(t-3/5)+d_parallel)^2 + ||z+d_perp||_X^2
        <= e_in^2/4,

并须保留正残差和合格实际端点。完整固定加载 resolvent 与同根 lift/load/Gram 恒等式定位了该量；C0 误差界或有限导数常数尚未支付它。抽象常误差例子只是标量证书不充分，不是物理源族障碍。

另一具体提议从 D_src(1) 修正固定外体偏移 Q，需要 `||C_corr-Q||_Y<=S/48`，同时支付真实路径的 Schur/原根、q/支撑图和后继资格。住房 collar flow 的几何与费用表达式本身不证明这些响应/安全行。普通目标伴随探针也未支付安全额度内足够的有效增益和独立的有限非线性误差。没有当前 B 下超过 e_in/2 的物理排除下界。

## 证据范围与后端交接

提交 statement 与作者原文逐字节相同；proof 保留作者原文的逐字节前缀，再附明确标记的范围/依赖/来源。保存了原始作者引用 JSON 与 main 仅增加来源清单链接后的提交 JSON，具体差异见 `submission/EXTERNAL_REFS_AUGMENTATION.json`。JSON 解码后的 statement/proof 与保存的提交文件原字节相同。由于本次被拒绝，**没有新事实回读，也没有可声称的 accepted-field 原字节/归一化一致性结果**。历史 W4 的真实 accepted/correct 及其原始/归一化区别保留；历史源 native 登记仍为 BLOCKED。

提交 payload SHA256：`e687f40bcb8fbf78940290d0f62b3c2291dce86ea40056a279ae949d78e52fae`。真实返回 SHA256：`58eea44d6de3bb5be0761cca5245dc86606c227df7d63a2043612e35592d5741`。原生 verdict JSON SHA256：`a7ff9b14878f3b330e5c48cf45f93c3a11d214b3911966a63f472c5ccdc7f22d`。没有数值散射或形式化认证。

后端建议：把这一完整拒绝记录和未付物理桥梁交根协调。若另行授权只挽回部分结果，应先处理该历史段落在实际证明中的引用责任，保留归档原字节，并明确区分必要来源段落和未消费的历史材料；审核器给出的建议不是本轮继续工作的许可。若另行授权推进主目标，应选择当前 eta 条件或实际带符号响应/安全估计这一具体问题。**不自动启动 W6、重审或新的广泛传输计划。**

本文件是数学/审核状态，不是停止或远端归档成功回执。main 完成此包及 checkpoint 后原生暂停本阶段 Goal；专属无模型 guard 执行真实停止，再由已授权 ops 私有追加归档。终场实际状态分别见项目 `control/GOAL_PAUSED_READBACK.json`、`control/STOPPED.json`、`control/TERMINAL_COMPLETE.json` 或真实错误记录。其他项目和旧 Goal 保持原状态。
