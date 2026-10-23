**closureadjoint R6 完整独立审读意见 — ADVICE_ONLY**

执行后端：PHAROS。审读者：native helper sub88。日期：2026-10-23。
对象：AUTHOR c923c7d6ab535a71，workers/closureadjoint/actual_adjoint_round6/，以及完整自然报告 20261023T132334Z。这是冻结 first-H 输出上的完整光学除子诊断审读。

**完整结论：在 R6 实际声明的 outcome (c) 范围内，未发现实质数学缺口。** 它给出精确有符号源公式、已经执行的外壁输运项、原生误差包络和条件性的标量价格；它没有求得冻结实例上的有效非零除子，也没有证明除子为零。两类有符号余量仍未求定，e/4 增广目标可达性、实际物理费用比较、下一步以及无限续用均未由本包建立。作者在 S/P/RESULT、所有账本、自审和自然报告中保持了这一边界。

此结论覆盖整包，不能拆成“某个恒等式通过，因此冻结除子可用”。它也不复审或提升 R4 的条件像空间定理。活跃 R7 的 OUTER-priced tau0 投影与旧余量比较未读取、未重算。

完整阅读范围、原生回读、哈希和排除项见 [阅读／来源／绑定账本](ADJOINT6_WHOLE_READ_SOURCE_BINDING_LEDGER.md)。WHOLE 与 fresh gm_get(c923c7d6ab535a71) 的 evidence 逐字符完全一致，共 57293 字符；SHA-256 为 00e9aa862857cef3323e99ae79f634efc62d93a805759bed8ec1f66d6555d63f。文件完整性不是原生数学接受。

**冻结对象、规范和范数。** 本包始终使用 ac6edaca56e3ddfa 的同一个 D*、B0、有限偶数 n、正 h*、原 f、delta、全部行、路由、反馈及六根。首输出为 B_a，内体未动。原 k,d 和系数一平面波未变。实际法向速度为
\[
v_u(\Psi_{uf}y)=f(y)\nu_0(y)\cdot\nu_u(\Psi_{uf}y),
\qquad V_u=\operatorname{Obs}E_{B_u}^{+}(q_uv_u).
\]
这使用当前外壁的 q_u、完整求解器、法向和物理面积；不是把 q0 免费搬到 B_a。

| 量 | 本包中正确的含义 |
|---|---|
| X | H²(50/k<|x|<52/k) 与完整复 FF4 H²(S²) 的固定直和；体积 Cartesian multiindex 各计一次 |
| Yplus | 同一角向项加更大外环带 46/k<|x|<54/k；限制到 X 的范数至多一 |
| 光学配对 | 完整 FF4 的 L²(S²)，不等于 X，不含体积项及角向一、二阶导数项 |
| e、e0、v0、A0 | 分别为当前与初始完整 X 残差、初始完整响应范数、Re〈V0,R0〉X |
| F_h、F_n | 三列源映射的 ordinary far field，即 FF4/(4pi)；不得与 r_u、tau_u 的 FF4 混同 |
| 壁面 L²、H⁴、C^j | 当前 Sigma_a 的物理面积与诱导协变导数；扩张另带当前 collar 常数 |

原阻尼保持
\[
a=\frac14\,\frac{A_0}{v_0^2}>0,\qquad
R_a=R_0-\int_0^aV_u\,du .
\]
没有按光学 L² 范数重选阻尼。e>0 来自原生首步界；完整远场若为零，出射唯一性使观察残差也为零，故这里 r_a 非零。常数 gamma=k/(16pi²) 与材料朝流体的法向一致。

**光学恒等式与源／路径的完整相关性。** 对实际整壁实速度 g，原生光学定律及实际形导给
\[
\ell_D(E_B^+(q_Bg))
 =2\gamma\operatorname{Re}\langle r,T_B(q_Bg)\rangle_{L^2}
 =\int_{\Sigma_a}b\,g\,dS,
\quad
b=2\gamma\operatorname{Re}\big(q_B\overline{T_B^*r}\big).
\]
共轭线性在配对第一槽。故
\[
\int_{\Sigma_a}b\,v_a\,dS=2\gamma M_a,\qquad
\ell_D(R_a)=\gamma\|r_a\|_{L^2}^2 .
\]
T_B* 用完整角向面积和当前壁面积，无遗漏 Jacobian。M_a 非零足以推出 b 非零；M_a=0 只消去这一测试矩，不能推出 b=0。

令 Q0=||tau0||²L²、chi0=Q0/v0²。R6 的实质是保留阻尼后的复线性泛函
\[
\mathcal A(w)=\langle\tau_0,F_w\rangle_{L^2}
   -\tfrac14\chi_0\langle V_0,\operatorname{Obs}w\rangle_X .
\]
J:X→L²(S²) 是固定观察投影，Qobs=J*J；xi0=(Qobs-chi0 I/4)V0。它是固定 Hilbert 空间的 Riesz 表示，不是一个物理控制逆，也无需 xi0 本身属于物理出射像。C_A=||xi0||X 的精确公式和 C_A≤||tau0||L² 来自 0≤Qobs≤I。此上界没有提供实际逆价或光学正下界。

逐项展开 r_a=r0-a tau0-I_a，保留所有交叉项，得到
\[
\begin{aligned}
M_a&=S_h+T_{\rm path},\\
S_h&=\operatorname{Re}\mathcal A(U_{B_0}-U_D),\\
T_{\rm path}
 &=\operatorname{Re}\langle\tau_a-\tau_0,r_0-a\tau_0\rangle_{L^2}
   -\operatorname{Re}\langle\tau_a,I_a\rangle_{L^2},\\
I_a&=\int_0^a(\tau_u-\tau_0)\,du .
\end{aligned}
\]
这里第二项中的 tau_a 仍含 Delta_tau；二次输运交叉项没有删除。r0、a 与完整源误差有关，不能把它们看作独立的任意误差。S_h 中强制出现 -a Q0，不能只保留初始 FF4 配对。

原生 Lresp 给出的包络
\[
|T_{\rm path}|\le
aL_{\rm resp}\|r_0-a\tau_0\|_{L^2}
+\tfrac12a^2L_{\rm resp}(\|\tau_0\|_{L^2}+aL_{\rm resp})
=E_{\rm path}
\]
成立。p0≤e0 来自完整 X 的精确线性阻尼恒等式再投影，未使用反向范数比较。包络只是上界，不是有利符号。

**完整正 h 源及其误差。** 在原已付 housing C_delta 上，
\[
R_0=\operatorname{Obs}E_C^+
 \left[g_\delta\,dS-\nu_{\rm bg}-\sum_{j=1}^3c_{h,j}\mu_{h,j}\right].
\]
这只对旧 W0 使用已付延拓；没有把新 U_Ba 延入其材料。核积分用于分离的观察域，未把原子测度当作通常 H¹ 壁面数据。kappa(y)=Acal(P_y) 因而给出 S11–S12 的精确有符号表达。每个 aperture 的复质量与零质量 spread 全部保留。

实际系数为
\[
c_h=(A_n-ik\widehat G_h)^{-1}\widehat b_h,
\quad
c_h-c_n=(A_n-ik\widehat G_h)^{-1}
 [(\widehat b_h-b_n)+ik(\widehat G_h-G_n)c_n].
\]
正号正确。归一化 t_h 在该方程中消去，没有成为误差增益。完整正 Gram 支付逆界 2/(kg_K)，但不能为相关源矩定号。全部交叉 Gram 元素、原 unit-plane load、三系数和六个实根方程都在；c_n,3=0 不允许令 c_h,3=0。

将 delta_test_j=Acal(N_h,j-H_n,j)、Htest_j=Acal(H_n,j) 代入，整包保持
\[
\begin{aligned}
M_a={}&s^2\Gamma_\delta+\operatorname{Re}\mathcal A(\epsilon_{\rm src})\\
&-\operatorname{Re}\!\left[
 \mathcal A(B_h)+\sum_j c_{n,j}\delta_{{\rm test},j}
 +\sum_j(c_{h,j}-c_{n,j})(H_{{\rm test},j}+\delta_{{\rm test},j})
 \right]+T_{\rm path}.
\end{aligned}
\]
这包含系数误差乘源列误差的混合项，以及完整背景。由于 Acal 对源复线性，系数在这些和式中不取共轭。不同项的相关性先以等式保留，再作绝对值包络；没有把彼此相关的实际误差替换成可任选符号的量。

S14 的 mass/spread 标量界、sqrt(3) 列因子、物理源点距离及 chart 因子与原生 K0plus、K1plus 一致，给
\[
|S_h-S_n|\le E_h^{\rm test}\le C_AE_{\rm plus}.
\]
原有限 h 门槛与 e≥47e0/64 确实推出所列上界
\[
E_h^{\rm test}/e\le C_A\,\min(32\eta,16)/705 .
\]
它仍是上误差费用。没有根、aperture、背景或归一系数的参数微分；固定曲面 Poisson 核的一阶源点导数不冒充薄管参数可微性。

**半周分解与最新网格更正。** 初始 torus 的 T=diag(-1,-1,1) 对此特定 Cartesian 范数是等距 involution；无需一般旋转不变性。初始 q0、g_delta、完整核的对称性和原 f 的奇性，使 V0、tau0 奇、Acal 消去偶场。因此
\[
L_\delta=J_\delta g_\delta P_{y_\delta}
       +r_\delta E_Cg_\delta,\qquad
L_\delta^-=\tfrac12J_\delta g_\delta(P_{y_\delta}-P_{Ty_\delta}),
\]
以及 S19–S20 的
\[
\Gamma_\delta
=\delta\left[\tfrac34Q_0+\operatorname{Re}\mathcal A(d_\delta)\right],
\quad \|d_\delta\|_{Yplus}\le z_0/4
\]
成立。r_delta 是完整 linked load／Gram 的被动商导数，不能任意调节。其偶部分只在这一初始测试中消去；完整 R0、残差范数、原阻尼定义和路径项始终按未删减数据计算。B_a 不被赋予旧半周对称性。

这里必须明确一个记号细节：R6 S19 所称 “frozen deleted row point” 应按它实际引用的 ac6 S2 理解为**领先项参考点**
\[
\bar y=Y_\delta(\theta_*+\pi,\pi),
\]
并非有限网格中实际被删除的 raw node
\[
y_{{\rm del},n}=Y_\delta(\theta_*+\pi-s/2,\pi-s/2).
\]
S12 的 y_p 则是实际保留 aperture 的端点。把这些点同一化会造成错误；R6 的实际证明没有这样做，因为其有限网格残差仍完整使用 C_Rs³。

已核读 natural133458、correction ce5329a3cb66d161 和 priceR6 S17a–S17b/P16a–P16d。若进一步展开
\[
Q_n=H_n-H_0+s^2D_\delta,
\]
必须保留精确项 s²(D_delta-D_raw,n)。对一个使用该网格恒等式的固定复核，其标量贡献具有
\[
\tfrac12s^3\operatorname{Re}\int_0^1
(\partial_\theta+\partial_\phi)F
(\theta_*+\pi-ts/2,\pi-ts/2)\,dt
\]
的形式。未证实际抵消时，不能用 s⁴+s⁸-only 界替代；也没有已证负号或非零号。

native affc P4.1–P4.3 原已保留 D_s=D_delta+O(s) 及 O(s³)，ac6 P8.1–P8.2 原已支付该余项。R6 S18、S21 与 P10 保持 C_A C_Rs³；不使用 priceR5 的错误增强。因此该更正不产生本 R6 整包的新实质缺口，也不影响 native affc/ac6。上面的参考点措辞是应澄清的记号，不是已发现的漏价证明步骤。所有原稿保留。

**条件价格及第一未付量。** 对 sigma=±1，本包的两种足够条件是
\[
D_\sigma=\sigma S_n-E_h^{\rm test}-E_{\rm path}>0,
\]
或
\[
D_\sigma^{\rm lead}
=\sigma s^2\Gamma_\delta-C_AC_Rs^3-E_h^{\rm test}-E_{\rm path}>0.
\]
它们只充分，不必要。包络含零既不能推出 M_a=0，也不能推出实际符号不利。两种条件在冻结数据上都尚未证明。

若其中一个余量 D>0，则 Cauchy–Schwarz 给
\[
\|b/e\|_{L^2(\Sigma_a)}
 \ge \frac{2\gamma D}{e\,\|v_a\|_{L^2(\Sigma_a)}}.
\]
实标量 profile
\[
f_B=-\frac{\|r_a\|_{L^2}^2}{2M_a}\,v_a
\]
支付恰当符号的光学标量，且任一所列齐次壁面范数满足
\[
\frac{\|f_B\|_N}{e}
 =\frac{(\|r_a\|_{L^2}/e)^2\|v_a\|_N}{2(|M_a|/e)}.
\]
只能使用 ||r_a||L²/e≤1，不能把它置为一。COST_LEDGER 保留当前面积、全部固定阶 profile 导数、逆图和 collar-extension 因子；这些有限线性费用并未与首步后剩余几何、全逆、重图及非线性响应余量比较。实际 D/e 仍需可用大小，裸 M_a≠0 不足以付费。

完整 X 的正角度、源近似和 Gram 正性均没有完成这项有符号比较。P7 的二坐标例只反检验一般 Hilbert 范数推理，不是原题物理反例。b=0 的真实 PDE 分支与相应 raw-distance/e 比较也没有被该例决定。

本次意见保留作者的准确 outcome (c)：完整公式和条件费用通过本次独立审读，冻结有符号量及有效归一化大小尚未解决。没有新增 seed、n、h、delta、Fourier 阶或形变；未将 R49 新资格化成员搬入本实例，未将 R4 或 price 作者稿当作 accepted 前件。没有 Goal 调用、actor、gate/fact_submit、数学计算、凭据／私有记忆访问、外部发布或自动后继；原稿、paused2D 与受保护旧 Goals 保持原状。
