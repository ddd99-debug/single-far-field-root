# 实平面相位／电流架构审计

2026-10-21。范围：固定 PROBLEM.md、当前 GUIDANCE、R017 供应祖先与公开原始文献。本文是探索性架构意见；**没有原生 fact_id，没有新证明或新的独立验收**。未启动角色、操作 workers、修改共享 stores、运行数学计算或构造物理反例。

**判断：本次没有找到与 W、M 实质独立、且能支付一般唯一性缺口的相位／电流机制。** 历史已经把非嵌套完整单元推进到“实际场必有孤立有指数涡旋”，并保留相位周期、零墙集中项和实际源剪切恒等式；缺少的是固定单平面波对这些对象施加的额外不相容性。有限实际原纤维也没有变成单点的延拓桥。以下没有把这种未找到解释为数学上的不可能性。

**证据与读取范围。** H2＝两份实际独立非作者在指定范围重建；H1＝一份限定非作者重建；A＝作者推导／诊断；L＝本次读到的外部原文。均不是本项目事实。先读了 [接口史](history_r017_interfaces.md)、[架构备忘](../../control/ARCHITECTURE_NOTES_20261021.md)、[M 审计](m_boundary_control_audit.md) 和 [SURVEY](../SURVEY.md)，再窄读下列 Git 对象，未把历史入口的 PASS 扩展到邻接结论。

供应库为 materials/rethlas-history-20261021/repository.git。下表路径以 research/CB2D_UNIQUENESS/rounds/ 开始；H17＝a3331d9111f12cbdccee1ec8171929016b26866d，H01＝ce7d35d53c1c7ead4963a728ad03423a3107dbb8，H16＝43412bc6f74a28d98507c17b6289978d88bbb53f。

| 键 | 精确来源与本次读取边界 |
|---|---|
| P1 | H01:R001/results/math/C/STREAM_VORTEX_PROPOSITION.md 全文；实际 results/reviews/pde_review/FIRST_REPORT.md 与 physics_review/FIRST_REPORT.md 的 S4 承重部分。H2 仅限该范围。 |
| P2 | H17:R006/results/lanes/C/C002_PHASE_ENERGY_AND_ZERO_SET.md 全文。下述周期／能量诊断按 A；本次未取得它的独立验收依据。 |
| P3 | H17:R017/input/references/R016_P002.md 全文及 R016_REVIEW_SCOPE.md。后者**没有整篇接受 P002**；其新正规化、电流剪切及合并诊断按 A。 |
| W | H17:R017/input/references/R016_C001.md，重点 §7；H16:R016/results/frozen/R_002/R002/TARGETED_REVIEW_002.md 的 §§1–5、7–8。H1；历史圆源证书未重跑。 |
| R | H17:R011/results/COORDINATOR_PHASE_CUT_001.md 全文，A。 |
| N | H17:R005/results/lanes/A/PHASE_AND_CURRENT_PROBE_002.md 的 §§1–3、5–7及 §4 相关失败接口；H17:R010/results/coordinator/SOURCE_PHASE_DEDUP_001.md 全文。A。 |

**必须保留的对象。** \(U_j=u_j+iv_j=p+s_j\)，\(p=e^{ikd\cdot x}\) 的系数为一，\(q_j=\partial_{\nu_j}U_j\) 是实际源。令 \(E\) 为共同外域的无界分支，\(\Omega=\mathbb R^2\setminus\overline E\)，\(Q_j=G_j\setminus\overline E\)。场只先在 \(E\) 相等；隐藏有界共同流体仍分别留在完整 \(Q_j\) 中，不能在那里认同两场。完整单元为有限分段光滑 Jordan 域；必须保留其完整实 Dirichlet 核，不能附加重数上界或截成二重。R001 几何与 R013 有限性是既有 H2 成果，本次不将其列为新进展。

**历史实际走到哪里。**

1. **流函数及真正涡旋，P1，H2。** \(j=u\nabla v-v\nabla u\) 的零延拓全局无散，故有单值流函数；这不使相位单值。本文用 \(j=J\nabla\psi\)，\(J(x,y)=(-y,x)\)，与 P1 的 \(\Psi\) 相反。真流体内部任一流函数局部极值必为孤立共同零点：两实相位的首个齐次调和项同阶 \(m\)、线性独立，局部相位指数为 \(m\operatorname{sign}\delta\ne0\)，其中 \(\delta\) 是首项系数行列式。证明只在 \(U\ne0\) 处使用 \(\operatorname{div}(|U|^{-2}\nabla\Psi)=0\)，没有跨零点最大值原理。
2. **完整非嵌套结论，P1，H2。** 将两流函数在 \(E\) 对齐后，完整外包壁及每个非空完整 \(Q_j\) 单元的全边界具有同一流函数值。单元内流函数非常数，所以**每个这样的实际单元内有上述孤立涡旋**。隐藏流体未删。严格嵌套环域只有在两壁流函数常数相等时才由同一论证强迫极值；这项相等没有得到。
3. **相位能量与周期，P2，A。** 假设实际嵌套零环，\(A\) 为完整环域，\(Z=\{U=0\}\)，则原单平面波排除局部恒相位，给出 \(0<E_{\rm ph}=\int_{A\setminus Z}|j|^2/|U|^2\le\int_A|\nabla U|^2<\infty\)。在正规截断 \(\Omega_\epsilon=\{|U|>\epsilon\}\Subset A\) 上，\(a=\operatorname{Im}(dU/U)\) 闭而未必正合，且 \(\int_{\Omega_\epsilon}|j|^2/|U|^2=\oint_{\partial\Omega_\epsilon}\psi a\)。只有另加“无内部零且两壁 \(q\) 处处非零”，才化为 \(E_{\rm ph}=2\pi m(c_{\rm out}-c_{\rm in})>0\)。远处相位次数零不支付 \(m=0\)。
4. **固定无穷远与壁面局部律，P3，A。** \(j=kd+O(r^{-1/2})\)，\(\psi=-k(Jd)\cdot x+O(\sqrt r)\)；它们未禁止有界回流。壁上取流体侧距离 \(t\)、\(\tau=J\nu\)、\(\omega=\operatorname{Im}(\bar q\,\partial_s q)\)，则 \(j_\tau=t^2\omega+O(t^3)\)、\(j_\nu=-t^3\omega_s/3+O(t^4)\)、\(\psi=c+t^3\omega/3+O(t^4)\)。即使写 \(q=pQ\)，仍有 \(\omega=\operatorname{Im}(\bar Q Q_s)+k(d\cdot\tau)|Q|^2\)，没有全壁符号。调和函数 \(h\) 在环域内壁为零、外壁为一时，\(\int_A j\cdot J\nabla h=\operatorname{Cap}(A)(c_{\rm out}-c_{\rm in})\)；这没有推出常数差为零或定号。
5. **正规化指数不能删墙，P3，A。** 对 \(\alpha_\epsilon=j\cdot dx/(|U|^2+\epsilon^2)\)，有 \(d\alpha_\epsilon=K_\epsilon\,dx\wedge dy\)，\(K_\epsilon=2\epsilon^2\det(\nabla u,\nabla v)/(|U|^2+\epsilon^2)^2\)。完整零边界单元满足 \(\int K_\epsilon=0\)。大圆上 \(U/p\) 接近一，因此相位次数零；这不等于内部涡旋指数总和零，因为零墙也可承载极限质量。P3 的既有非物理矩形本征场诊断显示：一个内部指数 \(-1\) 的涡旋贡献 \(-2\pi\)，其余 \(+2\pi\) 可集中在整堵零墙。它不是物理反例，也不是可删边界项的许可。
6. **源敏感剪切确实已经出现，但完整相消，P3/N，A。** 对 \(e\)，\((e\cdot\nabla-ik\,e\cdot d)U\) 纯出射；相应完整恒等式为
   \[
   S_D:=\int_{\Gamma_D}\operatorname{sym}(\nu\otimes\tau)\,\omega\,ds
   =\frac{k^2}{8\pi}\int_{S^1}(\theta\theta^T-dd^T)|F_{\rm old}(\theta)|^2\,d\theta .
   \]
   此处 \(\operatorname{sym}A=(A+A^T)/2\)，\(F_{\rm new}=e^{i\pi/4}F_{\rm old}/\sqrt{8\pi k}\)。横向分量正、纵向负，并非整张量正定。完整有界比较单元的对应张量为零；严格嵌套给 \(S_{\rm out}-S_{\rm in}=0\)，同远场本来就使两者相等。非嵌套须合并完整单元和隐藏部分，仍是相消。R010 已指出纵向相位剪切不是独立于既有辐射／压力公式的新约束。
7. **法向源绕数只支付完整 rank-two 子类，W，H1。** 若完整实核恰二维，法向对 \(\Xi=(\partial_\nu\phi_1,\partial_\nu\phi_2)\) 全壁非零且绕数非零，实际 \(q\) 全壁非零且绕数零，则 \(\inf_{c\in\mathbb C^2}\|q-c\cdot\Xi\|_\infty\ge\min|q|>0\)。历史精确 Bessel 圆环及有连续证书的圆源是已付例子。持续性只沿**已给定**的连续路径成立，且完整孤立二重核锁定、双方不消失。任意重数时系数是 \(2\times m\) 秩二矩阵，不是 \(GL(2,\mathbb R)\)；任择二重子空间，或反过来选实际两相位张成的平面，都不补全谱障碍。共同法向零、源零及谱簇变化不能忽略。
8. **有限相位分段不是全局排序，N，A。** 历史已处理有限阶 \(q\) 零点处 \(\bar q/q\) 的延拓、有限临界点与分段相位单调。它们没有给全壁同向单调或固定绕数；复化零分支上的另一比值也没有被证明等于该实壁比值。缺陷 \(qB-\bar q A\) 未由两个比值各自非临界而消失。P3 的闭合正规流线还有正的沿流向相位周期；正周期不是“全场无涡旋”。

**实相位商：不是新守恒量。** R（A）已在完整单元切 \(\{u>\epsilon\}\)：\(h=v/u\) 满足 \(\operatorname{div}(u^2\nabla h)=0\)，但只在 \(u\ne0\) 处，且 \(u^2\nabla h=j\)。其能量边界项为
\[
\int_{\{u>\epsilon\}}u^2|\nabla(v/u)|^2
=\int_{\{u=\epsilon\}}\left(\frac{v^2|\nabla u|}{\epsilon}
-v\frac{\nabla v\cdot\nabla u}{|\nabla u|}\right)ds .
\]
内部正规实零弧上若 \(v\ne0\)，第一项可按 \(1/\epsilon\) 发散；共同的**复零边界**不消掉它。有限商能量、商有界或全实零包含均是额外输入。复核 SURVEY 所引 Logunov–Malinnikova：[1402.2888v2](https://arxiv.org/abs/1402.2888v2) 的 Thm 2.6 要求全域 \(Z(v)\subset Z(u)\) 才使解析商成立；[1506.08041v3](https://arxiv.org/abs/1506.08041v3) 的平面调和商估计还要求相同全零集和指定的结域控制。\(e^{kt}\) 调和提升保留已有零集，不制造包含，也不自动保留平面定理的维数。

**三篇决定性原文。** 检索使用公开通用词的多组组合：planar Helmholtz current/stream function、phase singularity/vortex/stagnation、nodal domains/eigenfunction ratio、two eigenfunctions same eigenvalue、single plane wave sound-soft uniqueness、shape derivative/local uniqueness/topological degree。未发送私有项目文字。只把以下三篇作为本轮新选的承重阅读；没有找到与实际源假设相接的 Schiffer/Pompeiu 接口，故未用这些名称替代缺口。

| 原文、版本与实际读法 | 机制及精确适用边界 |
|---|---|
| [Alessandrini–Magnanini, 1992, *The index of isolated critical points and solutions of elliptic equations in the plane*](https://www.numdam.org/article/ASNSP_1992_4_19_4_567_0.pdf)，Ann. SNS Pisa 19, 567–589；读 §2 与 §3（Thm 3.3–3.5）证明；公式缺 OCR 处查看扫描页。 | §2 对一致椭圆、无零阶项且系数有指定正则性的方程，用拟共形变换和一阶相似性原理得到临界指数，再用边界转角计数。Thm 3.3 的正解／Hopf 前提不适合两实相位。Thm 3.5 允许变号：\(\Delta u=-f(u)\)，\(f\in C^1,\ f(t)/t>0\)，有限个 \(C^{1,\alpha}\) Jordan 边界、零 Dirichlet、临界点孤立；它是含结临界点、极值和鞍点的**平衡式**。\(f=k^2t\) 合格，但全部临界孤立及比较单元的光滑边界未统一支付。对 \(v/u\) 或 \(\psi\) 的权重分别退化或爆破；没有两相位与原外场源的连接。 |
| [Berry, 2025, *Vector fields for monochromatic waves with general dispersion: vortex and stagnation singularities*](https://michaelberryphysics.wordpress.com/wp-content/uploads/2025/07/berry559.pdf)，J. Phys. A 58, 275201，DOI 10.1088/1751-8121/ade382；正式出版 2025-07-01；读 §§1–3及附录相关推导。 | 一般色散下区分相位梯度、群速度和流；二次各向同性色散恢复通常的 \(j\)。一般简单复零点附近，电流／相位梯度的**向量场指数**为 \(+1\)，相位拓扑荷却可为 \(\pm1\)。非零处的非退化相位驻点在正定二次色散下是指数 \(-1\) 鞍点。局部展开解释了为何正的电流涡旋指数不能排除带相反相位荷的涡旋或鞍点补偿。论文没有完整声软零墙、任意退化零集或固定单入射外源约束定理。 |
| [Kirsch, 1993, *The domain derivative and two applications in inverse scattering theory*](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)，Inverse Problems 9, 81–96，DOI 10.1088/0266-5611/9/1/005；读 §2 全证明及 §4 Thm 4.1；查看扫描公式。 | Thm 2.1 在 \(N=2,3\)、固定 \(k,d\)、\(C^2\) 边界和变形下，导数是出射解 \(U'\) 的远场，边值 \(U'=-(a\cdot\nu)q\)。机制是固定域拉回、外 DtN 和 Fredholm；不是环域非共振。Lemma 2.2 的单射陈述限其非切向类；切向变形不能算独立方向。由 \(hq=0\) 及开弧 Cauchy 唯一性推法向图方向核为零，是相应推论，不是有限原纤维唯一性。Thm 4.1 还说明紧导数的逆不有界；不能据此直接调用 Banach 逆函数定理。原文主证明显式写三维并声明二维，本次未转成二维原生事实。 |

上述 PDF 与文本存于 literature/papers/：alessandrini-magnanini-1992-index、berry-2025-vector-fields、kirsch-1993-domain-derivative；扫描核读页在 phase-current-readback/。SHA256 依次为 e582ee8f1f9ba25f455d0db8d32efb4cc4dbe8263429ffc789988704b237e799、e4c6d81de8f6c45004a764bdfa66efe9f56542ae2dbaa458c2909b6c387ecd98、626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34。

**版本／访问限制。** 对三篇作了定向勘误检索，未找到匹配勘误，不等于证明不存在。Freund–Shvartsman 1994 “sign principle”（DOI 10.1103/PhysRevA.50.5164）只取得出版摘要；其相邻零线交点符号交替说法未被用作任意退化完整墙的定理。Dennis 2001（DOI 10.1088/0305-4470/34/20/102）全文端点返回 401/403，未声称读过证明。Berry–Dennis 2000 随机波论文有 corrigenda 的提示；本轮不采用其公式。既有SURVEY中的Alessandrini–Rondi勘误、Honda–Nakamura–Sini版本/处处非解析假设及Griesmaier–Harrach勘误警示保持有效。（main11:38校正此句：原返回把HNS误写成Hassell–Nadirashvili–Sogge，并误列SURVEY中不存在的Ramm条目；不改本报告的数学机制判断。）

**有限原纤维到单点：精确缺口。** R013（H2，精确审查见接口史 L8）已经给固定实际远场原纤维有限、包含极小成员及外部正规零边数上界；没有形状族的全局紧性。任何连续的**等数据**路径在有限原纤维中只能是常值，这是有限性的结果，不是构造一条连接两个成员的路径。形状空间连通也不使其一个原纤维连通。

Kirsch 的固定入射形状导数提供局部无穷小约束，无需添加测量；但它既不提供等数据路径，也不提供合适 Banach 空间间的有界可逆导数。若走拓扑度路线，尚须指定真正可定义度的映射与空间，证明 properness／无逃逸和无合法性丧失、控制分支及局部符号，并求出总度；单有“度为一”仍可有正负局部度抵消。或须有 proper 局部同胚及已知单点纤维等全局条件。原题无统一尺寸、曲率、reach 或完整谱隙控制。沿 \(d,k\) 或入射组合延拓时，原来两个材料的等数据关系并未随之延拓；新增未测输入不能被当成已知相等。

**首个真正未付的源接口。** 当前最具体的候选需求仍是：从**一件材料的单位平面波＋完整出射条件**，独立控制实际流的周期、流函数壁常数或壁面 \(\omega\)，而且控制须能穿过所有内部零集、法向零点和完整 \(Q_j\) 合并。它必须产生在上述完整能量／指数／剪切平衡后仍剩下的符号或量级限制。只说“第二零墙不允许”“相位能量边界项为零”或“实际源不在完整法向像”是重述目标；没有由外源直接给出的新控制量，就不是非循环桥。

对于严格嵌套，具体欠账是含全部零集贡献的周期—流函数常数差能否受固定外源限制；对于非嵌套，是外源能否禁止 P1 已强迫的单元内涡旋／极值配置。远处次数零、点态渐近定向、边界电流零、双相本征关系均已不足以作该控制。一个可用新定理应先对一般实际单障碍场给出可检验约束，再与完整比较几何冲突；本次三篇原文都没有这样的结论。

**排除的具体误跳。** 不跨 \(u=0\) 积分商方程而删内部迹；不跨 \(U=0\) 用流函数最大值原理；不把远处次数零变成全局相位或零涡旋数；不把流向绕数当相位荷；不把零墙集中量删成孤立零点求和；不从法向像单射推出逐点法向迹非零；不截任意二重子空间替代完整重数；不将恒等的两壁源响应当异号；不由有限性假设连通等数据路径。M 的普通有限端点迹及受非局部项补偿的 Cauchy 跳跃仍按既有审计处理，不重新挂账。

**建议与独立难度评级。** 本轮不提出 worker probe：可具体化的短题已是历史已付接口，剩下的“排除回流／涡旋”“有限变单点”都尚无可测试的新外源输入。W 的有限实际源权重约束与 M 的完整非局部混合源不相容性保持其独立欠账；本审计没有理由替换它们。

按 assessing-genuine-mathematical-progress 的标准，本轮为 **lack of progress（数学进展不足）**：重建了常被低估的 H2 涡旋成果，校正了指数、绕数和延拓的适用范围，但没有缩小一般目标的核心难度，没有支付关键引理，也没有新增原生事实。信息整理有用；不能记成定理推进。剩余困难仍与一般固定单波源排除同一量级，除非出现上述独立外源约束。
