# C141 最终数学结果

本轮完整目标 **T_pro_all 获得解析非形式证明，并由全新独立原生 Rethlas 上下文审查返回 correct**。准确陈述如下。

固定任意 k>0、c∈R³、两条彼此独立的单位方向 b,d，以及 a_parallel>a_perp>0。E 是中心 c、轴 b、相应半轴的长旋转椭球。对同一个系数一平面波 p(x)=exp(ik d·x)，任意任务所定合法光滑 CB 竞争障碍 D 若具有与 E 相同的完整复远场，则 D=E。d 可以轴向、斜向或垂直于 b。竞争者不预设嵌套、包含焦线、共焦、椭球、旋转对称、解析、近参考、凸、星形或简单谱。

## 相对于 C140 的实际增量

1. 全部 (n,m)，包括 |m| 与 n 同阶，使用同一实际平面波的角系数。证明联合阶乘尾、复二次曲面 Q 上的角增长与全部固定阶导数尾控制。
2. 从带精确阶数权重的 Hankel 递推构造出射径向解。先证明逐模在共同外圆上的收敛和出射单值性，再用固定实际正问题、含 m²/P 的完整物理提升和缩放 ODE 取得真正联合的径向界。没有把固定 m 的常数当作全阶常数。
3. 在整个 (C\[-1,1])×Q 上先定义 W 与 W^sharp，再限制到同一复直线。保留非零 h(z)=sqrt(z²−1)−z 相位；以实际完整全场支付 C140 紧切口曲线引理的增长、有界性与所有切口端假设。
4. 从实际共同壁的两个真实参数复化得到完整复二维零超曲面，随后使用 Q 的两族直线强制径向坐标恒定。没有推出未知壁轴对称，也没有令各 m 投影分别在未知壁上为零。
5. 对同一个任意 d，重新证明完整第二共焦零壁的能量—高模截断—远场矛盾。该步骤不是扩大 C048 轴向标签。最后在竞争者自身去焦段外域中比较，覆盖所有焦线位置并闭合整张边界与整个材料。

完整证明：[PROOF.md](https://github.com/ddd99-debug/single-far-field-root/blob/83e882173d92252065ae4c7838258b69c2acd679/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_141/activations/20261015T134639Z/publication/archives/candidate_001/files/math/PROOF.md)。准确依赖：[DEPENDENCIES.md](https://github.com/ddd99-debug/single-far-field-root/blob/83e882173d92252065ae4c7838258b69c2acd679/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_141/activations/20261015T134639Z/publication/archives/candidate_001/files/math/DEPENDENCIES.md)。
证明 54888 字节，SHA-256 `1af9a80047b59f0c72e6bfe2e7985200fda8844f9d7fa62c319767d75235fb24`。

## 证据与边界

独立原生运行 `20261015T142551Z_9c50344c4b8e`，上下文 `01a13ff4-8b2f-7203-89dc-941a5814a011`；HTTP 返回记录时间 `2026-10-15T14:43:21.521416+00:00`。实际 verdict 为 correct，critical_errors 与 gaps 均为空。API 返回和原生 verification.json 语义相同，请求与全部新证明字节绑定未变化。完整承重历史原件实际提供给该新验证上下文；旧 verdict 未当作新前提。

证据等级为 **RETHLAS_VERIFIED 非形式证明**，不是 Lean 证明、外部专家认可或世界首次性声明。精确有限递推检查只作符号诊断。Horizon 启动权限为 false，本轮没有形式化启动，也未改变权限。原先工具拒绝、不可用的 Python 别名、替代的精确来源哈希核对均保留原记录，不混为数学拒绝。

C140 的轴向限定结论、C048 原接受范围和所有旧证据不改。新覆盖是“任意固定方向照射的长旋转椭球参考障碍，对任意题定光滑 CB 竞争者”。不是任意两件非球形障碍的唯一性；扁椭球、三轴椭球和一般参考障碍不在本定理内。

**一般 N、X、CB、SC 仍 UNRESOLVED。** 本次独立审查未识别 T_pro_all 内部未证箭头。推广到一般 CB 的首个未证连接是：一般非可分离真实原场，是否具有足够的全局复延拓、角增长及整壁共同零集刚性。当前证明没有提供该推广。

唯一后续决定：冻结本限定定理；仅在新授权下评估上述一般参考场接口。本轮不研究该后继，不自动 C142。旧 Goal 保持 paused；实际线程和进程状态另见 FINAL_RUNTIME_STATE_INDEX.json，不能由这段文字推定。

全部对象的固定提交、逐文件 SHA-256 与引用位置见归档 OBJECT_INDEX.md 和 MANIFEST.json。待审原 RESULT/REVIEW_READY 保留原字节；本文件及 ACCEPTANCE.json 记录后续真实验收。上传、CI 和局部符号核对不构成数学晋升。
