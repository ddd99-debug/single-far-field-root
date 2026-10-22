**C137：缺失基础、原审查与两项 N 探针的源预算接口**

sub56；2026-10-21 UTC（完成时本地日期为 2026-10-22）；SOURCE_READING_ONLY / UNIQUENESS_ONLY。同一助手定向续读，供 main 在自然边界交给 n13、a12。原 packet002 的 **correct 保持历史高可信**；本卡不是新原生 fact、重新验收或两探针的新证明。固定 k、d、系数一的 p、FF4、完整壁/流体/全部核保持不变。

**原正面结果。** C137 对一个固定的非空共焦双椭球参考壳构造事先确定的全核测试 \(\ell_0\)，并在明确的全局光滑映射邻域内证明
\[
\ell_0(p)=1,\quad \ell_0(G_0E_0)=0,\quad
|\ell_0(g_e^F)|\le\varepsilon_{\rm src}(F)\|e\circ F\|_{L^2(\Omega_0)},\quad
\|U_-^F[p]\circ F\|_{L^2(\Omega_0)}\le A_*(F),\quad
\varepsilon_{\rm src}(F)A_*(F)\le\tfrac12<1.
\]
响应界在同远场假设之外独立取得。完整物理再现把任何假想 \(g_e^F=p\) 的壳场识别为这个实际原 p 响应，产生 \(1\le1/2\)，故该邻域内两障碍的完整复远场不同。允许参考及实际壳共振，不固定实际核维数，不删除非辐射模。原审还接受了特定非共焦、至少三重共振族及其 \(1/4\) 预算；当前两探针不消费该构造，本次未读 Lemma 7 证明正文。

旧卡已读 final STATEMENT、packet002 P137–370/Lemmas 3–6 和 ACCEPTANCE。本次新增 **P1–136 的基础正文、实际原审及请求/返回绑定、真实首轮错误与修订**；旧 Lemmas 3–6 仅为下列导数、空间和常数接口回读，没有重证。

**固定来源与真实原审。** 所有历史原件仅从本项目 `materials/rethlas-history-20261021/repository.git` 读取，提交固定为 `99e34bc1c748dda09f0130ed9220dc87be4813da`。以下记

`H=research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/`；
S、P、D 分别为 H 下 `STATEMENT_PACKET_002.md`、`PROOF_PACKET_002.md`、`DEPENDENCIES_PACKET_002.md`，行号均对应这些固定 blob。

实际原审正文为 `H/review_002/ACTUAL_RESPONSE.json` 与 `NATIVE_VERIFICATION.json`，本次全文读且核对两者结构化内容相同。原 run 为 `20261015T040241Z_62bfffa4d9dc`；请求登记于 04:02:41 UTC，响应绑定于 04:08:37 UTC。原审明确逐序检查全部七条引理及主定理：认可 Lemmas 1–2 的完整谱/迹常数/全 DtN/完整级数出射性/外逆，Lemma 3 的真实微分交织及 \(\ell_0(p)=1\)，Lemmas 4–5 的普通参考 L2 投影、两个法向/面积因子和 128、26、14 常数，Lemma 6 的完整非齐次原 p 载荷及独立预算。`critical_errors=[]`、`gaps=[]`、`repair_hints=""`，verdict **correct**，明确不延伸到任意嵌套几何，也不是数值或 Lean 证书。

| 原件 | 字节数 | SHA256（本次对固定镜像字节核对，与原绑定一致） |
|---|---:|---|
| S | 10617 | `62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4` |
| P | 57762 | `143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38` |
| D | 13611 | `6916a8250edb5eae750db415598632d9221f6a576310c4c15ce26d30530302c5` |
| review_002/REQUEST.json | 82959 | `f753750a274ed52a9f7ea64bc178407faeb2cafcb43ecbddf3a2ac662c25f4e8` |
| review_002/ACTUAL_RESPONSE.json | 2042 | `f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121` |
| review_002/NATIVE_VERIFICATION.json | 2084 | `99420d6bd71fe07ecd6d3be2f148a02d277c5384d24b09ec807b09adcac0630a` |

原 REQUEST 的 `statement` 与 S 精确相同，`proof` 恰为 P、连接串 `\n\n# Exact submitted dependency boundary\n\n`、D。本次全文读五份绑定：`REQUEST_BINDING.json`、`NATIVE_REQUEST_BINDING.json`、`NATIVE_RETURN_BINDING.json`、`RESPONSE_BINDING.json`、`FINAL_PACKET_BINDING.json`。原提示仅登记 Windows 换行转换后精确匹配，`native_prompt_exact_logical_bytes=false`；完整运行 log 未导出，backend identity 为 UNKNOWN。另读 `PACKET_BINDING_CHECK_002.json`、`FINAL_DELIVERY_BINDING.json`，仅作来源核对。没有以 ACCEPTANCE、作者附录或散列替代原审。S/P/D 冻结的 “pending” 标头早于这个 bound correct。

首轮 `review_001/ACTUAL_RESPONSE.json` 及其 `NATIVE_RETURN_BINDING.json`、`CORRECTIONS_AND_FAILURES.md`、`REPAIR_002.md` 本次全文读。首轮 run `20261015T034829Z_009ff7db7299` 确为 **wrong**：仅给同心两球不足以推出 \(\alpha_i=0\)，共加参数 A 会使定义的 \(K_A=\Delta_{\mathbb S^2}+A\Delta\)，原特殊 P/Q 未同步改变。packet002 特殊球参考显式固定 \(c=0,\alpha_i=0,s_-=\rho^2,s_+=4\rho^2\)，同步 \(\ell_0,\Psi,M_0,M_1\) 和后续阈值；一般共焦部分仍保留任意原参数和实际特征多项式。同一实际域的谱隙/外逆不因这种参数表示变化，但不能凭“两球相同”沿用未同步定义的 K/P/Q。首轮“无其他错误”不算子定理接受，第二轮检查的是完整修订稿。作者修订另明确：(3.2) 无体源版本限于齐次 Helmholtz 壳场，一般零迹函数另有体源。本次没有重作特殊族反检验或构造。

**测试 \(\ell_0\) 与实际密度。** 参考为 \(y=x-c\)，
\[
D_s^0=\{\textstyle\sum_i y_i^2/(s+\alpha_i)<1\},\quad s_-<s_+,\ s_-+\alpha_i>0,\quad
\Omega_0=D_+^0\setminus\overline{D_-^0}.
\]
固定非空球 \(B\Subset D_-^0\)、\(x_0\in B\)、\(\overline{D_+^0}\subset B_R(c)\)，记 \(O_0=B_R(c)\setminus\overline{D_-^0}\)。在复 \(L^2(\Omega_0)\) 上，\(A_0=-\Delta\)，域 \(H^2\cap H^1_0\)，完整 \(E_0=\ker(A_0-k^2)\)，\(m=\dim_{\mathbb C}E_0\)。原构造是
\[
K_0=\sum_{i<j}(y_i\partial_j-y_j\partial_i)^2+\sum_i\alpha_i\partial_i^2,\quad
P_0(z)=\det(zI-K_0|_{E_0}),\quad Q_0=\partial_v^{2m}P_0(K_0),\quad v\perp d,\ |v|=1,
\]
\[
\gamma=(2m)!(-k^2)^m,\qquad \ell_0(f)=(Q_0f)(x_0)/(\gamma p(x_0)).
\]
当 \(m=0\)，\(P_0=Q_0=\gamma=1\)。\(Q_0\) 阶数至多 \(4m\)；\(\ell_0\) 是点上有限微分评价，作用于该点附近光滑函数（定义上 \(C^{4m}\) 足够），不是任意 L2/H2 上已证明有界的点测试。实际对象是 p 及在 B 光滑的层势。这个作用空间说明不另声称原文证明了点测试的 Sobolev 界。[S15–22,48；P157–203]

原文先证明真实微分保持性 \(K_0E_0\subset E_0\)，再用同一 z 的两项相关源及全空间 gluing 证明 \(K_0G_0z=G_0(K_0z)\)。右端密度是实际 \(r_{K_0z}=\partial_{\nu_+^0}(K_0z)\)，不是任意压缩矩阵给的自由密度，也未声称 \(K_0r_z=r_{K_0z}\)。随后才用全 E0 上的 Cayley–Hamilton 消去 \(G_0E_0\)。抽象 \(\Pi K\Pi\) 的特征多项式不能代付该真实微分/密度交织；原文不宣称 \(K_0E_F\subset E_F\)。[P165–196,285]

测试层势时，
\[
\Psi(z)=\ell_0[\Phi_k(\,\cdot-z)]
=\sum_{|\beta|\le4m}\frac{c_\beta}{\gamma p(x_0)}
\partial_x^\beta\Phi_k(x_0-z),\qquad \Phi_k(x)=e^{ik|x|}/(4\pi|x|).
\]
高阶导数作用于观测变量 x 的分离核，\(\nabla_z\Psi\) 至多再加一阶；没有对法向密度取 \(4m\) 阶导数或要求 \(4m\) 阶边界迹。[P198–201,287–296]

**空间与两项误差。** F 是保定向全局 \(C^\infty\) 微分同胚，在 \(\overline B\) 及 \(S_R\) 的邻域恒等；\(\delta=\|F-\mathrm{id}\|_{C^4(\mathbb R^3)}\)，即 0–4 阶全空间 sup 最大值，导数用欧氏多线性算子范数。H2 范数为函数、梯度、完整 Frobenius Hessian 的 L2 平方和。壳 L2 是参考普通 dy，不是 Jdy 或远场范数。[S26,77；P218]

实际 \(D_\pm^F=F(D_\pm^0),\ \Omega_F=F(\Omega_0)\)，
\[
E_F=\{e\in H^1_0(\Omega_F;\mathbb C):(\Delta+k^2)e=0\ \text{弱成立}\},\quad
q_e=\partial_{\nu_-^F}e,\quad r_e=\partial_{\nu_+^F}e,\quad g_e^F=S_+^F r_e\ \text{于 }D_+^F .
\]
这里两法向均为对应材料指向流体的方向；两个密度属于同一完整壳场。[S77–81]

| 对象 | 精确作用空间与意义 |
|---|---|
| \(\Pi_0\) | 普通 \(L^2(\Omega_0,dy)\) 到完整 \(E_0\) 的正交投影；非选定谱簇/移动核 |
| \(R_0\) | \(L^2(\Omega_0)\to H^2\cap H^1_0\)；每个 \(\lambda_j\ne k^2\) 系数除以 \(\lambda_j-k^2\)，整个 E0 上置零 |
| \(G_0,G_F\) | 在整个 \(H^2\cap H^1_0\) 上定义，在共同 B 上是光滑层势；G0 不只定义在核上 |
| 法向密度 | \(H^{1/2}(\partial\Omega_0)\subset L^2(dS_0)\)；估计仅用固定 C_tr 的 L2 法向迹界 |
| PDE 残差 | \((A_0-A_F)u\in L^2(\Omega_0)\)，先由 R0 回到 H2，再取法向迹；无 H−1 替换 |
| 外部弱问题 | \(V=\{w\in H^1(O_0):\operatorname{Tr}_{\Gamma_-^0}w=0\}\)，全 H1 范数；V′ 为反对偶，配对第一变量线性、第二变量共轭线性 |

令 \(D=DF,J=\det D,B_F=D^{-1}D^{-T},T_F=JB_F\)（矩阵 \(B_F\) 与外部弱算子 \(\mathcal B_F\) 分开），
\[
A_F=-J^{-1}\operatorname{div}(T_F\nabla),\quad
b_j=J^{-1}\sum_i\partial_i(J(B_F)_{ij}),\quad
d_A(F)=\|B_F-I\|_{\infty,\mathrm{Frob}}+\|b\|_{\infty,\mathrm{Eucl}},
\]
\[
(A_0-A_F)u=(B_F-I):D^2u+b\cdot\nabla u,\qquad
\|(A_0-A_F)u\|_2\le d_A(F)\|u\|_{H^2}.
\]
S87 未另写 L∞ 的域下标；(5.4) 所需是 \(\Omega_0\) 上系数界，全空间 \(\delta\) 给共同上界；外部形式则另需整个 O0 的 T/J 界。若 \(\delta\le1/2\)，原文支付 \(d_A\le128\delta,\ \|T_F-I\|_{\infty,\mathrm{op}}\le26\delta,\ \|J-1\|_\infty\le5\delta\)。仅到 F 的二阶导数进入此 PDE 估计；C4 是原定理统一充分范数，不据此自行将整定理降阶。[P209–253]

对完整实际 \(e\in E_F\)，\(u=e\circ F\in H^2\cap H^1_0\) 且 \(A_Fu=k^2u\)。\(A_F\) 不在普通 L2 被当成自伴；A0 的自伴性给 \(f=(A_0-A_F)u\perp E_0\)，因此
\[
u=\Pi_0u+R_0(A_0-A_F)u,\quad
g_0=\operatorname{dist}(k^2,\operatorname{spec}A_0\setminus\{k^2\})>0,\quad
\|R_0\|_{2\to2}\le g_0^{-1},\quad
\|R_0\|_{2\to H^2}\le C_R=C_\ell[1+(1+k^2)/g_0].
\]
若 \(C_\ell d_A\le1/2\)，则 \(\|u\|_{H^2}\le C_{\rm reg}\|u\|_2,\ C_{\rm reg}=2C_\ell(1+k^2)\)。实际域各自的定性光滑性确保可操作；统一常数来自参考域吸收，不来自移动谱隙。[P11–69,213–251]

在每张完整壁，真实法向与面积同时给
\[
(\partial_{\nu_F}e)(Fy)dS_F=J|D^{-T}\nu_0|^2\partial_{\nu_0}u\,dS_0.
\]
外壁 \(a_F=\nu_+^0\cdot T_F\nu_+^0\)，\(|a_F-1|\le26\delta,\ |a_F|<14\)，
\[
G_Fw(x)=\int_{\Gamma_+^0}\Phi_k(x-Fy)a_F(y)\partial_{\nu_+^0}w(y)\,dS_y.
\]
内外法向仍来自同一 e；内壁材料法向与壳外法向反号，原分布源为 \(q_e\delta_{\Gamma_-^F}-r_e\delta_{\Gamma_+^F}\)。在 B 上 \(G_Fu=g_e^F\)，完整 (5.3) 为
\[
\ell_0(g_e^F)=\ell_0((G_F-G_0)u)+\ell_0(G_0R_0(A_0-A_F)u).
\]
第一项完整计入核/法向/面积变化，第二项完整计入参考 PDE 残差。原 (5.4) **分别取绝对值**：
\[
\begin{aligned}
|\ell_0((G_F-G_0)u)|&\le C_{\rm tr}\|\Psi(F\cdot)a_F-\Psi\|_{L^2(\Gamma_+^0,dS_0)}\|u\|_{H^2},\\
|\ell_0(G_0R_0(A_0-A_F)u)|&\le C_{\rm tr}\|\Psi\|_{L^2(\Gamma_+^0,dS_0)}C_Rd_A(F)\|u\|_{H^2}.
\end{aligned}
\]
\[
\varepsilon_{\rm src}(F)=C_{\rm reg}C_{\rm tr}
\left[\|\Psi(F\cdot)a_F-\Psi\|_{L^2(\Gamma_+^0)}
+\|\Psi\|_{L^2(\Gamma_+^0)}C_Rd_A(F)\right].
\]
这是直接核/系数上界，不是组合泛函的最优范数或待证源距离。[S83–100；P263–304]

**独立原 p 响应与常数。** B 的恒等邻域保证同一测试区域仍在实际内材料中；\(\delta_{\rm geom}\) 另保证外源核与 x0 分离。S_R 的恒等 collar 保证 \(F(B_R)=B_R\) 及外球法向/面积/完整 DtN 不变；不能仅固定测试点，或仅固定球面值而省掉原邻域假设。[S13,39–48,77；P287,314]

完整 \(\Lambda^{\rm out}:H^{1/2}(S_R)\to H^{-1/2}(S_R)\) 保留全部 \((l,m)\)。球面范数用 S_R-正交归一球谐，平方权重 \([1+l(l+1)/R^2]^s\)。Lemma 2 从完整径向公式、正系数平方展开和完整级数层势实现证明出射性；\(\|\Lambda^{\rm out}\|\le C_\Lambda=1+1/R+k\)，实二次型非正、虚二次型对非零迹严格正，**没有关于 l 的一致正下界**。参考 \(\mathcal B_0:V\to V'\) 的形式为体积分 \(\nabla w\cdot\nabla\bar v-k^2w\bar v\) 减完整外 DtN 配对。coercive shift、紧质量项、Fredholm 化约、完整虚部及真实连通外域唯一延拓支付 \(M_{\rm ext}=\|\mathcal B_0^{-1}\|_{V'\to V}<\infty\)。[P71–155]

实际 total field 使用完整非齐次载荷
\[
F_p(v)=\langle(\partial_R-\Lambda^{\rm out})p,\operatorname{Tr}_Rv\rangle,
\]
因为只有 U−p 出射。拉回体积形式为 \(T_F\nabla w\cdot\nabla\bar v-k^2Jw\bar v\)，故
\[
\|\mathcal B_F-\mathcal B_0\|_{V\to V'}\le C_{\rm ext}\delta,\quad
\|F_p\|_{V'}\le L_p,\quad
A_*(F)=\frac{M_{\rm ext}L_p}{1-M_{\rm ext}C_{\rm ext}\delta}.
\]
完整 V 逆先控制全 H1 响应，再限制到壳 L2；保留原单位幅度/相位/全部球谐。分母条件外，原文不给这个 Neumann 上界。\(D_+^F\) 的正问题存在性用它自己的外域 Fredholm/唯一性，未继承内障碍 M_ext，也无需外障碍响应预算。[P314–341]

| 固定量 | 精确定义/依赖 |
|---|---|
| \(C_\ell,C_{\rm tr}\) | N 为固定 \(\overline{\Omega_0}\) 上光滑场，在两张壁等于壳外法向；\(n=\max(1,\|N\|_\infty),d_N=\max(1,\|\operatorname{div}N\|_\infty),h=\|H_{\partial\Omega_0}\|_\infty\)；\(C_g=2hd_N+4h^2n^2,\ C_\ell=\sqrt{(5+C_g)/2},\ C_{\rm tr}=\sqrt{d_N+2n}\)。P36–62 用积分分部支付。 |
| \(C_R,C_{\rm reg}\) | 如上，仅固定全谱补隙 g0。 |
| \(\delta_{\rm geom},M_0,M_1,S_0\) | \(\delta_{\rm geom}=\min(1/2,\operatorname{dist}(x_0,\Gamma_+^0)/2)\)；在 \(T_{\rm test}=\{\operatorname{dist}(z,\Gamma_+^0)\le\delta_{\rm geom}\}\) 取 \(M_0=\max\lvert\Psi\rvert,M_1=\max\lvert\nabla_z\Psi\rvert\)；\(S_0=\operatorname{area}(\Gamma_+^0)\)。与核奇点距离至少原距离一半。 |
| \(C_{\rm src}\) | \(C_{\rm reg}C_{\rm tr}\sqrt{S_0}(14M_1+26M_0+128M_0C_R)\)，给 \(\varepsilon_{\rm src}\le C_{\rm src}\delta\)。 |
| \(C_S,L_p\) | \(C_S=\|\operatorname{Tr}_R\|_{V\to H^{1/2}}\le R/(R-\eta_R)\sqrt{1+2/\eta_R}\)，\(\eta_R=(R-\max_{\overline{D_-^0}}\lvert x-c\rvert)/2\)；\(L_p=C_S\sqrt{4\pi R^2}[k+C_\Lambda\sqrt{1+k^2}]\)。 |
| \(M_{\rm ext},C_{\rm ext}\) | 固定完整外逆范数与 \(C_{\rm ext}=26+5k^2\)；M_ext 已证有限但未数值求值。 |

精确阈值是
\[
\widehat C=\max(1,C_{\rm src}),\quad\widehat L=\max(1,L_p),\qquad
\boxed{\delta_*=\min\left\{\delta_{\rm geom},\frac1{256C_\ell},
\frac1{2M_{\rm ext}C_{\rm ext}},\frac1{4\widehat C M_{\rm ext}\widehat L}\right\}>0.}
\]
四项分别支付核分离/几何小量、\(C_\ell d_A\le1/2\) 吸收、外逆 Neumann 余量、严格源预算。于是 \(A_*\le2M_{\rm ext}L_p\)，\(\varepsilon_{\rm src}A_*\le C_{\rm src}L_p/(2\widehat C\widehat L)\le1/2\)。常数由固定参考、k/d/v、测试球/点、外球、所选 N 和范数决定；不含目标距离或未知实际场范数。这是正的符号阈值，不是测得远场差的数值下界。[S28–73；P360–366]

**变化域与 C070 的边界。** 固定同一参考和测试，在全部满足 \(\delta\le\delta_*\) 的 F 之间，\(\Pi_0,R_0,g_0,\ell_0,C_\ell,C_{\rm tr},C_R,C_{\rm reg},C_{\rm src},M_{\rm ext},L_p,\delta_*\) 保持不变；实际 E_F 可变化，全部模保留。\(a_F,d_A,\varepsilon_{\rm src},A_*\) 依赖所选 F，更换拉回须重核。改变参考域、分离距离/球或几何类时，原文没有跨这些选择的一致界；参考核、补隙、曲率/迹、分离核、外逆常数须重核。对一件任意固定光滑、完整外域连通的实际障碍，正问题逆有限不等于任意变化域族的一致预算，更不支付源小量。全局光滑 F 保留参考拓扑，没有覆盖一般带柄 CB 的免费化归。

只比较已完成 C070 卡 `HISTORY_SOURCE_C067_C072_SCREEN.md` 的真实紧族预算：固定模板/支撑/保护分离区、C3 与逆 Lipschitz 界给可容许 C2 紧闭包，极限保留连通外域；完整 outgoing 形式算子范数连续与每个极限可逆，再给统一全逆。其实际相位裕量还配合固定单室的近实一维谱逼近和漏片面积趋零。这个正面成果完整保留，但未证明“小容量缺陷”自动提供那些几何闭包输入或 C137 组合误差界。此处沿用本人已读 C070 原 S/P/review 后的卡，不重推其输运/相位预算或新例子。

**n13 消费边界。** 选用 C137 非空共焦参考时，实际 \(\ell_0\)、全参考投影/约化逆、固定完整外逆均可沿用；“非空”本身不使任意非共焦参考拥有该测试。新问题是以小容量缺陷替换全局小映射。C137 没有证明容量控制 \(d_A\) 的 L∞ 系数范数、外部 \(V\to V'\) 算子差或实际壁源的 L2 测试误差；失去共同 F 时，固定空间的识别亦须另付。固定参考 g0 可保留，新的域/源转移估计不会因此自动保留。n13 须独立支付完整源误差与原 p 完整响应上界，保持测试区域/核分离/外边界条件；不能将容量直接填入 \(\delta\)，或把单域有限逆当域族统一逆。这是来源未给的接口，不是容量推广不可能的新定理。

**a12 消费边界。** 原光滑映射框架的 (5.3) 已是同一 u 上两项带符号复数之和；(5.4) 使用三角不等式，未利用二项抵消。可沿用完整空间、普通参考投影、\(R_0:L^2\to H^2\)、低阶法向密度、固定核微分和独立原 p 载荷。新增的是组合误差/完整伴随的有效估计及其扩展范围；原 packet 不含该拟议伴随定理，也不能把 \(\varepsilon_{\rm src}\) 当组合算子的精确范数。伴随配对和边界项须在上述 V/V′、L2、迹空间落实，不用抽象矩阵替代真实密度作用，不以外辐射范数控制整个壳。保持原 \(\delta_*\) 内是旧结论复用，超出该邻域的改进须由新估计支付。

两任务共同出口仍是对所需原嵌套对排除完整核中 \(S_+r_e=p\)；原 p 系数一在 \(\ell_0(p)=1\) 与 L_p 中两次使用，不能换成自由辅助输入。一般 CB 连通性如何进入新增限制须由各探针落实；C137 没有完成一般步。C093–C095/R019 的完整源/实际响应反检验继续沿用 main 既有阅读，本次不重构或删掉共同材料。

**实际读取账本。** 本次读 USER_REQUEST、HANDOFF、SOURCES、固定 PROBLEM、当前 GUIDANCE；OPERATOR 仅当前偏好/授权及显示段，不计截断旧历史全文。main 已读两张旧卡的状态按任务告知保留；**本次助手原件阅读不转记为 main 本人阅读**，也未修改主覆盖账本。

- 新读 P1–136；回读 P137–156 以确认 C_S/完整外逆。Lemmas 1–2 基础正文现已完整确认。
- 回读 S1–112 的定义/范数/阈值；此前 final S 全文及与 packet002 S 相同的记录保留，本次另核对 review_002 S 副本相同。
- 回读 P157–203 以确认 \(\ell_0\) 阶数/实际密度交织；P205–253 以确认普通投影/残差范数/128 与吸收常数；P255–304 以确认双壁变换/(5.3) 两项/迹阶；P306–366 以确认完整载荷/collar/阈值。均是既有 Lemmas 3–6 的接口提取。
- 上述原 review_002 两正文/五绑定、review_001 正文/返回绑定、两修订说明及 packet/final 绑定全文读。REQUEST 只解析和核对字节，经过完整字节不登记完整数学阅读。D 正文读 5–20、36–46、64–76，另作标题/关键词定位，不计全文。
- **未读正文：P371–457 的 Lemma 7 构造；P458–647 的后续/嵌入重述**（只定位标题和末行来源提示）。旧 P368–370 仅 Lemma 7 标头起始覆盖。S 特殊族全文沿用既有覆盖，不据本次修订说明追加其证明阅读。C136 原证明、DLMF 外页、原完整运行 log、其他 packet001 证明/旧快照及其余历史库本次未展开。原审对 Lemma 7 的接受按真实范围保留。

唯一写入为本卡。未调用 fact_submit、事实/GM 写入、Goal/角色/模型/账户操作；未读工人私有记忆，未执行数学计算/证书或物理构造，未外部发布。Git/jq/散列仅用于固定项目镜像的文本定位和提交/返回字节绑定。
