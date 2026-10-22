**实际 L² 伴随像选择：可落实的线性接口与未付的 Gevrey／非线性部分**

2026-10-22 UTC；sub61；execution_backend: PHAROS；**ADVICE_ONLY**。
执行 [本次有界任务](../../tasks/focus-review-1200-20261022/HELPER_ADJOINT_RANGE_GEVREY_SELECTION.md)。本卡是独立来源／架构核对，不是定理包、fact、native acceptance 或 gate 建议。

**判断：L² 控制空间及其定量配对可以在 R2B31 的实际完整算子上落实，无须假设控制逆。** 它还能去掉原证明由弱法导插值产生的一个 1/2 指数损失。谱选择可保留精确实矩、固定支持和完整强 collar 误差。若另行支付真实伴随的固定宽度 Gevrey 估计与归一化乘子，则能供应固定源宽度、纯幂次费用的 Gevrey 控制，优于事后通用平滑的宽度账。**这项 PDE 输入在移动基体上仍未支付；即使暂时给足它，接入 N40 所检验的实际目标预算，仍不能认证小控制及非线性闭合。** 以下把线性转移、条件性正则性和这项费用失败分别写清。R2B31、N40、R2A15 保持作者／未验证范围，新的接口推导也仅是建议。

**固定对象、实 Hilbert 空间与完整转置。** 保留预先固定 k,d、系数一的 p、全部 CB 条件和完整 FF4。采用 R2B31 的实际 D、B、完整偏移面 Σ_a、Σ_2a。记 \(T_0=U_D|_\Sigma\)、\(Q=\partial_NU_D|_\Sigma\)，
\(\ell(z)=\Im\{\langle\Lambda_B^+z,\bar T_0\rangle+\langle Q,\bar z\rangle\}\)。
完整 Green 恒等式给 \(\ell(\gamma_\Sigma E_D^+g)=-\mathcal M(g)\)；目标必须有一个完整齐次出射延拓
\[
 Z\text{ on }G_{B_{3a}},\qquad z=Z|_\Sigma,\qquad
 \ell(z)=0,\qquad M=\|Z\|_{H^1(\mathcal A)},\qquad z_a=Z|_{\Sigma_a}.
 \tag{1}
\]
这里 \(\mathcal A=\Psi(\Sigma\times(-a,5a/2))\)。不把 M 改成控制前像范数或弱残差范数；不把 Z 换成 collar 上的 \(-U_D\)。M=0 取零控制。

在原保护片 \(P\Subset\{q\ne0\}\)、\(q=\partial_\nu U_D\) 内，先固定实 cutoff \(\chi\)，\(0\le\chi\le1\)，\(\operatorname{supp}\chi\Subset P\)，在一块较小非空开片上等于一。以后需要 Gevrey 时，在指定坐标中先选阶 \(s_G>1\) 的同类 cutoff；其宽度和 plateau 均在精度之前固定。设
\[
 \mathsf H=L^2(\Gamma,dS;\mathbb C)_{\mathbb R},\quad
 (u,v)_{\mathsf H}=\Re\int_\Gamma u\bar v\,dS,\quad
 b_\chi=i\chi q,\quad J_\chi=\|b_\chi\|_{\mathsf H}^2>0,
\]
\[
 \mathsf H_0=b_\chi^\perp,\qquad
 \mathcal M(\chi u)=\Im\int_\Gamma\bar q\chi u\,dS=(u,b_\chi)_{\mathsf H},
 \qquad Y=H^{1/2}(\Sigma_a;\mathbb C)_{\mathbb R}.
 \tag{2}
\]
以实际面积的 Laplace--Beltrami 谱定义 Y。若 \(\Lambda_\Sigma=I-\Delta_{\Sigma_a}\)，则实 Riesz 映射
\[
 J_Y:Y\to Y'=H^{-1/2}(\Sigma_a;\mathbb C)_{\mathbb R},
 \quad J_Yy=\Lambda_\Sigma^{1/2}y,\quad
 [f,J_Yy]_{\mathbb R}=(f,y)_Y,\quad
 [f,\lambda]_{\mathbb R}=\Re\langle f,\bar\lambda\rangle .
 \tag{3}
\]
括号内的分布作用延拓**双线性**积分；共轭写在第二槽，能量和谱范数用 Hermitian 积。以上均作为实空间；矩只有一个实条件，不是复线性余维一。

对任意 \(\lambda\in Y'\)，取 R2B31 P1–P2、P8–P9 的完整 incoming 场
\[
 (\Delta+k^2)v_\lambda=-\lambda\delta_{\Sigma_a},\quad
 v_\lambda|_\Gamma=0,\quad
 [v_\lambda]=0,\quad
 [\partial_{N_a}v_\lambda]_{\rm out-in}=-\lambda,\quad
 a_\lambda=\partial_\nu v_\lambda|_\Gamma .
 \tag{4}
\]
它等于 \(S_{\Sigma_a}^-\lambda-E_D^-[(S_{\Sigma_a}^-\lambda)|_\Gamma]\)，其中核为 \(e^{-ik|x-y|}/(4\pi|x-y|)\)。完整原壁反应和面源都保留。固定外逆与正分离给
\[
 \|v_\lambda\|_{H^1(\text{固定截断外域})}
   +C_j^{-1}\|a_\lambda\|_{H^j(\Gamma)}
 \le C\|\lambda\|_{Y'}\quad(j\text{ 每次固定}),
 \quad
 [\gamma_{\Sigma_a}E_D^+g,\lambda]_{\mathbb R}
   =\Re\int_\Gamma g\bar a_\lambda .
 \tag{5}
\]
后一式的 Green 配对使用 \(E_D^+g\) 和 \(\bar v_\lambda\) 两个出射场，不对非辐射总场 U 假用无穷远消项。

由 (5) 定义 \(T:\mathsf H_0\to Y\)：
\[
 [Tu,\lambda]_{\mathbb R}=\Re\int_\Gamma\chi u\bar a_\lambda .
 \tag{6}
\]
P8 的 j=0 界使右边是 \(Y'\) 上有界泛函，故由反身性给唯一 Tu；对光滑 u 它就是 \(\gamma_{\Sigma_a}E_D^+(\chi u)\)。这是**实际分离观察算子的 L² 连续完备化**。没有断言任意 L² Dirichlet 数据在贴原壁处都有 H¹ 解；那个更强断言不需要。最后选出的控制本身光滑，使用的是通常完整出射解。

直接由 (2)–(6)，其 Hilbert 转置为
\[
 T^*y=\Pi_0(\chi a_{J_Yy})
     =\chi(a_{J_Yy}-ic_{J_Yy}q),\qquad
 \Pi_0f=f-\frac{(f,b_\chi)_{\mathsf H}}{J_\chi}b_\chi,
\]
\[
 c_\lambda=
 \frac{\Im\int_\Gamma\chi^2\bar q\,a_\lambda\,dS}
      {\int_\Gamma\chi^2|q|^2\,dS}\in\mathbb R,\qquad
 |c_\lambda|\le J_\chi^{-1/2}\|\chi a_\lambda\|_2
 \le C_\chi\|\lambda\|_{Y'}.
 \tag{7}
\]
即 \(T^*=J_{\mathsf H_0}^{-1}T'J_Y\)，不能遗漏目标 Riesz 映射。P8 的 j=1 界和固定 \(\chi,q\) 使 \(T^*:Y\to H^1(\Gamma)\cap\mathsf H_0\) 有界；紧嵌入 \(H^1(\Gamma)\Subset L^2(\Gamma)\) 因而给 T 紧。无需借用未经证明的 L² 全外域边界定理，也无需假设其像闭。

**面积核对。** 若 \(dS=\omega(x)\,dx\)，(7) 的分母是 \(\int\chi^2|q|^2\omega\,dx\)，分子也含同一个 \(\omega\)。到普通坐标 L² 的等距映射是 \(u\mapsto\sqrt\omega\,u\)，矩向量变成 \(i\chi q\sqrt\omega\)。若反而直接选不加权坐标 L² 且仍用 \(g=\chi u\)，转置与矩向量都含 \(\omega\)，投影分母会含 \(\omega^2\)；那是另一个控制范数。不能混用它与 (7)，也不能把 \(\chi^2\) 改成 \(\chi\)。

**L² 定量配对真的接上了；导数损失的位置可辨认。** 写
\[
 L=\|\lambda\|_{Y'},\qquad
 \eta_2=\|T^*J_Y^{-1}\lambda\|_{\mathsf H}
       =\|\chi(a_\lambda-ic_\lambda q)\|_2 .
 \tag{8}
\]
在 \(\chi=1\) 的固定小壁片，\(y=v_\lambda-ic_\lambda U_D\) 有零值迹、法导的局部 L² 范数至多 \(\eta_2\)，且完整壳层 H¹ 范数至多 CL。用 R2B31 P15–P16 的同一真实小球零延拓／面源修正，源的 \(H^{-1}(Q)\) 范数是 \(O(\eta_2)\)，修正 \(w_0\) 的 H¹ 范数也是 \(O(\eta_2)\)。于是 P20 的同一组完整跨壁／壳层链直接给
\[
 \|y\|_{H^1(V)}\le C L^{1-\beta}\eta_2^\beta,\qquad
 \beta=2^{-n}.
 \tag{9}
\]
这里 n 计全部实际三球步数；\(\eta_2\le CL\) 支付加回修正与弱化链指数。原 P13 先用 \(H^{-s}\) 与 \(H^s\) 插值得到 \((\eta_sL)^{1/2}\)，原 P21 才是 \(\beta_s=2^{-(n+1)}\)。因此**在相同 plateau、球与链下**，(9) 的 \(\beta=2\beta_s\)。改变片／路径必须重新付常数和链数，不能借此声称最佳传播指数。

另一条保守核对也成立：在 plateau 内固定 \(P_0\Subset P\)，旧空间
\(\overline{C_c^\infty(P_0;\mathbb C)}^{H^{m+2}(\Gamma)}_{\mathbb R}\cap\ker\mathcal M\)
连续嵌入 \(\mathsf H_0\)，且其算子等于 T 与该嵌入的复合，故 \(\eta_s\le C\eta_2\)。取 P0 版的常数／指数，旧配对可转到 L² 对偶范数，保留较差指数。正确方向是
\(\|f\|_{H^{-s}}\le C\|f\|_2\)，不是反向；单凭弱范数小不能省掉 P13。(9) 之所以可以省，是**新的实 Hilbert 转置本身就是 L² 小量**，不是把旧弱观察冒称 L²。

R2B31 P22–P23 对任何实 c 都保留
\[
 [z_a,\lambda]_{\mathbb R}
  =\Re\int_{\Sigma_{2a}}
       (Z\,\partial_N\bar y-\partial_NZ\,\bar y)-c_\lambda\ell(z).
 \tag{10}
\]
最后一项因 (1) 的精确兼容消失。目标迹界 P3 与 (9) 因而给
\[
 |[z_a,\lambda]_{\mathbb R}|
 \le C_{\rm pair}M L^{1-\beta}\eta_2^\beta
 \quad\text{对每个 }\lambda\in Y'.
 \tag{11}
\]
这支付了本次所问的 L² 配对接口；不是另设一个与控制逆等价的假设。其输入仍是已读 R2B31 的作者证明机制，本卡不赋予 native 真值。

**谱选择的实际价格。** 令 \(\mathcal Y=\overline{\operatorname{Ran}T}\subset Y\)。由 (11)，每个 \(\ker T^*\) 元素都与 \(z_a\) 正交，故 \(z_a\in\mathcal Y\)。不需要声称 T 在整个 \(\mathsf H_0\) 单射：cutoff 外本就有零空间。仅在 \((\ker T)^\perp\) 和 \(\mathcal Y\) 取非零实奇异系统
\[
 T\phi_j=\sigma_j\psi_j,\quad T^*\psi_j=\sigma_j\phi_j,\quad
 z_j=(z_a,\psi_j)_Y\in\mathbb R.
\]
按**奇异值** \(\sigma_j\ge\alpha>0\) 截断，不把 α 与 \(\sigma_j^2\) 的阈值混用：
\[
 u_\alpha=\sum_{\sigma_j\ge\alpha}\frac{z_j}{\sigma_j}\phi_j
   =T^*w_\alpha,\quad
 w_\alpha=\sum_{\sigma_j\ge\alpha}\frac{z_j}{\sigma_j^2}\psi_j,\quad
 \lambda_\alpha=J_Yw_\alpha,
\]
\[
 g_\alpha=\chi u_\alpha
    =\chi^2(a_{\lambda_\alpha}-ic_{\lambda_\alpha}q),\quad
 r_\alpha=z_a-Tu_\alpha .
 \tag{12}
\]
紧性使保留的和有限。P8 给 \(g_\alpha\in C_c^\infty(P)\)，支持始终在固定 \(\operatorname{supp}\chi\) 内，\(\mathcal M(g_\alpha)=0\) 精确成立；没有事后平滑／矩修补。将 \(\lambda=J_Yr_\alpha\) 代入 (11)，利用
\((z_a,r_\alpha)_Y=\|r_\alpha\|_Y^2\) 和
\(\|T^*r_\alpha\|\le\alpha\|r_\alpha\|_Y\)，得到
\[
 \|r_\alpha\|_Y\le C_{\rm pair}M\alpha^\beta.
 \tag{13}
\]
Rüland–Salo §4 的谱选择提供这个结构；其原有界／非共振定理未被直接套到本题。

粗界确为 \(\|u_\alpha\|\le\alpha^{-1}\|z_a\|_Y\)、
\(\|\lambda_\alpha\|_{Y'}\le\alpha^{-2}\|z_a\|_Y\)。但这里 (11) 还可少损失一个 M/Δ 幂次。对每个频带 \([t,2t)\)，令 v 为 \(z_a\) 的该谱投影；(11) 给
\[
 \|v\|_Y^2\le C_{\rm pair}M(2t)^\beta\|v\|_Y .
\]
在 \(t=2^j\alpha\) 上分别以 \(t^{-2}\)、\(t^{-4}\) 加权求平方和，几何级数在 \(0<\beta<1\) 收敛，得到
\[
 \|u_\alpha\|_{\mathsf H}\le C_\beta C_{\rm pair}M\alpha^{\beta-1},
 \qquad
 \|\lambda_\alpha\|_{Y'}\le C_\beta C_{\rm pair}M\alpha^{\beta-2}.
 \tag{14}
\]
例如两个平方常数可分别取
\(2^{2\beta}/(1-2^{2\beta-2})\)、
\(2^{2\beta}/(1-2^{2\beta-4})\)。这是针对本配对的上界核算，不是引用原文已有的 Gevrey 结论或最优性。

取已经固定的完整观察算子常数 \(C_{\rm obs}\)：R2B31 P27–P28 给
\[
 \|E_D^+g_\alpha-Z\|_{X_{m,\tau}}
 \le C_{\rm obs}\|r_\alpha\|_Y .
 \tag{15}
\]
其依据是差场在 \(G_{B_a}\) 恰等于 \(E_{B_a}^+(-r_\alpha)\)，完整原 collar 与 Σ_a 正分离。若消费者还要求 C127／R2A15 的固定复特征球邻域上**全 FF4** 的 sup，固定大球上的完整 Green 表示把同一外解的 H¹／弱法导迹映到该 sup，仍由 \(\|r_\alpha\|_Y\) 控制；把大球、k、该复紧集和外逆常数并入 \(C_{\rm obs}\)。两个 X 须先落实为这些公共完整观察域，不能仅凭同名识别。输出复宽 τ 与下文源宽度是不同对象。

令 \(R_\Delta=\max\{1,C_{\rm obs}C_{\rm pair}M/\Delta\}\)，选
\(\alpha=R_\Delta^{-1/\beta}\)。则完整强误差不超过 Δ，而
\[
 \|g_\alpha\|_2\le C M R_\Delta^{1/\beta-1},\qquad
 \|\lambda_\alpha\|_{Y'}\le C M R_\Delta^{2/\beta-1}.
 \tag{16}
\]
常数含 \(C_\beta,C_{\rm pair}\) 及 cutoff；\(\|z_a\|_Y\le C_zM\) 也由实际目标 collar 支付。

**剩余的是哪一项 PDE 输入。** 在同一指定坐标、固定阶 \(s_G>1\) 下，支持函数作零延拓，采用前卡范数
\(\|f\|_{s_G,\rho;2}=\sup_\gamma\rho^{|\gamma|}\|\partial^\gamma f\|_{H^2}/(\gamma!)^{s_G}\)。
它在固定缩宽 \(0<\rho'<\rho\) 后控制 R2A15 的具体类：由二维 \(H^2\hookrightarrow L^\infty\)、\(\gamma!\le|\gamma|!\) 及每阶 n+1 个多重指标，
\[
 \sum_\gamma\frac{(\rho')^{|\gamma|}}{(|\gamma|!)^{s_G}}
       \|\partial^\gamma f\|_\infty
 \le C(1-\rho'/\rho)^{-2}\|f\|_{s_G,\rho;2}.
\]
本机制精确需要
\[
 \|\chi^2(a_\lambda-ic_\lambda q)\|_{s_G,\rho_0;2}
 \le C_G\|\lambda\|_{H^{-1/2}(\Sigma_a)}
 \quad\text{对全部 }\lambda,\quad \rho_0>0
 \tag{17}
\]
且 \(\rho_0,C_G\) 在所声称的几何／目标族上共同有效。(17) 是完整分离 incoming 面源的局部正则性，不是控制逆假设；P8 的各阶 \(C_j\) 没有阶乘预算，不能代替它。若 (17) 另行成立，(12)、(16) 才给
\[
 \boxed{\ \|g_\alpha\|_{s_G,\rho_0;2}
       \le C C_G M R_\Delta^{\,2/\beta-1}\ }\ .          \tag{18}
\]
R2A15 的完整自然报告及 S／RESULT 只确认：指定固定实际球片有作者给出的解析 conormal／完整核估计；移动局部 Gevrey 图球的 M1 及核版本仍缺。本卡未读其 P、未把固定球片论证推广为 (17) 的移动体版本、也未代做 sub62 的 primary PDE 调查。

几何变量还须正确归一化：
\[
 h=-\Re(g/q),\quad r=\Im(\bar qg),\quad
 g=-qh+ir/\bar q,\quad \int_\Gamma r\,dS=0,\qquad
 \widehat r_{\rm phys}=4\,\omega r/\omega_{\rm ref}.     \tag{19}
\]
因 C127/N37 的系数为 i/4，不能漏 4；参考面积比也不能漏。要把 (18) 变成实际 h 和参考 profile 的同类界，还须 q、1/q、面积密度、参考密度倒数及所用坐标／逆坐标具有定量 Gevrey 界。乘积在共同缩小的
\(\rho_*=c\min(\rho_0,\rho_q,\rho_{\rm area},\rho_{\rm chart})>0\)
上给 \(B_G:=\|h\|_G+\|\widehat r_{\rm phys}\|_G\le C_{\rm mult}\|g\|_G\)。
仅有光滑 q、避零下界或 C⁶→C¹ 图稳定性不足；令 q 本身作坐标也未自动支付度量、面积和坐标运输。全部支持、Jχ、q 下界、cutoff／图册宽度、局部边界 collar、源到原壁距离、全外逆／实际原 p 载荷、目标 a、路径／覆盖、完整观察域均进入常数。移动基体必须共同支付这些量。

**与通用平滑相比，改善是固定源宽度，不是已获非线性闭合。** 设 \(\varepsilon=\Delta/M<1\)，忽略仅固定的常数，保留相同 cap 与链的 \(\beta_s=\beta/2\)。比较 [已完成供应卡](GEVREY_TARGET_SUPPLY_INTERFACE.md) 的明确方案：

| 供应方法 | 认证的源 Gevrey 范数上界 | 认证的源宽度 |
|---|---|---|
| 旧 Sobolev 控制后通用平滑 | \(CM\varepsilon^{-(1/\beta_s-1)}\) | \(c\varepsilon^{1/\beta_s}\) |
| 用阶 \(1<s_0<s_G\) 核强保固定宽度 | 上行价格再乘 \(\exp[C\varepsilon^{-1/(\beta_s(s_G-s_0))}]\) | 固定；系数类另须满足 |
| 本次实际伴随像选择，**条件于 (17)、(19) 的乘子界** | \(CM\varepsilon^{-(2/\beta-1)}=CM\varepsilon^{-(1/\beta_s-1)}\) | 固定 \(\rho_*>0\) |

所以同链核算中，直接 L² 观察省下的 1/2 正好抵消选取伴随系数的额外逆奇异值成本；逐频带估计又避免前卡粗 \(\alpha^{-2}\) 账多付一个 M/Δ 幂次。表格均是选定方案的**上界证书**，不是对最优控制的比较定理。固定宽度可使条件性非驻相选频保持
\(N\gtrsim\rho_*^{-1}[\log(2+CB_G/\zeta)]^{s_G}\)；
把 profile 除以 \(B_G\) 后，实际响应幅度仍是 \(a_{\rm phys}=\lambda_{\rm step}B_G\)，不能删掉这个成本。

实际目标必须继续用
\[
 T_0=U_D|_\Sigma,\quad Q=\partial_NU_D|_\Sigma,\quad
 d_B=\Im(\bar Q\Lambda_B^-T_0),\quad
 \mathcal P=\frac{k}{16\pi^2}\|F_{E_B^+T_0}\|_2^2,
\]
\[
 \sigma_0=\mathcal P\,d_B/\|d_B\|_2^2,\quad
 z=-T_0-Q\sigma_0,\quad
 Z=E_B^+z=U_B-U_D-E_B^+(Q\sigma_0)\text{ on }G_B .
 \tag{20}
\]
非零 T0 而 \(d_B=0\) 时这个修正不可用；T0=0 用零目标。向内完整延拓仍是独立前件。N40 保留的 N39 作者预算为
\[
 M_a\le C_I(a)\mathcal A_0^{1-\vartheta(a)}e^{\vartheta(a)},\qquad
 e=\|z\|_{H^{1/2}(\Sigma)},\qquad
 \vartheta(a)=\frac{\log(2b/(b+3a))}{\log2},
\]
\[
 \mathcal A_0=C_0[A_B+A_D+\mathcal P A_D^3/\|d_B\|_2^2],
 \quad 0<a\le b/6,\ b\le g_*/8 .
 \tag{21}
\]
其中 \(A_D=4M_0L_0/[1-M_0(26+5k^2)t_0]\)，分母须为正，\(A_B=M_BL_B\)；都是各自完整原源和全外逆预算，不是新控制逆。该标量分母、C_I(a)、源几何和共同宽度常数没有消失。

只为比较证书，把 (8) 的 L² 起点接到 N40 **同一**自适应链，可用
\(\beta_2=2\beta_{\rm ad}\)。由其原式直接得
\[
 \beta_2\le\frac{a}{b-a}\le\frac{6a}{5b}
    <\frac{2a}{b\log2}\le1-\vartheta(a).
 \tag{22}
\]
所以即便新的 L² 控制上界，取 \(\Delta=\kappa e\) 并代入 (21)，其 e 指数
\(1-(1-\vartheta)/\beta_2\) 仍为负。条件性 Gevrey 上界 (18) 的该指数更为
\[
 1-\frac{2(1-\vartheta)}{\beta_2}
   =1-\frac{1-\vartheta}{\beta_{\rm ad}}<0 .             \tag{23}
\]
在 M,e>0 分支，保留完整因子的上界为
\[
 B_G\le C\left[M_a+
 \kappa^{-(2/\beta_2-1)}C_I(a)^{2/\beta_2}
 \mathcal A_0^{2(1-\vartheta)/\beta_2}
 e^{\,1-2(1-\vartheta)/\beta_2}\right],
\]
其中 C 仍含 (17)、乘子、完整观察与配对常数；加 \(CM_a\) 覆盖 M/e 小的分支。即便先给这些因子共同有界的有利前件，(23) 也不能认证 \(B_G\to0\)。这不是说实际或最佳控制必然变大，也不把 N39 的插值界当成实际族上的锐界。不能把 \(\vartheta\to1\) 与 \(\beta_2\)、a、全部常数独立调节。

**因此：固定几何、独立可延拓目标的完整强 collar 有限精度接口已经在本次线性核算中接通；固定源 Gevrey 宽度还依赖 (17) 与真实乘子，原非线性闭合仍未认证。** 除 M1 外，完整带符号二阶物理响应、实际 DtN／图运输宽度、混合与总补偿余项、标量相对价格、同一序列的合法域和可求和几何都未由谱选择代付。固定 T、固定 α 下的选择是线性的；移动 T 或让阈值跨越奇异值时，硬截断本身也没有供应连续选择。缩小步长可以减小单步余项，却仍须同时保证足够总修正比例和各阶累计成本。这不重开已停放的弱误差＋三球迭代，也不替 n41／r2b33／sub63／a40 作其独立工作。

C127 原审的固定实际体／固定 profile／完整 DtN、全观察和总补偿保持原信用；R019/C095 的特定全模归一逆、实际联合反馈／degree 与正终端宽度亦保持原范围。本次没有重读它们的原 P 或原审，不能借本卡增加原件阅读信用，亦不能用本卡费用不足否定旧机制。

**原始来源与个人阅读账。** 本轮直接重读 [Rüland–Salo, arXiv:1708.06307v1](https://arxiv.org/pdf/1708.06307v1) 的原设置、Theorems 2–3 及完整 §4（原 PDF 页6–8）。重点为 (19)–(20) 的 Banach/Hilbert 转置与 Riesz、Lemma4.1、谱截止 (21)、延拓目标配对 (22)。原定理的有界域／大域非共振前件没有转授本题；§5 最优性未被用作本问题下界。本卡的实矩、L² 完备化、改进起点及逐频带成本是针对实际算子的接口核算，非该论文已经陈述的结果。

路径均相对本项目根；“全文”只登记本轮实际补齐的文本，不继承其他作者的阅读。

| 来源 | 本人实际范围／边界 |
|---|---|
| 本 TASK；PROBLEM.md | 全15行；全74行。TASK SHA256：beb018c59699bed61d093bc146ba7b439570222e2d28231cca13ca32e5e45926。 |
| GUIDANCE.md；OPERATOR.md | GUIDANCE 明确重读1–65、105–158，含当前06:15宏审决定及 Do not cite。OPERATOR 当前指令／偏好已显示并读；历史合并输出截断，不认全320行逐段阅读。只执行此有界任务。 |
| GEVREY_TARGET_SUPPLY_INTERFACE.md | 全189行；保留其原结果与原件信用，本轮不重读 Ionescu–Jia 或 C127/R019 原文。 |
| R2B31 P.md | 全647行，实际分1–275、276–647。SHA256：ec88ef32d388bc9e74b6db190705cfd80e4b79795a37059327db29e2476b1caf。使用P1–P3、P8–P24、P27–P28及完整符号／域。 |
| R2B31 S.md；SOURCE_READING.md | 全198、118行。S SHA256：d3057e67baa2e0cd42be96ed5e0fdd4675d8e26cfce689f255e89650aaa3bb1f。SOURCE账不等于本人读取其所列原件。未新读其RESULT／SELF_AUDIT／自然报告。 |
| R2B31_WHOLE_PROPAGATION_INDEPENDENT_READ.md | 全156行；只作已完成整读范围参考，不冒领对方 native710／edce 原件读取。 |
| Rüland–Salo原文 | 既有literature/papers/1708.06307v1.txt：1–120、273–440；初次§4中段显示截断后，285–410完整补读。SHA256：15055f9558a49db9cac83546c4659abc9a13ad2a2091c528ef976b7d3da6621a。官方同版PDF实际打开；未新通读§3证明，§5仅显示开头，未作最优性输入。 |
| N40自然报告 | worker_report/stage11n/20261022T055827Z.md，全191行；SHA256：f97cd865be5378b19b874f3034aa35077a45ea345903cc052f9890da57dafbc9。 |
| N40原稿 | workers/stage11n/results/adaptive_propagation_n40/THEOREM_AND_PROOF.md：1–200、584–720，另检索定位其余公式。只核固定实际目标／常数、明确指数和产品上限；未声称全760行独立重审。 |
| R2A15自然报告 | worker_report/stage11r2a/20261022T061236Z.md，全150行；SHA256：7ac687bb630394a8fea36d8f28df73d628ec0667afb31e210b14b59d70a9b5a5。 |
| R2A15 S／RESULT | workers/stage11r2a/public/gevrey_bandwidth/ 中全185、78行；SHA256分别7534cb37a648a24970a05d2b232b1e473e5ce4e306cc4c0033625fc71c6d192b、88501e7cb76635c5a6b49d56eed173f406b28658301b47dac15f7d226d8139e3。依任务仅界定固定球片正面与M1未付；未读P／Kukavica–Vicol原文。 |
| NONLINEAR_CLOSURE_FEASIBILITY.md | 本轮50–159，核同一实际几何的归一化、全collar、总补偿／混合项和步长账；其R2A14旧作者状态由当前GUIDANCE及R2A15边界覆盖，不作已获uniform theorem。 |
| native事实／其他任务 | 本轮没有调用fact_get／fact_submit，不增加native原证明读取信用；没有读取n41、r2b33、sub63、a40在途稿。A36当前接受状态按GUIDANCE及N40标识，不当作本人的新gate回读。 |

唯一研究写入是此指定建议卡。未改作者包或根策略记录；无新 actor、定理包／gate、数学计算、worker-private memory、Goal／模型／账户／二维操作、上传／外发消息或自主后继。本任务自然返回。
