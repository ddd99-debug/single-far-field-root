# 两个独立单色测试的联合源配对审读

2026-10-21，sub1；限定的历史接续与可行性意见。固定原件为本项目供应镜像 materials/rethlas-history-20261021/repository.git 的平面树 a3331d9111f12cbdccee1ec8171929016b26866d，目录 research/CB2D_UNIQUENESS/rounds/。没有启动角色、提交事实、运行数学计算、搜索物理构造、修改 ROUTES 或 TASK、向外发布。

**结论：保留 R012 成功构造的两个独立单色全核点极测试。将它们作完整交叉配对是合法的，但本次没有得到独立的原源排除条件。** 原稿已经支付了三处关键连接：另一颜色的全核修正恰扣掉单位源矩；共同材料／胞腔控制把该矩转到完整埋藏壁及共振体项；分片齐次测试的正辐射由法向跳跃支付。两个测试的极化给这些能量身份的非对角项，不会消去其右端。下文写出这些非对角项，而不是仅以“有补偿”代替核算。

没有识别出一个带独立原物理输入、值得另派工人的新不等式，因此本件**不提出新 worker-ready 问题**。这不是判定一切双色方法不可能；是判定本次指定的“两个已成功测试直接交叉／极化”尚未越过原补偿。自由选择两个数学测试，不等于自由选择两个实际源。

本文的矩阵极化和隐藏流体修正说明属于本次 advisory 推导，未经过原生 verifier。已完整审查的历史结论按准确范围作为高可信基线；没有因本项目尚无相应 fact_id 而贬为未证，也没有把本次阅读算成新的独立验收。

## 1. 原证明和原审查究竟覆盖什么

以下简称 M1、M2、J、C3、C4、M3 的精确路径及 Git blob 见末尾。

| 原件／审查 | 本次恢复的内容与实际范围 |
|---|---|
| M1，特别是 P1、§§3–4 | 单色缺口上的非成员性、有限评价点极、全部端点及全部核、三个完整原源矩；随后完整双色补偿、光学截断的共振体强迫。 |
| C3 首报与重建 | 实际审查 M1、A001；保留 P1。有限 Lipschitz Jordan 几何作为明确前件；其包里缺 BO 的原桥接，故未新审从原问题到该几何的全链。 |
| C3 后到补记 | 后来另读并重建 B002：全核跨胞腔零矩阵、埋藏壁控制、全圆条件、完整强迫及全模态环带诊断。**没有读／审 M2。** B21 的另一颜色迹成本是 C 自己新写的交叉推导，不自动算又一份独立验收。 |
| M2 与 J1/J2 | 完整三源／点极／共同材料控制／胞腔控制身份；L² 延拓、端点条件、另一颜色修正量 1、法向跳跃、原波导数和全部外圈项。 |
| C4 首报与重建 | 另行审查 M2 与 J；补足 H² 局部迹、弱配对与原导数的细节。C3、C4 是**同一参与者 C**，不是两名 fresh 全链审查者。C 自己更早的应力稿没有因此获得自己的独立验收。 |
| M3 新 (5.3) | 完整分片表面源与原 p 的矩为零。原稿明确标 AUTHOR_RESEARCH、未再独立审查；本件仅按作者级读取，绝不借 C4 的接受提升它。 |

C3/C4 明确没有发现所审范围的核心错误，并明确没有获得新的实际配置排除。BO 未随其包供应是其阅读边界，不是本次发现的几何反证。R001 的完整几何及 R011 已支付结果按现有覆盖账本接续，本件不重做它们。

## 2. 固定几何、空间、完整核及规范

始终固定原 \(k>0,d\in S^1,p(x)=e^{ikd\cdot x}\)，系数严格为 1。
\[
L=\Delta+k^2,\qquad
\Phi_k(x,y)=\frac i4H_0^{(1)}(k|x-y|),\qquad L_x\Phi_k=-\delta_y.
\]
\(D_j\) 是原合法材料，\(\Gamma_j=\partial D_j\)，\(G_j=\mathbb R^2\setminus\overline D_j\)，\(\nu_j\) 指向流体，\(U_j=p+s_j\)，\(q_j=\partial_{\nu_j}U_j\)。只有 \(s_j\) 出射。\(E\) 是共同流体的无界分支，\(\Omega\) 为其填充包络，\(\Sigma=\partial\Omega\)。同数据首先只给 \(U_1=U_2=:U_*\) 于 \(E\)。

完整比较域是 \(Q_j=G_j\cap\Omega\)，不是只取可见差瓣。用原有限几何，\(\mathcal C_j=\pi_0(Q_j)\) 是完整 Lipschitz Jordan 胞腔集；每个胞腔 \(C\) 的暴露弧为 \(A_C\subset\Sigma\)，其余原自身壁弧为 \(B_C\)，有限暴露顶点为 \(X\)。法向为
\[
n_C=\nu_*\quad\hbox{于 }A_C,\qquad n_C=-\nu_j\quad\hbox{于 }B_C.
\]
有限暴露顶点是横截交点，实际共同外流体角 \(\alpha\in(0,\pi)\)，胞腔角为 \(\pi-\alpha\in(0,\pi)\)；边界由有限光滑弧组成。不要求所有隐藏交点有限。所有 \(B_C\) 按胞腔和原壁索引，反向重合弧仍保留两项，不凭法向相反消掉不同实际密度。

**X0 另加 \(G_1\cap G_2=E\)：没有隐藏的有界共同流体。** 这时两色胞腔内部不交，反色胞腔位于自身材料内部，可以在 \(O=G_1\cup G_2\) 上定义单一实际场 \(V\)。暴露横截点的共同材料扇区提供 \(\overline{B_0}\subset D_1\cap D_2\) 的一个球；不把整个 \(K=\overline D_1\cap\overline D_2\) 当光滑或连通的合法新材料。§§3–6 的历史联合机制采用此 X0 范围；一般隐藏流体的差别见 §7。

对每个完整胞腔使用
\[
E_C=\{\phi\in H^1_0(C;\mathbb R):L\phi=0\},\qquad
E_C^\mathbb C=E_C+iE_C,
\]
及其**整个**实 \(L^2\) 正交基 \(\phi_{Cr}\)，\(1\le r\le m_C=\dim E_C\)。\(\mathsf P_C\) 是 \(L^2(C;\mathbb C)\) 到 \(E_C^\mathbb C\) 的完整正交投影。没有截成实际两个相位。
\[
\langle N_C\phi,f\rangle
=\int_C(\nabla\phi\cdot\nabla\ell-k^2\phi\ell),\qquad
\operatorname{Tr}\ell=f\in H^{1/2}(\partial C).
\]
\(N_C\phi\in H^{-1/2}(\partial C)\)；未写横线的配对全部复双线性。不得对任意弱法向直接乘锐弧指标。实际 \(v_C=U_j|_C=\sum_r a_{Cr}\phi_{Cr}\) 满足
\[
b_C=N_Cv_C=q_*\text{ 于 }A_C,\qquad b_C=-q_j\text{ 于 }B_C.
\]
实际原壁正则性给 \(b_C\in L^2(B_C)\)；不把这个实际源正则性强加给任意抽象核向量。

R011 已付的精确计数是：若 \(|X|=2m\)，每色恰有 \(m\) 个完整胞腔，计数本身不需 X0。X0 的严格谱装填保留
\[
N_{<}(D_j;k^2)\ge3m,\quad N_{<}(\Omega;k^2)\ge6m,\quad
k^2|D_j|>6\pi m,\quad k^2|\Omega|>12\pi m.
\]
本件处理的是这些限制后仍存活的配置，没有重做计数或把装填推广到有重叠的两色域。R010 的五阶交点条件亦不被本次机制替代。

**先换远场规范，再写能量。** 历史采用
\[
s(r\theta)=c_k r^{-1/2}e^{ikr}F_{\rm old}(\theta)+O(r^{-3/2}),
\qquad c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.
\]
本项目远场 \(F=c_kF_{\rm old}\)。因此
\[
F(\theta)=-c_k\int_\Gamma e^{-ik\theta\cdot y}q(y)\,ds,\qquad
\frac{\|F_{\rm old}\|_2^2}{8\pi}=k\|F\|_2^2,
\qquad \Im(F(d)/c_k)=k\|F\|_2^2.
\]
下文未标 old 的散射／测试远场全部采用当前规范。

## 3. P1 的正面构造，以及两个测试究竟有多独立

定义 \(A_j=\bigcup_{C\in\mathcal C_j}A_C\)，\(T_j=\Sigma\setminus\overline{A_j}\)。\(A_j\) 是另一原壁的暴露弧，\(T_j\) 是自身暴露弧；两者均非空，且 \(T_j=A_{3-j}\)（忽略顶点）。\(\overline{A_j}\) 是 Jordan 壁上有限 proper 闭弧之并。平面去掉这一色支持后仍连通，\(B_0\) 可经 \(T_j\) 的真实缺口通向无穷。

M1 先对每条暴露弧选端点插值 \(\ell_{Cv}\)，构造完整零端点迹
\[
f_{C,y}=
\begin{cases}
\Phi_k(\cdot,y)-\sum_{v\in\partial A_C}\ell_{Cv}\Phi_k(v,y),&A_C,\\
0,&B_C,
\end{cases}
\qquad
K_{Cr}(y)=\langle N_C\phi_{Cr},f_{C,y}\rangle,\quad G_v(y)=\Phi_k(v,y).
\]
这些完整迹属于边界 \(H^1\subset H^{1/2}\)。所有 \(K_{Cr},G_v\) 在去掉该色支持后的连通域内解 Helmholtz、解析、向无穷出射并衰减。原 \(p\) 不衰减，所以
\[
p|_{B_0}\notin\operatorname{span}_{\mathbb C}\{K_{Cr}|_{B_0},G_v|_{B_0}:C\in\mathcal C_j\}.
\]
有限评价引理遂给有限点 \(y_{j\ell}\in B_0\) 和复系数 \(c_{j\ell}\)，使
\[
h_j=\sum_\ell c_{j\ell}\Phi_k(\cdot,y_{j\ell}),\quad
h_j(v)=0,\quad
\langle N_C\phi,h_j1_{A_C}\rangle=0\ (C\in\mathcal C_j,\ \phi\in E_C^\mathbb C),
\qquad \sum_\ell c_{j\ell}p(y_{j\ell})=1. \tag{P1}
\]
这对每色分别成立，可以独立选择。没有跨几何的系数界、统一逆界或统一极点数。点极只是数学测试，绝非新增物理入射。

完整源 \(\mu_j=q_jds_{\Gamma_j}\)、\(\mu_*=q_*ds_\Sigma\) 满足
\[
W_j=p-S\mu_j,\qquad W_*=p-S\mu_*,\qquad
S\mu_j=p\text{ 于 }D_j,\quad S\mu_*=p\text{ 于 }\Omega.
\]
故每个测试有真正的三源归一化
\[
\langle\mu_*,h_j\rangle=\langle\mu_1,h_j\rangle
=\langle\mu_2,h_j\rangle=1. \tag{P2}
\]
若同步匹配成立，全部源份额如下：

| 测试 | \(\int_{A_1}q_*h\) | \(\int_{A_2}q_*h\) | \(\sum_{\mathcal C_1}\int_{B_C}b_Ch\) | \(\sum_{\mathcal C_2}\int_{B_C}b_Ch\) |
|---|---:|---:|---:|---:|
| \(h_1\) | 0 | 1 | 0 | −1 |
| \(h_2\) | 1 | 0 | −1 | 0 |

全壁 \(\Gamma_j\) 的对应账目仍是自身测试的暴露／非暴露 \(1+0\)，另一测试的 \(0+1\)。相反法向没有消掉第二张原壁。

**同时湮灭的障碍有精确来源。** 全部颜色支持合成 \(\Sigma\) 后，\(B_0\) 所在分支为有界 \(\Omega\)，不能继续到无穷。同步匹配给原完整关系
\[
p(y)=\sum_{C,r}a_{Cr}K_{Cr}(y)+\sum_{v\in X}\beta_v\Phi_k(v,y),\qquad
\beta_v=\sum_{C:v\in\partial A_C}\int_{A_C}\ell_{Cv}q_*\,ds.
\]
\(\beta_v\) 是整弧矩，不因 \(q_*(v)=0\) 消失。闭合层势内部为 \(p\)、外部为 \(-s_*\)，中间有真实源跳跃。单色非成员性成功，双色情形的同一证明域确实失效；两者不应互相覆盖。

对 \(h=\alpha h_1+\beta h_2\)，两个暴露实际矩为 \((\beta,\alpha)\)。所以在同步匹配假设下，这个二维 raw span 中没有非零的共同全核湮灭测试。取 \(h_1-h_2\) 虽使完整源矩 \(1-1=0\)，两色矩仍为 \((-1,1)\)，不会分别消失。

另一种合法选择是分别截成 \(\chi_j=h_j1_{A_j}\)，再取 \(\chi_1+\chi_2\)。它确实属于全部颜色的全核湮灭空间，但每个 \(\langle q_*,\chi_j\rangle=0\)。将不同测试接在不同弧上改变了外部测试场；其法向跳跃必须保留，见 §5。

## 4. 原完整控制机制：单位矩具体流到哪里

这是 M2 §§3–4、J1/J2 以及 C4 所重建的主要正面内容。取
\[
\Pi=\sum_\ell c_\ell\delta_{y_\ell},\quad \langle\Pi,p\rangle=1,\qquad
f_0\in C_c^\infty(B_0),\quad f_C\in L^2(C),
\]
\[
H=S\Pi-S_{\rm vol}f_0-\sum_CS_{\rm vol}(1_Cf_C),\qquad
LH=-\Pi+f_0+\sum_C1_Cf_C. \tag{C1}
\]
这是一个全局势。L² 体源给壁邻域的 \(H^2_{\rm loc}\)，值和梯度迹跨接口相配；全核投影不必紧支于胞腔内部。它在 \(E\) 纯出射，点极离所有壁／闭胞腔有正距离。令 \(t_C=H|_{B_C}\)。

先用完整三源，再用胞腔 Green，得到
\[
P(H):=\langle\mu_*,H\rangle
=1-\int_{B_0}pf_0-\sum_C\int_Cpf_C,
\]
\[
\langle\mu_j,H\rangle=P(H)+\sum_{C\in\mathcal C_j}\int_Cv_Cf_C,
\qquad
\int_Cv_Cf_C=-\int_{A_C}q_*H-\int_{B_C}b_Ct_C,
\]
\[
P(H)+\sum_C\int_Cv_Cf_C+\sum_C\int_{B_C}b_Ct_C=0,
\]
\[
\boxed{1=\int_{B_0}pf_0+\sum_C\int_C(p-v_C)f_C-\sum_C\int_{B_C}b_Ct_C.} \tag{C2}
\]
每个 \(p-v_C=S\mu_j|_C\) 仍由整张原 \(\Gamma_j\) 的实际源实现；没有自由 Runge 密度替换、没有删去 Hankel 正则部分。

令
\[
W=W_1+W_2-W_*=p-S\sigma,\qquad
\sigma=\mu_1+\mu_2-\mu_*=-\sum_Cb_Cds_{B_C}.
\]
X0 中 \(W=v_C\) 于各胞腔、在共同材料内为零。对全局 \(f\in C_c^\infty(\Omega)\)，\(h=-S_{\rm vol}f\)，原 J1 是
\[
\boxed{\int_\Omega fp=\sum_C\int_Cfv_C+\sum_C\int_{B_C}b_Ch.} \tag{J1}
\]
用局部 H² 及完整迹的逼近可扩到全局 L² 源，并可另加分离的核心点原子。将 \(f=-\Pi+f_0+\sum1_Cf_C\) 代入恰得 (C2)，原点极的**数学源矩为 −1**，不是 +1。J1 不是第二份独立物理约束。

完整实核对共轭封闭，故 \(\int_Cv_Cf=\int_Cv_C\mathsf P_Cf\)。定义
\[
M_V^2=\sum_C\|v_C\|_2^2,\qquad M_B^2=\sum_C\|b_C\|_{L^2(B_C)}^2.
\]
J2／M2 的成本为
\[
\left|\int fp\right|
\le M_V\left(\sum_C\|\mathsf P_C f\|_2^2\right)^{1/2}
+M_B\left(\sum_C\|h\|_{L^2(B_C)}^2\right)^{1/2}. \tag{J2}
\]
固定实际对的两个常数有限，没有跨几何上界。核心控制若使全部埋藏迹为零且无胞腔强迫，则 \(\int pf_0=1\)、\(P(H)=0\)；非零归一化被精确抵消。只有紧子弧小、遗漏端点集中、或只消两个实际模式，都不满足 J2 的假设。

**完整 Fredholm 修正。** 控制后 \(H(v)=0\) 不自动成立。切色前须额外支付每个顶点
\[
\int_{B_0}\Phi_k(v,y)f_0(y)dy+\sum_C\int_C\Phi_k(v,y)f_C(y)dy=0,
\]
或保留相应端点修正。固定每胞腔的完整实核基，选开暴露弧内测试 \(\psi_{Ca}\)，使
\[
M_{C,ra}=\langle N_C\phi_{Cr},\psi_{Ca}\rangle
\]
可逆。设 \(r_{Cr}=\langle N_C\phi_{Cr},H1_{A_C}\rangle\)，
\[
d_C=\sum_a(M_C^{-1}r_C)_a\psi_{Ca},\qquad
\chi=H|_\Sigma-\sum_Cd_C.
\]
这使 \(\chi|_{A_C}\) 延零于 \(B_C\) 与整个核相容。实际同步匹配却给
\[
\langle q_*,d_C\rangle=a_C^Tr_C=\int_{A_C}q_*H,\qquad
\langle q_*,\chi\rangle=0.
\]
对 \(H=h_j\)，本色 \(r_C=0\)，**另一颜色的修正总配对恰为 1**。全核修正不是只处理两维相位，也没有一个已证的小修正范数。

**光学正量同样支付了体源。** 把 \(\bar p\) 锐切到 \(A_C\) 会有端点跳跃，不属于 \(H^{1/2}\)。合法截断 \(f_{C,\varepsilon}=\eta_{C,\varepsilon}\bar p\) 后，若
\[
b_{Cr}(\varepsilon)=\langle N_C\phi_{Cr},f_{C,\varepsilon}\rangle,
\qquad \mathfrak f_{C,\varepsilon}=-\sum_rb_{Cr}(\varepsilon)\phi_{Cr},
\]
则 \(Lh_C=\mathfrak f_{C,\varepsilon}\)、\(\operatorname{Tr}h_C=f_{C,\varepsilon}\) 可解，保留完整核自由度。全部实际体配对之和趋于 \(F_{\rm old}(d)=F(d)/c_k\)，其虚部为 \(k\|F\|_2^2>0\)。没有证明这些测试或体源一致有界。原升举的完整强迫为
\[
L(\eta\bar p)=\bar p(\Delta\eta-2ikd\cdot\nabla\eta).
\]
这项正光学量由全核共振体项承担，不会在改用共轭配对后变成免费正平方。

## 5. 全外圈、接口及原导数：交叉配对必须保留的对象

对原包围圆 \(C_R\)，完整出射 DtN 的全部整数模为
\[
\eta_n=k\frac{H_n^{(1)\prime}(kR)}{H_n^{(1)}(kR)},\quad
\Im\eta_n=\frac{2}{\pi R|H_n^{(1)}(kR)|^2},\quad n\in\mathbb Z.
\]
它对双线性配对对称，**不是 Hermitian 自伴**。若 \(h\) 出射，
\[
\Im\int_{C_R}\bar h\,\partial_rh
=4\sum_{n\in\mathbb Z}\frac{|h_n(R)|^2}{|H_n^{(1)}(kR)|^2}
=k\|F_h\|_2^2.
\]
原总场的条件是
\[
(\partial_r-\Lambda_{\rm out})U_*=g_p:=(\partial_r-\Lambda_{\rm out})p,
\]
不能删掉 \(g_p\)。

对分片测试 \(h_E,h_C\)，取 \(Lh_E=F_E,Lh_C=F_C\)，合法共同 \(A\) 值 \(f\)，全部 \(B\) 值 \(t_C\)，外圈 \(g_h=(\partial_r-\Lambda_{\rm out})h_E\)。M2(5.1) 的完整原场身份为
\[
\boxed{\int_{C_R}(h_Eg_p-U_*g_h)+\int_{E_R}U_*F_E
+\sum_C\int_Cv_CF_C+\sum_C\int_{B_C}b_Ct_C=0.} \tag{G}
\]
法向跳跃在这个双线性身份中乘原零值而消失；这不意味着它在 Hermitian 能量中消失。

具体地，全核修正后的齐次场 \(z_E,z_C\) 取共同 \(A\) 值 \(\chi\)、零 \(B\) 值，仍有
\[
\gamma_C=\partial_{\nu_*}z_E-N_Cz_C,\qquad
\boxed{k\|F_{z_E}\|_2^2=\Im\sum_C\langle\gamma_C,\bar\chi\rangle.} \tag{E}
\]
总弱配对定义为
\[
\langle\partial_{\nu_*}z_E,w\rangle_\Sigma
-\sum_C\langle N_Cz_C,w1_{A_C}\rangle_{\partial C};
\]
只用于合法完整端点相容迹。加任意完整核向量改变 \(\gamma_C\)，却不改变 (E) 的配对。

M3(5.3) 另对 \(Z=z_E\) 于 \(E\)、\(Z=z_C\) 于各胞腔、共同材料内为零，写完整分布源
\[
\langle\Lambda_Z,\eta\rangle
=\langle\partial_{\nu_*}z_E,\eta|_\Sigma\rangle
-\sum_C\langle N_Cz_C,\eta|_{\partial C}\rangle,\qquad LZ=\Lambda_Z,
\]
并得到
\[
\langle\Lambda_Z,p\rangle=-F_{z_E}(-d)/c_k=-\langle q_*,\chi\rangle=0.
\]
这项 **AUTHOR** 身份与 (E) 的可能正值相容：指定方向的双线性矩不是整圈 Hermitian 通量。本件后文不需要把此作者增补当作已审前提。

**原波导数保留全部体项和埋藏法向。** 令 \(D_e=e\cdot\nabla-ik(e\cdot d)\)，则 \(D_ep=0\)，\(g=D_eV\) 出射，远场 \(ik\,e\cdot(\theta-d)F(\theta)\)。零壁上 \(\tau=Jn,\kappa=\operatorname{div}n\) 时
\[
g=(e\cdot n)b,\qquad Ng=-\kappa(e\cdot n)b+(e\cdot\tau)\partial_\tau b-ik(e\cdot d)b.
\]
M2 的两个准确连接为
\[
\sum_C\langle\gamma_C,(e\cdot\nu_*)q_*\rangle
=\sum_C\langle N_Cz_C,((e\cdot n_C)b_C)1_{B_C}\rangle,
\]
\[
\sum_C\int_C(D_ev_C)f_C
=\sum_C\int_{B_C}\{(e\cdot n)b_C N_CH+\kappa(e\cdot n)b_Ct_C
-(e\cdot\tau)t_C\partial_\tau b_C+ik(e\cdot d)b_Ct_C\}.
\]
\(D_ev_C\) 一般不属于零 Dirichlet 核，故 \(\mathsf P_Cf_C=0\) 不杀掉其体配对。若增加外部强迫或外圈控制，还须保留 \(\int_{E_R}gF_E\) 和相应完整外圈项。只在两个实际出射场的**双线性** Wronskian 中外项为零；Hermitian 交叉通量不为零。

M2 同时保留的严格符号也不是两壁反号。定义
\[
\mathscr H_j(e)=\int_{\Gamma_j}(e\cdot\nu_j)(e\cdot\tau_j)
\Im(\bar q_j\,\partial_{\tau_j}q_j)\,ds .
\]
完整原壁力与导数辐射，在当前规范下为
\[
\int_{\Gamma_j}\nu_j|q_j|^2=-2k^2\int_{S^1}(d-\theta)|F(\theta)|^2d\theta,
\qquad
\mathscr H_j(e)=k^3\int_{S^1}[(e\cdot\theta)^2-(e\cdot d)^2]|F(\theta)|^2d\theta .
\]
所以 \(\mathscr H_j(d)<0\)，但完整胞腔的取向给 \(\mathscr H_*=\mathscr H_j\)，是相同负值。若
\(M_\Gamma(o)=\int_\Gamma(x-o)\cdot\nu\,|q|^2ds\)，膨胀式保留
\(M_\Sigma(o)-M_{\Gamma_j}(o)=2k^2\int_{Q_j}|U_j|^2>0\)。
一般几何截止的应力式还有
\[
\frac12\int_{\partial C}(X\cdot n_C)|b_C|^2
=\int_C\left[
\left(\operatorname{sym}DX-\tfrac12\operatorname{div}X\,I\right):
\Re(\nabla v_C\otimes\overline{\nabla v_C})
+\tfrac{k^2}2\operatorname{div}X\,|v_C|^2\right].
\]
不能把储能差或无定号应变项删除后套进交叉式。这些是 C4 核对 M2 使用的范围，不把 C 的原应力稿升为自己新作的独立验收。

同样，任何 \(ph\) 测试带
\[
L(ph)=p(Lh+2ikd\cdot\nabla h-k^2h).
\]
若用形变／尺度来选择测试，实际 \(q_j\) 也须更新。作为不冻结源的参照，既有 L11 的**严格嵌套**接口令 \(w=U_D^k1_{\Omega\setminus\overline D}\)，\(\widehat w(\xi)=\int w(x)e^{-i\xi\cdot x}dx\)，有旧规范响应
\[
R_\lambda=(\lambda^2-k^2)\widehat w(\lambda\theta)
-\Delta Q_D(\lambda,\lambda\theta)+\Delta Q_\Omega(\lambda,\lambda\theta),
\quad Q_j^\lambda(\xi)=\int_{\Gamma_j}q_j^\lambda(y)e^{-i\xi\cdot y}ds,
\quad\Delta Q_j=Q_j^\lambda-Q_j^k
\]
此处 \(j=D,\Omega\)，并不把该嵌套响应式无改动移用到非嵌套双色域。不能冻结 \(\Delta Q_j\)；固定 \(k\) 的物理缩放响应乘 \(c_k\)，参考频率 \(\lambda\) 的当前规范响应乘 \(c_\lambda\)。本次没有改变 \(k,d,p\)、实施形变或增加测量。

## 6. 实际执行所提联合使用：完整 sesquilinear 身份

本节是对上述已审机制的 advisory 极化。它回答两个测试独立选取后，矩阵信息停在哪一步。

### 6.1 一般交叉式：每一个未定项都列出

对两套测试 \(h_a,h_b\)（\(a,b=1,2\)）使用同一个完整域分解。各域 \(Lh_a=f_a\)，共同暴露迹 \(\chi_a\)，埋藏迹 \(t_{a,C}\)，法向跳跃 \(\gamma_{a,C}\)，外圈控制 \(g_a\)。定义
\[
J_{ab}=\sum_C\langle\gamma_{a,C},\overline{\chi_b}\rangle,\qquad
B_{ab}=\sum_C\langle N_Ch_{a,C},\overline{t_{b,C}}\rangle,
\]
\[
\mathcal V_{ab}=\int_{E_R}(\overline{h_b}f_a-h_a\overline{f_b})
+\sum_C\int_C(\overline{h_b}f_a-h_a\overline{f_b}),\quad
\mathcal O_{ab}=\int_{C_R}(\overline{h_b}g_a-h_a\overline{g_b}).
\]
分开在 \(E_R\) 和每个完整胞腔做 Green，再加总，给
\[
2i\mathcal R_{ab}(R)+\mathcal O_{ab}
=\mathcal V_{ab}+J_{ab}-\overline{J_{ba}}-B_{ab}+\overline{B_{ba}}, \tag{X}
\]
\[
\mathcal R_{ab}(R)=
4\sum_{n\in\mathbb Z}\frac{h_{a,n}(R)\overline{h_{b,n}(R)}}{|H_n^{(1)}(kR)|^2}.
\]
这里 \(\mathcal R(R)\) 是全圆出射 DtN 的正型；若 \(g_a=g_b=0\)，则
\(\mathcal R_{ab}=k\int_{S^1}F_a\overline{F_b}\)。
一般有外圈强迫时不能把它直接叫实际场的出射远场 Gram。若 \(\chi,t\) 不能分别合法切开，应使用未切开的完整边界 Green 配对；不得在 (X) 中单独定义非法弱迹积。

符号可从 \(a=b\) 检查：全局齐次测试没有接口跳跃时，外圈正通量等于负的埋藏壁虚通量；零 \(B\) 值的分片齐次测试则回到 (E)。

### 6.2 对两个 raw 点极的结果

\(h_1,h_2\) 在所有胞腔和 \(E\) 齐次、跨 \(A\) 值与法向连续；其极点均在未积分的 \(B_0\)。因此 (X) 恰成为
\[
\boxed{k\int F_{h_a}\overline{F_{h_b}}
=-\frac{B_{ab}-\overline{B_{ba}}}{2i},\quad
B_{ab}=\sum_C\int_{B_C}\overline{h_b}\,N_Ch_a.} \tag{X1}
\]
这不是零：右边有所有埋藏**测试法向**，不是只有 \(b_C\) 的原源矩。一个颜色的全核法向湮灭不使 \(N_Ch_a\) 成为核法向，也不使 \(\overline{h_b}N_Ch_a\) 的任一颜色部分消失。

其全模态 Gram 还可精确写为
\[
F_{h_a}(\theta)=c_k A_a(\theta),\quad
A_a(\theta)=\sum_\ell c_{a\ell}e^{-ik\theta\cdot y_{a\ell}},\quad
A_a(-d)=1,
\]
\[
k\int F_{h_a}\overline{F_{h_b}}
=\frac14\sum_{\ell,m}c_{a\ell}\overline{c_{bm}}\,
J_0(k|y_{a\ell}-y_{bm}|). \tag{X2}
\]
此式没有对同一点极的奇异自能作非法求值；它直接来自整圈远场积分，完整 \(J_0\) 保留。它是任何这种数学点极的辐射 Gram，不是新的实际源约束。

同步匹配下，该 \(2\times2\) Gram 甚至严格正定：若某线性组合远场零，Rellich 与去掉有限点极后的连通解析继续使组合在全部 \(B_C\) 上零；§3 的两色矩表遂迫两个系数都零。**正定并不形成秩矛盾。** 没有已付结论要求两个独立数学测试的远场成比例。两件实际散射场远场相同，不能移植为任意伴随测试空间的秩一。

### 6.3 把原实际源真正放进 Hermitian 配对

不能从 (P2) 宣称 \(\int h_a\bar q=1\)。准确式为
\[
\int_\Gamma h_a\bar q
=\sum_\ell c_{a\ell}\left[\bar p(y_{a\ell})
+\frac i2\int_\Gamma J_0(k|x-y_{a\ell}|)\bar q(x)\,ds_x\right].
\]
等价的全外圈 Green 式是
\[
\boxed{\int_\Gamma h_a\bar q
=F_{h_a}(d)/c_k-2ik\int_{S^1}F_{h_a}\bar F.} \tag{X3}
\]
它对 \(\Gamma_1,\Gamma_2,\Sigma\) 均保留对应完整实际源。右端共同，是因为原实际远场共同，不因为任意出射测试有固定 Hermitian 原矩。直接共轭 (P2) 会同时共轭 \(q\)、\(h\) 和基本解，不能留下出射 \(\Phi\) 后删掉 \(iJ_0/2\)。

也可把 \(s=V-p\) 与 \(h_1,h_2\) 一起放进 (X1)，得到三场的正半定辐射 Gram。此时全部埋藏迹为
\[
t_s=-p,\qquad N_Cs=b_C-ik(d\cdot n_C)p,
\]
\[
B_{s,a}=\sum_C\int_{B_C}\overline{h_a}\,[b_C-ik(d\cdot n_C)p],
\qquad B_{a,s}=-\sum_C\int_{B_C}\bar p\,N_Ch_a.
\]
这些就是原源及入射项；不能只保留其中的单位双线性矩。对角项恢复原光学恒等式，非对角项是 (X3) 的完整交叉版本。由 Gram 作 Schur 补或 Cauchy–Schwarz 得到的正半定矩阵是真实必要关系，但原 Green 身份已逐项支付它；没有独立的反号、秩上界或定量上界。

### 6.4 切色／全核修正后的极化已经在旧能量身份内

这里的实际相容空间是
\[
\mathcal Y=\{\chi\in H^{1/2}(\Sigma):
(\chi1_{A_C},0\text{ on }B_C)\in H^{1/2}(\partial C),\
\langle N_C\phi,\chi1_{A_C}\rangle=0\
\text{ 对全部 }C,\phi\in E_C^\mathbb C\}.
\]
取 \(\chi_1,\chi_2\in\mathcal Y\)，包括 §3 的独立切色迹；\(z_{a,E}\) 是外域 \(H^1_{\rm loc}\) 出射解，\(z_{a,C}\in H^1(C)\) 为局部齐次解，模整个 \(E_C^\mathbb C\) 唯一。固定线性选择（可用完整核正交补选规范）后，(X) 给
\[
\boxed{k\int F_{z_a}\overline{F_{z_b}}
=\frac{J_{ab}-\overline{J_{ba}}}{2i}.} \tag{X4}
\]
这恰是 M2(4.9) 对 \(\alpha z_1+\beta z_2\) 的极化，不是额外的源条件。任意完整核加法在每个交叉项中也被 \(\chi_b\) 的全部实核矩消掉；没有靠选择核自由度抹去辐射的余地。

同时原同步匹配给
\[
\int_\Sigma q_*\chi_a=0,\qquad \int_\Sigma\bar q_*\chi_a=0,
\]
因为 \(q_*\) 及 \(\bar q_*\) 都在同一完整实核法向空间的复化中。于是
\[
F_{z_a}(-d)=0,\qquad
F_{z_a}(d)/c_k=2ik\int F_{z_a}\bar F.
\]
第二式保留两实相的源信息，但它就是 (X3) 在已湮灭源上的限制。它不推出整个 \(F_{z_a}\) 为零，(X4) 右边仍是未知的完整跳跃配对。

J1 本身是线性源恒等式，并不单独规定任意 Hermitian Gram。准确说法是：**J1／完整三源身份支付非零源矩；M2 的完整 Green／能量身份支付极化后的全部非对角通量。** 不能混淆这两种配对，再声称其差剩下一个未被支付的正数。

### 6.5 两种有限矩阵都没有新增排除

第一，令 \(\lambda_C=L(\xi_C1_C)=-N_C\xi_C\,ds_{\partial C}\)，\(\xi_C\in E_C^\mathbb C\)。C3 后到补记重建了
\[
S\lambda_C=-\xi_C1_C,\qquad
\langle\lambda_C,S\lambda_D\rangle=0,\qquad
\langle\mu_*,S\lambda_C\rangle=0
\]
的完整 X0 矩阵。用共轭核向量同样成立。它对每个完整核向量都成立，甚至在挑选实际系数前成立；这些零延拓的远场本来就是零，不能把该 null matrix 与 (X2) 的点极辐射矩阵认成同一个矩阵。

第二，两个单位测试给一个更容易误当作新结果的迹 Gram。记
\[
M_{B,j}^2=\sum_{C\in\mathcal C_j}\|b_C\|_2^2>0,\qquad
t_a=(h_a|_{B_C})_C\in\bigoplus_C L^2(B_C).
\]
由 §3 两个原源矩表，对所有 \(\alpha,\beta\) 直接有
\[
\boxed{\|\alpha t_1+\beta t_2\|^2
\ge\frac{|\alpha|^2}{M_{B,2}^2}
+\frac{|\beta|^2}{M_{B,1}^2}.} \tag{X5}
\]
证明只是投影到分色向量 \(\bar b_1,\bar b_2\)；在按原索引的直和空间两者正交。矩阵写法是迹 Gram 减相应正对角矩阵为半正定。它把 C3 的 B21 两个成本合在一个矩阵内，**属于旧源矩的 Riesz／Cauchy–Schwarz 重写，不算进展**。没有已证的反向小上界，也没有能用远场范数控制完整埋藏迹的稳定逆估计。

## 7. 隐藏共同流体为何改变联合使用

一般完整几何允许 \(\mathcal H=Q_1\cap Q_2\ne\varnothing\)。各自胞腔及其完整核仍保留，不能删除 \(\mathcal H\)。但同数据只识别 \(E\) 上的场，不能令 \(\mathcal H\) 内 \(U_1=U_2\)。

三个改变必须分开：

1. X0 的单一 \(V\) 不再自动存在于 \(O\)。\(W_1+W_2-W_*\) 在隐藏共同流体上是 \(U_1+U_2\)，不是其中任一个实际场。以它代 \(V\) 做外域能量或原导数的论证会改变内部问题。
2. 若仍写全局源 \(F=-\Pi+f_0+\sum_C1_Cf_C\)，在重叠处 \(LH\) 是所有相关控制之和。在每个 \(C\) 的 Green 体项必须用 \(F|_C\)，而非只用 \(f_C\)。于是除了 \(\sum_C\int_Cv_Cf_C\)，还有明确的交叉量
   \[
   \sum_{C\ne D}\int_{C\cap D}v_C f_D.
   \]
   对第 \(j\) 个完整原源，另色胞腔也不再全在 \(D_j\) 内；\(\langle\mu_j,H\rangle\) 还包含
   \[
   \sum_{D\in\mathcal C_{3-j}}\int_{D\cap Q_j}U_j f_D.
   \]
   逐胞腔的带索引线性 Green 求和可以继续记账，但不能把原 X0 的 (C2) 无改动搬过来。
3. 跨色零延拓矩阵的能量不再由不交支撑消失，而保留
   \[
   \langle L(\xi_C1_C),\overline{\xi_D1_D}\rangle
   =-\int_{C\cap D}\nabla\xi_C\cdot\overline{\nabla\xi_D}
   +k^2\int_{C\cap D}\xi_C\overline{\xi_D}.
   \]
   这是实部不定的重叠 Helmholtz 能量，不是新正耦合。不能以它不为零就宣称排除，也不能把两套隐藏实际场识别后把它删掉。

因此本次 raw/global 能量与全图控制测试的结论只在明确 X0 下判读。上述重叠量是未被旧 X0 证明覆盖的实际未知量，未获得额外符号或小量估计。

## 8. 第一未付步骤、是否值得另派工人

完整极化中实际未定的是
\[
(a_{Cr}),\quad r_{Cr}^{(a)},\quad
t_{a,C},\quad N_Ch_{a,C},\quad
\gamma_{a,C},\quad f_{a,C},\quad
J_{ab},B_{ab},
\]
以及有隐藏流体时的重叠体配对。它们并非可独立指定的物理量；实际系数来自原 \(q_j\)、所有完整原壁及同一 \(p\)。

若想凭 (X5) 排除，必须有独立的原源／完整 Jordan 壁输入，构造某非零 \((\alpha,\beta)\) 并证明真正相反的估计
\[
\|\alpha t_1+\beta t_2\|^2
<|\alpha|^2/M_{B,2}^2+|\beta|^2/M_{B,1}^2.
\]
若想凭辐射排除，则须独立控制 (X) 的**整个**
\[
\frac{\mathcal V+J-J^*-B+B^*-\mathcal O}{2i},
\]
在一个已知非零辐射方向上给出不相容的符号／上界；只估一个交叉项、只取实部或删掉法向／体项均不够。现有原稿没有这种估计，本次也没有找到产生它的独立机制。上面只是明确列出越过旧补偿所需的新证据，**不是把一个相反上界的愿望包装成新问题**。

因此本次第一个已失败步骤可以精确定位为：“因为 \(h_1\) 消一色、\(h_2\) 消另一色，所以 (X1) 的全部 \(B\) 项或 (X4) 的全部 \(J\) 项消失／具有所需反号。”其前件控制的是 \(N_C\phi\) 与测试值的有限矩，结论却涉及另一测试的完整法向或法向跳跃；M2(4.7)、(4.9)、(6.5)–(6.6) 及 C3/C4 已把这些欠项展示出来。

本件的有用新增内容是把“两个独立测试”的线性矩、Hermitian Gram、完整原源交叉项及旧 null matrix 明确区分，定位为什么没有秩矛盾；不是新增实际排除类。没有足够新的原物理输入支撑一个具体工人题目，故不建议另派工人重证极化、(X5) 或 J1/J2。

C093–C095 的正面机制在此作为**完整补偿基准**：真实有限材料的原单位平面响应、局部 section 与联合自洽度数确实能支付非局部加载。它说明“测试可自由选”不能替代“原源不可补偿”的定理。本次只读既有正面接口图，不把三维例当二维事实，不作物理构造，也不因其存在断言二维连通目标为假。若未来有新条件，必须明确使用单一完整 Jordan 壁承载全部实际源，并保留其真实响应更新；这次极化没有提供该条件。

## 9. 完整阅读账本

原件均从上述固定镜像及固定树读取。表中路径相对于 research/CB2D_UNIQUENESS/rounds/；Git blob 固定实际正文，不表示数学接受。没有读其他项目、外部历史库或旧默认分支。

| ID | 精确路径 | Git blob | 本次实际读取 |
|---|---|---|---|
| M1 | R012/results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md | bfa97573d2a58480458303a6982ffa1d06a13209 | 全文，尤其 §§1–4、P1 的有限几何、端点构造、两色完整源与光学体项；末尾另读补齐。 |
| M2 | R012/results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md | 219d14521d4d3de601b63b2438fe49476962263c | 全文 1–351；第一次合并输出有截断，后单文件完整编号重读。 |
| J | R012/results/COORDINATOR_JOINT_CONTROL_IDENTITY_002.md | e6d7bdc08d138364d36ba81547bb1b4ef1b5204f | 全文 1–84，含光滑／核心点源类、J1/J2、分片源及 X2 限制。 |
| C3F | R012/results/frozen/C_003/FIRST_REPORT_003.md | 59775e46f790458b1505450b1a63d614fd82b1cc | 全文；其首次对象及 BO 阅读边界。 |
| C3R | R012/results/frozen/C_003/RECONSTRUCTION_003.md | a069e0bbf683f73eca3db4048437b3ab44618264 | 全文；初次输出中段截断，另读 175–215、206–270 补齐 §4 的 Fredholm 与伴随公式。包含原圆盘诊断，但本件没有执行计算或把它作双壁实例。 |
| C3L | R012/results/frozen/C_003/LATE_INPUT_ADDENDUM_003.md | 59417ac2c36626d50b47d68f48bf54acb570c1f1 | 全文 1–250；首次 Git 读取的 promisor 传输失败，按同一固定镜像／对象重试成功；第一次文字限额截断后再完整读取。含 B1–B21，不含 M2。 |
| C4F | R012/results/frozen/C_004/FIRST_REPORT_004.md | bcb46bfbe6991b2969fa1c0261defc032c89e350 | 全文；M2/J 的准确对象、同一 C、自己新增诊断的等级。 |
| C4R | R012/results/frozen/C_004/RECONSTRUCTION_004.md | 7ff14e8c736150516cb43073763d776268e42320 | 全文 1–506，按 1–220、221–470、471–506 连续读取。 |
| M3 | R012/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md | 0dc110248e0908d4618c6be9f56adcb231a56d13 | 第一输出有中段截断；明确补读 105–225，覆盖 §§3–5 及 (5.3)；已显示并读 1–104、后部 §§6–9。没有把未完整重读的 §6 连续段声称全文；使用的新 (5.3) 始终 AUTHOR。 |

M1、M2、J 的原审查绑定 SHA256 分别为
146788e1286ffc57fe726da54a1550c43962f84b11f56dd99d00ec6c3097e97d、
568d67cda164917e2dbd17cfe9e4b50606f4e56ea29d2a785ad6af460b3cffec、
2a5a38d13667177989c9f66cecf71e426a7f7fc2b31dcee6571ad821db8f8e01。
M3 实际读取对象的 SHA256 为 d3e54acf1af87dce1916da1bfc2b9620f01760f06a186e8f8cd30b32b39d7c92。其余原审查 SHA 见 M3 §1；本次用固定 Git blob 逐项定位，不把抄录 hash 当新数学核验。

| 当前入口／既有地图 | 本次阅读与使用边界 |
|---|---|
| PROBLEM.md、expert_guidance/GUIDANCE.md | 固定二维目标与当前指导已读。helper cwd 无 PROBLEM，随即读取同一项目根的给定文件，没有自立目标。OPERATOR 读当前偏好与启动段；长历史输出部分截断，未以未显示旧阶段指令作依据。 |
| literature/notes/planar_positive_history_coverage.md | 读正面机制表、补录讨论及 E10–E12，另读完整来源／读取账本段 91–141。最初大输出截断；只把实际显示及后续定向读取计入范围。用 E12 定位本次全部原件。 |
| literature/notes/history_r017_interfaces.md | 定向读 L1–L3、L11 及对应范围讨论；完整读取 102–124 的新旧远场规范表。R001/R011/R017 的历史基线不在本次重新全链审查。 |
| literature/notes/c093_c095_positive_interfaces.md | 全文，按 1–65、66–末补齐初次截断。只用正面机制和完整补偿基准；未另开三维原证明阅读。 |
| 原树目录 | 使用固定树 ls-tree 定位 R012/results 的精确文件，再定向 show；较宽初次目录输出只作定位、不算正文阅读。未搜索外部 archive。 |

本次没有重读此前 311 行 mixed_source_free_boundary_applicability.md，也没有重做其源／覆盖接口；该任务已由 main 保留。本件不介入 max 的 W、max3 的 gate、max2 的 M exit、sub2 的宏观评估或 sub3 的联合无穷源任务。
