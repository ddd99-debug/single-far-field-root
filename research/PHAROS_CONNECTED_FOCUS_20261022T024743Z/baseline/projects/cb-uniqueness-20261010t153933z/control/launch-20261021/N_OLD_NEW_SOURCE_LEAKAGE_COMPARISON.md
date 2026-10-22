**U2：旧完整谱源泄漏与新有限 j 全 DtN 计划的独立比较**

2026-10-22 UTC／香港；existing native sub55，同一 U2/N 份额；execution_backend: PHAROS。
任务：[helper_u_n_old_new_leakage_comparison.md](../../tasks/launch-20261021/helper_u_n_old_new_leakage_comparison.md)。
**ADVICE_ONLY。没有新定理、反例或 acceptance；没有重审 a29，也没有另证 U1 当前命题。**

**结论先行。** 旧稿已经完成“完整坏空间＋正补偿＋全补块＋精确有限缺陷”的作者级约化。新计划可能新增的是变化几何在每个有限 j 的真实体源／壁源、原平面载荷及外体背景的联系，尤其是归一化极限丢失的放大恢复残差。完整实低谱窗本身不是这项新输入，也不能识别为旧相对散射算子的近一角通道。

把两项约化同时保留，仍没有取得一个由已知几何和系数一原 p 独立支付的严格源预算。旧缺陷变小尚未证明；即使证明，其消费者也是恢复既有兼容角源，并非排除纯 p。新计划若只得到互易、辐射 Gram、有限矩阵可逆及含背景的精确匹配等式，也尚未约束放大后的完整几何源。**本卡没有提炼出一项已具独立输入和消费者的新源测试，不建议另派同义矩阵／源距离任务。** U1 当前有限 j probe 的实际结果仍须由其完整作者交付判断。

**对象与状态没有混用。**

| 对象 | 本轮直接确认的身份 | 可用范围 |
| --- | --- | --- |
| GM d1f604d887fa58ac | kind=proof_attempt，status=unverified，fact_id=null；本地完整 S/P/RESULT 与原 publication hashes 相符 | 完整作者约化；目标泄漏率 unproved/unrefuted；READY_FOR_GATE=false，原提交次数 0 |
| GM 300611f6081f2deb | d1 的 links 明确说明仅由定义补全版本取代 | 不把两版本记为两项数学成果；P 没有改变 |
| GM 2c32e5da071932f5 | kind=plan，status=open，fact_id=null；已全文读其 evidence | U1 当前拟执行内容，不是已完成有限 j 定理 |
| a29，GM 43115859d9ef054f | 沿用既有完整独立审读卡的精确冻结身份 | 同测度、两实模态和完整反作用均保留；no carrying gap found 仍为 ADVICE |
| daf802c55518691c、2abf707933a28273 | 本轮 native fact_get 成功，完整 statement 已读 | 已接受的全角正滤波、incoming 源身份和实际两体因子分解，按原范围使用 |
| fa824ad0821e182d | 本轮 native 完整 statement 已读 | 后来已接受的全壳源 frame；修正旧稿当时的 pending 状态，但不扩充其结论 |
| 80586ba8c9e84cbe | 本轮 native 完整 statement 已读 | 给定实际辅助共场后的同几何仿射／时反演接口；不自行提供几何存在 |

旧作者稿“已经推导”与本项目“已接受”在以下均严格区分。本次是比较其完整机制，没有对旧稿另发无缺口审查 verdict。

**旧稿真正完成到哪一步。**

为避免同名量误认，下文用 \(\kappa\) 表示旧稿变化的频率，固定原频率为 \(k_0\)。对一副固定合法严格嵌套对 \(D_-\Subset D_+\)，旧稿的空间和源是
\[
 X=H^{-1/2}(\Gamma_+),\quad
 T_\kappa=G_{+,\kappa}J,\quad
 R_\kappa=S_{+,\kappa}^*S_{-,\kappa},\quad
 Q_\kappa=\operatorname{Re}B_{c,\kappa},
\]
\[
 \alpha=a\delta_d+b\delta_{-d}+h,\quad
 R_{k_0}\alpha=\alpha,\quad
 q_\kappa=T_\kappa^*\alpha,\quad
 b_\kappa=W^{1/2}q_\kappa,\quad r_\kappa=Q_\kappa q_\kappa.
\]
这里 \(J\) 是外壁 Yukawa Riesz 映射；\(q_\kappa\) 是完整 **incoming** 总 conormal。它不是自由有限载荷，也不是未知内体的 outgoing conormal。完整 \(h\) 进入每个系数；纯 p 对应 \(\alpha=\delta_d\)。同一 \(D_\pm\) 在所有 \(\kappa\) 保持固定，邻频不假定同数据。

| 旧对象 | 具体来源及已保留信息 |
| --- | --- |
| \(P,W,\mathcal B\) | \(P=1_{(-\infty,\eta)}(Q_{k_0})\)，\(\mathcal B=PX\)，\(W=P(\eta-Q_{k_0})P\)；完整负、零及小正谱均在内 |
| \(D_\kappa,M_\kappa,Z_\kappa\) | \(D_\kappa=Q_\kappa+W\ge\eta/2\)，\(M_\kappa=T_\kappa D_\kappa T_\kappa^*\)，\(Z_\kappa=T_\kappa W^{1/2}|_{\mathcal B}\)；\(A_\kappa=\operatorname{Re}[(R_\kappa-I)/(ic_\kappa)]=M_\kappa-Z_\kappa Z_\kappa^*\) |
| \(f_{\tau,\kappa}\) | \((M_\kappa+\tau)^{-1}T_\kappa D_\kappa q_\kappa\)，是真实无限维正则化，绝非可任意指定的角向量；\(\delta_d\) 没有被赋予 L2 范数 |
| \(\Pi_\kappa\) | 实际 \(R_\kappa\) 的整个下侧近一弧；先按 R 选通道，再按 \(A_\kappa\) 的负值 \(-\varepsilon_i\) 分块；没有以小 A 谱替换 R 弧 |
| \(Y_i,\mathbf B_i,G\) | \(\mathbf B_i=Z^*v_i\)，\(Y_i=(M+\varepsilon_i)^{-1}Z\mathbf B_i\)，\(Y=[Y_i]\)，\(\mathbf B=[\mathbf B_i]\)，\(G=Y^*Y=\bigoplus_i\mathbf B_i^*K'(\varepsilon_i)\mathbf B_i\)；\(K(x)=I-Z^*(M+x)^{-1}Z\) |
| \(\ell,\mathscr L_\tau,\mathscr S_\tau,\mathsf E\) | \(\ell=Y^*f\)，\(\mathscr L_\tau=Y^*(M+\tau)^{-1}Z\)，\(\mathscr S_\tau=Y^*(M+\tau)^{-1}Y\)，\(\mathsf E=\bigoplus_i\varepsilon_i I\)；仅 G 的该分块对角性已获依据，其余交叉块保留 |

完整作者约化的关键不是“有限维”，而是两个具体身份。令
\[
 \rho=\|T_\kappa^*(I-\Pi_\kappa)f_{\tau,\kappa}\|_J,\quad
 d_{\tau,\kappa}=b_\kappa-\mathbf BG^{-1}\ell,\quad
 t=|\kappa-k_0|,\quad L_\tau=\frac{\log(1/\tau)}{\log\log(1/\tau)}.
\]
旧 S(10)、P§5 支付
\[
 \|d_{\tau,\kappa}\|\le C\rho+C\sqrt\tau L_\tau,\qquad
 \rho\le C(\|d_{\tau,\kappa}\|+t+\sqrt\tau L_\tau).
 \tag{O1}
\]
这是用固定正补偿得到的完整缺陷，未假定移动 \(Q_\kappa\) 正补空间有统一严格下界。P§6 又支付
\[
 f=(M+\tau)^{-1}Zb_\kappa+(M+\tau)^{-1}T_\kappa r_\kappa,\qquad
 \|(M+\tau)^{-1}T_\kappa r_\kappa\|_2\le Ct/\sqrt\tau.
 \tag{O2}
\]
因此 \(0<\beta<2,\ \tau=t^\beta\) 时这一兼容余项确实有正幂率；不能把它删掉或以逐列坏逆重新放大。

设
\[
 a_B=(\mathbf B^*\mathbf B)^{-1}\mathbf B^*b_\kappa,\qquad
 b_\perp=b_\kappa-\mathbf B a_B.
\]
旧 S(16)–(17)、P§7 已得完整的
\[
 \mathscr L_\tau\mathbf B=G+\mathscr S_\tau(\mathsf E-\tau I),
\]
\[
 \widehat d_{\tau,\kappa}
 =(I-\mathbf BG^{-1}\mathscr L_\tau)b_\perp
 -\mathbf BG^{-1}\mathscr S_\tau(\mathsf E-\tau I)a_B,\qquad
 \|d-\widehat d\|\le Ct/\sqrt\tau .
 \tag{O3}
\]
所以即使另给精确张成 \(b_\perp=0\)，第二项仍在；同一 \(\tau\) 不自动匹配全部 \(\varepsilon_i\)。\(\mathbf B\) 每个固定频率列独立，不给其最小奇异值的统一下界。正的 G 与正的 \(\mathscr S_\tau\) 也不控制含 \(G^{-1}\)、不同尺度和交叉块的整个乘积。

P§8 还已经完成完整零参数有限 Schur 块、两交叉因子与补块固定谱隙。已有单向量估计
\[
 b_0^*\mathcal H_0(\tau)b_0\le C\tau L_\tau^2
\]
不等于全核矩阵率，也不控制 (O3)。既有 [ONE_VECTOR_POSITIVE_BUDGET_INTERFACE.md](ONE_VECTOR_POSITIVE_BUDGET_INTERFACE.md) 又核清：Birman–Schwinger 惯性等式不识别所需正交投影；\(\mathbf BG^{-1}\mathscr L_\tau\) 不是 \(P_{\operatorname{ran}\mathbf B}\)。这些不应再包装成新被动矩阵失败证明。

旧稿还已支付两个容易被漏掉的消费者。第一，完整 R 的远弧（含近 \(-1\)）为 \(O(t+\sqrt\tau L_\tau)\)，不能从 A 的小谱混进近一通道。第二，完整两球估计保留实际中心相位和全角尾；有 \(\rho=O(t^\gamma)\) 才能推出 \(\Pi_\kappa f_{\tau,\kappa}\to\alpha\) 于每个固定 \(H^{-s},s>1\)。仅 \(\rho\to0\) 不够；更一般的充分率是 \(L_\tau(\log u/u)^s\to0,\ u=\log(1/\rho)\to\infty\)。

后来接受的 fa824 支付选出的 m 个实际相对特征通道对**整个壳核**的源／迹逼近，允许角系数无界。它没有证明全近一投影秩为 m、固定分布角极限、有限频率的 \(b_\perp=0\)，或 (O3) 的尺度控制。旧稿中 P 尚 pending 的历史字样应按此更新；不能因此将泄漏率也更新为已解决。

**新计划的实际增量及其几何账。**

当前任务的有限 j 几何是未知内体 \(B_j\Subset D_j\)，已知外体 \(D_j\) 趋向参考 A；原 \(k,d,p\) 固定。令 Q 为固定包围球，
\[
 V_j=\{u\in H^1(Q):u=0\ {\rm a.e.\ on}\ B_j\},\qquad
 a_j(u,v)=\int_Q(\nabla u\cdot\nabla\bar v-k^2u\bar v)
       -\langle T_k\gamma u,\gamma v\rangle,
\]
\[
 q_j(u,v)=\int_Q(\nabla u\cdot\nabla\bar v+c_0u\bar v)
       -\langle\operatorname{Re}T_k\gamma u,\gamma v\rangle.
\]
此处 \(T_k\) 是完整球 DtN，**不是旧稿的 \(T_\kappa=G_{+,\kappa}J\)**；\(q_j\) 是实形式，**不是旧稿的壁源 \(q_\kappa\)**。计划先固定实 coercive 参考形式，按其真实 L2 谱保留全部
\[
 \lambda_{j,\ell}\le2(k^2+c_0).
\]
剩余全补空间的实部获得相对 q 的 \(1/2\) 余量。这个窗口包含低模与全部相关近共振方向；它不只是任挑的一组近 \(k^2\) 模态，也不假设物理 Helmholtz 全逆有界。跨 j 的重数／阈值交叉均不能靠选一个简单本征支避开。

计划所需的对象，应始终按下表追踪；本表为接口账，不是替 U1 完成它们的证明。

| 拟建对象 | 必须来自的同一物理数据 | 不能替换成什么 |
| --- | --- | --- |
| 低窗、全补逆、moment-normalized lifts \(\Psi_j\) | 实际 \(V_{B_j}\)、同一 \(q_j,a_j\)、整个低窗与整个补块 | 闭腔的几模近似、外体 \(D_j\) 的逆，或预设统一物理全逆 |
| 有限 Schur 矩阵 \(\mathsf Z_j\) | 由这些 lifts 的完整形式配对得到 | 自由实失谐矩阵加独立指定 damping |
| 辐射列 \(\mathscr F_j\) | 同一 lifts 的完整 FF4 出射列，含真实体源及完整壁源 | 任意角函数、几何外重新选的列或有限球谐 |
| 原载荷 \(\beta_j[p]\) | 同一完整 \(\ell_p(v)=\langle(\partial_r-T_k)p,\gamma v\rangle\)，经同一补空间消元；互易评价须由真实 sources 推出 | 自由复 modal load、任意 Herglotz 数据，或把方向平均当新测量 |
| 背景 \(u_j^{\rm bg}\) | 同一 \(B_j\) 的全补空间原 p particular response | 原已知外体的 \(u_{D_j}\)，也不是可调的自由出射背景 |
| 外体对照、moment correction | 实际 \(u_{D_j}\) 的零延拓属于 \(V_{B_j}\)，其低窗矩及补部分都留下 | 仅已知 \(F_{D_j}\) 的一条抽象通道向量，或把整个 \(u_{D_j}\) 当补空间元素 |
| 完整源／恢复残差 | 实际壳差 \(w_j=u_{B_j}-u_{D_j}\)、两壁源及与 admissible recovery tests 的配对 | 单个 lift 的体源、仅限制到极限能量域的 measure 乘积 |

单个 lift 一般在 Q 的实际流体内带低窗体强迫；它不是完整两壁齐次 shell eigenfield。只有重新组合并支付原载荷和两体匹配后，才回到真实 \(w_j\) 的壳方程。C137 的全核源湮灭测试不能先逐列套在这些 lifts 上。

为显示背景必须保留到何处，以下只作计划对象的分解记账。若
\[
 u_{B_j}=u_j^{\rm bg}+\Psi_j c_j,\quad
 \mathsf Z_jc_j=\beta_j[p],
\]
令 \(m_j\) 为其 moment 坐标，\(c_j^D=m_j(u_{D_j})\)，并定义
\[
 r_j^D=u_{D_j}-u_j^{\rm bg}-\Psi_jc_j^D,\qquad m_j(r_j^D)=0 .
\]
则必须保留整个
\[
 w_j=\Psi_j(c_j-c_j^D)-r_j^D.
 \tag{N1}
\]
若该分解的实际 outgoing 延拓已由 U1 支付，精确同远场的通道式应为
\[
 \mathscr F_jc_j=F_{D_j}-F_j^{\rm bg},
 \quad\hbox{等价地}\quad
 \mathscr F_j(c_j-c_j^D)=(r_j^D)^\infty.
 \tag{N2}
\]
右侧不能预先置零；其是否为零须另由实际对象证明。两个差均为同几何、同 p 决定的出射对象，匹配直接给的是整个 \(w_j\) 的远场为零。把其中背景删掉再用 \(\mathscr F_j^*\mathscr F_j>0\) 杀掉系数，会改掉原匹配方程。本卡不使用未完成的 (N1)–(N2) 作为新事实；它们明确当前计划最终公式应保留的项。

与 a29 的接口依然是原幅度。另记 \(A_j=\|w_j\|_{L^2}\)，以免与旧频差 t 混淆；发散支 \(v_j=w_j/A_j\)。既有 a29 身份为
\[
 A_j a_j(v_j,\psi_j)=\langle T_{D_j},\psi_j\rangle
 \longrightarrow\langle T_A,\psi\rangle.
 \tag{N3}
\]
新内容若能约束这个**完整乘积**而非只使 \(a_j(v_j,\psi_j)\to0\)，才会越过其齐次松弛极限。共同正测度、两个实内模态和极限仿射方程已经保留，不能再宣称只需添加它们。

**两种约化可以怎样接，哪些箭头尚不存在。**

同一有限 j 的合法旧接口必须取
\[
 (D_-,D_+)=(B_j,D_j),\quad k_0=k,\quad \alpha=\delta_d.
\]
旧 incoming 源于是是 \(T_{+,j,k}^*\delta_d\)。实际已知 outer outgoing 源则是 \(\partial_{\nu_{D_j}}U_{D_j}[p]\)；两者不能直接相等。既有坐标卡保留的关系是 outgoing conormal map \(\mathcal O=T^*S_+\)，并以可逆的 incoming/outgoing 变换连接 Q 与物理壳背景层。\(S_+^*\) 修正、完整平滑散射背景及 \(-1\) 核必须一起带回；此处没有新增另一物理入射数据。

| 比较轴 | 旧结果 | 新计划 | 合并时仍需支付 |
| --- | --- | --- | --- |
| 变化参数 | 固定一副 pair，\(\kappa\to k\)；另有正则化 \(\tau\) | 固定 k，\(B_j,D_j\) 随 j 变化；另有 \(A_j\) | 旧 \(O(|\kappa-k|)\) 常数依赖该 pair；不能拿来作 \(o(1/A_j)\) 几何恢复率 |
| 有限空间 | 外壁 X 的完整坏空间；角空间中实际 R 的近一弧 | 实际流体 \(V_{B_j}\) 的实 shifted-form 低窗 | 源、域、投影三者间的实际映射及定量控制；不是相同维数就相同空间 |
| 共振与零模 | shell E、\(\ker Q\)、近一 R 通道三个对象已区分 | 全低窗、实际出射 Schur 近核、极限 trapped kernel | 不将 E、\(\ker Q\) 或任一个实窗口互认；特别保留 R=-1 |
| 小尺度 | \(\varepsilon_i\)、\(\tau\)、频差 t，完整导数 Gram | \(\lambda_{j,\ell}-(k^2+c_0)\)、全 Schur 奇异尺度、辐射列、\(A_j\) | 这些不是同一个数；没有已给的统一尺度比较 |
| 源加载 | \(b_\kappa=W^{1/2}T_\kappa^*\alpha,\ \ell=Y^*f\) | \(\beta_j[p]\) 与实际列由互易关联 | 不能选独立 modal coefficients；点值加载也不自动由 L2 辐射范数统一控制 |
| 下游 | 若旧率成立，逼近指定兼容 \(\alpha\) | 若新界成立，可能约束某个 a29 分支 | 还需独立源分离或真实恢复／核心定位；两项等价约化相接不会自行产生矛盾 |

固定每个 j 可以合法进行旧频率测试；这不授权让旧常数在 j 上一致，也不授权在已给同数据之外微分频率等式。反之，新计划即使证明低窗维数有统一有限上界，也不生成旧实际近一投影及其源范数的比较。真正可复用的是保全补块、核、原加载和 cross terms 的方法及旧精确身份；当前没有可直接移植的谱投影识别。

**被动性为何不提供缺失的独立预算。**

旧稿的正补偿已经把“补空间不够正”从借口变成了 (O3) 的具体剩余项。再作一次正 Gram completion，或证明 \(\beta\) 在某 radiation matrix 的 range 内，都不估计实际载荷经小 Schur 块后的放大量。旧 \(\ell\) 由 f 决定，新 \(\beta[p]\) 由原 plane 决定；它们均没有自由，但这种代数关联也没有给统一响应界。反过来，任意自由选择不遵守原加载的抽象矩阵，只能诊断更弱的代数命题。

n27 提供更接近问题的反压，而且须保持作者级身份。其同一实际合法 genus-five 几何、完整补逆与实调谐给出的尺度是
\[
 s_h=h^3e^{-\mu/h},\qquad
 F_h^{\rm ord}/s_h\to F^{\rm ord},\quad
 \beta_h[p]/s_h\to\beta[p],\quad
 \mathsf Z_h/s_h^2\to A-ikG .
\]
这里 \(F^{\rm ord}\) 特指 n27 的 ordinary 远场列，\(G=(F^{\rm ord})^*F^{\rm ord}\)，加载为 \(4\pi f(-d)\)；若改用 FF4 列，辐射 Gram 常数相应为 \(k/(16\pi^2)\)，不可只改加载不改损耗。选定的真实方向／固定旋转保持原 k,d、系数一。

在其非零加载方向，系数可以按 \(1/s_h\) 放大，而完整外部修正保持 order one。完整补背景趋向 filled-ball 的原响应；不能把它抹掉。这解释了为何“load 随 leakage 一起小”仍不足以界定内部幅度。其 S/P 独立阅读无 gap 是另一个助手的 ADVICE，本卡只读 S/RESULT 和完整审读卡，未重审构造。**它没有精确同数据第二体或完整第二零壁，不能用来反驳一个真正仅对精确匹配子类成立的新估计。**

R019 另给不同层次的约束：辅助 entire 的 \(t\delta_d+h_t\) 与完整 smooth 修正是必须容纳的历史正面机制；80586 只在实际共场前件下接受其同几何后果。其原 pure-p 分离材料构造也保留全部共同远材料源，不能截成原 CB 内外对。因而原子结构、严格辐射正性或一般实互易性若声称排除所有这类物理相容性，必须说明额外几何或纯 p 输入在哪一步进入。它们不能只凭“有原子”作排除。

既有 [N_complex_frequency_passivity_20261021.md](../../literature/notes/N_complex_frequency_passivity_20261021.md) 还已区分单体 Herglotz 正性与相对响应：两单体之差或 \(S_+^{-1}S_-\) 没有已给正性，复频原载荷也变化。本轮没有重开该路线或把实频 Gram 包装成新的相对 Herglotz 输入。

**缺失的独立内容：以 C137 的成功标准定位。**

C137 的正面输入并非“最终能定义一个分离泛函”。它先由固定参考的真实微分结构与**全核**构造 \(\ell_0\)，独立得到
\[
 \ell_0(p)=1,\qquad \ell_0(G_0E_0)=0,
\]
再在它的同一受控双壁几何上保留两个完整误差
\[
 \ell_0(g_e^F)=
 \ell_0((G_F-G_0)u)
 +\ell_0\!\left(G_0R_0(A_0-A_F)u\right),\qquad u=e\circ F.
\]
第一项含源核、法向、面积变化；第二项含全方程残差经过整个参考核的约化逆。独立于同数据假设的**内障碍原载荷**响应预算再给
\[
 |\ell_0(g_e^F)|\le\varepsilon_{\rm src}(F)\|u\|_2,\quad
 \|U_-^F[p]\circ F\|_2\le A_*(F),\quad
 \varepsilon_{\rm src}(F)A_*(F)<1 .
 \tag{C137}
\]
完整再现 \(g_e^F=p\) 才与该严格预算矛盾。实际共振、重数变化及额外模式都保留。

对当前任意未知 \(B_j\) 而言，已知 \(D_j\) 的响应受控，不能变成 \(U_{B_j}[p]\) 的预算；其几何也未送入 C137 同一个 F 的两壁系数误差控制。旧角源约化没有制造 \(\ell_0\) 的独立几何湮灭性质，新低窗约化没有制造 (C137) 的严格乘积。因此缺失的不是又一个 Schur 等式，而是**在精确匹配子类中，对原单位加载所选择的完整几何源，提供一个不以未知内响应、逆泄漏或待证源距离为定义的严格控制**。这可以针对实际相关向量，未必要求对所有单体或所有输入有全逆上界。

具体到 a29 发散支，未付量仍是 (N3) 中 \(A_j\) 放大后的恢复／完整反作用；到有界支，控制 \(A_j\) 也未自动识别 off-core 源或排除屏障。两种约化均没有把一个预先指定的、检测原 \(T_A\) 的 ambient 测试变成具有足够恢复速率的 admissible 测试。用其待证最小成本、\(\|\mathsf Z_j^{-1}\beta_j[p]\|\)，或“p 到源像的距离”重新命名常数，没有新增输入。

C043 phase032 的实际两源、质量、mask 二值化及强梯度机制仍为正面历史：递减内体趋零体积核心、补集连通及相应强恢复，才支付它的完整结论。这里受控接近参考的是外体，未知内体没有旧内递减／强恢复前件，有效屏障仍待排除；不能交换两个角色或从远场相等直接转移该强恢复。没有降低 C043 原正确结果的范围，也没有把它重复算作新紧性。

**可执行的去重结论与本轮停止点。**

应直接复用旧 (O1)–(O3)、两球消费者、R=-1 分离、单向量预算和完整 Schur 交叉项；不用再证明有限维、正 Gram、source range 或“张成后仍有尺度项”。也不重复 a29 的共同 measure／两模态诊断，或 n27 的实际高响应构造。

U1 真正尚有辨识价值的工作，是完成其指定的**有限 j 真实源、linked load、全补背景及已知外体 moment correction**，判断精确匹配是否在这些几何对象上增加独立可估计约束。仅把 (N2) 写成 augmented Gram、或把 \(A_j a_j(v_j,\psi_j)\) 改名为 source-distance，并不越过旧边界。本卡没有建议中断该 probe，也没有先行判定其最终失败。

此次没有一个已准备好的新原源输入可单独交给 worker。尤其不把“证明 (O3) 小”“证明原载荷响应有界”“证明背景不在列像”列成新发现。已有可靠消费者是 C137 的独立严格预算；它所需的一般几何输入尚未从本次比较中获得。没有据此关闭一般 N 或否定完整有限 j 研究的可能性。

**实际阅读、绑定与执行边界。**

| 本轮对象 | 实际覆盖 |
| --- | --- |
| 旧 SPECTRAL_SOURCE_LEAKAGE | S 1–237；P 连续 1–205、206–405、406–574，合计全文；RESULT 1–124 全文；SOURCE_SCOPE、READY_FOR_GATE、PUBLICATION.json 全文；自然报告 20261021T143605Z.md 全文 |
| 旧稿身份 | native gm_get 实际回读 status/claim/links；五个本地文件均实际 sha256sum，与 publication 相符。S：9dbe202c4a4ecbec7dc7fb45b7b3e495796c6192c23e6eb0794fdc71e750bf37；P：2ce5e79b448ac3012c0c0cba90e3dd5d057534eaed2aabc6d34be543a41fe1b7 |
| 当前计划 | U_N_FINITE_J_RESIDUAL_COUPLING.md 全文；2c32e5da071932f5 native evidence 全文。没有读取或判定 U1 新轮活动证明 |
| a29 | 既有 N_RELAXED_SOURCE_WHOLE_INDEPENDENT_REVIEW.md 全 186 行回读；不重读／改动冻结 S/P。保留 S SHA256 2af39bf32f890b871ab0f6af43078eae5711acfcff77f91e0ebf095295827c0c、P SHA256 90c8afd7f2c21e9e413f72f9bf2e062f1fe8f3184aaf0ff2fd4b0aeaf9e8436c 及该卡原个人阅读信用 |
| 已接受接口 | daf802、2abf、fa824、80586 native 完整 statement，本轮均未重新读 proof |
| 机制卡 | ONE_VECTOR_POSITIVE_BUDGET_INTERFACE、C137_REMAINDER_AND_INNER_BUDGET_SCOPE、N_affine_remainder_architecture、N_complex_frequency_passivity 全文；C043_POSITIVE_CAPACITY_LIMIT_INTERFACE 全文并对截断中段以 125–206 重叠读取补齐。沿用其准确原文／原审信用，不冒称本轮重读历史原 P |
| n27 | 当前公开 S 1–201、RESULT 1–67 全文；C_TUNED_ACTUAL_SOURCE_WHOLE_INDEPENDENT_REVIEW 1–165、166–288 全文。本轮没有重读其 P 或接受其作者定理 |
| 当前指令 | 本任务、PROBLEM；OPERATOR 当前授权／语言段；GUIDANCE 当前各半分配及源范围条款。ROUTES／最新 checkpoint 的长返回仅作状态定位，不申领整篇阅读 |

最初 MCP 带短 project 参数返回错误，省略参数使用本会话 pinned 项目后成功；未修改配置或存储。旧 R019 证书卡仅定位阅读，未作为新的承重证书或重审结论。

唯一写入为本卡。没有 actor／gate／数学计算、private-memory 读取、worker TASK 修改、根路线／GM／truth／Goal／model／account 修改、其他项目或 C158 访问、外部通信或发布。维持原 3C3U、U 内 N2X1；本有界比较自然完成。
