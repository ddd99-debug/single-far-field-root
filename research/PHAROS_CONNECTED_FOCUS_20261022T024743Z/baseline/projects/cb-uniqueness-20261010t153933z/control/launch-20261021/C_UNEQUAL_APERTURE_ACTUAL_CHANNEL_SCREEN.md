# C2：不等正孔径的完整偶辐射通道与真实实频失谐

2026-10-22 香港时间；sub56；execution_backend: PHAROS。执行 `tasks/launch-20261021/helper_c_unequal_aperture_channels.md`。

**身份：ADVICE_ONLY。以下新几何检查、尺度推导、迁移论证与条件模型均不是接受事实。本卡没有原题反例，也没有新的完整物理源成功定理。** C049/C050 保持其完整原审的准确身份；n25 保持 AUTHOR_UNVERIFIED 身份。没有派工、actor、gate、GM、Goal、根控制变更、数学计算或外发。

**给 main 的结论。** 不等孔径确有一个区别于奇非仿射腔壁的机制：奇腔模在相反出口的法向导数异号，但两个出口的隧穿权重不等，故其完整外辐射可以含同阶偶分量。固定长 Dirichlet 管的合适尺度是**相对半径差 $O(h)$、绝对半径差 $O(h^2)$**，其中 $h$ 是以 $k^{-1}$ 为单位的管径；固定不等比例通常使共同尺度下只剩最宽端口。下面给出一个完整光滑 genus-five CB、全部横谱端口算子，以及在完整外场空间中的具体领先列，未用有限球谐截断。

但这还不是可交付的阶一原源修补。两项不能略过：

1. 已读的出射长颈论文给出对数级共振宽度，**没有**六口、三重核、实频矩归一化 lifts 的相对列误差 $o(t_h)$。另有 Abatangelo–Felli–Terracini 的严格全场隧穿首项，确实给出三维 $h^3e^{-\mu/h}$ 及两端 cell 常数；但它是加权自伴本征问题，权重在管及接头邻域为零，并非当前出射 Helmholtz 问题。它提供可迁移的首项证明架构，不能直接证明本族的归一化偶分量下界。
2. 保持闭腔 $B_{x_1/k}$ 与其三重核**确实不变**、只向外开管时，有一个比奇偶性更早的实频问题：预计的完整实 Schur 主项是负定的 $O(h^3)$ 开口反应，而辐射损耗是 $O(h^6e^{-2\mu/h})$。真实方程因此预计给出小响应，而非 $t_h^{-1}$ 大系数。这个判断有准确的多重本征值薄管文献机制及正定矩阵，尚须补球面六口和出射比较，不能冒称本族已经由文献定理排除。

所以：**新的偶辐射机制值得一个有界的全场检验；完整正向 physical-source probe 尚未准备好。** 本卡最后把需要证明的量写成同一个整包，而不是再派一个“对称性被破坏”的观察。没有重开有限反射体，未进入 C1 的 C081 或 C3 的非仿射腔壁调查。

## 1. 实际有限几何：固定闭腔，六条分别定宽的长管，所有接头都光滑

只为定义几何使用无量纲坐标 $z=kO^Tx$，$O\in SO(3)$。这不改变预先给定的物理 $k,d$。令

\[
 R_0=x_1,\qquad L_0=x_1+1,\qquad
 j_1(x_1)=0,\quad x_1\in(\pi,3\pi/2).
\]

原闭腔始终为物理球 $B_R$，$R=R_0/k$，外包球为 $B_L$，$L=L_0/k$。其**完整** $k^2$ 核始终为 C050 的

\[
 E=\operatorname{span}_{\mathbb C}\{\phi_j=cj_1(kr)\omega_j:1\le j\le3\},
 \qquad \partial_\nu\phi_j|_{S_R}=q\omega_j,\quad q\ne0.
 \tag{1}
\]

取实常数 $c$ 使三个 $\phi_j$ 在 $L^2(B_R)$ 中正交归一。这里不移动任何闭腔壁，也不把六个孔径参数冒充 C050 的六个仿射参数。

给定六个实数 $\beta_{j\sigma}$，$j=1,2,3, \sigma=\pm$，限制于一个固定紧盒。取充分小的固定 $h_*>0$，使下述六圆柱在壳内互不相交，且 $e^{h_*|\beta|}<2$。对**每个**参数 $\varepsilon>0$ 定义

\[
 h={h_*\varepsilon\over h_*+\varepsilon},\qquad
 a_{j\sigma}=h e^{h\beta_{j\sigma}},\qquad \delta_h=h^2/100.
 \tag{2}
\]

这个饱和重参数化仅确保所有正参数都给合法细管；小孔渐近是 $h\downarrow0$。物理半径是 $a_{j\sigma}/k$，管长趋向 $1/k>0$。

为避免“随后任意圆滑”的未指定几何，固定一个偶、非负、支于 $(-1,1)$、积分为一的 $C^\infty$ 核 $\rho$。令

\[
 m_\delta(t_1,\ldots,t_8)
 =\int_{\mathbb R^8}\min_i(t_i-\delta u_i)
               \prod_{i=1}^8\rho(u_i)\,du.
 \tag{3}
\]

它光滑、对八参数置换不变、$m_\delta\le\min_i t_i$，且在最小项与其余各项相差超过 $2\delta$ 时恰等于该最小项。其梯度是坐标方向的非负凸组合。固定光滑单调 $\zeta$，在 $s\le R_0/4$ 为零、在 $s\ge R_0/2$ 为一。置

\[
 \begin{split}
 g_{\rm in}(z)&={|z|^2-R_0^2\over2R_0},\qquad
 g_{\rm out}(z)={L_0^2-|z|^2\over2L_0},\\
 g_{j\sigma}(z)&={|z|^2-z_j^2-a_{j\sigma}^2\over2a_{j\sigma}}
             +2L_0\bigl(1-\zeta(\sigma z_j)\bigr),\\
 \widehat D_h&=\{z:m_{\delta_h}(g_{\rm in},g_{\rm out},
                  g_{1+},g_{1-},g_{2+},g_{2-},g_{3+},g_{3-})>0\},\\
 D_h^-&=k^{-1}O\widehat D_h .
 \end{split}                                                    \tag{4}
\]

这是一个具体的有界开体。由于 (3) 不大于各项，它完全在 $R<|x|<L$ 内。每条轴向管、完整内球流体和完整外部流体都保留。六个口分别在 $\pm e_j$ 方向；开口之外的内、外球壁，以及六条圆柱侧壁，均是实际壁。

式 (3) 只在球面/圆柱的交边附近删去材料并圆滑，尺度 $O(h^2)$。这些局部至多有一个球面约束和一个管约束同时接近零；它们的法向不是相反方向，凸组合不为零。其余边界是单个正则水平面。因而 (4) 每个正参数都有完整一侧嵌入 $C^\infty$ 边界。圆滑以前的材料同胚于

\[
 (S^2\setminus\text{六个不交开圆盘})\times[0,1].
\]

这种小局部圆滑不改变拓扑：材料路径连通，完整边界是两个六孔球面的双面粘合，连通且 genus 为五；自身流体由一个球腔、六管和一个无界外部连成一片。没有共同远材料、被漏掉的封闭流体或额外分离内球。以上为本卡的几何论证，若成为承重前提仍须 worker/gate。

在每条管的轴坐标 $s=\sigma z_j$ 中，区间

\[
 R_0+2h^2<s<L_0-2h^2
\]

有精确圆柱截面半径 $a_{j\sigma}$，长度 $\ell_h=1-4h^2$。剩余两端都是 (4) 已指定的真实接头。把六个口在 $S_R$ 上封上，内侧得到的闭腔就是固定的 $B_R$；没有随孔径漂移的闭腔或隐藏的频率调谐。

为具体安放完整外壁，可沿用 n25 的非球径向外体：

\[
 D^+_\eta=\{r<\rho_0+\eta Q(\omega)\},\quad
 \rho_0=L+{\pi\over2k},\quad
 Q={5\over2}\sum_j\omega_j^4-{3\over2},\quad
 0<|\eta|<{\pi\over16k}.
 \tag{5}
\]

它与 (4) 有固定正间隙，也是合法 CB。下文完整墙范数取在 $\Sigma_\eta=\partial D^+_\eta$，或其固定双侧流体 collar。**(4)–(5) 只指定两个真实几何，不声称它们的场或远场相等。** 原入射始终为 $p_d(x)=e^{ikd\cdot x}$；物体坐标中的方向是 $e=O^Td$，不是新物理入射。

## 2. 不截断的实际 Schur 系统与绝对补解误差

以下回到物理 $x,k$。取固定 $T>\rho_0+|\eta|\|Q\|_\infty+1/k$ 并令

\[
 V_h=\{u\in H^1(B_T):u=0\ {\rm a.e.\ on}\ D_h^-\},\quad
 \ell_j(u)=\int_{B_R}\phi_j u,\quad
 W_h=V_h\cap\bigcap_{j=1}^3\ker\ell_j.
\]

先在未旋转的物体上写算子。使用完整球面 outgoing DtN 的双线性形式

\[
 \mathcal B(u,v)=\int_{B_T}(\nabla u\cdot\nabla v-k^2uv)
                    -\langle\Lambda_k\gamma u,\gamma v\rangle .
\]

球腔核的其余任何径向、角向模态都在 $W_h$ 中。C050 §4 的迁移条件在 (4) 上仍可逐项检查：$V_0\subset V_h$；每个 $H^1$ 有界弱极限在整壳中为零，因为六轴外的壳内紧集最终成为材料；全局 $H^1$ 保留两球上的零迹；极限为闭腔和填充球外部的直和。只除去 (1) 后极限逆存在。紧扰动加一致 coercivity 的反证论证给出完整 $W_h$ 逆的一致界，参数可在固定 $\beta$ 紧盒内统一。接头曲率发散不参与这一固定 ambient 空间论证。

定义唯一 lifts 与 Schur 矩阵

\[
 w_j=\phi_j+z_j,\quad z_j\in W_h,\quad
 \mathcal B(w_j,t)=0\quad(t\in W_h),\qquad
 Z_{ij}=\mathcal B(w_i,w_j).
\]

在每个有限正 $h$ 上它们给出精确分解

\[
 U_h=\sum_j\alpha_jw_j+v_{h,e},\qquad
 Z_h\alpha=b_h(e),\qquad
 b_{h,j}(e)=4\pi f_{h,j}(-e),                              \tag{6}
\]

\[
 Z_h^T=Z_h,\qquad
 {Z_{ij}-\overline{Z_{ji}}\over2i}
       =-k\int_{S^2}f_{h,i}\overline{f_{h,j}} .             \tag{7}
\]

$f_{h,j}$ 采用 $w_j=e^{ikr}f_{h,j}/r+O(r^{-2})$。FF4 的 lift 幅度为 $\mathscr F_{h,j}=4\pi f_{h,j}$，于是 (6) 的载荷就是 $\mathscr F_{h,j}(-e)$，(7) 的系数为 $-k/(16\pi^2)$。这些 lifts 仍满足

\[
 -(\Delta+k^2)w_i=\sum_j Z_{ij}\phi_j
\]

这个真实腔内体源，不能把它们各自叫作无源总场。只有 (6) 连同原平面负载和完整补解才是实际散射解。连通外域出射唯一性使每个有限 $h$ 的 $Z_h$ 可逆，却不提供一致逆界。

把 n25 §5 的固定测试、紧性和能量论证用于上述空间，得到本几何的架构级延伸：对完整填充球原响应 $V_e=U_{B_L}[p_e]$，

\[
 \sup_{\beta,e}\|v_{h,e}-V_e\|_{H^1(K)}\longrightarrow0       \tag{8}
\]

在任意固定 $K\Subset\{r>L\}$ 成立，并由固定流体内的椭圆估计升级到 (5) 上完整的 $H^{1/2}\times H^{-1/2}$ Cauchy 误差。**(8) 是绝对补解误差，不是除以 $\|\alpha\|$ 后的误差。** 此迁移不依赖新奇偶性；新孔径族本身未继承旧 theorem 的审核身份。

## 3. 长管的准确指数与保持通道可比的尺度

在 (4) 的每条精确圆柱上，取单位圆盘的全部 Dirichlet 横谱 $(\lambda_n,\psi_n)_{n\ge1}$，包括所有重数，置 $\mu=\sqrt{\lambda_1}>0$。无量纲方程的每个模给出**精确**双端 DtN 块

\[
 T_n(a,\ell_h)=\kappa_n
 \begin{pmatrix}
 \coth(\kappa_n\ell_h)&-\operatorname{csch}(\kappa_n\ell_h)\\
 -\operatorname{csch}(\kappa_n\ell_h)&\coth(\kappa_n\ell_h)
 \end{pmatrix},\qquad
 \kappa_n=\sqrt{\lambda_n/a^2-1}.                            \tag{9}
\]

端口使用 $H^{1/2}_{00}$ 的真实能量迹与其对偶。整个算子是这些块的无限直和，须与两端实际腔体/外部接头算子粘合；不能独立指定两端 Cauchy 数据。式 (9) 明确给出低横模的单程因子 $e^{-\mu\ell_h/a}$。高模保留在 (9) 中，其更大指数间隙只有在同时控制端迹后才能转化为全算子余项。

若 $a_p=c_ph$ 且 $c_p$ 为固定不同常数，则单程主因子之比为

\[
 \exp\!\left[-{\mu\ell_h\over h}
                       \left({1\over c_p}-{1\over c_q}\right)\right].
 \tag{10}
\]

因此一般唯一最宽管支配共同尺度；从三维腔核向该单口的领先法向求值秩至多一。**并非所有固定不等比例必降到秩一**：若恰有三个等宽最宽口且其法向向量独立，秩三可存活，但六口已经不再可比。这个例外不能漏掉。

对本卡 (2)，

\[
 \kappa_1(a_{j\sigma})\ell_h
          ={\mu\over h}-\mu\beta_{j\sigma}+O(h),\qquad
 e^{-\kappa_1\ell_h}
          =e^{-\mu/h}e^{\mu\beta_{j\sigma}}(1+O(h)).       \tag{11}
\]

所以有限非零权重可在 $a_p-a_q=O(h^2)$ 时出现，尽管几何的相对不对称趋零。对相同端接模型，小于该尺度的差使权重差趋零；大于该尺度的差一般重新产生指数选择。这是长管作用量的结论，**不是**已证明的完整 $f_{h,j}$ 比值。

若允许管径沿轴变动 $a_p(s)=h r_0(s)(1+h\beta_p(s))$，相应架构作用量为

\[
 {\mu\over h}\int{ds\over r_0(s)}
            -\mu\int{\beta_p(s)\over r_0(s)}ds+o(1).
\]

这指出应控制的是整段作用量差，不能仅报出口面积比。仅在长度 $O(h)$ 的末端接头内做固定比例形状变化，也可以改变有限端接因子而不改共同 $1/h$ 指数；但它需要自己的真实端接 cell 解，本文没有把这种不同端接配置当作已经完成的第二个设计。

## 4. 一个完整外场领先模型：偶列、载荷与 Gram 来自同一组六口核

以下是**需要证明相对误差的候选展开**，不是对 (6) 的既有定理。对填充球 $B_L$，令 $P_y(x)$ 为在 $S_L$ 有 Dirichlet 边界分布 $\delta_y$ 的完整 outgoing Poisson 核，$p_y^\infty$ 为其 $e^{ikr}/r$ 远场。在每个固定外部 collar 这些函数光滑；其边界奇点位于被排除的 $S_L$，没有把奇点放入实际流体解。可等价地用完整球谐级数定义，**全部** $\ell,m$ 保留。

记 $y_{j\pm}=\pm Le_j$，以及

\[
 c_{j\pm}=e^{\mu\beta_{j\pm}},\qquad
 t_h=h^3e^{-\mu/h},\qquad
 H_j=\gamma\bigl(c_{j+}P_{y_{j+}}-c_{j-}P_{y_{j-}}\bigr),\quad
 h_j^\infty=\gamma\bigl(c_{j+}p_{y_{j+}}^\infty
                              -c_{j-}p_{y_{j-}}^\infty\bigr).  \tag{12}
\]

为固定核而不留自由密度，取实正交球谐 $Y_{\ell m}$，则在 $r>L$ 有完整级数

\[
 P_{L\omega_a}(r\omega)
   ={1\over L^2}\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}
       {h_\ell^{(1)}(kr)\over h_\ell^{(1)}(kL)}
                  Y_{\ell m}(\omega)Y_{\ell m}(\omega_a),
\]
\[
 p_{L\omega_a}^{\infty}(\theta)
   ={1\over kL^2}\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}
        {(-i)^{\ell+1}\over h_\ell^{(1)}(kL)}
                  Y_{\ell m}(\theta)Y_{\ell m}(\omega_a). \tag{12a}
\]

所有分母在实 $kL>0$ 非零。固定外 collar 上的级数和远场级数都保留全尾。其 Gram 的每个角阶由实系数 $|h_\ell^{(1)}(kL)|^{-2}$ 加权，故与 (7) 所需实对称性相容。按这个 Poisson 核的法向约定，完整 Green 互易性还给出

\[
 4\pi p_y^\infty(-e)=\partial_{\nu_{B_L}}V_e(y),\qquad
 B_j(e)=\gamma\left[c_{j+}\partial_\nu V_e(y_{j+})
                    -c_{j-}\partial_\nu V_e(y_{j-})\right]. \tag{12b}
\]

因此领先载荷也是**同一个填充球的实际单位平面响应**在六口的导数求值，而非独立端口驱动；此恒等式不替代新几何的误差 (13)。

$\gamma$ 可以用确定的完整静态接头问题定义，而不留一个可调幅度。令 $\mathbb D$ 为单位圆盘，$\psi_1>0$ 在 $L^2(\mathbb D)$ 中归一化。在入口 cell
\[
 \Omega_{\rm in}=\{s<0\}\cup\{|z'|<1\}
\]
上取零 Dirichlet 调和函数 $\Phi_{\rm in}$，使 $\Phi_{\rm in}-(-s)_+$ 有有限 Dirichlet 能量。在出口 cell
\[
 \Omega_{\rm out}=\{s>0\}\cup\{|z'|<1\}
\]
上取零 Dirichlet 调和函数 $\Phi_{\rm out}$，其半空间部分有有限能量，且在 $s<0$ 的管中 $\Phi_{\rm out}-e^{-\mu s}\psi_1(z')$ 有有限能量。两者采用同一圆盘；这些是 AFT 文献中对应的全 cell 解，而非单模替代解。置
\[
 A_{\rm in}=\int_{\mathbb D}\Phi_{\rm in}(0,z')\psi_1(z')\,dz'>0,
 \qquad M_{\rm out}=\int_{\mathbb D}\Phi_{\rm out}(0,z')\,dz'>0,
 \qquad \gamma=-{q\over k^3}A_{\rm in}M_{\rm out}.          \tag{12c}
\]
符号来自入口内侧 $\phi\simeq q s/k$，而 $\Phi_{\rm in}\simeq-s$。出口半空间的远处首项为 $M_{\rm out}s/(2\pi|z|^3)$，故 $M_{\rm out}$ 正是与单位边界 Dirac Poisson 核匹配的常数。入口的全横谱除第一投影外仍在 $\Phi_{\rm in}$ 内；出口反射及全部横谱仍在 $\Phi_{\rm out}$ 内。

于是 $h^3$ 对应入口值 $O(hq/k)$、物理口面积 $O(h^2/k^2)$ 和单程隧穿。AFT Theorem 1.3 在其不同的加权自伴问题里，严格证明了相同的 $h^N e^{-\mu/h}$ 全场首项及两端 cell 常数；本卡三维尺度不只来自量纲猜测。但把 (12c) 作为本球面、圆滑、六口、实频 source-lift 的实际首项仍须证明 (13)。若该证明产生不同归一化，必须相应修正 (12)，不能把近邻定理当作已经支付的误差。

所需展开是

\[
 w_{h,j}|_K=t_h H_j+o_K(t_h),\qquad
 f_{h,j}=t_h h_j^\infty+o(t_h)
          \quad\text{在 }C^0(S^2)\cap L^2(S^2).             \tag{13}
\]

第一式须在固定完整墙 collar 的 $H^m$ 或其完整 Cauchy 算子范数成立，第二式的 $C^0$ 是点值载荷所需，不能用 $L^2$ 替代。需对六个紧盒参数一致，保留非主横模、同一球腔中的口间相互作用、外部多次散射和圆滑接头。这正是当前没有文献直接支付的 remainder。

由于 $P_{-y}(-x)=P_y(x)$，定义

\[
 E_j=P_{y_{j+}}+P_{y_{j-}},\quad
 O_j=P_{y_{j+}}-P_{y_{j-}},\quad
 m_j={c_{j+}-c_{j-}\over2},\quad
 n_j={c_{j+}+c_{j-}\over2}.
\]

式 (12) 的完整偶、奇部分分别为

\[
 P_{\rm ev}H_j=\gamma m_j E_j,\qquad
 P_{\rm odd}H_j=\gamma n_j O_j.                             \tag{14}
\]

这些是有无限角谱的六个核，不是六个球谐模态。六个完整远场 $p_{y_a}^\infty$ 线性独立：若线性组合远场为零，Rellich 与唯一延拓使整个球外解为零；其分布边界值就是六个不同点的 Dirac 组合，只能逐系数为零。同理三条偶列、三条奇列各自独立。固定有限维系数空间的紧性随后给出其完整范数下界；无需截断任何角度。

若每对有 $ |m_j|\ge m_*>0$，则对任意 $a\in\mathbb C^3$

\[
 \|P_{\rm ev}\sum_j a_jh_j^\infty\|_{L^2}\ge c|a|,\qquad
 \|\sum_j a_jh_j^\infty\|_{L^2}\le C|a|.                  \tag{15}
\]

于是**若 (13) 成立**，真实矩归一化 radiation map 的偶部分与总辐射同阶，且不存在某个非零系数组合把这三条偶列完全抵消。若仅 $r$ 对权重不同，领先偶秩就是 $r\le3$。相同结论可在 (5) 的完整 Cauchy 范数得到；其奇偶投影使用该墙的中心对称性。

全部损耗与原载荷随即被锁定为

\[
 G_{ij}=\int_{S^2}h_i^\infty\overline{h_j^\infty},\quad
 B_j(e)=4\pi h_j^\infty(-e),\qquad
 -\operatorname{Im}Z_h=kt_h^2G+o(t_h^2),\quad
 b_h(e)=t_hB(e)+o(t_h).                                    \tag{16}
\]

$G$ 包含全部互项。奇偶两块交叉内积为零，但各块内部不能对角化后假装其对角元能自由加载；按 (7) 其极限是实对称矩阵。正定性来自完整列独立性。六个口权重既决定 $G$，又决定 $B(e)$，并非九个或更多独立控制。

可通过选择整个实际物体的方向使 $B(e)\ne0$：其球面平方积分是 $16\pi^2\operatorname{tr}G>0$。随后选 $Oe=d$，仍是原先固定的单位 $p_d$。这不证明任意预先固定的物体朝向都能加载，也不允许把 $B$ 改成任意复向量。

## 5. 真实系数到底给什么：必须同时支付实 Schur 预算

### 5.1 真正处于辐射宽度内时的条件结论

若除了 (13)、(8) 以外，还有真实几何实现

\[
 t_h^{-2}\operatorname{Re}Z_h=A+o(1),\qquad
 A=A^T\in\mathbb R^{3\times3},\quad\|A\|\le C,             \tag{17}
\]

则 (6)–(7) 给出，而不是任意指定，

\[
 t_h\alpha_h\longrightarrow a(e)=(A-ikG)^{-1}B(e),\qquad
 U_h|_K=V_e|_K+\sum_j a_j(e)H_j+o_K(1).                   \tag{18}
\]

$G\ge g_*I>0$ 使 $\|(A-ikG)^{-1}\|\le(kg_*)^{-1}$。选定 $B(e)\ne0$ 且 $\|A\|$ 有界时，$|a(e)|$ 也有正下界；结合 (15)，偶辐射 correction 确实可为阶一。因此奇腔核本身并不迫使外辐射始终奇。这个推论需要 (17)，不能直接套用 n25 中可能发散的旧 $\alpha$。

没有必要先给 $A$ 极限：保留**精确的** $A_h=t_h^{-2}\operatorname{Re}Z_h$，证明其有界，并用 $(A_h-ikG)^{-1}B(e)$ 即可。关键是实部预算本身，不是命名一个新矩阵。

### 5.2 误差必须在放大以前除以正确尺度

例如若统一有

\[
 \begin{split}
 &\|\mathcal C_\Sigma(v_{h,e}-V_e)\|\le\eta_v(h),\\
 &t_h^{-1}\|\mathcal C_\Sigma(w_h)-t_h\mathcal C_\Sigma(H)\|_{\mathbb C^3\to X}
      \le\eta_W(h),\quad X=H^{1/2}(\Sigma)\times H^{-1/2}(\Sigma),\\
 &t_h^{-1}\|f_h-t_hh^\infty\|_{\mathbb C^3\to C^0\cap L^2}
      \le\eta_F(h),\qquad
 t_h^{-2}\|\operatorname{Re}Z_h-t_h^2A\|\le\eta_A(h),
 \end{split}                                                   \tag{19}
\]

各 $\eta\to0$，则由 (7)、Neumann 逆及 (6)，完整墙误差是

\[
 \|\mathcal C_\Sigma(U_h)-\mathcal C_\Sigma(V_e+Ha)\|
       \le C(\eta_v+\eta_W+\eta_F+\eta_A).                 \tag{20}
\]

式 (20) 中没有未估计的 $o(1)\|\alpha\|$。绝对 ambient $w_h-\phi\to0$、或一个 $O(h)$ 奇偶泄漏界，都远不足以给 (19)。尤其不能从远场 $L^2$ 小量反推固定近墙范数；(19) 分别要求它们。

### 5.3 本卡固定闭腔、只开正管的设计并未得到 (17)

局部开口的实反应与双程辐射是不同尺度。对一个 Dirichlet 壁上法向导数为 $q_a\cdot v$ 的口，把尺度放大到单位半空间接半无限圆柱，薄管 torsion/corrector 的正能量记为 $\mathfrak t>0$。预计六个相距固定正距离的入口给出

\[
 \operatorname{Re}Z_h
   =-\mathfrak t\sum_{j,\sigma}a_{j\sigma}^3
                         q_{j\sigma}q_{j\sigma}^T+o(h^3),
 \qquad q_{j\sigma}=\sigma q e_j.                         \tag{21}
\]

固定 $k$ 的尺度因子并入 $\mathfrak t,q$。对 (2)，

\[
 \operatorname{Re}Z_h=-2\mathfrak t q^2h^3I+o(h^3).        \tag{22}
\]

这里六口法向求值共同张成完整三维核，因此正定性不是“每个模式在每个口不为零”的错误假设。单口求值只有秩一，在另两偶极方向上退化；三个轴方向的和才使所有三支获得 $h^3$ 位移。

**严格来源及迁移缺口。** Abatangelo–Ognibene, arXiv:2301.11729v2 的 Theorems 1.3、1.6、2.8 和 Lemma 3.4，给出了固定长附加 Dirichlet 薄管的多重本征值负移、完整 eigenspace 上的 torsion 二次型及按边界消失阶的主项。本次读了这些陈述与承重 proof 段。它原文是有界域、一个平直接头、封端管。**(21) 是它的方法对六个球面接头和 outgoing Schur 的待证推广，不是该定理的直接结论。** 不把单口 order-one corollary 套到三维核的每个向量；应先做六口二次型，再检验其最小特征值。

具体 proof 架构是：六个分离入口分别作真实曲面 blow-up；本卡 $O(h^2)$ 圆滑在该尺度趋于零，需证明相应能量和迹的 Mosco 收敛；局部 corrector 的能量之和给 (21)，口间完整补空间作用为 $o(h^3)$。在管中间封口比较有界腔管与 outgoing 问题，使用 (9) 的全模指数衰减把外部反应控制为 $o(h^3)$。这些正好是能交给 worker 的承重步骤；本卡没有假造已证的统一 remainder。

若 (21) 被证明，则即使 (13) 的好偶列同时成立，真实方程也给

\[
 \|Z_h^{-1}\|\le Ch^{-3},\qquad
 |\alpha_h|\le C t_hh^{-3},\qquad
 \|\mathcal C_\Sigma(w_h\alpha_h)\|
                       \le C t_h^2h^{-3}
                       =O(h^3e^{-2\mu/h})\longrightarrow0.   \tag{23}
\]

于是此固定闭腔正开管族的实际外响应趋向填充球响应，偶分量虽占其**归一化辐射列**的正比例，却不产生阶一修补。负定实部给逆界，不能只用复 pole 的虚部给逆界。**(23) 目前是带明确未证输入 (13)、(21) 的条件筛查，不是宣布新实际失败定理。**

### 5.4 旧调谐不能免费移植，孔径差与实反应的秩也不同

C050 的已审 $D_B\operatorname{Re}Z[H]\to-\frac{2k^2}{5}(2H+\operatorname{tr}(H)I)$ 真正给六维同构，但其 $B$ 移动闭腔；本轮固定闭腔的六个半径不享有该同构。式 (21) 的局部主项对半径的导数只看三对的 $a_{j+}^3+a_{j-}^3$，秩为三；相反口差在该阶消掉。完整导数的同阶渐近另需参数一致的误差控制。领先偶辐射则正看三个相反口差。不能把这两种 rank 算成六份互不相干的自由度。

在 (21) 的局部主项模型内，即使另外保存一个已经在正实频调好谐的对称基体，一般 $a=h e^{h\beta}$ 变化仍有 $O(h^4)$ 实部变化的尺度。这里不能由仅有的 $o(h^3)$ 误差推出完整实部的 $h^4$ 系数；需要更高阶、参数一致的展开。若每对反对称 $\beta_{j+}=-\beta_{j-}=\beta_j$，该局部主项的线性项消掉，但

\[
 a_{j+}^3+a_{j-}^3
        =2h^3\cosh(3h\beta_j)
        =2h^3+9h^5\beta_j^2+O(h^7),                       \tag{24}
\]

仍比 $t_h^2=h^6e^{-2\mu/h}$ 大很多。保持一项 cube-sum 相同，也不能消去全部高阶实项和口间互项。

此外，外端接头的**实**反射反馈可有 $h^3e^{-2\mu/h}$ 一类尺度；它虽比代数项小，却仍比辐射损耗大 $h^{-3}$。不能把所有外部回传统称为 $O(t_h^2)$。若追 (17)，这些项也必须由精确实几何调谐消掉或保留在精确 $A_h$ 中。只计算有限个代数阶绝不够。

若允许闭腔移动，C050 的精确 root/IFT 方法是可信的校准来源，但那是增加一个明确几何步骤；在本轮固定闭腔任务中没有执行、也没有宣称允许偷偷做。若只允许入口/出口形状并保持封口后的球腔不变，则需要新的实际实部可控性及符号分析；正开口的领先负定项表明不能仅靠缩小某一个仍为正的孔把它当作已有根。

## 6. 奇偶/rank/误差账本与本轮可交付状态

| 项目 | 本次得到的准确内容 | 尚未支付的内容 |
|---|---|---|
| 实体与原源 | (4) 给全部实际光滑壁、固定闭腔、六正通道、连接拓扑；原 $p_d$ 与物体旋转明确 | helper 几何检查尚未成为本项目事实 |
| 全核与补空间 | 复用 C050 全三维核；ambient 方法可迁移为 (8)，保留完整补解 | 新族的完整 worker 陈述/审核；不声称原 C050 定理自动覆盖 |
| 长颈尺度 | (9) 精确全横谱，(11) 给 $\Delta a=O(h^2)$ 的有限单程权重比 | 接头到完整 radiation columns 的统一相对误差 |
| 偶辐射 | (12)–(15) 是三条完整偶核，三个不同相反权重给偶秩三 | 证明真实 $w_h,f_h$ 满足 (13)，方可把该下界归给真实列 |
| 真实载荷/损耗 | (6)–(7) 精确相连；(16) 从同一列展开得到全部 Gram 和原求值 | 不能独立选择 $b,G,\alpha$；不能只证明 pole 存在 |
| 实频系数 | 有 (17) 时 (18)–(20) 给阶一偶修补的完整误差预算 | 固定闭腔正开管预计满足相反的 (21)–(23)，尚需六口 outgoing 证明 |
| 外零壁 | 在固定完整墙 collar 上陈述全部误差，不删背侧、口、腔或流体分支 | 即便 (18) 成功，仍需 $\mathcal C^D_\Sigma(V_e+Ha)=0$ 的整函数匹配及有限 $h$ 修正；阶一偶列本身不支付它 |

**建议给 main 的单一下一问题（未派发）。** 对明确的 (4)，先把“完整矩归一化辐射列 (13) + 完整实部 (21) + 绝对补解 (8)”作为同一个原 $p$ 屏幕来判断，而非只证明一个 parity lemma。严格正向构造只有在真实几何同时给出 (17) 时才进入 (18)。若 (21) 的负定主项闭合，则这个保持精确闭球腔、纯正开管的具体设计在实频上失谐，应按该准确原因自然关闭，不把它升级为所有不等孔径机制不可能。若某种端口形状确能补实部，则必须首先交出该 shape-to-real-Schur 的完整估计，保留真实 $b,G$，再检验完整外壁。

本轮自然完成：存在具体、区别于非仿射壁的作用量/偶辐射架构；没有已验证的完整 physical-source 成功 probe。全目标仍开放。

## 附录 A. 精确历史阅读与请求绑定

本轮历史来源仅为本项目已经公开的 n25 源副本：

`workers/stage11n/results/launch-20261021/C_RESONANT_POCKET_ORIGINAL_SOURCE/sources/`

原固定提交为 `5afeef3da02a27edf671e3b35f90083fd504ec03`。没有读取 worker 私有记忆、C158 或其它项目。

| 文件/证据 | 本轮亲读范围 | 使用范围 |
|---|---|---|
| `C049_S2.md` | 完整 S2(A–D) | 原固定平面调谐/辐射正面结果及原目标排除边界；不继承其分离材料为 CB |
| `C049_P2.md` | 行 27–117，§§3–7 | 实际空间、全补逆、实 root、体源、radiation/load 精确常数；没有声称重读其全部 P/F/N/D |
| `C050_S2.md` | 完整 S2(A–E) | 全核、六仿射导数、原加载、准确不覆盖本新孔径族的范围 |
| `C050_P2.md` | 行 1–155，含 §§1–9 的源/调谐主文及后续范围段；另读 144–174 的范围与 F 开头 | §2全核，§§4–8实际 outgoing Schur、Gram、真实 load 与两相；不声称本轮重读完整 F、E 或有限算术附录 |
| 两份 `*_VERIFICATION_RESULT.md` | 两份完整原 root 报告 | C049 req2(A–D)、C050 req2(A–E) 的实际审核范围 |
| `C049_resp2_body.json`、`C050_resp2_text.txt` | 两个完整 verdict/verification_report 对象 | 均 correct；critical_errors/gaps 均空；并非新 Pharos acceptance |
| 两份 `*_req2.json` | 对 statement/proof 字符串作机械 byte comparison | 两请求 S/P 与保存 S2/P2 的四次 cmp 全通过；两返回 statement 与保存 S2 的两次 cmp 全通过；未执行任何数学脚本 |
| `worker_report/stage11n/20261021T214814Z.md` | 完整自然报告 | n25 失败来源与兄弟边界 |
| n25 `P.md` | §§3–5（行 183–375）完整 | 精确奇性为何依赖原对称；绝对全补解收敛怎样迁移；n25 仍未验证 |
| `C_X_ACTUAL_MULTIMODE_SEED_REUSE.md` | 本次读实际源/原审及 C049/C050 控制部分 | 作为精确原件入口，不冒称已读未显示尾段；本卡结论直接核回上表原件 |

特别保留历史成功：C049/C050 确实实现同一单位原平面的大共振加载，C050 确实实现两独立实相。这里的新失谐问题来自**删除其腔壁调谐、改成固定闭腔的孔径参数**，不是撤销旧成功。

## 附录 B. 本轮窄文献核查：原文、方法、适用差额

已使用 prior-work 技能做定向补查，未重置已有 survey/library。最初 `gm_search` 带 project 参数报错；省略参数重试成功，读到 n25 的 `6d7c28e1731d4664` 等索引摘要。原生 theorem search 的长颈 Dirichlet 查询返回不相关热弹性/压电/电容模型，未采用；随后公共 web 定向定位下列 primary sources。没有把检索不到直接定理写成不存在定理。

**B1. Duyckaerts–Grigis–Martinez，2015/2016。** [Resonance widths for general Helmholtz Resonators with straight neck](https://arxiv.org/abs/1504.05425)，arXiv **1504.05425v1**（页面只列 v1），Duke Math. J. 165 (2016), 2793–2810。本地 `literature/papers/1504.05425v1.pdf`、同名 `.txt`。读 §2 全假设/Theorem 2.2/Remarks 2.3–2.4，§3 的 normalization/外部比较，以及 §6 全证明完成段（txt 609–726）；§4–5 仅结构/命题定位，未通读其 Carleman 证明。结论是单直颈、ground cavity eigenvalue 的 $h\log|\operatorname{Im}\rho(h)|\to-2\mu\ell$。机制是全外部小量经 Carleman 传播至口，再以正本征函数和全横谱获得矛盾。它支持指数尺度；不支持三重核、六口相对 prefactor、实频 load 或 (13)。

**B2. 同作者，2017。** [Excited resonance widths for Helmholtz resonators with straight neck](https://arxiv.org/abs/1709.00894)，arXiv **1709.00894v1**（页面只列 v1）。本地 `literature/papers/1709.00894v1.pdf`、同名 `.txt`。读 §§1–2、§3 的归约及 §4 完整 carrying comparison（txt 270–382）；§5–7 仅定位，未通读。Theorem 2.1 保留**简单**闭腔本征值，并要求接点避开内部 nodal set 的闭包；仍给对数宽度。resolvent 接口比较及 nodal positivity 是可借方法，不能绕过当前三重核。其 absolute cavity comparison 不是 $o(t_h)$ 外辐射比较，也不提供同阶通道比。

**B3. Abatangelo–Ognibene，2023v2/2024。** [Sharp behavior of Dirichlet–Laplacian eigenvalues for a class of singularly perturbed problems](https://arxiv.org/abs/2301.11729)，**2301.11729v2**，arXiv 最后修订 2023-08-31；期刊 DOI [10.1137/23M1564444](https://doi.org/10.1137/23M1564444)。本地 `literature/papers/2301.11729.pdf`、`.txt`；PDF 首页确认 v2。亲读 §1 至 Corollary 1.8，Theorem 2.8 的 blow-up proof，§3.2/Lemma 3.4 的完整负二次型 identity（txt 1–462、1030–1127、1280–1340）。其多重谱移由 thin torsion 形式给出，消失阶 $m$ 的量级为 $h^{d-2+2m}$。这是 (21) 的关键机制来源，非出射定理；需扩展到曲面、六口、圆滑和外部。网页 HTML 出现动态排版日期，版本取 abs/PDF 固定 v2，不采用 HTML 日期作为修订日。

**B4. Arsen'ev，2001。** [Behaviour of the scattering amplitude of the Helmholtz resonator near a resonance](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&paperid=592&what=fullteng)，Sbornik Math. 192:9, 1259–1273。primary PDF 通过 web 可读；两次本地 HTTPS 下载均 SSL 失败，**没有冒称已归档 PDF**。亲读 §2 的域/边界收敛假设、§3 的 simple eigenvalue 入口、Lemmas 12–15 相关分解段，以及 §4/Theorem 1（PDF pp.2、5、10–14 的相应位置）。它把正规背景与共振项分开，实能量需落在共振实部的极窄窗口内；输出是带其对称假设的球面平均散射 jump。它不支付固定 $k^2$ 自动跟随 resonance，也不支付当前三重六口的完整墙或 (13)。

**B5. Abatangelo–Felli–Terracini，2013/2014。** [Singularity of eigenfunctions at the junction of shrinking tubes, Part II](https://arxiv.org/abs/1302.2865)，arXiv **1302.2865v1**（页面只列 v1），J. Differential Equations 256 (2014), 3301–3334。本地 literature/papers/1302.2865.pdf 和 .txt。读 txt 1–425：完整假设、入口/出口 cell 定义、Theorem 1.3 及 §2 开头；又读 Propositions 3.3、3.8 的陈述与证明开头（1219–1254、1590–1628）、Proposition 3.9 的陈述/证明前段（1716–1798）及后段到 Theorem 1.3 最终合成（1850–2005）。未声称通读 §2 或上述命题中间未读步骤。

其问题为两个半空间由单位长 Dirichlet 圆管相连，$\Omega_\varepsilon=D^-\cup C_\varepsilon\cup D^+$，$N\ge3$，解 $-\Delta u=\lambda p u$。$p\in C^1\cap L^\infty\cap L^{N/2}$ 非负，有规定的导数可积性，且**在整管和两端半径三邻域为零**；$\lambda_0$ 在 $D^+$ 简单、在 $D^-$ 非本征值，入口法导非零。Theorem 1.3 严格给出
\[
 \varepsilon^{-N}e^{\sqrt{\lambda_1(\mathbb D)}/\varepsilon}
          u_\varepsilon\longrightarrow C_{\rm in,out}\,U
\]
在出口侧每个避口能量空间及固定环带 $C^2$ 中成立；$U$ 是出口侧的完整奇异解，$C_{\rm in,out}$ 为两 cell 的积分常数乘入口法导。证明逐步固定管中第一横投影、距出口一个管径处的归一化、出口半空间球谐投影的系数，再与完整场收敛拼合。第一模用于识别首项，完整解余项并未从定理中删掉。

这提供比对数宽度强得多的**严格相对全场模板**，支持 (12) 的尺度和 (12c) 的 cell 匹配办法。其不足是不同权重方程、简单本征值、自伴谱参数和非出射半空间；当前尚需固定实频的三维源矩阵、六口曲面、$O(h^2)$ 圆滑、完整外部 Poisson 传播及远场点值的统一迁移。不能一边借其精确首项，一边删去这些假设。

以上五篇的定向阅读笔记另存 literature/notes/ 下；未修改总 survey 或路线板。

**未移植的近邻结果。** 检索命中的刚壁/Neumann 声学 Helmholtz lumped models、二维无限圆柱、零厚度开口和阻抗模型，均不作为本卡的 Dirichlet 三维固定长通道前提。未下载这些近邻全文，不声称已做全文否定审查。额外搜索涵盖 thin neck/excited resonance、finite tube/Dirichlet real-frequency scattering、multiple eigenvalue attachment、tunneling eigenfunction normalization、相关 corrigendum；未找到可直接覆盖本卡整包 (13)+(17) 的已读定理，这不是全球文献不存在性声明。

本轮真正的首未证箭头已固定：**完整相对通道展开及真实实部预算，必须在同一正孔径几何、同一原载荷上同时成立。**
