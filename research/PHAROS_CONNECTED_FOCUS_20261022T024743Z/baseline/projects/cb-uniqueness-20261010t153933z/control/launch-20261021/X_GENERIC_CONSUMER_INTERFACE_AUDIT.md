**X 泛型消费者接口：独立正则性与来源范围审查**

execution_backend: PHAROS  
reader: sub57  
date: 2026-10-21 UTC  
status: ADVICE_ONLY；有限参数消费者未见逻辑缺口；高阶正则性来源转用需保留下述精确限定与修补。  
任务：tasks/launch-20261021/helper_x_generic_consumer_audit.md。完整整合证明仍归 b14。

**判断先行。** sub56 的条件消费者在 R-family、R-open 和原墙实际形变秩前件下成立，未发现紧零集覆盖、邻近参数秩、物理法向因子、等维 \(C^1\) Sard 或形状商拓扑方面的承重错误。Escapil-Inchauspé–Jerez-Hanckes Theorem 3 的第一行及 (ii) **确实声称**整个 Banach 邻域上的 \(W^{4,\infty}\to H^4\) 连续可微性；将它说成仅有逐曲线方向导数也不准确。

但原文 §6.1 不是可以原样搬来的完整几何差分估计：(55) 没有显式计入变化的系数和导数系数，也没有展示 Fréchet 余项控制；Problem 8 另有与其自身拉回约定不符的源项符号。它们不推翻材料场的 \(H^4\) 正则性结论，却使“已亲读这些段落，因此本题全部强范数接口已被该证明逐项支付”的说法过强。**建议 b14 用已经内联的完整外逆，写明固定 collar 上的系数差、导数差和余项估计。需要补强的是证明的定量接口，不是提高到 \(C^5/H^5\)，更不是重开秩证明。** 下面列出足够的准确估计，供其整包落实。

我此前提出过 n22 所采用的三阶实核、正辐射虚部、有限 jet 奇偶机制。该来源披露继续有效。本次没有重审或重写 K1/K2、有限 jet 或原墙秩证明，没有审读 b14 尚在撰写的整包；本次意见只针对已完成的消费者卡及实际亲读来源，不能作为 b14 整包“全文无 gap”的回执。

**所审对象和输入身份。**

- 已亲读 sub56 的 X_RANK_TO_GENERIC_EXCLUSION_INTERFACE.md **L1–203 全文**。SHA256 为 20f49ef554bfda9fb3f920a8821c3af74e4e5726d7e3ccc74917fef47e1960c2；本地保存相同字节于 subagents/sub57/review_binding/X_GENERIC_CONSUMER_INTERFACE_20261021T2025/CONSUMER_CARD.md。
- 已读本任务、b14 的整合任务、固定 PROBLEM；当前 GUIDANCE 的优先级/授权段和 OPERATOR 当前语言/运行约束。未将旧阶段时钟或 main 的持续 Goal 职责移给本次有界助手任务。
- 原生 fact_get(e069ec44db95bf21, with_proof=false) 本次成功返回，已亲读**完整 statement**。其中 part 2 确实给每条暴露闭圈上两侧实际 \(q_j=0\)，part 3 确实给不同原 CB 对的严格 N / 非空 X 穷尽。这是已接受出口，不是本次新定理；未重审其证明。
- n22 的秩在本次消费者检查中作为整合者须内部落实的输入，不预记新 fact。f0504 的零延拓 \(H^1\) 连续性不替代壁上强迹。C054/C137 的旧来源信用保留；本轮不重新审其历史证明，也不把另一助手的阅读登记成本人阅读。

**1. 原始材料场定理的确切可用范围。**

本次亲读的是 [2011.10344v1 原文](../../literature/papers/2011.10344v1.pdf)，不是摘要。Theorem 3，p.6，第一行是材料拉回 \(\theta\mapsto U_\theta\circ T_\theta\)，不是 Eulerian 场在移动域上的未经延拓比较。取声软 \(\beta=0\)，以及
\[
 r_{\rm src}=q_{\rm src}=k_{\rm src}=3,\qquad
 \dot s=\min(q_{\rm src},k_{\rm src})=3,
\]
则输入 \(W^{4,\infty}\)，输出 \(H^4\)。三个正则性指标均符合 §5.1 的经典、非极限假设；\(k_{\rm src}\) 不是物理波数。原墙光滑、原平面波整光滑，所以没有正则性索引缺额。

§4.1 L371–387 允许把速度延到环境空间并在一个固定 hold-all 外取零；§6 L1012–1049 明确引入开邻域和任意小 \(\theta\)，并在 Definition 30 中固定 \(U_{\rm inc}\)。因此可以限制到
\[
 X_K=\{\theta\in W^{4,\infty}(\mathbb R^3;\mathbb R^3):
                      \operatorname{supp}\theta\subset K\},
\]
其中 \(K\) 为固定紧集，严格位于固定外球内。它不是必须只研究法向的一维曲线，也不要求星形壁。§4.2 的星形 remark 不是定理前提。

Problem 1 L269–287 给 total \(U\)，仅 \(U_{\rm sc}\) 满足出射条件。整形变族继续采用同一系数一的 \(p=e^{ikd\cdot x}\)，并让环境变形在外球 collar 恒等，才能把固定外载荷保留为
\[
 \ell(v)=\langle(\partial_r-\Lambda_R^{\rm out})p,
                         \gamma_Rv\rangle.
\]
不能把拉回 \(p\circ\Phi\) 解释成另选物理入射，也不能令整个 total field 出射。

该文 §2.4 的 \(\mathsf H^s\) 是外域局部或加权空间简记，**不是**原单位平面波的普通全外域 \(H^4(G_D)\) 范数。此处只消费固定、贴到完整壁的单侧 collar 上的 \(H^4\) 范数。可使用文中的三维加权版本后限制到 collar，或直接使用下节的截断外域估计。不要把“远离墙的紧子集上的 \(H^4\)”误作“直到墙的 \(H^4\)”。

Theorem 3 的第二行 Cauchy-data 声明及该文的所有边界导数公式均不需要作为本次强迹接口的前件；直接从材料场第一行取通常的法向迹即可。这样也不需要默许其一般 Cauchy 记号的所有细节。

**2. 实读发现的来源转用风险及最小修复。**

**(a) §6.1 的系数变化不能删。** 原文 (55)，p.18，实际把导数差控制成材料场差乘速度范数。固定 \(Z\) 和固定环境方向 \(h\) 比较时，拉回算子本身也变；仅由“两个导数都是 BVP 的解”不能直接得出那条不含几何差的估计。原文从方向导数有界转到 Fréchet 可微的段落，也未展示对任意小增量一致的差商余项。这里不宣称 Theorem 3 的第一行是假的；准确区分**定理所声明的范围**与**这些证明段给出的可逐项移植估计**。

具体地，采用消费者弱式相应的局部正号算子
\[
 L_\theta w=\operatorname{div}(A_\theta\nabla w)+k^2J_\theta w,\qquad
 A_\theta=J_\theta D\Phi_\theta^{-1}D\Phi_\theta^{-T},
 \quad J_\theta=\det D\Phi_\theta,
\]
并记材料导数 \(v_\theta[h]=D_\theta u_\theta[h]\)，则
\[
 L_\theta v_\theta[h]=-L'_\theta[h]u_\theta.
\]
对两个形变 \(\theta,\eta\)，正确的导数差源必须保留
\[
 \begin{split}
 L_\theta(v_\theta[h]-v_\eta[h])
 ={}&-L'_\theta[h](u_\theta-u_\eta)\\
   &-(L'_\theta[h]-L'_\eta[h])u_\eta\\
   &-(L_\theta-L_\eta)v_\eta[h].
 \end{split}                                                   \tag{D}
\]
后两项是此次源范围审查的具体风险点。它们由形状范数的小量控制，不是由正文 (55) 的场差项自动支付。

**(b) Problem 8 的源项符号须依实际弱式核对。** 原文 (11) 给
\(A'_0=\operatorname{div}h\,I-Dh-Dh^T\)，而 p.8 Problem 8 印为
\[
 (\Delta+k^2)\dot U=
       +\operatorname{div}(A'_0\nabla U)+k^2\operatorname{div}h\,U.
\]
对其定义的材料拉回和上述 \(A_\theta\)，微分 \(L_\theta u_\theta=0\) 给出的右侧应是两个**负号**。已直接核 p.8 页图，不是 OCR 判断。若改用负号算子 \(-L_\theta\)，则左右约定也要一起改。sub56 卡 L172–173 的负号与它自己的弱式一致，无须把它改成来源的正号。这个符号不改变相应 \(H^2\) 源范数估计，也不构成重开 n22 标量秩公式的理由。

**(c) b14 所需的定量修复没有额外正则阶数债务。** 固定 \(D,k,p,R,K\) 和有限组嵌套单侧 collar。所有 collar 都贴同一完整 \(\Gamma\)，其外缘依次分离且远离外球。只在一个足够小的 \(X_K\) 球内取常数；它们可以依赖上述固定对象，不需对所有形状统一。

系数映射是
\[
 X_K\longrightarrow W^{3,\infty},\qquad\theta\mapsto(A_\theta,J_\theta),
\]
的光滑映射，且一致椭圆。所需局部 Dirichlet 升阶估计形如
\[
 \|w\|_{H^4(C_{\rm in})}
 \le C\{\|L_\theta w\|_{H^2(C_{\rm out})}
                         +\|w\|_{H^1(\Omega)}\},\qquad
 w|_\Gamma=0,\quad \Omega=B_R\setminus\overline D.               \tag{E}
\]
系数 \(W^{3,\infty}\)、固定光滑壁图和固定 collar 分离距离足够匹配这一整数阶估计。每次使用为右侧留下更大的 collar；不能把未知的 \(H^4(C_{\rm in})\) 当成其自身源项估计。

结合完整弱逆及不变的 \(\ell\)，应在最终所取内层 collar 上写明：
\[
 \begin{aligned}
 \sup_\theta\|u_\theta\|_{H^4}&\le C,\\
 \|u_\theta-u_\eta\|_{H^4}&\le C\|\theta-\eta\|_{X_K},\\
 \|v_\theta[h]\|_{H^4}&\le C\|h\|_{X_K},\\
 \|v_\theta[h]-v_\eta[h]\|_{H^4}
           &\le C\|\theta-\eta\|_{X_K}\|h\|_{X_K},\\
 \|u_{\theta+h}-u_\theta-v_\theta[h]\|_{H^4}
           &\le C\|h\|_{X_K}^{\,2}.
 \end{aligned}                                                  \tag{B}
\]
最后一行可换成统一的 \(o(\|h\|_{X_K})\)，但不能省略。它的局部源是
\[
 -(L_{\theta+h}-L_\theta)(u_{\theta+h}-u_\theta)
 -(L_{\theta+h}-L_\theta-L'_\theta[h])u_\theta.                   \tag{R}
\]
系数二阶余项和前面的场差估计正好给 \(H^2\) 源的二阶小量；完整弱逆先给相应 \(H^1\) 余项，再用 (E)。同理 (D) 的三项都在 \(H^2\) 中由所列范数控制。这些是对整合稿的**具体审查要求和阶数核对**，不是本次新接受引理或代写完整整合证明。

因此答案不是“必须再找一个 \(H^5\) 定理”：\(C^4\) 几何控制在本题足够。b14 若选择安全的更高有限阶也不影响 \(C^\infty\) 结论；但若明确声称相对 \(C^4\) 开性，就应实际支付上述 \(C^4\) 常数和余项，而不能只从每条光滑曲线的高阶场正则性推断。

**3. 物理法向、迹和联合连续性。**

sub56 的因子正确。由 \(\Phi=I+\theta\)、\(u_\theta=U_{\Phi(D)}\circ\Phi\) 及整个 \(\Gamma\) 上的零 Dirichlet 迹，
\[
 a_\theta=|D\Phi^{-T}\nu|>0,\quad
 \nu_{\Phi(D)}\circ\Phi=D\Phi^{-T}\nu/a_\theta,\quad
 \nabla u_\theta|_\Gamma=(\partial_\nu u_\theta)\nu,
\]
从而实际标量满足
\[
 q_{\Phi(D)}\circ\Phi=a_\theta\,\partial_\nu u_\theta.             \tag{N}
\]
它不是裸参考法向导数，也不是连同面积元拉回的密度。若使用后者，面积因子为 \(J_\theta a_\theta\)，须另乘，不能混入 (N)。

在固定小 \(C^4\) 球内，\(a_\theta\) 在 \(C^3\) 中连续可微且有正下界。固定光滑二维墙上的通常迹与 Sobolev 嵌入给
\[
 H^4(C)\xrightarrow{\partial_\nu|_\Gamma}
 H^{5/2}(\Gamma)\hookrightarrow C^{1,\alpha}(\Gamma),
                  \qquad 0<\alpha<1/2.                         \tag{T}
\]
由 (B)、(N)、(T) 得到的可调用界限是
\[
 \|\mathcal Q(\theta)-\mathcal Q(\eta)\|_{C^1(\Gamma)}
       \le C\|\theta-\eta\|_{C^4},\qquad
 \|D\mathcal Q(\theta)-D\mathcal Q(\eta)\|_{\mathcal L(X_K,C^1)}
       \longrightarrow0.
\]
这清楚区分**形状输入 \(C^4\)**、**体场 \(H^4\)**、**壁场 \(C^1\)**，也给任意小形变的 R-open。不存在从原零延拓 \(H^1\) 直接跨到这个结论的捷径。

对任何已选有限族 \(\theta(t)=\sum t_jV_j\)，上述 Banach 映射给 \(t\mapsto Q_t\) 为 \(C^1(P;C^1(\Gamma))\)。求值及一阶空间导数在紧墙上的连续性于是给 \(Q(t,y)\) 的联合 \(C^1\)。只知道每条 \(t_j\) 轴上有导数，或者每个 \(Q_t\) 各自空间光滑，都不足以替代此句。消费者当前把这一区别写对了。

Payne–Zhao 原文 §3.3 的实际 \(\gamma\) 首先是**参考**法向导数，并以非零实因子与物理法向导数比较；其 (3.49) 的因子在这里是 \(1/a_\theta\)。它说明相同机制，但其弱空间升阶针对实本征函数和可变本征值，不能替代本题完整外逆、原平面波或复二维目标。此次没有借其 Claim 3.9 证明原墙秩。

**4. 紧性余量、有限参数与 Sard：未见缺口。**

消费者已经正确地先收缩零点邻域，再取有限子覆盖。把其可调用余量写成
\[
 \delta_i=\inf_{\overline O_i}
   |\det_{\mathbb R}(\partial_{t_{j_i}}Q(0,y),
                    \partial_{t_{\ell_i}}Q(0,y))|>0,\qquad
 \mu=\min_{\Gamma\setminus\bigcup_iO_i}|Q(0,y)|>0.
\]
后一个只在补集非空时需要。完整联合连续性保证可以在**同一个**小参数球上把每个行列式变化压到 \(\delta_i/2\)，且把 \(Q_t-Q_0\) 的全墙 \(C^0\) 范数压到 \(\mu/2\)。因此所有新零点仍在这些片内，而且在每个零点实际 \(D_tQ\) 满秩。紧性是单个固定墙和有限片的紧性；没有调用形状类紧性。若起点无零，直接用全墙模长下界即可。

这些方向可在同一个固定完整 tubular collar 内延成实紧支撑环境场。令 \(\|D\theta(t)\|_\infty<1/2\) 后，\(I+s\theta(t)\) 对 \(0\le s\le1\) 是环境 isotopy，保留完整材料、墙和自身外域的连通性及嵌入类型。方向个数、片数、支撑尺度和参数半径都可以依赖当前 \(D\)；无须统一到整个类。

零集 \(W=Q^{-1}(0)\subset P\times\Gamma\) 是 \(C^1\) 流形，\(\dim W=N\)。对 \(\pi:W\to P\)，其维数同为 \(N\)；由
\[
 T_{(t,y)}W=\{(a,v):D_tQ\,a+D_yQ\,v=0\}
\]
及 \(D_tQ\) 满射，\(\pi\) 在该点满射当且仅当 \(D_yQ\) 满射。故等维 \(C^1\) Morse–Sard 已够，参数数目再多也不抬高正则性阈值。\(W\) 是第二可数的有限维子流形，局部 \(C^1\) 坐标中应用 Sard 后可用可数覆盖；不需 \(W\) 紧。参数域必须为开球。

**Hirsch 的扫描歧义保留，不默改。** p.79 Theorem 2.7(c) 真实印为
\[
 r>\max\{0,\dim N+\dim A-\dim M\}.
\]
p.80 的投影维数和 p.69 Theorem 1.3 则给通常需要的
\[
 r>\max\{0,\dim M+\dim A-\dim N\}.
\]
我亲看了 p.79、p.80 页图。这里 \(\dim M=\dim N=2,\dim A=0\)，两式都是 \(r>0\)；而上段直接使用投影 \(\dim W=\dim P\)，所以本消费者不依赖一般维数下有歧义的印式。p.69 书中只展开 \(C^\infty\) 证明的说明也已读；本次援用其明确陈述的有限 \(r\) Sard，不冒称读过本书未给出的低阶证明。

Sard 给有限参数坏集零测及好集稠密；好集的**开性**另由紧墙和联合 \(C^1\) 稳定性给出。不能只凭“残余”推出开。好形状上二维墙到二维目标的正则零集为紧零维流形，故有限（可空）；没有把起点 \(q_D\) 的形状秩误作其空间秩。

**5. 真正的商形状拓扑及结论界限。**

需要的形状空间是光滑完整紧墙的嵌入空间模去光滑重参数化，限制于一个原合法 ambient-isotopy 类。局部可取参考墙的法向图 \(\rho\)；固定 tubular 坐标及 cutoff 给连续延拓
\[
 \rho\longmapsto E\rho,\qquad
 \|E\rho\|_{C^m(\mathbb R^3)}\le C_{D,m}\|\rho\|_{C^m(\Gamma)}
 \quad(m\ge1),
\]
且 \(I+E\rho\) 恰将 \(\Gamma\) 送到该图。对邻近的任意嵌入，先用 tubular 投影重参数化得到法向图；此操作在固定有限阶 \(C^m\) 拓扑中连续。因此环境 \(C^4\) 的场连续性确实下降为商空间的局部开性，不只是某一组有限参数中的开性。

零值横截性不受墙面重参数化影响。稠密性则来自每组已选光滑方向满足
\(\|\sum t_jV_j\|_{C^m}\to0\) 对每个有限 \(m\) 成立，加上任意小参数球中都有好参数。紧源墙上的通常 \(C^\infty\) 拓扑由有限阶半范数生成，所以这直接支付实际 \(C^\infty\) 邻域的稠密性。不是把有限阶的残余集与光滑形状相交后猜测稠密。

如果 b14 内部落实秩和上述正则性，准确消费者只有：每个原 ambient-isotopy 类中，实际 \(q_D\) 横截零值的光滑形状组成开稠密集；其有限 \(q_D\) 零集不能包含 e069 的暴露圈。因此这些已知 \(D\) 排除任意合法竞争者的 **X 分支**，竞争者无同拓扑、尺寸或邻近性限制。仍留下
\[
 \overline B\Subset D\quad\text{或}\quad\overline D\Subset B.
\]
相对 \(C^m\) 开稠密只可在**原光滑障碍的相对拓扑**中表述，若采用本卡四阶控制则 \(m\ge4\)。不是扩展原问题到仅 \(C^m\) 的边界，不是所有形状的 X 排除，不是所有 X-free 形状集合开，也不是泛型完整唯一性。每个试探形状用同一个原 \(p\)，但其远场一般变化；没有同数据形变。已知壁 NA 的旧出口至多排除已知体为外体的 N 方向，不能删掉另一方向。

**本人来源阅读账本。**

以下行号均为本项目已有固定提取文本的行号。本轮没有下载新论文、扩大 survey 或继承 sub56 的个人阅读信用。

| 来源 | 本轮亲读范围 | 实际用途与限制 |
|---|---|---|
| E–J，2011.10344v1.txt | L1–27；L150–505；L625–768；L1007–1105 | 版本页首、外域/迹/加权空间、Problem 1、Theorems 3/4、hold-all 与材料定义、Problem 8；经典 shift、材料正则度及 Corollary 18；§6 Banach 设置、Table 2、§6.1 完整段。只消费声软材料场第一行及上述具体审查，不调用极限 shift 或一般 Cauchy 行。 |
| 同一 E–J PDF 页图 | p.6、p.8、p.18 | p.6 与 p.18 用已有图亲看；p.8 本轮从原 PDF 渲染后亲看，确认源符号。页图见本助手 review_binding/X_GENERIC_CONSUMER_INTERFACE_20261021T2025/2011_10344v1_p8.png。 |
| Hirsch，Hirsch_Differential_Topology_1976_stanford.txt | L1681–1771；L3178–3268；L3687–3752 | 紧源强/弱及 \(C^\infty\) 拓扑；p.69 Sard 陈述与所给证明范围；pp.79–80 参数横截定理及完整投影证明。非全书阅读。 |
| 同一 Hirsch PDF 页图 | 已有 p.79、p.80 图亲看 | 逐字确认 (c) 的印式及后页实际投影维数。未修写来源。 |
| Payne–Zhao，2610.18619v1.txt | L1110–1203，主要 §3.3 / Theorem 3.8 / (3.47)–(3.50)，pp.19–21 | 弱空间到法向求值的升阶机制、参考/物理法向因子、实本征问题的范围。没有本轮读取 Claim 3.9 或借它支付复秩。 |
| e069 原生 fact 返回 | 完整 statement，with_proof=false | 接受的全暴露圈出口及严格 N/X 穷尽，按原范围复用。 |

固定字节：

- E–J PDF SHA256 963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9；文本 fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8。仅使用该 exact-v1 文件，不声称是之后的修订或期刊终稿。
- Hirsch PDF SHA256 3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e；文本 0f9277116f2ce9348fdb4d5c574ad8fd8a99236e8562d58919acb9903696abe9。1976 原书扫描，扫描生成时间不改版次。
- PZ PDF SHA256 8a94dd6033cb7558177061b7bdac61e815cb3db9341554d754c86bf6722326ac；文本 f5e07ce343e25aef230bdda6122b937f02c8dcdcb0fb210e57ae2740c3b45ea0。只按已有 v1 作者预印本范围消费。

收束时再次计算消费者卡及上述三组 PDF/文本的七项哈希，均与各自首次绑定相同；报告正文已逐段回读。文献页图渲染仅用于阅读，不是数学计算。

本任务到此自然结束。只写本报告和助手自身的来源绑定材料；未改 sub56/n22/b14 作者字节，没有 fact_submit、新 gate、actor/Goal 操作、数学计算、私有 worker memory 读取、根策略/事实图/GM 手改、模型账户变更或对外动作。本卡是独立接口审查建议，不是整合定理的接受结果。
