**单坐标逃逸端的两条实际源方程：紧外域渐近与系数审计**

sub1，2026-10-21 UTC／2026-10-22 北京时间。有界架构建议，**AUTHOR / UNVERIFIED，不是事实**。固定目标、当前指导、原实际完整 Jordan 源、所选不可约分支及其规范提升均保留。

**结论：本轮没有得到这类端的排除，也没有得到原测度的定量源能量界。** 两条方程确实给出一个明确的 Jacobian 检验；但单坐标渐近的系数是仍含大参数的全壁变换，不是 native45 的固定角函数。对真实完整壁，人工切口的所有分部积分端点项精确抵消，不能取其中一个端点制造非零主系数。这项消去不证明实际变换为零，也不证明不存在更强的实际源定理；它定位了直接推广45时缺的承重输入。

**保留的对象与本轮的准确区间。**

沿用 `45afb76ace565c1e` 的完整定义：固定 $k>0,d=(\cos\alpha,\sin\alpha)$，
\[
\lambda=\frac{ik}{2}e^{-i\alpha},\quad \eta=\frac{ik}{2}e^{i\alpha},\quad
p=e^{\lambda z+\eta w},\quad q=\partial_{\nu_D}U_D\big|_\Gamma.
\]
所有积分都是固定实际 $q$ 或 $\bar q$ 对完整 $\Gamma=\partial D$ 的 $ds_a$ 积分。$G=\mathbb C\setminus\overline D$、$G^*=\{\bar z:z\in G\}$；$S$、$R$、原覆盖 $\pi$ 不重选，且
\[
e^R=(z-a_0)(w-\bar a_0),\qquad p=Q^+,\qquad p^{-1}=Q^-,
\tag{1}
\]
\[
Q^+=\int_\Gamma\left[E(t_a)-\frac{J(t_a)}{4\pi}(R+l_a+l_a^*)\right]q\,ds,
\quad
Q^-=\int_\Gamma\left[E^c(t_a)-\frac{J(t_a)}{4\pi}(R+l_a+l_a^*)\right]\bar q\,ds,
\quad t_a=(z-a)(w-\bar a).
\]
$J,E,E^c,l_a,l_a^*$ 精确取上述原生事实的定义，$E^c=E-iJ/2$。这里不把 $Q^-$ 当作同一个非物理点处 $\overline{Q^+}$；物理反射还交换两个坐标，因而没有可用的模平方正性。

首先研究 $z\in K\Subset G$、$|w|\to\infty$。在覆盖 $K$ 的小单连通图 $U\Subset G$ 上取 $\ell_0=\log(z-a_0)$，在大的 $w$ 扇区上写 $w=\bar a_0+\tau^2$。同一规范提升上的整数由
\[
R=\ell_0(z)+2\operatorname{Log}\tau+2\pi i n
\tag{2}
\]
确定；$n$ 在一个连通提升图上固定，不能重设成零。以下微分均保持这个整数固定，并对右端的 $z,w$ 全部微分，**不是保持 $R$ 固定**。若一条继续路径反复离开这些图，其局部整数不因此有统一界。只在固定图／扇区内继续的部分可用固定 $n$；下述系数困难即使固定 $n$ 也存在。

“端”在本件不暗含有限层、proper 坐标投影、亚纯 puncture 或整条参数外圆盘。单条逃逸路径或一串访问紧 $K$ 的点均不提供这些性质；不从外在有限阶重做此前已失败的端紧化推论。

**45的成功机制在这里具体失去什么。**

已完整读取45的陈述，并定向读其证明 §§2–4。它在 $z=a_0+rv,w=\bar a_0+r/v$、$v$ 属于 $\mathbb C^*$ 的固定紧集时，将每个核写成同一个 $e^{\pm ikr}$ 乘以固定全纯角函数，加有导数控制的 $O(1/r)$。角函数不恒零后，其异常方向在 $\mathbb C^*$ 中离散；实际奇异锥另给 $1+|n|\le |r|^{1/4}$。在共同根上，入射行的 $r h_d'(v)$ 项给非零 Jacobian，排除非恒定曲线。

本区间则有
\[
r=\tau e^{\ell_0/2},\qquad v=e^{\ell_0/2}/\tau\longrightarrow0.
\]
45的 $v$ 紧集条件失效。尤其 $(a-a_0)/(rv)=(a-a_0)/(z-a_0)$ 不趋零，故其 $\xi_a=r-b_a(v)+O(1/r)$ 不是本区间的统一展开。即使 $K$ 在一个包围源的圆外，这个比值小但固定，高阶项仍乘同一大参数，不能只保留有限多极。

`f783607d295976c1` 的完整陈述已重新获取：同一实际 $q$ 的标定非零 sheet 上存在精确乘积根，却同时不满足两条独立入射等式。这个正面诊断继续有效；下面只用 $F=Q^+Q^--1$ 与一条原入射行的**联立**系统，不把乘积根认作 $S$ 上的点。

**可合法提取的核渐近，和不能顺带提取的源系数。**

定义与源点连续、沿完整壁周期的
\[
\sigma_a(z)=\exp\bigl((\ell_0(z)+l_a(z))/2\bigr),\quad \sigma_a^2=z-a,
\]
\[
\xi_a=\tau\sigma_a(z)\exp\bigl(l_a^*(\bar a_0+\tau^2)/2\bigr)
=\tau\sigma_a(z)-\frac{(\bar a-\bar a_0)\sigma_a(z)}{2\tau}+O_K(|\tau|^{-3}).
\tag{3}
\]
在 $K\Subset G$ 上 $|\sigma_a|$ 有正下界，展开及其固定阶场变量导数是紧集统一的。这里无需将 $q$ 对源变量解析延拓。

为把 Hankel 两个指数分别写下，先取满足**全源相容扇区条件**的图：所指定 $\log\xi_a$ 的辐角对全部 $a\in\Gamma$ 位于一个有余量的双 Hankel 渐近扇区，例如 $|\arg\xi_a|<2\pi/3-\epsilon$。这个附加条件不是任意非凸 $G$ 中的 $K$ 自动具有的性质。若必须分源弧使用连接公式，应逐弧保留实际 Hankel 单值化系数并在重拼时保留全部端点；不能统一换主值。以下已经在这一有利子区间显示缺口。

在该相容图上，令 $P_n=Q^+,M_n=Q^-$。精确核仍为
\[
P_n=\frac i4\int_\Gamma[(1-n)H_0^{(1)}(k\xi_a)-nH_0^{(2)}(k\xi_a)]q\,ds,
\]
\[
M_n=-\frac i4\int_\Gamma[nH_0^{(1)}(k\xi_a)+(1+n)H_0^{(2)}(k\xi_a)]\bar q\,ds.
\tag{4}
\]
这是 $R+l_a+l_a^*=2\log\xi_a+2\pi i n$ 与精确 Bessel 对数级数的代入；两核共同的 $-inJ/2$ 项没有消失。

设 $c=e^{i\pi/4}/\sqrt{8\pi k}$，以及
\[
T_\pm[f](z,\tau)=\int_\Gamma\sigma_a(z)^{-1/2}
             e^{\pm ik\tau\sigma_a(z)}f(a)\,ds_a.
\]
Nemes 的核余项定理在本处只支付
\[
\begin{aligned}
P_n&=\tau^{-1/2}\{(1-n)cT_+[q]+n\bar cT_-[q]\}+\mathcal E_+,\\
M_n&=\tau^{-1/2}\{-ncT_+[\bar q]+(1+n)\bar cT_-[\bar q]\}+\mathcal E_-.
\end{aligned}\tag{5}
\]
若
\[
\mathcal A_K(z,\tau)=\int_\Gamma |q(a)|
 \bigl(|e^{ik\tau\sigma_a(z)}|+|e^{-ik\tau\sigma_a(z)}|\bigr)\,ds_a,
\]
则在稍大的相容图有 $|\mathcal E_\pm|\le C_K(1+|n|)|\tau|^{-3/2}\mathcal A_K$。对确切归一化核余项微分，也有相应的绝对导数界：$z$ 导数可损失一个 $|\tau|$，$w$ 导数多一个 $|\tau|^{-1}$；这些都不是相对于 $P_n,M_n$ 或 $T_\pm$ 的界。所用原始输入为 [Nemes，1606.07961v2，Thm 1.5、Appendix A、B.1/B.4](https://arxiv.org/abs/1606.07961v2)。

$T_\pm$ 对 $(z,\tau)\in U\times\mathbb C$ 全纯，但**仍是大参数变换**。核的相对 $O(1/\tau)$ 误差积分后只给上述绝对误差；若复源积分抵消，不能除以它而保留同一误差。$T_\pm$ 即使不恒零，也不能给一个与 $\tau$ 无关、在 $K$ 中离散的异常集。固定参数的零点结论不控制随参数移动、聚集或成曲线的零点。

连 $n=0$ 时的乘积也不能继承 joint-large 的 $O(1/r)$ 排除：现在其中含有
\[
\iint_{\Gamma^2}\sigma_a^{-1/2}\sigma_b^{-1/2}
 e^{ik\tau(\sigma_a-\sigma_b)}q(a)\overline{q(b)}\,ds_a ds_b.
\tag{6}
\]
源点间相位差一般是 $O(|\tau|)$，不是 joint-large 时的 $O(1)$；它在本非物理点也不是正核。不能把这一全源双积分界成常数，或只取 $a=b$ 项。

**全壁的确切端点消去：这次新增的系数审计。**

取正向弧长参数 $a=\gamma(s)$，周期 $L$。因 $z\in G$，$\Gamma$ 对 $z$ 的绕数为零；上述 $\sigma_{\gamma(s)}$ 和它的对数均在源参数上周期。对每个符号置
\[
\phi_\pm(s,z)=\pm ik\sigma_{\gamma(s)}(z),\quad
f(s,z)=\sigma_{\gamma(s)}(z)^{-1/2}q(\gamma(s)),\quad
\partial_s\sigma=-\frac{\gamma'(s)}{2\sigma}\ne0.
\]
故完整实际变换满足下列精确的分部积分恒等式：
\[
T_\pm[q]=\frac1\tau\left[e^{\tau\phi_\pm}
 \frac{f}{\partial_s\phi_\pm}\right]_0^L
 -\frac1\tau\int_0^L e^{\tau\phi_\pm}
      \partial_s\left(\frac f{\partial_s\phi_\pm}\right)ds
=-\frac1\tau\int_0^L e^{\tau\phi_\pm}\mathcal L_\pm f\,ds.
\tag{7}
\]
其中 $\mathcal L_\pm f=\partial_s(f/\partial_s\phi_\pm)$。周期性在每次迭代都保留，所以对每个固定整数 $N\ge1$，
\[
T_\pm[q]=(-\tau)^{-N}\int_0^L e^{\tau\phi_\pm}\mathcal L_\pm^Nf\,ds.
\tag{8}
\]
对 $\bar q$ 同样成立。这使用真实 $q$ 的光滑性、全壁闭合和外域绕数；没有自由密度、有限多极或泛型非零前提。对核展开中每一阶光滑周期振幅同样可以这样检查。若先切成多段，各人工端点的同阶项成对抵消。

(8) **不是 $T_\pm=0$ 的证明**。它给 $C_{N,K}|\tau|^{-N}\exp(|\tau|h_\pm)$ 一类上界，其中 $h_\pm(z,\theta)=\max_s\Re(e^{i\theta}\phi_\pm(s,z))$、$\theta=\arg\tau$；$C^\infty$ 假设没有给 $C_{N,K}$ 随 $N$ 的解析型控制，亦没有给积分下界。因此不能选 $N\asymp|\tau|$ 来凭空取得指数改进。源相位的完整复导数从不为零，模长最大点并非复相位的驻点；只看模长并使用 $q(b)\ne0$，仍不能指定一个必存的 Laplace 主项。

本件专门核对的端点定理是 [Nemes，*An extension of Laplace's method*，1802.03962v2，Conditions 1.1、Thm 1.1](https://arxiv.org/abs/1802.03962v2)，取其 $r=0$、局部非驻端点 $\mu=1$ 的情形。它需解析振幅／相位、真实端点展开以及向其余路径的统一实部间隔。证明通过局部相位逆变换、合法变形和尾积分间隔获得系数。完整闭合源路径没有这个端点／间隔：回到切口时相位也回到原值。分弧应用并不能免除(7)的端点抵消；仅有光滑实际源时也没有其所需的源变量解析性。该论文没有提供本题实际系数非零的定理。

**两条行究竟需要哪个非零系数。**

在某个共同根 $P_n=p,M_n=p^{-1}$ 上，两因子非零。写
\[
a_j=\frac{\partial_jP_n}{P_n},\quad b_j=\frac{\partial_jM_n}{M_n},\quad j=z,w,
\qquad F=P_nM_n-1,\quad G=P_n-p.
\]
直接代数给
\[
\frac{\det\partial(F,G)/\partial(z,w)}{P_n}
=-\eta(a_z+b_z)+\lambda(a_w+b_w)+b_za_w-b_wa_z.
\tag{9}
\]
它等价使用两条独立方程；$F=0,G=0$ 推出 $M_n=p^{-1}$。若非零，则同45的局部逆函数论证，原 $S$ 的非恒定公共曲线不能经过此点，包括坐标映射的分歧点。

一个具体而**未支付**的渐近输入会是：在所需图上，完整实际行有带一阶导数控制的单主项
\[
P_n=\tau^{-m_+}c_+(z)e^{\tau\varphi_+(z)}(1+O(1/\tau)),\quad
M_n=\tau^{-m_-}c_-(z)e^{\tau\varphi_-(z)}(1+O(1/\tau)),
\tag{10}
\]
其中 $c_\pm$ 不为零，并且 $\varphi_+'+\varphi_-'
\not\equiv0$。在这些系数及该导数和的零点以外，(9)会给
\[
\frac{\det d(F,G)}{P_n}
=-\eta\tau(\varphi_+'+\varphi_-')+O(1),
\tag{11}
\]
从而得到真正的端区排除。这里 $\partial_w=(2\tau)^{-1}\partial_\tau$；两个源行的 $w$ 对数导数是 $O(1/\tau)$，而原单位平面的 $w$ 对数导数为固定非零 $\eta$。

本轮没有为实际 $q,\bar q$ 建立(10)，也没有建立其相位导数和非零。若两源主相位恰好互反，这个最高阶 Jacobian 项会消去；必须保留下一完整项，不能从两个非零振幅推出(11)。这只是对所需输入的代数检验，**不是声称实际两行已经有这些相位或发生这种消去**。现有可证的精确消去是(7)–(8)的全壁端点项。

比(10)更弱的足够输入是，在实际共同根上同时控制 $a_z,b_z=O(|\tau|)$、$a_w,b_w=O(|\tau|^{-1})$，并有 $|a_z+b_z|\ge c|\tau|$。已付绝对增长界不提供这些对数导数或下界。$|P_nM_n|=1$ 也不禁止其中一行极小、另一行极大。因而不能把(9)本身称为一项新的横截性结论。

**实际源类与解析延拓的可用范围。**

R002 的已审高可信基线保持原样：$A_q^{in}=P_+^o+H_q^o$，$H_q^o\in\mathcal H$；$\mathcal H$ 为具有指定阶乘 Fourier 衰减角密度的整 Helmholtz 波类。$[P_+^o]\ne0$，中心／相容源分支不改变它，且 $\sum_jt_jP_+^{o_j}\in\mathcal H$ 当且仅当 $\sum_jt_j=0$。正负半类与共轭入射都按原文区分。

这个非零类是**整场的全角分布类**，不是某一 $T_\pm(z,\tau)$ 的扇区下界。当前同数据分支差的总系数恰为零，不能借中心变换或两个已知差式留下一个原本没有的入射原子。局部共同零曲线上的关系也不是整个 $\mathbb C^2$ 上的波恒等式，不能直接拿去模掉 $\mathcal H$。要调用 R002 的矛盾消费者，仍需一个合法的内外分支延拓关系且总入射系数不抵消；本轮未产生它。

已经可用的解析性有三个不同层次：

- $T_\pm$ 对场参数 $z,\tau$ 的全纯性，以及 $J,E$ 的整性；其参数导数可在 $U\Subset G$ 上合法计算，完全不需要 $q$ 对源参数解析。
- R002 **内侧分裂场的整延拓及其角密度的解析性**。这是由实际 $S_\Gamma q=p$ 和 cross-extension 得到的；没有声称原 $q\circ\gamma$ 在复源参数上可延拓。
- 实际 $U_D,s_D$ 在真实开外域中的局部实解析性。对其中的解析人工包围曲线，实际 Cauchy 数据可用于完整 Green 表示，但必须保留单层、双层及原散射场。这些数据由同一实际解决定，不是新增测量或可选源；这样的重表示不等于原壁 $q$ 的跨壁解析延拓，也未定位全局复源奇点或支付非零渐近系数。

固定目标的源壁只为 $C^\infty$；没有已付的全壁解析参数化、$q$ 的统一复邻域、可达鞍点／奇点或合法的全局陡降变形。即使额外取得某解析源弧上的局部延拓，也需支付走到决定主项的复点的继续、全部回路与其余源贡献。所选物理**外**壁芽位于内障碍真外域中的解析性，不能替换为内源壁的这项信息。本件不先行采用 sub2 尚在研究的角点解析性结论。

**第二个区间：紧区失效并逼近源壁。**

若 $z\to b\in\Gamma$ 且 $|w|\to\infty$，令 $\delta=\operatorname{dist}(z,\Gamma)$。靠近最近源点时 $|k\xi_a|$ 的尺度为 $k\sqrt{|w|\delta}$。当 $|w|\delta=O(1)$，大 Hankel 参数近似在该源段直接失效；即使 $|w|\delta\to\infty$，$\sigma_a^{-1}$ 和场导数常数也随 $\delta\downarrow0$ 发散，前面的固定 $K$ 估计不能原样使用。

这里已有的完整接口是 N2b 的非局部跳跃。若 $b=\gamma(t)$，取相容的实际源切口，记
\[
\mathcal A_t[q](z,w)=\int_t^LJ((z-\gamma(s))(w-\overline{\gamma(s)}))q(s)\,ds.
\]
则保留所到 sheet 的完整壁周期后，局部相容标签上的公式为
\[
U^{ee}(b,w)=U^{ie}(b,w)-\frac i2\mathcal A_t[q](b,w),
\quad
U^{\#;ee}(b,w)=U^{\#;ie}(b,w)-\frac i2\mathcal A_t[\bar q](b,w).
\tag{12}
\]
对应 $z$ 导数跳跃为
\[
U_z^{ee}-U_z^{ie}
=\frac{iq(t)}{2\gamma'(t)}-\frac i2\int_t^L\partial_zJ(t_s)q(s)\,ds,
\tag{13}
\]
反射行同样保留 $\bar q$。局部 $q(t)$ 项旁边是整个剩余源弧，不是误差项。未知的混合域场 $U^{ie}$ 也还在；$U^{ii}=0$ 不允许删除它。故不能用局部密度非零、角点或边界层近似直接宣布两行不相容。贴壁与大参数的联合分析若要继续，首先须统一控制这些完整项。

这一限制与 C093–C095 的原**三维**正面机制一致：实际全局照射和完整反馈能够补偿局部输入，因而普适排除必须说明完整单 Jordan 源在哪里使补偿不可能。该三维基线不是平面事实，本件不作维数移植或物理构造。

**已付箭头、未付箭头与真实消费者。**

| 项目 | 本轮地位 | 下游作用／首未付箭头 |
|---|---|---|
| 45消除两坐标对数奇异损失 | 原生已验，完整陈述已核；本轮不重证 | 不提供本区间的 $v\to0$ 系数或 $n$ 界。正 Mixed 应用留给 max3。 |
| 0e9的全单坐标有界片 majorant、原 $E_B$ 人工出口项 | 原生已验；本轮读完整陈述及源界证明 | $|\Re(\eta w)|\le C_K\sqrt{|w|}+O(\log|w|)+\log(1+|R|)$；保留真实 $R$。固定 sheet 时得到渐近窄方向区，仍不是曲线排除。 |
| 本件(3)–(8) | 作者层面的紧外域核展开及全壁端点核对 | 可阻止错误提取非零端点系数；没有实际积分下界。 |
| 本件(9)–(11) | 精确代数检验及显式条件性机制 | 若实际带导数主项和非零相位导数和被支付，才排除对应共同曲线区。当前未付。 |
| 原测度定量源能量 | max3 GM `5ccb4de09b14094b` 的未验消费者表述 | 本件没有控制其 $V_w-RH_w/(4\pi)-H/[4\pi(w-\bar a_0)]$ 及反射行的完整导数比，也没有原 $E_B$ 可积尾率。 |
| R002入射源类 | 完整历史审查的高可信基线 | 没有新的不抵消分支关系；本件不替代其缺口。 |
| 贴壁双源关系、C010 | 全部混合域、全壁周期及弧项保留 | 全源相关性／补偿仍未解决。 |

即使将来排除了每个固定 $K\Subset G$ 中的永久单坐标逃逸端，也还须处理 $z$ 逼壁、离开又回返及原覆盖的人工出口事件，才能得到原 $E_B$ 或半阶矩。R008 的两个坐标都有限时的 $|R|$ 界没有在这里使用。

**本轮不提出新的 worker probe。** 已辨认的实际内容是全壁端点消去与(9)的精确承重项；尚未找到能从实际完整 $q,\bar q$ 支付该项的正面机制。把(10)、非零对数导数和或“求一个系数下界”直接重写为任务，会把缺口冒充方法。可再访的具体新输入是：实际源的合法复延拓／奇点结构导出带导数的完整系数渐近，或一个新的不抵消源类关系；届时(9)给出明确消费者。没有构造实际源反例，也不声称这种机制不可能。

**来源与实际阅读账本。**

所有项目路径均以 `/home/ddd/src/Pharos/runtime/projects/sff2d-connected` 为根。

| 来源 | 本轮实际读取与证据范围 |
|---|---|
| 固定输入 | `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、`OPERATOR.md` 当前授权／语言；launch/history 的 START_HERE。用户此次 bounded task 优先，未改目标／指引。 |
| 原生45 | pinned `fact_get(45afb76ace565c1e, with_proof=true)`；完整陈述，证明 §§2–4 的实际 sheet、统一核／导数、角函数非零和 Jacobian／曲线消费者。后面的边界测度证明不作为本轮新论证。前件 ID 为 `e4c1af8963ee1d40`、`f783607d295976c1`。 |
| 原生0e9 | pinned `fact_get(0e9e4b0317bb0e20, with_proof=true)`；完整陈述及证明 §1 的全源对数与增长界。没有重做其 majorant／出口证明。 |
| 原生f783 | pinned `fact_get(f783607d295976c1, with_proof=true)`；完整陈述、核／渐近输入及证明末段的独立入射失败／范围说明；没有重做乘积根构造。 |
| 已有定向来源报告 | `source_curve_end_geometry_audit.md`、`connected_log_joint_escape_sources.md` 及 ledger 全文；`m_boundary_control_audit.md` 的对象、跳跃与源类相关段；`planar_positive_history_coverage.md` 的 R002 源类与原审查索引。未重查 Hardy 指数、有限阶端几何或自动矩蕴含。 |
| max3 能量 probe | GM `5ccb4de09b14094b` 已获取；`worker_report/max3/20261021T152656Z.md` 的结论及 §5 全源导数／缺口段重点读；不重复其整轮证明，不把作者能量关系当事实。 |
| R002原稿 | 本项目 `materials/rethlas-history-20261021/repository.git` 固定提交 `54f7103bc5fbc3c21ac86265a8fd97f708f2b705`，前缀 `research/CB2D_UNIQUENESS/rounds/`：`R002/results/lanes/X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md` §§1–7；`R002/results/math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md` 全文；`R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md` §§1–5。没有另做历史 gate。 |
| R002原独立审查 | 同提交 `R002/results/reviews/source_scope/FIRST_REPORT.md` 的对象／字节绑定、§§3–4 和 §§10–12 范围结论；中段输出截断，未谎称全篇重读。准确支持两份 source-class 原件，不把共轭变成新的出射实验。 |
| C093–C095／C010 | `c093_c095_positive_interfaces.md` 中局部输入、实际照射、完整反馈及维数表定向读取；本轮未重新读三维大稿。C010 的完整补偿按已读 M 审计和用户指定基线保留，本轮未重做其原证明。 |
| Nemes核定理 | 既有 `literature/papers/1606.07961v2.pdf/.txt`；读 Thm 1.5，证明中的(1.26)推导，Appendix A 的(A.1)–(A.2)，B.1的界／证明与B.4的连接公式证明。没有宣称独立重建全部基础积分表示。arXiv 页面核为2017-03-02 v2；定向勘误搜索未找到相关更正，不等于保证无勘误。 |
| Nemes端点定理 | 新保存 `literature/papers/1802.03962v2.pdf/.txt`，2018-06-28 v2；读 Conditions 1.1、Thm 1.1、Remarks，§2 的局部逆变换／路径变形、误差与尾积分控制（txt 120–198、230–320、435–573）。中间系数组合公式未逐项重建；只用 $r=0$ 的输入／机制核对。公开记录对应 Constr. Approx. 51 (2020), 247–272。定向勘误搜索未定位相关更正。 |
| 检索边界 | 先定向 GM 检索；`search_arxiv_theorems` 查询闭光滑复路径、非解析振幅、端点／驻相，返回的量子上同调等一般解析鞍点结果未采用。公开检索只用于两个 Nemes 原件及版本／更正；DLMF §2.4 作公式入口，未另声称读其引书。没有借搜索摘要宣布无适用定理。 |

PDF SHA256：

```text
a905ed2e7828d8d5be4005844705db93f3ed22d564ff5a64c8734f0762b5f8a2  1606.07961v2.pdf
2fef0cbee9d557bdbfbff9f5174eed998bbfcb53f42aa0a74cf3dc213386d63a  1802.03962v2.pdf
```

初次带 `project` 参数的 fact/GM 调用返回工具错误；随后省略该参数、使用本 home 已固定的 MCP 连接成功取得上述精确对象，未将错误当作事实缺失。技能只使用 `$prior-work` 的定向原始来源／假设核对部分；本次任务禁止新 actor，故没有委派。工作仅含阅读、公共资料下载／文本提取／文件哈希与本说明写入：无数学计算、fact_submit、物理构造、分配、共享记忆手改或对外发布。
