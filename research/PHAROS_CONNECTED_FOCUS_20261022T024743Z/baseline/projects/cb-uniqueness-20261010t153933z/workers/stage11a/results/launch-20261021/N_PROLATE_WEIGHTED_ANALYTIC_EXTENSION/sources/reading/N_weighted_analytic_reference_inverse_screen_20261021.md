**非球参考的固定解析加权完整逆：C137／C140 接口筛查**

2026-10-21 UTC｜existing sub58｜execution_backend: PHAROS｜ADVICE_ONLY。
任务：`tasks/launch-20261021/helper_n_weighted_analytic_reference_inverse.md`。

**建议保留一个具体可证明性探针：固定实参数椭球谐基＋共焦外边界完整通量＋拉回弱形式的同权扰动估计。** 其独立机制是：参考算子的分离块与指数权严格交换；原几何的体积因子消掉了弱形式中看似限制复角宽度的分母。本次没有找到可以直接引用、一次支付整个扰动 FC 的现成定理。下述全参数结论仍是一个未验证候选；最先需要实际完成的是所有 \(m\) 一致的基变换／乘子估计。它没有把未知延拓范数列作假设。

C140 精确长旋转椭球的全频原定理、实际场延拓及原审 correct 保持高可信。本次只消费正问题结构，不重读或重证 compact-cut 引理。没有研究 sub59 负责的紧奇异核、共同零集、容量或内壁消费者。

**来源起点与已经支付的内容。**

C137 的固定 packet002（commit `99e34bc1c748dda09f0130ed9220dc87be4813da`）原 Lemma 2 给完整球面 outgoing DtN 和固定实外域逆，原 Lemma 6 保留

\[
 \mathcal B_F w=F_p,\qquad
 F_p(v)=\langle(\partial_R-\Lambda^{\rm out})p,\gamma_Rv\rangle,
 \quad p(x)=e^{ikd\cdot x}.
\]

其 Neumann 界作用于 \(V\to V'\)，\(V\subset H^1\)，使用固定外球 collar 和实际非齐次原载荷；没有指数角权、固定深度空间延拓或大复形变族无极点结论。完整出射条件保留全部模态，不能使用截断 DtN，也不能把 total field 当作出射场。上述原件本次实读 P70–155、306–341；前者包含完整 Lemma 2，后者包含本任务所需完整载荷／小扰动逆／物理识别。

C140 的固定原稿为 commit `c7189317c2cfe897a3077d80c41489dd2d02114f` 的 `candidate_001/files/math/PROOF.md`；真实原审身份及 unchanged 字节已在本人先前的 [原审恢复卡](../../control/launch-20261021/C140_COMPACT_CUT_ORIGINAL_REVIEW_SCOPE.md) 绑定，不从其 pending 标头重新判断状态。原 §1 在 **\(m=0\)** 上给带宽二的角谱泄漏、整角延拓和实际平面波的阶乘系数；§3 用独立实外逆控制归一径向解的初始导数，再作 \(e^{C_K(n+1)}\) 的紧集传播；§4 组合成原椭球实际全场在 \(\mathbb R^3\setminus\Sigma\) 的延拓。这是已经解决的机制。它的原实际入射／参考响应轴对称，不能把其中的单下标估计直接登记为非轴对称扰动的全 \(m\) 定理。

下文采用 C140 记号的改名，以免 \(f\) 同时代表焦距和扰动：焦距 \(a_f>0\)，\(q=ka_f\)，参考叶 \(\xi=\xi_0>1\)，轴为已固定的 \(d\)。

\[
 X(\xi,\omega)=c+a_f\big(\sqrt{\xi^2-1}\,\omega_\perp
                  +\xi\omega_3d\big),\qquad
 \eta=\omega_3,\quad P(\xi)=\xi^2-1.
\]

参考体 \(E=\{\xi<\xi_0\}\)，焦线 \(\Sigma=\{c+sd:|s|\le a_f\}\)。

**唯一建议的候选结论和量词。** 固定任意上述 \(k,d,c,a_f,\xi_0\)，以及事先给定的实紧集

\[
 K\Subset\mathbb R^3\setminus\Sigma.
\]

希望由这些固定量先选出有限复角宽 \(S\)、\(\tau>0,\epsilon>0,C<\infty\)，并记

\[
 Q_S=\{\omega\in\mathbb C^3:\omega\cdot\omega=1,
                              |\operatorname{Im}\omega|<S\}.
\]

对**所有**在 \(\overline{Q_S}\) 邻域全纯、实球上实值、

\[
 \|g\|_{S}:=\sup_{Q_S}|g|<\epsilon
\]

的函数，以完整嵌入 \(\omega\mapsto X(\xi_0+g(\omega),\omega)\) 定义已知障碍 \(D_g\)。候选结论是同一单位 \(p\) 的实际 total field 有单值齐次延拓到

\[
 T_\tau(K)=\{z\in\mathbb C^3:\operatorname{dist}(z,K)<\tau\},
 \qquad
 \|\widetilde U_g-\widetilde U_0\|_{L^\infty(T_\tau(K))}
       \le C\|g\|_S. \tag{FC-pro, candidate}
\]

可取稍大的固定紧集来同时控制重叠识别与所需有限阶导数。所有选择在 \(g\) 和任何竞争体 \(B\) 之前；没有 \(B\)、同远场、未知响应／延拓范数或有限模态前件。常数逐个固定椭球／固定 \(k\)／固定 \(K\) 选择，不声称跨整个椭球族一致。输入是一个包含任意方位模的无限维解析球；并非只给沿某一形状方向的 Taylor 圆盘。

这是共焦坐标图的强解析邻域，**不是**所有实解析的 \(C^1\)-小法向图。转成欧氏单位法向图可能引入复角奇点和额外宽度损失；本候选不免费作该转换。嵌入写法直接由已知几何定义，实球上的小 \(C^1\) 性可以由预留 Cauchy 宽度得到。它不要求 \(E\) 接近球，也不运输 singleton fibers 沿任意形状链。

**第一步：固定完整参考逆为什么有独立的加权入口。**

令 \(Z=\partial_\varphi\) 为绕 \(d\) 的实球旋转场，固定实球算子

\[
 A_q=-\Delta_{S^2}+q^2\eta^2.
\]

它与 \(Z\) 交换。取完整正交基 \(\Psi_{nm}(\omega)\)，\(m\in\mathbb Z,n\ge|m|\)，同时对角化 \(A_q,-iZ\)。在每个 \(m\) 块中按从 \(n=|m|\) 起的有序谱编号；保留 \(m,-m\) 及跨块重数，不要求全谱简单。变分比较给需要使用的界

\[
 n(n+1)\le\lambda_{nm}\le n(n+1)+q^2.
 \tag{1}
\]

这是对 C140 角算子的自然全球版本的架构分析，尚未作为本项目新 fact 登记。NIST DLMF 的角算子采用不同常数移位：这里 \(\lambda_{nm}=\lambda_n^{|m|}(q^2)+q^2\)；不能照抄它的负号渐近作为 (1)。固定 \(m\) 的大 \(n\) 渐近也不代付 \(m\sim n\) 的一致估计。

选固定外共焦叶 \(\xi=b>\xi_0\)，足够大以包住 \(K\) 和整个允许的扰动。参考实壳 \(I\times S^2\)，\(I=(\xi_0,b)\)，内端零迹。由完整外域 Dirichlet 解定义

\[
 \mathcal D_b\Psi_{nm}
 =\frac{(R^+_{nm})'(b)}{R^+_{nm}(b)}\Psi_{nm}.
 \tag{2}
\]

这里 \(R^+_{nm}\) 是真正出射径向解。正实 \(b\) 的分母非零可由真实外域唯一性／非零出射通量取得；不是声明复域没有径向零点。物理单位法向 DtN 本身还有角向度量因子，**不应直接称其为上述对角算子**。弱边界通量才满足

\[
 (\partial_\nu u)\,dS=a_fP(b)\,\partial_\xi u\,d\omega.
 \tag{3}
\]

采用 (3) 后，参考完整弱形式为

\[
\begin{split}
 a_0(u,v)=a_f\int_{\xi_0}^b\!
 \big\{P(\xi)u_\xi\bar v_\xi
       +\nabla_Su\cdot\nabla_S\bar v
       +P(\xi)^{-1}Zu\,Z\bar v
       -q^2(\xi^2-\eta^2)u\bar v\big\}\,d\omega\,d\xi\\
       -a_fP(b)\langle\mathcal D_bu_b,v_b\rangle_{S^2}.
\end{split} \tag{4}
\]

因此 **整个** \(\mathcal B_0\) 按 \((n,m)\) 分块，包含外部透明条件。仅仅轴对称不够：若仍把外边界选成球并在错误的角坐标上称完整算子交换，会失去 (4) 的精确分块。

取一个与此固定壳物理 \(H^1\) 等价的对角能量范数

\[
 \|u\|_V^2=\sum_{n,m}\int_I
       \big(|u'_{nm}|^2+(1+n)^2|u_{nm}|^2\big)d\xi,
 \qquad u_{nm}(\xi_0)=0,
\]

定义 \(W_tu_{nm}=e^{tn}u_{nm}\)、\(V_t=W_t^{-1}V\)。强迫空间要用

\[
 Y_t=\{F:W_tF\in V'\},\qquad
 \|F\|_{Y_t}=\|W_tF\|_{V'}.
 \tag{5}
\]

**\(Y_t\) 不是 \(V_t\) 的通常反对偶**；后者带相反的指数权。混淆这两个空间会使期望的解析逆界成为错误陈述。

一旦完整实参考问题在 (4) 的空间实现中可逆，分块使其逆与 \(W_t\) 交换。参考各块逆的上确界由同一个未加权完整逆控制，从而给

\[
 \|\mathcal B_0^{-1}\|_{Y_t\to V_t}
       \le M_0<\infty \quad\text{对每个有限 }t\ge0.
 \tag{6}
\]

这是该方案的实质独立入口。C137 供应真实外逆的证明机制，C140 供应精确参考和径向构造；把它们落实为全 \(m\)、共焦外通量的 (4)–(6) 仍需完整论证，但**不需要预先知道扰动场能向内延拓**。不能直接把 C137 的数值符号 \(M_{\rm ext}\) 当作更换范数／外边界后的 \(M_0\)；须核对新的固定等价常数／外域实现。

**第二步：最先未支付的同权扰动界，以及它为何有具体结构。**

选固定光滑径向 cutoff \(\chi\)，在内端为一、在外端整个 collar 为零，令

\[
 t_g(s,\omega)=s+\chi(s)g(\omega),\quad
 J_g=\partial_st_g,\quad a_g=\nabla_St_g/J_g,\quad b_g=Zt_g/J_g.
\]

对于实 \(g\)，将实际 Helmholtz 弱形式拉回固定壳。其体积部分恰有下列结构：

\[
\begin{split}
 a_f\int\!\bigg[&\frac{P(t_g)}{J_g}w_s\bar v_s
 +J_g(\nabla_Sw-a_gw_s)\cdot(\nabla_S\bar v-a_g\bar v_s)\\
 &+\frac{J_g}{P(t_g)}(Zw-b_gw_s)(Z\bar v-b_g\bar v_s)
 -q^2(t_g^2-\eta^2)J_gw\bar v\bigg]ds\,d\omega.
\end{split} \tag{7}
\]

外通量仍是 (2)–(3)，原载荷仍固定。复 \(g\) 时应先展开实参数式再全纯化各系数；不把 \(\bar g\) 引入系数，也不把复系数向量整个共轭。这里无需把复几何解释成一个物理散射障碍。

重要的精确抵消是：原点态 Laplacian 中的 \((\xi^2-\eta^2)^{-1}\) 在带真实体积的弱形式中消失。(7) 的几何倒数只有 \(J_g^{-1}\) 和 \(P(t_g)^{-1}\)，并无 \((t_g^2-\eta^2)^{-1}\)。对任意**预选有限**复角宽，强输入范数小可使 \(t_g\) 靠近实区间 \([\xi_0,b]\)，独立保持这两个分母非零。不能先在单位法向／强形式中留下额外复角极点，再说它们必然限制同一个弱算子。

真正必须证明的界是

\[
 \boxed{\;
 \|W_t(\mathcal B_g-\mathcal B_0)W_t^{-1}\|_{V\to V'}
       \le C_{t,S}\|g\|_S,
 \quad C_{t,S}<\infty,
 \;} \tag{8}
\]

其中 \(S\) 由所需 \(t\) 事先选得足够大。(8) 的算子和全部系数只来自已知几何，不含实际未知解。它不是普通 \(C^1\to\mathcal L(V,V')\) 连续性的改名；指数权共轭正是新义务。

有两项可利用的明确结构，而不是一个空白解析正则性要求：

- \(q^2\eta^2\) 在正交球谐基中保持 \(m\)，只连度数 \(\ell,\ell\pm2\)，且实 \(L^2\) 乘子范数至多 \(q^2\)。C140 Lemma 1.1 的压缩谱隙／阶乘尾证明具有全 \(m\) 推广入口，因为 (1) 和该带宽界不依赖 \(m\)。需完成的是球谐与椭球谐基变换在每个**同一**指数权和所需 Sobolev 阶数上的双向界，不能只给固定 \(m\) 或单列尾。
- 在球谐基上，旋转微分保持度数，乘法的度数有三角限制。较强输入宽度可一次性支付 (7) 各解析乘子及一阶几何导数，再通过前项基变换处理固定椭球权。必须给足多项式权／乘子范数和全模求和，不能仅说“解析函数构成代数”。

第一项可用一个明确的矩阵检查表达。令
\(C^{(m)}_{\ell n}=\langle\Psi_{nm},Y_{\ell m}\rangle\)、\(N=\operatorname{diag}(n)\)。所需的是对每个固定有限 \(t\) 及所用阶数 \(s\)（至少 \(-1,0,1\)，迹阶另作插值），

\[
 \sup_m\big\|e^{tN}(1+N)^s C^{(m)}e^{-tN}(1+N)^{-s}\big\|_{\ell^2\to\ell^2}
 <\infty,
 \tag{8a}
\]

并对逆基变换也成立；矩阵的两个度数空间均从 \(|m|\) 开始。全行／全列控制必须由正规化后的带宽递推证明，不能拿 DLMF 未正规化系数的逐模渐近代替。(8a) 只是精确检验目标，本文没有给它登记完成。

如果这些界成立，选 \(M_0C_{t,S}\epsilon<1/2\) 后，普通 Neumann 级数就在**固定同一个** \(V_t,Y_t\) 上闭合，给完整 \(\mathcal B_g^{-1}\) 及

\[
 \|w_g-w_0\|_{V_t}\le C_t\|g\|_S.
 \tag{9}
\]

若只能得到 \(t\to t-\delta\) 的逐次算子界，就不能反复使用它并声称剩余正解析宽度；(8) 尚未支付。应先检验这个接口，不把“带半径损失的局部解析性”包装成 (9)。

原 load 在外共焦叶上是

\[
 F_p(v)=a_fP(b)\langle\partial_\xi(p\circ X)(b,\cdot)
                     -\mathcal D_b(p\circ X)(b,\cdot),v_b\rangle.
\]

\(p\circ X=e^{ikd\cdot c}e^{iq\xi\eta}\)，其完整度数系数由 C140 的实际平面系数机制控制；不是有限模态，也未冻结移动内壁的错误数据。这里内壁 total trace 本来是零，几何变化全部进入 (7)。外 collar 恒等使 \(F_p\) 独立于 \(g\)。实际物理场由实参数下的完整外问题唯一性识别，再由加权估计推出解析性；未先假定实际 trace 全纯。

各模态 Dirichlet 解仅用于构造／估计这个已知正问题算子，是数学测试函数，不增添任何物理入射或测量。

**第三步：独立选定向内损失，不能用原 \(m=0\) 尾冒充全模尾。**

固定 \(K\) 后可选 \(1<\xi_*<\min_K\xi\)，以及足够小 \(\tau\)，使正实距离平方根确定的 \(\xi(z)\)、\(\omega(z)\) 在 \(T_\tau(K)\) 上一致全纯。路径只需在避开 \(\pm1\) 的正实径向区间附近运行。本任务无须证明整个 \(\mathbb C\setminus[-1,1]\) 的全局 monodromy，也无须把焦线宣称为实际最小奇异集。

全 \(m\) 径向 ODE 是

\[
 (P R')'+\left(q^2\xi^2-\lambda_{nm}
                         -\frac{m^2}{P(\xi)}\right)R=0. \tag{10}
\]

与原 C140 的 \(m=0\) 方程相比，\(m^2/P\) 项必须保留。对归一初值 \(r_{nm}(b)=1\)，固定完整外逆可望通过 C140 §3 的实际模态解／提升方法给多项式初始导数界；再用状态

\[
 \left(r_{nm},\frac{P r'_{nm}}{1+n}\right)
\]

及 \(m^2\le n^2\)，在固定径向复路径上得到 \(C(n+1)^A e^{L_Kn}\) 的一致界。角向需要相应的所有 \(m\) 复增长界。极点处必须使用完整球面函数 \(\Psi_{nm}\)，或

\[
 \Psi_{nm}(\omega)\propto
 (\omega_1\pm i\omega_2)^{|m|}G_{nm}(\omega_3),
\]

其中 \(G_{nm}\) 全纯；不能用未消掉的极角分母删除旋转轴。NIST 的逐模特殊函数公式确认结构，但不直接给所需的两下标统一常数。

需要完成的输出界可明确写为

\[
 \sup_{z\in T_\tau(K)}
 |r_{nm}(\xi(z);b)\Psi_{nm}(\omega(z))|
       \le C_K(1+n)^A e^{L_Kn} \quad(|m|\le n). \tag{11}
\]

先选 \(t>L_K\) 并留固定余量，再选支付 (8) 的有限 \(S\)。由 (9) 的外叶迹控制及 (11)，全 \(2n+1\) 方位模的出射展开绝对收敛，才推出 FC-pro。外叶附近与实际场的识别使用完整出射 DtN 和唯一性，之后延到固定复管。不同径向分支或任何有限截断都不是这一识别的替代。

量词链因此是

\[
 (k,E,K)\ 
 \longrightarrow\ (b,\xi_*,\tau,L_K,M_0)
 \longrightarrow\ t>L_K
 \longrightarrow\ S,C_{t,S}
 \longrightarrow\epsilon
 \longrightarrow\ \text{全部允许 }g.
\]

当前未完成的承重箭头是全模同权 (8)，连同其 (6)、(11) 的完整实现。不是要求作者再证明精确 \(g=0\) 椭球场；也不是要求 sub59 在缺少 FC 时补造消费者前提。

**复杂谱、半径与边界积分的适用边界。**

本方案始终固定真实 \(q>0\) 的 \(A_q\) 和 \(Z\)。不随复形变重新对角化角算子，因而不需要在复参数平面选择全局单值的特征值分支／特征向量基。固定实谱上的重数全部保留；全纯空间值由系数界事后取得。复 \(g\) 对应的非自伴弱算子只有在 (8) 的 Neumann 小邻域内被控制。**没有**从实散射唯一性推断任意长复形变条带无极点。

直接把参考出射解在移动边界上取迹，也不自动给同空间的小扰动逆：其形状一阶项含乘子乘径向 DtN 的正阶作用。若没有正确的阶数／半径账本，不能写成 \(I+\text{small bounded operator}\)。本卡建议的只有 (4)–(11) 这一个弱形式方案，不建议另开未闭合的直接迹 Neumann 路线。

**本次窄读的外部来源。**

1. J. Dölz、F. Henríquez，*Parametric Shape Holomorphy of Boundary Integral Operators with Applications*，实际正文读 [arXiv:2305.19853v2](https://arxiv.org/abs/2305.19853v2)，2024-07-07；[出版记录](https://epubs.siam.org/doi/10.1137/23M1576451)，SIAM J. Math. Anal. 56(5), 2024。原文 Proposition 2.5、Corollary 3.3 和 4.8–4.9 在固定 \(L^2\) 空间处理逆与同一平面载荷的形状参数全纯性；Assumptions 2.8／4.4 规定双 Lipschitz 参数族、可和幅度和分片 \(C^{1,1}\)。它不提供空间指数权逆、预定深度内延拓或任意大复条带。Lemma 2.11 还明确控制复弦长非退化。这是有实质内容的正问题来源，却没有直接支付 (8)。
2. [NIST DLMF Chapter 30](https://dlmf.nist.gov/30)，在线版本 1.2.8（2026-09-15）：实读 §§30.2、30.3(i–ii)、30.4(i–iv)、30.8(i)、30.11(i,iii–iv)、30.13(i–iv) 的上述公式／限定。它给全 \(m\) 分离方程、角函数正规化与 Ferrers 展开、出射径向构造和 Wronskian；注意常数移位及固定参数渐近的范围。本卡没有声称读过其被引 Meixner–Schäfke／Arscott 原书，也没有把手册逐模公式当作同权扰动定理。

外部来源没有给出本文新候选的已成立证明。上面的弱形式抵消、固定实基权交换和接口组织是 sub58 的探索性推断。它们来自可核对的完整算子，足以使探针比“给出某个解析延拓预算”更具体；仍须 worker 完成全参数证明并通过唯一原生 verifier 后，才能被下游当作事实。

**可行性建议。** 值得一个有界的完整证明探针，优先检验 (8) 的全模同权估计；该输入确实独立于竞争体和待求延拓。若最终需要把未知 trace 的解析权、任意宽度复参考逆，或每次消耗固定半径的迭代界放入假设，应按本任务判定为未解决，不能变成条件证书后报推进。当前只对每个固定 C140 参考的上述强解析全类提出这一条路线；没有得到一般解析参考、更没有一般 CB 的新结论。球和精确椭球已解范围均保留原可信度。

**本次个人阅读与文件账本。**

| 对象 | 本轮 sub58 实际读取／保存 |
|---|---|
| 任务与固定约束 | 任务全文、PROBLEM 全文；GUIDANCE 当前优先级／边界及相关自然接续段；OPERATOR 当前授权／语言偏好。早期批量读取 checkpoint、RESEARCH_REVIEW／SOURCE_MAP 输出截断，不计全文。未修改这些根文件。 |
| C137 原件 | 已保全同 hash 的 `N_FIXED_ANALYTIC_EXTENSION_REVIEW_SNAPSHOT/candidate/sources/C137_PROOF_PACKET_002.md`，P70–155、306–341；另读既有基础卡。没有转记其他 reader 的阅读。 |
| C140 原件 | `c140_original_sources/candidate_001/STATEMENT.md` 全46行；P1–215、249–423（§§1、2.1、3、4.1）。只定位先前原审恢复卡的身份／范围；未再读 compact-cut 两引理或消费者。 |
| Dölz–Henríquez v2 | PDF 保存并一次提取为 `literature/papers/2305.19853v2.{pdf,txt}`。TXT180–325、330–415、680–735、1190–1381、1474–1520、1604–1754；涵盖所列定义、假设、定理、逆证明及原 load。Theorem3.2 长证明只读开头，不冒称全文；出版正文未取得，版本阅读明确为 v2。 |
| DLMF | 官方网页实际公式／限定如上；本地保存 `DLMF_30_13_20261021.html`、`DLMF_30_3_20261021.html`、`DLMF_30_11_20261021.html`。其余通过官方网页读取。 |
| 共享检索 | 一次 `gm_search` 返回工具错误；未据此认定无既有工作。一次 arXiv theorem 查询有返回但不匹配本接口。公共 web 定向查询 weighted analytic inverse／spheroidal perturbation／shape holomorphy；没有上传私有稿件。 |
| 访问限制 | Mathnet `sm2637_eng.pdf` 单次候选访问／下载失败（TLS）；未读、未引用其正文，未继续访问循环。未重试之前不可取得的 Bruno 原文。 |
| 版本核对 | arXiv 官方记录当前 v2；出版 DOI 官方页已查。窄题名＋erratum 检索未见相关勘误，不称绝无勘误。DLMF 当前页版本已实见。 |

SHA256：

```text
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38  C137_PROOF_PACKET_002.md
9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0  C140 candidate PROOF.md
115256c0866f807b92effc4eddcaba8e8ade08a6c9c6160488dea8ecbc8b9f6f  2305.19853v2.pdf
```

部署身份只读 `git -C "$PHAROS_ROOT" rev-parse HEAD` 得 `aa0b72e4a7211311a3156ef7d993cd3be9f57445`；`pharos --version` 不受此 CLI 支持，未伪造版本号。本次只写本 note 和公共来源文件，没有数学计算／脚本、fact/gate/GM 写入、Goal 或演员操作、工人私有记忆、模型账户更改、根策略／阅读账本更改或外部发布。自然结束本有界筛查；报告不等于新事实。
