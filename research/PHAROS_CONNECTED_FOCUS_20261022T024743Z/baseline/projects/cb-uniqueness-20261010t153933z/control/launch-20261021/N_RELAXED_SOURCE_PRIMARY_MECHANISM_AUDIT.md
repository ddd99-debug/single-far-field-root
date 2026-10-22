**U2：实际 N 匹配对的共同非负容量反应——原始文献与可行性审计**

2026-10-21 UTC／2026-10-22 香港。existing native sub55，同一 U2 份额。**ADVICE_ONLY；有界任务完成；没有新 fact 或完整证明包。**
任务：[helper_u_n_relaxed_source_literature.md](../../tasks/launch-20261021/helper_u_n_relaxed_source_literature.md)。
完整证明与实际匹配对消费由 stage11a 的 [U_N_RELAXED_SOURCE_SIGN_PROBE.md](../../tasks/launch-20261021/U_N_RELAXED_SOURCE_SIGN_PROBE.md) 承担。

**结论。** 有可以准确引用的原始定理：任意实际 Dirichlet 排除集在固定有界域内，抽取一个子列后，由**同一个实非负、允许取无穷值的容量测度**描述所有强收敛载荷的松弛解。因此两相共用一个标量正二次型，不需要分别拟合测度。与旧卡相比，可争取的新结构是两相混合能量缺陷也由这个共同测度给出。

但“完整原源就是 \(\mu u\)”不在该定理的结论内：无穷屏障会缩小测试空间，而完整壁面反力恰好可能被这个空间全部漏掉。这个不匹配在每个普通 sound-soft 障碍本身就存在。共同正性尚未给出离焦盘完整源的独立上界，也没有支付原振幅估计。已读无散射原始文献没有提供同时满足本题正确符号、三维紧支撑、同一个复平面波及全部精确复数据的反例；也不能据此断言这样的介质反例不存在。

**1．固定接口；不重复旧紧性推导。**

沿用已完成 [297 行源缺口卡](N_SMOOTH_GENERALIZATION_SOURCE_GAP_SCREEN.md) 的记号与条件分支：实际 \(B_j\Subset D_j\to A_0\)，固定 \(k,d,p=e^{ikd\cdot x}\)，所有场作材料零延拓；
\[
 w_j=u_{B_j}-u_{D_j},\qquad t_j=\|w_j\|_2>0,\qquad
 \|\nabla w_j\|_2^2=k^2t_j^2 .
 \tag{R1}
\]
已知侧完整稳定及精确外部匹配是输入。旧卡仍为 advice，不由此次文献阅读提升为 accepted。新 accepted c20a00c4648e849b 关闭的是其**强解析** whole-fiber 定理，不是通常光滑邻域的未知侧源缺口。

以下统一记 \(\widehat u_j=c_j u_{B_j}\)。有界支取 \(c_j=1,\alpha=1\)；\(t_j\to\infty\) 支取 \(c_j=t_j^{-1},\alpha=0\)。旧卡给各支所需的 \(H^1\) 有界、强 \(L^2\) 子列以及共同外 collar 上
\(\widehat u_j=c_j u_{D_j}\to\alpha u_0\)。归一化支的极限就是旧卡 \(v\)，\(\|v\|_2=1\)、\(v\in H^1_0(A_0)\)。

**2．可用的准确原始定理及全部本题假设。**

承重来源为 Dal Maso–Murat，*Asymptotic behaviour and correctors for linear Dirichlet problems with simultaneously varying operators and domains*，Ann. IHP AN 21 (2004), 445–486：[出版 PDF](https://ems.press/content/serial-article-files/16586?nt=1)，[本地 PDF](../../literature/papers/DalMaso_Murat_2004_relaxed_Dirichlet.pdf)。
直接使用 §2.1–2.2（pp.447–449）、§4.1 与 Remark 4.1（pp.453–454）、Theorems 5.1–5.2（pp.458–460）；后两定理完整证明已读。

取固定光滑外球 \(Q\)，令 \(O_j=Q\setminus\overline B_j\)。用该文 (2.2) 定义
\[
 \mu_j(E)=
 \begin{cases}
 0,&\operatorname{cap}(E\cap\overline B_j)=0,\\
 +\infty,&\operatorname{cap}(E\cap\overline B_j)>0 .
 \end{cases}
 \qquad
 V_{\mu_j}^0=H^1_0(Q)\cap L^2(\mu_j)=H^1_0(O_j),
 \tag{R2}
\]
空间中的函数均用拟连续代表、按容量拟处处判断。测度类 \(M_0^+(Q)\) 是可扩展非负 Borel 测度，忽略极集，并满足相对于拟开集的外正则性；不是仅指有限 Radon 测度。

本题只需其固定算子 \(A_j=A=I\) 的特例。Theorem 5.2 给一个子列与 \(\mu\in M_0^+(Q)\)，使对**所有** \(f_j\to f\) 强 \(H^{-1}(Q)\)，唯一的 coercive Poisson 解
\[
 z_j\in V_{\mu_j}^0,\quad
 \int_Q\nabla z_j\cdot\nabla\psi=\langle f_j,\psi\rangle
 \quad(\psi\in V_{\mu_j}^0)
 \tag{R3a}
\]
弱 \(H^1_0\) 收敛到唯一 \(z\in V_\mu^0=H^1_0(Q)\cap L^2(\mu)\)，满足
\[
 \int_Q\nabla z\cdot\nabla\psi+\int_Q z\psi\,d\mu
 =\langle f,\psi\rangle\qquad(\psi\in V_\mu^0).
 \tag{R3b}
\]
强 \(L^2\) 收敛再由固定有界域的紧嵌入得到。测度的选择先通过载荷 \(1\) 的正 torsion 解完成，之后 Theorem 5.1(c) 同时处理所有载荷；所以不依赖本题哪一个相位。

| 假设／结论 | 实际 \(B_j\) 是否支付 | 不能偷换成什么 |
| --- | --- | --- |
| 固定有界开域、实一致椭圆 \(A_j\) 的 \(H\)-收敛 | 球 \(Q\)、恒等矩阵直接支付 | 不需要未知壁有统一光滑常数 |
| \(\mu_j\in M_0^+\) | 每个开流体域按 (R2) 支付 | 不需要先有普通极限域 |
| 强 \(H^{-1}\) 的 Poisson 载荷 | 本题须用下面 cutoff 接口核对 | 不是未经证明的 Helmholtz 统一逆 |
| 同一子列处理两相 | all-load 量词直接支付 | 两个相位各取一测度再声称相同 |
| 测度／能量域极限 | 定理支付 | 普通未松弛空间的强 \(H^1\) Mosco 恢复 |
| 极限无陷获核、未知响应统一有界 | 定理不支付 | 由有限 \(j\) 的散射唯一性自动传到极限 |

恢复的准确含义可核对 Dal Maso，*Γ-convergence and μ-capacities*，1987，Definition 5.1、Remarks 5.2–5.4、Lemmas 5.5–5.6，pp.449–453：[原刊](https://www.numdam.org/item/ASNSP_1987_4_14_3_423_0/)、[本地 PDF](../../literature/papers/DalMaso_1987_Gamma_mu_capacities.pdf)。这是 \(L^2\) 收敛与二次能量的 liminf／recovery。若 \(\int |z|^2d\mu>0\)，恢复梯度必须带着这个附加能量，不能再要求它强 \(H^1\) 收敛到 \(z\)。该文 Remark 5.4 引用的原 Dal Maso–Mosco Theorem 4.14 本轮未亲读；这里不借其阅读信用。

**3．实际 Helmholtz 场的具体入口；保留完整 outgoing 形式。**

选实 \(\eta\in C^\infty_c(Q)\)，在包含所有充分大 \(D_j\) 的固定内球上为 \(1\)，其导数支撑位于共同已知外 collar。令 \(z_j=\eta\widehat u_j\)。它属于 (R2) 的同一个实 Dirichlet 空间的复化，且在流体中
\[
 -\Delta z_j=f_j,\qquad
 f_j=k^2z_j+g_j,\qquad
 g_j=-2\nabla\eta\cdot\nabla\widehat u_j-(\Delta\eta)\widehat u_j .
 \tag{R4}
\]
分支已有 \(z_j\to z\) 强 \(L^2\)，而已知外 collar 的强 \(H^1\) 收敛使 \(g_j\to g\) 强 \(L^2\)。所以 \(f_j\to k^2z+g\) 强 \(H^{-1}\)，正好是 Theorem 5.1(c) 的假设；依赖未知解的写法在这里没有循环，因为强收敛由**已选分支**支付。不能倒过来用它证明原响应有界。

这是一个可交给 worker 的具体适配方案，不是宣称已引用到现成的实频出射松弛定理。两相分别进入的是实 Poisson 定理；**不**把 \(\Re u\)、\(\Im u\) 分别当成同一个标量出射问题。外 DtN 是复算子，仍耦合两相。

局部性及每个离开 \(\overline A_0\) 的紧集最终无材料给 \(\mu=0\) 于 \(Q\setminus\overline A_0\)。由 (R4) 的内部结论与已知 collar 拼接，stage11a 应完整核对下面的输出：
\[
 V_\mu=H^1(Q)\cap L^2(\mu),\qquad
 a_\mu(u,\psi)=\alpha\ell_p(\psi)\quad(\psi\in V_\mu),
 \tag{R5}
\]
\[
 a_\mu(u,\psi)=
 \int_Q\bigl(\nabla u\cdot\nabla\overline\psi-k^2u\overline\psi\bigr)
 +\int_Q u\overline\psi\,d\mu
 -\langle T_k\gamma u,\gamma\psi\rangle,\qquad
 \ell_p(\psi)=\langle(\partial_r-T_k)p,\gamma\psi\rangle .
 \tag{R6}
\]
同时保留 \(u=\alpha u_0\) 的**完整外部场及 Cauchy 匹配**。\(T_k\) 是球外 outgoing DtN；这里没有把整个 \(T_k\) 称为紧算子，也没有把 (R6) 称为 coercive。所有极限核必须保留。

Daners 2003 的 Definition 1.1、Theorem 3.1／Corollary 3.2、Theorems 3.3、4.1（pp.592、597–599）可用于校准普通域收敛的谱转移，但其 resolvent 消费要有相应极限可逆性；它没有替本题提供任意容量极限的无核结论或 outgoing 统一逆。见[出版 DOI](https://doi.org/10.1016/S0022-0396(02)00105-5)及[本地 PDF](../../literature/papers/Daners_2003_Dirichlet_varying_domains.pdf)。已记录撤回的 Proposition 7.3(2) 不使用。

**4．最关键的范围不匹配：正二次型不等于全部壁面源。**

令 \(S=(\Delta+k^2)u\) 为真实零延拓场的环境分布。在内部，(R5) 最多直接给
\[
 \langle S,\overline\psi\rangle
 =\int_Q u\overline\psi\,d\mu
 \qquad(\psi\in V_\mu^0).
 \tag{R7}
\]
若 \(\mu\) 局部有限，紧支撑光滑测试可进入，且 \(u\mu\) 可由局部 Cauchy–Schwarz 定义为分布。若 \(\mu\) 有无穷屏障，任意光滑测试未必属于 \(L^2(\mu)\)；此时 \(\mu u\) 只是能量域上的泛函，不能无条件写成环境分布上的等式。

这不是一个假想病态。在每个实际原障碍 \(B\) 上取 \(\mu=\infty_{\overline B}\)：所有 admissible \(u,\psi\) 在材料上拟处处为零，\(\int u\overline\psi\,d\mu=0\)，而真实完整源仍是非零
\[
 T_B=(\partial_{\nu_B}U_B)\,dS_{\partial B}.
\]
它对零迹能量测试消失，却对穿过壁面的固定测试不消失。因此若把 (R7) 升格为 \(T_B=0\)，已经错误删除了原问题本身的壁面反力。

正确记账至少要显式保留
\[
 \mathcal A_\mu=\{R\in H^{-1}(Q):R|_{V_\mu^0}=0\}.
 \tag{R8}
\]
若同一个能量域泛函有两个环境 \(H^{-1}\) 延拓，它们之差在 \(\mathcal A_\mu\) 中。这里**没有**宣称任意 \(\mu\) 都有一个规范“有限部分＋壁面部分”的分解，也没有宣称任意 \(\mathcal A_\mu\) 元素都能由原 CB 匹配对实现；真实 \(S\) 还受实际几何、PDE 与全数据限制。该表示只准确显示被允许测试漏掉的方向。

Dal Maso–Murat Proposition 4.3（p.454）的非负反应结论用的是非负解／非负载荷条件，不能套给变号的 Helmholtz 两相。Proposition 4.6（pp.455–456）把 \(\nu=\omega\mu\) 放在 \(\{\omega>0\}\) 上，并未在 torsion 零集无条件作此认同。Lemma 9.2（pp.475–476）对 signed Radon 反应及其总变差的控制有 Theorem 7.4 的固定有界载荷等前件；把其 \(f\) 直接改成 \(k^2u_j\) 不等于核对了这些前件。§10 的强载荷推广值得 worker 精确接入，但不能跳过其能量对偶收敛定义。

**5．比任意非辐射源更窄的可争取结构，以及它没有控制的量。**

(R3) 对共同测度的 all-load 结论，加上 (R4)，给 worker 一个可直接验证的双相局部能量接口。记 \(u^{(1)}=\Re u,u^{(2)}=\Im u\)；对实 \(\varphi\in C_c^\infty(Q)\)，预期的精确混合缺陷为
\[
 \lim_j\int_Q\varphi\,
       \nabla\widehat u_j^{(a)}\cdot\nabla\widehat u_j^{(b)}
 -\int_Q\varphi\,\nabla u^{(a)}\cdot\nabla u^{(b)}
 =\int_Q\varphi\,u^{(a)}u^{(b)}\,d\mu,\quad a,b=1,2 .
 \tag{R9}
\]
先在 \(\eta=1\) 区域用弱方程测试 \(\varphi z_j\)，再极化；已知 collar 的强收敛负责其余部分。不能只拿两个独立的 liminf 不等式就宣布混合等式。这个步骤及确切测试空间留给 stage11a，不作为本 helper 已验证事实。

对于非负 \(\varphi\)，右侧双相矩阵半正定，并由同一标量 \(\mu\) 生成；积分矩阵不必秩一，因而不能推出两个相位成比例。归一化支还应得到
\[
 \|\nabla v\|_2^2+\int_Q|v|^2d\mu=k^2,\qquad \|v\|_2=1 .
 \tag{R10}
\]
这会把旧卡未指定的梯度能量损失变成一个共同正二次型，确是比任意两份独立能量缺陷更具体的限制。但它只测试场本身及其乘子；在无穷壁上 \(v=0\) 时，壁面反力仍可非零。因此它尚不控制旧卡用于检测 off-core 源的任意固定光滑测试。

共同实系数还支持弱乘子意义的
\(\operatorname{div}\operatorname{Im}(\overline u\nabla u)=0\)，可由两相方程交叉测试相减取得。结论不是电流为零，不是所有相位绕行周期为零，也不是未经定义就可书写的分布乘积 \(u^{(1)}S^{(2)}-u^{(2)}S^{(1)}=0\)。已读 phase–amplitude 文献本身显示实系数允许非平凡相位流，见第 8 节。

**6．四类对象必须分开。**

| 对象 | 真正可用判断 | 尚未支付 |
| --- | --- | --- |
| 正则有限势 \(\mu=V\,dx,\ V\in L^\infty_{\mathrm{loc}}\)，且全环境方程成立 | 非零紧支撑归一化解不可能，由局部正则性及唯一延拓；此结论甚至不需要 \(V\ge0\) | 实际任意 \(B_j\) 的松弛测度具有这种正则性 |
| 任意局部有限 Radon 势 | 至少光滑测试与 \(u\mu\) 有意义 | 不能自动借用有界势的 UCP |
| 无穷容量屏障 | 能量域可能有内外隔离、有效 Dirichlet 壁；若相应内腔特征值等于 \(k^2\)，允许陷获核 | 没有证明当前实际匹配序列产生这样的壁或这样的谱 |
| 有界原载荷支 | 保留非零外场、完整仿射 load，不能当作零载荷陷获模态 | 由标量正性推出内部场或未知内源的统一控制 |

正则势项所用原始 UCP 是 Aronszajn 1957，定理及假设 pp.235–236：[原刊扫描](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf)、[本地 PDF](../../literature/papers/Aronszajn_1957_unique_continuation.pdf)。本轮直接读了 statement／assumptions 及 p.237 的 Carleman 机制说明，没有全文证明阅读信用。对 \(V\in L^\infty_{\rm loc}\)，方程先给 \(H^2_{\rm loc}\)，再给该定理的椭圆不等式；对一般容量测度不能照搬。

有限 \(j\) 的 CB 连通性不提供统一通道容量，因而单凭该拓扑条件不能将有效流体连通性传给极限。反过来，也没有由一般松弛屏障的存在推出原 CB 精确匹配对存在。

另一个必须保留的细节：仅看有界支的“(R5)＋外场”子系统，已知障碍自身的 \((\mu,u)=(\infty_{\overline A_0},u_0)\) 是一个平凡解，因此该子系统不保证 \(w\ne0\)。**不能据此说这个具体测度是全部实际匹配序列约束的可行极限。** 原序列还带着 \(w_j/t_j\) 的单位质量和有界梯度；Γ-liminf 至少要求其任一强 \(L^2\) 极限属于相应有限能量域，完全封死 \(\overline A_0\) 的测度与这个附加要求不相容。即使 \(t_j\to0\)，这份归一化壳信息也不应被删掉。这里只指出 worker 应同时核对的兼容接口，不重做旧壳谱论证。

**7．完整匹配在有界支留下仿射约束；在发散归一化支会失去加载尺度。**

有界支仍有 \(u=u_0+w,\ w\in H^1_0(A_0)\)。由于 \(\mu\) 支撑在 \(\overline A_0\)，已知场的零延拓 \(u_0\) 在该处拟处处为零，从而 \(u_0\in V_\mu\)、测度项为零。令 \(a=a_0\) 表示 (R6) 中无测度的 outgoing 形式，并令 \(T_0=(\Delta+k^2)u_0\)。正确仿射记账是
\[
 a_\mu(w,\psi)=\ell_p(\psi)-a(u_0,\psi)
              =\langle T_0,\overline\psi\rangle
 \qquad(\psi\in V_\mu).
 \tag{R11}
\]
最后的配对按 \(T_0\) 的紧支撑内部源理解；符号由
\(a(u_0,\psi)=\ell_p(\psi)-\langle T_0,\overline\psi\rangle\)
固定。这里没有丢弃原平面波，也没有把外场只有迹相同当作全部数据相同。

不过，对于支撑在 \(\overline A_0\)、在 \(\partial A_0\) 具有零迹的内陷获向量 \(h\)，有
\(\ell_p(h)=0\)，且 \(T_0\) 位于参考壁，故 \(\langle T_0,\overline h\rangle=0\)。相应极限 Fredholm 兼容条件可能自动成立；它本身不产生控制原 \(t_j\) 的反向不等式。

发散支除以 \(t_j\) 后，\(\ell_p/t_j\) 和参考源项都趋零，只留下 (R5) 的齐次方程与零外场。有限 \(j\) 中载荷耦合、近共振偏移及泄漏的**相对速度**不再被该极限方程记录。若要从 exact Cauchy matching 得到比陷获模态更强的结论，须另找有定量消费的完整原载荷关系，不能把归一化后丢失的尺度当作已被正性消灭。

**8．无散射文献的符号、维数与数据审计。**

本题标量杀灭项的约定为
\[
 (\Delta+k^2-V)u=0,\quad V\ge0 .
 \tag{R12}
\]
若文献写 \((\Delta+k^2\varepsilon)u=0\)，则 \(V=k^2(1-\varepsilon)\)；若写 \((\Delta+k^2+q)u=0\)，则 \(V=-q\)。不能把“正介电常数／正折射参数”直接读成 \(V\ge0\)。

| 原始来源及实际读段 | 给出的机制 | 对本题不能跳过的区别 |
| --- | --- | --- |
| Salo–Shahgholian, *Free boundary methods and non-scattering phenomena*, RMS 8 (2021), 58；使用 corrected publication 2022；实值约定 p.1，§1.2 pp.3–4，Theorem 2.1／Lemma 2.3 及完整局部／延拓证明 pp.9–11；[DOI](https://doi.org/10.1007/s40687-021-00294-z) | 一个在边界为正的**实** Helmholtz 入射解，可构造实光滑 \(h\)，在外部完全保持该解 | 没有同时处理原复平面波两相；没有保证整个内部 \(h\le0\)。将非零复平面代入除法延拓可使 \(h\) 变复；仅边界附近选负号不足 |
| King–Horsley–Philbin, *Designing scattering-free isotropic index profiles using phase-amplitude equations*, arXiv:1802.02236v2；(2) p.2，§III–IV pp.3–5，§VI 至 (21) p.8；[v2](https://arxiv.org/abs/1802.02236v2) | 实标量介质中的 \(\operatorname{div}(A^2\nabla S)=0\) 与振幅／相位设计 | 读到的是二维、横向周期或延伸层；示例 \(\varepsilon\ge1\) 对应 \(V\le0\)；透射有指定因子 \(e^{2ikb}\)，强度为一不等于复振幅为一。不是三维紧支撑全 FF4 例子 |
| Hovsepyan–Vogelius, *Scattering of plane waves*, arXiv:2509.19716v1；读作者 PDF §2、Theorem 3.1／Remark 3.2 p.4、Lemma 3.15 及证明 pp.9–10、\(n<1\) 证明 p.11；[arXiv](https://arxiv.org/abs/2509.19716)、[作者 PDF](https://sites.math.rutgers.edu/~vogelius/papers/57pp.pdf) | 二维有界单连通 Lipschitz 域、内部常数 \(a,q>0\)、\((a,q)\ne(1,1)\)、\(n=\sqrt{q/a}\le1\) 时所有平面波散射；另有精确单平面无散射的无限 slab | \(a=1,0<q<1\) 确为正确正势符号，但有界定理只处理二维常数类；slab 可有 \(n<1\)，却不紧支撑。均未处理任意三维容量测度或已被 \(A_0\) 散射的固定外场 |

这些读段对“一个实标量系数必使两相退化”提供机制反压，却没有交付本题所需的介质反例。Chesnel–Haddar–Li–Xiao 2025 的[出版导言](https://www.aimsciences.org/article/doi/10.3934/ipi.2025004)只作过筛读；其举例改变 principal coefficient（含 \(a=q\) 或各向异性），未提升为纯正标量杀灭项的证据。其他仅检索命中的文章不承担结论。此筛选不是穷尽性不存在证明。

即使找到合格的相对于自由平面波无散射介质，当前有界支要求的外场是 \(U_{A_0}\)，还存在“相对同数据”与“相对自由场透明”的区别。

介质到障碍的另一接口也不能省略。Dal Maso–Malusa 的 arXiv:funct-an/9303004v1，Definitions 1.6–1.7／Theorems 1.8、1.10（pp.6–7）、Theorem 2.5（p.13）、Proposition 2.8／Theorem 2.9（p.15），给按小格容量放置小球孔的松弛逼近：[原稿](https://arxiv.org/abs/funct-an/9303004)、[本地 PDF](../../literature/papers/funct-an_9303004v1_DalMaso_Malusa.pdf)。该构造不保证原 CB 的材料及完整边界连通；所得是渐近 resolvent 逼近，不是每个有限 \(j\) 的 FF4 精确相同，更不是同一原单位平面波的双整零墙。不能把它当作实际匹配对实现定理。

**9．交给 stage11a 的明确接点与尚需的新原源限制。**

本审计建议把“共同正性”探针拆清楚，但不替 worker 写平行定理：

1. 用 (R2)–(R4) 的 all-load 入口得到**一个** \(\mu\)，核对 (R5)–(R6) 的完整 outgoing 拼接、两相共用与外部 Cauchy 数据；避免额外假设普通 Mosco 收敛。
2. 对两相证明 (R9) 的混合能量身份及适用测试范围，明确其对归一化源的实际限制，完整保留 (R7)–(R8) 的屏障反力；如引用 signed Radon 改进，逐项核对 §7／§10 前件。
3. 分别核对齐次发散支与 (R11) 的仿射有界支。若有界场极限 \(w=0\)，仍保留归一化壳向量的容量／能量兼容信息。
4. 真正推进原目标需要新增的，是使这些形式约束能够触及旧卡 off-core **完整环境源**的独立信息：例如在所需测试区域排除／定量控制有效壁的反力，或从完整匹配取得保留加载尺度的源—能量耦合不等式，并给出消费。仅把未知源记作 \(\mu u\)、仅要求极限逆有界、或只列一个陷获核，尚未支付这个接口。

上述第 4 点是准确缺口而非已证明的候选估计。没有在本卡声称有效壁一定发生、实际匹配序列存在、原统一界为假或最终 CB 定理已解决。

历史正面机制继续保留：C043phase032 的质量／mask／强梯度及双源消费，C137 的完整原载荷逆、全核与两项误差，均按既有准确条件使用；本轮没有重读或降格它们。R019 的同一单位平面、有限共同材料和 joint closure 仍是正面 benchmark，其几何不是当前嵌套 CB。n27 的原平面共振大响应仍是作者层级反压，不是 equal-data pair；未因缺新 fact ID 否定。此次没有再做非解析墙出口、额外椭球或已付清的壳 \(\lambda_2\) 论证。

**10．来源、实际阅读范围与版本账本。**

完整下载／检索边界见 [本轮 ledger](../../literature/notes/N_relaxed_source_primary_ledger_20261021.md)，本地原文身份见 [PDF SHA-256 清单](../../literature/notes/N_relaxed_source_primary_20261021.sha256)。各文的精确读段、未读部分、版本身份及本地 PDF／text 链接分别为：

| 记录 | 版本及阅读信用 |
| --- | --- |
| [Dal Maso–Murat](../../literature/notes/DalMaso_Murat_2004_U2_relaxation.md) | 2004 出版 PDF；arXiv math/0205225 仅 v1，但不假定与出版版字节相同；核心 Theorems 5.1–5.2 全证明已读，§7、§9、§10 按 note 限定段落 |
| [Dal Maso](../../literature/notes/DalMaso_1987_U2_recovery.md) | 1987 原刊扫描；pp.449–451 另视觉读取以避免 OCR 公式丢失；Lemma 5.6 的公式级全证明阅读不认领 |
| [Dal Maso–Malusa](../../literature/notes/funct-an_9303004_U2_realization.md) | arXiv v1, 1993-03-26；出版 1995 的 metadata 核对，未读取期刊全文；只给已列 statement／应用阅读信用 |
| [Salo–Shahgholian](../../literature/notes/2106.15154_U2_real_two_phase_scope.md) | 本地 corrected publication 2022；未独立审计 correction 的具体内容；没有以 arXiv v1 替换出版版 |
| [King–Horsley–Philbin](../../literature/notes/1802.02236v2_U2_sign_data_scope.md) | arXiv v2, 2018-05-15；未重现图像／数值模拟 |
| [Hovsepyan–Vogelius](../../literature/notes/2509.19716_U2_plane_sign_scope.md) | arXiv v1, 2025-09-24；实际读取作者站 PDF，不认领两者字节身份；未读完整 \(n=1\) 证明 |
| [Aronszajn](../../literature/notes/Aronszajn_1957_U2_finite_potential.md) | 1957 原刊扫描；定理页另视觉读取；不是全文证明审计 |
| Daners | 已有出版 PDF；本轮范围为上文列出的 Definition 1.1、§3 与 Theorem 4.1，详见 ledger；不用已撤回条目 |

所列版本与检索状态均以本轮读取时间为准；未发现纠错不是证明无纠错。检索中的摘要、二手综述、引文目录与不相关 theorem-search 命中均未充当承重定理。新文献笔记只服务本任务，没有改写全项目 SURVEY／路线／全局记忆。

本卡及列出的文献归档／笔记是本轮交付。没有 fact_submit、证明 worker／actor 创建、数学计算、worker 私有记忆读取、root／GM／truth／Goal／模型／账户修改、其他项目或 C158 读取、向其他 actor 发信、外部发布。完整证据探针仍归 stage11a。
