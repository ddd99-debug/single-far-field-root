**原墙秩二假设到泛型暴露 X 排除：有限参数消费者与实际正则性**

2026-10-21 UTC · existing sub56 · execution_backend: PHAROS · **ADVICE_ONLY / CONDITIONAL**。
执行 `tasks/launch-20261021/helper_x_rank_to_generic_exclusion_interface.md`。
本卡不审查 n22 的 K1/K2、形状导数公式或秩证明，不预记其成立；不提交事实。

**判断。** 如果 n22 所述的“每个原 CB 障碍、每个实际 conormal 零点、原墙实法向速度的求值微分满实秩二”确实成立，则可以用一个有限参数族完成所问消费者，无须无限维 Sard–Smale。紧性只用于一个固定障碍的完整紧墙面；无需整个拓扑类紧、统一参数个数或统一扰动半径。关键补充是实际拉回 conormal 的联合 \(C^1\) 正则性及形状到墙面 \(C^1\) 函数的连续性。

已有 primary 文献提供直接对应的高阶 material-field 定理；选择一个非极限指标，再保留真实法向变换，即可形成精确的正则性调用。这里的源引与适配尚不是本项目新接受事实。即使全部条件支付，所得也是：**每个原 ambient-isotopy 类中有一个 \(C^\infty\) 开稠密集合，其成员排除所有暴露 X 竞争者。** 不能据此说所有 X-free 形状组成的整个集合都开，不能说一般唯一性或完整泛型唯一性已得。

**已有输入与本次边界。**

| 输入 | 本次实际使用及身份 |
|---|---|
| `e069ec44db95bf21`，本次原生 `fact_get` 全 statement | 原固定单位 \(p\)、完整 FF4 相等的不同 CB 对恰入 N 或 X；每条非空暴露闭圈包含在两侧实际 \(q_D^{-1}(0)\) 中。这是最终 X 出口的已接受输入。 |
| `f0504a2b98a31670` part 0，本次原生回读 | 任意固定合法参考的同 \(p\) 物理零延拓场在 ambient \(C^1\) 小扰动下 \(H^1\) 连续，且保持拓扑。**没有**由此得到壁上 \(q\) 的 \(C^1\) 连续。 |
| C137 packet002 Lemmas 2、6 的既有来源卡 | 固定外球完整 DtN、完整弱逆、原单位入射负载与 Neumann 小扰动。这是下述正则性适配的起点；不搬用双壁源预算。原件/原审阅读归原卡读者，本次不重证。 |
| `56c5c4b65c66dea4`，本次原生定位与范围回读 | 已接受的特定 near-C046 暴露几何消费者；它没有覆盖任意原 CB 类，亦未给本次秩假设。 |
| C054 两份已完成形状范围卡 | 正半径新增球的真实物理控制秩、已有强横截条件的开放性、同拓扑 NA 稠密性均保持历史归属。新增球控制不是原 CB 原墙速度；这些旧结论不计本次新数学。 |
| GM `20447af8b2ec6ea0`，本次原生完整回读 | 已完成 kernel-source 卡的共享状态；只用于确认 n22 的来源支持已经交接，不再展开其核或秩论证。 |

**精确条件命题。**

先固定 \(k>0,d\in S^2,p(x)=e^{ikd\cdot x}\)，系数恒为一。固定一个原问题允许的 CB ambient-isotopy 类 \(\mathscr C_{\mathcal I}\)。其形状拓扑是完整紧墙面的光滑嵌入拓扑模去光滑重参数化；局部可用参考墙上的实光滑法向图。紧源流形上，通常 Whitney \(C^\infty\) 拓扑就是由各有限阶 \(C^m\) 半范数生成的 Fréchet 拓扑。讨论始终限于原 \(C^\infty\) 障碍。

对 \(D\in\mathscr C_{\mathcal I}\)，记 \(\Gamma=\partial D\)、\(q_D=\partial_{\nu_D}U_D[p]\)。若 \(\Phi\) 是恒等附近的实光滑、紧支撑 ambient 微分同胚，定义
\[
 \mathcal Q_D(\Phi)(y)
 :=q_{\Phi(D)}(\Phi(y))\in\mathbb C\simeq\mathbb R^2,
 \qquad y\in\Gamma.                                      \tag{Q}
\]
这里是物理法向导数的 material pullback，不是移动壁上未定义的 Eulerian 点值，也不另作相位/幅度归一化。

以下三项是消费者的可调用前件。

1. **R-family：** 对每个 \(D\) 及任意有限组实光滑紧支撑向量场 \(V_1,\ldots,V_N\)，只要 \(\Phi_t=I+\sum_jt_jV_j\) 在参数 \(t=0\) 的某个邻域内为微分同胚，
   \[
   Q(t,y)=\mathcal Q_D(\Phi_t)(y)
   \]
   在该参数邻域乘完整 \(\Gamma\) 上为联合 \(C^1\)。只需要这个有限参数结论，不需要先造一个 Fréchet 光滑散射流形。
2. **R-open：** 在每个形状图册中，形状到 (Q) 的映射连续进入 \(C^1(\Gamma;\mathbb R^2)\)。这是整个形状空间中开放性所需的另一输入；仅知道各有限族联合连续不自动等于这个结论。下文给出 ambient \(C^4\to C^1\) 的充分实现。
3. **H-rank（纯条件，n22 所有）：** 对每个 \(D\in\mathscr C_{\mathcal I}\)、每个 \(y\in\Gamma\) 满足 \(q_D(y)=0\)，存在两个实光滑法向速度 \(h_1,h_2\)，其原墙 ambient 实现 \(V_i|_\Gamma=h_i\nu_D\) 使
   \[
   \operatorname{span}_{\mathbb R}
   \left\{\left.\partial_s\mathcal Q_D(I+sV_i)(y)\right|_{s=0}:
   i=1,2\right\}=\mathbb C.                              \tag{H}
   \]
   导数必须是 (Q) 的实际导数。此处不证明它，不从自由复边值、源中心或空间微分推断它。

在这些前件下，条件命题的结论为：
\[
 \mathscr T_{\mathcal I}:=
 \{D\in\mathscr C_{\mathcal I}:q_D:\Gamma_D\to\mathbb R^2
                    \text{ 横截于 }0\}
\]
在上述 \(C^\infty\) 形状拓扑中开且稠密。每个 \(D\in\mathscr T_{\mathcal I}\) 的 \(q_D^{-1}(0)\) 有限，允许为空；对任意原合法 CB 竞争体 \(B\ne D\)，如果原完整 FF4 相等，则只能有
\[
 \overline B\Subset D\quad\text{或}\quad\overline D\Subset B. \tag{N-remains}
\]
没有对 \(B\) 加同拓扑、同参考邻域或几何预算。若 R-open 是由 \(C^4\to C^1\) 连续性支付，则同一集合也在**光滑障碍集合所带的相对 \(C^m\) 拓扑**中开且稠密，\(m\ge4\)。这不是把原问题扩展到仅 \(C^m\) 的障碍，也没有声称 \(C^1\) 形状拓扑中的开放性。

**为什么有限参数路线确实闭合。** 以下是条件消费者的接口核对，不是 n22 的秩证明。

固定 \(D\)，令 \(Z=q_D^{-1}(0)\subset\Gamma\)。\(q_D\) 光滑、\(\Gamma\) 紧，所以 \(Z\) 紧。若 \(Z=\varnothing\)，整个墙上有正的模长下界，R-open 已给一个无零邻域，不必选参数。

若 \(Z\ne\varnothing\)，在每个 \(y\in Z\) 按 (H) 选一对速度。先由 R-family 使这两列的实 \(2\times2\) 行列式在 \(y\) 附近连续；选相对开片 (O_y)，其稍小开片的闭包仍在该行列式非零处。紧性给有限个稍小片 \(O_1,\ldots,O_J\) 覆盖 \(Z\)，及有限组速度 \(h_1,\ldots,h_N\)。每片对应的一对列在其闭包有正的行列式绝对值下界。方向数不要求为二，也不要求在不同片使用同一对列。

所有速度可以在**同一个**完整墙 tubular collar 中延拓：用法向投影和沿法线的实 cutoff，将 \(h_j\nu_D\) 延成 \(V_j\in C_c^\infty(\mathbb R^3;\mathbb R^3)\)。它们共享一个紧支撑区域。取
\[
 V_t=\sum_jt_jV_j,\qquad\Phi_t=I+V_t.
\]
统一缩小参数球，使 \(\|DV_t\|_\infty<1/2\)。于是 \(\Phi_t\) 为全局双 Lipschitz 光滑微分同胚，远处恒等；\(s\mapsto I+sV_t\)，\(0\le s\le1\)，给 ambient isotopy。完整材料、完整墙、完整自身外域分别被映到其像，路径连通性、墙连通性、柄和自身外域连通性均保留。没有新增材料、壁分量或照明。可令支持严格位于固定截断外球以内，保留外球整个恒等 collar。

令 \(O=\bigcup_iO_i\)。R-family 给同一有限族全部参数列的连续性，因此再缩小**同一个**参数球后，每片原来选定的两列在所有小 \(t\) 及该片闭包上仍独立。另一方面，若 \(\Gamma\setminus O\ne\varnothing\)，则
\[
 \mu=\min_{\Gamma\setminus O}|Q(0,y)|>0.
\]
联合连续性和紧墙面给 \(\sup_\Gamma|Q(t,\cdot)-Q(0,\cdot)|<\mu/2\)。所以不会在初始零点邻域之外产生新零点。若补集为空，这一步无条件可检。于是
\[
 Q(t,y)=0\ \Longrightarrow\ y\in O,
 \qquad\operatorname{rank}_{\mathbb R}D_tQ(t,y)=2          \tag{U}
\]
对所有充分小参数成立。这里已明确支付“所有附近参数点”；不是把基准形状上的秩直接宣布为邻域中的秩。也不需要重新调用附近各 (D_t) 的独立秩证明。

现在参数空间取开球 \(P\subset\mathbb R^N\)，墙面是无边界的二维流形 \(\Gamma\)，目标为 \(\mathbb R^2\)，子流形为 \(\{0\}\)。由 (U)，\(Q:P\times\Gamma\to\mathbb R^2\) 横截于零。其联合零集 \(W\) 是 \(C^1\) 流形，
\[
 \dim W=N+2-2=N.
\]
对投影 \(\pi:W\to P\)，参数 \(t\) 为正则值当且仅当 \(Q_t\pitchfork0\)。具体地，
\[
 T_{(t,y)}W=\{(a,v):D_tQ\,a+D_yQ\,v=0\};
\]
在 (U) 下，投影对所有 \(a\) 可解恰等价于 \(D_yQ:T_y\Gamma\to\mathbb R^2\) 满射。Morse–Sard 的正则度阈值是
\[
 r>\max\{0,\dim W-\dim P\}=0.
\]
故整数 \(r=1\) 已够，**不随 \(N\) 增加**。好参数稠密，且其补集在有限维参数球中为 Lebesgue 零测；这里的测度不传成无限维形状空间的概率。

好参数还开：若一列坏参数趋于 \(t\in P\)，其坏零点在紧 \(\Gamma\) 上有收敛子列；联合 \(C^1\) 连续性使极限仍是零点且空间导数不满秩。因此坏参数集在 (P) 中闭。故本有限族中实际得到开稠密的好参数，不只是一个抽象残余集合。

对好参数，二维墙到二维目标的正则零集为零维闭子流形；紧性使它有限。只有参数微分秩二尚未给这件事，Sard/投影步骤不可省略。有限集合不能包含 e069 的非空光滑闭圈，故 X 被排除。

**由一个族到真实 \(C^\infty\) 形状拓扑。** 对每个有限 \(m\)，
\[
 \|\Phi_t-I\|_{C^m}\le\sum_j|t_j|\,\|V_j\|_{C^m}\longrightarrow0.
\]
给定 \(D\) 的任意 \(C^\infty\) 开邻域，其包含一个有限阶半范数基本邻域；上述有限族趋于 \(D\)，并在任意小参数球中有好参数。因此该**实际**光滑拓扑中的稠密性直接成立，无须将某个有限 \(C^m\) 残余集合与 \(C^\infty\) 取交后猜测仍稠密。

开放性则对任意已经横截的 \(D\) 使用 R-open：有限零点附近的空间雅可比有正下界，紧补集上的 \(|q_D|\) 有正下界，小 \(C^1\) 函数扰动保留二者。此论证在形状图册中成立，并因重参数化不改变横截性而下降到形状商空间。这里不要求形状空间全局紧，不要求未知竞争体紧，也不需要无限维 Sard 的可数基/Fredholm 设置。开稠密集当然残余，但“残余”本身一般不推出开；本任务的开性来自上述明确的 \(C^1\) 稳定性。

**有限参数横截性的准确来源。** Morris W. Hirsch，*Differential Topology*，GTM 33，Springer，1976；本次读大学保存的[原书扫描](https://math.stanford.edu/~ralph/math215b/Hirsch.pdf)，Chapter 3 §1 Theorem 1.3（p.69）及 §2 Theorem 2.7 与其全证明（pp.79–80）。2.7 要求无边界 \(C^r\) 参数/定义/目标流形、联合 evaluation \(C^r\) 且横截于目标子流形；结论为好参数残余稠密，目标子流形闭且到 strong \(C^r\) 映射空间连续时还开。紧定义域上 strong/weak \(C^r\) 拓扑相同。

扫描 p.79 的 (c) **确实印成** \(r>\max\{0,\dim N+\dim A-\dim M\}\)；页图已核，不当作 OCR。p.80 自己的投影维数和 p.69 Morse–Sard 给一般所需式 \(r>\max\{0,\dim M+\dim A-\dim N\}\)。本次只用 \(\dim M=\dim N=2,\dim A=0\)，两式均为 \(r>0\)，且上文已直接核查投影维数。因此没有默改来源或依赖有歧义的一般维数版本。参数球取开球，不把闭参数球的边界带入定理。

**实际正则性的一个足够且可核查的实现。**

最小消费接口是 R-family 的联合 \(C^1\) 和 R-open 的 \(C^1\)-值连续性；不要求所有阶的形状导数、参数解析性或壁的空间解析性。一个方便的非极限充分输入是
\[
 \Phi\longmapsto u_\Phi:=U_{\Phi(D)}[p]\circ\Phi
 \quad\text{为 }C^1\text{ 映射进入固定壁 collar 的 }H^4. \tag{R4}
\]
参数以紧支撑 ambient \(C^4\) 范数控制；也可先在 \(W^{4,\infty}\) 小邻域证明后限制到光滑向量场。这里 \(C^4\) 是一个明确的充分选择，不声称它是最优几何正则度。

C054 §7 已有以足够高阶 ambient 小量（原卡记为 \(C^8\) 的充分选择）把拉回场提升到 \(C^2\)、再控制除距离场 \(C^1\) 的稳定性机制；这项历史信用保留。为了本次 \(C^\infty\) 出口，并不必须把有限阶充分控制降到四阶；这里只把材料场和物理 conormal 之间的可调用空间接口写明，不把标准升阶或阶数选择计为新突破。

原始研究来源：P. Escapil-Inchauspé、C. Jerez-Hanckes，*Shape differentiability of Helmholtz scattering problems via explicit shape calculus*，[arXiv:2011.10344v1](https://arxiv.org/abs/2011.10344)，Theorem 3 的 **domain-to-material-solution 第一行**，配合 Problem 1 的 sound-soft \(\beta=0\) 分支、§5.1 Lemma 15/Theorem 17/Corollary 18、§6 的 Banach 设置及 §6.1。原文使用 \(r,q,k\) 表示壁、数据及速度正则度；取
\[
 r_{\rm src}=q_{\rm src}=k_{\rm src}=3,
 \qquad \dot s=3,
 \qquad W^{4,\infty}\longrightarrow H^4.
\]
原 \(C^\infty\) 壁和固定整函数平面波满足这些要求；这里 \(k_{\rm src}\) 不是物理波数。该材料场行给所需邻域中的连续 Fréchet 可微性，局部化到一个固定闭壁 collar 即为 (R4)。不调用其极限 Sobolev 指标或全强度 Cauchy-data 行；既有来源卡指出的部分 Cauchy 公式记号问题不靠忽略来消除。

以下是本题必须保留的**适配**，不是再引一个谱定理。设
\[
 a_\Phi(y)=|D\Phi(y)^{-T}\nu(y)|.
\]
物理法向满足 \(\nu_{\Phi(D)}\circ\Phi=D\Phi^{-T}\nu/a_\Phi\)，且 \(u_\Phi|_\Gamma=0\)。因此在完整参考墙上
\[
 \mathcal Q_D(\Phi)
 =\frac{(D\Phi^{-T}\nu)\cdot(D\Phi^{-T}\nabla u_\Phi)}{a_\Phi}
 =a_\Phi\,\partial_\nu u_\Phi.                           \tag{normal}
\]
不能将物理 \(q\circ\Phi\) 无条件写成参考 \(\partial_\nu u_\Phi\)。有限 \(C^4\) 小邻域中 \(a_\Phi\) 为正且在 \(C^3\) 中连续可微。三维 bulk 的法向迹给
\[
 H^4\longrightarrow H^{5/2}(\Gamma)
 \hookrightarrow C^{1,\alpha}(\Gamma),\qquad0<\alpha<1/2.
\]
(R4)、(normal) 因而支付 \(C^4\to C^1(\Gamma)\) 连续可微性，进而同时支付 R-family 与 R-open。此处阈值使用二维墙面的 Sobolev 嵌入；\(H^1\) 的弱 conormal 迹至多在负阶空间受控，不能替代这一箭头。

**若工人不直接采用该 primary 定理，内部应支付的恰是这一条引理。** 不需要再搜一批泛型性论文。取包含全部扰动支持且外 collar 不动的球 \(B_L\)，固定域 \(\Omega=B_L\setminus\overline D\) 及
\[
 V=\{u\in H^1(\Omega):u|_\Gamma=0\},\quad
 J_\Phi=\det D\Phi,\quad
 A_\Phi=J_\Phi D\Phi^{-1}D\Phi^{-T}.
\]
完整弱问题是
\[
 \int_\Omega A_\Phi\nabla u_\Phi\cdot\nabla\bar v-k^2J_\Phi u_\Phi\bar v
 -\langle\Lambda_L^{\rm out}\gamma_Lu_\Phi,\gamma_Lv\rangle
 =\langle(\partial_r-\Lambda_L^{\rm out})p,\gamma_Lv\rangle. \tag{weak}
\]
右侧完全固定，因而没有把 total field 当成出射场，也没有在形状变化时改动原 \(p\)。C137 的完整 \(V\to V'\) 逆加 Neumann 小扰动给统一 \(H^1\) 解与参数导数；f0504 part 0 已提供相应弱连续基线，但未陈述 (R4)。

余下应在固定光滑壁图中写出：\(C^4\) 几何小量使 \(A_\Phi\) 在 \(W^{3,\infty}\) 中受控且一致椭圆；用内外两层固定 collar 的 Dirichlet \(H^4\) 估计，将解的 \(H^1\) 连续性升至局部 \(H^4\)。解差的源是
\[
 \operatorname{div}((A_\Psi-A_\Phi)\nabla u_\Psi)
       +k^2(J_\Psi-J_\Phi)u_\Psi,
\]
在内层所需 \(H^2\) 范数中趋零。参数导数的源为
\[
 -\operatorname{div}((\partial_tA_\Phi)\nabla u_\Phi)
       -k^2(\partial_tJ_\Phi)u_\Phi.
\]
应以同一估计处理差商余项及导数连续性，最后用 (normal) 取迹。这明确指出了需要的均匀常数与收敛范数，不能用“每个参数处各自光滑”或“逐点 Gateaux 导数存在”代替联合 \(C^1\)。完整外逆及原负载一直保留，未假定内部 Dirichlet 无共振。

PZ 的可借鉴处恰是“先在弱解空间建立形变，再用边界椭圆正则性进入法向求值空间”。本次回读 Payne–Zhao v1 §3.3 开头及 Theorem 3.8/证明，pp.19–21，确认其 \(\gamma\) 为 \(C^{m-2}\)、法向拉回有非零实因子。它的实标量本征函数、可变本征值及 \(m>n\) 的泛型结论不替代本题复强迫散射的 (R4)、(H) 或 \(2\to2\) 维数。原 Claim 3.9 的秩证明不在本次复审范围。

**旧已解、新缺口与剩余 N。**

| 层次 | 准确状态 |
|---|---|
| 有限维 Sard、紧零集有限覆盖、稳定性、真实 ambient 法向延拓 | 标准/已有方法；本卡给出此消费者的完整接口，不计为新控制机制。 |
| 高阶材料场的正则性 | 已定位精确 primary Theorem 3 的非极限充分版本；须由工人正确导入或内证 (R4)/(normal)，才成为本项目可用前提。没有发现须转向无限维理论的新阻碍。 |
| 原 CB 原墙的实际复求值秩二 | n22 未验证假设；kernel 源卡不能预先支付它。本卡没有审其证明。 |
| 若秩成立后的范围增量 | 任意原 ambient-isotopy 类的 \(C^\infty\) 开稠密 X 排除，而非固定 near-C046 或新增分离球类。这个增量目前是条件式。 |
| 一般 CB / 全部纤维 / 同数据形变路径 | 均未由本卡支付。所有试探形状仍用同 \(p\)，但其远场通常改变；没有构造或假设一个保留原远场的变形路径。 |

`9777c4cd61c4e2fd` 的第一结论（本次原生回读）是：严格嵌套同数据原对的**整个外壁**解析。因此，若已知 \(D\) 有一个真实非解析嵌入壁点，它排除的是 \(\overline B\Subset D\)，即已知 \(D\) 为外体的方向。对 \(\overline D\Subset B\)，该结论只使未知外体 \(B\) 的壁解析，完全不与已知内体 \(D\) 的 NA 点冲突。内体的壁是其自身外域的边界，不能因此宣称原内场已跨它解析延拓。有限 conormal 零集也没有排除一个不接触原壁的额外零墙。故泛型 X 排除单独仍留下两种 strict N；另加 NA 也只消掉其中一种。C054 已有 NA 稠密性不能将尚缺的另一方向改名为完成。

**至多一个下一工人问题。** 建议仅在既有 n22 的自然边界，整合一份“原固定 \(p\) 的完整墙 conormal 正则性及有限参数条件消费者”：明确证明/引入 (R4) 和 (normal)，把届时确实可引用的原墙秩结论作为唯一新控制输入，完成上面的紧覆盖、邻域秩、\(C^\infty\) 开稠密与 e069 出口。若 n22 自己已经支付 (R4)，不再另派同义正则性任务。此题的技术终点明确，和 K1/K2/秩证明不重叠；它不是另一个核证明、新预算或一般 N 任务。当前不启动 actor、不占 gate，也不等待 n22 的结果才交卡。

**版本与实际阅读账本。**

- 本次完整读任务及 PROBLEM；读取当前 GUIDANCE 指令/角色及最新状态，OPERATOR 仅遵循当前授权与中文偏好，不执行旧时间线。原任务包只作来源定位，不记其长输出为全文研究阅读。
- 原生工具实际回读上述 GM 与 e069；f0504 只消费 part 0，9777 只消费第一结论，56c 只作固定参考范围定位。正文保留的旧 AUTHOR 页眉不推翻原生 fact 身份。没有读取 worker 私有记忆或 n22 当前证明。
- C137/C054 使用已完成公开来源卡的相关段，未在本轮重开历史 P/review；原阅读信用保留。先前 kernel 卡已交 GM，本轮不重做其来源链。
- **Hirsch：** 1976 书本扫描，大学 URL；扉页版本、p.69 的 1.3、pp.79–80 的 2.7 与完整证明实际读取。PDF 页89、90的页图已直接核，尤其 (c) 的倒置印式。PDF 元数据的 2017 扫描生成时间不是新版本。[PDF](../../literature/papers/Hirsch_Differential_Topology_1976_stanford.pdf)、[提取文本](../../literature/papers/Hirsch_Differential_Topology_1976_stanford.txt)、[p.79](../../literature/papers/Hirsch_1976_parametric_p79.png)、[p.80](../../literature/papers/Hirsch_1976_parametric_p80.png)。PDF SHA256 `3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e`。未声称读整本或其所有低正则 Sard 证明。
- **Escapil-Inchauspé–Jerez-Hanckes：** 复用既有 v1 PDF，2020-11-20 arXiv 版本；页面只列 v1，PDF 扉页另印 submitted August 5, 2021，据实保留。本轮回读 §2 的域/迹/外域范数及 Problem 1；Theorem 3/4；§4.1–4.2 的真实变形及 material 定义；§5.1 Lemmas 15–16、Theorem 17/Corollary 18 的正文证明；§6 全部 Banach 设置、Table 2、§6.1 完整连续可微论证。§5.2 只定位，不调用其极限指标。直接核 p.6 与 p.18 页图。[PDF](../../literature/papers/2011.10344v1.pdf)、[文本](../../literature/papers/2011.10344v1.txt)、[Theorem 3 页](../../literature/papers/2011.10344v1_theorem3.png)、[§6.1 页](../../literature/papers/2011.10344v1_section6_1.png)。PDF SHA256 `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9`。这是 primary 来源及本题适配，不是本项目原生接受。
- **PZ：** 复用[原完整来源卡](../../literature/notes/X_actual_conormal_transversality_sources_20261021.md)，本轮只新回读 v1 pp.19–21 的正则性/3.8/法向变换，不重记 Claim 3.9 全证明阅读；先前完整阅读信用按该卡保留。Kirsch 本轮仅复用已完成形状导数卡，不将远场导数当本次高阶壁迹来源。
- 公共窄查只围绕 finite-parameter transversality 原书与已有 Helmholtz material-regularity 论文；未扩展文献综述。Stanford 大 PDF 的 web 解析受大小限制，改用公开 URL 下载和本地阅读；IMPA 链接返回404，未作为读取证据。图片生成仅为文献页图阅读，不是数学计算。

本次仅新增本报告与所列公开 source PDF/文本/页图；无事实提交、验证调用、actor/Goal 操作、数学计算、物理构造、私有记忆读取、GM/事实图/根策略记录编辑或对外发布。报告为有界条件架构建议。
