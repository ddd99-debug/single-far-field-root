# Helmholtz quadrature／inverse-potential：实际完整源刚性的有界筛查

2026-10-22（北京时间；本次工作于 2026-10-21 17:57 UTC 开始）。sub2 咨询报告；对应 `tasks/helper_helmholtz_quadrature_source_rigidity_20261021.md`。固定目标、历史原审查及此前完成报告均保留。本件没有原生验收资格。

**结论：三篇原始论文给出了真实的最小势、比较和等号识别机制，但本次没有找到能作用于原实际复密度类的新支持刚性定理；建议零个 worker probe。** 最强的新文献接口是 Gardiner–Sjödin 的实值 partial balayage：最大次解选择最小非负势差，且其非空正集必满足 $k^2\le\lambda_1$。这比“Helmholtz 没有最大值原理”的笼统否定准确得多。不过，把完整实际环域势差放入这一类的第一步失败；原双相连通环域处于 $\lambda_1<k^2$ 的谱区间。含表面源的 hybrid quadrature 没有绕开这一步：其比较作用于给定实系数下的非负最小化解，表面密度是指定的 Bernoulli 数据。

下面的“未付”指**从文献到原物理对象的箭头**，不意味着历史已审成果失效，也不声称相关领域不存在其他结果。

## 1. 只采用任务给定的完整物理入口

沿用 $L=\Delta+k^2$、$\Phi_k=iH_0^{(1)}/4$，故 $L\Phi_k=-\delta_0$。法向 $\nu_D$ 从材料指向流体，$q_D=\partial_{\nu_D}U_D$ 为同一系数一平面波 $p=e^{ikd\cdot x}$ 的完整实际响应。

任务已给定

\[
V_D:=S_{\partial D}q_D=p\quad\hbox{在 }D,
\qquad V_D=-s_D\quad\hbox{在 }G_D.
\]

在假设的严格嵌套同数据对中，记 $A=\Omega\setminus\overline D$、$\Gamma=\partial D$、$\Sigma=\partial\Omega$。只为与文献对接而记

\[
z:=V_\Omega-V_D=w\mathbf1_A,
\qquad Lz=q_D\,ds_\Gamma-q_\Omega\,ds_\Sigma. \tag{1}
\]

$w=U_D|_A$，两壁值为零；保留整个实 Dirichlet 核 $K_A$ 及两个独立实际实相位。$z=0$ 在 **整个 $D$** 和 $\mathbb R^2\setminus\overline\Omega$，而其环域侧法向迹仍为

\[
\partial_{\nu_D}w=q_D\quad(\Gamma),\qquad
\partial_{\nu_\Omega}w=q_\Omega\quad(\Sigma).
\]

(1) 是任务给定表示的符号核对，不是本件重新证明的源刻画。没有把“同内势 $p$”本身当刚性：任务已经说明每个原可容许 $D$ 都有这一内势。新增信息必须来自**相同外势与实际完整源之间**的额外限制。

## 2. 精确来源与假设矩阵

三篇均实际读取了支持本次判断的关键证明；逐项阅读边界见第7节。版本以保存的公开正式 PDF 为准，arXiv 仅作版本对照；保存文件名中的 `2023-quadrature` 不是刊年，KLSS 正式刊年为 **2024**。

| 来源／具体结果 | 精确数学输入与输出 | 原物理接口的第一处差异 |
|---|---|---|
| **KLSS**：Kow–Larson–Salo–Shahgholian，*Quadrature Domains for the Helmholtz Equation with Applications to Non-scattering Phenomena*，Potential Analysis **60 (2024), 387–424**；[正式公开 PDF](https://research.chalmers.se/publication/533976/file/533976_Fulltext.pdf)，[arXiv:2204.13934v2](https://arxiv.org/abs/2204.13934v2)。Definition 1.1、Proposition 2.1、Theorem 1.2 | $n\ge2$，有界开集 $E$，$\mu\in\mathcal E'(E)$。恒等式 $\int_E h=\langle\mu,h\rangle$ 对所有 $Lh=0, h\in L^1(E)$ 成立，当且仅当存在分布 $u$ 满足 $Lu=\mathbf1_E-\mu$，且域外 $u=\lvert\nabla u\rvert=0$。Theorem 1.2 将其等价于边界邻域的 $Lu=\mathbf1_E$、外侧零 Cauchy 数据，并允许**重新选择**一个光滑体密度 $\widetilde\mu\Subset E$。这个表征本身不要求正测度或小 $k$。 | (1) 是两张壁上的复测度，环域内右端为零；普通 quadrature 的近壁体项为 $1$，且因体项有界，势在壁上为 $C^1$。不能把实际法向跳跃删掉，冒充零 Cauchy 数据。自由选择 $\widetilde\mu$ 也不识别 $q_D$。 |
| **KLSS**：Lemma 4.2、Proposition 4.3、Lemma 4.5、Lemma 5.3 | 实值 $\mu\in L^\infty(B_\gamma)$，可变号；$0<k\le c_n\min\{\gamma^{-1},\mu^+(\mathbb R^n)^{-1/n}\}$。在 $B_{R(n,k)}$、$R(n,k)=j_{(n-2)/2,1}/(2k)$ 上，约束为 $Lv\ge-1, v\le U_k^\mu, v=U_k^\mu$ 于外球边界。存在最大元 $V_k^\mu$。若另有 $E\subset B_{R(n,k)}$、$\operatorname{supp}\mu\subset E$、$Lu=\mathbf1_E-\mu, u>0$ 于 $E$、$u=0$ 于其余球域，则 Lemma 5.3 识别 $E=\{U_k^\mu>V_k^\mu\}$。 | 实值次序、正势差、固定体密度与低谱 host 都是承重前件。实际复壁密度不是实 $L^\infty$ 体源；原量词不保证该 host 小性。这里不能笼统写成“必须正 $\mu$”——该段确实容许实有符号体密度。 |
| **GS**：Gardiner–Sjödin，*Partial Balayage for the Helmholtz Equation*，[2025 正式 PDF](https://liu.diva-portal.org/smash/get/diva2%3A1959559/FULLTEXT01.pdf)，DOI [10.1007/s11118-025-10217-0](https://doi.org/10.1007/s11118-025-10217-0)；[arXiv:2404.05552v1](https://arxiv.org/abs/2404.05552v1)。Theorem 3.2、Lemma 3.4、Theorem 3.10、Lemma 3.11 | $n\ge2$，正紧支撑测度 $\mu$，实 $\rho\in L^\infty$、$c^{-1}\le\rho\le c$，及 $\mathcal F_k^\rho(\mu)\ne\varnothing$。这次**不预设一个小球**。最大元给结构公式、测度顺序比较及 $\lambda_1(\omega_k^\rho(\mu))\ge k^2$。Lemma 3.11 的等号识别另要求 $u=U_k^{\mu\vert_E}-U_k^{\rho\vert_E}\ge0$、$E=\{u>0\}$ 有界、$\mu\le\rho$ 于 $E^c$、$k^2\le\lambda_1(E)$。 | 实际源不是同一正 $\mu$ 的有序 sweep；(1) 没有给实非负缺陷。即使先猜 $E=A$，其谱条件也与完整双相核冲突。若取 $E=\Omega$，实际缺陷在 $D$ 上为零，不是以 $\Omega$ 为正集的势差。 |
| **GS**：Remark 3.1、Theorem 4.3 | Remark 3.1 用 $\mu=\mu^+-\mu^-$ 把**实有符号 $L^\infty$ 体密度**移到正背景 $1+\mu^-$。Theorem 4.3 在 $\Omega=\omega_k^\rho(\mu)$、$\mu(\Omega^c)=0$ 下，给所有可积 $k$-metasubharmonic 实测试 $s$ 的 $\int_\Omega s\rho\ge\int s\,d\mu$。 | 不能将负的壁测度当作 $L^\infty$ 体背景；更不能将两个复分量变成同一个标量序。已有 Helmholtz 测试**等式**不自动给这一大类实次调和测试的**不等式**。 |
| **KSS**：Kow–Salo–Shahgholian，*A minimization problem with free boundary and its application to inverse scattering problems*，[EMS 正式在线版，©2024](https://ems.press/content/serial-article-files/47246)，DOI [10.4171/IFB/515](https://doi.org/10.4171/IFB/515)；[arXiv:2303.12605v2](https://arxiv.org/abs/2303.12605v2)。Definition 1.1、Lemma 3.1、Proposition 5.1、Proposition 6.2、Lemma 7.1 | hybrid 势等式为 $\Psi_k*\mu=\Psi_k*(h\mathbf1_E\,dx+g\,dS_{\partial E})$ 于域外，$\mu\Subset E$。真正的变分类是 $K(B)=\{u\in H_0^1(B):u\ge0\}$，实 $f,g\in L^\infty$、$g\ge0$。能量 $J_{f,g,\lambda,B}=\int_B(\lvert\nabla u\rvert^2-\lambda u^2-2fu+g^2\mathbf1_{\{u>0\}})$。Prop. 5.1 的 min/max 比较假设 $f_1\le f_2, g_1\ge g_2\ge0, \lambda^{(1)}\le\lambda^{(2)}, B_1\subset B_2$；其代数不等式自身无需低谱。**存在全局最小化解**则用 $\lambda<\lambda^*(B)$；超过此阈值能量无下界。 | 表面源是受实序控制的外给 $g$，不是随原障碍变化的实际复 $q_D$。把 $g$ 定义为 $\lvert q_D\rvert$ 会丢掉相位且改变比较问题。实际 Helmholtz 解也未被识别为该能量的最小化解。 |
| **KSS**：Theorem 2.1、Lemma 2.3、Theorem 2.4；Theorem D.1 | 散射应用要求 $(\Delta+k_0^2)u_0=0$ 的全空间解在壁上满足 $u_0>0$，其中 $k_0\ge0$ 可与 quadrature 的 $k$ 不同，并**选择**体对比度 $\rho\in L^\infty$；表面版保留外给 $g\,dS$。D.1 在任意 $k\ge0$、解析域及近壁解析 $g>0$ 下构造某个正内部测度 $\mu_1$，使该域成为密度 $(g,0)$ 的 hybrid quadrature 域。D.1 本身不要求小 $k$。 | 原 $p$ 确实是 entire 且无零，但不是该实正入射；无零可支付局部除法，却不能把选取的穿透对比度或自由内部测度变成声软实际响应。D.1 的 $\mu_1$ 是结论中新造的数据，未预先指定为 $q_D\,ds_\Gamma$。 |

KSS Proposition 6.2／Lemma 7.1 的近壁正则性和有限周长条件没有略去后“引用为已适用”：它们还要求 $0\le\lambda<\lambda^*(B)$、$g^2\in W^{1,1}(B)$、对 $\partial\{g>0\}$ 的 Hölder／Hausdorff 控制、$\{u_*>0\}\Subset B$，并在 Lemma 7.1 要求 $f=\mu-h\mathbf1_{\{u_*>0\}}\in L^\infty$、$\mu\Subset\{u_*>0\}$。本件在更早的实序／最小化解识别处已经停止。

## 3. 三个证明机制究竟做了什么

### 3.1 GS：真正的最小势和谱等号机制

在二维，GS 取实基本解 $\Psi_k=-Y_0(k|x|)/4$，令 $U_k^\mu=\Psi_k*\mu$。其约束集为

\[
\mathcal F_k^\rho(\mu)=\{v\in\mathcal D'(\mathbb R^2):
-Lv\le\rho, v\le U_k^\mu, \{v<U_k^\mu\}\text{ 有界}\}.
\]

这里的大小关系均是实分布／实函数的次序。Lemma 2.4 通过 Kato 不等式使这类函数对 `max` 封闭；局部小球 Poisson modification 与 Perron 上包络产生最大元 $V_k^\mu$。Theorem 3.2 再用接触集上的 Kato 符号及测度奇异性，得到

\[
B_k^\rho(\mu)=\rho\mathbf1_\omega+\mu|_{\omega^c},\qquad
\omega=\{U_k^\mu>V_k^\mu\}.
\]

Lemma 3.4 真正使用的是 $\eta\le\mu$：从可行势减去 $U_k^{\mu-\eta}$，便得到另一个可行势，进而比较两个缺陷及正集。嵌套材料的几何包含不提供这个**测度次序**。

Theorem 3.10 先增添正测度得到非负超解，迫使各被充电分量满足最大值原理；再让 $t\mu\uparrow\mu$，取得允许等号的 $k^2\le\lambda_1(\omega)$。这确实超越 KLSS 预先给定小球的版本。Lemma 3.11 比较候选势差与最小势差，利用其非负差和谱门槛，排除余下紧支撑齐次解，完成等号识别。**它识别的是带正性和谱条件的候选，不是所有外势相同的支持。** [GS，§§2–3](https://liu.diva-portal.org/smash/get/diva2%3A1959559/FULLTEXT01.pdf)

### 3.2 KSS：表面项进入了泛函，但保留了标量序

Proposition 5.1 不是靠 Green 身份中漏掉一个项。它在 $\{u_1\ge u_2\}$ 上用 $\Phi(u_1)-\Phi(u_2)\ge0$，分别取 $\Phi(t)=t,t^2,\mathbf1_{t>0}$，再配合梯度能量的 min/max 等式。于是固定的 $f,g,\lambda$ 的有序变化可转为最小化解比较；`min`、`max` 和“全局最小化解”缺一不可。

其表面项的来源是非负解在自由边界的 Bernoulli 律。在 Proposition 6.2 的实际假设下，

\[
Lu_*+f\mathbf1_{\{u_*>0\}}=g\,dS_{\partial\{u_*>0\}}. \tag{2}
\]

Lemma 7.1 对 (2) 卷积，才得到 hybrid 势等式。顺序是**最小化／符号结构 ⇒ 完整表面源等式**；仅持有一个完整表面源等式，不能倒推最小化性质。

Theorem D.1 的另一条任意频率机制则是 Cauchy–Kowalevski：指定实 $g>0$ 给出正内 collar，再在一个正水平面截断，**定义**内部测度。其第一处自由度正是内部测度的选择。散射应用 Lemma 2.3 也明确通过 $-(\Delta+k_0^2)v/v$ 定义体对比度。这些是可用的存在机制；没有给原实际源一个最小支持判据。[KSS，§§2、5–7、Appendix D](https://ems.press/content/serial-article-files/47246)

### 3.3 KLSS：普通 quadrature 的零 Cauchy 数据来自体源类型

Proposition 2.1 用域外基本解及其一阶导数作测试，得到势和梯度的域外消失；反向用 $L^1$ Runge 密度扩到全部局部 Helmholtz 测试。近壁方程是 $Lu=1$，故椭圆正则性给 $C^1$ 跨壁正则性。Theorem 1.2 的反向证明取 cutoff $\psi$，直接定义 $\widetilde\mu=\mathbf1_E-L(\psi u)$。这解释了为何“某个内部密度存在”不能固定物理源。

Proposition 4.3 的独立选择机制来自强制正定的 Helmholtz 双线性型与闭凸约束集，使用 Stampacchia 变分不等式；Lemma 5.3 的等号识别再使用小球上的最大值原理。前一表征不需正性，后一选择机制需要正势差和低谱性，二者不能混成一个复源唯一性定理。[KLSS，§§2、4–5](https://research.chalmers.se/publication/533976/file/533976_Fulltext.pdf)

## 4. 在原物理变量中逐个尝试对接

**最接近的表面源翻译，仍只是原输入。** 令 hybrid 的候选域为 $\Omega$，内部源为 $\mu=q_D\,ds_\Gamma$，外壁密度为 $g=q_\Omega$，体密度 $h=0$。严格包含确实支付 $\operatorname{supp}\mu\Subset\Omega$，原壁光滑也支付层势连续性。若将 hybrid 势等式的代数部分显式扩到复密度，这就是任务的相同外势。任意基本解与出射基本解之差为全空间齐次解；由 (1) 的紧支撑缺陷，它卷积该**源差**为零。因此仅换成实基本解或要求这些等价核的恒等式，未增加约束。

按 KSS 的 $-L\Psi_k=\delta_0$ 约定，其候选势差是 $u_{\rm hyb}=\Psi_k*(\mu-g\,ds_\Sigma)=-z=-w\mathbf1_A$；此处保留这一个负号。KSS 构造域为 $\{u_*>0\}$，而 $u_{\rm hyb}$ 在整个 $D$ 中为零。即使先支付实非负性，它的正集也不可能是 $\Omega$。若改把构造域取为 $A$，内源 $q_D\,ds_\Gamma$ 又位于其**边界**，不满足 $\mu\Subset A$。这项支持错位不能通过给同一源差另选一个紧支撑势来修复：两个这样的势相差紧支撑全空间齐次解。对复值 $z$ 还先缺实非负性。

**普通 quadrature 与零 Cauchy 数据。** (1) 的域外值与域外导数确实为零；不能据此说环域侧法向导数为零。两壁 delta 源恰记录导数跳跃。KLSS 近壁只有有界体源，所以跨壁 $C^1$；原 $z$ 一般只有连续值／分片光滑，保留非零 normal jump。假设全局 $C^1$ 已经删掉了待控制的实际源。对源片应用全空间齐次唯一延拓也同样不合法。

**谱条件确实落在另一侧。** 原严格嵌套 Jordan 对的 $A$ 连通。按任务及历史 L2/L3 的完整双相输入，$K_A$ 含两个独立实际相位；连通域第一 Dirichlet 本征值简单，故

\[
\lambda_1(A)<k^2. \tag{3}
\]

这里使用完整核，没有把它截成恰好二重。于是 $A$ 不能直接是 GS 的正集；任何包含 $A$ 的全局变分 host $B$ 也有 $\lambda_1(B)\le\lambda_1(A)<k^2$。对 KSS 的原泛函，在 $\lambda=k^2$ 时 Lemma 3.1 给无下界，而非一个未证但可望成立的 coercivity。把尺度归一到 $k=1$ 不改变这个谱不等式。(3) 是既有双相输入的适用性核对，不作为新事实或新探针。

| 尝试支付复相位门槛 | 仍留下的准确项／条件 |
|---|---|
| 用 $p^{-1}$ 把内势改为常数 $1$ | 无零平面波确实允许全局代数 gauge，但 $L(pf)=p(\Delta f+2ik\,d\cdot\nabla f)$。新的算子含虚一阶漂移，实／虚部分耦合；GS/KSS 的实标量格与 min/max 证明不适用。被调制的实际表面密度仍未成为正测度。 |
| 分别取两个实相位，或作固定整体相位旋转 | 源差仍是有符号表面测度，正集一般只是一部分节点域；两个分量不能同时转为同一非负势差。用完整环域的两个独立相位作同一个标量最小化解，会丢掉任务保留的相位信息。 |
| 取 $\lvert z\rvert$ | Kato 至多给带额外缺陷的单侧微分不等式，不保持 (1) 的两个实际复表面源及完整相位。它没有支付对**同一固定** $\mu,\rho$ 的障碍问题。 |
| 取 $\lvert z\rvert^2=\lvert w\rvert^2\mathbf1_A$，使两壁 normal 都为零 | 这步确实改善零延拓的边界正则性，但环域中 $L\lvert w\rvert^2=2\lvert\nabla w\rvert^2-k^2\lvert w\rvert^2$。右端是依赖未知场的可变体密度，没有得到普通 quadrature 的固定 $1$、固定正背景或候选间可比较的源。把它定义成新权重只是另一种表示。 |
| 取 $g=\lvert q_D\rvert$，套用表面 Bernoulli 律 | $g$ 变为事后选取的未知数据，丢掉实际复法向相位；两个域的 $g$ 没有 Prop. 5.1 所需顺序。还未证明实际场为任何该泛函的最小化解。 |
| 用 GS Remark 3.1 处理正负部分 | 该步骤支付的是实 $L^\infty$ 体密度；负壁测度不是允许的有界体背景。即便另有扩展，复序与实际最小化解识别仍未支付。 |
| 用 $p\ne0$ 套 non-scattering 结果的除法 | 可在适当 collar 支付局部分母不消失；得到的量是可选穿透对比度。原题没有体对比度参数，实际 $q_D$ 仍由全外域声软问题固定。 |

单个 $V_D$ 的 $J_0$ 正则部分也不能随意删除：只有上述**两源差**的紧支撑恒等式支付任意基本解替换。逐件改用实核后宣称内势仍为 $p$，没有这样的依据。

## 5. 正面转移、连通性的真实作用及历史反检验

本次保留三项明确收获。GS 给出了一个真实而可定位的支持选择装置：最大可行势、测度顺序、正集谱界和等号识别。KSS 给出了含表面项的实变分泛函与完整 min/max 比较，防止误把表面源的存在本身当作唯一性机制。KLSS 明确分开“存在某个内部源的表示”与“用变分选出该源的域”。这三项说明以后若有新的物理输入，应具体检验哪一个假设，而不只写“inverse potential 可能有用”。

**本次真正使用原连通性的位置**是：单 Jordan 壁和严格嵌套给连通完整环域；这使第一本征值简单，从而得到适用性冲突 (3)。完整边界承载全部源，则保证 (1) 中没有遗漏第三个远源或共同材料分量。文献的实序比较并不从单 Jordan 拓扑推出实际密度的符号、顺序或最小化性质；不能把未用到的连通性装饰成刚性原因。对非嵌套情形，本件没有删除隐藏共同流体，也没有提出未经证明的归约。

维数核对：三篇本身均涵盖 $n=2$，无需把三维结论换名迁入。二维真实核为 $-Y_0/4+iJ_0/4$，GS 的实核为 $-Y_0/4$；表面测度为弧长，层势法向迹可按原 $H^{-1/2}$ 空间理解。若调用 KSS 的散射远场记号，其二维前因子是 $c_k=e^{i\pi/4}/\sqrt{8\pi k}$，本项目极限规范为 $F^{(2)}=c_k u^\infty$。本报告只用势和零外场身份，没有借用其能量常数。

| 已有正面基线 | 本次如何实际使用、为何没有重复 |
|---|---|
| R001 完整比较域／全核、实际导数辐射 Gram | 保留完整 $A$、两壁和全部实核；Gram 的正性未被冒充正源测度或变分最小性。 |
| R002 完整解析势及非零 incoming 类 | 内势 $p$ 和正则核项都保留。不能用一次取实部、换核或自由局部势替换原源。 |
| R012 成功的单色全核点极测试、单位源矩 $1$ | 不重做点极构造／极化。对所有齐次测试的相同源矩，仍不等于 GS 对次调和测试的序不等式。既有两壁／体项补偿不因命名为 quadrature 消失。 |
| R013 有限实际纤维与合法外零环 | 未将 GS 的“最小正集”嫁接到原实际有限纤维；包含极小成员不因此变成共同最小成员或唯一成员。 |
| C093–C095 一般局部输入逆、实际同平面波照射与完整反馈、联合度数 | 按高可信原审查范围作方法反检验：局部可解、实际远场加载与完整补偿能够并存，因此自由 quadrature 输入、局部非零分母、局部解析势都不足以排除两支持。没有导入三维物理例到二维，没有造材料、管道、donor 或新照射。 |

上述历史范围来自本项目已有接口账本，不声称本轮重读所有祖先证明。`d485c004149d13c6` 的多波原子例没有作为单平面波事实使用；R014 证书、此前 317 行 plane-annihilator 审读及完整 Calderón 源刻画均未重跑。

## 6. 停止的接口与 probe 决定

真正缺少的箭头可以定位为：

\[
\boxed{\text{同一原 }p\text{ 的两完整实际层势及其紧支撑差}}
\quad\Longrightarrow\quad
\boxed{\text{一个保留完整复源、同时有独立支持选择力的比较／最小化原则}}.
\]

所读论文的右端都有实际数学内容，但原左端没有给出其非负实缺陷、固定有序数据、最小化性质或允许的谱条件；最直接的候选还分别遇到内材料零区、源位于正集边界以及 (3)。这个箭头不能以“证明该实际源是最小的”重新包装成工人任务，因为这仍是未附新机制的原支持刚性问题。

**worker-ready bounded probes：0。** 本件不建议重证等价 hybrid 恒等式、重做整体相位旋转、另证小域正性或把自由密度存在改名为源排除。值得再访的证据应是一个明确覆盖实际复壁密度的选择定理，或一个由原全壁响应独立导出的实序／变分结构，且说明它怎样避开上述零区与高谱障碍。主控保留路线和分配判断；本件到此结束。

## 7. 阅读、版本和保全账本

### 保存的原始文献

| 本地文件（均为本轮新文件） | 实际读取范围与版本 |
|---|---|
| [KLSS PDF](../papers/kow-larson-salo-shahgholian-2023-quadrature.pdf)；[提取文本](../papers/kow-larson-salo-shahgholian-2023-quadrature.txt) | 正式论文、机构封面注明 Potential Analysis 60 (2024), 387–424；arXiv 最新列 v2（2022-11-20）。读 Definition 1.1、Theorem 1.2、Proposition 2.1 及其证明／Runge 接口、Corollary 1.9 的散射条件，§4.1、Lemma 4.2、Proposition 4.3、Lemma 4.5 及完整变分证明，Lemma 5.3 及证明。未把 cusp 构造或 §7 全部存在证明称为已读。SHA256 `3b744e68daa1c722dd48e19de4e9861fe21a9b19f632573f40f03ea5462df9e4`。 |
| [GS PDF](../papers/gardiner-sjodin-2025-partial-balayage.pdf)；[提取文本](../papers/gardiner-sjodin-2025-partial-balayage.txt) | 正式版接受于 2025-04-27；arXiv 页面只列 v1（2024-04-08），本件定理号取正式版。读 §1、Lemma 2.4/2.5、Proposition 2.8 的证明，§3 至 Lemma 3.11／Remark 3.12（含结构、比较和谱界完整证明），§4 Theorem 4.3／Proposition 4.4 及其后唯一性说明；对 Proposition 2.2 只读所需 MVT 及开头。没有读取全部球面显式计算或全套演化证明。SHA256 `c6a9c90f120c1889af419fcf7a73cb4ba1b4c5f3dae3d1059411d655e1b83400`。 |
| [KSS PDF](../papers/kow-salo-shahgholian-2024-minimization.pdf)；[提取文本](../papers/kow-salo-shahgholian-2024-minimization.txt) | EMS 正式在线版 ©2024，57 页；arXiv 最新 v2（2023-09-21），不混用页码。读 §§1–2 至 Theorem 2.4 的完整证明和表面源解释；Lemma 3.1／Proposition 3.6 与其周边；§5 比较和极值选择证明；Proposition 6.2/6.3、Lemma 7.1；Appendix D 的 D.1 声明、Cauchy–Kowalevski／水平面／内部测度主体证明及 D.2 的声明。未将 Appendix B 的完整正则性证明、Theorem 7.6 全链或 Appendix E 计作已读。SHA256 `8e5d242fd5bfcb7633e040d364467f864b8093d92608f8d8a72b62ccbe9b3911`。 |

网页版 PDF 截图工具三次返回 cache miss；改用已下载 PDF 渲染读取，图片保存在 [quadrature-readback](../papers/quadrature-readback/)。核对了 GS PDF 第15页的 Theorem 3.10／Lemma 3.11、KSS 第16页 Proposition 5.1、第18页 Proposition 5.4，以及 GS 第21页的旁注。文本提取里的 `L1`／丢失负号均按图片及原公式识别为 $L^\infty$、$-\infty$ 等，未据乱码给出假设。

### 原文中的两处有限保留意见

1. **KSS Proposition 5.4 的严格单调措辞不能原样用于零解区间。** 同文 Remark 3.8 已指出 $f\le0$ 时唯一最小化解为零；此时其 $m(\lambda),M(\lambda)$ 都为零，不能“严格递增”。Lemma 5.3 明确以非平凡旧最小化解为前件。图片确认该严格措辞确在正式版；作者公开 PDF 的网页文本也仍如此。本件没有使用该严格措辞，亦未据此裁决全部泛型唯一性结论。即使修正，排除一个可数例外集也不能支付本项目任意预先固定 $k$。
2. **GS §4 末的 null-ball 旁注有与本身 MVT 不一致的印刷表达，未采用。** 它以先前 $R_k=j_{(n-2)/2,1}/k$ 写均匀球势在球外为零；但该文 (5)、Proposition 2.2 的球平均系数涉及 $J_{n/2}(kR)$。二维取其 $R_k=j_{0,1}/k$ 时 $J_1(j_{0,1})\ne0$，故不能按旁注的印刷半径推得球外零。图片确认非文本解析错误。本件的结论只使用已读 Theorem 3.10／Lemma 3.11 的机制，不使用这段例子，也没有开展物理反例构造。

以上是公开原文的局部适用性／版本读账，未提交为事实或另开审稿任务。对三题名作 corrigendum／erratum／correction 检索未找到另行勘误；这只是本次检索结果，不是不存在勘误的认证。

### 既有材料与检索边界

固定 PROBLEM 的数学陈述和当前 GUIDANCE 已全文读；OPERATOR 的当前授权、语言和时区偏好已读，长旧阶段材料未计作全文阅读。先在 SURVEY 与本地／项目 notes 中定向查找 `quadrature`、`inverse potential`、`non-radiating`、`prescribed interior`、`free boundary`，确认已有 Schwarz-double、KN/KNS 与 positive-supersolution 审读不包含本件的 GS／hybrid 能量机制。

四份指定历史地图：`planar_positive_history_coverage.md` 的总表及 R001/R002/R012/R013 条目；`history_r017_interfaces.md` 的 L1–L3、L8、完整源接口及限制；`two_color_joint_source_pairing_audit.md` 的 §§6.3–8；`c093_c095_positive_interfaces.md` 全文。初次合并工具输出发生截断，C093–C095 单独全文补读，其余按上述实际显示段落使用，不宣称所有长地图全文再审。

共享记忆只作搜索，命中本任务登记及既有范围警示；没有写入。两次 Matlas 查询返回相邻但不承重的定理，未据此断言文献缺失。公共检索使用 Helmholtz quadrature／partial balayage／inverse potential／non-radiating support／prescribed interior potential／free-boundary comparison 的不同组合，并检查最新 arXiv 与正式来源。其他 characteristic-volume-source、角点重建、最小能量源、全输入 potential-scattering 搜索结果只作为范围线索，未读取其完整证明，未在本件调用其定理。

本次只新增这份报告、三篇公开 PDF／对应一次提取文本及四张原文页图。没有覆盖任何已完成报告；没有 GM／fact 修改、数学计算、角色／worker 分配、Goal／模型／账户变化或向外发送消息。
