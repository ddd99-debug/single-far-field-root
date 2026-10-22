**C136：实际迹空间与二阶微分对称的接口**

2026-10-21｜原生 sub57｜ADVICE_ONLY。固定 PROBLEM、GUIDANCE、UNIQUENESS_ONLY、原单位 \(p\)、完整 CB 两壁、全 \(E\) 与 FF4。以下新增接口分析未经 verifier，不是事实或完成定理。

**判断。** C136 §8B 的共焦刚性不能直接移到实际迹像；本轮也没有得到一个实际非共焦、保全 \(E\) 的新有用算子。扩大精确交换类确有自由度，但缺口是明确的“完整迹约束下的算子核”问题，不能用有限维性代付。以下讨论 \(m=\dim_{\mathbb C}E>0\)；\(E=0\) 已由原入口排除。

**三个量词。** 记 \(N_-e=q_e,N_+e=r_e\)，始终来自同一 \(e\)。对 C136 的固定实 \(K=\operatorname{div}(C\nabla)\)，其中 \(C=A+|x-c|^2I-(x-c)(x-c)^T\)，令 \(w_\pm=(C\nu_\pm)_T\)。

- 对每个壁上的**任意**光滑 \(t\)，\(F_\pm t=0\)，其中 \(F_\pm=2w_\pm\cdot\nabla_\Gamma+\operatorname{div}_\Gamma w_\pm\)：逐点测试导数给 \(w_\pm=0\)，才进入 §8B 的共焦分类。
- 对**每个 \(e\in E\)**，\(F_-q_e=F_+r_e=0\)：等价于 \(K(E)\subset E\)。这已足以沿用完整源交织及特征多项式，不需要任意密度消缺陷。
- 只对**某个未知匹配 \(e\)** 消缺陷：仅得 \(Ke\in E\)，不保证 \(K^2e,\ldots\in E\)。从这个 \(e\) 反解系数，或压缩成 \(\Pi_EK\)，均不支付上一条；压缩仍留下 (8A.6)–(8A.9) 的完整余项。

C136 的 \(K\) 本身不是平面消去算子；其出口是 \(P(K)g_e=0\) 而 \(P(K)p\ne0\)。把“杀掉 \(p\)”强加给 \(K\)，会换掉已接受证明的机制。

**完整主符号和低阶项。** 先限定为全空间光滑、阶数至多二、满足 \([L,Q]=0\) 的精确交换类，允许复系数。写 \(Q=C^{ij}\partial_i\partial_j+B^i\partial_i+a\)，逐阶交换给
\[
 \partial_{(i}C_{jk)}=0,\quad
 \Delta C_{ij}+\partial_iB_j+\partial_jB_i=0,\quad
 \Delta B+2\nabla a=0,\quad\Delta a=0.
\]
欧氏 Killing 二张量由平移、旋转的对称积生成（[常曲率范围及引文](https://arxiv.org/pdf/2312.16518v1)，§1）；结合上述方程，完整形式为
\[
 Q=\operatorname{div}(C\nabla)+X\cdot\nabla+c,\qquad
 X=b+\Omega x,\quad\Omega^T=-\Omega,\quad c\text{ 常数}. \tag{1}
\]
\(C\) 至多二次，包含混合平移—旋转项，不限于 C136 子族。低阶项不能任意调成依赖未知密度的函数。[S4] 这些生成元的有限词保持 C136 §7A 的完整出射展开。原平面条件是完整多项式恒等式
\[
 p^{-1}Qp=-k^2d^TCd+ik(\operatorname{div}C+X)\cdot d+c=0. \tag{2}
\]
它不给壁条件。仅要求 \(LQ=Q'L\) 的更宽解空间对称、模 \(\phi L\) 的分类，未在此作穷尽结论；不把 (1) 冒称所有消去算子。

在完整壁上置 \(\lambda=\nu^TC\nu\)、\(w=(C\nu)_T\)、\(W=D_\Gamma\nu\)。零 Dirichlet Helmholtz 场的完整缺陷为
\[
 \gamma Qu=F_Qt,\qquad
 F_Qt=2w\cdot\nabla_\Gamma t+
       (\operatorname{div}_\Gamma w+X\cdot\nu)t. \tag{3}
\]
其低阶系数原为 \(\operatorname{tr}_T(CW)-\lambda H+(\operatorname{div}C+X)\cdot\nu\)；Killing 方程才给上述散度形式，不能只检查主符号。

完整源也须保留。若 \(\gamma(Q-\lambda L)u=T_Qh+F_Qt\)，则
\[
 T_Qh=(C_T-\lambda I_T):\operatorname{Hess}_\Gamma h
 +[(\operatorname{div}C+X)_T-2Ww]\cdot\nabla_\Gamma h
 +(c-k^2\lambda)h.
\]
以不取复共轭的形式转置定义 \(D_Q=(T_{Q^t})^t\)，全迹分解转置及跳跃项给
\[
 Q(t\delta_\Gamma)=(D_Qt)\delta_\Gamma
 +\operatorname{div}(\nu F_Qt\delta_\Gamma)+L(\lambda t\delta_\Gamma),
 \qquad QS_\Gamma t=S_\Gamma D_Qt-\mathcal D_\Gamma F_Qt. \tag{4}
\]
\(\mathcal D\) 沿用 C136 双层符号；两壁的接触项、双层及相关密度全部在内。(1)–(4) 是本次推演，未继承原审查。

**有限迹尚缺的刚性。** 在实基 \(e_j\) 的某一壁迹 \(t_0\ne0\) 的开片上，C136 的有限迹消缺陷只推出
\[
 \operatorname{div}_\Gamma(t_0^2w)=0,\qquad
 w\cdot\nabla_\Gamma(t_j/t_0)=0\quad\text{对所有 }j. \tag{5}
\]
这是加权面积输运与迹比值守恒。若两个比值的切向梯度在稠密集独立，便能令 \(w=0\)，接回 §8B；但全 \(E\) 有限和边界唯一延拓都不给此秩。复维数二时，实基仅有一个比值；更高维也不自动满秩。反过来，(5) 欠定不证明新几何存在：这些迹必须实现同一全壳场，并满足原 (4.7) 的双壁相关性，不能自由指定 \(q/r\)。这准确定位了现有刚性证明的缺口。

**不循环的筛选及消费者。** 对 (1) 选固定有限基 \(Q_a\)，对完整 \(E\) 选正交基 \(e_j\)，把
\[
 B_a e_j=(F_{Q_a,-}q_{e_j},F_{Q_a,+}r_{e_j})
\]
在两整壁的平方范数对所有 \(j\) 求和，组成 Gram 矩阵 \(H\)。其系数核恰好筛出 \(Q(E)\subset E\)，输入只依赖固定几何、\(k\)、全 \(E\)，不依赖未知匹配向量。再用 (2) 筛出 \(\mathcal W\)。反设有匹配 \(e\)，则每个 \(Q\in\mathcal W\) 使实际 \(QU_-=Qs_-\) 出射且完整内壁为零，外域唯一性给 \(Qe=0\)。真正有用的条件是
\[
 E\cap\bigcap_{Q\in\mathcal W}\ker Q=\{0\}. \tag{6}
\]
这是独立定义的有限表示条件，未把 \(g_e=p\) 放进定义；但没有输入保证任意 CB 几何满足它。\(L\in\mathcal W\) 杀掉全 \(E\)，完全无用；恒等算子也不给 C136 型分离。

保留 C136 的另一出口时，不强求 (2)：若 \(H\) 的核中有 \(Q\) 的二次齐次主张量 \(C_2\) 满足 \(d^TC_2(x)d\not\equiv0\)，全 \(E\) 特征多项式 \(P\) 的最高次作用为
\[
 p^{-1}P(Q)p\text{ 的 }2m\text{ 次项}
   =[-k^2d^TC_2(x)d]^m\ne0.
\]
完整源交织遂给分离。此为可核的充分接口，**未声称一般原对存在这样的 \(Q\)**。扩大类已有共同旋转壁上的旋转平方等例子；它们属于已付共同对称机制，不计本轮一般增量。

本轮不推荐另派“列更多算子”的 worker。具体障碍是：尚不能由同一实际两壁的完整迹证明 \(H\) 有有效核，亦不能把 (5) 提升为满秩刚性。若把坏核或 (6) 的排除直接定义成所求分离，便没有输入。C137 固定参考测试／独立预算不重证；80586、R019 含平滑余项的 entire 族完整保留，这里只筛纯 \(p\)，不作万能 entire 不相容断言。未涉及 C142 延拓或 Q 谱端点。

---

**来源、审查身份与真实读取范围（不计正文）**

- **S1｜固定本项目原件。** 只读 materials/rethlas-history-20261021/repository.git。固定提交 e033c81f139f572fd8e09969dd8c5fcd89bba31f，路径 research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_136/activations/20261014T200122Z/publication/archives/final_001/files/math/PROOF.md **全部 1–488 行**，含 §2／2A、完整 §§3–7A、§§8A–D。§2 明记 B29 REUSE；§§8A–D 是后加 AUTHOR_RESEARCH，尤其 §8B 不是原接受定理。ROOT_RESULTS_INDEX.json 仅检索定位，不计全文。
- **S2｜实际接受包。** 同镜像，提交 57502bb80d840f137bd51ef540066b5e5cbd50a4，相同 continuation/activation 前缀的 publication/archives/candidate_001/files/math/ 下 STATEMENT_PACKET_001.md 全文、PROOF_PACKET_001.md **全部 1–282 行**。提交 548303f4b1615bdeb6a3f3c0b7d6b4e4f83727ec，publication/archives/accepted_001/files/math/review_001/ACTUAL_RESPONSE.json、FINAL_PACKET_BINDING.json 全文。原 verdict **correct，critical_errors=[]，gaps=[]**，仅 packet001 (A)–(C)。绑定 S/P SHA256 分别为 fd03490f3bc453e44df07d3809dc826f155d901cdebf975eb22c5c10074768b4、a604801e6c013cb77c949f83db59a77a81f228ec463e5a0c604edf9c832ada9f。原审查涵盖 Foundation F 与 §§3–7A；没有覆盖本报告 (1)–(6)。本轮未重读独立 dependencies 包全文。
- **S3｜防重复与边界。** PROBLEM.md、expert_guidance/GUIDANCE.md、PORTFOLIO_AFTER_EXPANSION.md、literature/notes/N_affine_remainder_architecture_20261021.md 全文；OPERATOR 当前授权／偏好，历史长段未计全文。定向检索本项目公开 control/literature/math-main/ROUTES；GM 查询 C136、second-order symmetry、conormal trace jet rank，未发现已完成本接口的条目，不声称全历史穷尽。80586ba8c9e84cbe 由 fact_get 读完整陈述及空前件，未重读证明；其 (H) 是条件，不宣称提供实例。R019、C137 原审查身份依用户基线及既有阅读卡保留，不重复证书或预算调查。
- **S4｜窄文献核对。** Boyer–Kalnins–Miller，*Symmetry and separation of variables for the Helmholtz and Laplace equations*，Nagoya Math. J. **60** (1976), 35–80，[出版原文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1623E1FABB6D168ADEE3FE12DA0262A4/S0027763000017165a.pdf/symmetry_and_separation_of_variables_for_the_helmholtz_and_laplace_equations.pdf)：实际读 pp.35–39，尤其 §1 的平移／旋转生成元、对称积、平凡 \(\phi L\) 及解空间定义；未读后续分离全表，不以其商空间维数证明本报告分类。Matveev–Nikolayevsky，[arXiv:2312.16518v1](https://arxiv.org/pdf/2312.16518v1)，实际读 §1、pp.1–2，核对常曲率 Killing 张量可分解的范围；其新定理针对其他对称空间，未调用。Thompson 1986 原证明未成功取得，不冒称已读。式 (1) 的低阶补全及 (3)–(6) 的实际壁接口是本报告的自由推理，不是这两文已经证明的 CB 结论。

仅写本报告；无 actor、fact_submit、数学计算、私有记忆读取、共享控制／GM／事实图修改或外部发布。自然返回。
