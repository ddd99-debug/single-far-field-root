# X：部分边界 jet 的定量传播范围审查

2026-10-21；原生 sub58 接续；ADVICE_ONLY／UNIQUENESS_ONLY。固定单位平面波、两完整原壁、全谱及完整 forcing。下文为文献适用性判断，不是新 fact，也不认证 B11。

**本次两篇原文均不能支付 X 所需的至多多项式放大。** 它们分别揭示完整 Cauchy 数据和未观测分量初值的必要位置。此结论限定于实际核读的定理与证明，不声称所有可能的部分观测理论均不存在。

首先区分数据。这里的 \(a_{i,\ell}(s)=\partial_r^\ell q_i(s,0)/\ell!\) 是壁面 conormal 函数沿交线的有限横向 Taylor 系数；\(r\) 在壁面内横越交线。即使这些低阶系数的全部 \(s\)-jet 都 flat，仍未给出二维壁面开片上的完整 \(q_i(s,r)\)。高阶 \(r\) 项可以承担全场有限阶。接受事实 `2c98210dc59fde04` 已保全场非 flat；它没有给低阶投影的下界。`d7d67e80115d22f9`、`c199c6b3b0cd3c89` 的 regular-C 端点坐标与辐射幂次也不能移给 simple-C。

**完整 Cauchy 定量估计。** Alessandrini–Rondi–Rosset–Vessella 的 Theorem 1.7，对实对称一致椭圆、三维时主系数 Lipschitz、零阶项有界的方程，在具有正尺寸的开边界片 \(\Sigma\) 上给定完整 Dirichlet／conormal 数据，并保留 \(f+\operatorname{div}F\)。对满足其几何条件的内子域 \(G\)，有

\[
 \|w\|_{L^2(G)}\le C(\varepsilon+\eta)^\theta
 (E_0+\varepsilon+\eta)^{1-\theta}.
\]

其中 \(\eta\) 是原文 (1.25) 的完整 Cauchy 范数，\(\varepsilon\) 是 (1.29) 的完整源范数，\(E_0\) 是全域先验界。§6 的决定性步骤是：用全部 Dirichlet 迹构造延拓，再把全部 Neumann 边界泛函写入延拓后的 \(H^{-1}\) 源；Theorem 6.2 的源界明确为 \(C(\varepsilon+\eta)\)。它没有从有限个曲线 jet 恢复该边界泛函。[原文 v1](https://arxiv.org/pdf/0907.2882v1)

对 X，零 Dirichlet 迹已经具备，但完整 Neumann 迹不 flat：被保留的高态正进入它。若只延拓低阶 Taylor 多项式，截去的余项会重新进入 PDE／壁面强迫，不能放进“已小”的误差。该定理的常数还跟踪观测片尺寸、内域距离与椭圆下界；不能把开片收缩成曲线后保留同一常数。其全域 Theorem 1.9 仅给对数模量，也不能仅凭输入 flat 推出输出 flat。这里缺的首先是正确观测量，并非全场 SUCP 的强度。

**真正的部分分量定理。** Cheng–Liu–Wang–Yamamoto 的 Theorem 2.3 针对二维齐次各向异性弹性系统，除强椭圆性及其全局 UCP 假设，还要求局部
\[
 D_{\rm el}=(a_{1212}+a_{1122})^2-4a_{1112}a_{1222}>0.
\]
它以 \(u_1=0\) 在一个开子域为输入，同时要求另一分量在一点满足
\(u_2=\partial_xu_2=\partial_yu_2=\partial_x^2u_2=\partial_y^2u_2=0\)，才推出整向量为零。§3 将另一分量化成超定的双曲／椭圆两式；上述点 jet 消掉 Riemann 表示中两条特征线的初始自由度，随后才调用整向量 UCP。并非“一个分量消失即可”。作者 §5(3)、(5) 将定量估计及边界观测版本分别列为后续问题；本定理没有所需传播常数。[原文 v2](https://arxiv.org/pdf/1903.11930v2)

这解释了它为何不闭合 X：低态不是同一开流体域中的完整分量观测；高态的端点 jet 恰是不能预设为零的数据；完整受迫三角塔也未被识别为该弹性系统。证明的变量变换用到判别式严格正及 Jacobian 可逆；即使量化其方法，也必须追踪这些逆界。一般上界型光滑范数不会自动支付它们。

原 Helmholtz 算子在光滑壁上仍非特征，不能说“twist flat 使原 PDE 失去椭圆性”。退化发生在**抽取部分 jet 后**：原始行含 \(K_j\tau\partial_s z_j+\cdots+F_j=0\)，正规化需支付 \(1/\tau\)。同一固定光滑壁的有限阶上界控制未除法系数，却不给这个逆量的多项式界。simple-C 的 \(C(s)\sim c_1s\) 只处理零弧标量方程，不能取代右侧的 \(\tau\)；该标量受迫方程还保留齐次自由常数。

B11 候选的 \(n=6\) 比较正体现这一点：flat minor 与有限阶高态之间的完整系数组合须超多项式增长，而未除法的完整低态载荷 \(F_6\) 仍 flat。这不表示完整物理源 flat。整向量 Carleman 或全场 doubling 控制整个解的范数，不会自动给其低阶投影的最小奇异值下界。保留原源时，局部化还带完整 annular 载荷；上述 Cauchy 证明只会把它计入，不能删除。这里没有把受迫系统换成齐次，也没有以解析／Gevrey 正则性支付逆界。

**新 worker 任务：目前不能形成。** 所读定理没有提供独立于既有缺口的可核输入；下发“证明部分 jet 多项式传播”只会重述旧的低态观测不等式。本次不为 B11 重推、高阶起源或整件 gate 排队。C095 的解析宽度、C137 的参考壳预算以及 R019 不具本 X 入口的历史边界均保持不变。

**来源与实际读取范围**

- 先读 `PROBLEM.md`、`expert_guidance/GUIDANCE.md`、`control/launch-20261021/X_SIMPLE_C_NEXT_INPUT.md`、`literature/SURVEY.md` 全文；`OPERATOR.md` 读取当前授权／偏好，未将历史长段计为全文。未重读 C095/C137/R019 原稿，其范围沿用用户基线与入口卡。
- 原生 `fact_get` 实读上述三份接受事实的完整 statements，未请求其 proofs。原生 `gm_get(f1d01598aa4935d7)` 确认 `status=unverified, fact_id=null`；本地 B11 `WHOLE_SIMPLE_C_ENDPOINT.md` 实读 statement 1–293、§6（626–717）、§7 开头原 conormal 映射（726–762）、§9（990–1127）、§10（1128–1176）。未逐项复核 §14 的 W5/F4/F6 重构，未声称 B11 已接受。
- SURVEY/GM 去重：全文 SURVEY 未列以下两篇；两轮机制查询及精确题名／编号查询未命中其既有适用性卡。命中 GM `e47fc505de527928`、`a48ab8ea9d5868ec`；前者取全文载荷后实际读身份／范围、§7 及 §8 开头，后者仅读搜索摘要。旧 B04 的全场 doubling 与未证 (7.3) 已明确分开，本卡不再提议同一证明任务。搜索未命中不等于库中绝无相关条目。
- G. Alessandrini, L. Rondi, E. Rosset, S. Vessella, *The stability for the Cauchy problem for elliptic equations*, [arXiv:0907.2882v1](https://arxiv.org/abs/0907.2882v1)，2009-07-16；Inverse Problems 25 (2009), 123004，[DOI](https://doi.org/10.1088/0266-5611/25/12/123004)。实读 §1.7 定义／条件、Theorems 1.7、1.9，§6 的延拓几何开头、Lemma 6.1、Theorem 6.2 及完整证明、Theorems 1.7、1.9 的证明与 Remark 6.5（PDF pp.8–13、42、44–48 的相关段）。未重读三球定理的前置证明；没有将该文综述到的其他定理计为已读。
- J. Cheng, Y. Liu, Y. Wang, M. Yamamoto, *Unique continuation property with partial information for two-dimensional anisotropic elasticity systems*, [arXiv:1903.11930v2](https://arxiv.org/abs/1903.11930v2)，2020-02-05；Acta Math. Appl. Sin. Eng. Ser. 36 (2020), 3–17，[DOI](https://doi.org/10.1007/s10255-020-0910-y)。实读 §§1–3 全部（PDF pp.2–9，包括 Lemma 2.2 的矩阵铅笔局部 Lipschitz 特征对与非奇异条件）、§4 开头及 §5（pp.11–12）。未逐例核读 §4 其余部分，未追读其引入的全向量 UCP 原证明。正文对逆常数的判断是对所读证明的适用性分析，不是该文额外的定量定理。
- 两份 arXiv 当前页分别显示 v1、v2 为最新；定向勘误检索未发现相关条目。发表全文未另行取得核对：第一篇 DOI 浏览被 robots 拒绝，第二篇期刊页仅取得检索记录。定理服务两次检索返回的相关性不足，已转公共 web 原文；未将它解释为不存在定理。另有边界 doubling／非线性系统搜索命中只作筛选，未读全文、未作承重引用。
- 新下载及一次提文存于 `literature/papers/0907.2882v1.pdf/.txt`、`1903.11930v2.pdf/.txt`。未启动 actor、提交 fact、作数学计算、访问工人私有记忆或修改控制／GM／事实图；除来源文件外仅写本文。
