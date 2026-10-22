# 原单列在完整角分布匹配空间中的时间反演

2026-10-21；sub1 有界原文／架构审读。**性质是建议，不是新的 native fact 或独立验收。** 固定 PROBLEM、当前 GUIDANCE、O 路线和 d485c004149d13c6 的实际陈述已读。没有计算、物理构造、事实提交、新角色、工人派遣或向外发布；没有改动路线、历史原件或共享记忆。

**结论：精确闭包仍是原实际场的两个实相位。** 在本项目远场规范中，令
\[
c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}},\qquad
\alpha_k=\frac{i}{4\pi c_k}=e^{i\pi/4}\sqrt{\frac{k}{2\pi}},
\qquad (\Theta g)(\theta)=\overline{g(-\theta)}.
\]
实际散射算子为 \(S_j=I+\alpha_kF_j\)。完整 \(F_j,S_j\) 只是未新增测量的数学工具；数据假设始终只有原方向 \(d\) 的一列相等。保持完整匹配空间的操作是
\[
\boxed{\ T=\Theta S_1|_K=\Theta S_2|_K=S_j^*\Theta|_K,\quad T^2=I\ },
\qquad K=\ker_{H^{-s}}(F_2-F_1),\quad s>\tfrac12.
\]
若 \(f=F_1\delta_d=F_2\delta_d\)，则其精确伴随为
\[
\boxed{\ a_1=T\delta_d=\delta_{-d}+h_d(\theta)\,d\theta,\quad
h_d(\theta)=e^{-i\pi/4}\sqrt{\frac{k}{2\pi}}\,\overline{f(-\theta)}\ },
\tag{A}
\]
并且 \(F_ja_1=i\Theta f\)，不是本规范下的 \(\Theta f\)。两者之差来自远场归一化，见下文。\(h_d\ne0\)，但没有推出 \(h_d\,d\theta\in K\) 或 \(\delta_{-d}\in K\)。再反演一次只回到 \(\delta_d\)。本次不建议工人重新证明此闭包；尚没有新增物理输入供一个有终端作用的探针使用。

## 1. 原文依据及本次使用的准确范围

以下均区分原文陈述与本报告从这些公式作出的接口整理。

| 原始来源 | 本次需要的原文及适用范围 | 不从它推出什么 |
|---|---|---|
| Albicker–Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, Inverse Problems 36 (2020), 085014，[正式稿](https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf)，[DOI](https://doi.org/10.1088/1361-6420/ab98a3) | pp.3–5，Lemma 2.1、(2.4)、(2.5) 后的散射算子定义、Theorem 3.2(a),(b)：维数 2、3；有界 Lipschitz 障碍、连通完整外域。取空 Neumann 部分后，外 Dirichlet 解及边界到远场映射对每个实 \(k>0\) 存在；\(\mathcal F_j:L^2(S^1)\to L^2(S^1)\)，\(S_j=I+2ik|c_k|^2\mathcal F_j=I+i\mathcal F_j/(4\pi)\) 酉。 | 原文的酉性在 \(L^2\)；没有宣称 \(H^{-s}\) 的标准范数也被保持。Theorem 3.2(c) 的单层逆另需内部非共振，本报告不使用该逆。 |
| 同文 pp.12–13，Lemma 5.2、Theorem 5.3(a) 及证明 | 纯 Dirichlet 单调性允许共振，但不等式仅在某有限维 \(V\) 的正交补成立。正向几何前件是 \(\overline B\subset D\)，原图像中的闭包线已核对。 | \(V\) 未被识别为下面的完整环域本征空间；没有原 \(\delta_d\) 自动避开 \(V\) 的结论。它不是一个分布角核正则化定理。 |
| Eckmann–Pillet, *Spectral Duality for Planar Billiards*, CMP 170 (1995), 283–313，[正式版记录](https://archive-ouverte.unige.ch/unige:92358)，[DOI](https://doi.org/10.1007/BF02108330) | p.285 Main Theorem 与 Theorem 2.2；pp.304–309 的能量壳空间、Proposition 5.6、Theorem 2.2 证明。二维标准域；能量壳测度 \(d\mu=d\varphi/(4\pi)\)。内谱重数对应 \(k\uparrow k_0\) 的相位极限；固定频率的透明向量结论**假定**已有 \(L^2(F_k,d\mu)\) 的 1 特征向量。 | 不从谱流极限获得固定频率的 \(L^2\) 向量；不把物理边界核正则性搬到角分布空间。环域的完整补集不连通，不能直接当作其标准域；相对算子不是单障碍算子。 |

EP 用于核对准确的谱／透明性边界；本报告的 \(S=I+\alpha_kF\) 常数直接取 AG 的二维公式。没有将 EP 的能量壳测度或任何三维散射常数未经换算插入式 (A)。Lechleiter–Peters 2014 的三维证明仅沿用既有审计的范围警示，本次不导入其定理。

下面的分布延拓、\(T\) 的代数和物理解释是**本次审读的显式推导**，并非声称上述原文已逐字发表一个关于 \(K\) 的定理。R017 原作者已作过相关推导；本次的作用是核对全 \(H^{-s}\) 域及本项目常数，不能计为新的排除结果。

## 2. 全 \(H^{-s}\) 域、实际前向映射和互易性

取圆周弧长测度 \(d\theta\)，不归一为概率；方向变量 \(\theta\in S^1\) 的 \(-\theta\) 始终指对跖方向。仅在 Fourier 定义中用角参数 \(\phi\) 识别 \(\theta=e(\phi)=(\cos\phi,\sin\phi)\)。分布配对 \(\langle g,\varphi\rangle\) 对测试函数复线性；函数 \(g\) 嵌入为 \(g(\theta)d\theta\)。具体可取
\[
\widehat g(n)=\langle g(\phi),e^{-in\phi}\rangle,\qquad
\|g\|_{H^{-s}}^2=\frac1{2\pi}\sum_{n\in\mathbb Z}(1+n^2)^{-s}|\widehat g(n)|^2.
\]
因此 \(\delta_d\in H^{-s}\) 当且仅当 \(s>1/2\)，且不在 \(L^2\)。定义
\[
H_g(x)=\langle g(\theta),e^{ik\theta\cdot x}\rangle.
\]
角向测试函数及其任意空间导数在每个紧集具有一致 \(H^s\) 界，故此映射连续到局部任意阶光滑空间，且 \(H_g\) 是整 Helmholtz 场。其边界迹属于 \(H^{1/2}(\partial D_j)\)，实际外 Dirichlet 问题因而有意义。将标准光滑密度的叠加恒等式连续延拓，得到
\[
F_jg=-G_j\big(H_g|_{\partial D_j}\big),
\]
其中 \(G_j\) 采用本项目的物理远场规范。这个延拓仍是实际入射 \(H_g\) 的散射远场，不能把它解释成任意选择的壁密度。

角向入射指数、实际前向解的连续依赖和完整远场表示给出双角光滑核。因此 \(F_j:H^{-s}\to H^t\) 对每个有限 \(s,t\) 连续，特别映入 \(C^\infty\)。此处角向光滑性不要求原物理壁实解析。\(F_j^*\) 表示 **\(L^2(d\theta)\) 伴随的光滑核延拓**，不是重新取的 \(H^{-s}\) Hilbert 伴随。\(S_j,S_j^*\) 都是恒等加光滑化算子；\(L^2\) 上的 \(S_j^*S_j=S_jS_j^*=I\) 由光滑函数的稠密性延拓到每个固定 \(H^{-s}\)，所以 \(S_j\) 在这里仍可逆。

记 \(Jg(\theta)=g(-\theta)\)，\(Cg=\bar g\)，\(\Theta=JC\)。其分布定义是
\[
\langle\Theta g,\varphi\rangle
=\overline{\langle g,\overline{\varphi(-\,\cdot)}\rangle}.
\]
\(\Theta\) 在 \(L^2\) 及所写的 \(H^{-s}\) 范数上均反酉，\(\Theta^2=I\)，且 \(H_{\Theta g}=\overline{H_g}\)。实际声软互易性为
\[
F_j(\theta,\eta)=F_j(-\eta,-\theta),\qquad
\Theta F_j\Theta=F_j^*,\qquad
\Theta S_j\Theta=S_j^*.
\tag{B}
\]
最后一个等式必须同时共轭 \(\alpha_k\)。本报告不靠三维公式迁移 (B)：用二维 \(\Phi_k=iH_0^{(1)}/4\) 的对称单层核即可核对。令实际源 \(q_{j,\eta}=\partial_{\nu_j}U_{j,\delta_\eta}\)，材料法向指向流体。全源表示给
\[
s_{j,\eta}=-\mathcal L_jq_{j,\eta},\quad
V_jq_{j,\eta}=e^{ik\eta\cdot x}|_{\partial D_j},\quad
F_j(\theta,\eta)=-c_k\int_{\partial D_j}e^{-ik\theta\cdot y}q_{j,\eta}(y)\,ds_y.
\]
在最后积分中以 \(V_jq_{j,-\theta}\) 代入指数，再利用 \(V_j\) 的**双线性对称性**交换两个实际源，即得互易等式。这不取 \(V_j^{-1}\)，因此没有删掉内部共振。这个短核对使用的全源符号与 R001／R017 原接口一致。

令 \(A=F_2-F_1\)。已知 \(A(\theta,d)=0\) 经 (B) 只给
\[
A(-d,\eta)=0\quad\forall\eta,\qquad A^*\delta_{-d}=0.
\]
这是行和伴随核信息；没有得到 \(A\delta_{-d}=0\)。分别正规的两个 \(F_j\) 之差也不能未经证明当成正规算子。

## 3. 哪一个反演保持 \(K\)，它精确生成什么

在全角分布空间先定义 \(T_j=\Theta S_j=S_j^*\Theta\)。由 (B) 及酉性，
\[
T_j^2=I,\qquad S_jT_j=\Theta.
\tag{C}
\]
\(T_j\) 在 \(L^2\) 上反酉；在标准 \(H^{-s}\) 上是有界反线性对合。一般 \(S_j\) 不与 Sobolev 权重交换，因此不能声称 \(T_j\) 对标准 \(H^{-s}\) 范数反酉。

若 \(g\in K\)，则 \(S_1g=S_2g\)，所以 \(T_1g=T_2g=:Tg\)。利用 (C)，
\[
S_1Tg=\Theta g=S_2Tg,
\]
即 \(Tg\in K\)。这对任意实际两障碍成立，无须先假设嵌套。相反，\(\Theta\) 单独把 \(K\) 送到 \(\ker A^*\)，未必送回 \(K\)。准确的输入／输出关系是
\[
S_1K=S_2K=\Theta K=\ker(S_2^*-S_1^*).
\]
另一个等价写法是 \(R=S_1^*S_2=T_1T_2\)，\(K=\ker(R-I)\)。\(R-I\) 光滑化不会在特征值 1 给出正则性；本报告不重启已被 d485 否定的普遍正则化。

对一般 \(g\in K\)，记共同远场 \(f_g=F_jg\)，则
\[
Tg=\Theta g+\bar\alpha_k\Theta f_g,
\qquad
F_jTg=-\frac{\bar\alpha_k}{\alpha_k}\Theta f_g=i\Theta f_g.
\tag{D}
\]
这里及以下把光滑函数作为角密度分布嵌入。式 (A) 就是 \(g=\delta_d\) 的情形。在 AG／R017 旧规范 \(\mathcal F_j=F_j/c_k\)、\(\mathfrak f=f/c_k\) 下，同一公式成为
\[
T\delta_d=\delta_{-d}-\frac{i}{4\pi}\Theta\mathfrak f,
\qquad \mathcal F_jT\delta_d=\Theta\mathfrak f.
\tag{E}
\]
这与 R017 R001 §5 完全相同。式 (D) 中的额外 \(i\) 不是新的相位约束。

完整场也能直接核对，避免仅取消远处主项就宣称出射。对任意 \(g\)，实际源为 \(q=q_{j,g}\)，令 \(h=\bar\alpha_k\Theta F_jg\)。由上节全源公式及 \(\alpha_kc_k=i/(4\pi)\)，
\[
H_h(x)=\frac i2\int_{\partial D_j}J_0(k|x-y|)\bar q(y)\,ds_y
=(\mathcal L_j-\overline{\mathcal L_j})\bar q(x).
\]
横线在第二项表示核的共轭。于是
\[
\overline{s_{j,g}}-H_h=-\mathcal L_j\bar q\quad\hbox{出射},\qquad
U_{j,T_jg}=\overline{U_{j,g}}.
\tag{F}
\]
完整 Hankel 核和正则 \(J_0\) 修正同时保留。原场共轭的入射是 \(H_{\Theta g}+H_h\)，而不是只保留 \(H_{\Theta g}\)。本报告没有对 \(H_g\) 这个一般分布 Herglotz 场套用只对光滑角密度成立的远处定相公式。

作为常数检查，光滑 \(b\) 才有
\[
H_b(r\theta)=\sqrt{\frac{2\pi}{kr}}
\left[e^{i(kr-\pi/4)}b(\theta)+e^{-i(kr-\pi/4)}b(-\theta)\right]+O(r^{-3/2}).
\]
令 \(b=h\) 时，其入射系数恰等于 \(\bar f_g\)，出射系数为 \(-i\Theta f_g\)，与 (D)、(F) 的完整层表示一致。

原单平面波下 \(f\ne0\)：否则实际散射场由 Rellich 为零，整壁上 \(|p|=1\) 却须为零。因此 \(h_d\ne0\)。设
\[
a_0=\delta_d,\quad a_1=Ta_0,\quad W=\operatorname{span}_{\mathbb C}\{a_0,a_1\}.
\]
两个不同位置的原子说明 \(\dim_{\mathbb C}W=2\)，且 \(W\cap L^2=\{0\}\)。\(T\) 在此空间交换 \(a_0,a_1\) 并共轭系数；所有迭代都留在 \(W\)。具体
\[
a_R=\frac{a_0+a_1}{2},\qquad a_I=\frac{a_0-a_1}{2i},\qquad
Ta_R=a_R,\quad Ta_I=a_I,
\]
而 (F) 给 \(U_{j,a_R}=\Re U_{j,a_0}\)、\(U_{j,a_I}=\Im U_{j,a_0}\)。这就是已付的两个实际实相位，没有第三个场。

唯一已经推出的修正关系是
\[
(F_2-F_1)(h_d\,d\theta)=-(F_2-F_1)\delta_{-d}.
\tag{G}
\]
光滑项反演／再辐射的 \(F^*F\) 类型操作不能自动当成保持 \(K\) 的操作；它与保持完整总场的 \(T=\Theta S\) 不同。否则正是非法拆分 (G)。

## 4. 有限维性、完整共振和 \(K\) 上的实结构

先准确区分：若 \(D_1=D_2\)，则 \(K=H^{-s}\) 无限维。有限维性不是两酉算子的普遍代数性质。对需要排除的严格嵌套 \(\overline D_1\subset D_2\)，令
\[
A_0=D_2\setminus\overline D_1,\qquad
E_{A_0}=\{v\in H_0^1(A_0;\mathbb R):(-\Delta-k^2)v=0\},\qquad
m=\dim_{\mathbb R}E_{A_0}.
\]
这是**全部** Dirichlet 本征空间；\(m<\infty\)，保留任何重数与所有真共振。定义
\[
P:K\longrightarrow E_{A_0}\otimes\mathbb C,\qquad Pg=U_{1,g}|_{A_0}.
\]
共同远场使两散射场在外障碍外相等，所以 \(Pg\) 的两完整壁迹为零。若 \(Pg=0\)，连通自身外域的唯一继续使 \(U_{1,g}=0\)；于是整场 \(H_g=-s_{1,g}\) 出射，必为零。分布 Herglotz 映射单射：在原点的全部空间导数恢复对 \(\cos\phi,\sin\phi\) 的全部多项式矩，因而恢复全部 Fourier 系数。故
\[
P\text{ 单射},\qquad 2\le\dim_{\mathbb C}K\le m
\quad\hbox{（若原 }\delta_d\in K\hbox{）}.
\tag{H}
\]
这条机制已在 R017 R001 §5.3 的原子加光滑子空间使用；d485 证明 §§5、7 也实际处理了全分布 Herglotz 输入和该单射。这里仅把全 \(H^{-s}\) 域明确记账，**不声称完整环域本征空间的每个元素都能由这种整入射实现**。

由 (F)，\(PTg=\overline{Pg}\)。因此 \(K\) 的自然实结构为
\[
K^{\mathbb R}=\{g\in K:Tg=g\},\quad
K=K^{\mathbb R}\oplus iK^{\mathbb R},\quad
\dim_{\mathbb R}K^{\mathbb R}=\dim_{\mathbb C}K.
\]
\(P(K^{\mathbb R})=P(K)\cap E_{A_0}\)。赋予 \(K\) 拉回内积
\[
(g,h)_P=\int_{A_0}Pg\,\overline{Ph}\,dx
\]
后，\(T\) 确实反酉。它的平方是 \(+I\)，没有强迫偶重数的效应。这一实结构只是实际可实现本征子空间的普通复共轭；没有增添一个不同的谱条件。

若完整 \(m=2\)，则 (H) 迫使 \(K=W\)、\(P(K)=E_{A_0}\otimes\mathbb C\)，并且 \(K\cap L^2=\{0\}\)。所以假想的原平面波匹配在 rank-two 情形中，恰可以要求相对算子的 1 向量全是奇异角密度；不能反过来假定有一个 \(L^2\) 1 向量。一般 \(m>2\) 时，\(\dim K\) 可小于 \(m\)，有没有额外光滑匹配输入不能从有限维性判断。

非嵌套时，只在已经支付的 R001 完整比较域几何下使用相同论证：选某个非空完整 Lipschitz 胞腔 \(V\subset Q_j\)，把 \(g\in K\) 映到 \(U_{j,g}|_V\) 的完整 Dirichlet 核，仍然单射，因而得到相应有限维界。此处等远场只先识别共同**无界**外域；不识别隐藏共同流体中的两场，不把删掉隐藏流体后的局部瓣当作 \(V\)。本文不重新证明该历史几何，也不把环域结构直接移植到任意交叉配置。

## 5. 与完整法向像条件的精确对应

仍在严格嵌套分支，令 \(\Gamma=\partial D_1\)、\(\Sigma=\partial D_2\)，\(\nu_j\) 是材料向流体法向。环域外法向在 \(\Gamma\) 为 \(-\nu_1\)，在 \(\Sigma\) 为 \(\nu_2\)。完整外壁法向图
\[
B_\Sigma:E_{A_0}\to H^{-1/2}(\Sigma;\mathbb R)
\]
由弱 Green 身份定义；开弧 Cauchy 唯一性使它单射，并不禁止单点共同正常零。R016 R002 §3 的实际限定重建、R017 R001 §§1–2 已支付
\[
\delta_d\in K
\quad\Longleftrightarrow\quad
q_{2,\delta_d}\in B_\Sigma(E_{A_0}\otimes\mathbb C).
\tag{I}
\]
充分性是用完整本征场与原 \(U_{2,\delta_d}\) 作值／法向均匹配的拼接，再用同一个原单位入射的外问题唯一性；不是任意两项局部 Cauchy 数据的选择。

取完整实基 \(\phi_1,\ldots,\phi_m\)，把两实际相位写成系数行，则
\[
\binom{\Re q_{2,\delta_d}}{\Im q_{2,\delta_d}}
=C\begin{pmatrix}B_\Sigma\phi_1\\ \vdots\\ B_\Sigma\phi_m\end{pmatrix},
\qquad C\in\mathbb R^{2\times m},\quad\operatorname{rank}C=2.
\]
此两行恰为 \(Pa_R,Pa_I\) 的法向像。\(m=2\) 才有 \(C\in GL(2,\mathbb R)\)；更高重数不允许选一个双重态替换全核。式 (A)–(H) 没有给 (I) 再加一个独立的实际源不相容条件。

## 6. 与 d485、R017 反向等距屏障和辐射正定性的比较

| 情形 | 精确输入与反演轨道 | 可用结论及边界 |
|---|---|---|
| **native d485c004149d13c6** | 实的正反配对原子 \(\mu_M\)，\(\Theta\mu_M=\mu_M\)，两件实际散射场均为零。因此 \(T\mu_M=\mu_M\)。相邻零壁的全 \(H^{-s}\) 匹配核恰为 \(\mathbb C\mu_M\)，\(L^2\) 核为零。 | 一维奇异实结构与实际几何、共振完全相容。它是改变为相关多平面波后的已验反例，否定普遍正则化。不能把它说成原单 \(\delta_d\) 的反例。 |
| **本题原单列假想匹配** | \(a_0=\delta_d\)，\(Ta_0=\delta_{-d}+h_d\)，\(h_d\ne0\)；轨道的复张成维数为 2。 | 原单位波的非零散射和两个独立实际实相位是原子例没有的输入，但这些已是历史基线；单独没有排除全核重数 \(m\ge2\)。 |
| **R017 已审共同反向等距子类** | 同一 \(g(x)=Rx+t\) 保持两件实际材料，\(R^Td=-d\)。几何 pullback \(e^{-ikd\cdot t}U_{1,\delta_d}(Rx+t)\) 仍在同一个自身外域，散射部分出射，入射恰为纯 \(e^{-ikd\cdot x}\)。 | 这项额外几何输入真正给 \(\delta_{-d}\in K\)。已审完整论证给 \(m\ge4\)，所以排除完整 rank-two 子类；不能据一般时间反演获得该几何输入，也不排更高重数一般几何。 |

R017 的四维结论不是把复秩二误数为实秩四：任何两纯反向实际场的实相位关系，在远处仅先迫系数 \(c_-=-\bar c_+\)。剩下的**出射**余项纯虚，完整辐射通量使其为零；若系数非零，整条原有界 Jordan 壁就须落在单个正弦的零直线上，才得矛盾。该额外步骤有实际非作者限定审查；本次直接复用。多方向的实驻波能够有闭零壁，因此它不反驳 d485。

在共同反向等距情况下，(G) 还给非零光滑 \(h_d\in K\)，与两个原子一起已足以排 \(m=2\)；但这个较弱三复维计数不替代、也不重新登记 R017 已完成的四实维定理。一般几何中缺的恰是额外保持两壁／原出射分解的操作，不能通过对 \(\bar s\) 改标签取得。

R017 R001 §6 还有一个**历史 AUTHOR 级、非物理**酉／互易／解析核模型：精确二维分布匹配核、共同非零单列、无非零光滑匹配向量同时成立。其缺项是实际壁方程、全原源和完整环域 PDE；本次不为它补验收，不构造变体，也不凭它断言所有可能算子方法均不可能。上述精确闭包本身已经说明本轮未获得更高秩。

酉性给出的完整光学身份，在旧规范为
\[
\mathcal F_j-\mathcal F_j^*=\frac{i}{4\pi}\mathcal F_j^*\mathcal F_j,
\quad
\Im\mathfrak f(d)=\frac1{8\pi}\|\mathfrak f\|_2^2.
\]
在本规范则是 \(\alpha_kF_j+\bar\alpha_kF_j^*+|\alpha_k|^2F_j^*F_j=0\)。它们可按光滑核／分布配对使用，但不能写非法的 \(\|\delta_d\|_{L^2}\)。单列相等也不意味着整个辐射 Gram 秩一。R001 S8 已审的两个实际导数场 Gram **严格正定**，同时两材料的联合形式仍保留完整对角核；本次读取了原证明和两份审查的对应节，未降低其基线。R012 的两独立单色单位源测试及其完整极化亦不重做；其正定 Gram 没有一个已付的秩一上界。

## 7. 新旧边界和工人探针决定

本次明确化的内容是：全 \(H^{-s}\) 上的连续延拓；\(T=\Theta S\) 而非 \(\Theta\) 本身；标准 Sobolev 范数与反酉内积的区分；式 (A)、(D) 的本项目常数；\(P\) 与实结构的交换关系。它们整理了历史接口，没有扩大已排除的实际几何类。

若要使 O 重新产生终端作用，新的输入必须来自实际约束
\[
V_jq_{j,\delta_d}=p|_{\partial D_j},\qquad
s_j=-\mathcal L_jq_{j,\delta_d},
\]
及两张**完整**物理壁，而不只是 \(S_j\) 的酉性、互易性和核光滑。它还须明确指出消费者。例如，独立迫出的 \(0\ne b\in K\cap C^\infty\)，连同**已知完整 \(m=2\)** 才能与 \(K=W\) 矛盾；没有完整重数界，这只是多一个模式，不能闭合任意共振的 N2。共同反向等距已支付这一类输入，但仅在其子类。

对一般几何，本文没有找到能迫出这种额外输入的物理源估计、符号或控制定理。直接要求 \(\delta_d\notin K\) 或要求 (I) 不成立，都只是重述嵌套唯一性，不能作为新探针。局部双相位可实现性也不能替代完整壁排除；C093–C095 的正面一般局部输入／原平面波全补偿机制按用户给定基线保留，仅作架构警示，本次未导入任何三维公式或结论。

**工人决定：无新增 worker-ready probe。** 不重做 R012 极化、不重做原子构造、不以全域延拓或实结构整理制造一次形式验证。O 的本轮可交付是精确“已有双相位信息”的界限，以及缺少实际两壁源机制的定位；main 保留是否以后出现真实新输入的判断。

## 8. 实际阅读账本与未读边界

固定历史镜像为本项目内 `materials/rethlas-history-20261021/repository.git`，本次原件均从树 `a3331d9111f12cbdccee1ec8171929016b26866d` 定向 `git show`，未读取另一项目或整库分支。下列路径省略共同前缀 `research/CB2D_UNIQUENESS/rounds/`。

| 对象 | 本次实际读到的范围 |
|---|---|
| PROBLEM / GUIDANCE / OPERATOR | 固定 PROBLEM 与当前 GUIDANCE 全文。OPERATOR 的当前授权／语言部分已读；其庞大旧阶段历史输出截断，不当成当前证据。助手 home 无这几个文件，按本任务的项目路径读取两级上方同一项目。 |
| `operator_methods_single_column.md` | 全文 198 行，含后加的 d485 接受更正。旧 §6 提案已结束，不再引用其未证状态。 |
| ROUTES | 按标题和 O 相关行定位，完整读 O 条目；本次不宣称重审其他路线。 |
| `history_r017_interfaces.md` | 1–110 行，包含 L1–L12、两壁源、反向等距与时间反演段。本次组合输出最后少量后文截断，不记作全文。 |
| `planar_positive_history_coverage.md` | 1–75 行；另一次读取给出的原件／审查绑定表与阅读边界。用于定位 R001 S8、R012、R016、R017；不把未展开的原稿登记为本次已读。 |
| `R017/results/frozen/R_001/R001/PERSONAL_DERIVATION.md` | 全文；重点 §§1–2、5–6。已看其 AUTHOR 等级、一般分布子空间的范围、全源修正及抽象模型的缺项。没有执行其脚本。 |
| `R017/results/COORDINATOR_ANTIPODAL_SCREEN_001.md` | 全文。 |
| `R017/results/frozen/R_002/R002/TARGETED_REVIEW.md` | 全文；限定 PASS、完整反向等距证明与 §8 时间反演区分均读。其审查明确不接受 R001 的模型。 |
| `R016/results/frozen/R_002/R002/TARGETED_REVIEW_002.md` | 1–170 行，含完整 §3 的全核法向像／拼接与符号；未重读该轮全部数值和尾部证明。 |
| `R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md` | 全文 96 行，核对严格 Gram 及两材料联合对角核。 |
| `R001/results/reviews/pde_review/SECOND_REPORT.md` | 1–105 行，完整覆盖 S8 的数学／范围审查；S9 不作为本任务输入。 |
| `R001/results/reviews/physics_review/SECOND_REPORT.md` | 1–106 行，覆盖 S8 的严格性、二维常数及联合形式开头；完整后文不计作已读。 |
| native `fact_get(d485c004149d13c6, with_proof=true)` | 接受陈述全读；第一次长响应含重复结构／截断，随后单独完整读证明 §§5–7，补足实际全分布延拓、共振及精确核结论。没有重新审查原子近似／曲线构造各估计，也无重新提交。 |
| AG 已存正式 PDF/TXT | TXT 105–270、783–892；覆盖实际前向、规范、酉性、因子分解和有限维例外构造。另亲看已存 Theorem 5.3 局部图像，核对闭包线。网页重开正式稿，不重复下载。 |
| EP 已存正式 PDF/TXT | TXT 90–205、1115–1217、1310–1347、1370–1403；对应标准域、主定理、透明向量、能量壳与散射表示及 Theorem 2.2 证明。未重读 §4 全部角点 Fredholm 估计，未重审主定理全部变分证明。 |
| Sini–Thanh 已存 2011 RICAM 稿 | TXT 130–240 读取二维问题和物理远场定义作辅助核对；其中形状／多频定理均不使用。 |
| 之前的 `two_color_joint_source_pairing_audit.md` | 只定向定位 Gram／秩一／终端段，不重读或重证 R012 全极化。 |

窄外检仅为缺失的“二维声软互易／反演公式”接口：先 `gm_search`，再一次 `search_arxiv_theorems`（返回弹性／不相干结果，未引用）；随后查询 `two-dimensional sound-soft reciprocity far field`、`time reversal far field operator acoustic obstacle` 等。读到 Hazard–Ramdani 2004 正式稿 §§1–2（[作者 PDF](https://karim-ramdani-site.apps.math.cnrs.fr/wp-content/uploads/2021/01/04_SIAP.pdf)），其正文是三维 \(S^2\) 的散射再发射模型，**不移植其常数或定理**。另读 Gibbs–Langdon–Moiola 2018 v1 的原文 pp.1–4（[原稿](https://www.reading.ac.uk/maths-and-stats/-/media/project/uor-main/schools-departments/maths/documents/preprintmpcs201813-gibbs-langdon-moiola.pdf)），只确认其入射负号与 reciprocity 记号；其主体是多边形且版本未作后续定理依赖，不导入其嵌入公式／归一化。二者只作排除错误来源的范围记录，没有新依赖，故未另存重复阅读包。实际承重常数和一般光滑壁互易核对仍来自本地 AG、完整二维层表示和上述历史原件。

未找到新机制不等于已穷尽全部文献或否定原题。这里的有限结论是：**所核对的精确单列反演闭包，没有超出历史完整双相位／法向像信息。**
