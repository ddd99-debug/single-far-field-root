# U2：SECTION 的完整同源曲面反检验

2026-10-22（香港时间），sub5；执行 [指定任务](../../tasks/helper_section_surface_countercheck_20261022.md)。

**结论（ADVICE）：所提机制成立，而且可以控制完整选定分量。** 对接受事实 **1a8e9272aeee0a0b** 的输入 \(g_\epsilon=q_0+\epsilon p\)，取充分小的正实数 \(\epsilon\)，改动输入后的实际同源分量的正规化为
\[
 A_Q=\{Q<|t|<Q^{-1}\},\qquad
 (z,w)=\bigl(\Phi(t),\Phi^*(1/t)\bigr).
\]
两坐标及规范对数在整个分量上有界，全部坐标幂矩、所需 Green 加权投影面积及 \(e^{R/4}\) 的完整像面积有限；其真实基点通用覆盖却满足
\[
 \mu(\mathrm{Mixed}_z)=\mu(\mathrm{Mixed}_w)=\tfrac12,
 \qquad \mu(\mathrm{Corner})=0.
\]
关键不只是局部参数化：下面证明该像在**同一实际内障碍的乘积外域**内是闭的嵌入解析曲线，因而是携带外壁芽的完整约化不可约分量。也单独核对实际 \(H\not\equiv0\)、非零行列式、商的可去点和所有源项。

**上述新推导全部未经 verifier 接受，不是 fact 或 predecessor。** 1a8e 本身按已接受的完整陈述使用，没有重审 SECTION 证明。这里反检验的是“矩／面积有限＋光滑连通双壁＋非零单原子商类便消灭 Mixed”的过宽消费者；不是原题反例，不否定原半矩，不反驳 native62/45，不判定一般 M 不可能。

## 1. 已付输入、改动前件及记号

先用 1a8e 的归一化坐标 \(k=1,d=e_1\)。其 \(a,b,q=a/b,\ell=-\log q,\zeta=u+iv\)，\(u=v=1/10\)，以及有限控制表均保持接受陈述。这里 \(q_0\) 始终指基底**入射场**，不与法向密度混用。

平面 \(p\in X_L\)：在接受陈述的阶乘归一化基中，其系数绝对值为 \(1/(2^{|n|}|n|!)\)。故对充分小的 \(\epsilon>0\)，SECTION 给
\[
 \widetilde f_\epsilon=q_0+\epsilon p+\sum_\psi c_{\epsilon,\psi}Q_\psi,
 \qquad \widetilde U_\epsilon=\widetilde f_\epsilon+s_\epsilon,
 \tag{1}
\]
以及 \(\Gamma=\Phi(Q\mathbb T),\Sigma=\Phi(\mathbb T)\)，内域 \(D,\Omega\)。两壁完整解析、严格嵌套、正分离，两个材料及完整外域都连通。\(s_\epsilon\) 是完整内壁的实际出射解，且 (1) 在两条整壁为零。

除以 \(\epsilon\)，令
\[
 f=p+h_\epsilon,\quad
 h_\epsilon=\epsilon^{-1}\Bigl(q_0+\sum_\psi c_{\epsilon,\psi}Q_\psi\Bigr),\quad
 U=f+s,\quad s=\epsilon^{-1}s_\epsilon,\quad
 j=\partial_{\nu_D}U.
 \tag{2}
\]
所有控制都没有零角模态，而 \(q_0\) 的零模态系数为 \(-ie^{i\chi}H_0(a)\ne0\)，所以 \(h_\epsilon\ne0\)。它是有限正则 Fourier–Bessel 场；其 incoming Hankel 部分不为零。因此 \(s\) 出射，**\(U-p=h_\epsilon+s\) 不出射**。另一壁的实际出射解就是 \(s|_{G_\Omega}\)，故改动输入 \(f\) 的完整远场确实相同。

有限正则角密度属于历史 R002 的 \(\mathcal H\)，故原方向的原子仍恰为一、两半非零商类保留。这不把入射恢复成 \(p\)。缩放 (1) 只把源函数 \(H,V\) 同乘 \(\epsilon^{-1}\)，行列式同乘 \(\epsilon^{-2}\)，不改变其零集、分量或规范商。

下文 \(G=\mathbb C\setminus\overline D\)，\(G^*=\{\bar z:z\in G\}\)。取锚点 \(a_0=0\in D\)，再取固定小 \(\rho>0\) 使 \(\overline{B(0,\rho)}\subset D\)。这一选择由下面的小扰动界保证。反射记号是
\[
 \Phi^*(t)=\overline{\Phi(\bar t)},\qquad
 f^\#(z,w)=\overline{f(\bar w,\bar z)}=p^{-1}+h_\epsilon^\#.
 \tag{3}
\]
第二式是物理共轭的解析延拓，绝不能替换成 \(f^{-1}\)。

## 2. 宽 Laurent 域给完整环域的嵌入及精确端面

接受陈述给 \(H_\infty=\ell+7/2\)、
\(|\log(Q/q)|\le1/4\) 及 \(\|\Phi-bt\|_{16,H_\infty}=O(\epsilon)\)。固定
\[
 K=\{e^{-(\ell+1)}\le |t|\le e^{\ell+1}\}.
\]
它在接受的全纯域内部，并包含 \(\overline{A_Q}\) 及统一正宽 collar。

写 \(e(t)=\Phi(t)-bt\)。在 \(K\) 上，\(\sup|e'|\le e^{\ell+1}\|e\|_{1,H_\infty}\)。任意两点可先沿较小半径的短圆弧、再径向连接，路径长度至多 \((1+\pi/2)|t_1-t_2|\)。因此缩小 \(\epsilon\) 后
\[
 |\Phi(t_1)-\Phi(t_2)|\ge \tfrac b2|t_1-t_2|,
 \qquad \Phi'(t)\ne0\quad(t\in K).
 \tag{4}
\]
同样适用于 \(\Phi^*\)。这付清了整个闭环域的单叶性，不是从两条实圆嵌入偷推复域单叶。

令
\[
 n(t)=(z(t),w(t))=(\Phi(t),\Phi^*(1/t)).                 \tag{5}
\]
当 \(Q<|t|<Q^{-1}\) 时，\(\Phi(t)\) 与 \(\Gamma\) 不相交。该参数区域连通，且含 \(\Sigma\subset G\)，故它的整个像在 \(G\)。对 \(1/\bar t\) 作同样论证，得 \(w(t)\in G^*\)。两坐标各自单叶且导数不为零。

设 \(\Lambda=\Phi(Q^{-1}\mathbb T)\Subset G\)。准确端面为
\[
\begin{array}{ll}
 t=Qe^{i\theta}:&
 (z,w)=\bigl(\Phi(Qe^{i\theta}),\overline{\Phi(Q^{-1}e^{i\theta})}\bigr)
 \in\Gamma\times\Lambda^*,\\
 t=Q^{-1}e^{i\theta}:&
 (z,w)=\bigl(\Phi(Q^{-1}e^{i\theta}),\overline{\Phi(Qe^{i\theta})}\bigr)
 \in\Lambda\times\Gamma^*.
\end{array}                                                    \tag{6}
\]

所以两端都是严格 Mixed，绝无 Corner。这里的 \(\Lambda\) 不是第二物理壁 \(\Sigma\)：它是选定复化曲面的另一坐标在源面退出时的有限像。

由 (4)，\(n:A_Q\to G\times G^*\) 是嵌入。若 \(t_m\) 逃出 \(A_Q\) 的每个紧子集，可取子列趋到它的某条圆边界；(6) 使至少一个坐标到达源壁。因此 \(n(t_m)\) 不可能留在乘积外域的紧集内。**\(n\) 对乘积外域 proper。** 它的像是闭的光滑解析曲线，且连通、不可约。这一结论暂不以它已经等于源行列式分量为前提。

另外，\(\Gamma\) 是小于 \(bQ/2\) 的圆扰动，可由绕数保证原点附近一个固定闭圆盘在 \(D\) 内。存在 \(0<m<M<\infty\)，对全部充分小 \(\epsilon\) 及 \(t\in\overline{A_Q}\)，
\[
 m\le |z(t)|,|w(t)|\le M.                              \tag{7}
\]
并且 \(P(t)=z(t)w(t)\) 在 \(K\) 上一致接近 \(b^2\)。继续缩小参数使
\[
 |P-b^2|<b^2/2,\qquad
 R_A=2\log b+\operatorname{Log}(P/b^2),\qquad
 |R_A-2\log b|\le\log2.                              \tag{8}
\]
这里的 Log 是圆盘 \(|P/b^2-1|<1/2\) 上的唯一校准分支；在 \(|t|=1\) 上 \(R_A=\log|\Phi(t)|^2\)。它全纯跨过两端的参数圆，不是逐点重新选主值。

## 3. 完整真实源、非退化选择及整个分量

### 3.1 两行不删正则项，也不换共轭核

对 \(\xi\in\Gamma\)，设
\[
 l_\xi(z)=\log\frac{z-\xi}{z},\quad
 l_\xi^*(w)=\overline{l_\xi(\bar w)},\quad
 T_\xi=R_A+l_\xi(z)+l_\xi^*(w),\quad t_\xi=(z-\xi)(w-\bar\xi).
\]
两日志是外域内趋于无穷时归零的同一全局分支。\(J,E_k,E_k^c=E_k-iJ/2\) 用 native62 的完整定义。以实际密度 \(j\) 定义
\[
\begin{split}
 H&=-\int_\Gamma J(t_\xi)j(\xi)\,ds,\qquad
 H^\#=-\int_\Gamma J(t_\xi)\overline{j(\xi)}\,ds,\\
 V_f&=f-\int_\Gamma E_k(t_\xi)j\,ds
       +\frac1{4\pi}\int_\Gamma J(t_\xi)(l_\xi+l_\xi^*)j\,ds,\\
 V_f^\#&=f^\#-\int_\Gamma E_k^c(t_\xi)\bar j\,ds
       +\frac1{4\pi}\int_\Gamma J(t_\xi)(l_\xi+l_\xi^*)\bar j\,ds.
\end{split}                                                    \tag{9}
\]
以 \(U^0\) 表示过 \(\Gamma\) 的零延拓，出射唯一性给 \(U^0=f-S_\Gamma j\)，所以在物理外壁 \(\Sigma\) 上两条源式成立。把 (9) 拉回 (5)，所有项在整个 \(A_Q\) 全纯；一变量恒等定理从 \(|t|=1\) 给
\[
\boxed{\begin{split}
 f(z,w)&=\int_\Gamma
       \left[E_k(t_\xi)-\frac{J(t_\xi)}{4\pi}T_\xi\right]j(\xi)\,ds,\\
 f^\#(z,w)&=\int_\Gamma
       \left[E_k^c(t_\xi)-\frac{J(t_\xi)}{4\pi}T_\xi\right]\overline{j(\xi)}\,ds.
\end{split}}                                                  \tag{10}
\]
因此 \(4\pi V_f=HR_A,\ 4\pi V_f^\#=H^\#R_A\)。两行共用实际 \(R_A\)，全壁、所有控制项和 \(E_k^c\) 均在。

### 3.2 \(H\) 没有被选成恒零；连续性只使用接受的 Cauchy 数据

先用未除以 \(\epsilon\) 的场。基底内壁法向密度为
\[
 j_0(\theta)=\gamma e^{i\chi}(1+\zeta\cos3\theta),
 \qquad \gamma=-2/(\pi a).
\]
圆周加法公式给，在基底外物理圆 \(r=b\)，
\[
 H_{\mathrm{base}}(be^{i\theta},be^{-i\theta})
 =4e^{i\chi}\{J_0(a)J_0(b)+\zeta J_3(a)J_3(b)\cos3\theta\}.
 \tag{11}
\]
接受的共振关系和实 \(E_0,E_3\ne0\) 给 \(J_m(b)=E_mJ_m(a)\)，\(m=0,3\)。两个 \(J_m(a)\) 不可能同时为零：递推式给
\[
 J_3(x)=(8/x^2-1)J_1(x)-(4/x)J_0(x).
\]
若 \(J_0=J_3=0\)，由 ODE 唯一性 \(J_1\ne0\)，故 \(x^2=8\)；但级数
\(J_0(\sqrt8)=\sum_{r\ge0}(-2)^r/(r!)^2\)
前三项相消，余下从负项开始成对严格为负，故不为零。所用递推、级数和加法公式分别见 [DLMF 10.6.1](https://dlmf.nist.gov/10.6.E1)、[10.2.2](https://dlmf.nist.gov/10.2.E2)、[10.23.7](https://dlmf.nist.gov/10.23.E7)。这是手写解析核对，未作数值或符号程序计算。

因此 (11) 不恒零。其在某个固定 \(t_*\in\mathbb T\) 非零，而且这点的非零性可传给小 \(\epsilon\)。具体取包围全部小扰动壁的固定物理圆 \(C_R\)，以
\(J_{z,w}(y)=J((z-y)(w-\bar y))\) 作 Green 测试，有
\[
 H_\epsilon(z,w)=-\int_{C_R}
    \{J_{z,w}\partial_\nu s_\epsilon-s_\epsilon\partial_\nu J_{z,w}\}\,ds.
 \tag{12}
\]
整入射 \(\widetilde f_\epsilon\) 在此闭圈的 Green 配对为零，故 (12) 使用的是接受陈述已给连续性的实际出射 Cauchy 数据。它给紧复坐标集上 \(H_\epsilon\to H_{\mathrm{base}}\)，无需假装 SECTION 陈述已经直接给出了内壁密度范数的连续性。结合 \(\Phi_\epsilon\to bt\)，得 \(H_\epsilon\circ n\not\equiv0\)；除以 \(\epsilon\) 后亦然。

实际外壁正常不可能恒零，否则零 Dirichlet/Cauchy 数据使 \(U\equiv0\)，与 \(U=p+O_\epsilon(r^{-1/2})\) 矛盾。它在解析壁上解析，故可选外壁物理基点 \(x_0=\Phi(t_0)\)，\(|t_0|=1\)，使 \(H(x_0,\bar x_0)\ne0\) 且外壁正常非零。这样正是同源选择所需的非退化芽。

### 3.3 非零行列式及“完整分量”的判定

令 \(\mathcal D_f=V_fH^\#-V_f^\#H\) 于 \(G\times G^*\)。它不是恒零函数。理由不是直接套 native62 的结论，而是核对其证明 §4 的实际输入：

* (12) 的 \(H\ne0\) 及平面波平均源式保证实际散射远场 \(F\ne0\)。
* 在实无穷远，固定 \(\epsilon\) 的有限 \(h_\epsilon\) 为 \(O_\epsilon(r^{-1/2})\)，所以仍有 \(U(r\theta)=e^{ikr\,d\cdot\theta}+O_\epsilon(r^{-1/2})\)。
* \(H(r\theta)\) 的完整紧源展开仍为 \(r^{-1/2}(A_\theta e^{ikr}+B_\theta e^{-ikr})+O_\epsilon(r^{-3/2})\)。

若 \(\mathcal D_f\equiv0\)，物理片上 \(U\bar H-\bar U H=0\)。native62 §4 的四个不同实频率平均，对 \(d\cdot\theta\notin\{-1,0,1\}\) 原样推出 \(A_\theta=B_\theta=0\)，再以连续性得到 \(F=0\)，矛盾。**这一特定步骤只需保留领先单原子与散射非零，固定的有限正则修正不破坏它。** 不应把所有 native62 步骤一概说成失效。

由 (10)，(5) 的整个像在 \(\{\mathcal D_f=0\}\) 内。§2 已证明该像在乘积外域内是闭的不可约解析曲线。非零全纯函数的零集在这里纯一维；包含此闭不可约曲线的不可约分量不可能再有同维严格扩张。因此
\[
 C_f=n(A_Q)\quad\text{就是携带所选外壁芽的完整约化不可约分量},
 \qquad S_f\simeq A_Q.                               \tag{13}
\]
其他行列式分量可能在个别点相交，但不提供该不可约分量的额外 sheet；正规化在交点分开分支。重复因子同样不改变约化分量。两坐标在本分量上都没有分歧。

从参数端点逃出的任何路径都到源面；留在内部的路径继续时仍在这个闭解析分量内。若穿过源面继续到更大物理/对数域，那已改变 \(G\times G^*\)，不属于所定义的 \(S_f\)。所以 (13) 不只是某个局部子环。

native62 的规范是
\[
 R=4\pi V_f/H=R_A.                                   \tag{14}
\]
若另把方程写作 \(V_f+\widehat H R=0\)，其中 \(\widehat H=-H/(4\pi)\)，才得到任务所说的 \(R=-V_f/\widehat H\)。不能混用这两种 \(H\) 的尺度和符号。

由 (10)，在 \(H\circ n\) 的每个零点，\(V_f\circ n\) 至少有相同零阶，(14) 可去并等于 (8)。\(H^\#\) 行亦连续成立。没有删这些点、增添 puncture，或在它们处换分量。

## 4. 真实通用覆盖、边界概率和整数账

写 \(\ell_Q=\log(1/Q)>0\)，\(t_0=e^{i\theta_0}\)。一个准确的基点通用覆盖是
\[
 \tau(\eta)=i\theta_0+\frac{2\ell_Q i}{\pi}\log\frac{1+\eta}{1-\eta},
 \quad t(\eta)=e^{\tau(\eta)},\quad
 \pi(\eta)=n(t(\eta)),\qquad \eta\in\Delta.
 \tag{15}
\]
Möbius 比值在右半平面，所取对数在那里单值；\(\tau\) 双全纯到 \(-\ell_Q<\Re\tau<\ell_Q\)，再由指数覆盖 \(A_Q\)，且 \(\pi(0)=n(t_0)\)。这就是 \(S_f\) 的覆盖，不是替代测度。

除圆周上的 \(\eta=\pm1\) 外，(15) 有有限非零 \(t\) 极限：上半圆落在 \(|t|=Q\)，下半圆落在 \(|t|=Q^{-1}\)。在半圆开弧上可解析跨边，故也给非切向极限。与连续的 (5)、(8) 合成，给原三元端点分布
\[
 \mu=\beta_*\frac{d\varphi}{2\pi},\quad
 \beta=(z_b,w_b,R_b).
\]
它等于 \(A_Q\) 在 \(t_0\) 的调和测度经 (6)、(8) 的推前。两半圆各占 \(1/2\)，故首段所列 Mixed 质量是精确值。也可由调和函数 \((\log|t|+\ell_Q)/(2\ell_Q)\) 得到两端质量。

反射 \(t\mapsto1/\bar t\) 固定物理中圆并交换两个端面，所以保持这同一 \(\mu\)。源面边缘的外域调和测度支配仍由有界调和函数拉回的均值及非负另一面贡献得出。

整数没有被自由重选。由 (8)，在本分量及其闭边界的乘积像附近，可用一个全局参考 \(L_0=\log b^2+\operatorname{Log}(zw/b^2)\)，于是 \(R-L_0=0\)。对任何其他局部参考日志，\((R-L_0')/(2\pi i)\) 是到达尾部固定的整数。环域生成圈上 \(z,w\) 的绕数为 \((1,-1)\)，\(R\) 周期为零；盘上各自坐标日志的虚部可以绕行无界，但它们之和始终是这个有界 \(R-2\log\rho\)。

这**不**表示内外源割的整数、弧项全为零。取逆时针弧长参数 \(\gamma:[0,T_\Gamma]\to\Gamma\) 和同一源割，令
\[
 A_\sigma[j](z,w)=\int_\sigma^{T_\Gamma}
 J((z-\gamma(s))(w-\overline{\gamma(s)}))j(\gamma(s))\,ds.
\]
在 native62 §7 的相容参考支上，\(z=\gamma(\sigma)\) 的源面仍是
\[
 0=U_f^{ie}-\tfrac i2 A_\sigma[j]-\tfrac{iN}{2}H,
 \qquad
 0=U_f^{\#;ie}-\tfrac i2 A_\sigma[\bar j]-\tfrac{iN}{2}H^\#;
 \tag{16}
\]
\(N=(R-L_{\rm cut})/(2\pi i)\) 是实际尾部整数，\(w\)-源面的弧号为正，整壁整数项仍相同。这里 \(U_f^{ie}\) 含 \(f\)、全部 \(E_k\) 及正则参考源，反射行含 \(f^\#,E_k^c\)。把外参考换成跨材料的混合参考时，其单独源割增量仍须保留；(8) 只消除了规范乘积日志的周期。

例如沿完整 \(z\)-源周期展开源割，\(z\) 绕正一周、\(w\) 绕负一周，端点相同。在吸收同一个初始整壁修正的相容参考中，
\[
 A_{T_\Gamma}[j]-A_0[j]=H,\qquad
 U_f^{ie}(T_\Gamma)-U_f^{ie}(0)=iH/2,
\]
反射行同样以 \(H^\#\) 代入。它们在 (16) 中相消，使实际 ee 支返回；不能把二者各自当作周期函数。另一个端面的账由反射得到。

源面上的对数奇性是沿实际 \(\Gamma\) 的可积单对数，(6) 中另一坐标严格在外域。全源积分有真实单侧极限，故 (10)、(14)、(16) 在两条完整边界成立。没有 Corner 账需要另填，也没有把任何 Mixed 点当物理对角线。

## 5. 全部矩、Green 面积及计数的具体值域

由 (7)、(8)，在真实原盘上 \(Z,W,R\circ\pi\in H^\infty\)，\(1/Z,1/W\in H^\infty\)。因此对所有有限非负 \(r,s,u\)，
\[
 \int |z_b|^r|w_b|^s|R_b|^u\,d\mu<\infty.
 \tag{17}
\]
坐标锚距的任意实幂亦有限。坐标日志实部有界，所以其 Herglotz 测度无奇异部分；这一结论在此直接成立，**没有调用只针对精确 \(p,p^{-1}\) 的 native45**。

取标准最小 Green 函数 \(G_A(t_0,t)\)，\(-\Delta G_A=2\pi\delta_{t_0}\)。这是有光滑圆边界的有界环域；Green 在边界为零，只有内部可积对数极点，故 \(\int_{A_Q}G_A\,dA<\infty\)。\(z,w,R,e^{R/4}\) 的参数导数在闭环域有界。因此对 \(u=z,w,R,e^{R/4}\) 及任何在其完整紧像上有界的非负权 \(a\)，
\[
 \int_{S_f}G_{S_f}(s_0,s)a(u(s))\,\frac i2du\wedge d\bar u<\infty.
 \tag{18}
\]
这覆盖全部坐标多项式权、锚距幂权，尤其前报告的半阶权 \(|w|^{-3/2}\)；不声称任意人为奇异权也有限。连这些投影的**无 Green 权全重数面积**都有限。

规范积完整像满足明确包络
\[
 \operatorname{area}\{e^{R(s)/4}:s\in S_f\}
 \le \pi\sqrt{3b^2/2}<\infty.                         \tag{19}
\]
这是整个分量的无重数像面积；没有只取有限盘像或某个局部 collar。前报告的 Stanton 消费者因此确实可用，但它给矩控制，不能由此消掉本例的 Mixed。

这里还可把计数完全看清。\(w\) 单叶，设 \(B=\Phi(A_Q)\)。除极点值外
\[
 N_w(\xi)=
 \begin{cases}
 G_A(t_0,w^{-1}(\xi)),&\xi\in B^*,\\
 0,&\xi\in G^*\setminus\overline{B^*},
 \end{cases}
 \qquad N_w=N_W.
 \tag{20}
\]
盘覆盖的无穷重复 lifts 已由 Green 求和处理，曲面上的重数则恰为一。\(N_w\) 支撑在有界闭集，故前报告的尾壳面积在充分大半径**直接为零**。

然而其在原开外域中的分布 Laplacian 仍是
\[
 \boxed{\frac1{2\pi}\Delta N_w
   =(w_b)_*(\mu|_{\mathrm{Mixed}_z})-\delta_{w(s_0)}.}
 \tag{21}
\]
正项有质量 \(1/2\)，支撑在 \(\Lambda^*\Subset G^*\)。它就是把 \(B^*\) 上 Green 函数向其外侧零延拓产生的边界质量；另一边 \(\Gamma^*\) 在原测试域边界上。**即使单叶、全部面积有限，投影 \(S_f\to G^*\) 仍非 proper**：它在 \(|t|\downarrow Q\) 留下内部有限像 \(\Lambda^*\)。乘积映射 proper 与单坐标投影 proper 不能混同。

## 6. 与 Green 审计及精确原源消费者逐项对照

| [前报告](original_surface_weighted_counting_audit.md) 的接口 | 本例的真实状态 |
|---|---|
| (4)–(6) Green 覆盖求和、全重数计数、coarea | 保留，且由 (20) 简化；没有换覆盖或计数一个任意选根。 |
| (7)–(8) Hardy–Stein、半矩与加权面积 | 保留并有限，边界/径向极限由有界性直接保证。 |
| (11)/(17) 推前的 Mixed 边界项 | 保留为 (21) 的非零正测度。有限面积不把它删掉。 |
| (14) 半阶尾可和；(19) 规范积完整像有限面积 | 两项都满足。故它们与“Mixed 为零”不是同一命题。 |
| R008 有限基底规范日志界 | 本例在整个分量都满足更强的 (8)。原有有限基底加权缺陷消失并不等于普通 Mixed 消失。 |
| 有限材料内部点极的完整核拉回 | 点极与闭坐标像正分离，连同 (8) 给 \(H^\infty\)；其有限乘积有合法均值和绝对可积性。 |
| 完整壁源值核的积分 | 单对数的 \(ds\) 积分在闭参数环域上一致有界；对应有限值核 Fubini 可付。导数核仍按真实单侧迹／跳跃解释，不能随意宣布高阶 Cauchy 核绝对可积。 |
| 原包络增长、固定有界坐标的平方根指数估计 | 整源核本身照常；有限 \(h_\epsilon\) 也有同类正则 Bessel 增长。粗上界可能加上这些项后继续成立，不应声称所有增长估计都失效。它们不足以排除此例。 |
| 原两行的互反乘积及单指数导数身份 | 不保留。下面给出准确缺项，不能仅靠商类忽略。 |

### 6.1 互反行和 native45 的实际失效点

在本例的完整曲面上，两行源积分的乘积右端是
\[
 ff^\#=1+p h_\epsilon^\#+p^{-1}h_\epsilon+h_\epsilon h_\epsilon^\#,
 \tag{22}
\]
而不是 1。它在这族例子上确实不恒等于 1：基底 \(q_0\) 在外圆不恒零（由上面 \(J_m(b)=E_mJ_m(a)\) 及无共同零点可见），选其非零点，则小 \(\epsilon\) 时该物理外壁点的 \(|f|\asymp\epsilon^{-1}\)，而 \(ff^\#=|f|^2\)。此外 \(\partial_z f=\lambda p+\partial_z h_\epsilon\)，一般不等于 \(\lambda f\)。

native62 §5 调 native45 时，要求密度是**精确单位平面波**的实际源。其源方程的 \(p^{-1}\) 不能在此被改名成 \(f^\#\) 后继续引用接受结论。native45 的已核对机制使用 \(P_nM_n-1=0,\ P_n-p=0\) 及单指数导数计算 Jacobian；本例相应式是 \(P_nM_n-ff^\#=0,\ P_n-f=0\)，新增项和导数不能删除。有限 \(h_\epsilon\) 的实无穷远衰减也不等于在复坐标方向可忽略。

native62 §1 原来以 \(p\) 处处非零排除零远场，此理由也不能直接移用；§3.2 已另付非零性。相反，§4 行列式的实频率论证在本例依然适用；§7 全源跳跃以及 §§8–9 的调和均值结构亦保留。这样区分准确使用位置，比把 native62/45 整体说成“不能用”更细。

### 6.2 矩全有限后，点极与 R012 的源余项仍在哪里

对任意有限点极测试 \(v=\sum c_\ell\Phi_k(\cdot,y_\ell)\)，\(y_\ell\Subset D\)，完整内域源表示给
\[
 \int_\Gamma jv\,ds
 =\sum_\ell c_\ell f(y_\ell)
 =\underbrace{\sum_\ell c_\ell p(y_\ell)}_{\Pi_p(v)}
  +\underbrace{\sum_\ell c_\ell h_\epsilon(y_\ell)}_{\Pi_h(v)}.
 \tag{23}
\]
另一完整物理壁的对应源配对相同。即使 \(\Pi_p(v)=1\)，本例的完整右端是 \(1+\Pi_h(v)\)，不能直接写成 1；所有量有限不意味着 \(\Pi_h=0\)。这里正是丢掉精确入射代表后，R012 的“单位原平面源矩”接口首先改变之处。

本例严格嵌套，不能直接套 R012 非嵌套 X0 下“两组非空暴露颜色”的 P1 定理。对其机制的比较限于：[既有完整审读](two_color_native_source_revisit.md) §4 的单色测试即便合法归一化，互补色仍承载完整源配对；全核修正、埋藏体项和测试法向跳跃没有被均值或 Fubini 消除。在真正原题中 (23) 没有 \(\Pi_h\)，但历史 R012 的互补色配对仍为 1，仍未取得同步湮灭。本例既不证原题该补偿无法关闭，也不证一般 M 无效。

### 6.3 一个更后端且完全显式的精确 \(p\) 使用点：源周期／光学式

R005 C010 已经保留全部弧项、移动端点及整数增量，其结果只是
\(I=-2\oint p^{-1}U_w\,dw\)，没有令周期消失。该作者级身份的范围不升级；本例同样不能把有限面积当作材料内部全纯继续，从而用 Cauchy 定理删掉完整 composition 项。

更具体地，取完整源远场规范
\[
 F_{\rm old}(\theta)=-\int_\Gamma e^{-ik\theta\cdot x}j(x)\,ds,
 \quad F_{\rm new}=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}F_{\rm old}.
\]
由于 \(p^{-1}\) 仍是一个合法整 Helmholtz 测试，沿物理外零壁以及与之同伦的本例 Mixed 周期，完整双线性闭形式仍给
\[
 I=\oint 2p^{-1}U_z\,dz=-iF_{\rm old}(d).             \tag{24}
\]
这里的闭形式可直接写成
\(\omega=(vU_z-Uv_z)\,dz-(vU_w-Uv_w)\,dw\)，\(v=p^{-1}\)。
由两者的 Helmholtz 方程 \(d\omega=0\)；在同一零曲面上 \(U=0,\ dU=0\)，故 \(\omega=2vU_z\,dz\)。物理外壁上该式等于 \(ivj_\Sigma\,ds\)，两壁完整源给同一个远场。此处场的偏导始终使用 (10) 校准的局部 ambient 对数支，故在环域上相容；单侧迹允许取 Mixed 周期极限。

这一步不要求实际入射恰为 \(p\)。但由外域出射 Green 公式以及整 \(f\) 的内部 Green 公式，准确光学恒等式变成
\[
\begin{split}
 -\Im\int_\Gamma\bar f\,j\,ds&=k\|F_{\rm new}\|_2^2,\\
 \Re I=\Im F_{\rm old}(d)
 &=\frac{\|F_{\rm old}\|_2^2}{8\pi}
    +\Im\int_\Gamma\overline{h_\epsilon}\,j\,ds.
\end{split}                                                    \tag{25}
\]
核对符号：\(s=-f\) 于 \(\Gamma\)，\(\partial_\nu s=j-\partial_\nu f\)，故
\(\Im\int_\Gamma\bar s\partial_\nu s=-\Im\int_\Gamma\bar f j\)；整 \(f\) 的 \(\Im\int\bar f\partial_\nu f=0\)。右侧出射通量为 \(k\|F_{\rm new}\|^2\)。这给 (25)，没有遗漏 incoming 修正。

本例周期还确实非零：未缩放基底在入射方向有
\[
 F_{0,\rm old}(e_1)=4e^{i\chi}\{J_0(a)+i\zeta J_3(a)\}\ne0,
\]
因 \(u>0\) 且两个 Bessel 值无共同零点。接受的 Cauchy 连续性使小 \(\epsilon\) 的缩放远场在该方向仍非零。因此本例不仅有正 Mixed，还保留非零完整源周期。

甚至能确定本族的附加通量确实非零。写未缩放 SECTION 远场为 \(\widetilde F_\epsilon\to F_{\mathrm{base}}\ne0\)，则 \(F_\epsilon=\epsilon^{-1}\widetilde F_\epsilon\)。把 (25) 乘 \(\epsilon^2\) 得
\[
 \lim_{\epsilon\downarrow0}\epsilon^2
 \Im\int_{\Gamma_\epsilon}\overline{h_\epsilon}\,j_\epsilon\,ds
 =-k\|F_{\mathrm{base,new}}\|_2^2<0.                  \tag{26}
\]
这项在精确原平面问题中自动消失，在本例中则严格保留。即使在原平面问题中，正周期加 C010 的完整补偿仍不是矛盾。

## 7. 历史去重、完整候选及交接范围

此次没有重复解决历史 R005 的抽象环域例。固定树
a3331d9111f12cbdccee1ec8171929016b26866d 下的
R005/results/lanes/C/ANNULUS_MODEL_AND_SOURCE_TEST_003.md
明确声明它不满足 Helmholtz 和实际源，且被原源增长不等式排除；其结论是 Corner-only 与奇异损失的几何反压力。本件则由已接受的二维 SECTION 构造实际改动输入源，完整覆盖其选定行列式分量，给无奇异损失、全矩有限及 Mixed 全质量。两者不是同一已解决命题。

历史 R002 非零商类及相消律、R005 正 Mixed 与完整周期账、R008 有限基底界、R012 单色成功构造及完整双色补偿均保留原范围。C093–C095 的一般输入逆和联合物理反馈仍是高可信正面模板；本次只消费已经重建并接受的**二维** SECTION，没有移植三维结论，也没有执行其原平面反馈闭合。

**可供工人独立证明的新完整命题：1 个；本轮不派工、不请求 gate。**

> 在 fact 1a8e9272aeee0a0b 的固定 section 中，给定原先固定的 \(k,d\)，对充分小的实 \(\epsilon>0\) 取 \(g_\epsilon=q_0+\epsilon p\) 并作 (2) 的缩放。以其实际内壁源 \(j\)、输入 \(f=p+h_\epsilon\) 及共轭 \(f^\#\) 定义完整两行、行列式和携带外壁非退化芽的约化分量。则该行列式非恒零、\(H|_C\not\equiv0\)，该完整分量的正规化双全纯等于 \(A_Q\)，坐标为 (5)、规范商为 (8)/(14)。其物理基点原盘的两面 Mixed 质量各 \(1/2\)，Corner 质量为零，全部坐标幂矩及 (18)–(19) 的全曲面面积有限。输入有非零有限正则修正，故这不是系数一单平面波出射问题的反例。

这是一项有完整证明路线的 U 消费者反检验，不建议拆成一串局部事实。若 main 认为不值得为范围校准占用证明份额，可以只保留本 ADVICE；无需重复 SECTION gate。其对当前 U 的实际约束是：即便先证明原半矩，后续仍必须找到真正使用精确原源并控制完整补偿的额外箭头；不能把矩本身升格为零 Mixed。

恢复物理单位只用 1a8e 已给的 \(x=k^{-1}Oy\)。坐标乘 \(k^{-1}e^{\pm i\alpha}\)，\(R\) 减 \(2\log k\)，参数环域与两端质量不变，\(e^{R/4}\) 像面积乘 \(k^{-1}\)。\(k,d\) 从未随几何重新选择，平面原子系数仍一，额外 \(h_\epsilon\) 仍在。原题的 3C+3U 分工和其他演员任务完全未动。

### 实际读取与证据账

* PROBLEM 与当前 GUIDANCE 全文；OPERATOR 当前命令、语言和偏好。helper home 没有独立 PROBLEM，按明确任务读取所属项目根；不把 OPERATOR 的截断长历史算作全文重读。
* original_surface_weighted_counting_audit.md 全部 381 行（长输出尾部已补读）；uniqueness_portfolio_after_cancellation_audit.md §4；c093_c095_positive_interfaces.md 全部 115 行；planar_positive_history_coverage.md 全部 142 行，前部截断已补读。没有复审这些地图链接的整库原证明。
* pinned fact_get 的 1a8e9272aeee0a0b、62d3bf00a06845a8、45afb76ace565c1e 完整接受陈述；native62 完整 proof 回读，用于 §§1、4–9 的准确使用点。未读取或重审 SECTION 的证明，也未重复读取其 204 行工人报告。显式 project 参数首次报错，省略后 reader 的正确 pinned 项目调用成功。
* two_color_native_source_revisit.md §§1–7；original_return_energy_two_row_audit.md §8 的准确矩消费者；history_r017_interfaces.md 定向同源／周期／源接口。R012 的既有重建按这些报告的已绑定范围复用，没有宣称本轮重读其全部原稿。
* 固定历史树中 R005 C003 与 C010 原文全文；其中 C010 保持 AUTHOR，不借相邻接受提升。只读本项目供应的镜像，没有读取另一运行项目或 worker 私有 memory。
* 定向 fact/GM 查重未找到本次“已接受 SECTION → 完整有界同源分量”的现成结论；查询不是全库不存在证明。公开 DLMF 只核对上述三项 Bessel 公式，无数值、模拟或程序计算。

本轮只新增本报告；无 fact_submit、共享 store／主记录／作者稿修改、Goal 或模型账号修改、actor/gate 增加、派工、外发或发布。依任务自然交接。
